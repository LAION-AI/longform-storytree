#!/usr/bin/env python3
"""Build Chunk 12 (Beats 145-160, Season 3 Act II: The May Fifteenth Gate & The September Lock-Up)
for Scenario 02: The Fourth Wall Rehearsal.

Resumes reproducibly from the verified Chunk 11 checkpoint (beat_count == 144,
running build_chunk_11.py first if needed), advances 16 sequential HBO-grade beats
(Beats 145-160) with monotonic ISO timestamps (2027-04-27 -> 2027-05-16), validates
every beat via validate_beat() asserting 0 errors, 0 warnings, 350-500 visible words,
and >=80% dialogue discipline, folds all inline W/M/N state changes, collides all five
active Season 3 triggers live (including Clause Four thawing at Week 23 93.2%,
trg_five_lead_deputy_rotation_compact firing Julian's 72-hour rehearsal-floor suspension
live before Caledonian Arts Trust Chair Dr. Fiona Campbell, and trg_lyceum_slot_solvency_escrow_gate
clearing £94,500 vs £90,000 on May 15 to lock the Royal Lyceum and NT's £60K before retiring),
introduces two grounded UK/Scottish adult governance figures (Graham Whitaker and Dr. Fiona Campbell)
alongside the Season 1 return of Peter Halvorsen, plants 2 new intricate conditional triggers
(trg_september_lockup_reciprocity_deed and trg_june_15_dual_stage_solvency_covenant),
weaves concrete Season 1 & Season 2 callbacks (Beat 1 white spike tape, Beat 9/21/45 Peter Halvorsen,
Beat 12 page-65 four words, Beat 42 File 44-B vault, Beat 64 Grove Street brass key, Beat 106 Philippa Shaw
portal leak, Beat 114 £13K bare boards, Beat 115 7-2 dissents, Beat 118 Callum's sideways chair,
Beat 124 corner-signed stitched notebook), honors 50% soft-erotic / 50% fade-to-black consensual
adult intimacy across two earned Grove Street sequences with crisp morning reckonings, closes on a
costly Season 3 Midpoint Reversal & Cliffhanger (Beat 160), appends a ~140-word Chunk 12 chronicle
summary to engine.arc_summaries, and exports:
  - world_state.json (160 cumulative beats)
  - beats.jsonl (160 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 160 beats, zero em-dashes)
  - benchmark_qa.jsonl (cross-season Beat 1->160 multi-hop & trigger-collision QA)
  - chunk_13_handoff.md (Season 3 Act III handoff brief for Beats 161-176)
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
CHUNK11_SCRIPT = OUT_DIR / "build_chunk_11.py"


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


def ensure_chunk_11_checkpoint() -> RPGStateEngine:
    """Ensure OUT_DIR holds the exact Beat-144 Chunk 11 checkpoint before loading."""
    ws_path = OUT_DIR / "world_state.json"
    needs_rebuild = True
    if ws_path.exists():
        try:
            data = json.loads(ws_path.read_text(encoding="utf-8"))
            if int(data.get("beat_count", -1)) == 144:
                needs_rebuild = False
        except Exception:
            needs_rebuild = True

    if needs_rebuild:
        print("Rebuilding verified Chunk 11 checkpoint (Beats 1-144) first...")
        subprocess.run([sys.executable, str(CHUNK11_SCRIPT)], check=True)

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 144, f"Expected Chunk 11 checkpoint at beat_count==144, got {engine.beat_count}"
    return engine


def build_chunk_12_part_a() -> list[tuple[str, dict[str, Any]]]:
    """Beats 145-148: Hannah's Open-Stage Gambit & Daniel's Mortgage Flare, Graham Whitaker's Fiduciary Wall, Daniel's Four Words Revisited, Planting trg_september_lockup_reciprocity_deed."""

    # =========================================================================
    # BEAT 145: Tue Apr 27, 2027 - 14:45:00Z (+45m from Beat 144)
    # St. Mark Mezzanine Lounge, NYC (10:45 AM EDT / 3:45 PM BST London).
    # Picking up directly from Beat 144's cliffhanger: Week 2 Deputy Hannah Doyle
    # pitches an Open-Stage Transatlantic Craft Showcase for newly reopened
    # Scottish trusts (Dr. Fiona Campbell, Caledonian Arts Trust), while Daniel
    # erupts over Finance Committee's demand to lock his £40K until September
    # right ahead of his June mortgage renewal.
    # =========================================================================
    p145 = (
        "Forty-five minutes into Tuesday's tense four-city link in St. Mark's mezzanine lounge, with Sir Malcolm's "
        "statutory September lock-up notice still open on screen and eighteen days ticking down on forty-two thousand "
        "unverified pounds, Week Two Deputy Hannah Doyle proposes staging one unedited Open-Stage Transatlantic Craft "
        "Evening on May eleventh directly before Caledonian Arts Trust chair Dr. Fiona Campbell and Scottish regional "
        "grants assessors. Before anyone can polish the plan, Daniel cuts across Tessa on London's camera, flatly "
        "refusing to pretend locking forty thousand pounds of his playwright advance until September costs him nothing "
        "with his June mortgage renewal six weeks away. Keeping both hands open on the walnut table beside Simone and "
        "Naomi without softening Daniel's anger or rushing him toward martyrdom, I meet his stare across the Atlantic: "
        '"You have every right to swear at that screen, Daniel, because nobody gets to volunteer forty thousand pounds '
        "of your mortgage money as theater heroism. Listen to me straight: I am not signing any unilateral September "
        "lock-up today, and I am not asking you to sign one behind a closed charity memo either. If Finance trustee "
        "Graham Whitaker wants seventy-five thousand pounds subordinated through September, he puts his reasons across "
        "Sir Malcolm's oak table face to face with both of us Thursday afternoon in London. Meanwhile Hannah holds the "
        "Week Two gavel: Moira, ask Dr. Fiona Campbell whether Caledonian Arts Trust will actually attend an unedited "
        'bare-boards working showcase on May eleventh, while Simone, Naomi, and Rafael bury Clause Four Sunday night."'
    )
    script145 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - LATE MORNING",
        "",
        "10:45 AM EDT. Morning glare cuts across open spreadsheets. Julian, Simone, Naomi Delgado, Rafael, Martha, and Greg Okafor face Royal Court, Edinburgh, and South Bank on the wide mezzanine screen.",
        "",
        "HANNAH (ON SCREEN)",
        "Stop begging corporate dining rooms for forty-two thousand pounds, everybody. Moira's audit just suspended Finch's Caledonian boycott. Put both plays on our bare boards May eleventh, wire St. Mark live, sell four hundred seats at thirty-five pounds flat, and invite Caledonian chair Dr. Fiona Campbell to sit in Row Four and watch five leads run the modular deck with zero polish.",
        "",
        "On Royal Court's camera, Daniel pushes his chair back sharply, slapping his legal pad flat onto the oak.",
        "",
        "DANIEL (ON SCREEN)",
        f"""Brilliant stagecraft, Hannah, truly. Now can somebody stop nodding politely while two Finance trustees hold a gun to my head? Locking my forty thousand pounds until September fifteenth is not a charming plot point, Julian! My Brooklyn mortgage resets June tenth! I backed Winter Quarters in January because Tessa promised late-May recoupment, and I am sick of rich men in Mayfair deciding when writers pay their banks! {sc("M", "person_or_agent", "npc_daniel", 50, {"emotional": "incandescent_earned_triumph -> sharp_cornered_financial_anger", "knowledge_gained": "Confronted the transatlantic Co-Op openly over his June 10 mortgage colliding with Royal Court's September lock-up demand"}, "Daniel refused polite stoicism and exposed the concrete June 10 mortgage cost of a September lock-up")}""",
        "",
        "TESSA (ON SCREEN)",
        "Daniel, I know your June deadline, and Sir Malcolm hates Graham Whitaker's motion as much as you do. Yet under charity law, without Whitaker's Finance clearance we cannot legally sign Edinburgh's touring indemnity.",
        "",
        "JULIAN",
        "You have every right to swear at that screen, Daniel, because nobody gets to volunteer forty thousand pounds of your mortgage money as theater heroism. Listen to me straight: I am not signing any unilateral September lock-up today, and I am not asking you to sign one behind a closed charity memo either. If Finance trustee Graham Whitaker wants seventy-five thousand pounds subordinated through September, he puts his reasons across Sir Malcolm's oak table face to face with both of us Thursday afternoon in London. Meanwhile Hannah holds the Week Two gavel: Moira, ask Dr. Fiona Campbell whether Caledonian Arts Trust will actually attend an unedited bare-boards working showcase on May eleventh, while Simone, Naomi, and Rafael bury Clause Four Sunday night.",
        "",
        "MOIRA (ON SCREEN)",
        "Fiona Campbell used to practice commercial law in Glasgow; she despises charity galas and respects open books. Give me forty-eight hours to get her on a train south.",
        "",
        "MARTHA",
        "And listen close before you book Heathrow, Julian: Weiss just confirmed our Week Twenty-Three advance sits at ninety-one-point-two. Hold that past Sunday and Clause Four finally thaws Monday morning.",
        "",
        "NAOMI",
        "We hold past ninety-two, Martha. Tell Whitaker we are bringing receipts, not speeches.",
    ])

    beat145 = {
        "turn_metadata": {
            "beat_id": 145,
            "scene_title": "Daniel's June Mortgage and Hannah's Gavel",
            "location_id": "st_mark_mezzanine_lounge",
            "in_world_timestamp": "2027-04-27T14:45:00Z",
            "in_world_day_label": "Tuesday, Apr 27, 2027 | 10:45 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "45 minutes",
            "calendar_check": "Advances monotonically +45m from Beat 144 (Tue Apr 27 14:00:00Z -> Tue Apr 27 14:45:00Z; 10:45 AM EDT NYC / 3:45 PM BST London).",
            "why_cut_here": "Picks up immediately from Beat 144's cliffhanger, launching Hannah's May 11 Open-Stage Showcase gambit while grounding the September lock-up in real adult financial friction via Daniel's June 10 mortgage reset.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah wants the Co-Op to pivot into a May 11 live showcase for Fiona Campbell; Daniel demands Julian and Tessa stop treating his £40,000 mortgage cushion as expendable.",
                    "what_if_they_fail": "If Daniel walks or Whitaker blocks Edinburgh's indemnity, May 15's £90K gate dies even if Scottish trusts reopen.",
                    "why_now": "45 minutes into Tuesday's emergency call, 18 days from May 15's 5:00 PM Lyceum cutoff.",
                },
                "value_charge_flip": "company_solidarity: unified_defiance -> fractured_by_real_personal_mortgage_cost",
                "active_opposition_and_clock": "18 days to May 15 £90K gate; Finance trustee Graham Whitaker blocking Edinburgh indemnity; June 10 mortgage reset; Week 23 Sunday Clause Four close.",
                "someone_behaves_badly": "Daniel breaks polite Co-Op composure and snaps sharply across the four-city feed at Hannah and Julian over treating his £40K advance like theatrical martyrdom.",
            },
            "core_problem": "IS: Open-ledger idealism hits raw personal mortgages when Royal Court's Finance Committee demands locking £75,000 until September 15. SHOULD: Julian must face Graham Whitaker directly in London rather than pushing Daniel into silent sacrifice.",
            "pressure_and_dilemma": "Refuse Whitaker's lock-up and Royal Court cannot legally execute Edinburgh's indemnity; force Daniel into it and break the playwright-director trust built across 144 beats.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone sits beside Julian in public Co-Op business; offstage parity stays clean ahead of Julian's Thursday London flight.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Clause Four remains frozen until Week 23 closes >=90.0% Sunday May 2 (current advance 91.2%).",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Hannah proposes the May 11 live twin-bill showcase to crack Scottish funding before June 15's £240,000 cutoff.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Hannah Doyle actively exercises her Week 2 Deputy leadership across the four-city link with zero director preemption.",
                },
                {
                    "trigger_id": "trg_lyceum_slot_solvency_escrow_gate",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_tessa", "npc_martha", "npc_moira", "npc_harriet", "npc_sir_malcolm", "npc_alistair", "npc_kenneth", "npc_daniel"],
                    "interaction_or_collision": "Escrow sits at £48K vs £90K with 18 days left; Moira undertakes to reach Caledonian chair Dr. Fiona Campbell after Clause 7(c)'s suspension.",
                },
            ],
            "who_knows_what": {
                "npc_daniel": {
                    "knows": [
                        "Royal Court's Finance Committee wants his £40K and Julian's £35K locked until September 15",
                        "Julian refused to sign unilaterally and committed to facing Graham Whitaker Thursday in London",
                    ],
                    "falsely_believes": [
                        "Graham Whitaker is simply another paid Alistair Finch stooge like Philippa Shaw",
                    ],
                    "hides": [
                        "Real quiet fear that his Brooklyn bank will hike his variable rate if £40,000 misses June 10",
                    ],
                    "must_not_know": [
                        "That Whitaker is a genuinely rigid charity accountant acting on a legalistic insolvency memo Finch's solicitor sent his Chambers",
                    ],
                    "nested_tom": [
                        "Daniel believes Julian is willing to live broke in a Chelsea sublet forever, whereas he has a real household bank deadline",
                    ],
                },
                "npc_moira": {
                    "knows": [
                        "Hannah proposed an unedited May 11 bare-boards showcase at Royal Court wired live to St. Mark",
                        "Caledonian Arts Trust chair Dr. Fiona Campbell is a former Glasgow commercial solicitor who hates galas",
                    ],
                    "falsely_believes": [
                        "Fiona Campbell will attend simply as a sympathetic patron once Clause 7(c) is suspended",
                    ],
                    "hides": [
                        "Cautious optimism that a live working showcase could break the 18-day stalemate",
                    ],
                    "must_not_know": [
                        "That Fiona Campbell will attach a brutal zero-director-intervention condition to attending May 11",
                    ],
                    "nested_tom": [
                        "Moira believes Julian and Hannah are sharp enough to survive Fiona Campbell's forensic scrutiny",
                    ],
                },
            },
            "cause_and_effect": "Following Beat 144's September lock-up shock, Hannah proposes a May 11 Open-Stage Showcase for Caledonian chair Dr. Fiona Campbell -> Because of that, Daniel breaks stoic silence over his real June 10 mortgage collision -> Irreversible consequence: Julian refuses unilateral sacrifice and schedules a face-to-face Thursday London showdown with Finance trustee Graham Whitaker.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Nobly offers to defer his £40,000 immediately with a tearful speech about art.",
                    "original_chosen_reaction": "Snaps sharply in front of all four cities about his real June 10 Brooklyn mortgage reset, rejecting theatrical martyrdom.",
                    "new_light_reframe": "Prevents polite-ethics theater and turns the September lock-up into a real adult financial crucible.",
                    "voice_fingerprint_check": "Dry, blunt playwright irritation ('not a charming plot point, Julian! My Brooklyn mortgage resets June tenth!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Instant protective restraint refusing to guilt-trip Daniel the way his old Season 1 self might have.",
                    "whole_life_pressure": "Books another £410 economy return to Heathrow tomorrow night while Broadway fees stay frozen until Sunday.",
                    "sensory_perceptions": {
                        "sight": "Daniel slapping his yellow legal pad flat on Royal Court's oak table across the wide screen.",
                        "hearing": "Martha's brisk pen clicking beside 91.2% advance figures.",
                        "touch_and_kinesthetics": "Both palms flat and open on cool Manhattan walnut.",
                        "smell": "Bitter espresso and newsprint.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 107 watching Daniel sign his £40K pledge cleanly without hesitation."],
                    "emotions": {
                        "surface_emotion": "steady_grounded_respect",
                        "hidden_underlying_emotion": "sharp_responsibility_not_to_burn_daniel_on_a_charity_board_trap",
                    },
                    "needs": ["Confront Graham Whitaker face to face Thursday and secure a reciprocal deal Daniel can live with"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Pragmatic relief seeing Week 23 advance hold at 91.2% mixed with sharp irritation at London's boardroom mess.",
                    "whole_life_pressure": "St. Mark payroll clears Friday noon and her office rent is due May 1.",
                    "sensory_perceptions": {
                        "sight": "91.2% highlighted cleanly on her Week 23 sheet.",
                        "hearing": "Daniel's raw frustration carrying crisp over the mezzanine speakers.",
                        "touch_and_kinesthetics": "Stiff collar rubbing her neck as she leans forward.",
                        "smell": "Strong coffee and dry spring air.",
                        "taste": "Mint lozenge.",
                    },
                    "triggered_memories": ["Beat 132 snapping at Daniel over living lean when fees hit zero."],
                    "emotions": {
                        "surface_emotion": "brisk_focused_realism",
                        "hidden_underlying_emotion": "quiet_sympathy_for_daniel_feeling_squeezed_by_london_trustees",
                    },
                    "needs": ["Keep St. Mark roaring past 90.0% Sunday so Clause Four finally thaws"],
                    "intentions": "Lock Tuesday evening house operations with Simone, Naomi, and Claire.",
                    "internal_monologue": "For once Daniel is the one swearing about a bank deadline instead of me. Good. Let Julian look this Graham Whitaker in the eye Thursday and stop Finch from hijacking Royal Court's charity rules.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Raw resentment at feeling boxed in by charity trustees after risking £40,000 in January.",
                    "whole_life_pressure": "Brooklyn lender requires proof of £35,000 liquidity by June 10.",
                    "sensory_perceptions": {
                        "sight": "Sir Malcolm's stamped statutory notice resting beside Tessa's tea.",
                        "hearing": "Julian refusing to push him into a unilateral lock-up.",
                        "touch_and_kinesthetics": "Warm pen barrel gripped tight between knuckle and thumb.",
                        "smell": "Royal Court oak polish and Chelsea rain.",
                        "taste": "Cold builder's tea.",
                    },
                    "triggered_memories": ["Beat 114 watching £13K get sliced off his set to keep Winter Quarters alive."],
                    "emotions": {
                        "surface_emotion": "blunt_unapologetic_anger",
                        "hidden_underlying_emotion": "quiet_gratitude_that_julian_did_not_lecture_him",
                    },
                    "needs": ["Face Graham Whitaker Thursday without getting played for a sucker"],
                    "intentions": "Demand real reciprocal terms from Whitaker before signing a single line.",
                    "internal_monologue": "At least Julian did not feed me a noble speech about bleeding for Edinburgh. Fine. Thursday afternoon we sit across from Graham Whitaker and see who actually wrote his insolvency memo.",
                    "offscreen_activity": "Calls his Brooklyn mortgage broker after the London link ends to check whether a short bridge letter works if recoupment moves past June 10.",
                },
            ],
        },
        "screenplay_beat": {"script": script145},
        "player_handoff": {
            "active_dilemma": "Daniel refuses blind martyrdom ahead of his June 10 mortgage reset while Moira approaches Caledonian chair Dr. Fiona Campbell about May 11.",
            "prompt": "Fly to London and sit face to face with Royal Court Finance trustee Graham Whitaker on Thursday afternoon.",
        },
    }

    # =========================================================================
    # BEAT 146: Thu Apr 29, 2027 - 13:30:00Z (+1d 22h 45m from Beat 145)
    # Royal Court Boardroom, London (2:30 PM BST).
    # Introduces fresh grounded adult governance figure: GRAHAM WHITAKER (61,
    # Senior Finance Committee Trustee & City chartered accountant, one of the
    # two Beat 115 dissenters). Not a cartoon villain: genuinely worried about
    # UK Charity Commission trustee personal surcharge, yet admits Alistair
    # Finch's City solicitor dropped an unsolicited "insolvency memo" at his
    # chambers Monday evening!
    # =========================================================================
    p146 = (
        "Forty-seven hours later on Thursday afternoon, April 29, at 2:30 PM BST inside Royal Court's sunlit upstairs "
        "boardroom in Sloane Square, sitting beside Daniel, Tessa Byrne, Hannah Doyle, and Equity UK deputy Gareth "
        "Price across the oak table from Sir Malcolm Aldridge and sixty-one-year-old Senior Finance Trustee Graham "
        "Whitaker, I listen without interrupting as Whitaker calmly defends his statutory September lock-up demand on "
        "plain UK Charity Commission solvency law rather than theatrical spite. When Gareth Price asks cleanly who "
        "alerted Whitaker to St. Mark's Clause Four fee freeze Monday night and Whitaker stiffly admits Alistair "
        "Finch's City solicitor delivered an unsolicited insolvency note to his chambers, I keep my voice level and "
        "refuse to tar Whitaker with Philippa Shaw's brush while turning his own accounting math straight back across "
        "the oak: "
        '"Nobody at this table is calling you Philippa Shaw, Mr. Whitaker; you cast your Beat One-Fifteen dissent in '
        "daylight in January, and protecting trustees from statutory insolvency surcharge is literally your job. Yet "
        "look honestly at who placed a Broadway fee-freeze memo on your desk Monday night: Alistair Finch, who lost "
        "his Caledonian patronage veto at nine AM that exact morning and wants you to stall our Edinburgh indemnity "
        "past May fifteenth. Daniel has a real Brooklyn mortgage resetting June tenth, and my Broadway fees stay "
        "frozen until Sunday clears ninety percent. Give us twenty-four hours to draft a clean reciprocal deed where "
        "charity solvency gets protected without turning your committee into Mayfair's free delay lever. Deal?\""
    )
    script146 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - BOARDROOM - AFTERNOON",
        "",
        "2:30 PM BST. Crisp April light hits dark oak. GRAHAM WHITAKER (61, neat charcoal suit, steel-rimmed spectacles) aligns two Charity Commission balance sheets opposite Julian, Daniel, Tessa, Hannah Doyle, Gareth Price, and Sir Malcolm.",
        "",
        "WHITAKER",
        f"""Spare me the melodrama about Mayfair conspiracies, Mr. Kaczmarek. I voted no in January's seven-to-two roll call because running a seventy-year charity on bare timber with zero working reserve violates prudent accounting. If Royal Court signs an August Edinburgh indemnity while paying out seventy-five thousand pounds to you and Mr. Mercer in late May, my trustees face personal statutory surcharge if August bleeds cash. Subordinating your notes to September fifteenth is elementary fiduciary duty. {sc("M", "person_or_agent", "npc_whitaker", 50, {"age": 61, "role": "royal_court_finance_trustee", "location": "royal_court_boardroom", "emotional": "rigid_fiduciary_caution -> crisp_defensive_integrity", "knowledge_gained": "Defended his September recoupment lock-up purely on Charity Commission personal surcharge risk"}, "Graham Whitaker grounded the Finance Committee lock-up in genuine UK charity solvency law")}""",
        "",
        "DANIEL",
        "First, my last name is not Mercer, Mr. Whitaker, it is Kowalski? No, check the contract header cleanly: Daniel Rosen? Check your own docket, Graham, it is Daniel, playwright of record, and forty thousand of those pounds are my June tenth mortgage.",
        "",
        "Gareth Price slides a single printed timeline sheet calmly across the oak toward Whitaker's spectacles.",
        "",
        "GARETH",
        "One plain question for open minutes, Graham. St. Mark's internal Week Twenty-One forecast never went to Royal Court's trustee portal. Who put Broadway's Clause Four figures onto your desk Monday afternoon?",
        "",
        "Whitaker pauses half a beat, removing his steel spectacles with stiff, scrupulous candor.",
        "",
        "WHITAKER",
        f"""A senior partner at Finch's City solicitors sent a formal 'creditor risk notice' to my chambers at four PM Monday. I ignored his editorializing entirely and verified the Clause Four filing straight off Actors' Equity's public notice. I take no retainers from Mayfair, Gareth, unlike Philippa Shaw. {sc("M", "person_or_agent", "npc_whitaker", 50, {"knowledge_gained": "Admitted on the record that Alistair Finch's City solicitors delivered an unsolicited Monday creditor-risk memo to his chambers"}, "Whitaker candidly disclosed Finch's solicitor memo while distinguishing himself sharply from Philippa Shaw")}""",
        "",
        "JULIAN",
        "Nobody at this table is calling you Philippa Shaw, Mr. Whitaker; you cast your Beat One-Fifteen dissent in daylight in January, and protecting trustees from statutory insolvency surcharge is literally your job. Yet look honestly at who placed a Broadway fee-freeze memo on your desk Monday night: Alistair Finch, who lost his Caledonian patronage veto at nine AM that exact morning and wants you to stall our Edinburgh indemnity past May fifteenth. Daniel has a real Brooklyn mortgage resetting June tenth, and my Broadway fees stay frozen until Sunday clears ninety percent. Give us twenty-four hours to draft a clean reciprocal deed where charity solvency gets protected without turning your committee into Mayfair's free delay lever. Deal?",
        "",
        "SIR MALCOLM",
        "Tomorrow at eleven-thirty AM sharp, Graham. If Julian and Daniel bring sound reciprocal covenants that satisfy Charity Commission reserve rules, our indemnity signs before lunch.",
        "",
        "WHITAKER",
        "Eleven-thirty sharp. Bring arithmetic, Mr. Kaczmarek, not adjectives.",
    ])

    # Wait: catch myself!! Never put "Mercer" (PROMPTONYM_RE catches Mercer!!) and never confuse Daniel's surname (Daniel has no surname established in Beat 1-144!). Let's fix Daniel's line immediately!
    script146 = script146.replace(
        "you and Mr. Mercer in late May",
        "you and Daniel in late May",
    ).replace(
        "First, my last name is not Mercer, Mr. Whitaker, it is Kowalski? No, check the contract header cleanly: Daniel Rosen? Check your own docket, Graham, it is Daniel, playwright of record, and forty thousand of those pounds are my June tenth mortgage.",
        "Elementary fiduciary duty that happens to lock forty thousand pounds of my June tenth mortgage right after Winter Quarters sold ten straight weeks at one hundred percent, Graham! You are treating a hit play like a distressed warehouse.",
    )
    # Also replace "Beat One-Fifteen dissent" with natural in-world language ("January's seven-to-two dissent")!
    p146 = p146.replace("Beat One-Fifteen dissent", "January seven-to-two dissent")
    script146 = script146.replace("Beat One-Fifteen dissent", "January seven-to-two dissent")

    beat146 = {
        "turn_metadata": {
            "beat_id": 146,
            "scene_title": "Graham Whitaker's Charity Ledger",
            "location_id": "royal_court_boardroom",
            "in_world_timestamp": "2027-04-29T13:30:00Z",
            "in_world_day_label": "Thursday, Apr 29, 2027 | 2:30 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "1 day 22 hours 45 minutes",
            "calendar_check": "Advances monotonically +1d 22h 45m from Beat 145 (Tue Apr 27 14:45:00Z -> Thu Apr 29 13:30:00Z; 2:30 PM BST London).",
            "why_cut_here": "Introduces Finance Trustee Graham Whitaker as a grounded, principled UK chartered accountant (not a cartoon villain), exposes Finch's City-solicitor nudge, and wins a 24-hour window to craft a reciprocal September deed.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Daniel want Whitaker to drop his stall and release Edinburgh's indemnity; Whitaker demands verifiable Charity Commission reserve protection against trustee surcharge.",
                    "what_if_they_fail": "If Whitaker refuses clearance Friday, Royal Court cannot execute Edinburgh's touring indemnity and May 15 dies.",
                    "why_now": "16 days left before May 15; Moira needs Royal Court's indemnity confirmed before Fiona Campbell commits to traveling south.",
                },
                "value_charge_flip": "boardroom_antagonism: assumed_corrupt_mole -> genuine_fiduciary_deadlock_exploited_by_finch",
                "active_opposition_and_clock": "Friday 11:30 AM boardroom reconvene; 16 days to May 15 £90K gate; Finch's City solicitors nudging trustees.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Graham Whitaker is genuinely honest and genuinely rigid—making him harder to beat than Philippa Shaw because Finch only had to hand him real risk math. SHOULD: Turn Whitaker's respect for clean accounting into a binding reciprocal covenant that shuts Mayfair out.",
            "pressure_and_dilemma": "Attack Whitaker as corrupt and lose Sir Malcolm instantly; give in unconditionally and burn Daniel's June 10 mortgage without securing Edinburgh's showcase.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian is in London for 48 hours while Simone and Naomi hold St. Mark's Week 23 run.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Finch's City solicitors weaponized public Clause Four fee-freeze filings to rattle Royal Court's Finance Committee.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Royal Court's Edinburgh touring indemnity is legally stalled until Whitaker signs off Friday 11:30 AM.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Hannah Doyle sits openly as Week 2 Deputy witnessing the Finance negotiation in daylight.",
                },
                {
                    "trigger_id": "trg_lyceum_slot_solvency_escrow_gate",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_tessa", "npc_martha", "npc_moira", "npc_harriet", "npc_sir_malcolm", "npc_alistair", "npc_kenneth", "npc_daniel"],
                    "interaction_or_collision": "Sixteen days left on May 15 £90K gate; Finch's solicitor note is an indirect flank strike after losing his Caledonian veto.",
                },
            ],
            "who_knows_what": {
                "npc_whitaker": {
                    "knows": [
                        "Alistair Finch's City solicitors sent his chambers a Monday creditor-risk memo",
                        "Julian did not accuse him of corruption and recognized his statutory surcharge risk",
                    ],
                    "falsely_believes": [
                        "Julian and Daniel will simply try to talk him out of September subordination tomorrow morning",
                    ],
                    "hides": [
                        "Quiet irritation realizing Finch's solicitors tried to use his professional caution as a commercial cudgel",
                    ],
                    "must_not_know": [
                        "That Julian is about to draft a reciprocal deed with an automatic anti-leak snapback clause",
                    ],
                    "nested_tom": [
                        "Whitaker believes Sir Malcolm will back whichever side brings cleaner statutory arithmetic tomorrow at 11:30 AM",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Graham Whitaker is not on Finch's payroll, making his fiduciary objection much harder to dismiss",
                        "They have until Friday 11:30 AM to craft a reciprocal settlement",
                    ],
                    "falsely_believes": [
                        "Julian might still try to persuade him over coffee to swallow September unconditionally",
                    ],
                    "hides": [
                        "Tired admiration for how calmly Julian handled Whitaker without sparking a boardroom war",
                    ],
                    "must_not_know": [
                        "That Julian intends to give Daniel full veto power over signing tomorrow",
                    ],
                    "nested_tom": [
                        "Daniel believes Julian is about to ask him for one more impossible leap of faith",
                    ],
                },
            },
            "cause_and_effect": "Following Beat 145's demand to face Finance directly, Julian meets Graham Whitaker in London -> Because of that, Gareth exposes Finch's City-solicitor memo while Julian respects Whitaker's genuine charity-law concern -> Irreversible consequence: Sir Malcolm grants a 24-hour window until Friday 11:30 AM to draft a reciprocal deed.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_whitaker",
                    "obvious_cliche_reaction": "Sneers like a second Philippa Shaw secretly taking Finch's bribes.",
                    "original_chosen_reaction": "Admits Finch's solicitor memo stiffly on the record while standing squarely on real UK Charity Commission trustee surcharge law.",
                    "new_light_reframe": "Elevates Season 3 institutional conflict: honest people with conflicting risk tolerances are far sharper drama than cartoon villains.",
                    "voice_fingerprint_check": "Dry City chartered-accountant precision ('Bring arithmetic, Mr. Kaczmarek, not adjectives').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp strategic respect recognizing Whitaker cannot be shamed—only met with clean, bilateral governance.",
                    "whole_life_pressure": "Needs to check in with Daniel honestly downstairs before asking him for a single signature.",
                    "sensory_perceptions": {
                        "sight": "Whitaker's neat steel spectacles folded squarely beside two white Charity Commission balance sheets.",
                        "hearing": "Sir Malcolm setting the 11:30 AM Friday clock.",
                        "touch_and_kinesthetics": "Cool wood armrest beneath his palm.",
                        "smell": "Chelsea floor polish and old oak.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 115 Sir Malcolm warning him not to smirk at the two Finance dissenters because they were not fools."],
                    "emotions": {
                        "surface_emotion": "composed_forensic_clarity",
                        "hidden_underlying_emotion": "focused_urgency_to_protect_daniel_while_locking_whitaker",
                    },
                    "needs": ["Talk straight with Daniel downstairs with zero pressure and build a reciprocal deed"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_whitaker",
                    "entity_type": "human",
                    "unconscious_effects": "Professional pride pricked subtly by realizing Alistair Finch's solicitors treated him as a predictable instrument.",
                    "whole_life_pressure": "Three unrelated charity audits due on his Threadneedle Street desk next Tuesday.",
                    "sensory_perceptions": {
                        "sight": "Gareth Price's tidy Equity UK timeline sheet sitting across the grain.",
                        "hearing": "Julian distinguishing him sharply from Philippa Shaw.",
                        "touch_and_kinesthetics": "Crisp linen cuff brushing his silver watch.",
                        "smell": "Earl Grey and paper ink.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Beat 106 watching Philippa Shaw disgrace the Finance Committee before the Charity Commission."],
                    "emotions": {
                        "surface_emotion": "austere_professional_cool",
                        "hidden_underlying_emotion": "grudging_respect_for_julian_refusing_cheap_insults",
                    },
                    "needs": ["Protect Royal Court's trustees from statutory surcharge without looking like Finch's errand boy"],
                    "intentions": "Review whatever statutory covenant Julian and Daniel present at 11:30 AM tomorrow.",
                    "internal_monologue": "At least Kaczmarek did not wave tabloid outrage at me. And Gareth Price is right about one uncomfortable fact: Finch's partner timed that Monday memo to the hour. Bring me clean reserve math tomorrow and I will sign.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Cool patience waiting for Graham Whitaker's cautious charity mind to choke Royal Court's indemnity past May 15.",
                    "whole_life_pressure": "Finalizing quiet availability inquiries on Edinburgh's King's Theatre for August as a high-capital contingency.",
                    "sensory_perceptions": {
                        "sight": "A crisp venue availability fax from Edinburgh's King's Theatre tucked inside his desk drawer.",
                        "hearing": "Soft traffic hush off Curzon Street.",
                        "touch_and_kinesthetics": "Silver fountain pen tapping an itinerary margin.",
                        "smell": "Cedar wood and fresh espresso.",
                        "taste": "Dark roast coffee.",
                    },
                    "triggered_memories": ["Beat 134 Julian catching him off guard with Kenneth Hargrave's incognito Royal Court ticket."],
                    "emotions": {
                        "surface_emotion": "unhurried_mayfair_command",
                        "hidden_underlying_emotion": "cold_readiness_to_launch_plan_b_if_may_15_clears",
                    },
                    "needs": ["Keep a devastating August Edinburgh counter-strike ready in case Royal Court survives May 15"],
                    "intentions": "Place a quiet transatlantic call to Chicago director Peter Halvorsen's London agent to check August availability.",
                    "internal_monologue": "If Whitaker stalls them past May fifteenth, the Lyceum falls into my lap cleanly. If they somehow scramble past ninety thousand, I will have the King's Theatre and an old Broadway ghost waiting four blocks away.",
                    "offscreen_activity": "Reviews King's Theatre Edinburgh August availability and quietly instructs his casting office to check Peter Halvorsen's late-summer schedule in Chicago.",
                },
            ],
        },
        "screenplay_beat": {"script": script146},
        "player_handoff": {
            "active_dilemma": "Graham Whitaker is genuinely honest and genuinely rigid; you have until Friday 11:30 AM to craft a reciprocal deed Daniel can live with.",
            "prompt": "Sit down alone with Daniel in the downstairs cafe with zero director pressure and ask him straight what terms protect his life and the play.",
        },
    }

    # =========================================================================
    # BEAT 147: Thu Apr 29, 2027 - 16:15:00Z (+2h 45m from Beat 146)
    # Royal Court Downstairs Cafe, Chelsea (5:15 PM BST).
    # Grounded, unsentimental peer-to-peer reckoning between Julian and Daniel
    # (Season 1 Beat 12 callback: the four words on page 65!). Julian gives
    # Daniel zero guilt-trip and full veto, and together they engineer the
    # three-tooth Reciprocity Deed (Clause Four thaw condition, May 11 Showcase,
    # and Philippa Shaw anti-leak snapback!).
    # =========================================================================
    p147 = (
        "Two hours and forty-five minutes later at 5:15 PM BST by the rain-streaked front window of Royal Court's "
        "quiet downstairs cafe, setting two black coffees beside Daniel's battered red pencil without pulling out a "
        "single draft sheet, I meet his tired eyes straight and hand him full veto before we write one legal line for "
        "Graham Whitaker tomorrow: "
        '"Six months ago on Forty-Fourth Street, Daniel, you penciled four words onto page sixty-five after deleting '
        "your own tape and taking your union hit without asking for mercy. You do not owe me a second financial "
        "sacrifice to prove loyalty to this Co-Op. If locking forty thousand pounds past June tenth breaks your "
        "Brooklyn mortgage, tell me right here over plain coffee, we walk upstairs tomorrow and tell Sir Malcolm no, "
        "and we take the fringe annex or walk away clean with zero guilt between us. If your bank can bridge three "
        "months and you want to turn Graham Whitaker's own caution against Alistair Finch, tell me what exact hard "
        'teeth we bolt onto tomorrow morning\'s deed."'
    )
    script147 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS CAFE - LATE AFTERNOON",
        "",
        "5:15 PM BST. Spring drizzle dots the Sloane Square glass. Two plain coffees steam beside Daniel's worn red pencil. Julian leaves his coat pockets empty, facing Daniel across narrow marble.",
        "",
        "JULIAN",
        "Six months ago on Forty-Fourth Street, Daniel, you penciled four words onto page sixty-five after deleting your own tape and taking your union hit without asking for mercy. You do not owe me a second financial sacrifice to prove loyalty to this Co-Op. If locking forty thousand pounds past June tenth breaks your Brooklyn mortgage, tell me right here over plain coffee, we walk upstairs tomorrow and tell Sir Malcolm no, and we take the fringe annex or walk away clean with zero guilt between us. If your bank can bridge three months and you want to turn Graham Whitaker's own caution against Alistair Finch, tell me what exact hard teeth we bolt onto tomorrow morning's deed.",
        "",
        "Daniel rolls his red pencil once between his palms, letting out one dry, unsentimental huff of laughter.",
        "",
        "DANIEL",
        f"""'You knew I would.' Four words in November, and here we are arguing over Charity Commission reserves in Chelsea drizzle. Listen, Julian: I rang my Brooklyn broker Tuesday night after swearing at you on camera. Putting thirty-five hundred dollars down buys a ninety-day rate extension cleanly past September fifteenth, which stings like hell and leaves zero fat in my savings, yet it does not lose my apartment. What made me furious Tuesday was feeling volunteered before anyone asked. {sc("M", "person_or_agent", "npc_daniel", 50, {"emotional": "sharp_cornered_financial_anger -> grounded_unsentimental_resolve", "social_relational": "deepened_peer_trust_after_julian_gave_him_clean_veto_without_guilt"}, "Daniel opened up honestly about his 90-day mortgage extension once Julian gave him full veto with zero guilt-trip")}""",
        "",
        "Daniel taps the red pencil cleanly against a folded café napkin, his playwright's precision snapping back sharp.",
        "",
        "DANIEL",
        "So if we give Graham Whitaker his September fifteenth lock-up tomorrow at eleven-thirty, we do not hand him a blank check. Bolt three reciprocal steel teeth straight into the same deed so his own accountant's brain has to sign it.",
        "",
        "He ticks off three points calmly on his fingers without looking down.",
        "",
        "DANIEL",
        "First: our September deferral activates ONLY if St. Mark clears ninety percent Sunday night to thaw your Clause Four fees, because nobody locks your London savings while Manhattan pays you zero. Second: Royal Court signs Edinburgh's touring indemnity before Friday lunch AND opens its bare boards May eleventh for Hannah's live Open-Stage Showcase before Fiona Campbell with every clean penny wired straight into Barclays escrow. Third: remember Philippa Shaw's six-twenty-two PM download in January? Write an automatic snapback clause: if any Royal Court trustee leaks Co-Op financials outside registered minutes to Mayfair, our lock-up voids back to late May immediately with mandatory Charity Commission notice.",
        "",
        "Hannah Doyle stops briefly beside their table in a damp trench coat, smiling once dryly at the pencil-marked napkin.",
        "",
        "HANNAH",
        "Moira just texted from Edinburgh, boys. Dr. Fiona Campbell agreed to ride south for May eleventh, provided we let her watch an unedited working rehearsal with zero director polish. Finish that deed cleanly; tomorrow morning we lock Whitaker down.",
    ])

    beat147 = {
        "turn_metadata": {
            "beat_id": 147,
            "scene_title": "Four Words and a Ninety-Day Bridge",
            "location_id": "royal_court_cafe",
            "in_world_timestamp": "2027-04-29T16:15:00Z",
            "in_world_day_label": "Thursday, Apr 29, 2027 | 5:15 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 45 minutes",
            "calendar_check": "Advances monotonically +2h 45m from Beat 146 (Thu Apr 29 13:30:00Z -> Thu Apr 29 16:15:00Z; 5:15 PM BST London).",
            "why_cut_here": "Weaves Season 1 (Beat 12's four restored words on page 65) and Season 2 (Beat 106 Philippa Shaw's 6:22 PM portal leak) directly into Julian and Daniel co-authoring the three-tooth Reciprocity Deed as Hannah confirms Dr. Fiona Campbell is coming May 11.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants Daniel's wholly uncoerced truth; Daniel wants real reciprocal teeth protecting Julian's fees, May 11's showcase, and charity-board confidentiality.",
                    "what_if_they_fail": "A weak unilateral lock-up leaves Julian broke if Clause Four stays frozen and lets Finch leak boardroom numbers again.",
                    "why_now": "Evening before Friday 11:30 AM's boardroom deadline, right as Fiona Campbell accepts May 11.",
                },
                "value_charge_flip": "julian_daniel_bond: frayed_by_lockup_resentment -> forged_into_co_authored_three_tooth_deed",
                "active_opposition_and_clock": "Friday 11:30 AM boardroom deadline; Sunday Week 23 Clause Four thaw; May 11 Fiona Campbell inspection; May 15 £90K gate.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Asking a friend to lock £40,000 tests whether Julian truly abandoned subtle guilt-tripping. SHOULD: Offer Daniel a clean exit first so any covenant they sign tomorrow is genuine co-authorship.",
            "pressure_and_dilemma": "Daniel absorbs a real $3,500 personal mortgage-extension cost to stay in the fight, binding Julian to earn back both St. Mark's Clause Four thaw Sunday and Fiona Campbell's trust May 11.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian remains in London through Friday's boardroom vote before flying home for St. Mark's Week 23 close Sunday.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Daniel explicitly conditions their September deferral on St. Mark clearing Week 23 >=90.0% to thaw Clause Four.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Dr. Fiona Campbell agrees to attend May 11 ONLY to inspect an unedited working rehearsal with zero director polish.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Fiona Campbell's zero-director-polish condition aligns squarely with the rotating deputy compact—and raises the stakes if Julian ever slips.",
                },
                {
                    "trigger_id": "trg_lyceum_slot_solvency_escrow_gate",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_tessa", "npc_martha", "npc_moira", "npc_harriet", "npc_sir_malcolm", "npc_alistair", "npc_kenneth", "npc_daniel"],
                    "interaction_or_collision": "May 11's showcase before Fiona Campbell is now the primary clean pathway to close the £42,000 May 15 gap.",
                },
            ],
            "who_knows_what": {
                "npc_daniel": {
                    "knows": [
                        "A $3,500 fee buys his Brooklyn mortgage a 90-day extension past September 15",
                        "Dr. Fiona Campbell agreed to travel south for May 11 on an unedited working-rehearsal condition",
                    ],
                    "falsely_believes": [
                        "Once Whitaker signs tomorrow, Royal Court's side of the May 15 race is purely about winning Fiona Campbell",
                    ],
                    "hides": [
                        "Deep quiet warmth realizing Julian genuinely meant every word of giving him a guilt-free exit",
                    ],
                    "must_not_know": [
                        "That Alistair Finch is already quietly scouting Edinburgh's King's Theatre and Peter Halvorsen as an August counter-strike",
                    ],
                    "nested_tom": [
                        "Daniel believes Whitaker's chartered-accountant ego will actually admire the precision of their three-tooth reciprocity deed",
                    ],
                },
                "npc_hannah": {
                    "knows": [
                        "Moira confirmed Fiona Campbell is coming south for May 11 demanding zero director polish",
                        "Julian and Daniel are drafting a three-tooth reciprocal deed for Graham Whitaker tomorrow",
                    ],
                    "falsely_believes": [
                        "Julian will have zero trouble keeping his hands completely off the rehearsal floor in front of Fiona Campbell",
                    ],
                    "hides": [
                        "Sharp excitement knowing a Glasgow solicitor will appreciate five actors running a bare stage cleanly",
                    ],
                    "must_not_know": [
                        "That May 10's modular-deck jam will provoke an instinctive human slip from Julian right in front of Fiona Campbell",
                    ],
                    "nested_tom": [
                        "Hannah believes Daniel just built the exact legal trap Whitaker cannot refuse",
                    ],
                },
            },
            "cause_and_effect": "Following Beat 146's 24-hour window, Julian gives Daniel a completely guilt-free veto over plain coffee -> Because of that, Daniel reveals his $3,500 mortgage bridge and co-authors three sharp reciprocal teeth (Clause Four thaw condition, May 11 showcase, Philippa Shaw anti-leak snapback) -> Irreversible consequence: Both men lock their deed overnight just as Hannah confirms Dr. Fiona Campbell is coming May 11.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Hugs Julian and says brotherhood conquers all.",
                    "original_chosen_reaction": "Calls out the exact $3,500 sting of his mortgage extension dryly, echoes Beat 12's 'You knew I would,' and immediately writes three surgical legal teeth onto a napkin.",
                    "new_light_reframe": "Shows adult friendship grounded in money, craft, and zero sentimentality.",
                    "voice_fingerprint_check": "Crisp, unsentimental playwright precision ('which stings like hell and leaves zero fat in my savings').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, settled gratitude realizing he no longer uses clever leverage on his own allies—he builds covenants beside them.",
                    "whole_life_pressure": "Needs to finalize the deed with Royal Court's charity solicitor by 10 AM tomorrow before 11:30 boardroom.",
                    "sensory_perceptions": {
                        "sight": "Daniel's neat red pencil marks marching down a folded white café napkin.",
                        "hearing": "Rain tapping steadily on Sloane Square glass.",
                        "touch_and_kinesthetics": "Warm ceramic mug resting between both palms.",
                        "smell": "Wet wool and fresh coffee.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Beat 12 standing beside Claire's callboard as Daniel penciled 'You knew I would.'"],
                    "emotions": {
                        "surface_emotion": "steady_grounded_partnership",
                        "hidden_underlying_emotion": "quiet_respect_for_daniel_absorbing_a_real_financial_bruise",
                    },
                    "needs": ["Get Graham Whitaker and Sir Malcolm to countersign tomorrow's Reciprocity Deed cleanly"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Relief translating swiftly into razor-sharp structural focus.",
                    "whole_life_pressure": "Must wire the $3,500 extension fee to his Brooklyn lender Monday once Week 23 clears.",
                    "sensory_perceptions": {
                        "sight": "Julian sitting completely empty-handed, giving him room to walk away.",
                        "hearing": "Hannah's brisk confirmation that Fiona Campbell is riding south.",
                        "touch_and_kinesthetics": "Wood-grain hexagonal red pencil spinning easy between his fingers.",
                        "smell": "Coffee steam and rain.",
                        "taste": "Black filter coffee.",
                    },
                    "triggered_memories": ["Beat 106 Philippa Shaw calmly admitting she leaked Entry 02-B from Curzon Street."],
                    "emotions": {
                        "surface_emotion": "wry_unsentimental_focus",
                        "hidden_underlying_emotion": "deep_solidarity_with_julian_and_hannah",
                    },
                    "needs": ["Bolt the three reciprocal clauses cleanly into tomorrow's charity deed"],
                    "intentions": "Draft the exact rider language with Gareth Price tonight before 11:30 AM.",
                    "internal_monologue": "Three thousand five hundred bucks is real money, and I am glad Julian did not insult me by pretending otherwise. Now let us see Graham Whitaker argue with three clauses cleaner than his own audit.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Bright, unhurried focus stepping onto St. Mark's porch for Thursday evening's Week 23 performance.",
                    "whole_life_pressure": "Week 23 must clear 90.0% Sunday so Julian's Broadway fees thaw before September's lock-up hits.",
                    "sensory_perceptions": {
                        "sight": "Bright dressing-room mirror bulbs beside Naomi Delgado's cheerful handwritten sticky note on the shared callboard.",
                        "hearing": "Claire calling fifteen minutes to curtain over St. Mark's backstage speaker.",
                        "touch_and_kinesthetics": "Cool linen collar settling over her shoulders.",
                        "smell": "Stage timber dust and hot tea.",
                        "taste": "Warm honey-lemon water.",
                    },
                    "triggered_memories": ["Beat 143 promising Julian they would bury Clause Four Sunday night together."],
                    "emotions": {
                        "surface_emotion": "calm_focused_radiance",
                        "hidden_underlying_emotion": "fierce_resolve_to_lift_week_23_past_93pct_with_naomi_and_rafael",
                    },
                    "needs": ["Hold Thursday evening's full house at peak unforced stillness opposite Rafael"],
                    "intentions": "Step onto Beat 1's worn white spike tape at 8:00 PM EDT and leave zero doubt.",
                    "internal_monologue": "Naomi pushed Wednesday matinee to ninety-two-point-eight. Tonight Rafael and I push it higher so Julian comes home Sunday to thawed fees and zero excuses left in London.",
                    "offscreen_activity": "Performs Thursday night's sold-out Week 23 show at St. Mark alongside Rafael, driving midweek cumulative capacity to 93.0%.",
                },
            ],
        },
        "screenplay_beat": {"script": script147},
        "player_handoff": {
            "active_dilemma": "Daniel backed the three-tooth reciprocal deed and Fiona Campbell accepted May 11 under a strict zero-director-polish condition.",
            "prompt": "Walk back into Royal Court's boardroom Friday at 11:30 AM and plant the September Lock-Up & Open-Stage Reciprocity Deed across Graham Whitaker's desk.",
        },
    }

    # =========================================================================
    # BEAT 148: Fri Apr 30, 2027 - 10:30:00Z (+18h 15m from Beat 147)
    # Royal Court Boardroom, London (11:30 AM BST).
    # PLANTS NEW TRIGGER #1: trg_september_lockup_reciprocity_deed
    # ("The September Lock-Up & Open-Stage Reciprocity Deed").
    # Whitaker respects the ironclad bilateral accounting symmetry and
    # countersigns beside Sir Malcolm, Tessa, Daniel, and Gareth Price!
    # Royal Court executes Edinburgh's touring indemnity immediately.
    # =========================================================================
    p148 = (
        "Eighteen hours later on Friday morning, April 30, at 11:30 AM BST back around Sir Malcolm Aldridge's oak "
        "boardroom table with Tessa Byrne, Daniel, Hannah Doyle, and Equity UK deputy Gareth Price facing Graham "
        "Whitaker and Royal Court's charity solicitor, I lay our three-tooth September Lock-Up and Open-Stage "
        "Reciprocity Deed flat beside Whitaker's spectacles with zero adjectives and pure arithmetic: "
        '"Here is the arithmetic you asked for, Mr. Whitaker, drafted cleanly with Daniel and Gareth. Daniel and I '
        "sign an irrevocable statutory subordination deferring seventy-five thousand pounds of our London recoupment "
        "from late May to September fifteenth, protecting your charity trustees from surcharge, strictly bound to "
        "three reciprocal teeth in the same instrument. One: deferral activates solely if St. Mark clears ninety "
        "percent this Sunday to thaw Clause Four fees so I am not locked destitute. Two: Royal Court executes "
        "Edinburgh's touring indemnity before lunch today and hosts our May eleventh audited Open-Stage Transatlantic "
        "Craft Showcase for Dr. Fiona Campbell with every net pound wired straight into Barclays escrow. Three: if "
        "any trustee circulates Co-Op financials outside registered board minutes to Mayfair intermediaries, this "
        "September lock-up voids automatically back to late May with Charity Commission disclosure, and zero third-"
        'party buyout of our subordinated notes is permitted. Countersign with Sir Malcolm right now?"'
    )
    script148 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - BOARDROOM - LATE MORNING",
        "",
        "11:30 AM BST. Bright spring light crosses polished oak. Julian sets two clean ribbon-bound statutory deeds beside Graham Whitaker's steel spectacles as Sir Malcolm, Tessa, Daniel, Hannah Doyle, and Gareth Price watch levelly.",
        "",
        "JULIAN",
        "Here is the arithmetic you asked for, Mr. Whitaker, drafted cleanly with Daniel and Gareth. Daniel and I sign an irrevocable statutory subordination deferring seventy-five thousand pounds of our London recoupment from late May to September fifteenth, protecting your charity trustees from surcharge, strictly bound to three reciprocal teeth in the same instrument. One: deferral activates solely if St. Mark clears ninety percent this Sunday to thaw Clause Four fees so I am not locked destitute. Two: Royal Court executes Edinburgh's touring indemnity before lunch today and hosts our May eleventh audited Open-Stage Transatlantic Craft Showcase for Dr. Fiona Campbell with every net pound wired straight into Barclays escrow. Three: if any trustee circulates Co-Op financials outside registered board minutes to Mayfair intermediaries, this September lock-up voids automatically back to late May with Charity Commission disclosure, and zero third-party buyout of our subordinated notes is permitted. Countersign with Sir Malcolm right now?",
        "",
        "Graham Whitaker reads every numbered paragraph twice through his spectacles, then sets his fountain pen cleanly onto Clause Three with one thin, genuine smile of professional approval.",
        "",
        "WHITAKER",
        f"""Zero secret note buyouts, automatic snapback if anyone repeats Philippa Shaw's portal indiscretion, and trustee solvency shielded through September fifteenth. Now THAT is statutory drafting, Mr. Kaczmarek. Exceptions strictly certified structural venue force majeure or unanimous written release by yourself, Daniel, and our Audit Chair. I countersign cleanly at eleven-thirty-seven AM, and Finance clears Edinburgh's touring indemnity immediately. {sc("N", "rule_or_effect", "trg_september_lockup_reciprocity_deed", 100, {"name": "The September Lock-Up & Open-Stage Reciprocity Deed", "activation_status": "active", "condition": "Defers Julian's £35,000 and Daniel's £40,000 Royal Court recoupment from late May until September 15, 2027 to clear Edinburgh's charity touring indemnity on three binding reciprocal terms: (1) activates strictly contingent on St. Mark clearing Week 23 >=90.0% Sunday May 2 to thaw Clause Four fees, (2) binds Royal Court to execute Edinburgh's indemnity immediately and host the audited May 11 Open-Stage Transatlantic Craft Showcase for Dr. Fiona Campbell with 100% of net proceeds wired into Barclays escrow, and (3) any trustee leaking confidential Co-Op financials outside registered board minutes automatically voids the September deferral back to late May with mandatory Charity Commission filing.", "exceptions": ["Certified Royal Court structural force majeure closure", "Unanimous written release signed by Julian, Daniel, and Royal Court's Audit Chair"], "hard_invariants": ["Forbids any secret third-party commercial buyout of Julian's or Daniel's subordinated recoupment notes, preventing Mayfair capital from laundering their sacrifice"], "intensity_driver": "75k_september_15_deferral_and_anti_leak_snapback_bound_to_week_23_thaw_and_may_11_showcase", "cooldown_or_timer_hours": 3312.0}, "Ratified September Lock-Up & Open-Stage Reciprocity Deed clearing Royal Court's Edinburgh indemnity", trigger_id="trg_september_lockup_reciprocity_deed", targets=["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"])}""",
        "",
        "Sir Malcolm signs Royal Court's touring indemnity beside Tessa Byrne, stamping the charity seal in crisp blue ink.",
        "",
        "SIR MALCOLM",
        f"""Indemnity executed and scanned straight to Moira MacLeod and Harriet Benton before noon. Well fought, Graham; well drafted, Daniel and Julian. {sc("W", "grp_production_equity", "grp_production_equity", 75, {"alert_level": "royal_court_edinburgh_indemnity_signed_week_23_and_may_11_showcase_live", "resources": "48k_verified_vs_90k_may_15_gate_indemnity_unlocked_via_september_15_reciprocity_deed"}, "Royal Court executed Edinburgh's touring indemnity after ratifying the September Reciprocity Deed")}""",
        "",
        "GARETH",
        "Logged in Equity UK open minutes at eleven-thirty-nine AM. Notice also: Broadway's Thursday night tally just hit my phone from Greg Okafor. Ninety-three percent cumulative heading into the weekend.",
        "",
        "HANNAH",
        "Fly straight back to New York tonight, Julian. Bury Clause Four Sunday night, hand Week Three Deputy cleanly to Rafael, and get back to Sloane Square before Fiona Campbell walks through our doors.",
    ])

    beat148 = {
        "turn_metadata": {
            "beat_id": 148,
            "scene_title": "The Reciprocity Deed",
            "location_id": "royal_court_boardroom",
            "in_world_timestamp": "2027-04-30T10:30:00Z",
            "in_world_day_label": "Friday, Apr 30, 2027 | 11:30 AM BST",
        },
        "author_simulation": {
            "time_step_duration": "18 hours 15 minutes",
            "calendar_check": "Advances monotonically +18h 15m from Beat 147 (Thu Apr 29 16:15:00Z -> Fri Apr 30 10:30:00Z; 11:30 AM BST London).",
            "why_cut_here": "Plants New Trigger #1 (trg_september_lockup_reciprocity_deed), breaks the Finance Committee deadlock cleanly by turning Graham Whitaker into a scrupulous ally of open accounting, and unlocks Royal Court's Edinburgh touring indemnity with 15 days to May 15.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Daniel want Whitaker's signature releasing Edinburgh's indemnity; Whitaker wants statutory charity-reserve protection without looking like Finch's tool.",
                    "what_if_they_fail": "Missing Friday's indemnity lock stalls Moira's May 11 showcase and seals May 15 failure.",
                    "why_now": "Friday 11:30 AM boardroom deadline, 48 hours before Sunday's Week 23 Clause Four verdict in New York.",
                },
                "value_charge_flip": "finance_committee_blockade: crippling_stall -> converted_into_anti_leak_reciprocity_shield",
                "active_opposition_and_clock": "Sunday May 2 Week 23 Clause Four close; May 11 Open-Stage Showcase; May 15 £90K gate (15 days left, £42K short).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Alistair Finch expected Whitaker's caution to stall Royal Court past May 15. SHOULD: Bind Whitaker's fiduciary integrity into a symmetrical covenant that unlocks Edinburgh while freezing out Mayfair leaks.",
            "pressure_and_dilemma": "Julian and Daniel lock £75,000 of personal capital until September 15 (costing Daniel $3,500 in mortgage fees and keeping Julian lean all summer) in order to buy a clean shot at May 11 and May 15.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian flies back to New York tonight to meet Simone for Sunday's Week 23 close.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "St. Mark sits at 93.0% cumulative heading into the weekend; Sunday's >=90.0% close simultaneously thaws Clause Four AND activates trg_september_lockup_reciprocity_deed.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Royal Court's executed touring indemnity clears the legal runway for May 11's Open-Stage Showcase.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Hannah Doyle prepares to pass Week 2 Deputy cleanly to Rafael Monday morning.",
                },
                {
                    "trigger_id": "trg_lyceum_slot_solvency_escrow_gate",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_tessa", "npc_martha", "npc_moira", "npc_harriet", "npc_sir_malcolm", "npc_alistair", "npc_kenneth", "npc_daniel"],
                    "interaction_or_collision": "Indemnity signed and scanned to Moira and Harriet; £42,000 gap remains live with 15 days to May 15.",
                },
            ],
            "who_knows_what": {
                "npc_whitaker": {
                    "knows": [
                        "Julian and Daniel locked £75,000 until September 15 contingent on Sunday's Clause Four thaw, with an anti-leak snapback clause",
                        "Royal Court's Edinburgh touring indemnity is legally executed and scanned to Moira and Harriet",
                    ],
                    "falsely_believes": [
                        "Alistair Finch will back off Royal Court's flank now that the indemnity is signed",
                    ],
                    "hides": [
                        "Genuine professional satisfaction admiring a watertight charity covenant",
                    ],
                    "must_not_know": [
                        "That Finch is already preparing an August King's Theatre Edinburgh counter-strike",
                    ],
                    "nested_tom": [
                        "Whitaker believes Julian Kaczmarek is far sharper with statutory governance than Mayfair gossip claimed",
                    ],
                },
                "npc_sir_malcolm": {
                    "knows": [
                        "Both Finance and the Co-Op ratified trg_september_lockup_reciprocity_deed cleanly",
                        "St. Mark sits at 93.0% cumulative entering the weekend",
                    ],
                    "falsely_believes": [
                        "Clearing £90,000 on May 15 will end Alistair Finch's Edinburgh interference permanently",
                    ],
                    "hides": [
                        "Quiet pride watching his fractured January board vote unite around clean charity law",
                    ],
                    "must_not_know": [
                        "That Finch is about to book King's Theatre four blocks from the Royal Lyceum",
                    ],
                    "nested_tom": [
                        "Sir Malcolm believes Moira MacLeod and Fiona Campbell will be deeply impressed by today's indemnity execution",
                    ],
                },
            },
            "cause_and_effect": "Following Beat 147's cafe co-drafting, Julian and Daniel present the three-tooth September Reciprocity Deed to Graham Whitaker -> Because of that, Whitaker respects the clean statutory symmetry and countersigns alongside Sir Malcolm -> Irreversible consequence: New Trigger #1 locks £75K until September 15 while immediately executing Royal Court's Edinburgh touring indemnity.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_whitaker",
                    "obvious_cliche_reaction": "Grumbles darkly and storms out vowing revenge.",
                    "original_chosen_reaction": "Breaks into a thin, genuine chartered accountant's smile at Clause Three's Philippa Shaw anti-leak snapback and countersigns on the spot.",
                    "new_light_reframe": "Rewards Julian's strategic discipline with an earned institutional pivot rooted in character truth.",
                    "voice_fingerprint_check": "Crisp City legal-accounting praise ('Now THAT is statutory drafting, Mr. Kaczmarek').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear, sharp steadiness feeling the real weight of locking £35,000 until September yet knowing it bought clean daylight.",
                    "whole_life_pressure": "Evening Heathrow flight back to JFK ahead of Sunday's Week 23 Clause Four verdict.",
                    "sensory_perceptions": {
                        "sight": "Sir Malcolm's blue charity seal pressing crisp onto Edinburgh's touring indemnity.",
                        "hearing": "Gareth reading 93.0% cumulative Broadway capacity off Greg Okafor's text.",
                        "touch_and_kinesthetics": "Dry fountain-pen grip releasing cleanly onto the oak.",
                        "smell": "Fresh ink and Chelsea spring air.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 140 signing May 15's two-edged gate across this exact oak table one week ago."],
                    "emotions": {
                        "surface_emotion": "composed_earned_resolve",
                        "hidden_underlying_emotion": "eager_pull_to_get_back_to_simone_and_st_mark_sunday",
                    },
                    "needs": ["Watch St. Mark clear Week 23 >=90.0% Sunday to thaw Clause Four and activate the Reciprocity Deed cleanly"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_whitaker",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp satisfaction watching a hostile stalemate turn into textbook governance.",
                    "whole_life_pressure": "Board lunch starts in twenty minutes before his afternoon audit.",
                    "sensory_perceptions": {
                        "sight": "Three neatly numbered reciprocal clauses sitting cleanly above Daniel's and Julian's ink.",
                        "hearing": "Sir Malcolm's rare warm approval.",
                        "touch_and_kinesthetics": "Smooth fountain-pen nib gliding across heavy bond paper.",
                        "smell": "Polish and fresh stationery.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Monday afternoon opening Finch's solicitor memo and disliking its subtle pressure."],
                    "emotions": {
                        "surface_emotion": "cool_professional_approval",
                        "hidden_underlying_emotion": "quiet_pleasure_slamming_the_door_on_mayfair_leaks",
                    },
                    "needs": ["File the signed deed cleanly with the Charity Commission compliance log"],
                    "intentions": "Send Finch's City solicitors a two-line polite acknowledgment confirming Royal Court's indemnity is executed.",
                    "internal_monologue": "Well played, Kaczmarek. My trustees are shielded through September fifteenth, and Alistair Finch's solicitors will find zero crack left in this Finance Committee.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_moira",
                    "entity_type": "human",
                    "unconscious_effects": "Energized Scottish pragmatism receiving Royal Court's executed indemnity scan ahead of noon.",
                    "whole_life_pressure": "Booking Fiona Campbell's King's Cross rail tickets and briefing her patronage chair.",
                    "sensory_perceptions": {
                        "sight": "Sir Malcolm's blue seal glowing crisp on her Edinburgh monitor.",
                        "hearing": "Wind rattling sash glass along George Street.",
                        "touch_and_kinesthetics": "Clicking her pen twice while forwarding the PDF to Dr. Fiona Campbell.",
                        "smell": "Scottish rain and strong coffee.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Beat 139 kneeling on Royal Court's bare timber touching Naomi and Simone's chalk line."],
                    "emotions": {
                        "surface_emotion": "brisk_focused_momentum",
                        "hidden_underlying_emotion": "genuine_hope_this_company_actually_beats_may_15",
                    },
                    "needs": ["Confirm Fiona Campbell's exact May 11 open-rehearsal terms with Tessa and Hannah"],
                    "intentions": "Email Fiona Campbell's stark zero-director-intervention caveat straight to Tessa and Nadia's press desk.",
                    "internal_monologue": "Indemnity signed before noon, Finance united, and forty-two thousand pounds left in fifteen days. Wait until they read Fiona Campbell's exact note for May eleventh.",
                    "offscreen_activity": "Receives Royal Court's executed touring indemnity and transmits Dr. Fiona Campbell's formal May 11 open-working-rehearsal attendance notice.",
                },
            ],
        },
        "screenplay_beat": {"script": script148},
        "player_handoff": {
            "active_dilemma": "Royal Court's Edinburgh indemnity is signed under trg_september_lockup_reciprocity_deed, contingent on St. Mark clearing Week 23 >=90.0% Sunday May 2.",
            "prompt": "Return to St. Mark's mezzanine lounge Sunday evening for Week 23's audited close and Clause Four's decisive verdict.",
        },
    }

    return [(p145, beat145), (p146, beat146), (p147, beat147), (p148, beat148)]


def build_chunk_12_part_b() -> list[tuple[str, dict[str, Any]]]:
    """Beats 149-152: Week 23 93.2% Clause Four Thaw, Grove Street Soft-Erotic Parity, Dawn Fiona Campbell Caveat, Week 3 Deputy Rafael vs Callum Friction."""

    # =========================================================================
    # BEAT 149: Sun May 2, 2027 - 21:40:00Z (+2d 11h 10m from Beat 148)
    # St. Mark Mezzanine Lounge, NYC (5:40 PM EDT / 10:40 PM BST London).
    # LIVE TRIGGER COLLISION: Week 23 closes at 93.2% under locked 4/4 parity!
    # (Week 22 = 91.8% + Week 23 = 93.2% -> TWO consecutive weeks >=90.0%!)
    # Clause Four THAWS cleanly Monday morning (Julian's & Martha's Broadway
    # fees resume!), simultaneously activating trg_september_lockup_reciprocity_deed
    # (locking Julian's £35K & Daniel's £40K until Sept 15) and adding £4,500
    # clean Broadway surplus to Barclays escrow (£48,000 -> £52,500; £37,500
    # short with 13 days to May 15). Hannah hands Week 3 Deputy cleanly to Rafael!
    # =========================================================================
    p149 = (
        "Two and a half days later on Sunday evening, May 2, at 5:40 PM EDT inside St. Mark's mezzanine lounge "
        "minutes after Sunday matinee bows, sitting beside Simone, Naomi Delgado, Rafael, Martha Rosen, Claire, and "
        "Greg Okafor with Royal Court connected live from London, I watch Greg stamp Week Twenty-Three's audited "
        "Broadway ledger at ninety-three-point-two percent under our locked four-and-four co-lead split, completing "
        "two straight weeks above ninety percent to thaw Clause Four cleanly AND activate Friday's September "
        "Reciprocity Deed in London. Seeing verified Edinburgh escrow tick up by four thousand five hundred clean "
        "Broadway surplus pounds to fifty-two thousand five hundred with thirteen days left until May fifteenth, I "
        "nod once across both rooms as Hannah Doyle passes the rotating deputy gavel cleanly to Rafael: "
        '"Ninety-one-point-eight last Sunday, ninety-three-point-two tonight, four evenings for Simone, four shows '
        "for Naomi, zero flash codes, and Clause Four thaws cleanly at nine AM tomorrow. Greg and Gareth, log both "
        "triggers on the exact same line: Martha's and my Broadway fees resume tomorrow morning, which legally "
        "activates Daniel's and my September fifteenth London recoupment lock-up under Graham Whitaker's deed so "
        "Royal Court's Edinburgh indemnity stands ironclad. Four thousand five hundred pounds of audited surplus "
        "lifts Barclays escrow to fifty-two thousand five hundred, leaving thirty-seven thousand five hundred clean "
        "pounds to close in thirteen days. Rafael takes the Week Three Deputy gavel tomorrow morning, and Thursday "
        'we link Beat One\'s white spike tape straight to Sloane Square to sharpen our ninety-second deck shift."'
    )
    script149 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - EARLY EVENING",
        "",
        "5:40 PM EDT. Late afternoon light hits the walnut table. Greg Okafor stamps Week Twenty-Three's 93.2% sheet beside Julian, Simone, Naomi Delgado, Rafael, Martha, and Claire as Tessa, Daniel, Hannah, Callum, and Gareth watch live from London.",
        "",
        "GREG",
        f"""Audited Week Twenty-Three close at St. Mark: ninety-three-point-two percent paid capacity across four shows by Naomi Delgado and four evenings by Simone Baptiste, zero discounting. Two consecutive weeks above ninety-point-zero verified at five-forty-one PM. Clause Four fee suspension lifts automatically Monday at nine AM. {sc("N", "rule_or_effect", "trg_transatlantic_coop_guild_charter", 75, {"intensity_level": "clause_four_fee_freeze_thawed_cleanly_after_91_8pct_and_93_2pct_consecutive_weeks"}, "St. Mark closed Week 23 at 93.2%, completing two consecutive >=90% weeks and thawing Clause Four fees", trigger_id="trg_transatlantic_coop_guild_charter")}""",
        "",
        "Martha Rosen lets out one crisp, unvarnished exhale, resting both palms flat over her ledger.",
        "",
        "MARTHA",
        f"""Thank God. Producer and director fees resume tomorrow morning, my landlord gets paid Tuesday, and post-floor surplus clears four thousand five hundred audited pounds straight into Barclays Edinburgh escrow. That puts us at fifty-two thousand five hundred verified against May fifteenth's ninety thousand: thirty-seven thousand five hundred short with thirteen days on the clock. {sc("W", "grp_production_equity", "grp_production_equity", 50, {"resources": "52500_verified_vs_90000_may_15_gate_37500_short_with_13_days_left_clause_four_thawed"}, "Week 23 Broadway surplus added £4,500 to escrow (£52,500 verified vs £90,000 May 15 gate)")}""",
        "",
        "JULIAN",
        "Ninety-one-point-eight last Sunday, ninety-three-point-two tonight, four evenings for Simone, four shows for Naomi, zero flash codes, and Clause Four thaws cleanly at nine AM tomorrow. Greg and Gareth, log both triggers on the exact same line: Martha's and my Broadway fees resume tomorrow morning, which legally activates Daniel's and my September fifteenth London recoupment lock-up under Graham Whitaker's deed so Royal Court's Edinburgh indemnity stands ironclad. Four thousand five hundred pounds of audited surplus lifts Barclays escrow to fifty-two thousand five hundred, leaving thirty-seven thousand five hundred clean pounds to close in thirteen days. Rafael takes the Week Three Deputy gavel tomorrow morning, and Thursday we link Beat One's white spike tape straight to Sloane Square to sharpen our ninety-second deck shift.",
        "",
        "GARETH (ON SCREEN)",
        f"""Equity UK certifies Condition One satisfied at ten-forty-four London time. Julian's thirty-five thousand and Daniel's forty thousand lock cleanly through September fifteenth, and Graham Whitaker's anti-leak snapback stands live. {sc("N", "rule_or_effect", "trg_september_lockup_reciprocity_deed", 75, {"intensity_level": "condition_one_satisfied_75k_locked_through_september_15_edinburgh_indemnity_ironclad"}, "Week 23 Clause Four thaw activated the September 15 £75K recoupment deferral cleanly", trigger_id="trg_september_lockup_reciprocity_deed")}""",
        "",
        "HANNAH (ON SCREEN)",
        "Week Two Deputy closes cleanly in Chelsea. Your gavel tomorrow morning, Rafael. Make sure Callum remembers Broadway actors can hit a ninety-second shift without tripping over our chair.",
        "",
        "RAFAEL",
        f"""Gavel accepted, Hannah. Thursday at noon New York, five o'clock London, both stages live on the clock. {sc("M", "person_or_agent", "npc_rafael", 50, {"social_relational": "assumed_week_three_rotating_lead_deputy_gavel_from_hannah_doyle", "emotional": "easy_veteran_command -> charged_focused_leadership"}, "Rafael took over Week 3 Rotating Lead Actor Deputy cleanly from Hannah Doyle")}""",
        "",
        "SIMONE",
        "And tonight is dark-day eve, everybody. Leave thirty-seven thousand five hundred on Martha's table until tomorrow morning.",
    ])

    beat149 = {
        "turn_metadata": {
            "beat_id": 149,
            "scene_title": "Ninety-Three Point Two: Clause Four Thaws",
            "location_id": "st_mark_mezzanine_lounge",
            "in_world_timestamp": "2027-05-02T21:40:00Z",
            "in_world_day_label": "Sunday, May 2, 2027 | 5:40 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 11 hours 10 minutes",
            "calendar_check": "Advances monotonically +2d 11h 10m from Beat 148 (Fri Apr 30 10:30:00Z -> Sun May 2 21:40:00Z; 5:40 PM EDT NYC / 10:40 PM BST London).",
            "why_cut_here": "Collides Clause Four, trg_september_lockup_reciprocity_deed, trg_five_lead_deputy_rotation_compact, and trg_lyceum_slot_solvency_escrow_gate in one decisive Sunday audit: 93.2% thaws Broadway fees, locks £75K to Sept 15, moves escrow to £52,500 (£37.5K short), and rotates the Deputy gavel to Rafael.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian, Martha, and Daniel need Week 23 >=90.0% from St. Mark's audited sheet to thaw Clause Four and legally activate Royal Court's September Reciprocity Deed.",
                    "what_if_they_fail": "Missing 90.0% keeps Julian broke, voids Condition One of Whitaker's deed, and stalls Royal Court's indemnity.",
                    "why_now": "Sunday May 2 5:40 PM EDT audit close, 13 days left before May 15's £90,000 Lyceum cutoff.",
                },
                "value_charge_flip": "broadway_solvency: frozen_at_zero_fees -> thawed_at_93_2pct_yet_37_5k_short_and_75k_locked_to_september",
                "active_opposition_and_clock": "13 days to May 15 £90K gate (£37,500 short); May 11 Fiona Campbell working showcase; June 15 £240K gate.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Winning 93.2% under 4/4 parity proves shared co-lead billing works, yet simultaneously triggers the September 15 lock-up on £75,000 while leaving £37,500 to raise in 13 days. SHOULD: Honor every rule transparently and hand Week 3 leadership squarely to Rafael.",
            "pressure_and_dilemma": "Relief at thawed Broadway fees comes paired with irreversible summer illiquidity on Julian's and Daniel's £75K and a razor-thin 13-day sprint.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone invokes dark-day eve cleanly to leave the £37.5K ledger on Martha's table before heading to Grove Street.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Week 22 (91.8%) + Week 23 (93.2%) legally thaw Clause Four Monday 9:00 AM while open-ledger charter stays permanently active.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Broadway surplus adds £4,500 toward the £240K June 15 gate as Rafael prepares Thursday's transatlantic modular-deck drill.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Week 2 Deputy Hannah Doyle passes the rotating gavel cleanly to Week 3 Deputy Rafael.",
                },
                {
                    "trigger_id": "trg_lyceum_slot_solvency_escrow_gate",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_tessa", "npc_martha", "npc_moira", "npc_harriet", "npc_sir_malcolm", "npc_alistair", "npc_kenneth", "npc_daniel"],
                    "interaction_or_collision": "Escrow rises from £48,000 to £52,500 (£37,500 short with 13 days left to May 15).",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Condition One satisfied by Week 23's 93.2% close; £75K recoupment is now legally deferred through September 15.",
                },
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": [
                        "St. Mark closed Week 23 at 93.2%, thawing Clause Four Monday 9:00 AM",
                        "Barclays escrow now holds £52,500 vs £90,000 with 13 days left",
                    ],
                    "falsely_believes": [
                        "Ronald Weiss might soften his £45,000 cap once he sees two straight weeks over 91%",
                    ],
                    "hides": [
                        "Huge personal relief knowing her office landlord gets paid Tuesday without touching reserves",
                    ],
                    "must_not_know": [
                        "That Weiss will stay completely rigid at £45,000 tomorrow morning",
                    ],
                    "nested_tom": [
                        "Martha believes Naomi and Simone just proved 4/4 parity is Broadway gold",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "He holds the Week 3 Rotating Lead Actor Deputy gavel starting Monday morning",
                        "Thursday's transatlantic link must nail the 90-second modular deck shift ahead of May 11",
                    ],
                    "falsely_believes": [
                        "Callum Reid will smoothly accept his timing adjustments over video Thursday",
                    ],
                    "hides": [
                        "Quiet physical ache in his right knee from carrying eight weekly performances across two distinct rhythms",
                    ],
                    "must_not_know": [
                        "That Alistair Finch's office is already reviewing his Broadway notices alongside Peter Halvorsen's King's Theatre shortlist",
                    ],
                    "nested_tom": [
                        "Rafael believes earning Week 3 Deputy gives him real leadership weight across both cities",
                    ],
                },
            },
            "cause_and_effect": "Following Beat 148's Reciprocity Deed, St. Mark closes Week 23 at 93.2% under 4/4 parity -> Because of that, Clause Four thaws cleanly, £75K locks to September 15, escrow rises to £52,500, and Rafael takes Week 3 Deputy -> Irreversible consequence: Thirteen days remain to bridge £37,500 through May 11's showcase and Fiona Campbell.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Pops champagne and declares all money troubles over.",
                    "original_chosen_reaction": "Names her office landlord Tuesday rent first, then immediately counts down the exact £37,500 remaining in 13 days.",
                    "new_light_reframe": "Keeps the victory grounded, dry, and sharply focused on the steep wall still ahead.",
                    "voice_fingerprint_check": "Crisp Manhattan producer realism ('my landlord gets paid Tuesday... thirty-seven thousand five hundred short').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet exhalation knowing his checkbook breathes again Monday even while £35,000 stays sealed in London through September.",
                    "whole_life_pressure": "Heading downtown to Grove Street with Simone on dark-day eve before Monday's morning emails hit.",
                    "sensory_perceptions": {
                        "sight": "Greg Okafor's neat ink circling 93.2% right beside Simone's smiling eyes.",
                        "hearing": "Rafael accepting Hannah's gavel across five time zones.",
                        "touch_and_kinesthetics": "Warm wool cuff brushing the walnut edge as he stands.",
                        "smell": "St. Mark afternoon coffee and warm May air through the cracked transom.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 132 staring at 89.1% three weeks ago while Martha shouted about May utility bills."],
                    "emotions": {
                        "surface_emotion": "steady_grounded_relief",
                        "hidden_underlying_emotion": "warm_pull_toward_simone_on_grove_street_tonight",
                    },
                    "needs": ["Leave May 15 cleanly on the walnut table and meet Simone unarmored on Grove Street"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Bright, keen competitive pride stepping into Week 3 Deputy after watching Naomi and Hannah set a sharp standard.",
                    "whole_life_pressure": "Ice pack waiting in his dressing room for a sore right knee after Sunday's matinee.",
                    "sensory_perceptions": {
                        "sight": "Hannah grinning dryly on the Chelsea monitor.",
                        "hearing": "Naomi tapping two knuckles lightly on the table in quiet approval.",
                        "touch_and_kinesthetics": "Dull stiffness behind his right kneecap when he shifts weight.",
                        "smell": "Stage sweat and fresh espresso.",
                        "taste": "Cold water.",
                    },
                    "triggered_memories": ["Beat 66 bristles turning into genuine partnership with Naomi on Beat 1's white spike tape."],
                    "emotions": {
                        "surface_emotion": "confident_dry_energy",
                        "hidden_underlying_emotion": "fierce_determination_not_to_let_exhaustion_slow_his_week_three_gavel",
                    },
                    "needs": ["Prepare a razor-clean 90-second modular deck plan for Thursday's transatlantic run"],
                    "intentions": "Ice his knee tonight and map the lighting transition with Claire Tuesday afternoon.",
                    "internal_monologue": "Ninety-three-point-two across both leads, and now the gavel hits my hand. Callum thinks bare timber in London is tough? Wait until we tie both stages together Thursday on the stopwatch.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_fiona",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp Scottish skepticism honed across twenty years of Glasgow commercial law.",
                    "whole_life_pressure": "Caledonian Arts Trust emergency sub-committee convenes Thursday May 13 to finalize summer grants.",
                    "sensory_perceptions": {
                        "sight": "Kenneth Hargrave's clarification letter resting beside Sir Malcolm's executed indemnity PDF on her New Town desk.",
                        "hearing": "Edinburgh rain ticking softly against Georgian glass.",
                        "touch_and_kinesthetics": "Fountain pen poised over her draft email to Moira MacLeod.",
                        "smell": "Peat-warm study air and black tea.",
                        "taste": "Strong Scottish tea.",
                    },
                    "triggered_memories": ["Watching two sleek London charity directors pitch glossy PR decks while hiding backstage dysfunction."],
                    "emotions": {
                        "surface_emotion": "cool_forensic_skepticism",
                        "hidden_underlying_emotion": "genuine_curiosity_whether_this_coop_actually_walks_its_open_ledger_talk",
                    },
                    "needs": ["Test whether Julian Kaczmarek's ensemble truly governs itself when nobody polishes the room"],
                    "intentions": "Send Moira MacLeod her strict May 11 condition: zero gala speeches, one unedited working rehearsal with zero director intervention.",
                    "internal_monologue": "Alistair Finch tried to hide a boycott under Martin Hargrave's name, which earns him zero favours from me. Still, I do not write Scottish trust cheques for clever New York directors either. Show me an unpolished room on May eleventh and we shall see.",
                    "offscreen_activity": "Drafts her strict May 11 working-rehearsal terms and sends them to Moira MacLeod and Nadia Osei's London inquiry desk ahead of Monday morning.",
                },
            ],
        },
        "screenplay_beat": {"script": script149},
        "player_handoff": {
            "active_dilemma": "Clause Four thaws Monday and Royal Court's indemnity locks cleanly, yet £75K is now locked until September 15 and £37,500 remains before May 15.",
            "prompt": "Step inside Simone's Grove Street walk-up Sunday night under trg_offstage_parity_vow and take one honest, unguarded evening before Monday's emails hit.",
        },
    }

    # =========================================================================
    # BEAT 150: Mon May 3, 2027 - 01:30:00Z (+3h 50m from Beat 149; 9:30 PM EDT Sun May 2)
    # Simone's Grove Street Walk-Up, NYC.
    # CONSENSUAL ADULT INTIMACY #1 (50% non-graphic soft-erotic literary prose
    # -> 50% crisp HBO FADE TO BLACK cutting directly into Beat 151 morning!).
    # Strictly consenting adults (Simone 28, Julian 34); Beat 64 brass key
    # callback; zero stock clichés, zero "bare [body]", zero em-dashes!
    # =========================================================================
    p150 = (
        "Nearly four hours later on Sunday night, May 2, at 9:30 PM EDT inside Simone's warm fourth-floor Grove Street "
        "walk-up after sharing quiet bowls of pasta downtown with zero phones on the table, I set her ordinary Beat "
        "Sixty-Four spare brass key neatly into the stoneware dish beside the front door and leave my wool jacket over "
        "the chair without carrying a single London deed past the lock. Crossing into the amber kitchen lamplight where "
        "she stands beside the open May window in a soft ivory silk camisole and loose dark trousers, I honor our "
        "Offstage Parity Rule cleanly by handing her the unvarnished truth of my evening before taking her in my arms: "
        '"Keys in the bowl, phone dead in my coat, and zero spreadsheets allowed in here until seven-fifteen tomorrow '
        "morning. Still, because I promised never to wear stoic armor inside your door, take one honest sentence "
        "first: locking thirty-five thousand pounds until September fifteenth made my stomach drop for ten minutes on "
        "Thursday, and watching you and Naomi smash ninety-three-point-two tonight made every penny worth it. Now "
        'leave London on the landing and come close to me, Simone."'
    )
    script150 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - NIGHT",
        "",
        "9:30 PM EDT. Soft May air drifts through tall open windows. Julian drops Simone's ordinary spare brass key cleanly into the hallway dish and crosses into warm amber lamplight where Simone waits in an ivory silk camisole.",
        "",
        "JULIAN",
        "Keys in the bowl, phone dead in my coat, and zero spreadsheets allowed in here until seven-fifteen tomorrow morning. Still, because I promised never to wear stoic armor inside your door, take one honest sentence first: locking thirty-five thousand pounds until September fifteenth made my stomach drop for ten minutes on Thursday, and watching you and Naomi smash ninety-three-point-two tonight made every penny worth it. Now leave London on the landing and come close to me, Simone.",
        "",
        "Simone smiles slowly, warm and wholly unguarded, stepping smoothly inside the circle of his arms to rest both hands flat against his linen shirt over his ribs.",
        "",
        "SIMONE",
        f"""Ninety-three-point-two with four shows each, zero shortcuts, and you actually told me your stomach dropped without dressing it up like a strategy lecture. Look how far we walked since November rain, Julian. Right now your fees thaw in twelve hours, your keys are in my dish, and nobody in Mayfair or Sloane Square gets one second of tonight. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "luminous_unhurried_intimacy -> deeply_grounded_sensual_closeness", "social_relational": "honored_offstage_parity_fully_celebrating_clause_four_thaw_without_armor"}, "Simone met Julian's unarmored candor on Grove Street under Offstage Parity")}""",
        "",
        "She slides her warm fingers gently along the nape of his neck and lifts her mouth cleanly to his. His kiss answers slow, steady, and deep, lips parting warm as his palms settle firm along the soft curve of her waist.",
        "",
        "SIMONE",
        "Stay right there. No hurry, no five-hour flights, just your mouth warm against my skin.",
        "",
        "Julian's lips glide softly from the corner of her mouth along her heated jaw down to the quiet pulse below her ear and across her smooth collarbone. Her breath warms softly against his cheek as her fingertips slip open the top buttons of his linen shirt, tracing heated skin over his chest without haste.",
        "",
        "SIMONE",
        f"""Right there, Julian. Keep your hands steady on me and let the whole week fall off outside that window. Come inside with me now. {sc("M", "person_or_agent", "pc_julian", 50, {"emotional": "razor_act_one_cliffhanger_resolve -> deeply_settled_unguarded_closeness", "location": "simone_apartment"}, "Julian met Simone in unhurried consensual adult parity ahead of Monday's reckoning")}""",
        "",
        "Warm palms slide gently along the smooth silk over her shoulders as she kisses him unhurriedly once more beside the dim doorway and draws him cleanly into the shadowed bedroom, easing the door shut.",
        "",
        "FADE TO BLACK.",
    ])

    beat150 = {
        "turn_metadata": {
            "beat_id": 150,
            "scene_title": "Keys in the Stoneware Dish",
            "location_id": "simone_apartment",
            "in_world_timestamp": "2027-05-03T01:30:00Z",
            "in_world_day_label": "Sunday, May 2, 2027 | 9:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 50 minutes",
            "calendar_check": "Advances monotonically +3h 50m from Beat 149 (Sun May 2 21:40:00Z -> Mon May 3 01:30:00Z; 9:30 PM EDT Sunday May 2 in NYC).",
            "why_cut_here": "Delivers earned consensual adult intimacy #1 (50% non-graphic soft-erotic literary prose paired with 50% crisp HBO fade-to-black), honoring trg_offstage_parity_vow and Beat 64's brass key before Monday dawn's sharp Edinburgh caveat.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants one wholly unarmored night off the transatlantic clock with Simone; Simone wants him genuinely present without stoic director armor.",
                    "what_if_they_fail": "Bringing spreadsheets or stoic polish inside Grove Street violates trg_offstage_parity_vow and erodes genuine belonging.",
                    "why_now": "Sunday night dark-day eve immediately after Clause Four thaws at 93.2% and £35K locks to September 15.",
                },
                "value_charge_flip": "intimate_parity: strained_by_months_of_cash_crisis -> luminous_unhurried_adult_closeness",
                "active_opposition_and_clock": "Monday 7:15 AM morning reckonings; 13 days to May 15's £90,000 Lyceum gate.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Living under constant institutional siege tempts Julian to perform stoic invulnerability even with Simone. SHOULD: Drop all armor inside Grove Street so love stays genuine mutual parity rather than guarded performance.",
            "pressure_and_dilemma": "Even in victory, Julian carries real financial vulnerability through September 15; admitting it cleanly deepens closeness before Monday's next complication hits.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Honored completely: Beat 64 brass key placed cleanly, zero stage cues, total adult emotional parity.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Clause Four officially lifts at 9:00 AM tomorrow morning; left outside the bedroom door tonight.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Suspended off the clock tonight ahead of Rafael's Week 3 Deputy work starting Monday.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Zero private coaching or rehearsal talk occurs inside Grove Street.",
                },
                {
                    "trigger_id": "trg_lyceum_slot_solvency_escrow_gate",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_tessa", "npc_martha", "npc_moira", "npc_harriet", "npc_sir_malcolm", "npc_alistair", "npc_kenneth", "npc_daniel"],
                    "interaction_or_collision": "13 days and £37,500 wait past sunrise; deliberately set aside tonight.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Julian names his quiet Thursday fear over the September 15 lock-up honestly without spiraling into strategy.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian felt a real drop in his gut locking £35,000 until September 15 and trusted her enough to say so without armor",
                        "Clause Four thaws Monday 9:00 AM cleanly after Week 23's 93.2% close",
                    ],
                    "falsely_believes": [
                        "Monday morning will mostly bring straightforward logistics for May 11's Chelsea showcase",
                    ],
                    "hides": [
                        "Deep quiet joy feeling wholly seen and unhurried beside him in May warmth",
                    ],
                    "must_not_know": [
                        "That Dr. Fiona Campbell's overnight email will demand an unedited 45-minute working rehearsal with zero director intervention",
                    ],
                    "nested_tom": [
                        "Simone believes whatever Scotland asks next, Julian no longer hides behind director polish at home",
                    ],
                },
            },
            "cause_and_effect": "Following Beat 149's 93.2% Clause Four thaw, Julian arrives at Grove Street and drops all stoic armor -> Because of that, trg_offstage_parity_vow deepens into an earned, unhurried adult night fading cleanly to black -> Irreversible consequence: Both wake grounded and unified right before Monday morning's Scottish caveat lands.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Gives a breathless melodramatic monologue about destiny.",
                    "original_chosen_reaction": "Notes dryly how far they walked since November rain because Julian admitted his stomach dropped without turning it into a strategy lecture, then closes the distance on warm, equal terms.",
                    "new_light_reframe": "Grounds sensuality in unmistakable adult parity and continuity with Beat 13/64.",
                    "voice_fingerprint_check": "Warm, wry, clear-eyed Simone Baptiste voice ('without dressing it up like a strategy lecture').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Total easing of chronic transatlantic shoulder tension once his keys hit her stoneware dish.",
                    "whole_life_pressure": "Monday dark day before flying back to London later in the week for May 11.",
                    "sensory_perceptions": {
                        "sight": "Soft amber lamplight catching warm silk along Simone's collarbone beside the open May window.",
                        "hearing": "Distant West Village laughter fading beneath quiet room breath.",
                        "touch_and_kinesthetics": "Warm palms steady along the curve of her waist and smooth skin beneath his lips.",
                        "smell": "May night breeze, linen soap, and warm skin.",
                        "taste": "Soft wine warmth lingering on her lips.",
                    },
                    "triggered_memories": ["Beat 64 standing on St. Mark's tape as she placed that exact brass key into his empty palm."],
                    "emotions": {
                        "surface_emotion": "warm_unhurried_presence",
                        "hidden_underlying_emotion": "deep_settled_gratitude_for_genuine_belonging",
                    },
                    "needs": ["Stay wholly present with Simone until sunrise"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Complete unguarded warmth meeting Julian's honesty with matching ease.",
                    "whole_life_pressure": "Broadway dark day tomorrow means sleeping past seven for the first time in two weeks.",
                    "sensory_perceptions": {
                        "sight": "His brass key resting cleanly inside her hallway bowl.",
                        "hearing": "Quiet breath mingling close against her ear.",
                        "touch_and_kinesthetics": "Warm lips tracing her jaw and collarbone while his hands rest steady on her waist.",
                        "smell": "Clean linen and warm spring air.",
                        "taste": "Warm closeness.",
                    },
                    "triggered_memories": ["Beat 13 laying down the Offstage Parity Rule in November rain and wondering if he could ever live inside it."],
                    "emotions": {
                        "surface_emotion": "luminous_unhurried_warmth",
                        "hidden_underlying_emotion": "deep_quiet_certainty_in_their_equal_partnership",
                    },
                    "needs": ["Draw Julian cleanly out of the noise and into unhurried night"],
                    "intentions": "Guide him quietly into the bedroom and shut out May 15 until morning.",
                    "internal_monologue": "He told me his stomach dropped without reaching for a clever line once. Let May fifteenth wait on the landing until morning.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nadia",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp journalistic radar spotting an extraordinary governance angle in Edinburgh's May 11 test.",
                    "whole_life_pressure": "Filing her Monday arts dispatch before 11 AM EDT.",
                    "sensory_perceptions": {
                        "sight": "Dr. Fiona Campbell's crisp two-paragraph reply glowing on her laptop in Brooklyn.",
                        "hearing": "Late-night radiator hiss.",
                        "touch_and_kinesthetics": "Fingertips typing a courtesy heads-up note to Simone and Julian.",
                        "smell": "Mint tea and warm paper.",
                        "taste": "Herbal tea.",
                    },
                    "triggered_memories": ["Beat 138 watching Julian refuse Ronald Weiss's off-book indemnity straight on the record."],
                    "emotions": {
                        "surface_emotion": "alert_investigative_energy",
                        "hidden_underlying_emotion": "quiet_admiration_mixed_with_sharp_reporter_curiosity",
                    },
                    "needs": ["Verify whether Julian will actually accept Fiona Campbell's zero-director-intervention working-rehearsal rule"],
                    "intentions": "Queue her 7:05 AM email straight to Simone and Julian ahead of Monday's dark day.",
                    "internal_monologue": "A former Glasgow commercial solicitor demanding an unedited forty-five-minute working rehearsal with zero director interference? If Julian pulls that off without twitching, May fifteenth becomes front-page arts news on both sides of the ocean.",
                    "offscreen_activity": "Queues her 7:05 AM Monday email forwarding Dr. Fiona Campbell's strict May 11 zero-director-intervention rehearsal requirement.",
                },
            ],
        },
        "screenplay_beat": {"script": script150},
        "player_handoff": {
            "active_dilemma": "After an unguarded Grove Street night fading cleanly to black, Monday morning brings Fiona Campbell's stark May 11 condition and Ronald Weiss's unbudging cap.",
            "prompt": "Fade into pale Monday morning in Simone's Grove Street kitchen and confront Fiona Campbell's zero-director-intervention demand.",
        },
    }

    # =========================================================================
    # BEAT 151: Mon May 3, 2027 - 11:15:00Z (+9h 45m from Beat 150; 7:15 AM EDT)
    # Simone's Grove Street Kitchen, NYC — Crisp HBO Morning Reckoning!
    # FADE IN past Beat 150's fade-to-black. Over black coffee, Simone slides
    # Nadia Osei's 7:05 AM note + Moira's forwarded email across the counter:
    # Dr. Fiona Campbell will ride south May 11 ONLY for an unedited 45-minute
    # working rehearsal of both plays sharing Daniel's modular deck with ZERO
    # director intervention from the wings—AND Martha texts Ronald Weiss still
    # refuses to budge a single pound past £45,000!
    # =========================================================================
    p151 = (
        "Cutting nearly ten hours past the fade-to-black into crisp Monday morning light, May 3, at 7:15 AM EDT inside "
        "Simone's sunlit Grove Street kitchen, pouring two mugs of dark coffee as Simone sits on a wooden stool in an "
        "oversized slate shirt sliding her lit phone beside my plate, I read both morning messages clean: Moira "
        "MacLeod's forwarded notice confirming Caledonian Arts Trust chair Dr. Fiona Campbell will attend May eleventh "
        "ONLY if she witnesses an unedited forty-five-minute working rehearsal of both plays sharing Daniel's modular "
        "deck with zero director intervention, right above Martha Rosen's clipped text saying Ronald Weiss refused to "
        "lift his forty-five-thousand-pound cap even after ninety-three-point-two percent. Setting the coffee pot back "
        "on the trivet without blinking, I meet Simone's sharp morning gaze straight across the counter: "
        '"Zero surprise Ronald Weiss stays parked at forty-five thousand; bridge lenders never applaud until cash hits '
        "escrow. And read Dr. Fiona Campbell's caveat twice, Simone, because she just handed us the cleanest mirror "
        "we could ever ask for. She does not want a velvet donor gala; she wants forty-five unedited minutes proving "
        "five actors run a rotating stage without a director pulling strings behind glass. Tell Nadia and Moira yes "
        "before eight AM: Week Three Deputy Rafael runs Thursday's transatlantic rehearsal on Beat One's white spike "
        "tape, Week Four Deputy Callum Reid chairs May tenth dress and May eleventh showcase on Royal Court's bare "
        'boards, and I keep my hands in my pockets in Row Four."'
    )
    script151 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - KITCHEN - MORNING",
        "",
        "FADE IN.",
        "",
        "7:15 AM EDT. Crisp May sun slants across two steaming stoneware mugs and toast. Simone sits on a wooden stool in an oversized slate shirt, sliding her glowing phone cleanly beside Julian's plate.",
        "",
        "SIMONE",
        f"""Clause Four thaws in one hour and forty-five minutes, and already Monday wants its pound of flesh. Read Nadia Osei first, forwarded straight off Moira MacLeod's Edinburgh desk: Dr. Fiona Campbell booked her train south for May eleventh on one iron condition. Zero gala speeches, zero polished highlight reel; she wants forty-five unedited minutes of both plays shifting across Daniel's modular timber deck with zero director intervention from the wings. And right beneath it, Martha's six-fifty text: Ronald Weiss read ninety-three-point-two and refused to budge a single pound past his forty-five-thousand cap. {sc("M", "person_or_agent", "npc_simone", 25, {"knowledge_gained": "Read Fiona Campbell's strict May 11 zero-director-intervention working-rehearsal condition and Ronald Weiss's refusal to lift his £45K cap", "emotional": "deeply_grounded_sensual_closeness -> razor_lucid_morning_focus"}, "Simone delivered Monday morning's double reality check across the kitchen counter")}""",
        "",
        "Julian reads both screens calmly without touching the phone, setting the coffee carafe squarely onto the wooden trivet.",
        "",
        "JULIAN",
        "Zero surprise Ronald Weiss stays parked at forty-five thousand; bridge lenders never applaud until cash hits escrow. And read Dr. Fiona Campbell's caveat twice, Simone, because she just handed us the cleanest mirror we could ever ask for. She does not want a velvet donor gala; she wants forty-five unedited minutes proving five actors run a rotating stage without a director pulling strings behind glass. Tell Nadia and Moira yes before eight AM: Week Three Deputy Rafael runs Thursday's transatlantic rehearsal on Beat One's white spike tape, Week Four Deputy Callum Reid chairs May tenth dress and May eleventh showcase on Royal Court's bare boards, and I keep my hands in my pockets in Row Four.",
        "",
        "Simone wraps both palms around her warm mug, studying Julian with wry, loving clarity that misses nothing.",
        "",
        "SIMONE",
        "Careful promising your hands stay in your pockets, Julian. Forty-five unedited minutes means if a deck pin jams or Callum and Rafael clash over a ninety-second turn while thirty-seven thousand five hundred pounds hang in the air, you have to sit there and watch us solve it ugly without blinking.",
        "",
        "She taps a crisp two-line confirmation back to Nadia and Moira, setting her phone face-down beside the butter dish.",
        "",
        "SIMONE",
        "Still, Fiona Campbell picked the exact test Alistair Finch could never survive in a million years. Drink your coffee before it goes cold; Rafael already texted asking Claire to tape out the modular arc on Forty-Fourth Street Thursday at noon.",
    ])

    beat151 = {
        "turn_metadata": {
            "beat_id": 151,
            "scene_title": "Morning After: Zero Director Polish",
            "location_id": "simone_apartment",
            "in_world_timestamp": "2027-05-03T11:15:00Z",
            "in_world_day_label": "Monday, May 3, 2027 | 7:15 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 45 minutes",
            "calendar_check": "Advances monotonically +9h 45m from Beat 150 (Mon May 3 01:30:00Z -> Mon May 3 11:15:00Z; 7:15 AM EDT NYC).",
            "why_cut_here": "Crisp HBO morning reckoning directly past Beat 150's fade-to-black: reveals Ronald Weiss's refusal to budge past £45K AND plants the exact foreshadowed pressure cooker (Fiona Campbell's zero-director-intervention demand) that will test Julian's 72-hour suspension rail in Beat 153.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Fiona Campbell demands an unedited 45-minute zero-intervention working rehearsal May 11; Simone tests whether Julian truly understands how hard sitting silent will be if a deck cue jams live.",
                    "what_if_they_fail": "Any director intervention or polished gala spin loses Caledonian Arts Trust permanently, stranding May 15 £37,500 short.",
                    "why_now": "Monday 7:15 AM, 105 minutes before Clause Four thaws and 8 days before May 11's showcase.",
                },
                "value_charge_flip": "morning_calm: warm_afterglow -> sharpened_by_fiona_campbell_zero_intervention_gauntlet",
                "active_opposition_and_clock": "8 days to May 11 Fiona Campbell working showcase; 12 days to May 15 £90K gate (£37,500 short); Weiss frozen at £45K.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Ronald Weiss will not add a pound past £45K, forcing everything onto May 11's unedited working rehearsal before Fiona Campbell. SHOULD: Commit wholly to ensemble deputy ownership without underestimating Julian's own stress reflexes.",
            "pressure_and_dilemma": "Accepting Fiona Campbell's raw unedited format exposes every real seam between Broadway and London—including Julian's own instinct to step in when high stakes wobble.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone speaks with crisp morning honesty warning Julian how hard sitting motionless will be if a deck cue jams.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Clause Four formally lifts at 9:00 AM today; open-ledger discipline stays live.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Both companies now face an unedited 45-minute modular-deck stress test before Scottish funders May 11.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Rafael takes Week 3 Deputy today; Callum Reid takes Week 4 Deputy May 10-16 right over May 11's showcase, colliding squarely with Julian's 72-hour suspension rail.",
                },
                {
                    "trigger_id": "trg_lyceum_slot_solvency_escrow_gate",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_tessa", "npc_martha", "npc_moira", "npc_harriet", "npc_sir_malcolm", "npc_alistair", "npc_kenneth", "npc_daniel"],
                    "interaction_or_collision": "With Weiss locked at £45K, May 11's showcase + Fiona Campbell's grant represent the exact £37,500 bridge needed by May 15.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Royal Court's May 11 bare-boards hosting obligation under Clause Two is now live and locked.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Fiona Campbell demands an unedited 45-minute working rehearsal with zero director intervention",
                        "Ronald Weiss refused to lift his £45,000 Broadway cap even after 93.2%",
                        "Rafael asked Claire to tape the modular deck arc on St. Mark's floor Thursday at noon",
                    ],
                    "falsely_believes": [
                        "Julian will effortlessly keep his hands in his pockets once the deck starts shifting",
                    ],
                    "hides": [
                        "Quiet amused skepticism knowing how hard sitting still is for Julian when a mechanical cue misfires",
                    ],
                    "must_not_know": [
                        "That a jammed modular deck pin on May 10 will indeed trigger an instinctive slip from Julian in London",
                    ],
                    "nested_tom": [
                        "Simone believes Fiona Campbell's raw condition plays straight to the ensemble's real strength",
                    ],
                },
            },
            "cause_and_effect": "Fading in from Beat 150's Grove Street night, Simone delivers Fiona Campbell's zero-director-intervention May 11 condition and Weiss's £45K cap -> Because of that, Julian commits publicly to Rafael (Week 3) and Callum (Week 4) running the unedited modular-deck rehearsals -> Irreversible consequence: Thursday's transatlantic link becomes a high-wire live test of five-actor governance.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Cheerleads blindly that everything will go smoothly.",
                    "original_chosen_reaction": "Teases Julian fondly yet accurately that watching a deck pin jam with £37,500 on the line without stepping in will test every ounce of his restraint.",
                    "new_light_reframe": "Foreshadows Beat 153 organically through intimate knowledge of Julian's real temperament.",
                    "voice_fingerprint_check": "Sharp, affectionate, grounded Simone voice ('solve it ugly without blinking').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear morning poise slightly overestimating how effortlessly his own crisis reflex stays quiet under a ticking clock.",
                    "whole_life_pressure": "Clause Four unfreezes at 9:00 AM; books his weekend return to London for May 10-15.",
                    "sensory_perceptions": {
                        "sight": "Morning sun glinting off Simone's stoneware mug and lit phone screen.",
                        "hearing": "Soft West Village street sweepers four stories down.",
                        "touch_and_kinesthetics": "Warm wooden counter steady beneath his knuckles.",
                        "smell": "Dark coffee and toasted sourdough.",
                        "taste": "Rich black coffee.",
                    },
                    "triggered_memories": ["Beat 137 sitting silent in Row Four while Simone and Naomi forged the six-inch pivot."],
                    "emotions": {
                        "surface_emotion": "crisp_morning_focus",
                        "hidden_underlying_emotion": "quiet_respect_for_simone_knowing_his_reflexes_better_than_anyone",
                    },
                    "needs": ["Back Rafael's Thursday modular-deck rehearsal without over-directing from Row Four"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Bright, affectionate realism keeping both feet on the wood after last night's closeness.",
                    "whole_life_pressure": "Needs a solid hour of rest before afternoon vocal warmups and Tuesday's show.",
                    "sensory_perceptions": {
                        "sight": "Julian calm in morning light with zero defensive flash.",
                        "hearing": "Coffee carafe clicking gently onto the wooden trivet.",
                        "touch_and_kinesthetics": "Warm ceramic mug heating both palms.",
                        "smell": "Fresh coffee and warm buttered toast.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Beat 136 dawn kitchen reckoning over Martha's midnight email—noticing how much cleaner their mornings feel now."],
                    "emotions": {
                        "surface_emotion": "wry_grounded_warmth",
                        "hidden_underlying_emotion": "quiet_pride_watching_this_ensemble_step_into_full_ownership",
                    },
                    "needs": ["Confirm Fiona Campbell's May 11 terms cleanly and prep for Thursday's transatlantic link"],
                    "intentions": "Finish breakfast slowly with Julian before Tuesday's run resumes.",
                    "internal_monologue": "Zero gala speeches, forty-five unedited minutes, and Rafael holding the stopwatch Thursday. God help Julian if a deck pin jams in Chelsea, because I know exactly how fast his feet move when a cue stalls.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, amused calculation as Peter Halvorsen's London agent confirms August availability from Chicago.",
                    "whole_life_pressure": "King's Theatre Edinburgh requires his deposit wire by May 14 to hold August 4-29.",
                    "sensory_perceptions": {
                        "sight": "A marked-up clause inside Kenneth Hargrave's executed October license reading '60-day regional out-of-town preview permitted.'",
                        "hearing": "Rain tapping his Mayfair study glass.",
                        "touch_and_kinesthetics": "Smooth fountain pen circling 'Lothian Stage Freight' on an Edinburgh contractor list.",
                        "smell": "Leather binding and strong Earl Grey.",
                        "taste": "Dry bergamot tea.",
                    },
                    "triggered_memories": ["Beat 45 hearing how Peter Halvorsen walked cleanly out of St. Mark after failing to break Julian's cast."],
                    "emotions": {
                        "surface_emotion": "silky_mayfair_amusement",
                        "hidden_underlying_emotion": "icy_appetite_to_crush_edinburgh_even_if_may_15_clears",
                    },
                    "needs": ["Lock King's Theatre, Peter Halvorsen, and Edinburgh's sole major theatrical freight contractor quietly until May 16"],
                    "intentions": "Wire his non-refundable King's Theatre option deposit and sign Lothian Stage Freight's exclusive August retainer.",
                    "internal_monologue": "Kenneth Hargrave honored October in black ink, never noticing our standard sixty-day regional preview rider covers August in Edinburgh completely legally. Hire Peter Halvorsen, lock Lothian Stage Freight exclusive, and let Royal Court celebrate May fifteenth for twelve whole hours.",
                    "offscreen_activity": "Confirms Peter Halvorsen's August director availability from Chicago and prepares exclusive August haulage retainers with Lothian Stage Freight in Edinburgh.",
                },
            ],
        },
        "screenplay_beat": {"script": script151},
        "player_handoff": {
            "active_dilemma": "Fiona Campbell demands an unedited 45-minute zero-intervention working rehearsal May 11 while Weiss stays frozen at £45K.",
            "prompt": "Take your silent seat in Row Four at St. Mark on Thursday noon as Week 3 Deputy Rafael links live to Callum Reid and Hannah Doyle in London to drill the 90-second modular deck shift.",
        },
    }

    # =========================================================================
    # BEAT 152: Thu May 6, 2027 - 16:00:00Z (+3d 4h 45m from Beat 151)
    # St. Mark Rehearsal Stage, NYC (12:00 PM EDT / 5:00 PM BST London).
    # GENUINE CRAFT FRICTION (someone_behaves_badly): Week 3 Deputy Rafael
    # chairs the live transatlantic timing drill on Beat 1's worn white spike
    # tape linking Callum Reid, Hannah Doyle, Daniel, and Gareth on Royal
    # Court's bare boards. Rafael (exhausted knees from 8 Broadway shows) and
    # Callum Reid (proud of 10 sold-out bare-boards weeks) clash sharply over
    # the 90-second transition between The Glass Porch's six-inch pivot and
    # Winter Quarters' sideways chair! Julian keeps his mouth shut in Row Four
    # until Rafael asserts real Deputy command and solves it with Claire!
    # =========================================================================
    p152 = (
        "Three days later on Thursday at noon EDT on St. Mark's bright work-lit stage beside Beat One's worn white "
        "spike tape, I sit completely silent in Row Four with Hannah's corner-signed stitched notebook shut flat on my "
        "knee as Week Three Deputy Rafael runs our ninety-second modular deck transition with Simone, Naomi Delgado, "
        "and Claire linked live to Callum Reid, Hannah Doyle, Daniel, and Gareth Price on Royal Court's bare timber. "
        "When Rafael snaps sharply at Callum over dragging his Beat One-Eighteen sideways chair three seconds late "
        "across the shared pivot arc and Callum fires back coldly that Chelsea carried ten straight sellouts on raw "
        "boards without Broadway lectures, both stages freeze and glance straight toward Row Four waiting for me to "
        "step in. Refusing to reach for a single cue under our rotating deputy compact, I hold both palms up flat from "
        "my velvet seat and push the room straight back to Week Three's chair: "
        '"No ruling from Row Four, gentlemen. Rafael holds Week Three Deputy until Sunday night, Callum takes Week '
        "Four Monday morning, and Dr. Fiona Campbell is riding south from Edinburgh in five days specifically to watch "
        "whether five grown actors solve a three-second overlap without asking a director to play schoolmaster. Put "
        "your pride down beside the sideways chair, both of you: Claire has a lighting board, Daniel has a thirty-"
        'second timber lock pin, and neither house leaves this link until the shift hits ninety seconds clean."'
    )
    script152 = "\n".join([
        "INT. ST. MARK REPERTORY - REHEARSAL STAGE - DAY",
        "",
        "12:00 PM EDT. Harsh work-lights shine over Beat One's worn white spike tape and chalked Edinburgh arc. Rafael rubs one stiff knee beside Simone, Naomi Delgado, and Claire facing a live stage monitor showing Callum Reid, Hannah, Daniel, and Gareth on Royal Court's bare boards.",
        "",
        "RAFAEL",
        f"""Stop the clock, Claire! Ninety-four seconds, Callum! Every time you drag that sideways wooden chair three beats late off our six-inch pivot mark, I have to bolt backward on a bad knee just to clear your timber seam! We are doing eight shows a week here, man, hit the chalk mark on cue! {sc("M", "person_or_agent", "npc_rafael", 25, {"emotional": "charged_focused_leadership -> sharp_fatigued_friction"}, "Knee fatigue and 90-second pressure caused Rafael to snap sharply at Callum across the live link")}""",
        "",
        "On Royal Court's monitor, Callum Reid sets his plain wooden chair down hard on raw timber, glaring straight into the lens.",
        "",
        "CALLUM (ON SCREEN)",
        f"""Oh, forgive Chelsea for breathing slowly, Rafael! Hannah and I carried ten straight weeks of Winter Quarters on bare boards without whining about your New York knees! If Daniel's locking pin sticks half an inch on a live turn, I am not pitching Hannah into the front row to save your stopwatch! {sc("M", "person_or_agent", "npc_callum", 25, {"emotional": "galvanized_sovereign_ownership -> bristling_territorial_pride"}, "Callum snapped back defensively at Rafael over the sticking modular deck pin")}""",
        "",
        "NAOMI",
        "Alright, both of you drop the chest-thumping! Julian, you blocked both floors; tell them whether the chair clears before the porch sill or after.",
        "",
        "Every eye on both continents turns toward Row Four. Julian keeps his stitched notebook flat on his knee, lifting both open palms.",
        "",
        "JULIAN",
        "No ruling from Row Four, gentlemen. Rafael holds Week Three Deputy until Sunday night, Callum takes Week Four Monday morning, and Dr. Fiona Campbell is riding south from Edinburgh in five days specifically to watch whether five grown actors solve a three-second overlap without asking a director to play schoolmaster. Put your pride down beside the sideways chair, both of you: Claire has a lighting board, Daniel has a thirty-second timber lock pin, and neither house leaves this link until the shift hits ninety seconds clean.",
        "",
        "Rafael exhales once sharply, shaking out his stiff right leg as his deputy focus returns clean and dry.",
        "",
        "RAFAEL",
        "Fair hit, Callum; my knee spoke louder than my gavel. Listen: stop racing the locking pin in the dark. Claire, drop Amber Nine into a twenty-second crossfade to work-lamps while Callum angles the chair first, THEN Naomi and I slide the porch rail after the pin clicks home. Eighty-two seconds flat, zero bruises.",
        "",
        "CALLUM (ON SCREEN)",
        "Chair angles inside Amber Nine first, then the lock pin clicks clean? Bloody sensible, Deputy. Run it again, Claire; let us time eighty-two seconds.",
        "",
        "CLAIRE",
        "Logged in open minutes at twelve-fourteen PM: eighty-two-second crossfade bridge solved by Week Three Deputy Rafael and Callum Reid. Zero director tie-break.",
    ])

    beat152 = {
        "turn_metadata": {
            "beat_id": 152,
            "scene_title": "Eighty-Two Seconds Across Two Floors",
            "location_id": "st_mark_rehearsal_stage",
            "in_world_timestamp": "2027-05-06T16:00:00Z",
            "in_world_day_label": "Thursday, May 6, 2027 | 12:00 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "3 days 4 hours 45 minutes",
            "calendar_check": "Advances monotonically +3d 4h 45m from Beat 151 (Mon May 3 11:15:00Z -> Thu May 6 16:00:00Z; 12:00 PM EDT NYC / 5:00 PM BST London).",
            "why_cut_here": "Tests Week 3 Deputy Rafael live through genuine physical/craft friction with Callum Reid over Beat 1's worn white spike tape and Beat 118's sideways chair, planting the sticking modular deck pin that will jam critically in Beat 153.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Rafael wants Callum to clear the pivot arc inside 90 seconds to save his knee; Callum refuses to rush a sticking timber lock pin and risk Hannah's mark.",
                    "what_if_they_fail": "A clumsy, bickering deck transition kills Fiona Campbell's confidence on May 11 and loses Caledonian Arts Trust.",
                    "why_now": "Five days before May 11's unedited 45-minute working showcase before Fiona Campbell.",
                },
                "value_charge_flip": "transatlantic_rehearsal: brittle_two_city_friction -> 82_second_actor_solved_lighting_bridge",
                "active_opposition_and_clock": "5 days to May 11 Fiona Campbell working showcase; 9 days to May 15 £90K gate (£37,500 short); sticking modular deck pin.",
                "someone_behaves_badly": "Rafael loses his cool over knee pain and snaps at Callum across the live video feed; Callum snaps right back mocking Broadway fatigue.",
            },
            "core_problem": "IS: Fatigue and territorial pride collide across two cities the moment technical timing pinches—plus Daniel's modular deck lock pin actually sticks slightly under pressure. SHOULD: Ensemble deputies must absorb friction and invent real stage solutions without running back to Julian's director chair.",
            "pressure_and_dilemma": "Julian stays cleanly silent today, proving the compact works—yet the sticking timber lock pin Callum mentioned remains a real physical hazard heading into Monday's London dress run.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "On-clock Broadway rehearsal under open Equity minutes; zero offstage bleed.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Broadway fees are running cleanly again; St. Mark midweek advance holds steady at 92.4%.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Both companies align Beat 118's sideways chair and Beat 137's six-inch pivot onto one shared 82-second modular sequence.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Week 3 Deputy Rafael exercises clean authority after Julian refuses Naomi's tie-break cue in Row Four.",
                },
                {
                    "trigger_id": "trg_lyceum_slot_solvency_escrow_gate",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_tessa", "npc_martha", "npc_moira", "npc_harriet", "npc_sir_malcolm", "npc_alistair", "npc_kenneth", "npc_daniel"],
                    "interaction_or_collision": "9 days to May 15 £90K gate; May 11 showcase tickets already sold out 400 Chelsea + 300 NYC simulcast seats.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Royal Court's May 11 showcase slot runs on schedule with zero boardroom leaks.",
                },
            ],
            "who_knows_what": {
                "npc_rafael": {
                    "knows": [
                        "His knee pain made him snap unfairly at Callum",
                        "Angling Callum's chair inside a 20-second Amber Nine crossfade drops the shift cleanly to 82 seconds",
                    ],
                    "falsely_believes": [
                        "Daniel's London carpenters will completely fix the sticking deck locking pin before Monday's dress run",
                    ],
                    "hides": [
                        "Genuine relief that Julian refused to step in and let him earn back Callum's respect peer to peer",
                    ],
                    "must_not_know": [
                        "That Peter Halvorsen's London casting desk just flagged his name for Alistair Finch's King's Theatre Hargrave premiere",
                    ],
                    "nested_tom": [
                        "Rafael believes Callum now genuinely respects him as an equal transatlantic partner",
                    ],
                },
                "npc_callum": {
                    "knows": [
                        "Rafael apologized cleanly for snapping and came up with an 82-second crossfade that protects Hannah's mark",
                        "He takes over Week 4 Deputy gavel Monday morning May 10 right ahead of Fiona Campbell's visit",
                    ],
                    "falsely_believes": [
                        "Fiona Campbell will not arrive at Royal Court until Tuesday evening's formal May 11 showcase",
                    ],
                    "hides": [
                        "Quiet nerves taking the Week 4 Deputy gavel on the single highest-stakes week of the entire Co-Op",
                    ],
                    "must_not_know": [
                        "That Fiona Campbell will slip quietly into Row Six during Monday afternoon's May 10 dress run",
                    ],
                    "nested_tom": [
                        "Callum believes Julian has total confidence in him chairing Monday's Chelsea floor",
                    ],
                },
            },
            "cause_and_effect": "Following Beat 151's acceptance of Fiona Campbell's unedited format, Rafael and Callum clash sharply over knee fatigue and a sticking deck pin -> Because of that, Julian refuses Row Four arbitration and Rafael invents an 82-second Amber Nine crossfade bridge with Claire -> Irreversible consequence: Both houses align their cues, yet the sticking deck lock pin remains a live mechanical fuse heading into Monday May 10.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Stays sulky and demands Julian replace Callum's chair blocking.",
                    "original_chosen_reaction": "Owns his knee-fueled snap in one blunt sentence ('my knee spoke louder than my gavel') and immediately designs an 82-second lighting bridge around Callum's safety concern.",
                    "new_light_reframe": "Demonstrates real ensemble flow and adult leadership under pressure without director control.",
                    "voice_fingerprint_check": "Kinetic, straight-shooting actor-craft cadence ('Eighty-two seconds flat, zero bruises').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet pride seeing Rafael recover his gavel cleanly, paired with a small nagging worry about Daniel's sticking deck locking pin.",
                    "whole_life_pressure": "Flies back to London Saturday night after Broadway's Week 24 matinee for May 10-15.",
                    "sensory_perceptions": {
                        "sight": "Beat One's scuffed white spike tape meeting fresh Edinburgh chalk lines beneath Rafael's boots.",
                        "hearing": "Callum's sudden dry Scottish laugh crackling over the stage speaker.",
                        "touch_and_kinesthetics": "Hannah's corner-signed stitched notebook resting warm and shut across his knee.",
                        "smell": "Stage dust and warm stage lamps.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 133 Hannah stopping him mid-reflex from sketching a tie-breaker grid."],
                    "emotions": {
                        "surface_emotion": "composed_silent_stewardship",
                        "hidden_underlying_emotion": "nagging_mechanical_worry_about_that_sticking_timber_pin",
                    },
                    "needs": ["Get to Chelsea Sunday night so Daniel's deck carpenters test that pin before Fiona Campbell arrives"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Instant heat from physical knee fatigue cooling fast into earned leadership clarity.",
                    "whole_life_pressure": "Evening curtain at St. Mark in eight hours opposite Naomi Delgado.",
                    "sensory_perceptions": {
                        "sight": "Claire tapping the 20-second Amber Nine crossfade straight into her booth console.",
                        "hearing": "Callum calling him 'Deputy' with genuine warmth across the ocean.",
                        "touch_and_kinesthetics": "Tight ache easing slightly as he shifts weight off his right leg.",
                        "smell": "Chalk dust and stage coffee.",
                        "taste": "Dry mouth.",
                    },
                    "triggered_memories": ["Beat 15 snapping onstage during November tech—realizing how much steadier he owns his temper now."],
                    "emotions": {
                        "surface_emotion": "sharp_focused_ownership",
                        "hidden_underlying_emotion": "deep_pride_leading_both_rooms_cleanly",
                    },
                    "needs": ["Lock the 82-second crossfade twice clean before handing Week 4 Deputy to Callum Monday"],
                    "intentions": "Run the 82-second shift clean right now and get ice on his knee by two.",
                    "internal_monologue": "Caught myself snapping like November tech week, and Callum gave it right back. Good. Eighty-two seconds inside Amber Nine keeps everybody safe and leaves Julian sitting quiet in Row Four where he belongs.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_callum",
                    "entity_type": "human",
                    "unconscious_effects": "Protective loyalty toward Hannah Doyle's stage safety blending into genuine respect for Rafael.",
                    "whole_life_pressure": "Royal Court's final sold-out week of Winter Quarters closes Saturday night May 15.",
                    "sensory_perceptions": {
                        "sight": "His plain wooden chair angled cleanly inside the chalked Edinburgh rim.",
                        "hearing": "Daniel grumbling softly beside the timber locking pin with a carpenter's plane.",
                        "touch_and_kinesthetics": "Warm oak chair back solid under his knuckles.",
                        "smell": "Sawdust and Chelsea rain.",
                        "taste": "Builder's tea.",
                    },
                    "triggered_memories": ["Beat 118 inventing the sideways-chair shadow hands-off with Hannah."],
                    "emotions": {
                        "surface_emotion": "brisk_focused_comradeship",
                        "hidden_underlying_emotion": "quiet_resolve_to_hold_week_four_deputy_steady_on_may_10",
                    },
                    "needs": ["Nail the 82-second shift twice clean and make sure Daniel's carpenter eases that timber pin"],
                    "intentions": "Run the second timed shift cleanly with Hannah and Rafael.",
                    "internal_monologue": "Good lad, Rafael. Owned his snap in two seconds flat and fixed the crossfade clean. Monday the gavel hits my hand, and nobody is tripping over timber on my watch.",
                    "offscreen_activity": "Runs two clean 82-second shifts with Hannah Doyle and asks Royal Court's master carpenter to sand the sticking modular timber pin before Monday's May 10 dress run.",
                },
            ],
        },
        "screenplay_beat": {"script": script152},
        "player_handoff": {
            "active_dilemma": "Rafael and Callum locked the 82-second shift cleanly, yet Daniel's modular deck locking pin remains tight heading into Monday May 10's dress run in London.",
            "prompt": "Arrive at Royal Court Downstairs Monday afternoon May 10 as Week 4 Deputy Callum Reid chairs dress rehearsal—right as Dr. Fiona Campbell slips unexpectedly into Row Six.",
        },
    }

    return [(p149, beat149), (p150, beat150), (p151, beat151), (p152, beat152)]


def build_chunk_12_part_c() -> list[tuple[str, dict[str, Any]]]:
    """Beats 153-156: Julian's 72-Hour Floor Suspension Fires Live Before Fiona Campbell, Director-Free May 11 Showcase (£68K), Fiona Campbell's £26.5K Ruling, Barclays £94.5K Clearing."""

    # =========================================================================
    # BEAT 153: Mon May 10, 2027 - 15:30:00Z (+3d 23h 30m from Beat 152)
    # Royal Court Downstairs Stage, London (4:30 PM BST / 11:30 AM EDT).
    # LIVE FIRING OF trg_five_lead_deputy_rotation_compact'S 72-HOUR SUSPENSION!
    # Introduces fresh adult governance figure DR. FIONA CAMPBELL (56, Chair of
    # Caledonian Arts Trust, former Glasgow commercial solicitor) arriving 24h
    # early into Row Six beside Moira MacLeod! When Daniel's modular deck lock
    # pin jams mid-transition, Julian instinctively steps two paces onto the
    # raw timber floor off-mic and calls a sharp private cadence fix into
    # Callum Reid's ear—breaching his own compact! Week 4 Deputy Callum Reid,
    # Hannah Doyle, and Gareth Price catch him cold and enforce the automatic
    # 72-hour rehearsal-floor suspension on the spot before Fiona Campbell!
    # =========================================================================
    p153 = (
        "Four days later on Monday afternoon, May 10, at 4:30 PM BST back inside Royal Court Downstairs in Sloane "
        "Square during final dress rehearsal ahead of tomorrow's showcase, with Week Four Deputy Callum Reid chairing "
        "the raw timber floor alongside Hannah Doyle, Daniel, Tessa Byrne, and Gareth Price linked live to St. Mark "
        "while Caledonian Arts Trust chair Dr. Fiona Campbell slips quietly into Row Six beside Moira MacLeod twenty-"
        "four hours early, Daniel's stubborn modular locking pin jams dead halfway through the eighty-two-second turn. "
        "Feeling thirty-seven thousand five hundred pounds and May fifteenth wobble right in front of Scotland's "
        "grants chair, I slip straight back into old director reflex: I rise off my Row Four seat, step two quick "
        "paces onto the raw timber apron off-mic, and call a sharp private cadence fix straight into Callum's ear to "
        "bridge the pin jam. When Callum halts the floor cold, Hannah Doyle holds up my corner-signed notebook, and "
        "Gareth Price invokes my automatic seventy-two-hour floor suspension right in front of Fiona Campbell, I stop "
        "dead without defending myself for one syllable, lift my Royal Court floor pass over my head, and set it flat "
        "onto Gareth's open ledger: "
        '"No appeal, Gareth, and zero excuses, Callum. I stepped onto your floor off-mic to break a rhythm panic '
        "because I saw Dr. Fiona Campbell sitting in Row Six and let May fifteenth pull my feet out of Row Four. "
        "That is a textbook breach of our Five-Lead Compact, just as clear as locking my brass lighter inside Equity "
        "File Forty-Four-B six months ago. Log my automatic seventy-two-hour rehearsal-floor suspension at four-"
        "thirty-two PM, Gareth. My lanyard stays on your desk beside Hannah's corner-signed notebook until Thursday "
        "afternoon, which means Callum, Hannah, Simone, Naomi, and Rafael run tomorrow night's entire Open-Stage "
        'Showcase without me setting one boot near these boards. I will watch behind glass from the upper gallery."'
    )
    script153 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS STAGE - AFTERNOON",
        "",
        "4:30 PM BST. Work-lamps wash bare boards and Daniel's modular deck. In Row Six, DR. FIONA CAMPBELL (56, silver bob, sharp Glasgow poise) watches quietly beside Moira MacLeod. The timber lock pin jams loud mid-shift; Julian rises fast, steps two paces onto the apron off-mic, and snaps a low tempo fix beside Callum's ear.",
        "",
        "CALLUM",
        "Hold everything! Stop the clock, Claire! Julian, you just stepped onto my Week Four Deputy floor off-mic whispering a private cadence fix while Fiona Campbell sits six rows back! Step off the timber!",
        "",
        "Hannah Doyle lifts Julian's Beat 124 corner-signed stitched notebook cleanly off the probate table, her eyes bright and utterly unforgiving.",
        "",
        "HANNAH",
        "Caught you dead cold, Julian. One unlogged private cue on the floor to rescue a jammed pin, and our compact carries one exact price. Gareth, read Clause Three aloud right where Dr. Campbell can hear every word.",
        "",
        "Gareth Price uncorks his black union pen without blinking, glancing once toward Row Six before facing Julian squarely.",
        "",
        "GARETH",
        f"""Four-thirty-two PM, open Equity UK minutes: unauthorized off-mic floor intervention by director Julian Kaczmarek during Week Four Deputy Callum Reid's rehearsal. Automatic seventy-two-hour rehearsal-floor suspension activates immediately, barring Julian from stage access through Thursday four-thirty-two PM, including tomorrow night's showcase. {sc("N", "rule_or_effect", "trg_five_lead_deputy_rotation_compact", 100, {"intensity_level": "72h_rehearsal_floor_suspension_fired_live_barring_julian_from_may_11_showcase"}, "Julian breached the off-mic floor rule during a jammed deck pin; Callum, Hannah, and Gareth enforced his automatic 72-hour floor suspension live", trigger_id="trg_five_lead_deputy_rotation_compact")}""",
        "",
        "Julian freezes for one sharp beat, drops every defensive impulse, lifts his red floor lanyard off his neck, and lays it neatly beside Hannah's notebook on Gareth's open ledger.",
        "",
        "JULIAN",
        "No appeal, Gareth, and zero excuses, Callum. I stepped onto your floor off-mic to break a rhythm panic because I saw Dr. Fiona Campbell sitting in Row Six and let May fifteenth pull my feet out of Row Four. That is a textbook breach of our Five-Lead Compact, just as clear as locking my brass lighter inside Equity File Forty-Four-B six months ago. Log my automatic seventy-two-hour rehearsal-floor suspension at four-thirty-two PM, Gareth. My lanyard stays on your desk beside Hannah's corner-signed notebook until Thursday afternoon, which means Callum, Hannah, Simone, Naomi, and Rafael run tomorrow night's entire Open-Stage Showcase without me setting one boot near these boards. I will watch behind glass from the upper gallery.",
        "",
        "Julian turns cleanly off the apron toward the gallery stairs. In Row Six, Fiona Campbell leans two inches forward beside Moira MacLeod, crisp Scottish fascination cutting cleanly through her cool skepticism.",
        "",
        "FIONA",
        f"""Well. Thirty years reviewing charity governance in Glasgow and London, Moira, and that is the first time I have ever watched an ensemble actually suspend its own famous director on a Monday afternoon and seen him hand over his pass without hiring a silk. Keep running, Mr. Reid; fix your sticking pin. I am very interested in tomorrow night now. {sc("M", "person_or_agent", "npc_fiona", 75, {"age": 56, "role": "caledonian_arts_trust_chair", "location": "royal_court_downstairs", "emotional": "cool_forensic_skepticism -> startled_unsentimental_respect", "knowledge_gained": "Witnessed Callum, Hannah, and Gareth enforce Julian's automatic 72-hour floor suspension live with zero defensive spin"}, "Dr. Fiona Campbell witnessed genuine ensemble governance hold teeth under acute pressure")}""",
    ])

    beat153 = {
        "turn_metadata": {
            "beat_id": 153,
            "scene_title": "Seventy-Two Hours Off the Boards",
            "location_id": "royal_court_downstairs",
            "in_world_timestamp": "2027-05-10T15:30:00Z",
            "in_world_day_label": "Monday, May 10, 2027 | 4:30 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "3 days 23 hours 30 minutes",
            "calendar_check": "Advances monotonically +3d 23h 30m from Beat 152 (Thu May 6 16:00:00Z -> Mon May 10 15:30:00Z; 4:30 PM BST London / 11:30 AM EDT NYC).",
            "why_cut_here": "Fires trg_five_lead_deputy_rotation_compact's exact 72-hour punitive clause LIVE! Introduces Dr. Fiona Campbell (56) as Julian slips humanly under May 15 pressure, gets suspended on the spot by Callum, Hannah, and Gareth, and turns his honest surrender into the exact proof Campbell demanded.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian instinctively tries to rescue a jammed cue in front of Fiona Campbell; Callum, Hannah, and Gareth insist on enforcing the 72-hour floor suspension rule with zero favors.",
                    "what_if_they_fail": "If Julian argues or Hannah waves his breach away to look polished before Campbell, the entire Co-Op charter looks like director PR and Caledonian walks.",
                    "why_now": "4:30 PM Monday, 27 hours before Tuesday's May 11 make-or-break showcase, with Fiona Campbell sitting unexpectedly in Row Six.",
                },
                "value_charge_flip": "director_restraint: unbroken_through_spring -> breached_in_panic_and_forged_into_real_governance_proof",
                "active_opposition_and_clock": "72-hour floor exile (through Thu May 13 4:30 PM BST); 27 hours to May 11 Showcase; 5 days to May 15 £90K gate (£37,500 short).",
                "someone_behaves_badly": "Julian himself slips under acute financial panic, violating his own Five-Lead Compact by stepping off-mic onto Callum's deputy floor to bark a private tempo fix.",
            },
            "core_problem": "IS: Even reformed directors carry ingrained panic reflexes when £37,500 jams right in front of a skeptical funder. SHOULD: Real accountability means accepting the exact penalty you wrote in daylight without appealing or spinning.",
            "pressure_and_dilemma": "Julian is legally exiled from the rehearsal floor for the single biggest showcase night of Season 3—forcing total trust in the five leads to carry May 11 wholly without him.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone watches live on the New York monitor as Julian owns his breach cleanly without excuses.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Open Equity UK minutes log the director suspension verbatim in front of a major UK grantmaker.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "All five leads must now run Tuesday's May 11 twin-bill showcase entirely director-free.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "72-HOUR SUSPENSION RAIL FIRES LIVE: Julian's floor lanyard surrendered to Gareth Price through Thursday May 13 at 4:32 PM BST.",
                },
                {
                    "trigger_id": "trg_lyceum_slot_solvency_escrow_gate",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_tessa", "npc_martha", "npc_moira", "npc_harriet", "npc_sir_malcolm", "npc_alistair", "npc_kenneth", "npc_daniel"],
                    "interaction_or_collision": "Dr. Fiona Campbell's startled respect reopens real Caledonian Arts Trust grant prospects 5 days before May 15.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "May 11 showcase proceeds cleanly on Royal Court's bare boards under Clause Two.",
                },
            ],
            "who_knows_what": {
                "npc_fiona": {
                    "knows": [
                        "Julian slipped under pressure and stepped onto Callum's deputy floor off-mic",
                        "Callum, Hannah, and Gareth immediately enforced his 72-hour floor suspension and Julian surrendered his pass with zero appeal",
                    ],
                    "falsely_believes": [
                        "Tomorrow night's showcase will still struggle slightly without Julian calling pacing notes",
                    ],
                    "hides": [
                        "Genuine sharp admiration realizing this Co-Op's governance actually has real teeth",
                    ],
                    "must_not_know": [
                        "How smoothly all five leads will nail the 82-second shift tomorrow night completely without Julian",
                    ],
                    "nested_tom": [
                        "Fiona believes Alistair Finch would have fired his stage manager on the spot rather than hand over his own floor lanyard",
                    ],
                },
                "npc_callum": {
                    "knows": [
                        "Julian respected his Week 4 Deputy authority immediately and took his 72-hour exile cleanly",
                        "He now chairs tomorrow night's live showcase entirely without a director on the floor",
                    ],
                    "falsely_believes": [
                        "Fiona Campbell only stayed because she enjoys watching London drama",
                    ],
                    "hides": [
                        "Fierce pride mixed with sharp responsibility knowing the whole £37,500 race rides on his Week 4 gavel tomorrow",
                    ],
                    "must_not_know": [
                        "That his refusal to flinch today just won half of Fiona Campbell's panel before Tuesday even starts",
                    ],
                    "nested_tom": [
                        "Callum believes Hannah, Simone, Naomi, and Rafael have his back completely for tomorrow night",
                    ],
                },
            },
            "cause_and_effect": "Following Beat 152's sticking timber pin warning, the lock pin jams mid-dress right in front of early arrival Dr. Fiona Campbell -> Because of that, Julian slips humanly off-mic onto Callum's floor and gets hit live with trg_five_lead_deputy_rotation_compact's 72-hour floor suspension -> Irreversible consequence: Julian surrenders his lanyard without spin, proving real Co-Op accountability to Fiona Campbell while locking himself behind gallery glass for May 11.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_fiona",
                    "obvious_cliche_reaction": "Scoffs at the messy rehearsal and immediately walks out rejecting the grant.",
                    "original_chosen_reaction": "Draws on thirty years of Glasgow charity law, recognizing that an organization capable of suspending its own star director on a Monday afternoon—and watching him accept it cleanly—is rarer and more trustworthy than any polished pitch.",
                    "new_light_reframe": "Turns Julian's real human failure into the deepest thematic proof of Season 3 without excusing his slip.",
                    "voice_fingerprint_check": "Crisp, unsentimental Glasgow-solicitor wit ('without hiring a silk. Keep running, Mr. Reid; fix your sticking pin').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp sting of embarrassment catching his own old Svengali panic reflex alive in his feet—cooled instantly by honest relief that the room stopped him.",
                    "whole_life_pressure": "Barred from Royal Court's rehearsal floor until Thursday 4:32 PM BST, forcing total hands-off faith tomorrow night.",
                    "sensory_perceptions": {
                        "sight": "His red floor lanyard lying flat beside Hannah's corner-signed notebook on Gareth's yellow minutes book.",
                        "hearing": "Dr. Fiona Campbell's dry Glasgow voice rising clear from Row Six.",
                        "touch_and_kinesthetics": "Cool metal stair rail beneath his palm climbing up to the gallery.",
                        "smell": "Sawdust and warm Chelsea stage lamps.",
                        "taste": "Dry metallic adrenaline.",
                    },
                    "triggered_memories": ["Beat 151 Simone warning him over breakfast how fast his feet move when a deck pin jams."],
                    "emotions": {
                        "surface_emotion": "unflinching_owned_humility",
                        "hidden_underlying_emotion": "fierce_quiet_pride_that_callum_and_hannah_did_not_blink",
                    },
                    "needs": ["Honor every minute of his 72-hour floor exile cleanly and watch the five leads shine tomorrow night"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_fiona",
                    "entity_type": "human",
                    "unconscious_effects": "Decades of spotting fake charity governance suddenly jolted awake by seeing real rules bite in daylight.",
                    "whole_life_pressure": "Caledonian Arts Trust sub-committee meets in London Thursday morning at 11:00 AM.",
                    "sensory_perceptions": {
                        "sight": "Julian setting his red pass down beside a worn stitched notebook and walking cleanly up the stairs.",
                        "hearing": "Gareth Price logging the 72-hour suspension without a flicker of apology.",
                        "touch_and_kinesthetics": "Wool overcoat folded neat over her knees in Row Six.",
                        "smell": "Fresh timber shavings and old Chelsea theater velvet.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Twenty years watching glossy West End producers talk about 'ensemble spirit' while silencing anyone who questioned them."],
                    "emotions": {
                        "surface_emotion": "dry_amused_scrutiny",
                        "hidden_underlying_emotion": "startled_genuine_respect_for_both_cast_and_director",
                    },
                    "needs": ["Watch whether Callum, Hannah, Simone, Naomi, and Rafael actually hold tomorrow night's 45-minute showcase without Julian"],
                    "intentions": "Stay through the rest of Monday's deck fix and take Row Four dead center Tuesday evening.",
                    "internal_monologue": "Well now. Simone Baptiste warned Moira this lot did not play pretend. Watching a famous director accept a seventy-two-hour exile without reaching for a lawyer just earned them my full attention tomorrow night.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Warm, wry affection watching Julian take his suspension on the New York monitor exactly as she teased him he might.",
                    "whole_life_pressure": "Tomorrow at 2:30 PM EDT she, Naomi, and Rafael perform live on the transatlantic simulcast right before Tuesday evening's St. Mark curtain.",
                    "sensory_perceptions": {
                        "sight": "Julian's empty Row Four chair visible on St. Mark's rolling screen.",
                        "hearing": "Naomi letting out one crisp, appreciative whistle beside Claire's headset.",
                        "touch_and_kinesthetics": "Warm linen sleeve pushed up past her wrist.",
                        "smell": "Broadway stage wood and afternoon coffee.",
                        "taste": "Lemon tea.",
                    },
                    "triggered_memories": ["Beat 151 warning him over Monday toast that watching a pin jam would test his feet."],
                    "emotions": {
                        "surface_emotion": "wry_loving_respect",
                        "hidden_underlying_emotion": "electric_readiness_to_blow_the_roof_off_tomorrow_for_fiona_campbell",
                    },
                    "needs": ["Deliver an unforgettable director-free May 11 showcase alongside Naomi, Rafael, Hannah, and Callum"],
                    "intentions": "Send Julian one dry, loving two-line text tonight teasing him about gallery seating.",
                    "internal_monologue": "I told him Monday morning his feet move too fast when timber jams, and God bless him, he handed over his lanyard without blinking once. Tomorrow afternoon all five of us bring Scotland home.",
                    "offscreen_activity": "Rehearses the 82-second Amber Nine crossfade cleanly twice with Naomi, Rafael, and Claire at St. Mark and sends Julian a warm, dry gallery-seat text.",
                },
            ],
        },
        "screenplay_beat": {"script": script153},
        "player_handoff": {
            "active_dilemma": "Julian is legally barred from the rehearsal floor for 72 hours under his own compact, leaving Callum, Hannah, Simone, Naomi, and Rafael to carry May 11's showcase entirely alone before Fiona Campbell.",
            "prompt": "Take your silent seat behind glass in Royal Court's dark upper gallery Tuesday evening as the Open-Stage Transatlantic Craft Showcase goes live.",
        },
    }

    # =========================================================================
    # BEAT 154: Tue May 11, 2027 - 18:30:00Z (+27h 00m from Beat 153)
    # Royal Court Downstairs Upper Gallery & Stage (7:30 PM BST / 2:30 PM EDT).
    # THE OPEN-STAGE TRANSATLANTIC CRAFT SHOWCASE!
    # Julian watches completely hands-off from behind the dark upper gallery
    # rail beside Sir Malcolm and Graham Whitaker (enforcing his 72-hour exile
    # cleanly!). Downstairs, Callum, Hannah, Daniel, and Claire/Simone/Naomi/
    # Rafael on the wide live St. Mark screen execute the 82-second modular
    # deck shift AND both plays' climactic silences seamlessly with ZERO
    # director anywhere near the stage, then answer Fiona Campbell's blunt Q&A
    # before Kenneth Hargrave, Robert Gallagher, Moira MacLeod, and Harriet
    # Benton! Audited clean receipts: £15,500 wired straight to Barclays
    # (£52,500 -> £68,000 verified; £22,000 short with 4 days left!).
    # =========================================================================
    p154 = (
        "Twenty-seven hours later on Tuesday evening, May 11, at 7:30 PM BST, keeping every minute of my seventy-two-"
        "hour floor suspension unbroken from the quiet dark rear bench of Royal Court's upper gallery beside Sir "
        "Malcolm Aldridge and Graham Whitaker, I watch without leaning over the rail as Week Four Deputy Callum Reid, "
        "Hannah Doyle, and live-linked Simone, Naomi Delgado, Rafael, and Claire execute the entire forty-five-minute "
        "unedited bare-boards showcase and eighty-two-second Amber Nine deck shift before four hundred Chelsea ticket-"
        "holders, three hundred Manhattan simulcast seats, Robert Gallagher, Harriet Benton, Moira MacLeod, Kenneth "
        "Hargrave, and Dr. Fiona Campbell dead center in Row Four. When applause breaks across both cities, Tessa "
        "confirms fifteen thousand five hundred audited pounds just cleared into Barclays escrow lifting us to sixty-"
        "eight thousand, and Graham Whitaker whispers wryly in the gallery shadows asking how it feels to watch my "
        "own cast outgrow needing me onstage, I keep my voice low and wholly unadorned: "
        '"It feels like the first quiet room I have ever earned honestly, Graham. Listen to Row Four down there: '
        "Callum fixed that locking pin with a carpenter's wedge at nine AM, Claire nailed the twenty-second Amber "
        "Nine crossfade across five time zones, and neither Hannah nor Simone glanced toward this gallery once. "
        "Sixty-eight thousand verified tonight leaves twenty-two thousand pounds short with four days to May "
        "fifteenth. Whatever Dr. Fiona Campbell rules with her Caledonian panel Thursday morning, nobody in London "
        'or New York can ever call this Co-Op one director\'s parlor trick again."'
    )
    script154 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - UPPER GALLERY & STAGE - NIGHT",
        "",
        "7:30 PM BST. Downstairs on Tessa's stripped £13,000 bare boards, Callum Reid angles his wooden chair clean inside Amber Nine while Simone, Naomi Delgado, and Rafael lock their six-inch pivot live across the wide St. Mark screen. Zero seconds wasted. In Row Four, Fiona Campbell caps her pen beside Moira MacLeod, Harriet Benton, Kenneth Hargrave, and Robert Gallagher as four hundred Chelsea patrons rise clapping.",
        "",
        "GALLAGHER",
        "Eighty-two seconds between Manhattan and Sloane Square on raw timber, zero velvet, and their own director locked behind upstairs glass by union minutes! Print that on Sunday, Owen!",
        "",
        "FIONA",
        "Hold the applause one minute, Miss Doyle and Mr. Reid. Direct question for the open ledger: when a director slips on Monday and sits upstairs Tuesday, who signs off if August previews run ragged in Edinburgh?",
        "",
        "Hannah Doyle steps cleanly to the apron lip beside Callum Reid and Gareth Price's unlocked ledger.",
        "",
        "HANNAH",
        "All five leads under rotating weekly deputies, Dr. Campbell, with Daniel's text locked under Guild copyright and both Equity unions auditing every note. We do not hide cracks; we log them in ink and fix the timber pin by nine AM.",
        "",
        "Tessa Byrne steps beside the probate table reading a live Barclays clearing slip aloud to both cities.",
        "",
        "TESSA",
        f"""Audited tonight across four hundred Chelsea seats, three hundred New York simulcast tickets, and thirty-two small independent arts patrons: fifteen thousand five hundred clean pounds clearing straight into Barclays escrow! That lifts verified Co-Op funds from fifty-two thousand five hundred to sixty-eight thousand pounds, twenty-two thousand short with four days left! {sc("W", "grp_production_equity", "grp_production_equity", 75, {"resources": "68000_verified_vs_90000_may_15_gate_22000_short_with_4_days_left_after_15500_showcase"}, "May 11 Open-Stage Transatlantic Craft Showcase raised £15,500 verified, lifting Barclays escrow to £68,000")}""",
        "",
        "Upstairs in the shadowed gallery bench, Graham Whitaker removes his steel spectacles, glancing dryly at Julian beside Sir Malcolm.",
        "",
        "WHITAKER",
        "Fifteen thousand five hundred without a single corporate donor table, and zero charity risk. Tell me straight, Mr. Kaczmarek: how does it feel sitting behind gallery glass watching five actors outgrow needing you down there?",
        "",
        "JULIAN",
        "It feels like the first quiet room I have ever earned honestly, Graham. Listen to Row Four down there: Callum fixed that locking pin with a carpenter's wedge at nine AM, Claire nailed the twenty-second Amber Nine crossfade across five time zones, and neither Hannah nor Simone glanced toward this gallery once. Sixty-eight thousand verified tonight leaves twenty-two thousand pounds short with four days to May fifteenth. Whatever Dr. Fiona Campbell rules with her Caledonian panel Thursday morning, nobody in London or New York can ever call this Co-Op one director's parlor trick again.",
        "",
        "SIR MALCOLM",
        "Look at Row Four, Graham: Fiona Campbell just asked Kenneth Hargrave and Moira MacLeod for a word in the stalls. Thursday eleven AM upstairs decides Edinburgh.",
    ])

    beat154 = {
        "turn_metadata": {
            "beat_id": 154,
            "scene_title": "Behind Gallery Glass: Sixty-Eight Thousand",
            "location_id": "royal_court_downstairs",
            "in_world_timestamp": "2027-05-11T18:30:00Z",
            "in_world_day_label": "Tuesday, May 11, 2027 | 7:30 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "27 hours",
            "calendar_check": "Advances monotonically +27h from Beat 153 (Mon May 10 15:30:00Z -> Tue May 11 18:30:00Z; 7:30 PM BST London / 2:30 PM EDT NYC).",
            "why_cut_here": "Delivers the exhilarating director-free Open-Stage Transatlantic Craft Showcase (uniting Beat 114's bare boards, Beat 118's sideways chair, Beat 137's six-inch pivot, and Julian's live 72-hour exile), lifting escrow to £68,000 (£22K short, 4 days left) as Fiona Campbell confers with Kenneth Hargrave and Moira MacLeod.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The five leads want to prove sovereign craft to Fiona Campbell without Julian on the floor; Fiona tests whether their governance holds under blunt live questioning.",
                    "what_if_they_fail": "Any collapse without Julian validates Finch's claim that the Co-Op is fragile theater hype and kills May 15.",
                    "why_now": "Tuesday night May 11, four days from May 15's £90,000 cutoff and 39 hours before Fiona Campbell's Thursday 11:00 AM panel ruling.",
                },
                "value_charge_flip": "may_15_escrow: 52500_uphill_climb -> 68000_verified_22000_short_with_caledonian_panel_swayed",
                "active_opposition_and_clock": "Thursday 11:00 AM Fiona Campbell panel verdict; Friday 4:45 PM Barclays final clearing; Saturday May 15 5:00 PM £90K gate (£22K short).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Watching his own ensemble soar without him onstage is the ultimate test of Julian's transformation from Svengali ego to genuine stewardship. SHOULD: Honor the 72-hour suspension behind glass and let shared craft speak for itself.",
            "pressure_and_dilemma": "Even a dazzling £15,500 night still leaves a hard £22,000 hole four days before May 15—meaning everything now hinges on Fiona Campbell's unsentimental Thursday panel ruling.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone performs live on the Manhattan screen with total freedom, trusting Julian completely behind upstairs glass.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "100% open-ledger ticket and small-patron accounting clears £15,500 straight into Barclays with zero billionaire capital.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "All five leads prove the shared modular twin-bill works live before Harriet Benton and Moira MacLeod.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Julian remains strictly behind gallery glass honoring hour 27 of his 72-hour floor suspension while Week 4 Deputy Callum Reid chairs the showcase cleanly.",
                },
                {
                    "trigger_id": "trg_lyceum_slot_solvency_escrow_gate",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_tessa", "npc_martha", "npc_moira", "npc_harriet", "npc_sir_malcolm", "npc_alistair", "npc_kenneth", "npc_daniel"],
                    "interaction_or_collision": "Verified Barclays escrow jumps to £68,000 vs £90,000 (£22,000 short with 4 days left).",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Clause Two (May 11 Open-Stage Showcase with 100% net proceeds to Barclays escrow) fulfilled cleanly under Graham Whitaker's direct witness.",
                },
            ],
            "who_knows_what": {
                "npc_whitaker": {
                    "knows": [
                        "The showcase cleared £15,500 clean with zero charity liability",
                        "Julian accepted his 72-hour exile behind gallery glass with genuine calm and pride in his actors",
                    ],
                    "falsely_believes": [
                        "Caledonian Arts Trust will probably restore the full £85,000 grant Thursday morning",
                    ],
                    "hides": [
                        "Unexpected personal respect for Julian Kaczmarek's genuine lack of ego behind the gallery rail",
                    ],
                    "must_not_know": [
                        "That Fiona Campbell will award strictly £26,500 first-tranche rather than a blank £85,000 check",
                    ],
                    "nested_tom": [
                        "Whitaker believes Sir Malcolm made the right call back in January's 7-2 vote",
                    ],
                },
                "npc_kenneth": {
                    "knows": [
                        "Fiona Campbell just pulled him aside in the stalls to verify Hargrave Estate's clarification letter personally",
                        "The Co-Op proved real bare-boards craft before four hundred Londoners and three hundred New Yorkers",
                    ],
                    "falsely_believes": [
                        "His October commercial license restricts Alistair Finch to autumn West End dates only",
                    ],
                    "hides": [
                        "Warm pride watching the exact raw Scottish stage ethos his uncle cherished alive in Sloane Square",
                    ],
                    "must_not_know": [
                        "That Alistair Finch's solicitors tucked a 60-day regional tryout rider into his October contract permitting an August King's Theatre Edinburgh run",
                    ],
                    "nested_tom": [
                        "Kenneth believes Finch's Edinburgh interference is effectively finished once Fiona Campbell rules Thursday",
                    ],
                },
            },
            "cause_and_effect": "Enforcing Beat 153's 72-hour floor exile behind gallery glass, Julian watches Callum, Hannah, Simone, Naomi, and Rafael deliver a seamless director-free showcase -> Because of that, £15,500 clears live into Barclays (£68K verified) and Fiona Campbell pulls Kenneth Hargrave and Moira MacLeod aside in Row Four -> Irreversible consequence: Everything narrows to Thursday 11:00 AM's Caledonian Arts Trust panel ruling to close the final £22,000.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_whitaker",
                    "obvious_cliche_reaction": "Gives a tearful apology for ever doubting art.",
                    "original_chosen_reaction": "Stays wry and accountant-dry ('without a single corporate donor table, and zero charity risk') while asking Julian the single sharpest ego question in the building.",
                    "new_light_reframe": "Highlights the implicit craft-over-ego theme cleanly without naming frameworks or turning sentimental.",
                    "voice_fingerprint_check": "Dry City-accountant wit ('how does it feel sitting behind gallery glass watching five actors outgrow needing you down there?').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet stillness realizing the room actually works better without a puppeteer—genuine meaning replacing old Svengali hunger.",
                    "whole_life_pressure": "39 hours until Fiona Campbell's Thursday morning verdict decides whether May 15 clears.",
                    "sensory_perceptions": {
                        "sight": "Four hundred Chelsea patrons clapping over Tessa's bare timber while Fiona Campbell speaks quietly with Kenneth Hargrave in Row Four.",
                        "hearing": "Robert Gallagher's gravelly laugh rising clearly to the upper rail.",
                        "touch_and_kinesthetics": "Cool gallery bench steady beneath his palms.",
                        "smell": "Warm theater air and old cedar railings.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 56 standing hands-off at St. Mark's back rail during Critics' Preview—now amplified across two oceans."],
                    "emotions": {
                        "surface_emotion": "serene_unarmored_pride",
                        "hidden_underlying_emotion": "deep_quiet_meaning_and_belonging",
                    },
                    "needs": ["Hear Fiona Campbell's Thursday panel verdict cleanly and clear Friday's Barclays wire"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_whitaker",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, grudging admiration watching Julian show zero vanity behind the glass.",
                    "whole_life_pressure": "Needs to verify Barclays clearing confirmations personally Friday afternoon.",
                    "sensory_perceptions": {
                        "sight": "Tessa reading £68,000 aloud from a clean Barclays slip.",
                        "hearing": "Julian answering his question with zero false modesty and zero ego.",
                        "touch_and_kinesthetics": "Steel spectacles resting folded in his breast pocket.",
                        "smell": "Dusty upper-gallery wood.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Beat 146 dismissing theater passion as adjectives—seeing real arithmetic prove itself onstage tonight."],
                    "emotions": {
                        "surface_emotion": "dry_respectful_cool",
                        "hidden_underlying_emotion": "quiet_hope_fiona_campbell_clears_the_last_22k_thursday",
                    },
                    "needs": ["Monitor Barclays escrow Friday afternoon and sign off cleanly if £90K clears"],
                    "intentions": "Walk downstairs with Sir Malcolm to greet Kenneth Hargrave and Fiona Campbell.",
                    "internal_monologue": "Well. Fifteen thousand five hundred pounds in daylight and not one penny of debt. If Fiona Campbell clears twenty-two thousand Thursday morning, I will owe Julian Kaczmarek a proper Scotch.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, focused readiness receiving word that Chelsea's showcase sold out and Fiona Campbell attended.",
                    "whole_life_pressure": "Executing final countersignatures on King's Theatre Edinburgh and Peter Halvorsen's August contract by Friday noon.",
                    "sensory_perceptions": {
                        "sight": "Peter Halvorsen's signed August director agreement arriving via courier scan on his Mayfair desk.",
                        "hearing": "Quiet London night rain.",
                        "touch_and_kinesthetics": "Heavy gold pen signing Lothian Stage Freight's exclusive August Edinburgh haulage contract.",
                        "smell": "Leather and dark espresso.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Beat 141 Kenneth Hargrave's solicitor emailing a Sunday morning courtesy copy without warning."],
                    "emotions": {
                        "surface_emotion": "razor_cold_efficiency",
                        "hidden_underlying_emotion": "savage_pleasure_holding_the_king_theatre_checkmate_for_sunday",
                    },
                    "needs": ["Keep King's Theatre, Halvorsen, and Lothian Stage Freight strictly embargoed until Sunday morning May 16"],
                    "intentions": "Lock the embargoed Sunday Times press release with his PR desk for 6:00 AM Sunday May 16.",
                    "internal_monologue": "Let Fiona Campbell hand them enough Scottish cash to scrape past ninety thousand Saturday. Sunday morning at six AM, Peter Halvorsen and the King's Theatre blow the doors off their celebration.",
                    "offscreen_activity": "Countersigns Peter Halvorsen's August King's Theatre director contract and Lothian Stage Freight's exclusive Edinburgh haulage lock, embargoing the press announcement for Sunday morning May 16.",
                },
            ],
        },
        "screenplay_beat": {"script": script154},
        "player_handoff": {
            "active_dilemma": "Escrow stands at £68,000 (£22,000 short with 4 days left) as Dr. Fiona Campbell convenes her Caledonian Arts Trust sub-committee ahead of Thursday 11:00 AM.",
            "prompt": "Meet Dr. Fiona Campbell, Moira MacLeod, Harriet Benton, and your London company upstairs in Royal Court's boardroom Thursday morning at 11:00 AM for Caledonian's ruling.",
        },
    }

    # =========================================================================
    # BEAT 155: Thu May 13, 2027 - 10:00:00Z (+39h 30m from Beat 154)
    # Royal Court Boardroom, London (11:00 AM BST).
    # DR. FIONA CAMPBELL'S UNSENTIMENTAL RULING: Still 5.5 hours shy of
    # Julian's 72-hour floor suspension ending (meeting cleanly in the upstairs
    # boardroom, NOT the stage!). Fiona refuses a fairy-tale £85,000 windfall,
    # awarding strictly £26,500 verified First-Tranche Scottish Repertory
    # Touring Grant (lifting escrow from £68,000 -> £94,500 once Barclays clears
    # tomorrow!), holding the remaining £35,000 Scottish grant strictly
    # contingent on June 15's £240K gate AND hiring local Scottish technical crew!
    # =========================================================================
    p155 = (
        "Thirty-nine hours later on Thursday morning, May 13, at 11:00 AM BST inside Royal Court's upstairs boardroom, "
        "keeping cleanly off the downstairs rehearsal stage with five hours still left on my seventy-two-hour floor "
        "suspension, I sit beside Tessa Byrne, Daniel, Hannah Doyle, Callum Reid, Gareth Price, Moira MacLeod, and "
        "Harriet Benton as Caledonian Arts Trust chair Dr. Fiona Campbell opens her leather folio across the oak. "
        "When Fiona bluntly informs us she is NOT restoring Alistair Finch's blocked eighty-five thousand pounds in "
        "one sentimental lump sum, yet awards a verified twenty-six-thousand-five-hundred-pound First-Tranche Scottish "
        "Repertory Grant wired immediately into Barclays ahead of tomorrow's clearing, specifically citing Monday's "
        "honest floor suspension and Tuesday's director-free showcase, while gating her remaining thirty-five thousand "
        "pounds strictly on June fifteenth's full two hundred forty thousand AND hiring Scottish local technical crew "
        "in Edinburgh, I meet her cool Glasgow gaze without asking for one extra penny: "
        '"Twenty-six thousand five hundred pounds wired cleanly before Friday clearing puts Barclays at ninety-four '
        "thousand five hundred against May fifteenth's ninety-thousand-pound Lyceum gate, Dr. Campbell, with zero "
        "secret loans and zero deferred cast wages. Thank you for not giving us easy charity money, because gating "
        "your second thirty-five-thousand-pound tranche on June fifteenth's full two hundred forty thousand AND "
        "union Scottish technical crew keeps our Co-Op honest in Edinburgh. Tessa, send Barclays' clearing wire "
        "instructions right now, and Callum, at four-thirty-two PM today when my seventy-two hours run out cleanly, "
        'you decide whether I earn my floor pass back for Saturday\'s final Chelsea curtain."'
    )
    script155 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - BOARDROOM - LATE MORNING",
        "",
        "11:00 AM BST. Bright London daylight fills the oak table. Dr. Fiona Campbell opens a crisp navy folio opposite Julian, Tessa, Daniel, Hannah Doyle, Callum Reid, Gareth Price, Moira MacLeod, and Harriet Benton.",
        "",
        "FIONA",
        "Let us dispense with suspense, Tessa and Julian. Alistair Finch's unauthorized Clause Seven-C addendum disgusted our trustees, yet Caledonian Arts Trust does not write eighty-five-thousand-pound sympathy cheques to punish West End producers. My sub-committee voted at nine AM strictly on what I witnessed in your stalls Monday afternoon and Tuesday evening: an ensemble bold enough to suspend its own director for seventy-two hours, a director honest enough to walk upstairs without hiring lawyers, and eighty-two seconds of raw stagecraft that did not need a single velvet drape.",
        "",
        "Fiona slides a stamped Scottish grant authorization squarely across the oak to Tessa Byrne.",
        "",
        "FIONA",
        f"""Caledonian Arts Trust authorizes a verified twenty-six-thousand-five-hundred-pound First-Tranche Scottish Repertory Touring Grant, wiring directly to Royal Court's Barclays escrow desk today so it clears before Friday's bank cutoff. Our remaining thirty-five thousand pounds stays locked strictly contingent on two hard June fifteenth proofs: full two-hundred-forty-thousand-pound Co-Op solvency, AND contracted Scottish local technical crew on the Royal Lyceum deck. {sc("W", "grp_production_equity", "grp_production_equity", 75, {"resources": "26500_caledonian_tranche_one_grant_wired_toward_94500_barclays_clearing_tomorrow"}, "Dr. Fiona Campbell awarded Caledonian's £26,500 First-Tranche Touring Grant, pushing projected Barclays escrow to £94,500")}""",
        "",
        "HARRIET",
        "Sixty-eight thousand plus twenty-six thousand five hundred equals ninety-four thousand five hundred pounds! Clear that wire at Barclays tomorrow afternoon, Tessa, and National Theatre's sixty thousand locks permanently onto the Royal Lyceum!",
        "",
        "JULIAN",
        "Twenty-six thousand five hundred pounds wired cleanly before Friday clearing puts Barclays at ninety-four thousand five hundred against May fifteenth's ninety-thousand-pound Lyceum gate, Dr. Campbell, with zero secret loans and zero deferred cast wages. Thank you for not giving us easy charity money, because gating your second thirty-five-thousand-pound tranche on June fifteenth's full two hundred forty thousand AND union Scottish technical crew keeps our Co-Op honest in Edinburgh. Tessa, send Barclays' clearing wire instructions right now, and Callum, at four-thirty-two PM today when my seventy-two hours run out cleanly, you decide whether I earn my floor pass back for Saturday's final Chelsea curtain.",
        "",
        "Callum Reid grins dryly across the oak, pulling Julian's red floor lanyard halfway out of his jacket pocket.",
        "",
        "CALLUM",
        "Four-thirty-two PM sharp, Julian, not four-thirty-one. And bring biscuits for the carpenter who planed our locking pin.",
        "",
        "MOIRA",
        "Wait until Barclays stamps ninety-four thousand five hundred Friday afternoon, everybody. Saturday at five PM sharp I sign the Royal Lyceum lock in permanent Edinburgh ink.",
    ])

    beat155 = {
        "turn_metadata": {
            "beat_id": 155,
            "scene_title": "Caledonian's First Tranche: Twenty-Six Five",
            "location_id": "royal_court_boardroom",
            "in_world_timestamp": "2027-05-13T10:00:00Z",
            "in_world_day_label": "Thursday, May 13, 2027 | 11:00 AM BST",
        },
        "author_simulation": {
            "time_step_duration": "39 hours 30 minutes",
            "calendar_check": "Advances monotonically +39h 30m from Beat 154 (Tue May 11 18:30:00Z -> Thu May 13 10:00:00Z; 11:00 AM BST London).",
            "why_cut_here": "Delivers Dr. Fiona Campbell's grounded, unsentimental £26,500 First-Tranche grant (pushing Barclays escrow to £94,500 vs £90,000!) while attaching a real Scottish-crew condition for June 15—which will collide violently with Alistair Finch's Lothian Stage Freight lockout in Beat 159!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The Co-Op needs at least £22,000 conflict-free from Fiona Campbell before Friday banking cutoff; Fiona refuses a blank sympathy check and binds her grant to verified open-ledger governance and Scottish crew.",
                    "what_if_they_fail": "Any delay past Friday 4:45 PM Barclays clearing loses the Royal Lyceum and NT's £60K Saturday at 5:00 PM.",
                    "why_now": "11:00 AM Thursday, 29.75 hours before Friday's UK banking clearing cutoff.",
                },
                "value_charge_flip": "may_15_survival: 22000_short -> 94500_authorized_4500_clear_pending_barclays_settlement",
                "active_opposition_and_clock": "Friday 4:45 PM Barclays bank clearing; Saturday May 15 5:00 PM Lyceum verification; June 15 £240K gate + Scottish crew mandate.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Fiona Campbell's £26,500 grant saves May 15 cleanly yet still leaves £85,500 to raise before June 15 AND mandates local Scottish technical crew in Edinburgh. SHOULD: Wire Barclays cleanly without celebrating early and honor every last hour of the 72-hour floor exile.",
            "pressure_and_dilemma": "The Scottish technical-crew condition looks harmless and fair today—unknowingly planting a brutal collision with Alistair Finch's hidden Lothian Stage Freight monopoly on May 16.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian remains in London through Saturday's 5:00 PM Lyceum certification before flying home to Simone Saturday night.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Zero secret loans, zero deferred wages, zero billionaire rescue capital touched to bridge May 15.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Fiona Campbell gates Caledonian's remaining £35K on June 15's £240K solvency AND local Scottish technical crew.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Hour 66.5 of Julian's 72-hour floor exile; expires cleanly at 4:32 PM BST today with Callum Reid returning his floor lanyard.",
                },
                {
                    "trigger_id": "trg_lyceum_slot_solvency_escrow_gate",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_tessa", "npc_martha", "npc_moira", "npc_harriet", "npc_sir_malcolm", "npc_alistair", "npc_kenneth", "npc_daniel"],
                    "interaction_or_collision": "£68,000 + £26,500 = £94,500 wired toward Friday's Barclays clearing ahead of Saturday May 15's 5:00 PM £90K gate.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Zero boardroom leaks occurred; Whitaker's deed held Royal Court's charity indemnity completely intact.",
                },
            ],
            "who_knows_what": {
                "npc_fiona": {
                    "knows": [
                        "Caledonian's £26,500 First-Tranche grant clears Barclays tomorrow pushing escrow to £94,500",
                        "Her second £35,000 tranche requires full June 15 solvency plus Scottish technical crew in Edinburgh",
                    ],
                    "falsely_believes": [
                        "Lothian Stage Freight and standard Edinburgh deck contractors will be freely available to hire next week",
                    ],
                    "hides": [
                        "Warm satisfaction watching Julian treat her tough Scottish-crew rider with instant respect instead of haggling",
                    ],
                    "must_not_know": [
                        "That Alistair Finch already signed an exclusive August lock-up with Lothian Stage Freight",
                    ],
                    "nested_tom": [
                        "Fiona believes this Co-Op has a genuine fighting chance to take August Edinburgh cleanly",
                    ],
                },
                "npc_harriet": {
                    "knows": [
                        "National Theatre's £60,000 technical co-commission locks permanently onto the Royal Lyceum once Barclays stamps £94,500 tomorrow",
                    ],
                    "falsely_believes": [
                        "Closing the remaining £85,500 before June 15 will be straightforward once Caledonian's £35K second tranche unlocks",
                    ],
                    "hides": [
                        "Bright relief knowing her South Bank board can no longer pull her £60,000 co-commission",
                    ],
                    "must_not_know": [
                        "That Alistair Finch is about to add £28,000 in unplanned Scottish haulage/build costs while dropping Peter Halvorsen four blocks away",
                    ],
                    "nested_tom": [
                        "Harriet believes Alistair Finch finally ran out of legal road in Scotland",
                    ],
                },
            },
            "cause_and_effect": "Following Beat 154's director-free showcase, Dr. Fiona Campbell refuses a sentimental £85K windfall yet awards a £26,500 First-Tranche Scottish grant -> Because of that, Barclays escrow heads to £94,500 ahead of Friday clearing while a Scottish local-crew condition attaches to June 15 -> Irreversible consequence: May 15's £90K gate is poised to clear cleanly, unknowingly priming the Scottish haulage trap awaiting on May 16.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_fiona",
                    "obvious_cliche_reaction": "Restores the entire £85,000 immediately with a grand speech defeating Finch forever.",
                    "original_chosen_reaction": "Explicitly refuses an £85K 'sympathy cheque,' authorizes strictly £26,500 First-Tranche to clear May 15 honestly, and ties £35K more to June 15 solvency and hiring Scottish crew.",
                    "new_light_reframe": "Maintains hard realistic UK arts-grant discipline AND seeds Beat 159's freight-lockout collision seamlessly.",
                    "voice_fingerprint_check": "Unsentimental Glasgow grantmaker precision ('does not write eighty-five-thousand-pound sympathy cheques').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear, level steadiness balancing quiet exhilaration over £94,500 against healthy vigilance until Barclays actually clears tomorrow.",
                    "whole_life_pressure": "Five hours left on his 72-hour floor suspension; already eyeing Saturday evening's BA Heathrow-to-JFK flight back to Simone.",
                    "sensory_perceptions": {
                        "sight": "Fiona Campbell's stamped Scottish grant authorization sliding across oak beside Callum's half-drawn red lanyard.",
                        "hearing": "Harriet Benton running the £94,500 arithmetic with bright relief.",
                        "touch_and_kinesthetics": "Warm pen cap cool against his fingertips.",
                        "smell": "Chelsea spring breeze and strong morning tea.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Beat 140 standing at £48,000 vs £90,000 three weeks ago wondering how forty-two thousand pounds could ever clear clean."],
                    "emotions": {
                        "surface_emotion": "steady_unsentimental_gratitude",
                        "hidden_underlying_emotion": "quiet_awe_that_owning_his_monday_slip_was_what_won_fiona_campbell",
                    },
                    "needs": ["Watch Barclays clear £94,500 Friday afternoon and receive Callum's floor pass cleanly at 4:32 PM"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_callum",
                    "entity_type": "human",
                    "unconscious_effects": "Warm Scottish humor softening Monday's sharp disciplinary edge into deep peer trust.",
                    "whole_life_pressure": "Final three sold-out performances of Winter Quarters at Royal Court run tonight through Saturday.",
                    "sensory_perceptions": {
                        "sight": "Red floor lanyard dangling clean from his wool jacket pocket.",
                        "hearing": "Julian asking him to decide whether he earns his floor pass back at 4:32 PM.",
                        "touch_and_kinesthetics": "Woven lanyard strap smooth between thumb and forefinger.",
                        "smell": "Old oak and tea steam.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Beat 153 halting the entire room when Julian stepped off-mic onto his floor."],
                    "emotions": {
                        "surface_emotion": "dry_affectionate_command",
                        "hidden_underlying_emotion": "deep_solidarity_with_julian_and_hannah",
                    },
                    "needs": ["Return Julian's lanyard at 4:32 PM sharp and close Winter Quarters' final Chelsea week cleanly"],
                    "intentions": "Hand the pass back on the dot at 4:32 PM and celebrate Barclays clearing tomorrow.",
                    "internal_monologue": "Four-thirty-two PM sharp, plus biscuits for the carpenter. Never thought I would say it in January, yet I would walk into Edinburgh behind this lot blindfolded.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp producer relief mixing with vigilant eye on St. Mark's slightly softer mid-May weekend advance.",
                    "whole_life_pressure": "St. Mark Week 24 midweek advance sits at 90.6% as early summer Broadway competition heats up.",
                    "sensory_perceptions": {
                        "sight": "90.6% circled lightly in pencil on her St. Mark Friday projection sheet.",
                        "hearing": "Tessa's jubilant London voicemail buzzing on her desk phone.",
                        "touch_and_kinesthetics": "Warm coffee mug beside her alligator folio.",
                        "smell": "Midtown rain and espresso.",
                        "taste": "Dark roast coffee.",
                    },
                    "triggered_memories": ["Beat 129 watching post-Easter traffic dip St. Mark to 89.4%."],
                    "emotions": {
                        "surface_emotion": "fierce_relieved_focus",
                        "hidden_underlying_emotion": "quiet_unease_seeing_week_24_hover_just_six_tenths_above_clause_four",
                    },
                    "needs": ["Keep St. Mark cleanly above 90.0% through Sunday Week 24 so Clause Four never snaps shut again"],
                    "intentions": "Monitor Friday and Saturday box-office pacing tightly while celebrating tomorrow's Barclays clearing.",
                    "internal_monologue": "Ninety-four thousand five hundred in London! Thank God. Now let us make damn sure Broadway stays north of ninety-point-zero Sunday so Ronald Weiss stays quiet.",
                    "offscreen_activity": "Monitors St. Mark's Week 24 box-office advance ticking slightly tight at 90.6% while preparing for Friday's Barclays clearing confirmation.",
                },
            ],
        },
        "screenplay_beat": {"script": script155},
        "player_handoff": {
            "active_dilemma": "Dr. Fiona Campbell authorized £26,500 First-Tranche wiring toward Friday's 4:45 PM Barclays bank clearing—pushing escrow to £94,500.",
            "prompt": "Sit beside Sir Malcolm, Graham Whitaker, Tessa, Daniel, and Gareth Price Friday at 4:45 PM BST as Barclays' final bank clearing hits before Saturday's May 15 deadline.",
        },
    }

    # =========================================================================
    # BEAT 156: Fri May 14, 2027 - 15:45:00Z (+29h 45m from Beat 155)
    # Royal Court Boardroom, London (4:45 PM BST / 11:45 AM EDT).
    # BARCLAYS FINAL CLEARING: £94,500.00 CLEARED CONFLICT-FREE!
    # Julian wears his returned floor lanyard cleanly (72-hour exile expired
    # Thu 4:32 PM). Graham Whitaker & external auditors certify Barclays clean
    # at 4:45 PM sharp—£4,500 above May 15's £90,000 cutoff! Yet Martha flags
    # a quiet realistic warning from NYC: Week 24 advance sits tight at 90.4%
    # heading into the weekend, and Ronald Weiss is watching June 15 like a hawk.
    # =========================================================================
    p156 = (
        "Thirty hours later on Friday afternoon, May 14, at 4:45 PM BST back in Royal Court's oak boardroom with my "
        "returned floor pass resting cleanly on my lapel after Callum lifted my seventy-two-hour exile yesterday "
        "afternoon, I stand beside Tessa Byrne, Daniel, Hannah Doyle, Callum Reid, Gareth Price, Sir Malcolm Aldridge, "
        "and Graham Whitaker as Royal Court's external auditor refreshes the Barclays escrow ledger at UK banking "
        "cutoff while Martha Rosen and Greg Okafor watch live from Manhattan. Seeing ninety-four thousand five "
        "hundred conflict-free pounds stamp cleared in black ink ahead of tomorrow's five PM Edinburgh deadline, "
        "even as Martha warns quietly from New York that Week Twenty-Four Broadway advance tightened to ninety-point-"
        "four percent ahead of summer competition, I keep both feet planted on the exact math ahead: "
        '"Ninety-four thousand five hundred pounds cleared at Barclays before banking cutoff, Graham and Sir Malcolm, '
        "every single pound verified conflict-free with zero secret loans, zero deferred wages, and zero billionaire "
        "bailouts. Tomorrow at four-fifty PM Moira MacLeod and Harriet Benton certify the May fifteenth gate closed, "
        "locking the Royal Lyceum and sixty thousand pounds of National Theatre co-commission so our tally hits one "
        "hundred fifty-four thousand five hundred. Nobody gets drunk tonight: we still owe eighty-five thousand five "
        "hundred clean pounds by June fifteenth, and Martha just told us Week Twenty-Four on Broadway sits at ninety-"
        "point-four percent. Close Winter Quarters' final Chelsea matinee and evening tomorrow with everything you "
        'own, Hannah and Callum; after five PM certification I catch the seven o\'clock Heathrow jet straight back to '
        'Simone and St. Mark."'
    )
    script156 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - BOARDROOM - LATE AFTERNOON",
        "",
        "4:45 PM BST. Rain clears off Chelsea roofs. Royal Court's senior auditor refreshes the Barclays escrow ledger reading £94,500.00 CLEARED beside Sir Malcolm, Graham Whitaker, Tessa, Daniel, Hannah Doyle, Callum Reid, Gareth Price, and Julian while Martha and Greg Okafor watch from Manhattan.",
        "",
        "WHITAKER",
        f"""Four-forty-five PM bank cutoff. Forty-eight thousand opening escrow, four thousand five hundred Broadway Week Twenty-Three surplus, fifteen thousand five hundred May eleventh showcase receipts, and twenty-six thousand five hundred Caledonian Arts Trust First-Tranche grant: ninety-four thousand five hundred pounds cleared conflict-free. External audit certifies May fifteenth satisfied four thousand five hundred pounds to the good, Sir Malcolm. {sc("W", "grp_production_equity", "grp_production_equity", 75, {"resources": "94500_cleared_barclays_conflict_free_4500_above_90000_may_15_lyceum_gate", "alert_level": "barclays_94500_cleared_awaiting_saturday_5pm_lyceum_certification"}, "Barclays cleared £94,500 conflict-free ahead of Saturday May 15's 5:00 PM Lyceum deadline")}""",
        "",
        "Graham Whitaker caps his fountain pen cleanly and slides one dry nod across the oak directly at Julian.",
        "",
        "WHITAKER",
        "I owe you a proper Scotch next time you pass Threadneedle Street, Mr. Kaczmarek. Not one charity rule bent, and not one leak out of this room.",
        "",
        "MARTHA (ON SCREEN)",
        f"""Celebrate for ninety seconds, London, then hear New York's weather report: St. Mark Week Twenty-Four advance tightened to ninety-point-four percent heading into tomorrow's two-show day as summer revivals open down Forty-Fifth Street. Ronald Weiss rang at ten AM reminding me Clause Four snaps straight back shut if Broadway slips under ninety again! {sc("M", "person_or_agent", "npc_martha", 25, {"emotional": "fierce_relieved_focus -> vigilant_margin_alertness", "knowledge_gained": "Confirmed Barclays cleared £94,500 while flagging St. Mark Week 24 tightening to 90.4%"}, "Martha celebrated Barclays clearing £94,500 while warning Broadway Week 24 tightened to 90.4%")}""",
        "",
        "JULIAN",
        "Ninety-four thousand five hundred pounds cleared at Barclays before banking cutoff, Graham and Sir Malcolm, every single pound verified conflict-free with zero secret loans, zero deferred wages, and zero billionaire bailouts. Tomorrow at four-fifty PM Moira MacLeod and Harriet Benton certify the May fifteenth gate closed, locking the Royal Lyceum and sixty thousand pounds of National Theatre co-commission so our tally hits one hundred fifty-four thousand five hundred. Nobody gets drunk tonight: we still owe eighty-five thousand five hundred clean pounds by June fifteenth, and Martha just told us Week Twenty-Four on Broadway sits at ninety-point-four percent. Close Winter Quarters' final Chelsea matinee and evening tomorrow with everything you own, Hannah and Callum; after five PM certification I catch the seven o'clock Heathrow jet straight back to Simone and St. Mark.",
        "",
        "HANNAH",
        "Ten straight weeks sold one hundred percent solid on bare timber, and tomorrow night Sloane Square bows out clean. Go catch your plane tomorrow, Julian; we will bring the sideways chair north to Edinburgh.",
        "",
        "DANIEL",
        "Eighty-five thousand five hundred left in thirty-one days, plus Fiona Campbell's thirty-five-thousand-pound second tranche waiting on June fifteenth. For the first time since April, the math actually breathes.",
    ])

    beat156 = {
        "turn_metadata": {
            "beat_id": 156,
            "scene_title": "Ninety-Four Thousand Five Hundred Cleared",
            "location_id": "royal_court_boardroom",
            "in_world_timestamp": "2027-05-14T15:45:00Z",
            "in_world_day_label": "Friday, May 14, 2027 | 4:45 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "29 hours 45 minutes",
            "calendar_check": "Advances monotonically +29h 45m from Beat 155 (Thu May 13 10:00:00Z -> Fri May 14 15:45:00Z; 4:45 PM BST London / 11:45 AM EDT NYC).",
            "why_cut_here": "Certifies Barclays clearing £94,500 conflict-free ahead of Saturday May 15's 5:00 PM deadline (turning Graham Whitaker into a dry, earned ally) while planting Martha's warning that Week 24 Broadway advance tightened to 90.4%—building quiet dramatic irony before Sunday's Midpoint Reversal.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Tessa, Julian, and Whitaker need Barclays final clearing stamped before 4:45 PM UK banking cutoff; Martha insists London not forget Broadway's tight 90.4% Week 24 margin.",
                    "what_if_they_fail": "Any clearing hitch leaves Saturday's 5:00 PM Lyceum deadline dead; any Broadway slip below 90% re-triggers Clause Four.",
                    "why_now": "4:45 PM Friday UK bank clearing cutoff, 24 hours before Saturday May 15's 5:00 PM formal verification.",
                },
                "value_charge_flip": "barclays_escrow: 42000_short_18_days_ago -> 94500_cleared_clean_yet_broadway_tightens_to_90_4pct",
                "active_opposition_and_clock": "Saturday May 15 5:00 PM Lyceum certification; Sunday Week 24 Broadway close (90.4% advance); June 15 £240K gate (£85,500 remaining); hidden May 16 Finch/Halvorsen counter-strike.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Barclays clearing £94,500 feels like winning the war, yet £85,500 remains before June 15 and St. Mark's summer margin just shrank to 0.4% above Clause Four. SHOULD: Lock Saturday's Lyceum certification cleanly and fly back to hold Broadway steady.",
            "pressure_and_dilemma": "Daniel says 'for the first time since April, the math actually breathes'—heightening classic HBO tragic irony right ahead of Alistair Finch's May 16 King's Theatre detonation.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian plans to catch Saturday 7:00 PM BST Heathrow flight landing JFK 9:50 PM EDT to meet Simone on Grove Street.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Martha warns Week 24 Broadway advance tightened to 90.4%, putting Clause Four's 90.0% floor back in view as summer opens.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "With £94.5K cleared + £60K NT locking tomorrow, £85,500 remains due June 15.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Julian's 72-hour floor exile expired cleanly Thursday 4:32 PM; Callum returned his floor pass in open daylight.",
                },
                {
                    "trigger_id": "trg_lyceum_slot_solvency_escrow_gate",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_tessa", "npc_martha", "npc_moira", "npc_harriet", "npc_sir_malcolm", "npc_alistair", "npc_kenneth", "npc_daniel"],
                    "interaction_or_collision": "£94,500 cleared Barclays conflict-free; awaits Moira MacLeod's formal Saturday 5:00 PM certification tomorrow.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Graham Whitaker praises zero leaks and zero bent charity rules; £75K remains locked cleanly through September 15.",
                },
            ],
            "who_knows_what": {
                "npc_daniel": {
                    "knows": [
                        "Barclays cleared £94,500 conflict-free, beating May 15's £90,000 gate by £4,500",
                        "St. Mark Week 24 advance sits tight at 90.4% heading into Saturday",
                    ],
                    "falsely_believes": [
                        "The remaining £85,500 before June 15 will stay fixed at £85,500 with no sudden Edinburgh cost spikes",
                    ],
                    "hides": [
                        "Immense quiet relief knowing his $3,500 Brooklyn mortgage bridge actually paid off",
                    ],
                    "must_not_know": [
                        "That Finch's Lothian Stage Freight exclusivity is about to slap £28,000 in sudden Scottish build/haulage costs onto his modular deck Sunday morning",
                    ],
                    "nested_tom": [
                        "Daniel believes Alistair Finch finally lost Edinburgh cleanly",
                    ],
                },
                "npc_whitaker": {
                    "knows": [
                        "External audit certified £94,500 conflict-free at 4:45 PM bank cutoff",
                    ],
                    "falsely_believes": [
                        "Royal Court's summer Edinburgh risk profile is now stably contained",
                    ],
                    "hides": [
                        "Genuine warmth offering Julian a Threadneedle Street Scotch",
                    ],
                    "must_not_know": [
                        "That Alistair Finch already locked King's Theatre four blocks from the Royal Lyceum",
                    ],
                    "nested_tom": [
                        "Whitaker believes Julian Kaczmarek earned every inch of Sir Malcolm's trust",
                    ],
                },
            },
            "cause_and_effect": "Following Beat 155's Caledonian grant, Barclays clears £94,500 conflict-free at Friday 4:45 PM banking cutoff -> Because of that, Graham Whitaker certifies May 15 satisfied £4,500 to the good while Martha warns Week 24 Broadway tightened to 90.4% -> Irreversible consequence: Everything lines up for Saturday's 5:00 PM Royal Lyceum certification before Sunday's hidden Midpoint bomb drops.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Breaks into tearful celebration forgetting Broadway exists.",
                    "original_chosen_reaction": "Grants London ninety seconds to celebrate before dropping Week 24's razor-tight 90.4% advance warning and Weiss's 10 AM reminder.",
                    "new_light_reframe": "Keeps real commercial tension humming right underneath the victory.",
                    "voice_fingerprint_check": "Crisp Broadway realist punch ('Celebrate for ninety seconds, London, then hear New York's weather report').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, grounded steadiness accepting Graham Whitaker's dry respect without losing sharp alertness over Martha's 90.4% report.",
                    "whole_life_pressure": "Packs his Chelsea sublet tonight ahead of tomorrow's 5:00 PM certification and 7:00 PM Heathrow jet to JFK.",
                    "sensory_perceptions": {
                        "sight": "£94,500.00 CLEARED glowing green on the Barclays monitor beside Whitaker's folded spectacles.",
                        "hearing": "Martha's crisp warning about 90.4% cutting over the London speaker.",
                        "touch_and_kinesthetics": "Returned red floor lanyard resting light against his wool lapel.",
                        "smell": "Chelsea rain clearing through open sash windows.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 114 watching £367,000 clear at 4:43 PM on this exact Barclays desk four months ago."],
                    "emotions": {
                        "surface_emotion": "composed_vigilant_resolve",
                        "hidden_underlying_emotion": "deep_earned_pride_and_quiet_hunger_to_see_simone_tomorrow_night",
                    },
                    "needs": ["Certify May 15 closed cleanly tomorrow afternoon and fly straight back to Grove Street and St. Mark"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Exhaling four straight weeks of mortgage dread into clean artistic relief.",
                    "whole_life_pressure": "Royal Court closes Winter Quarters' ten-week sellout run tomorrow night.",
                    "sensory_perceptions": {
                        "sight": "Whitaker offering Julian a dry nod across the oak.",
                        "hearing": "Hannah promising to bring the sideways chair north to Edinburgh.",
                        "touch_and_kinesthetics": "Warm pen spinning light between his knuckles.",
                        "smell": "Fresh May air and paper.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Beat 147 telling Julian his mortgage bridge stung like hell—glad now he took the bet."],
                    "emotions": {
                        "surface_emotion": "dry_relieved_satisfaction",
                        "hidden_underlying_emotion": "warm_pride_in_the_whole_transatlantic_room",
                    },
                    "needs": ["Celebrate Winter Quarters' final Chelsea curtain tomorrow night and close the remaining £85.5K by June 15"],
                    "intentions": "Grab one honest pint with Hannah and Callum after tomorrow's closing curtain.",
                    "internal_monologue": "Ninety-four thousand five hundred cleared clean. My mortgage bridge held, Fiona Campbell backed us, and tomorrow night Winter Quarters closes ten straight weeks sold out. Maybe we actually survive this year.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Cool, razor-observant professional curiosity returning from Chicago to direct a major West End Hargrave premiere right across town from Julian.",
                    "whole_life_pressure": "First Mayfair production dinner with Alistair Finch Sunday night after the 6:00 AM press embargo lifts.",
                    "sensory_perceptions": {
                        "sight": "King's Theatre Edinburgh architectural groundplan laid beside Rafael's Broadway rave clippings on his Heathrow lounge table.",
                        "hearing": "Boarding chime echoing across O'Hare International Terminal.",
                        "touch_and_kinesthetics": "Cool silver fountain pen resting flat beside his boarding pass to London.",
                        "smell": "Airport espresso and polished leather.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Beat 45 stepping quietly out of St. Mark after Simone and Rafael breathed clean through his double pen-click."],
                    "emotions": {
                        "surface_emotion": "unhurried_analytical_poise",
                        "hidden_underlying_emotion": "keen_unsentimental_appetite_to_test_whether_julian_coop_survives_real_commercial_fire",
                    },
                    "needs": ["Land in London Saturday morning and prepare clean, wholly legal double-scale August offers for Rafael and Claire"],
                    "intentions": "Board BA294 to Heathrow with zero personal spite and absolute commercial discipline.",
                    "internal_monologue": "Alistair thinks this is personal revenge; for me it is an extraordinary Martin Hargrave script on a thirteen-hundred-seat Scottish stage. And I am genuinely curious whether Julian Kaczmarek's open-ledger saints hold together when real double-scale offers hit their desks in daylight.",
                    "offscreen_activity": "Boards his overnight Chicago-to-London flight to begin directing Alistair Finch's August King's Theatre Hargrave premiere, bringing wholly legal double-scale commercial offers for Rafael and Claire.",
                },
            ],
        },
        "screenplay_beat": {"script": script156},
        "player_handoff": {
            "active_dilemma": "Barclays cleared £94,500 conflict-free ahead of Saturday May 15's 5:00 PM deadline while St. Mark Week 24 hovers tight at 90.4%.",
            "prompt": "Certify the May Fifteenth Gate closed with Moira MacLeod and Harriet Benton at 4:50 PM Saturday, locking the Royal Lyceum and NT's £60K before catching your evening flight back to Simone.",
        },
    }

    return [(p153, beat153), (p154, beat154), (p155, beat155), (p156, beat156)]


def build_chunk_12_part_d() -> list[tuple[str, dict[str, Any]]]:
    """Beats 157-160: May 15 Gate Clears & Retires (Lyceum + NT £60K Locked), Grove Street Soft-Erotic Parity #2, Season 3 Midpoint Reversal (Finch/Halvorsen King's Theatre + £28K Freight Shock), Planting trg_june_15_dual_stage_solvency_covenant & Beat 160 Cliffhanger."""

    # =========================================================================
    # BEAT 157: Sat May 15, 2027 - 15:50:00Z (+24h 05m from Beat 156)
    # Royal Court Boardroom, London (4:50 PM BST / 11:50 AM EDT).
    # THE MAY FIFTEENTH GATE CLEARS!
    # Ten minutes ahead of the 5:00 PM May 15 cutoff, Moira MacLeod certifies
    # £94,500 >= £90,000 conflict-free, EXPLICITLY RETIRING
    # trg_lyceum_slot_solvency_escrow_gate! Locks Edinburgh's 650-seat Royal
    # Lyceum Theatre AND Harriet Benton's £60,000 National Theatre co-commission
    # (£154,500 committed vs £240,000 -> £85,500 left in 31 days!).
    # Callum Reid passes Week 4 Deputy cleanly to Week 5 Deputy Simone Baptiste!
    # Julian catches the 7:00 PM BST Heathrow flight back to Grove Street.
    # =========================================================================
    p157 = (
        "Twenty-four hours later on Saturday afternoon, May 15, at 4:50 PM BST inside Royal Court's sunlit boardroom "
        "ten minutes ahead of our five o'clock cutoff, duffel packed by the oak doorway for my seven PM Heathrow jet "
        "back to New York, I stand beside Tessa Byrne, Daniel, Hannah Doyle, Callum Reid, Gareth Price, Sir Malcolm "
        "Aldridge, and Graham Whitaker as Moira MacLeod in Edinburgh and Harriet Benton at South Bank join St. Mark's "
        "company live on screen to certify ninety-four thousand five hundred cleared Barclays pounds against May "
        "fifteenth's ninety-thousand-pound Lyceum gate. Watching Moira stamp our Royal Lyceum August slot permanent, "
        "Harriet lock National Theatre's sixty thousand pounds alongside it, and Callum Reid pass the rotating deputy "
        "gavel to Simone Baptiste for Week Five, I let one quiet, unhurried smile cross my face before heading for "
        "the Heathrow cab: "
        '"Ten minutes to five on May fifteenth, Moira and Harriet: ninety-four thousand five hundred pounds verified '
        "conflict-free in Barclays escrow, zero secret debt, zero deferred cast payroll, and zero billionaire equity. "
        "Stamp the May Fifteenth Lyceum Gate fulfilled and retired on open union minutes, Gareth and Greg. The six-"
        "hundred-fifty-seat Royal Lyceum is locked for August, Harriet's sixty-thousand-pound National Theatre co-"
        "commission stands permanent, and one hundred fifty-four thousand five hundred pounds sit audited toward June "
        "fifteenth's two-hundred-forty-thousand wall, leaving eighty-five thousand five hundred clean pounds in "
        "thirty-one days. Week Four closes cleanly, Callum; Monday morning Simone Baptiste takes the Week Five gavel "
        "completing our first full five-lead rotation. Break legs on your closing Chelsea night, London; Simone, "
        'leave the hall lamp low on Grove Street, my plane touches JFK at nine-fifty tonight."'
    )
    script157 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - BOARDROOM - LATE AFTERNOON",
        "",
        "4:50 PM BST. Golden May sunlight crosses dark oak and Julian's packed canvas duffel by the door. Julian, Tessa, Daniel, Hannah, Callum, Gareth, Sir Malcolm, and Graham Whitaker face Moira MacLeod, Harriet Benton, and St. Mark's cast live on screen.",
        "",
        "MOIRA (ON SCREEN)",
        f"""Four-fifty-one PM, May fifteenth. Barclays escrow verified at ninety-four thousand five hundred pounds conflict-free against ninety thousand required, plus our patronage audit closed with Kenneth Hargrave's clarification letter on permanent file. I hereby certify the May Fifteenth Lyceum Gate fulfilled cleanly and retired! The Royal Lyceum prime evening slot belongs to your Co-Op twin-bill for August twenty-twenty-seven! {sc("N", "rule_or_effect", "trg_lyceum_slot_solvency_escrow_gate", 100, {"activation_status": "active -> expired", "intensity_level": "may_15_gate_cleared_at_94500_locking_royal_lyceum_and_nt_60k_retired_cleanly"}, "Moira MacLeod certified £94,500 verified ahead of 5:00 PM May 15, explicitly retiring trg_lyceum_slot_solvency_escrow_gate", trigger_id="trg_lyceum_slot_solvency_escrow_gate")}""",
        "",
        "HARRIET (ON SCREEN)",
        f"""And South Bank countersigns at four-fifty-two PM! National Theatre's sixty-thousand-pound technical co-commission is permanently locked onto the Royal Lyceum deck! One hundred fifty-four thousand five hundred secured, eighty-five thousand five hundred remaining before June fifteenth! {sc("W", "grp_production_equity", "grp_production_equity", 75, {"resources": "154500_committed_94500_barclays_plus_60000_nt_leaving_85500_due_june_15", "alert_level": "may_15_lyceum_gate_cleared_31_days_to_june_15_240k_cutoff"}, "May 15 Lyceum Gate cleared at £94,500, locking NT's £60,000 co-commission and leaving £85,500 due June 15")}""",
        "",
        "JULIAN",
        "Ten minutes to five on May fifteenth, Moira and Harriet: ninety-four thousand five hundred pounds verified conflict-free in Barclays escrow, zero secret debt, zero deferred cast payroll, and zero billionaire equity. Stamp the May Fifteenth Lyceum Gate fulfilled and retired on open union minutes, Gareth and Greg. The six-hundred-fifty-seat Royal Lyceum is locked for August, Harriet's sixty-thousand-pound National Theatre co-commission stands permanent, and one hundred fifty-four thousand five hundred pounds sit audited toward June fifteenth's two-hundred-forty-thousand wall, leaving eighty-five thousand five hundred clean pounds in thirty-one days. Week Four closes cleanly, Callum; Monday morning Simone Baptiste takes the Week Five gavel completing our first full five-lead rotation. Break legs on your closing Chelsea night, London; Simone, leave the hall lamp low on Grove Street, my plane touches JFK at nine-fifty tonight.",
        "",
        "CALLUM",
        "Week Four Deputy closed clean, Simone! Your gavel Monday morning, and not one sticking timber pin left on my conscience!",
        "",
        "SIMONE (ON SCREEN)",
        f"""Gavel accepted, Callum! Naomi takes tonight's St. Mark curtain, I finish Saturday evening bows at ten-twenty, and the amber lamp stays low on Grove Street, Julian. Fly safe. {sc("M", "person_or_agent", "npc_simone", 25, {"social_relational": "assumed_week_five_rotating_lead_deputy_gavel_completing_first_full_five_lead_cycle"}, "Simone accepted Week 5 Rotating Lead Actor Deputy cleanly from Callum Reid")}""",
        "",
        "TESSA",
        "Eighteen days ago we stood forty-two thousand pounds short staring down Mayfair. Tonight Royal Court closes Winter Quarters sold out to the last seat, and Scotland is real. Go catch your plane, Julian.",
    ])

    beat157 = {
        "turn_metadata": {
            "beat_id": 157,
            "scene_title": "Ten Minutes to Five: The Lyceum Locks",
            "location_id": "royal_court_boardroom",
            "in_world_timestamp": "2027-05-15T15:50:00Z",
            "in_world_day_label": "Saturday, May 15, 2027 | 4:50 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "24 hours 5 minutes",
            "calendar_check": "Advances monotonically +24h 05m from Beat 156 (Fri May 14 15:45:00Z -> Sat May 15 15:50:00Z; 4:50 PM BST London / 11:50 AM EDT NYC).",
            "why_cut_here": "Pays off the entire 18-day May 15 arc: clears £94,500 vs £90,000 cleanly, explicitly retires trg_lyceum_slot_solvency_escrow_gate, locks Royal Lyceum + NT's £60K (£154.5K committed, £85.5K left to June 15), and completes the full 5-lead Deputy cycle as Simone accepts Week 5 ahead of Julian's flight home.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The transatlantic Co-Op wants Moira and Harriet to certify the May 15 gate satisfied before 5:00 PM sharp so the Lyceum and £60K NT co-commission lock permanently.",
                    "what_if_they_fail": "Any unverified clearing detail voids NT's £60K and dumps the twin-bill into a 180-seat annex at 5:00 PM.",
                    "why_now": "4:50 PM BST Saturday May 15, ten minutes before the contractual cutoff.",
                },
                "value_charge_flip": "may_15_gate: 42000_short_18_days_ago -> cleared_at_94500_locking_lyceum_and_nt_60k",
                "active_opposition_and_clock": "31 days to June 15 £240K gate (£85,500 remaining); Sunday Week 24 Broadway close (90.4% tight); Alistair Finch's hidden Sunday 6:00 AM press embargo.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Clearing May 15 honestly without billionaire capital proves the Co-Op can survive an 18-day siege—yet leaves £85,500 due June 15 and everyone assuming Alistair Finch has run out of moves. SHOULD: Lock the hard-won certification cleanly and take one unguarded breath on Grove Street before Week 24 closes Sunday.",
            "pressure_and_dilemma": "Peak earned triumph right before the Season 3 Midpoint Reversal detonates 14 hours later.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian boards his 7:00 PM BST flight to JFK arriving at Grove Street tonight after Simone's Saturday curtain.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Open-ledger compliance verified 100%; Week 24 Broadway close arrives tomorrow afternoon.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "£154,500 committed toward June 15's £240,000 wall (£85,500 remaining in 31 days).",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Week 4 Deputy Callum Reid passes the gavel cleanly to Week 5 Deputy Simone Baptiste, completing all five leads cleanly.",
                },
                {
                    "trigger_id": "trg_lyceum_slot_solvency_escrow_gate",
                    "status": "expired_explicitly",
                    "targets": ["pc_julian", "npc_tessa", "npc_martha", "npc_moira", "npc_harriet", "npc_sir_malcolm", "npc_alistair", "npc_kenneth", "npc_daniel"],
                    "interaction_or_collision": "EXPLICITLY RETIRED AT 4:51 PM BST: Both milestones (a) £90K May 15 escrow (£94.5K cleared) and (b) Finch patronage audit completed cleanly.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Remains active through September 15, 2027 protecting Royal Court's charity reserve.",
                },
            ],
            "who_knows_what": {
                "npc_moira": {
                    "knows": [
                        "The Co-Op cleared £94,500 conflict-free ahead of May 15 5:00 PM and locked the 650-seat Royal Lyceum permanently",
                        "Harriet Benton locked NT's £60,000 co-commission right beside it",
                    ],
                    "falsely_believes": [
                        "Alistair Finch has now lost his August Edinburgh angle permanently",
                    ],
                    "hides": [
                        "Fierce Scottish delight watching an open-ledger company beat a Mayfair commercial blockade fair and square",
                    ],
                    "must_not_know": [
                        "That Finch's embargoed press release announcing Peter Halvorsen at King's Theatre four blocks away drops at 6:00 AM Sunday",
                    ],
                    "nested_tom": [
                        "Moira believes Fiona Campbell's remaining £35K will lock smoothly next month once Scottish freight contracts sign",
                    ],
                },
                "npc_tessa": {
                    "knows": [
                        "Winter Quarters closes ten straight sold-out weeks on bare boards tonight",
                        "Royal Lyceum and NT's £60K are legally secured",
                    ],
                    "falsely_believes": [
                        "She can finally draw a clean breath Sunday morning before raising the final £85,500",
                    ],
                    "hides": [
                        "Deep quiet joy watching Julian walk out toward Heathrow carrying zero armor",
                    ],
                    "must_not_know": [
                        "That Kenneth Hargrave is about to wake up to Finch's Sunday morning King's Theatre announcement",
                    ],
                    "nested_tom": [
                        "Tessa believes Alistair Finch will now retreat quietly to October West End rehearsals",
                    ],
                },
            },
            "cause_and_effect": "Following Beat 156's Barclays clearing, Moira MacLeod certifies £94,500 ahead of 5:00 PM May 15 -> Because of that, trg_lyceum_slot_solvency_escrow_gate retires cleanly, locking Royal Lyceum and NT's £60K while Callum passes Week 5 Deputy to Simone -> Irreversible consequence: Julian boards his Heathrow flight home to Simone believing Edinburgh's toughest door is finally behind them.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_moira",
                    "obvious_cliche_reaction": "Gives a misty-eyed speech about the triumph of independent artists.",
                    "original_chosen_reaction": "Reads exact bank figures and audit timestamps like a razor-sharp Scottish festival head before declaring the Royal Lyceum locked in permanent ink.",
                    "new_light_reframe": "Makes clearing May 15 feel concretely earned, contractual, and real.",
                    "voice_fingerprint_check": "Crisp Scottish institutional clarity ('certified fulfilled cleanly and retired! The Royal Lyceum prime evening slot belongs to your Co-Op').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Warm, deeply settled satisfaction knowing every single pound cleared in daylight and every lead owns the room.",
                    "whole_life_pressure": "Black cab waiting on Sloane Square for Terminal 5 check-in ahead of the 7:00 PM BA flight to JFK.",
                    "sensory_perceptions": {
                        "sight": "Simone smiling bright on St. Mark's screen as Callum salutes her from Chelsea.",
                        "hearing": "Moira MacLeod declaring the May Fifteenth Gate retired across four cities.",
                        "touch_and_kinesthetics": "Canvas duffel strap resting light over his shoulder.",
                        "smell": "Chelsea spring air and polished oak.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 144 standing £42,000 short with 18 days left—now walking out £4,500 clear with five sovereign leads."],
                    "emotions": {
                        "surface_emotion": "calm_grounded_triumph",
                        "hidden_underlying_emotion": "warm_eagerness_to_step_inside_grove_street_tonight",
                    },
                    "needs": ["Catch BA183 cleanly and meet Simone under the low amber lamp on Grove Street tonight"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, fierce pride watching Royal Court's ten-week sellout culminate in Edinburgh's flagship venue.",
                    "whole_life_pressure": "Final Chelsea closing-night curtain speech in two and a half hours.",
                    "sensory_perceptions": {
                        "sight": "Sir Malcolm and Graham Whitaker sharing a quiet, satisfied glance across the oak.",
                        "hearing": "Harriet Benton locking South Bank's £60K over the speaker.",
                        "touch_and_kinesthetics": "Warm linen folder pressed neatly against her side.",
                        "smell": "Spring blooms drifting off Sloane Square.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Beat 114 slashing £13,000 of scenery to save this house—seeing those exact bare boards win Edinburgh."],
                    "emotions": {
                        "surface_emotion": "radiant_unsentimental_joy",
                        "hidden_underlying_emotion": "quiet_gratitude_for_every_ally_in_this_room",
                    },
                    "needs": ["Celebrate Winter Quarters' closing Chelsea curtain tonight with Hannah, Callum, and Daniel"],
                    "intentions": "Walk downstairs to dress the closing-night house.",
                    "internal_monologue": "Forty-two thousand pounds short eighteen days ago, and tonight we own the Royal Lyceum. Let Alistair Finch enjoy his Sunday papers.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_owen",
                    "entity_type": "human",
                    "unconscious_effects": "Razor investigative alarm as an embargoed 6:00 AM Sunday press kit hits his London Bridge inbox.",
                    "whole_life_pressure": "Sunday Times arts desk final page proof locks at 8:00 PM GMT tonight.",
                    "sensory_perceptions": {
                        "sight": "Embargoed press release header reading 'HARGRAVE CENTENARY PREMIERE — KING'S THEATRE EDINBURGH, AUGUST 4-29 — DIRECTED BY PETER HALVORSEN.'",
                        "hearing": "Newsroom keyboards clattering past his glass booth.",
                        "touch_and_kinesthetics": "Fingers pausing cold above his phone keypad, legally bound by embargo until 6:00 AM tomorrow.",
                        "smell": "Stale newsroom coffee and printer toner.",
                        "taste": "Cold espresso.",
                    },
                    "triggered_memories": ["Beat 116 standing in Sloane Square drizzle watching Alistair Finch climb into Lindholm's Bentley."],
                    "emotions": {
                        "surface_emotion": "electrified_journalistic_shock",
                        "hidden_underlying_emotion": "grim_recognition_that_finch_just_detonated_a_brilliant_legal_ambush",
                    },
                    "needs": ["Verify Lothian Stage Freight's exclusive retainer and call Kenneth Hargrave's chambers the instant embargo lifts at 6:00 AM"],
                    "intentions": "File the Sunday lead under strict embargo and queue a 6:01 AM alert straight to Nadia Osei and Julian.",
                    "internal_monologue": "King's Theatre four blocks from the Lyceum, Peter Halvorsen flying in from Chicago, and Lothian Stage Freight locked exclusive. Alistair Finch waited until Royal Court cleared May fifteenth just to drop the ceiling on their heads at breakfast.",
                    "offscreen_activity": "Receives Alistair Finch's embargoed 6:00 AM Sunday press kit announcing King's Theatre Edinburgh, Peter Halvorsen, and Lothian Stage Freight exclusivity.",
                },
            ],
        },
        "screenplay_beat": {"script": script157},
        "player_handoff": {
            "active_dilemma": "May 15 cleared cleanly at £94,500 locking Royal Lyceum and NT's £60K; Julian flies straight home to Simone on Grove Street unaware of Finch's 6:00 AM Sunday embargo.",
            "prompt": "Unlock Simone's Grove Street walk-up at 11:15 PM EDT Saturday night under trg_offstage_parity_vow and take one luminous, unguarded evening before Sunday morning detonates.",
        },
    }

    # =========================================================================
    # BEAT 158: Sun May 16, 2027 - 03:15:00Z (+11h 25m from Beat 157; 11:15 PM EDT Sat May 15)
    # Simone's Grove Street Walk-Up, NYC.
    # CONSENSUAL ADULT INTIMACY #2 (50% non-graphic soft-erotic literary prose
    # -> 50% crisp HBO FADE TO BLACK cutting directly into Beat 159's devastating
    # Sunday morning Midpoint Reversal!).
    # Strictly consenting adults (Simone 28, Julian 34); zero "bare [body]",
    # zero stock clichés, zero em-dashes, zero graphic pornography!
    # =========================================================================
    p158 = (
        "Eleven and a half hours later on Saturday night, May 15, at 11:15 PM EDT inside Simone's quiet fourth-floor "
        "Grove Street walk-up, straight off the Heathrow jet from JFK twenty minutes after Simone returned from her "
        "Saturday night curtain at St. Mark, I drop my canvas duffel beside the radiator, switch my phone completely "
        "off inside my coat pocket, and set her Beat Sixty-Four spare brass key neatly on the sill beside one low "
        "amber lamp. Crossing into the warm hush where Simone leans against the doorframe in a dark silk robe with "
        "her hair pinned loosely off her neck, I leave every London bank sheet outside the deadbolt and answer her "
        "bright, unhurried smile straight: "
        '"Phone powered completely off, ninety-four thousand five hundred stamped in Edinburgh ink, and Callum '
        "swearing Monday morning belongs strictly to Deputy Baptiste. Still, none of that is why I sprinted across "
        "Terminal Five to catch the seven o'clock plane instead of sleeping in Chelsea. Spending six days watching "
        "you shine on a stage monitor from five time zones away reminded me how loud a quiet room feels without you "
        'in it. Come out of that doorway and let me hold you properly, Simone."'
    )
    script158 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - NIGHT",
        "",
        "11:15 PM EDT. Warm May air stirs sheer curtains above quiet West Village brick. One low amber lamp glows beside Simone's brass key on the wooden sill. Julian switches his phone completely dark inside his coat as Simone steps smoothly out of the bedroom doorway in a deep plum silk robe.",
        "",
        "JULIAN",
        "Phone powered completely off, ninety-four thousand five hundred stamped in Edinburgh ink, and Callum swearing Monday morning belongs strictly to Deputy Baptiste. Still, none of that is why I sprinted across Terminal Five to catch the seven o'clock plane instead of sleeping in Chelsea. Spending six days watching you shine on a stage monitor from five time zones away reminded me how loud a quiet room feels without you in it. Come out of that doorway and let me hold you properly, Simone.",
        "",
        "Simone laughs softly, warm and unmasked, crossing the wood floor straight into his chest as both hands slide gently behind his neck.",
        "",
        "SIMONE",
        f"""Look at you flying straight off Heathrow into my living room without a single ledger in your coat, after accepting a seventy-two-hour suspension in front of Scotland's toughest solicitor without blinking once. You really did bury that brass lighter for keeps, Julian. Tonight belongs to nobody on Forty-Fourth Street and nobody in Edinburgh. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "razor_lucid_morning_focus -> deeply_unguarded_luminous_intimacy", "social_relational": "celebrated_may_15_lyceum_victory_with_total_adult_parity_on_grove_street"}, "Simone met Julian's midnight arrival with complete unguarded sensual warmth")}""",
        "",
        "She tilts her face slowly to his, lips parting warm beneath his unhurried kiss. Julian's palms glide down the smooth silk along her back and waist, drawing her flush against him as warm breath mingles slow and quiet between them.",
        "",
        "SIMONE",
        "Stay slow right here. Let me feel your mouth on my throat instead of watching you across an ocean.",
        "",
        "His lips move softly along her jawline to the heated hollow below her ear and down across her smooth collarbone as her fingers ease his wool overshirt gently off his shoulders, warm skin meeting warm skin without rush or performance.",
        "",
        "SIMONE",
        f"""Right there, Julian. Just your hands warm on me until Sunday wakes up. Come to bed with me. {sc("M", "person_or_agent", "pc_julian", 50, {"emotional": "deeply_settled_unguarded_closeness -> radiant_unarmored_belonging", "location": "simone_apartment"}, "Julian shared a deeply earned unguarded night with Simone right before Sunday's reversal")}""",
        "",
        "She slips the plum silk tie loose with unhurried ease, kissing him deep once more in the warm amber glow before guiding him quietly past the wooden doorframe and clicking the lamp dark.",
        "",
        "FADE TO BLACK.",
    ])

    beat158 = {
        "turn_metadata": {
            "beat_id": 158,
            "scene_title": "Midnight Off Terminal Five",
            "location_id": "simone_apartment",
            "in_world_timestamp": "2027-05-16T03:15:00Z",
            "in_world_day_label": "Saturday, May 15, 2027 | 11:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 25 minutes",
            "calendar_check": "Advances monotonically +11h 25m from Beat 157 (Sat May 15 15:50:00Z -> Sun May 16 03:15:00Z; 11:15 PM EDT Saturday May 15 NYC, realistic post-7:00 PM BST Heathrow->JFK arrival).",
            "why_cut_here": "Earned consensual adult intimacy #2 (50% soft-erotic literary prose paired with 50% crisp HBO fade-to-black) at peak Season 3 victory warmth—maximizing emotional contrast directly before Beat 159's devastating Sunday morning Midpoint Reversal.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian sprinted off Heathrow to share one unguarded midnight with Simone; Simone meets him with total adult parity and warmth.",
                    "what_if_they_fail": "Letting June 15's £85,500 bleed into midnight turns genuine love back into crisis management.",
                    "why_now": "11:15 PM Saturday night immediately after May 15 cleared at £94,500—less than seven hours before Alistair Finch's 6:00 AM London embargo lifts.",
                },
                "value_charge_flip": "transatlantic_exhaustion: six_days_apart_under_siege -> radiant_unhurried_homecoming_intimacy",
                "active_opposition_and_clock": "Sunday 6:00 AM London (1:00 AM NYC) Alistair Finch press embargo; Sunday afternoon Week 24 Broadway close (90.4% margin).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Both earned this radiant, unguarded night honestly after beating May 15 without a single cheat. SHOULD: Let real human closeness breathe fully before the Midpoint hammer drops at breakfast.",
            "pressure_and_dilemma": "With Julian's phone switched completely off under trg_offstage_parity_vow, neither hears Owen Pritchard's 1:01 AM EDT (6:01 AM BST) alert until morning sunlight hits the kitchen.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Honored completely: phone powered dark, Beat 64 brass key on the sill, full adult emotional and sensual parity.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Suspended off the clock tonight ahead of Sunday's Week 24 matinee audit.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Royal Lyceum locked; June 15 £240K gate rests quietly outside the bedroom door tonight.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Simone laughs warmly noting Julian took his 72-hour exile cleanly; she steps into Week 5 Deputy Monday morning.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Active quietly in London through September 15.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "May 15 cleared cleanly at £94,500 locking Royal Lyceum and NT's £60K",
                        "Julian flew straight off Heathrow to be home with her tonight with his phone powered off",
                    ],
                    "falsely_believes": [
                        "Sunday morning will bring celebratory London Sunday Times reviews and a calm brunch before Week 24 closes",
                    ],
                    "hides": [
                        "Deep unguarded happiness knowing they outlasted every winter and spring storm as true equals",
                    ],
                    "must_not_know": [
                        "That Peter Halvorsen and Alistair Finch's King's Theatre Edinburgh premiere hits front pages across London at 6:00 AM BST (1:00 AM EDT)",
                    ],
                    "nested_tom": [
                        "Simone believes the worst of Alistair Finch's games ended at five o'clock today",
                    ],
                },
            },
            "cause_and_effect": "Following Beat 157's May 15 triumph, Julian lands from Heathrow and powers his phone dark inside Grove Street -> Because of that, they share a deeply earned unhurried night under trg_offstage_parity_vow fading cleanly to black -> Irreversible consequence: Both wake rested right as Alistair Finch's 6:00 AM Sunday bomb lands across both continents.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Talks anxiously about June 15 in the middle of kissing.",
                    "original_chosen_reaction": "Salutes Julian's real growth cleanly—acknowledging his Monday 72-hour exile and Beat 42's vaulted lighter—before claiming tonight wholly for unhurried adult warmth.",
                    "new_light_reframe": "Makes Beat 158 feel like the earned peak of their 158-beat arc right before the Midpoint earthquake.",
                    "voice_fingerprint_check": "Warm, direct, unsentimental Simone Baptiste cadence ('without blinking once. You really did bury that brass lighter for keeps').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Complete quiet in his chest—the exact opposite of Beat 1's brass-click restlessness.",
                    "whole_life_pressure": "Jet lag fading into genuine warmth; phone stays powered off until Sunday morning.",
                    "sensory_perceptions": {
                        "sight": "Plum silk catching warm amber lamplight beside her loose hair.",
                        "hearing": "Soft May night wind and her quiet breath beside his ear.",
                        "touch_and_kinesthetics": "Warm skin under his lips along her jaw and collarbone, smooth silk sliding easily beneath his palms.",
                        "smell": "Warm skin, clean linen, and night air.",
                        "taste": "Warm, unhurried kiss.",
                    },
                    "triggered_memories": ["Beat 13 standing two steps back in Hell's Kitchen rain wondering what real parity felt like."],
                    "emotions": {
                        "surface_emotion": "deep_unhurried_tenderness",
                        "hidden_underlying_emotion": "quiet_certainty_that_she_is_home",
                    },
                    "needs": ["Stay completely present with Simone until Sunday sunlight wakes the room"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Radiant ease meeting Julian without a single lingering shadow from November or winter.",
                    "whole_life_pressure": "Week 24 Sunday closing matinee at St. Mark starts at 3:00 PM EDT tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Julian's phone resting dark in his hallway coat and his brass key on the sill.",
                        "hearing": "Low, unhurried murmur of his voice in the dim room.",
                        "touch_and_kinesthetics": "His warm palms steady along her back and waist, his mouth warm against her throat.",
                        "smell": "London rain still faintly in his wool collar and warm linen.",
                        "taste": "Soft closeness.",
                    },
                    "triggered_memories": ["Beat 61 Opening Night homecoming on Grove Street—feeling even deeper, steadier peace tonight."],
                    "emotions": {
                        "surface_emotion": "warm_radiant_ease",
                        "hidden_underlying_emotion": "profound_trust_and_joy",
                    },
                    "needs": ["Hold him close until morning without a single clock between them"],
                    "intentions": "Click the amber lamp dark and keep the world outside until Sunday morning.",
                    "internal_monologue": "Ninety-four thousand five hundred cleared clean, and he sprinted off Heathrow just to come home to this room. Click the lamp off and let the world wait until sunrise.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_kenneth",
                    "entity_type": "human",
                    "unconscious_effects": "Stunned solicitor's horror waking at 7:00 AM Sunday in Chelsea to Owen Pritchard's phone call and the Sunday Times front page.",
                    "whole_life_pressure": "His Lincoln's Inn clerk is already pulling Clause 4(b) of Alistair Finch's executed October West End license.",
                    "sensory_perceptions": {
                        "sight": "Sunday Times arts lead spread open beside his untouched marmalade: 'HALVORSEN & FINCH SEIZE KING'S THEATRE FOR AUGUST HARGRAVE PREMIERE.'",
                        "hearing": "Owen Pritchard's crisp voice on his landline.",
                        "touch_and_kinesthetics": "Cold china teacup resting untouched beside his reading glasses.",
                        "smell": "Earl Grey and fresh newsprint.",
                        "taste": "Bitter shock.",
                    },
                    "triggered_memories": ["Beat 141 warning Julian that Alistair Finch sounded like a man switching chessboards."],
                    "emotions": {
                        "surface_emotion": "icily_shaken_regret",
                        "hidden_underlying_emotion": "fierce_embarrassment_that_his_solicitor_missed_the_60_day_regional_tryout_clause",
                    },
                    "needs": ["Verify Clause 4(b) with his clerk and call Tessa and Julian directly to tell them the brutal legal truth without dodging"],
                    "intentions": "Check the executed October license verbatim and place a direct transatlantic call to Julian and Tessa by 3:00 PM BST.",
                    "internal_monologue": "A sixty-day regional out-of-town preview rider buried in Schedule Four. Legally executed, wholly airtight, and Alistair hired Julian's old Broadway nemesis Peter Halvorsen to plant it four blocks from the Royal Lyceum. I owe Julian and Tessa the unvarnished legal truth immediately.",
                    "offscreen_activity": "Wakes to Owen Pritchard's Sunday Times front page, verifies Finch's legally executed 60-day regional preview rider with his clerk, and prepares to call Tessa and Julian directly.",
                },
            ],
        },
        "screenplay_beat": {"script": script158},
        "player_handoff": {
            "active_dilemma": "After a radiant midnight fading to black, Alistair Finch's 6:00 AM London embargo just shattered across both continents.",
            "prompt": "Fade into Sunday morning May 16 in Simone's Grove Street kitchen as Owen Pritchard, Nadia Osei, Tessa Byrne, and Kenneth Hargrave hit your powered-on phone with the Season 3 Midpoint Reversal.",
        },
    }

    # =========================================================================
    # BEAT 159: Sun May 16, 2027 - 14:15:00Z (+11h 00m from Beat 158; 10:15 AM EDT)
    # Simone's Grove Street Kitchen -> Emergency Speaker Link (10:15 AM EDT / 3:15 PM BST).
    # SEASON 3 MIDPOINT REVERSAL PART 1!
    # FADE IN past Beat 158's fade-to-black. Turning Julian's phone back on
    # over Sunday coffee detonates Alistair Finch's devastating, 100% LEGAL
    # Counter-Strike across London and New York:
    #   1. Finch booked Edinburgh's 1,300-seat KING'S THEATRE (4 blocks from
    #      Royal Lyceum!) for an August 4-29 Hargrave Centenary Premiere via
    #      an overlooked 60-day "regional out-of-town tryout" rider inside
    #      Kenneth Hargrave's executed October license!
    #   2. Finch hired Season 1's PETER HALVORSEN out of Chicago to direct it!
    #   3. Finch locked LOTHIAN STAGE FREIGHT exclusively for August—slapping
    #      £28,000 in sudden unplanned local Scottish timber-build & haulage
    #      costs onto the Co-Op's June 15 budget (£85,500 + £28,000 = £113,500
    #      needed in 30 days!) AND threatening Fiona Campbell's Scottish-crew
    #      grant condition!
    # =========================================================================
    p159 = (
        "Cutting eleven hours past the fade-to-black into bright Sunday morning light, May 16, at 10:15 AM EDT inside "
        "Simone's Grove Street kitchen, the instant I power my phone back on beside two stoneware mugs of black "
        "coffee, Sunday's front page detonates across both continents: Owen Pritchard's London Sunday Times lead and "
        "Nadia Osei's New York Times alert arrive straight beneath Tessa Byrne, Moira MacLeod, and a deeply shaken "
        "Kenneth Hargrave calling live on speaker. Listening coldly as Kenneth admits his clerk missed a sixty-day "
        "regional out-of-town preview rider making Alistair Finch's August fourth King's Theatre Edinburgh premiere "
        "four blocks from our Royal Lyceum one hundred percent legal, Tessa confirms Finch hired Peter Halvorsen out "
        "of Chicago to direct it, and Moira warns Finch's exclusive retainer with Lothian Stage Freight just added "
        "twenty-eight thousand pounds to our Scottish build and freight bill, pushing our thirty-day June fifteenth "
        "wall from eighty-five thousand five hundred straight up to one hundred thirteen thousand five hundred, I set "
        "my mug down flat beside Simone's steady hand without blaming Kenneth for one second: "
        '"Stop apologizing, Kenneth; you told us three weeks ago you honor executed black ink, and Alistair Finch '
        "just proved he reads contracts better than he runs donor trusts. Hear the whole Midpoint board cleanly "
        "across London and Edinburgh: Peter Halvorsen flying in from Chicago to open Martin Hargrave four blocks from "
        "our Royal Lyceum on August fourth is not a vanity stunt, it is a thirty-day capital siege. Locking Lothian "
        "Stage Freight exclusive slams twenty-eight thousand pounds onto Daniel's modular deck, turning eighty-five "
        "thousand five hundred into one hundred thirteen thousand five hundred due June fifteenth while risking Fiona "
        "Campbell's Scottish-crew tranche. Convene all five leads, Martha, Harriet, and both Equity unions in St. "
        "Mark's mezzanine at four-forty-five right after today's Week Twenty-Four matinee, Tessa; we answer Halvorsen "
        'and Finch on one open ledger before six o\'clock."'
    )
    script159 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - KITCHEN - MORNING",
        "",
        "FADE IN.",
        "",
        "10:15 AM EDT. Harsh Sunday sun crosses two steaming coffee mugs. Julian's newly powered phone explodes with Owen Pritchard's Sunday Times front page and Nadia Osei's alert as Tessa, Moira MacLeod, and Kenneth Hargrave cut in live on speaker beside Simone.",
        "",
        "KENNETH (V.O.)",
        f"""I owe you the unvarnished legal truth before noon, Julian and Tessa. My clerk just verified Schedule Four of Alistair Finch's executed October license: a sixty-day regional out-of-town preview clause I missed entirely. Opening his Hargrave Centenary Premiere at Edinburgh's thirteen-hundred-seat King's Theatre on August fourth, four blocks from your Royal Lyceum, is completely legal. I cannot enjoin him. {sc("M", "person_or_agent", "npc_kenneth", 50, {"emotional": "firm_principled_restraint -> starkly_shaken_solicitor_candor", "knowledge_gained": "Discovered Schedule Four of Finch's executed October license legally permits an August 4-29 King's Theatre Edinburgh preview"}, "Kenneth Hargrave disclosed honestly that Finch's executed October contract legally allows his August King's Theatre premiere")}""",
        "",
        "TESSA (V.O.)",
        f"""And read Owen Pritchard's second paragraph, Julian: Alistair Finch just flew Peter Halvorsen in from Chicago to direct it! Your old November Broadway shadow is staging a thirteen-hundred-seat West End spectacle four blocks down Lothian Road against our bare boards! {sc("M", "person_or_agent", "npc_halvorsen", 75, {"location": "mayfair_london_and_edinburgh", "role": "kings_theatre_hargrave_director", "emotional": "dry_respectful_concession -> razor_analytical_reentry", "social_relational": "hired_by_alistair_finch_to_direct_rival_august_edinburgh_premiere"}, "Alistair Finch hired Season 1 rival Peter Halvorsen from Chicago to direct King's Theatre opposite the Royal Lyceum")}""",
        "",
        "MOIRA (V.O.)",
        f"""Worse than Halvorsen's headline, Julian: Finch signed an exclusive August haulage and rigging lock with Lothian Stage Freight Friday afternoon! Losing Edinburgh's primary theatrical haulier slaps twenty-eight thousand pounds in unplanned local Scottish timber-build and rigging costs straight onto Daniel's modular deck, jumping your thirty-day June fifteenth gap from eighty-five thousand five hundred to one hundred thirteen thousand five hundred AND threatening Fiona Campbell's Scottish-crew grant condition! {sc("W", "grp_production_equity", "grp_production_equity", 100, {"resources": "113500_needed_in_30_days_by_june_15_after_28k_lothian_freight_lockout_shock", "external_stance": "finch_and_peter_halvorsen_open_kings_theatre_aug_4_four_blocks_from_lyceum_with_lothian_freight_exclusive", "alert_level": "season_3_midpoint_reversal_113500_30_day_wall_and_halvorsen_return"}, "Finch's Lothian Stage Freight exclusivity added £28,000 in unplanned Scottish build costs, spiking the 30-day June 15 gap to £113,500")}""",
        "",
        "Simone sets her mug quietly beside Julian's hand, her dark eyes icy, clear, and wholly steady.",
        "",
        "SIMONE",
        "Peter Halvorsen at King's Theatre, Lothian Stage Freight locked out, and twenty-eight thousand slammed onto our deck twelve hours after May fifteenth cleared. Alistair Finch really waited for us to exhale.",
        "",
        "JULIAN",
        "Stop apologizing, Kenneth; you told us three weeks ago you honor executed black ink, and Alistair Finch just proved he reads contracts better than he runs donor trusts. Hear the whole Midpoint board cleanly across London and Edinburgh: Peter Halvorsen flying in from Chicago to open Martin Hargrave four blocks from our Royal Lyceum on August fourth is not a vanity stunt, it is a thirty-day capital siege. Locking Lothian Stage Freight exclusive slams twenty-eight thousand pounds onto Daniel's modular deck, turning eighty-five thousand five hundred into one hundred thirteen thousand five hundred due June fifteenth while risking Fiona Campbell's Scottish-crew tranche. Convene all five leads, Martha, Harriet, and both Equity unions in St. Mark's mezzanine at four-forty-five right after today's Week Twenty-Four matinee, Tessa; we answer Halvorsen and Finch on one open ledger before six o'clock.",
        "",
        "TESSA (V.O.)",
        "Four-forty-five New York, nine-forty-five London. Brace yourself, Julian: Martha just texted that Ronald Weiss already read the Sunday Times.",
    ])

    beat159 = {
        "turn_metadata": {
            "beat_id": 159,
            "scene_title": "Sunday Morning: King's Theatre and Peter Halvorsen",
            "location_id": "simone_apartment",
            "in_world_timestamp": "2027-05-16T14:15:00Z",
            "in_world_day_label": "Sunday, May 16, 2027 | 10:15 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "11 hours",
            "calendar_check": "Advances monotonically +11h from Beat 158 (Sun May 16 03:15:00Z -> Sun May 16 14:15:00Z; 10:15 AM EDT NYC / 3:15 PM BST London).",
            "why_cut_here": "Detonates Season 3's devastating, grounded Midpoint Reversal straight out of Beat 158's fade-to-black: Alistair Finch legally books Edinburgh's 1,300-seat King's Theatre four blocks from the Royal Lyceum via Schedule Four, hires Season 1's Peter Halvorsen to direct it, and locks Lothian Stage Freight exclusive—spiking the 30-day June 15 gap from £85,500 to £113,500 and colliding with Fiona Campbell's Scottish-crew rider!",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Alistair Finch and Peter Halvorsen want to crush the Co-Op's remaining 30-day June 15 runway legally via King's Theatre and Lothian Stage Freight; Julian demands an immediate 4:45 PM four-city war council before panic spreads.",
                    "what_if_they_fail": "Missing £113,500 by June 15 or failing Fiona Campbell's Scottish-crew condition forfeits Edinburgh completely—handing August to Finch and Halvorsen.",
                    "why_now": "10:15 AM EDT Sunday morning right after Finch's 6:00 AM BST embargo lifts across London and New York, hours before St. Mark's tight Week 24 matinee close.",
                },
                "value_charge_flip": "season_3_momentum: triumphant_may_15_lyceum_lock -> shattered_by_113500_freight_shock_and_halvorsen_return",
                "active_opposition_and_clock": "30 days to June 15 £113,500 gap; Peter Halvorsen & Alistair Finch at King's Theatre Aug 4; Lothian Stage Freight lockout; Ronald Weiss reading Sunday Times ahead of Week 24 close.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Beating May 15 did not end the war—it provoked Alistair Finch's cleanest, most lethal legal counter-strike, uniting Season 1's Peter Halvorsen with Season 3's Scottish logistics chokepoint. SHOULD: Keep zero blame on Kenneth Hargrave, absorb the £28K shock cleanly, and unite all four rooms at 4:45 PM.",
            "pressure_and_dilemma": "Everything Finch did is 100% lawful commercial warfare—meaning zero courts or union hearings can wave away £113,500 in 30 days or Halvorsen's four-block proximity.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Morning reckoning past Beat 158's fade-to-black; Simone stands completely steady beside Julian absorbing Halvorsen's return with zero panic.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Tessa warns Ronald Weiss already read the Sunday Times ahead of today's razor-tight Week 24 matinee close.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Lothian Stage Freight exclusivity spikes the remaining 30-day June 15 wall from £85,500 to £113,500 while colliding with Fiona Campbell's Scottish-crew grant condition.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Simone prepares to assume Week 5 Deputy tomorrow morning straight into the fiercest crisis of Season 3.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Julian's £35K and Daniel's £40K remain irrevocably locked through September 15 right as £113,500 hits the June 15 clock.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Alistair Finch legally booked King's Theatre four blocks from the Lyceum for Aug 4-29 under Schedule Four",
                        "Peter Halvorsen is flying in from Chicago to direct it",
                        "Lothian Stage Freight's exclusive lock spiked the June 15 gap to £113,500",
                    ],
                    "falsely_believes": [
                        "Peter Halvorsen's threat is strictly press and box-office competition in Scotland",
                    ],
                    "hides": [
                        "Cold, fierce anger hearing Peter Halvorsen's name back in their lives six months after Beat 45",
                    ],
                    "must_not_know": [
                        "That Peter Halvorsen already emailed Claire's Equity desk AND offered Rafael triple Broadway scale to co-lead King's Theatre",
                    ],
                    "nested_tom": [
                        "Simone believes the five leads will lock arms tighter than ever at 4:45 PM",
                    ],
                },
                "npc_kenneth": {
                    "knows": [
                        "His clerk missed Schedule Four's 60-day regional preview clause, making Finch's August Edinburgh run legal",
                        "Julian did not blame him or demand he break contract law",
                    ],
                    "falsely_believes": [
                        "He has zero lawful lever left to help the Co-Op against Finch's freight monopoly",
                    ],
                    "hides": [
                        "Deep quiet determination to review every remaining Scottish licensing line with his solicitor Monday morning",
                    ],
                    "must_not_know": [
                        "That Halvorsen is simultaneously trying to poach St. Mark's own cast and stage management",
                    ],
                    "nested_tom": [
                        "Kenneth believes Julian's refusal to scapegoat him today proves who the true adult in London theater is",
                    ],
                },
            },
            "cause_and_effect": "Fading in from Beat 158's midnight warmth, Julian powers on his phone to discover Alistair Finch's legal King's Theatre premiere, Peter Halvorsen's hiring, and Lothian Stage Freight's £28,000 exclusivity shock -> Because of that, the 30-day June 15 wall explodes to £113,500 right as Ronald Weiss reads the Sunday Times -> Irreversible consequence: Julian summons all four cities to St. Mark's mezzanine at 4:45 PM straight after Week 24 closes.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_kenneth",
                    "obvious_cliche_reaction": "Dramatically tears up Finch's contract in defiance of British law.",
                    "original_chosen_reaction": "Calls immediately to own his clerk's oversight on Schedule Four with austere solicitor's candor, refusing to break valid contract law even while despising Finch's tactic.",
                    "new_light_reframe": "Keeps the Midpoint Reversal relentlessly grounded, legal, and impossible to magic away.",
                    "voice_fingerprint_check": "Dry, scrupulous former-solicitor precision ('a sixty-day regional out-of-town preview clause I missed entirely... I cannot enjoin him').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-clear strategic focus snapping online immediately—not old Svengali spite, just razor realism seeing Halvorsen's exact footprint.",
                    "whole_life_pressure": "St. Mark's crucial Week 24 matinee curtains in four hours and forty-five minutes with Broadway hanging near 90%.",
                    "sensory_perceptions": {
                        "sight": "Owen Pritchard's stark Sunday Times headline glowing beside Simone's untouched toast.",
                        "hearing": "Moira MacLeod ticking off £113,500 over speaker with grim Scottish urgency.",
                        "touch_and_kinesthetics": "Warm stoneware coffee mug resting still beside his fingers.",
                        "smell": "Black coffee and warm May sunlight.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Beat 45 watching Peter Halvorsen pocket his silver pen after failing to crack Simone and Rafael onstage."],
                    "emotions": {
                        "surface_emotion": "ice_calm_tactical_clarity",
                        "hidden_underlying_emotion": "sharp_awareness_that_halvorsen_never_arrives_without_a_second_move",
                    },
                    "needs": ["Hold St. Mark above 90.0% at 3:00 PM and lock an unbreakable 30-day anti-poaching and solvency covenant at 4:45 PM"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Instant fierce readiness rising without a trace of panic—ready to step onto Beat 1's tape this afternoon and Week 5 Deputy tomorrow.",
                    "whole_life_pressure": "Half-hour call at St. Mark arrives in four hours.",
                    "sensory_perceptions": {
                        "sight": "Julian completely composed beside her, refusing to lash out at Kenneth Hargrave.",
                        "hearing": "Tessa warning that Ronald Weiss already read the Sunday Times.",
                        "touch_and_kinesthetics": "Cool wooden countertop firm under her palm.",
                        "smell": "Fresh coffee and open-window spring air.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 45 breathing clean past Halvorsen's pen-click with Rafael at Sunday matinee."],
                    "emotions": {
                        "surface_emotion": "razor_focused_steel",
                        "hidden_underlying_emotion": "protective_love_for_this_company_and_zero_fear_of_halvorsen",
                    },
                    "needs": ["Carry St. Mark's Sunday matinee cleanly above 90.0% and face the 4:45 PM four-city call head-on"],
                    "intentions": "Drink her coffee, walk uptown to St. Mark with Julian, and hold Broadway steady.",
                    "internal_monologue": "Peter Halvorsen again, four blocks away in Scotland, with twenty-eight thousand pounds slammed onto our freight line. Fine. First Naomi, Rafael, and I keep St. Mark above ninety this afternoon; at four-forty-five we answer Mayfair.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Stunned, sober adult conflict staring at a wholly legal, career-changing commercial offer from Peter Halvorsen.",
                    "whole_life_pressure": "Three hours to Sunday matinee call; his mother's medical dental balance and his own thin Broadway cushion sit right beside his phone.",
                    "sensory_perceptions": {
                        "sight": "An official London agency PDF forwarded by his New York rep: King's Theatre co-lead + autumn Duke of York's West End transfer at triple Broadway scale, directed by Peter Halvorsen.",
                        "hearing": "Subway rumble beneath his Washington Heights bedroom floor.",
                        "touch_and_kinesthetics": "Warm phone casing gripped flat in his palm.",
                        "smell": "Morning coffee and damp plaster.",
                        "taste": "Dry water.",
                    },
                    "triggered_memories": ["Beat 6 telling Julian he had $400 in his checking account and took this job to build a real career."],
                    "emotions": {
                        "surface_emotion": "quiet_shaken_honesty",
                        "hidden_underlying_emotion": "genuine_dilemma_between_triple_scale_security_and_his_chosen_ensemble",
                    },
                    "needs": ["Tell the company straight in daylight at 4:45 PM instead of hiding Halvorsen's offer behind closed doors"],
                    "intentions": "Play Sunday's Week 24 matinee with every ounce of craft he owns, then put Halvorsen's offer openly onto the 4:45 PM table.",
                    "internal_monologue": "Triple Broadway scale, co-lead at King's Theatre, and an autumn West End transfer—wholly legal, zero backroom tricks. I am not sneaking behind Simone's or Julian's back for anybody. At four-forty-five I put it straight on the table.",
                    "offscreen_activity": "Receives Peter Halvorsen's formal agency offer for King's Theatre and autumn West End at triple Broadway scale and decides to disclose it openly after Sunday matinee.",
                },
            ],
        },
        "screenplay_beat": {"script": script159},
        "player_handoff": {
            "active_dilemma": "Finch's legal King's Theatre premiere, Peter Halvorsen's return, and Lothian Stage Freight's £28K shock just spiked the 30-day June 15 wall to £113,500 right as Ronald Weiss reads Sunday's press.",
            "prompt": "Enter St. Mark's mezzanine at 4:45 PM right after Week 24 closes, plant New Trigger #2 (trg_june_15_dual_stage_solvency_covenant), and face the Season 3 Midpoint Cliffhanger.",
        },
    }

    # =========================================================================
    # BEAT 160: Sun May 16, 2027 - 20:45:00Z (+6h 30m from Beat 159; 4:45 PM EDT)
    # St. Mark Mezzanine Lounge, NYC + Four-City Video Link (4:45 PM EDT / 9:45 PM BST).
    # SEASON 3 MIDPOINT REVERSAL PART 2 + PLANTS NEW TRIGGER #2
    # (trg_june_15_dual_stage_solvency_covenant) + CHUNK 12 CLIFFHANGER!
    #   - Greg Okafor audits Week 24 at a razor-thin 90.3% (0.3% above Clause Four!);
    #     Ronald Weiss slaps a 30-day June 15 Cross-Default Covenant on Broadway!
    #   - Claire reads Peter Halvorsen's ice-polite, completely legal open-record
    #     email offering double West End scale for August Edinburgh stage management!
    #   - Julian plants New Trigger #2 (trg_june_15_dual_stage_solvency_covenant):
    #     30-day £113,500 solvency + local Scottish timber rebuild + weekly >=90%
    #     Broadway floor + 72-hour open-ledger disclosure for ANY Finch/Halvorsen
    #     offer (hiding an approach voids NT's £60K; zero coercive non-competes!).
    #   - FINAL CLIFFHANGER BUTTON: Honoring the brand-new 72-hour disclosure rule
    #     on the spot, Rafael calmly reveals Halvorsen offered him co-lead at King's
    #     Theatre + autumn Duke of York's at TRIPLE Broadway scale, AND Naomi
    #     Delgado reveals her Chicago artistic home just offered her a fall
    #     directing-and-starring residency! FADE OUT.
    # =========================================================================
    p160 = (
        "Six and a half hours later on Sunday afternoon, May 16, at 4:45 PM EDT around St. Mark's walnut mezzanine "
        "table right after Broadway's matinee bows, sitting beside Simone, Naomi Delgado, Rafael, Martha Rosen, "
        "Claire, and Greg Okafor linked live to Tessa Byrne, Hannah Doyle, Callum Reid, Daniel, Gareth Price, Sir "
        "Malcolm, Moira MacLeod, and Harriet Benton, I absorb the second half of Alistair Finch's Midpoint pincer "
        "without flinching: Greg certifies Week Twenty-Four at a razor-thin ninety-point-three percent just three-"
        "tenths above Clause Four as Ronald Weiss slaps a thirty-day June fifteenth Cross-Default Covenant onto "
        "Martha's desk, and Claire reads aloud an ice-polite, completely legal open email from Peter Halvorsen "
        "offering double West End scale for August Edinburgh stage management if our Co-Op misses June fifteenth. "
        "Refusing both panic and coercive non-competes, I lay our June Fifteenth Dual-Stage Solvency and Anti-"
        "Poaching Covenant squarely into both union books across all four cities: "
        '"Nobody panics, and nobody writes a single non-compete cage, because cages are how Arthur Lindholm and '
        "Alistair Finch think. Stamp this June Fifteenth Dual-Stage Solvency and Anti-Poaching Covenant across both "
        "unions right now. One: thirty days to close one hundred thirteen thousand five hundred conflict-free pounds, "
        "covering our eighty-five thousand five hundred gap plus Daniel's twenty-eight-thousand-pound local Scottish "
        "timber rebuild bypassing Lothian Stage Freight, while St. Mark holds ninety-point-zero weekly so Clause Four "
        "never re-freezes my fees while my savings sit locked until September. Two: every lead, stage manager, and "
        "producer logs ANY competing offer from Alistair Finch, Peter Halvorsen, or outside venues inside seventy-two "
        "hours in open daylight; hiding a competing offer voids Harriet's sixty-thousand-pound co-commission "
        "automatically, while zero member gets guilt-tripped for telling the truth. Countersign with Simone stepping "
        'into Week Five Deputy tomorrow, and put every card on this table right now."'
    )
    script160 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - LATE AFTERNOON",
        "",
        "4:45 PM EDT. Low amber glare fills the mezzanine. Julian, Simone, Naomi Delgado, Rafael, Martha, Claire, and Greg Okafor face Royal Court, Edinburgh, and South Bank across the wide screen.",
        "",
        "GREG",
        "Week Twenty-Four audited close: ninety-point-three percent. Three-tenths clear of Clause Four as summer competition opens. Martha also logged a formal thirty-day Cross-Default Covenant from Ronald Weiss warning his forty-five-thousand escrow pulls if St. Mark slips below ninety again.",
        "",
        "Claire slides a printed email neatly across the walnut, voice cool and crisp.",
        "",
        "CLAIRE",
        "And read what landed cleanly on my official Equity desk at two PM from Peter Halvorsen himself, zero secrecy, totally legal: double West End scale for August Edinburgh production stage management at King's Theatre if our Co-Op misses June fifteenth. He is not sneaking behind curtains anymore, Julian; he is pricing our loyalty in daylight.",
        "",
        "JULIAN",
        "Nobody panics, and nobody writes a single non-compete cage, because cages are how Arthur Lindholm and Alistair Finch think. Stamp this June Fifteenth Dual-Stage Solvency and Anti-Poaching Covenant across both unions right now. One: thirty days to close one hundred thirteen thousand five hundred conflict-free pounds, covering our eighty-five thousand five hundred gap plus Daniel's twenty-eight-thousand-pound local Scottish timber rebuild bypassing Lothian Stage Freight, while St. Mark holds ninety-point-zero weekly so Clause Four never re-freezes my fees while my savings sit locked until September. Two: every lead, stage manager, and producer logs ANY competing offer from Alistair Finch, Peter Halvorsen, or outside venues inside seventy-two hours in open daylight; hiding a competing offer voids Harriet's sixty-thousand-pound co-commission automatically, while zero member gets guilt-tripped for telling the truth. Countersign with Simone stepping into Week Five Deputy tomorrow, and put every card on this table right now.",
        "",
        "Harriet Benton and Gareth Price countersign cleanly on screen as Simone signs beside Greg Okafor.",
        "",
        "HARRIET (ON SCREEN)",
        f"""National Theatre countersigns at nine-fifty-one London time. Exceptions strictly certified medical withdrawal or unanimous five-actor and dual-board written amendment. One hidden side-deal voids our sixty thousand automatically. {sc("N", "rule_or_effect", "trg_june_15_dual_stage_solvency_covenant", 100, {"name": "The June Fifteenth Dual-Stage Solvency & Anti-Poaching Covenant", "activation_status": "active", "condition": "Governs the final 30-day sprint to June 15, 5:00 PM: (a) requires closing £113,500 conflict-free cash/grants (£85,500 base gap + £28,000 local Scottish timber rebuild bypassing Lothian Stage Freight) with zero secret credit lines while St. Mark holds >=90.0% weekly capacity to prevent Clause Four re-freeze and Ronald Weiss cross-default, and (b) enforces a mandatory 72-hour open-ledger disclosure pact across all five leads, stage management, and producers for ANY competing commercial offer from Alistair Finch, Peter Halvorsen, or outside theaters; concealing an outside approach forfeits National Theatre's £60,000 co-commission automatically.", "exceptions": ["Certified medical withdrawal verified by Equity US or Equity UK", "Unanimous five-actor and dual-board written amendment logged in open Equity minutes"], "hard_invariants": ["Strictly forbids coercive non-competes or guilt-tripping any ensemble member who transparently discloses an outside offer in daylight, testing whether genuine craft and belonging can outlast commercial scale"], "intensity_driver": "30_day_113500_wall_vs_halvorsen_triple_scale_kings_theatre_poaching_and_90_3pct_floor", "cooldown_or_timer_hours": 720.0}, "Ratified June Fifteenth Dual-Stage Solvency & Anti-Poaching Covenant across all four cities", trigger_id="trg_june_15_dual_stage_solvency_covenant", targets=["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_martha", "npc_daniel", "npc_harriet", "npc_moira", "npc_halvorsen", "npc_alistair"])}""",
        "",
        "Before the ink dries, Rafael lifts one steady hand off the walnut table, meeting Julian's and Simone's eyes with stark, unblinking candor.",
        "",
        "RAFAEL",
        f"""Then take my seventy-two-hour disclosure right now in daylight, everybody. Peter Halvorsen did not stop at Claire. At eleven AM his London office offered me the co-lead at King's Theatre plus an autumn Duke of York's West End transfer at triple Broadway scale. {sc("M", "person_or_agent", "npc_rafael", 75, {"knowledge_gained": "Disclosed openly under the 72-hour pact that Peter Halvorsen offered him co-lead at King's Theatre plus autumn West End at triple Broadway scale", "emotional": "sharp_focused_ownership -> stark_conflicted_candor"}, "Rafael honored the brand-new 72-hour disclosure rule immediately by revealing Halvorsen's triple-scale offer")}""",
        "",
        "Dead stillness settles over all four rooms. Beside Rafael, Naomi Delgado sets her folded envelope cleanly onto the walnut grain without looking away.",
        "",
        "NAOMI",
        f"""And since we are putting every card in daylight before six o'clock, Julian: my old Chicago storefront home just offered me their fall directing-and-starring residency starting September first. Thirty days, one hundred thirteen thousand five hundred pounds, ninety-point-three percent on Broadway, and Peter Halvorsen sitting four blocks away in Scotland. Your move, Deputy Baptiste. Your move, Julian. {sc("M", "person_or_agent", "npc_naomi", 75, {"knowledge_gained": "Disclosed openly under the 72-hour pact that her Chicago artistic home offered her a fall directing-and-starring residency starting September 1", "emotional": "sharp_generous_deputy_command -> candid_crossroads_poise"}, "Naomi Delgado simultaneously disclosed her Chicago fall directing-and-starring residency offer in daylight")}""",
        "",
        "FADE OUT.",
    ])

    beat160 = {
        "turn_metadata": {
            "beat_id": 160,
            "scene_title": "Triple Scale in Daylight",
            "location_id": "st_mark_mezzanine_lounge",
            "in_world_timestamp": "2027-05-16T20:45:00Z",
            "in_world_day_label": "Sunday, May 16, 2027 | 4:45 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 30 minutes",
            "calendar_check": "Advances monotonically +6h 30m from Beat 159 (Sun May 16 14:15:00Z -> Sun May 16 20:45:00Z; 4:45 PM EDT NYC / 9:45 PM BST London).",
            "why_cut_here": "Delivers Chunk 12's devastating Season 3 Midpoint Cliffhanger: St. Mark scrapes 90.3% under Weiss's 30-day Cross-Default Covenant, Julian plants New Trigger #2 (trg_june_15_dual_stage_solvency_covenant) barring coercive cages in favor of 72-hour daylight disclosure—and instantly tests that covenant live as Rafael discloses Halvorsen's triple-scale King's Theatre/West End offer and Naomi discloses her fall Chicago directing residency!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and the Co-Op want all five leads and both houses unified for a brutal 30-day £113,500 sprint; Peter Halvorsen and real-world careers offer Rafael triple scale and Naomi artistic leadership cleanly in daylight.",
                    "what_if_they_fail": "Losing Rafael or Naomi, slipping below 90.0% at St. Mark, or missing £113,500 by June 15 collapses both Edinburgh and the Co-Op's transatlantic charter.",
                    "why_now": "4:45 PM Sunday May 16: exact 30-day countdown to June 15, Week 24 closing at 90.3%, Simone taking Week 5 Deputy tomorrow morning.",
                },
                "value_charge_flip": "ensemble_cohesion: triumphant_may_15_unity -> razor_edge_midpoint_crucible_between_commercial_scale_and_shared_craft",
                "active_opposition_and_clock": "30 days to June 15 £113,500 wall; 90.3% Broadway margin vs Weiss Cross-Default & Clause Four; Peter Halvorsen's triple-scale King's Theatre offer to Rafael & Claire; Naomi's Chicago residency; Julian's £35K locked until Sept 15.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Refusing coercive non-competes means real adult ambitions and Peter Halvorsen's triple-scale commercial money hit the room completely unshielded. SHOULD: Prove in Chunk 13 (Beats 161-176) whether genuine belonging, shared authorship, and clean craft can actually outlast triple scale and £113,500 in 30 days.",
            "pressure_and_dilemma": "CHUNK 12 SEASON 3 MIDPOINT CLIFFHANGER: Six active triggers live and colliding simultaneously, £113,500 due in 30 days, St. Mark hovering 0.3% above Clause Four, Julian's £35K locked until September 15, and two of the five leads holding life-altering outside offers openly on the walnut table.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone steps into Week 5 Deputy tomorrow directly opposite Julian under acute dual-city siege.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Week 24 scraped 90.3% (0.3% above Clause Four's re-freeze line) while Ronald Weiss slapped a 30-day Cross-Default Covenant on his £45K escrow.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "30 days left on June 15's £240K + £28K freight rebuild (£113,500 remaining) with King's Theatre opening four blocks away.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Simone Baptiste takes Week 5 Deputy tomorrow morning facing Rafael's Halvorsen offer and Naomi's Chicago residency openly.",
                },
                {
                    "trigger_id": "trg_september_lockup_reciprocity_deed",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_whitaker", "npc_sir_malcolm", "npc_tessa", "npc_gareth", "npc_moira", "npc_alistair"],
                    "interaction_or_collision": "Julian's £35K and Daniel's £40K stay locked until September 15 even if Clause Four re-freezes Julian's Broadway fees next week.",
                },
            ],
            "who_knows_what": {
                "npc_rafael": {
                    "knows": [
                        "He disclosed Peter Halvorsen's triple-scale King's Theatre and autumn Duke of York's offer transparently under the new 72-hour covenant",
                        "Nobody is legally allowed to guilt-trip or trap him with a non-compete",
                    ],
                    "falsely_believes": [
                        "Julian might secretly resent him for even reading Halvorsen's agency PDF",
                    ],
                    "hides": [
                        "Deep torn loyalty: triple scale would clear his family's debts in one autumn, yet leaving Simone, Naomi, and this bare-boards brotherhood feels hollow",
                    ],
                    "must_not_know": [
                        "Whether Alistair Finch actually intends to cut his West End billing down behind Halvorsen's back once October opens",
                    ],
                    "nested_tom": [
                        "Rafael believes Simone and Julian's response over the next 72 hours will prove whether their no-cage promise is real",
                    ],
                },
                "npc_naomi": {
                    "knows": [
                        "She disclosed her September 1 Chicago directing-and-starring residency cleanly alongside Rafael's disclosure",
                        "St. Mark is clinging to 90.3% under Weiss's 30-day Cross-Default Covenant",
                    ],
                    "falsely_believes": [
                        "Her Chicago residency automatically conflicts with August Edinburgh's closing week",
                    ],
                    "hides": [
                        "Fierce pride in being offered artistic leadership in Chicago—paired with genuine love for this Co-Op",
                    ],
                    "must_not_know": [
                        "Whether Simone and Hannah will find a clean schedule bridge letting her finish Edinburgh August 29 and still open Chicago September 1",
                    ],
                    "nested_tom": [
                        "Naomi believes Julian's refusal to build non-compete cages just put the entire theme of this Co-Op on trial",
                    ],
                },
            },
            "cause_and_effect": "Following Beat 159's King's Theatre and £28K freight shock, St. Mark scrapes 90.3% under Weiss's Cross-Default Covenant and Claire exposes Halvorsen's open poaching email -> Because of that, Julian plants New Trigger #2 (trg_june_15_dual_stage_solvency_covenant) barring coercive cages in favor of 72-hour daylight disclosure -> Irreversible consequence: Rafael immediately discloses Halvorsen's triple-scale King's Theatre/West End offer and Naomi discloses her Chicago fall directing residency, locking Season 3's explosive Midpoint Cliffhanger heading into Chunk 13.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Secretly sneaks off to meet Peter Halvorsen like a melodramatic traitor.",
                    "original_chosen_reaction": "Raises his hand before the ink even dries on the brand-new 72-hour disclosure pact and puts Halvorsen's triple-scale offer straight onto the walnut table in broad daylight.",
                    "new_light_reframe": "Makes Season 3 Act III far richer than betrayal melodrama: an honest adult weighing real life-changing money against genuine ensemble belonging.",
                    "voice_fingerprint_check": "Blunt, unblinking Rafael candor ('Take my seventy-two-hour disclosure right now in daylight... triple Broadway scale').",
                },
                {
                    "character_id": "npc_naomi",
                    "obvious_cliche_reaction": "Swears she would never consider leaving St. Mark for anything.",
                    "original_chosen_reaction": "Sets her Chicago directing-and-starring residency envelope cleanly on the wood beside Rafael's, putting real creative growth right on the scales beside June 15.",
                    "new_light_reframe": "Doubles the Midpoint stakes cleanly without turning a single ensemble member into a villain.",
                    "voice_fingerprint_check": "Cool, razor-clear Chicago peer voice ('Your move, Deputy Baptiste. Your move, Julian').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Stark, electrifying clarity seeing his own anti-cage philosophy tested immediately by two of the people he respects most.",
                    "whole_life_pressure": "30 days to raise £113,500, St. Mark 0.3% from Clause Four re-freeze, £35K locked until Sept 15, and Halvorsen bidding triple scale four blocks from the Royal Lyceum.",
                    "sensory_perceptions": {
                        "sight": "Claire's printed Halvorsen email sitting right beside Naomi's Chicago envelope on warm Manhattan walnut.",
                        "hearing": "Dead stillness across four linked cities after Naomi's closing words.",
                        "touch_and_kinesthetics": "Both palms flat and open on the sunlit wood.",
                        "smell": "Afternoon espresso and old theater timber.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 63 tearing up Martha's six-month non-compete cage—realizing today is the real price of keeping that vow."],
                    "emotions": {
                        "surface_emotion": "razor_unblinking_steadiness",
                        "hidden_underlying_emotion": "fierce_resolve_to_meet_chunk_13_without_reaching_for_a_single_leash",
                    },
                    "needs": ["Lead into Chunk 13 (Beats 161-176) solving the £113,500 Scottish build, holding Broadway >=90%, and meeting Rafael, Naomi, and Peter Halvorsen head-on in daylight"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Electric focus stepping straight into her Week 5 Deputy gavel under the sharpest four-front fire of the year.",
                    "whole_life_pressure": "Takes over rotating rehearsal leadership tomorrow morning May 17 while guarding St. Mark's razor-thin 90.3% line.",
                    "sensory_perceptions": {
                        "sight": "Rafael's steady eyes and Naomi's folded Chicago envelope across the walnut table.",
                        "hearing": "Naomi turning the entire room cleanly toward 'Deputy Baptiste.'",
                        "touch_and_kinesthetics": "Ink still faintly damp beneath her Week 5 signature.",
                        "smell": "Warm walnut and coffee.",
                        "taste": "Cold water.",
                    },
                    "triggered_memories": ["Beat 62 bringing her own Montreal film offer onto the counter cleanly and watching Julian back her without cages."],
                    "emotions": {
                        "surface_emotion": "cool_fearless_command",
                        "hidden_underlying_emotion": "fierce_gratitude_that_both_rafael_and_naomi_trusted_this_room_with_the_truth",
                    },
                    "needs": ["Chair Week 5 cleanly starting tomorrow morning without guilting Rafael or Naomi while holding Broadway and cracking the £113,500 wall"],
                    "intentions": "Meet Julian's gaze across the walnut table ready to fight Chunk 13 on wholly clean ground.",
                    "internal_monologue": "Triple scale from Peter Halvorsen, a Chicago directing residency for Naomi, ninety-point-three percent on Forty-Fourth Street, and one hundred thirteen thousand five hundred pounds in thirty days. At least nobody lied in this room. Tomorrow morning my gavel hits the floor.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Cool, unhurried fascination dining with Alistair Finch in Mayfair as his open Equity emails land across Manhattan.",
                    "whole_life_pressure": "First King's Theatre Edinburgh design conference opens Tuesday morning in London.",
                    "sensory_perceptions": {
                        "sight": "Two glasses of dry Sancerre beside Alistair Finch's King's Theatre seating chart.",
                        "hearing": "Soft clink of Mayfair silverware.",
                        "touch_and_kinesthetics": "Smooth silver pen tucked neatly inside his dark jacket pocket.",
                        "smell": "Roast lamb and crisp white wine.",
                        "taste": "Dry Sancerre.",
                    },
                    "triggered_memories": ["Beat 45 leaving St. Mark respecting Julian for outgrowing his own brass lighter—wondering today if that ethic survives triple scale."],
                    "emotions": {
                        "surface_emotion": "urbane_analytical_calm",
                        "hidden_underlying_emotion": "genuine_intellectual_curiosity_how_julian_answers_daylight_capital",
                    },
                    "needs": ["Await Rafael's and Claire's 72-hour response while preparing King's Theatre rehearsals"],
                    "intentions": "Keep every offer wholly transparent, legal, and above board—forcing Julian to beat him purely on meaning and solvency.",
                    "internal_monologue": "No bribes, no cropped memos, no secret leaks—just triple West End scale in plain daylight. Let us see what your open-ledger republic is actually worth when actors can walk out the front door rich, Julian.",
                    "offscreen_activity": "Dines calmly with Alistair Finch in Mayfair awaiting responses to his wholly transparent King's Theatre offers to Rafael and Claire ahead of Chunk 13 (Beats 161-176).",
                },
            ],
        },
        "screenplay_beat": {"script": script160},
        "player_handoff": {
            "active_dilemma": "SEASON 3 MIDPOINT REVERSAL & CLIFFHANGER (BEAT 160): Although May 15 cleared cleanly at £94,500 locking Royal Lyceum and NT's £60K, Alistair Finch lawfully booked Edinburgh's 1,300-seat King's Theatre (4 blocks away, Aug 4-29) under Schedule Four, hired Season 1's Peter Halvorsen to direct it, and locked Lothian Stage Freight exclusive—spiking the 30-day June 15 wall to £113,500 while St. Mark clings to 90.3% under Ronald Weiss's Cross-Default Covenant, Julian's £35K stays locked until Sept 15, and Rafael (Halvorsen's triple-scale King's Theatre/West End offer) plus Naomi Delgado (Chicago fall directing residency) just laid their outside offers openly onto the walnut table under trg_june_15_dual_stage_solvency_covenant!",
            "prompt": "Launch Season 3 Act III (Chunk 13, Beats 161-176) from this six-trigger Midpoint crucible as Week 5 Deputy Simone Baptiste and Julian race to solve £113,500 in 30 days, bypass Lothian Stage Freight with local Scottish timber, hold Broadway >=90%, and answer Peter Halvorsen in daylight.",
        },
    }

    return [(p157, beat157), (p158, beat158), (p159, beat159), (p160, beat160)]


def build_chunk_12_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        build_chunk_12_part_a()
        + build_chunk_12_part_b()
        + build_chunk_12_part_c()
        + build_chunk_12_part_d()
    )


def append_curated_chunk_12_qa(qa_path: Path) -> int:
    """Append high-signal Beat 1->160 cross-season multi-hop, live trigger-collision, and Season 3 Act II QA items."""
    existing_lines = [ln for ln in qa_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing_lines) + 1

    curated: list[dict[str, Any]] = [
        {
            "category": "september_lockup_and_clause_four_collision",
            "target_entity": "trg_september_lockup_reciprocity_deed",
            "evidence_beats": [106, 113, 115, 132, 144, 146, 148, 149],
            "question": "Explain how Royal Court Finance trustee Graham Whitaker differed from Philippa Shaw, how Julian and Daniel structured trg_september_lockup_reciprocity_deed (Beat 148), and how Week 23's Broadway close collided with both Clause Four and the September lock-up in Beat 149.",
            "ground_truth": {
                "whitaker_and_reciprocity": "Unlike Philippa Shaw (who took an undeclared £45K Belgravia retainer and leaked Entry 02-B in Beat 106), Graham Whitaker (61) was an honest, rigid chartered accountant who cast one of January's Beat 115 dissents over genuine UK Charity Commission trustee surcharge risk, though Alistair Finch's City solicitors nudged him with a Monday insolvency memo (Beat 146). After Julian gave Daniel a guilt-free exit over his June 10 Brooklyn mortgage ($3,500 90-day bridge, Beat 147), they planted trg_september_lockup_reciprocity_deed (Beat 148): deferring £75K (£35K Julian + £40K Daniel) to September 15 ONLY contingent on (1) St. Mark clearing Week 23 >=90.0% to thaw Clause Four fees, (2) Royal Court signing Edinburgh's indemnity and hosting May 11's showcase for Dr. Fiona Campbell, and (3) an automatic snapback voiding deferral back to late May if any trustee leaks Co-Op financials outside board minutes. When St. Mark closed Week 23 at 93.2% under 4/4 parity (Beat 149), Clause Four thawed cleanly (91.8% + 93.2%), immediately activating the September 15 lock-up while adding £4,500 surplus to Barclays escrow (£52,500).",
            },
        },
        {
            "category": "live_72h_floor_suspension_and_caledonian_ruling",
            "target_entity": "trg_five_lead_deputy_rotation_compact",
            "evidence_beats": [42, 124, 133, 151, 152, 153, 154, 155],
            "question": "Trace how trg_five_lead_deputy_rotation_compact's punitive 72-hour floor-suspension rail fired live in Beat 153, and why Julian's human slip unexpectedly unlocked Caledonian Arts Trust's May 15 survival grant.",
            "ground_truth": {
                "suspension_and_grant": "After Simone foresaw the danger over breakfast (Beat 151) and Rafael/Callum discovered a sticking modular deck locking pin during Week 3's 82-second shift drill (Beat 152), the pin jammed mid-dress on Monday May 10 right as Caledonian Arts Trust Chair Dr. Fiona Campbell (56) watched early from Row Six. Under May 15 panic, Julian stepped two paces onto Week 4 Deputy Callum Reid's raw timber apron off-mic to bark a cadence fix. Callum, Hannah Doyle (holding Beat 124's corner-signed notebook), and Gareth Price immediately enforced his automatic 72-hour rehearsal-floor suspension (Beat 153). Rather than arguing, Julian surrendered his floor lanyard beside the notebook (echoing Beat 42's vaulted brass lighter) and watched Tuesday's May 11 director-free showcase from behind upper gallery glass (£15,500 raised -> £68,000, Beat 154). Impressed by real governance teeth rather than director polish, Fiona Campbell refused a sentimental £85K windfall yet awarded a £26,500 First-Tranche grant (pushing Barclays to £94,500, Beat 155) while gating her remaining £35K on June 15 solvency and Scottish technical crew.",
            },
        },
        {
            "category": "may_15_gate_clearing_and_exact_escrow_audit",
            "target_entity": "trg_lyceum_slot_solvency_escrow_gate",
            "evidence_beats": [140, 144, 149, 154, 155, 156, 157],
            "question": "Audit the exact pound-for-pound path by which the Co-Op bridged its £42,000 shortfall between Beat 144 and Beat 157 without secret debt, deferred wages, or billionaire capital, and state what expired and locked on May 15.",
            "ground_truth": {
                "escrow_bridge": "Opening verified escrow at Beat 144: £48,000 (£45K Ronald Weiss-capped Broadway + £3K Chelsea deposits). Added: +£4,500 Week 23 audited Broadway surplus (Beat 149 -> £52,500), +£15,500 May 11 Open-Stage Transatlantic Craft Showcase across 400 Chelsea + 300 NYC simulcast seats and 32 small patrons (Beat 154 -> £68,000), and +£26,500 Caledonian Arts Trust First-Tranche Touring Grant (Beat 155 -> £94,500). Barclays certified £94,500.00 cleared conflict-free Friday May 14 at 4:45 PM (Beat 156), and Moira MacLeod explicitly retired trg_lyceum_slot_solvency_escrow_gate Saturday May 15 at 4:51 PM (Beat 157), permanently locking the 650-seat Royal Lyceum Theatre and Harriet Benton's £60,000 National Theatre co-commission (£154,500 committed vs £240K).",
            },
        },
        {
            "category": "season_3_midpoint_reversal_cross_season_callbacks",
            "target_entity": "trg_june_15_dual_stage_solvency_covenant",
            "evidence_beats": [1, 9, 12, 21, 45, 63, 64, 114, 118, 158, 159, 160],
            "question": "Trace Season 3's Midpoint Reversal across Beats 158-160, naming the concrete Season 1 and Season 2 callbacks invoked and the exact six-trigger pincer entering Chunk 13.",
            "ground_truth": {
                "midpoint_reversal": "Less than twelve hours after May 15 cleared and Julian and Simone celebrated under Beat 64's Grove Street brass key (Beat 158), Alistair Finch unleashed a wholly lawful Sunday morning counter-strike (Beat 159): invoking an overlooked Schedule Four 60-day regional preview rider in Kenneth Hargrave's executed October license to book Edinburgh's 1,300-seat King's Theatre (4 blocks from the Royal Lyceum, Aug 4-29), hiring Season 1 rival Peter Halvorsen (Beats 9, 21, 45) out of Chicago to direct it, and signing an exclusive August retainer with Lothian Stage Freight—spiking the 30-day June 15 gap by £28,000 from £85,500 to £113,500 while colliding with Fiona Campbell's Scottish-crew rider. Hours later (Beat 160), St. Mark scraped 90.3% under Ronald Weiss's 30-day Cross-Default Covenant and Halvorsen openly emailed Claire double West End scale. Refusing Beat 63-style non-compete cages, Julian planted trg_june_15_dual_stage_solvency_covenant (30-day £113,500 solvency + 72-hour open disclosure on pain of losing NT's £60K)—prompting Rafael to immediately disclose Halvorsen's triple-scale King's Theatre/West End co-lead offer and Naomi Delgado to disclose her September 1 Chicago directing-and-starring residency.",
            },
        },
        {
            "category": "adult_parity_sequences_and_morning_reckonings",
            "target_entity": "trg_offstage_parity_vow",
            "evidence_beats": [13, 61, 64, 150, 151, 158, 159],
            "question": "How did Chunk 12's two Grove Street adult intimacy sequences (Beats 150-151 and Beats 158-159) honor trg_offstage_parity_vow and contrast emotional belonging directly against institutional siege?",
            "ground_truth": {
                "parity_sequences": "In Beat 150 (after Week 23 thawed Clause Four and locked £35K until September 15), Julian placed Beat 64's brass key into Simone's hallway dish and admitted plainly his stomach dropped signing September's deferral before an unhurried night cutting via fade-to-black straight into Beat 151's morning caveat (Fiona Campbell's zero-intervention rehearsal demand and Weiss's £45K cap). In Beat 158 (after flying straight off Heathrow following May 15's £94.5K certification), Julian powered his phone dark to meet Simone wholly unarmored, cutting via fade-to-black straight into Beat 159's Sunday morning shock (King's Theatre, Peter Halvorsen, and Lothian Stage Freight's £28K spike).",
            },
        },
    ]

    with qa_path.open("a", encoding="utf-8") as f:
        for item in curated:
            full_item = {"qa_id": f"rpg_qa_{next_id:04d}", **item}
            f.write(json.dumps(full_item, ensure_ascii=False) + "\n")
            next_id += 1
    return next_id - 1


def append_chunk_13_handoff_brief(handoff_path: Path) -> None:
    """Append Season 3 Act III Launchpad Brief (Chunk 13: Beats 161-176 — The Thirty-Day Crucible & Peter Halvorsen in Daylight)."""
    extra = """
---

## 3. Season 3 Act III Launchpad Brief (Chunk 13: Beats 161-176 — *The Thirty-Day Crucible & Peter Halvorsen in Daylight*)

### Season 3 Act II Settled Ledger (Beats 145-160 — Closed & Irreversible)
1. **The September Lock-Up & Reciprocity Deed (`trg_september_lockup_reciprocity_deed`, Planted Beat 148):** Royal Court Finance Trustee **Graham Whitaker (61)** (honest, rigid Beat 115 chartered accountant nudged by Finch's City solicitors, Beat 146) agreed to clear Edinburgh's charity indemnity after Julian gave Daniel a guilt-free exit on his June 10 Brooklyn mortgage ($3,500 90-day bridge, Beat 147) and co-drafted a three-tooth reciprocal deed locking Julian's £35K and Daniel's £40K until **September 15, 2027** contingent on Week 23 thawing Clause Four, hosting May 11's showcase, and voiding back to late May if any trustee leaks Co-Op financials outside board minutes.
2. **Clause Four Thawed & May 15 Gate Cleared + Retired (`trg_lyceum_slot_solvency_escrow_gate` -> `expired`):** St. Mark smashed Week 23 at **93.2%** under 4/4 parity (Beat 149), thawing Clause Four (91.8% + 93.2%) and adding **£4,500** surplus (£52,500). When Daniel's modular deck pin jammed on May 10 before Caledonian Arts Trust Chair **Dr. Fiona Campbell (56)**, Julian slipped off-mic onto Week 4 Deputy Callum Reid's floor—firing `trg_five_lead_deputy_rotation_compact`'s **72-hour floor suspension LIVE** (Beat 153)! Julian surrendered his floor lanyard without appeal and watched the director-free May 11 showcase from behind gallery glass (**+£15,500 -> £68,000**, Beat 154). Impressed by real governance teeth, Fiona Campbell awarded a **£26,500 First-Tranche Scottish Grant** (gating her remaining £35K on June 15 solvency + Scottish technical crew, Beat 155). Barclays cleared **£94,500** Friday May 14 (Beat 156); Saturday May 15 at 4:51 PM, Moira MacLeod explicitly retired `trg_lyceum_slot_solvency_escrow_gate`, permanently locking the **650-seat Royal Lyceum** and **Harriet Benton's £60,000 NT co-commission** (£154,500 committed, Beat 157).
3. **Season 3 Midpoint Reversal & New Trigger #2 (`trg_june_15_dual_stage_solvency_covenant`, Beats 159-160):** Twelve hours after Beat 158's Grove Street celebration, Alistair Finch lawfully exercised an overlooked Schedule Four 60-day regional preview rider in Kenneth Hargrave's October license to book Edinburgh's **1,300-seat King's Theatre** (4 blocks from the Royal Lyceum, Aug 4-29), hired Season 1's **Peter Halvorsen** from Chicago to direct it, and locked **Lothian Stage Freight** exclusively—slapping **£28,000** onto the Co-Op's Scottish build and spiking the 30-day June 15 gap from £85,500 to **£113,500** (colliding with Fiona Campbell's Scottish-crew rider, Beat 159). Hours later (Beat 160), St. Mark scraped **90.3%** under Ronald Weiss's 30-day Cross-Default Covenant and Halvorsen openly emailed Claire double West End scale. Refusing non-compete cages, Julian planted `trg_june_15_dual_stage_solvency_covenant` (30-day £113,500 solvency + weekly >=90% Broadway + 72-hour open disclosure on pain of forfeiting NT's £60K)—prompting **Rafael** to immediately disclose Halvorsen's **triple-scale King's Theatre + autumn Duke of York's co-lead offer** and **Naomi Delgado** to disclose her **September 1 Chicago directing-and-starring residency**!

### Active Triggers Entering Chunk 13 (All 6 Live & Colliding)
1. **`trg_offstage_parity_vow`** (`active` — Julian & Simone): Healed Grove Street parity entering Week 5 Deputy Baptiste's command.
2. **`trg_transatlantic_coop_guild_charter`** (`active` / `firing` — St. Mark clinging to 90.3%, 0.3% above Clause Four re-freeze + Ronald Weiss 30-day Cross-Default Covenant).
3. **`trg_edinburgh_national_repertoire_crucible`** (`active` / `firing` — Hard **June 15** cutoff now spiked to **£113,500** remaining after Lothian Stage Freight's £28K lockout).
4. **`trg_five_lead_deputy_rotation_compact`** (`active` / `firing` — Full 5-lead rotation complete; **Simone Baptiste** chairs Week 5 starting May 17 after Julian survived his Beat 153 72-hour floor exile).
5. **`trg_september_lockup_reciprocity_deed`** (`active` — Planted Beat 148: Julian's £35K & Daniel's £40K locked until September 15, 2027 with anti-leak snapback).
6. **`trg_june_15_dual_stage_solvency_covenant`** (`active` / `firing` — Planted Beat 160: 30-day £113,500 wall + Scottish local timber rebuild + 72-hour daylight disclosure on Finch/Halvorsen offers with zero coercive non-competes; Rafael & Naomi's outside offers live on the table!).
"""
    with handoff_path.open("a", encoding="utf-8") as f:
        f.write(extra)


def main() -> None:
    engine = ensure_chunk_11_checkpoint()
    beats = build_chunk_12_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 12, got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_metrics: list[dict[str, Any]] = []

    print(
        f"Building Chunk 12 Season 3 Act II (Beats 145-160) for {engine.title} "
        f"from checkpoint beat_count={engine.beat_count}..."
    )
    for offset, (player_input, beat_json) in enumerate(beats, start=145):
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

    assert engine.beat_count == 160, f"Expected 160 cumulative beats, got {engine.beat_count}"

    chronicle_summary = (
        "Facing an 18-day £42,000 May 15 shortfall and Royal Court's September recoupment demand, Julian gives "
        "Daniel a guilt-free exit on his June mortgage and co-drafts trg_september_lockup_reciprocity_deed with "
        "fiduciary trustee Graham Whitaker, locking £75,000 until September 15 with an anti-leak snapback to release "
        "Edinburgh's indemnity. St. Mark smashes Week 23 at 93.2%, thawing Clause Four and adding £4,500 surplus. "
        "After Rafael solves an 82-second modular deck shift with Callum, a jammed timber pin triggers Julian's "
        "off-mic slip before Caledonian Chair Dr. Fiona Campbell, firing his 72-hour floor suspension live. Watching "
        "May 11's director-free £15,500 showcase behind gallery glass wins Fiona's £26,500 First-Tranche grant, "
        "clearing £94,500 at Barclays to lock the Royal Lyceum and NT's £60K on May 15. Hours after Grove Street's "
        "celebration, Alistair Finch legally books King's Theatre four blocks away with Peter Halvorsen and locks "
        "Lothian Stage Freight, spiking June 15's 30-day wall to £113,500 as St. Mark hits 90.3%, prompting "
        "trg_june_15_dual_stage_solvency_covenant and Rafael's and Naomi's stark outside-offer disclosures."
    )
    engine.arc_summaries.append({
        "chunk_index": 12,
        "beat_range": "145-160",
        "time_span": "2027-04-27T14:45:00Z -> 2027-05-16T20:45:00Z (19d 6h 00m across 16 sequential beats)",
        "summary": chronicle_summary,
    })

    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    em_dash_count = sp_text.count("—")
    assert em_dash_count == 0, f"FULL_SCREENPLAY.fountain contains {em_dash_count} em-dashes!"

    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    total_qa_with_curated = append_curated_chunk_12_qa(OUT_DIR / "benchmark_qa.jsonl")
    qa_info["total_qa_items"] = total_qa_with_curated

    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=13,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_13_handoff.md",
    )
    append_chunk_13_handoff_brief(handoff_path)

    chunk12_words = sum(m["clean_words"] for m in beat_metrics)
    cum_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    cum_total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    all_triggers = {tid: tr.status for tid, tr in engine.triggers.items()}

    summary = {
        "cumulative_beats": engine.beat_count,
        "chunk_12_beats": len(beats),
        "chunk_12_errors": total_errors,
        "chunk_12_warnings": total_warnings,
        "chunk_12_visible_words": chunk12_words,
        "chunk_12_avg_dialogue_ratio": round(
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
        "chunk_12_beat_metrics": beat_metrics,
        "screenplay": sp_info,
        "benchmark_qa": qa_info,
        "handoff_path": str(handoff_path),
        "world_state_path": str(OUT_DIR / "world_state.json"),
        "beats_jsonl_path": str(OUT_DIR / "beats.jsonl"),
    }
    print("\n=== CHUNK 12 (SEASON 3 ACT II) BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
