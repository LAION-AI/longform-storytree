#!/usr/bin/env python3
"""Build Chunk 11 (Beats 129-144, Season 3 Act I: The Transatlantic Co-Op & The June Fifteenth Gate)
for Scenario 02: The Fourth Wall Rehearsal.

Resumes reproducibly from the verified Chunk 10 checkpoint (beat_count == 128,
running build_chunk_10.py first if needed), advances 16 sequential HBO-grade beats
(Beats 129-144) with monotonic ISO timestamps (2027-04-05 -> 2027-04-27), validates
every beat via validate_beat() asserting 0 errors, 0 warnings, 350-500 visible words,
and >=80% dialogue discipline, folds all inline W/M/N state changes, collides active
Season 3 triggers live (trg_transatlantic_coop_guild_charter Clause Four 90% automatic
fee freeze, trg_edinburgh_national_repertoire_crucible, and trg_offstage_parity_vow),
introduces 3 fresh grounded adult arts/governance figures (Moira MacLeod, Harriet Benton,
Kenneth Hargrave), plants 2 new intricate conditional triggers
(trg_five_lead_deputy_rotation_compact and trg_lyceum_slot_solvency_escrow_gate), weaves
concrete Season 1 & Season 2 callbacks (Beat 1 white spike tape, Beat 42 File 44-B,
Beat 64 Grove Street brass key, Beat 90 Entry 02-B, Beat 114 £13K bare boards, Beat 124
corner-signed stitched notebook), honors 50% soft-erotic / 50% fade-to-black consensual
adult intimacy with crisp morning reckoning, closes Season 3 Act I on a taut financial
and institutional cliffhanger, appends a ~140-word Chunk 11 chronicle summary to
engine.arc_summaries, and exports:
  - world_state.json (144 cumulative beats)
  - beats.jsonl (144 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 144 beats, zero em-dashes)
  - benchmark_qa.jsonl (cross-season Beat 1->144 multi-hop & trigger-collision QA)
  - chunk_12_handoff.md (Season 3 Act II handoff brief for Beats 145-160)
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
CHUNK10_SCRIPT = OUT_DIR / "build_chunk_10.py"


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


def ensure_chunk_10_checkpoint() -> RPGStateEngine:
    """Ensure OUT_DIR holds the exact Beat-128 Chunk 10 checkpoint before loading."""
    ws_path = OUT_DIR / "world_state.json"
    needs_rebuild = True
    if ws_path.exists():
        try:
            data = json.loads(ws_path.read_text(encoding="utf-8"))
            if int(data.get("beat_count", -1)) == 128:
                needs_rebuild = False
        except Exception:
            needs_rebuild = True

    if needs_rebuild:
        print("Rebuilding verified Chunk 10 checkpoint (Beats 1-128) first...")
        subprocess.run([sys.executable, str(CHUNK10_SCRIPT)], check=True)

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 128, f"Expected Chunk 10 checkpoint at beat_count==128, got {engine.beat_count}"
    return engine


def build_chunk_11_part_a() -> list[tuple[str, dict[str, Any]]]:
    """Beats 129-132: Clause Four Warning at 89.4%, Harriet Benton & Moira MacLeod, Kenneth Hargrave in Row Four, Clause Four Fires at 89.1%."""

    # =========================================================================
    # BEAT 129: Mon Apr 5, 2027 - 14:30:00Z (+21d 17h 15m from Beat 128)
    # St. Mark Mezzanine Lounge, NYC (10:30 AM EDT / 3:30 PM BST London).
    # Post-Easter Broadway softness hits 89.4% (Week 1 under Clause Four's 90.0%
    # trigger!). Martha Rosen's domestic investors rattle her into pitching a
    # single-star Simone homecoming blitz OR an emergency Clause Four waiver.
    # Naomi Delgado bristles sharply protecting her earned above-the-title
    # Broadway sovereignty; Julian refuses to bend Clause Four in daylight.
    # =========================================================================
    p129 = (
        "Three weeks after closing Season Two beneath twin ghost lights, on Monday morning, April 5, at 10:30 AM EDT "
        "around the walnut table in St. Mark's mezzanine lounge with rain streaking Forty-Fourth Street glass, I sit "
        "across from Martha Rosen, Greg Okafor, Naomi Delgado, Rafael, and Claire staring flatly at Week Twenty's "
        "audited gross sheet showing St. Mark dipped to eighty-nine-point-four percent across post-Easter spring "
        "softness, placing Clause Four of our Transatlantic Co-Op Charter one bad week away from freezing my director "
        "fees and Martha's producer fees while my thirty-five thousand pounds of personal savings remain locked in "
        "London until late May. When Martha snaps that two bridge investors already called demanding we ask Simone's "
        "agent to fly her back early from Montreal for a solo-headliner rescue blitz OR invoke an emergency waiver on "
        "Clause Four, I set my plain stitched notebook flat on the wood and shut both shortcuts down in daylight: "
        '"Nobody touches Clause Four with an emergency waiver after one soft spring week, Martha, because we signed '
        "that ninety-point-zero floor in front of both Equity unions so cast payroll never absorbs box-office weather. "
        "If Week Twenty-One closes below ninety percent Sunday night, my front-end fees freeze to zero right beside "
        "yours even if my checking account hurts until May recoupment. And nobody calls Montreal to turn Simone's "
        "return into a solo-marquee stunt over Naomi Delgado's above-the-title billing. Naomi and Rafael carried "
        "March at ninety-five percent; give us forty-eight hours while I meet the National Theatre and Edinburgh desk "
        'in London tomorrow, and tell your bridge investors our books stay open."'
    )
    script129 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - MORNING",
        "",
        "10:30 AM EDT. April rain streaks tall windows above Forty-Fourth Street. Martha Rosen taps a red-circled 89.4% box-office sheet across the walnut table before Julian, Greg Okafor, Naomi Delgado, Rafael, and Claire.",
        "",
        "MARTHA",
        f"""Eighty-nine-point-four percent across Easter week, Julian, six-tenths below Clause Four's line! Two of my bridge investors rang at eight AM demanding either a quiet Co-Op waiver before Sunday or a solo-star homecoming blitz pulling Simone back from Montreal four days early to juice advance sales! {sc("W", "grp_production_equity", "grp_production_equity", 50, {"resources": "st_mark_week_20_dipped_to_89_4pct_placing_clause_four_one_week_from_automatic_fee_freeze", "alert_level": "clause_four_week_one_breach_active_investor_pressure"}, "Post-Easter Broadway softness dropped St. Mark to 89.4%, putting Clause Four on a one-week fuse")}""",
        "",
        "Naomi Delgado sets her coffee cup down with one crisp porcelain click, eyes razor-cold on Martha.",
        "",
        "NAOMI",
        f"""Solo-star rescue blitz? Read the permanent co-lead contract you signed on Claire's lectern five weeks ago, Martha. Rafael and I held ninety-five percent through March rain; one slow Easter matinee hits and suddenly you want to bury my billing under Simone's airport arrival! {sc("M", "person_or_agent", "npc_naomi", 50, {"emotional": "serene_earned_broadway_sovereignty -> razor_territorial_alertness", "knowledge_gained": "Learned St. Mark dipped to 89.4% and Martha's bridge investors want a solo-star Simone homecoming blitz"}, "Naomi bristled immediately at Martha's suggestion of overriding her earned co-lead billing")}""",
        "",
        "RAFAEL",
        "Easy, Naomi, she is panicking over investors, not your craft. Still, Martha, pulling Simone off Quebec reshoots smells like November flash codes all over again.",
        "",
        "JULIAN",
        "Nobody touches Clause Four with an emergency waiver after one soft spring week, Martha, because we signed that ninety-point-zero floor in front of both Equity unions so cast payroll never absorbs box-office weather. If Week Twenty-One closes below ninety percent Sunday night, my front-end fees freeze to zero right beside yours even if my checking account hurts until May recoupment. And nobody calls Montreal to turn Simone's return into a solo-marquee stunt over Naomi Delgado's above-the-title billing. Naomi and Rafael carried March at ninety-five percent; give us forty-eight hours while I meet the National Theatre and Edinburgh desk in London tomorrow, and tell your bridge investors our books stay open.",
        "",
        "Greg Okafor underlines 89.4% neatly on his yellow union sheet without raising his voice.",
        "",
        "GREG",
        f"""Week One below ninety percent logged cleanly at ten-thirty-four AM under Clause Four of the Transatlantic Co-Op Charter. Force majeure does not cover soft post-Easter tourist traffic, Martha. Cast payroll stays untouched, Naomi's above-the-title billing stays untouched, and if Sunday closes under ninety-point-zero, both producer and director front-end fees freeze automatically Monday morning. {sc("N", "rule_or_effect", "trg_transatlantic_coop_guild_charter", 50, {"intensity_level": "week_one_below_90pct_logged_at_89_4pct_one_week_to_automatic_fee_freeze"}, "Greg Okafor formally logged Week One under Clause Four at 89.4% capacity", trigger_id="trg_transatlantic_coop_guild_charter")}""",
        "",
        "CLAIRE",
        "Midweek advance sits at eighty-eight-point-nine right now, Julian, and Royal Court's ten-week sellout cannot cross-subsidize Forty-Fourth Street under Schedule B. You fly to Heathrow tonight knowing Sunday is live.",
        "",
        "MARTHA",
        f"""Fine. Zero waivers, zero Montreal phone calls. Just remember while you sip tea at Royal Court Wednesday, Julian: noble poverty looks terrific on an open ledger until my investors refuse to release our Edinburgh escrow. {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "taut_pioneering_grit -> sharp_cornered_investor_strain"}, "Martha accepted the Week One logging while warning investor nerves threaten Edinburgh escrow")}""",
    ])

    beat129 = {
        "turn_metadata": {
            "beat_id": 129,
            "scene_title": "Clause Four at Eighty-Nine Point Four",
            "location_id": "st_mark_mezzanine_lounge",
            "in_world_timestamp": "2027-04-05T14:30:00Z",
            "in_world_day_label": "Monday, Apr 5, 2027 | 10:30 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "21 days 17 hours 15 minutes",
            "calendar_check": "Advances monotonically +21d 17h 15m from Beat 128 (Sun Mar 14 21:15:00Z -> Mon Apr 5 14:30:00Z; 10:30 AM EDT in NYC, 3:30 PM BST in London).",
            "why_cut_here": "Launches Season 3 Act I straight into real economic friction: St. Mark dips to 89.4%, putting Clause Four on a one-week fuse while colliding Martha's investor pressure against Naomi Delgado's permanent above-the-title billing and Julian's illiquid savings.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Martha wants a Clause Four emergency waiver or a Simone solo-star blitz from Julian and Greg; Naomi insists her permanent co-lead billing stand unbroken.",
                    "what_if_they_fail": "If St. Mark stays below 90.0% Sunday, Martha and Julian lose 100% of front-end fees while Julian is illiquid until May, and bridge investors may stall Edinburgh escrow.",
                    "why_now": "Monday 10:30 AM audit close immediately after Easter week dipped to 89.4%, hours before Julian's flight to London for National Theatre and Edinburgh talks.",
                },
                "value_charge_flip": "coop_confidence: euphoric_season_2_triumph -> tested_by_real_89_4pct_spring_softness",
                "active_opposition_and_clock": "Sunday Week 21 close vs 90.0% Clause Four freeze; June 15 £240K Edinburgh solvency gate.",
                "someone_behaves_badly": "Martha impulsively floats overriding Naomi's earned billing with a solo Simone homecoming blitz in front of Naomi; Naomi snaps back coldly defending her marquee.",
            },
            "core_problem": "IS: Open-ledger Co-Op governance feels heroic at 95% capacity and agonizing at 89.4% when personal savings are locked until May. SHOULD: Clause Four must hold its real teeth without trampling Naomi Delgado's sovereignty or begging for private waivers.",
            "pressure_and_dilemma": "Bend Clause Four or demote Naomi to soothe nervous investors and shatter the Co-Op's moral spine, OR let the automatic fee freeze tick toward Sunday while Julian has zero liquid personal cushion.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone is wrapping her final two weeks in Montreal; Julian refuses to meddle with her film schedule to rescue St. Mark's weekly gross.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Week 1 below 90.0% (89.4%) formally logged by Greg Okafor; one more sub-90% week automatically freezes Julian's and Martha's front-end fees.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Martha warns bridge investor nerves over St. Mark's dip directly threaten Broadway's share of the £240,000 June 15 Edinburgh escrow.",
                },
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": [
                        "St. Mark closed Week 20 at 89.4% and midweek advance sits at 88.9%",
                        "Greg Okafor formally logged Week One under Clause Four with zero force-majeure waiver",
                    ],
                    "falsely_believes": [
                        "London's Edinburgh fundraising is sailing smoothly off Royal Court's 10-week sellout",
                    ],
                    "hides": [
                        "Deep private dread that her two biggest domestic bridge backers will pull out of Edinburgh if fees freeze Monday",
                    ],
                    "must_not_know": [
                        "That Alistair Finch already spooked two UK arts foundations out of £85,000 in Edinburgh pledges overnight",
                    ],
                    "nested_tom": [
                        "Martha believes Julian is underestimating how unforgiving personal illiquidity feels once a real pay freeze hits",
                    ],
                },
                "npc_naomi": {
                    "knows": [
                        "Martha just tried to float a solo-star Simone homecoming blitz right in front of her",
                        "Julian backed her above-the-title sovereignty cleanly without blinking",
                    ],
                    "falsely_believes": [
                        "Simone's agent might already be quietly pushing Martha to reclaim all eight weekly performances upon returning from Montreal",
                    ],
                    "hides": [
                        "Sharp sting that one 89.4% Easter week was enough to make a producer glance past her marquee name",
                    ],
                    "must_not_know": [
                        "That Simone has zero interest in overriding her permanent co-lead alternate contract",
                    ],
                    "nested_tom": [
                        "Naomi believes Martha respects her only as long as the box-office column stays north of ninety-two percent",
                    ],
                },
            },
            "cause_and_effect": "Three weeks after Beat 128's triumph, post-Easter Broadway softness pulls St. Mark to 89.4% -> Because of that, Greg logs Week One of Clause Four and Martha pushes for a waiver or solo-Simone blitz, sparking real friction with Naomi Delgado -> Irreversible consequence: Julian locks Clause Four intact and flies to London with Sunday's fee-freeze clock ticking.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_naomi",
                    "obvious_cliche_reaction": "Politely volunteers to step aside for Simone 'for the good of the company.'",
                    "original_chosen_reaction": "Calls Martha's solo-star pitch out cleanly on the spot by citing the permanent co-lead contract signed five weeks earlier.",
                    "new_light_reframe": "Establishes realistic adult sovereignty friction between two equally strong leads rather than saintly self-erasure.",
                    "voice_fingerprint_check": "Dry, grounded Chicago-veteran steel ('bury my billing under Simone's airport arrival').",
                },
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Turns back into a cartoon villain and cancels the Co-Op.",
                    "original_chosen_reaction": "Honors Greg's union ruling while delivering a biting, realistic warning about investor nerves and Edinburgh escrow.",
                    "new_light_reframe": "Shows a reformed yet pragmatic Broadway producer feeling the genuine terror of razor-thin margins.",
                    "voice_fingerprint_check": "Sharp financial-realist Manhattan cadence ('noble poverty looks terrific on an open ledger').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet financial tightness remembering his £35,000 remains locked in London recoupment until late May.",
                    "whole_life_pressure": "Overnight economy flight from JFK to Heathrow departs at 7:50 PM tonight.",
                    "sensory_perceptions": {
                        "sight": "Red ink circling 89.4% on Martha's white ledger sheet.",
                        "hearing": "Naomi's porcelain cup tapping crisp against the walnut saucer.",
                        "touch_and_kinesthetics": "Cool cloth cover of Simone's corner-signed stitched notebook under his palm.",
                        "smell": "Rain-damp wool and dark diner coffee.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Beat 126 signing Clause Four under Martha's warning that one soft week could test everyone's nerve."],
                    "emotions": {
                        "surface_emotion": "steady_unsentimental_resolve",
                        "hidden_underlying_emotion": "sharp_awareness_of_his_own_illiquid_bank_balance",
                    },
                    "needs": ["Keep Clause Four and Naomi's billing intact before facing London's Edinburgh partners"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Instant Chicago-storefront guard against being treated like a temporary understudy the moment numbers dip.",
                    "whole_life_pressure": "Her brother is visiting from Chicago Friday night expecting to see her above the title.",
                    "sensory_perceptions": {
                        "sight": "Martha's manicured fingernail tapping 89.4%.",
                        "hearing": "Rain drumming hard against Forty-Fourth Street panes.",
                        "touch_and_kinesthetics": "Warm ceramic mug handle cooling under her thumb.",
                        "smell": "Fresh-printed box-office toner.",
                        "taste": "Black tea with lemon.",
                    },
                    "triggered_memories": ["Beat 120 signing her permanent co-lead contract on Claire's lectern."],
                    "emotions": {
                        "surface_emotion": "crisp_unyielding_dignity",
                        "hidden_underlying_emotion": "wary_anticipation_of_simone_returning_in_two_weeks",
                    },
                    "needs": ["Hear Julian and Greg confirm her billing cannot be sacrificed to investor panic"],
                    "intentions": "Hold her ground cleanly and prep for Tuesday night's show with Rafael.",
                    "internal_monologue": "Five weeks ago Martha called me permanent above-the-title billing. One soggy Easter week hits and her first instinct is a solo Simone homecoming banner. Good on Julian for shutting it down, because I am not stepping back into a white insert slip for anybody.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Decades of Broadway survival wiring screaming that 88.9% midweek advance is how independent shows quietly die.",
                    "whole_life_pressure": "Bridge investor Ronald Weiss left two clipped voicemails demanding quarterly cash-flow projections by Friday.",
                    "sensory_perceptions": {
                        "sight": "Greg Okafor underlining 89.4% in calm black ink.",
                        "hearing": "Midtown bus brakes hissing outside.",
                        "touch_and_kinesthetics": "Stiff leather folio edge digging into her wrist.",
                        "smell": "Wet pavement and espresso.",
                        "taste": "Dry antacid mint.",
                    },
                    "triggered_memories": ["Beat 125 reading Arthur Lindholm's parting cable warning independent houses lack scale."],
                    "emotions": {
                        "surface_emotion": "brisk_cornered_impatience",
                        "hidden_underlying_emotion": "real_fear_of_failing_tessa_on_edinburgh_escrow",
                    },
                    "needs": ["Keep bridge investors calm without breaking the Co-Op Charter she co-wrote"],
                    "intentions": "Accept Greg's ruling and push Julian to come back from London with concrete Edinburgh funding.",
                    "internal_monologue": "I wrote Clause Four myself so I cannot cheat it on week one. Fine. Let Julian sit in London Wednesday and see how fast those Edinburgh checks dry up when Broadway blinks under ninety.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Cool satisfaction watching his quiet Mayfair sponsorship exclusives tighten before Royal Court even realizes.",
                    "whole_life_pressure": "Hargrave estate autumn press launch books Savoy ballroom next month.",
                    "sensory_perceptions": {
                        "sight": "Signed Caledonian Arts Trust patronage exclusivity letter resting beside his silver letter opener.",
                        "hearing": "Quiet Mayfair clock ticking.",
                        "touch_and_kinesthetics": "Heavy cream bond paper crisp between two fingers.",
                        "smell": "Earl Grey and cedar desk polish.",
                        "taste": "Bergamot tea.",
                    },
                    "triggered_memories": ["Beat 125 watching The Harbour Lease lose 20% secondary bookings after Winter Quarters opened."],
                    "emotions": {
                        "surface_emotion": "unhurried_mayfair_poise",
                        "hidden_underlying_emotion": "cold_determination_to_starve_june_15_before_edinburgh_locks",
                    },
                    "needs": ["Lock Caledonian Arts Trust into his October Hargrave exclusivity before Tessa calls them"],
                    "intentions": "Send his sponsorship confirmation to Edinburgh's patronage committee chair before Wednesday.",
                    "internal_monologue": "Eighty-five thousand pounds of Scottish patronage locked quietly behind October's Hargrave gala. Let Tessa Byrne explain to Moira MacLeod how an open-ledger Co-Op bridges June fifteenth without commercial sponsors.",
                    "offscreen_activity": "Finalizes October Hargrave estate patronage exclusivity clauses with two UK foundations, pulling £85,000 out of Royal Court's projected Edinburgh touring pool.",
                },
            ],
        },
        "screenplay_beat": {"script": script129},
        "player_handoff": {
            "active_dilemma": "St. Mark logged Week One below 90.0% (89.4%) under Clause Four with Naomi's billing friction alive and Julian flying to London tonight.",
            "prompt": "Arrive in Royal Court's boardroom Wednesday afternoon to face Tessa, Sir Malcolm, Daniel, National Theatre producer Harriet Benton, and Edinburgh programmer Moira MacLeod.",
        },
    }

    # =========================================================================
    # BEAT 130: Wed Apr 7, 2027 - 13:15:00Z (+1d 22h 45m from Beat 129)
    # Royal Court Boardroom, London (2:15 PM BST).
    # Introduces fresh adult figures: HARRIET BENTON (42, National Theatre
    # Repertoire Producer) and MOIRA MACLEOD (48, Edinburgh International
    # Festival Head of Drama on video).
    # Crisis: Two UK foundations withdrew £85K overnight under Alistair Finch's
    # October Hargrave exclusivity; Harriet warns NT's £60K co-commission freezes
    # if St. Mark triggers Clause Four Sunday!
    # =========================================================================
    p130 = (
        "Two days later on Wednesday afternoon, April 7, at 2:15 PM BST inside Royal Court's sunlit upstairs boardroom "
        "in Sloane Square, sitting beside Tessa Byrne, Daniel, and Sir Malcolm Aldridge opposite National Theatre "
        "repertoire producer Harriet Benton while Edinburgh International Festival drama head Moira MacLeod joins live "
        "on screen from Scotland, I listen without flinching as Tessa confirms two UK arts foundations just pulled "
        "eighty-five thousand pounds of expected Edinburgh grants overnight under Alistair Finch's October Hargrave "
        "exclusivity clauses and Harriet warns that the National Theatre's sixty-thousand-pound technical co-commission "
        "will freeze if Broadway triggers Clause Four this Sunday. Tapping our stripped bare-boards budget flat on the "
        "oak table, I meet both institutional gatekeepers dead level without overselling a single pound: "
        '"Thank you for putting the exact red numbers on the oak, Harriet and Moira. Yes, St. Mark logged '
        "eighty-nine-point-four percent in Easter week, and if Sunday misses ninety percent my fees and Martha's "
        "freeze to zero under Clause Four while cast payroll runs untouched; that proves our governance works under "
        "stress. As for Alistair Finch locking eighty-five thousand pounds of Scottish patronage behind October's "
        "Hargrave gala, tell us straight, Moira: does the Royal Lyceum August slot hold through June fifteenth, and "
        'Harriet, what concrete proof keeps your sixty thousand locked?"'
    )
    script130 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - BOARDROOM - AFTERNOON",
        "",
        "2:15 PM BST. Pale April sun crosses dark oak. HARRIET BENTON (42, crisp South Bank blazer, silver spectacles) sits opposite Julian, Tessa, Daniel, and Sir Malcolm while MOIRA MACLEOD (48, sharp Scottish festival programmer) joins live on screen from Edinburgh.",
        "",
        "TESSA",
        f"""Two UK foundations, including the Caledonian Arts Trust, withdrew eighty-five thousand pounds in projected Edinburgh touring pledges at nine this morning. Both letters cite 'autumn commercial exclusivity commitments' tied directly to Alistair Finch's October Hargrave West End gala. {sc("W", "grp_production_equity", "grp_production_equity", 75, {"resources": "85k_uk_patron_pledges_withdrawn_via_finch_hargrave_exclusivity_leaving_june_15_240k_gap_acute"}, "Alistair Finch's Hargrave gala exclusivity pulled £85,000 out of the Co-Op's projected Edinburgh grants")}""",
        "",
        "Harriet Benton folds her hands neatly atop a National Theatre touring dossier, cool and unsentimental.",
        "",
        "HARRIET",
        f"""And our South Bank finance board read St. Mark's eighty-nine-point-four percent gross before lunch, Julian. I fought hard for this twin-bill after watching Winter Quarters on Opening Night. Yet if Broadway triggers your own Clause Four fee freeze this Sunday while eighty-five thousand pounds vanish in London, my directors will suspend the National Theatre's sixty-thousand-pound technical co-commission until you prove both houses stay upright. {sc("M", "person_or_agent", "npc_harriet", 50, {"age": 42, "role": "national_theatre_repertoire_producer", "location": "royal_court_boardroom", "emotional": "admiring_pragmatism -> guarded_institutional_scrutiny", "knowledge_gained": "Learned UK foundations pulled £85K via Finch's Hargrave exclusivity right as St. Mark faces Clause Four"}, "Harriet Benton conditioned NT's £60K co-commission on surviving Clause Four and proving modular solvency")}""",
        "",
        "JULIAN",
        "Thank you for putting the exact red numbers on the oak, Harriet and Moira. Yes, St. Mark logged eighty-nine-point-four percent in Easter week, and if Sunday misses ninety percent my fees and Martha's freeze to zero under Clause Four while cast payroll runs untouched; that proves our governance works under stress. As for Alistair Finch locking eighty-five thousand pounds of Scottish patronage behind October's Hargrave gala, tell us straight, Moira: does the Royal Lyceum August slot hold through June fifteenth, and Harriet, what concrete proof keeps your sixty thousand locked?",
        "",
        "On screen, Moira MacLeod leans forward with dry Scottish bluntness, clicking a pen against her desk.",
        "",
        "MOIRA (ON SCREEN)",
        f"""Do not romanticize Edinburgh, Julian. I loved what Hannah and Callum did on bare boards, which is why I held the Royal Lyceum prime evening slot for your twin-bill through June fifteenth. Clear two hundred forty thousand pounds conflict-free by that deadline and the Lyceum stays yours. Yet fair warning: my corporate patronage chair dined with Alistair Finch last week, and if your Co-Op looks shaky in April, my board will ask why we are turning away a fully funded Hargrave preview. {sc("M", "person_or_agent", "npc_moira", 50, {"age": 48, "role": "edinburgh_festival_head_of_drama", "location": "edinburgh_festival_office", "emotional": "dry_candid_realism -> alert_patronage_pressure", "knowledge_gained": "Warned Julian and Tessa that Finch dined with EIF's patronage chair targeting the Royal Lyceum slot"}, "Moira MacLeod confirmed the Royal Lyceum slot holds through June 15 but warned Finch is circling her patronage chair")}""",
        "",
        "DANIEL",
        "And on the technical side, Harriet, Tessa cut thirteen thousand pounds off Winter Quarters in January and proved bare timber beats velvet. Give me ten days and I will put one single modular rotating timber deck on your desk serving both plays for half a West End freight bill.",
        "",
        "HARRIET",
        "Bring me that modular deck blueprint AND a signed five-actor deputy schedule showing Simone, Naomi, Rafael, Hannah, and Callum actually agree on who runs the room. Keep both houses breathing past Sunday, Julian.",
        "",
        "SIR MALCOLM",
        "And remind Mr. Finch that Royal Court is still sold one hundred percent solid through May fifteenth. We are not buried yet.",
    ])

    beat130 = {
        "turn_metadata": {
            "beat_id": 130,
            "scene_title": "Harriet Benton and the Missing Sponsors",
            "location_id": "royal_court_boardroom",
            "in_world_timestamp": "2027-04-07T13:15:00Z",
            "in_world_day_label": "Wednesday, Apr 7, 2027 | 2:15 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "1 day 22 hours 45 minutes",
            "calendar_check": "Advances monotonically +1d 22h 45m from Beat 129 (Mon Apr 5 14:30:00Z -> Wed Apr 7 13:15:00Z; 2:15 PM BST London).",
            "why_cut_here": "Introduces Harriet Benton (National Theatre) and Moira MacLeod (Edinburgh International Festival) while revealing Alistair Finch's concrete £85,000 Hargrave sponsor squeeze and threat to the Royal Lyceum August slot.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Tessa want Harriet's £60K NT co-commission and Moira's Royal Lyceum August slot locked; Harriet and Moira demand verifiable solvency and five-actor deputy proof.",
                    "what_if_they_fail": "Losing £85K in sponsors plus £60K NT co-commission makes June 15's £240,000 gate mathematically impossible and hands the Lyceum slot to Finch.",
                    "why_now": "Nine AM foundation withdrawals just struck hours before Harriet's South Bank touring board review.",
                },
                "value_charge_flip": "edinburgh_momentum: secured_invitation -> under_85k_sponsor_siege_and_nt_scrutiny",
                "active_opposition_and_clock": "Alistair Finch's Hargrave patronage exclusives; EIF patronage chair pressure; Sunday St. Mark Clause Four close; June 15 £240K gate.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Winning five-star reviews in March did not build institutional capital; Alistair Finch's commercial exclusivity clauses just pulled £85,000 off the table in one morning. SHOULD: The Co-Op must prove bare-boards modular ingenuity and real five-actor governance can outlast commercial lockouts.",
            "pressure_and_dilemma": "Even if Royal Court stays 100% sold out through May 15, St. Mark's Clause Four risk now directly threatens National Theatre's £60K and Edinburgh's Lyceum slot.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian is in London while Simone films her final week in Montreal; no offstage breach.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Harriet Benton flags that St. Mark's Clause Four freeze threat is already making National Theatre's finance board nervous.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Finch's £85K sponsor pullout collides directly with the June 15 £240K self-financed gate and Royal Lyceum slot.",
                },
            ],
            "who_knows_what": {
                "npc_harriet": {
                    "knows": [
                        "Two UK foundations pulled £85,000 via Finch's Hargrave exclusivity",
                        "St. Mark is one soft week from Clause Four freezing Julian's and Martha's fees",
                        "Daniel promised a modular bare-timber twin-bill deck blueprint within ten days",
                    ],
                    "falsely_believes": [
                        "All five leads in New York and London already agree smoothly on rotating rehearsal leadership",
                    ],
                    "hides": [
                        "Genuine artistic hunger to get this twin-bill onto the Lyceum stage if the numbers survive her finance board",
                    ],
                    "must_not_know": [
                        "How sharply Naomi Delgado just bristled in New York over Simone's homecoming billing",
                    ],
                    "nested_tom": [
                        "Harriet believes Julian is far more grounded than his old Donmar reputation suggested, yet doubts whether five strong actors will avoid ego clashes without a written deputy pact",
                    ],
                },
                "npc_moira": {
                    "knows": [
                        "Alistair Finch dined with Edinburgh's corporate patronage chair last week floating a Hargrave preview",
                        "Royal Court remains 100% sold out through May 15",
                    ],
                    "falsely_believes": [
                        "The Hargrave Literary Estate fully approved Finch's aggressive Scottish sponsor exclusions",
                    ],
                    "hides": [
                        "Deep personal distaste for West End commercial producers trying to bully Festival programming through donors",
                    ],
                    "must_not_know": [
                        "That Hargrave executor Kenneth Hargrave has no idea Finch put Edinburgh non-competition language under his uncle's name",
                    ],
                    "nested_tom": [
                        "Moira believes Tessa and Julian have roughly three weeks before her patronage chair forces an interim solvency review",
                    ],
                },
            },
            "cause_and_effect": "Following Beat 129's 89.4% Broadway dip, Julian meets Harriet Benton and Moira MacLeod in London -> Because of that, Finch's £85,000 Hargrave sponsor squeeze and NT's £60K technical condition come straight into daylight -> Irreversible consequence: The Co-Op must deliver a modular bare-boards blueprint, a five-actor deputy pact, and an answer to Finch's Hargrave patronage wall.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_harriet",
                    "obvious_cliche_reaction": "Either fawns over Julian's artistic vision or acts like a snooty villainous bureaucrat.",
                    "original_chosen_reaction": "Speaks as a sharp, supportive institutional producer bound by real South Bank board math, naming exact concrete deliverables.",
                    "new_light_reframe": "Grounds Season 3 in authentic UK subsidized-theater governance rather than melodrama.",
                    "voice_fingerprint_check": "Crisp South Bank institutional prose ('suspend the sixty-thousand-pound technical co-commission until you prove both houses can stay upright').",
                },
                {
                    "character_id": "npc_moira",
                    "obvious_cliche_reaction": "Promises to protect Royal Court forever out of artistic solidarity.",
                    "original_chosen_reaction": "Refuses romanticism, confirms June 15 stands, and bluntly warns that Finch is already dining with her patronage chair.",
                    "new_light_reframe": "Makes Edinburgh's Royal Lyceum venue feel real, contested, and earned.",
                    "voice_fingerprint_check": "Unsentimental Scottish festival realist cadence ('Do not romanticize Edinburgh, Julian').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Jet-lagged clarity sharpening into disciplined institutional realism rather than old strategist panic.",
                    "whole_life_pressure": "St. Mark's Wednesday matinee numbers arrive tonight while his Chelsea budget room costs £95 a night out of dwindling reserves.",
                    "sensory_perceptions": {
                        "sight": "Harriet Benton's neatly tabbed South Bank folder beside Sir Malcolm's spectacles.",
                        "hearing": "Moira MacLeod's brisk Scottish voice over the boardroom speaker.",
                        "touch_and_kinesthetics": "Warm oak table edge under his forearms.",
                        "smell": "Floor wax and Chelsea spring air through the cracked sash.",
                        "taste": "Strong British builder's tea.",
                    },
                    "triggered_memories": ["Beat 114 cutting £13,000 off the set to save Winter Quarters—now seeing that exact austerity become their Edinburgh blueprint."],
                    "emotions": {
                        "surface_emotion": "calm_forensic_focus",
                        "hidden_underlying_emotion": "keen_concern_about_martha_and_naomi_holding_sunday",
                    },
                    "needs": ["Keep NT and EIF anchored while countering Finch's Hargrave exclusivity cleanly"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_harriet",
                    "entity_type": "human",
                    "unconscious_effects": "Respects Daniel's bare-boards audacity yet refuses to put her career on the line for an unverified budget.",
                    "whole_life_pressure": "National Theatre autumn season press release locks in three weeks.",
                    "sensory_perceptions": {
                        "sight": "Daniel sketching quick stage dimensions on the back of a Royal Court envelope.",
                        "hearing": "Sloane Square traffic murmuring two floors down.",
                        "touch_and_kinesthetics": "Cool silver frame of her glasses resting on her palm.",
                        "smell": "Fresh tea and old binder paper.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Sitting two rows behind Robert Gallagher on March 5 watching four hundred people freeze in silence."],
                    "emotions": {
                        "surface_emotion": "cool_demanding_professionalism",
                        "hidden_underlying_emotion": "genuine_hope_that_julian_and_daniel_pull_this_off",
                    },
                    "needs": ["Concrete modular deck numbers and a signed five-actor deputy agreement before her board meets"],
                    "intentions": "Set clear milestones and inspect the Chelsea stage herself once Daniel drafts the deck.",
                    "internal_monologue": "Eighty-five grand pulled in a single morning is Alistair Finch's cleanest signature yet. If Daniel can actually mount both plays on one stripped rotating deck and those five leads sign a real deputy pact, I can defend sixty thousand at South Bank.",
                },
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Simmering anger at Caledonian Arts Trust bowing to Finch's Mayfair dinner pressure.",
                    "whole_life_pressure": "Royal Court's summer downstairs slot still needs an interim tenant while the company goes to Scotland.",
                    "sensory_perceptions": {
                        "sight": "Two polite withdrawal emails printed side by side before her.",
                        "hearing": "Moira warning bluntly about EIF's patronage chair.",
                        "touch_and_kinesthetics": "Thumb rubbing the corner of her leather diary.",
                        "smell": "Earl Grey steam.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Beat 119 reading Finch's cream card announcing the Hargrave literary estate acquisition."],
                    "emotions": {
                        "surface_emotion": "crisp_defiant_poise",
                        "hidden_underlying_emotion": "urgency_to_crack_finch_patronage_wall",
                    },
                    "needs": ["Keep Moira MacLeod's Lyceum slot alive while finding who inside the Hargrave camp actually signed off on sponsor boycotts"],
                    "intentions": "Audit every remaining UK trust before Finch calls them first.",
                    "internal_monologue": "Alistair is using Martin Hargrave's literary estate like a private moat around Edinburgh. Funny thing is, I met Kenneth Hargrave at a symposium two years ago; he never struck me as a man who enjoys bullying small theatres.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_kenneth",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet literary curiosity about the bare-boards play that stole London's spring reviews right under Alistair Finch's nose.",
                    "whole_life_pressure": "Finalizing his late uncle Martin Hargrave's annotated play collection before autumn proofs.",
                    "sensory_perceptions": {
                        "sight": "A single returned Row Four ticket for Friday night's Winter Quarters on his desk.",
                        "hearing": "Quiet Hampstead garden wind.",
                        "touch_and_kinesthetics": "Worn fountain pen rolling between his knuckles.",
                        "smell": "Old clothbound books.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Reading Robert Gallagher's March 6 review praising bare timber over Finch's velvet curtains."],
                    "emotions": {
                        "surface_emotion": "mild_scholarly_curiosity",
                        "hidden_underlying_emotion": "faint_unease_about_alistair_finch_corporate_gala_pitch",
                    },
                    "needs": ["See Winter Quarters quietly in person Friday night without telling Alistair Finch"],
                    "intentions": "Buy his own Row Four return at Royal Court Friday evening and judge the room with his own eyes.",
                    "internal_monologue": "Alistair assured me Royal Court was a passing fringe fad. If Robert Gallagher called four seconds of silence on raw boards the finest staging in a decade, I would rather pay thirty-five pounds and see for myself before our October proofs lock.",
                    "offscreen_activity": "Quietly buys a single returned Row Four seat for Friday night's performance of Winter Quarters at Royal Court without notifying Alistair Finch.",
                },
            ],
        },
        "screenplay_beat": {"script": script130},
        "player_handoff": {
            "active_dilemma": "Finch's Hargrave exclusives just pulled £85,000 out of Edinburgh's pool while Harriet Benton wants modular deck proof and a five-actor deputy pact before Sunday's Clause Four reckoning.",
            "prompt": "Step onto Royal Court's quiet stage after Friday night's sold-out performance when Hannah Doyle spots an unexpected visitor sitting alone in Row Four.",
        },
    }

    # =========================================================================
    # BEAT 131: Fri Apr 9, 2027 - 21:40:00Z (+2d 8h 25m from Beat 130)
    # Royal Court Downstairs Stage, London (10:40 PM BST).
    # Introduces fresh adult figure #3: KENNETH HARGRAVE (57, Executor of the
    # Hargrave Literary Estate). He bought a returned Row Four seat quietly!
    # Julian refuses to flatter or pitch him; Hannah Doyle speaks peer-to-peer
    # beside Callum's sideways chair, revealing in plain daylight that Finch is
    # using the Hargrave name to lock Caledonian Trust out of Edinburgh!
    # =========================================================================
    p131 = (
        "Two nights later on Friday, April 9, at 10:40 PM BST, twenty minutes after Winter Quarters closes another "
        "sold-out Chelsea house to four hundred people on their feet, I step onto Royal Court's quiet raw wooden "
        "boards beside Hannah Doyle, Callum Reid, and Tessa Byrne beneath the single warm work-lamp right as a "
        "soft-spoken man in a tweed jacket lingers alone beside Row Four Seat One holding a folded Playbill. When "
        "Tessa recognizes him immediately as fifty-seven-year-old Kenneth Hargrave, executor of the Hargrave Literary "
        "Estate whom Alistair Finch signed for October's West End gala, I resist every impulse to pitch him or play "
        "host, keep my hands in my pockets, and speak to him plain across the empty front rows: "
        '"Good evening, Mr. Hargrave. No sales pitch from me; you paid for your own seat in Row Four and you owe '
        "nobody in this room a polite review. Hannah and Callum built that sideways-chair silence on raw timber "
        "because Tessa had to cut thirteen thousand pounds of scenery in January to keep this stage independent. "
        "Since you are standing in Sloane Square by choice tonight, I will ask you only one straight question before "
        "we lock the doors: when Alistair Finch signed your uncle's literary estate for October, did you personally "
        'authorize him to use the Hargrave name to bar UK arts trusts from backing our August Edinburgh twin-bill?"'
    )
    script131 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS STAGE - NIGHT",
        "",
        "10:40 PM BST. Empty stalls fade past one warm work-lamp over bare boards and Callum's angled wooden chair. KENNETH HARGRAVE (57, worn tweed jacket, quiet academic bearing) pauses by Row Four Seat One as Tessa, Hannah, Callum, and Julian stand on the apron.",
        "",
        "TESSA",
        "Kenneth Hargrave? We met at the British Library playwrights panel two winters back. I did not realize Alistair's October partners bought thirty-five-pound returns on Sloane Square.",
        "",
        "KENNETH",
        f"""Alistair does not know I came tonight, Tessa, and I prefer buying my own ticket when Robert Gallagher writes a notice like that. Forgive me for lingering; watching two actors hold four hundred people completely motionless with one plain wooden chair reminded me why my uncle hated gilt-framed revivals. {sc("M", "person_or_agent", "npc_kenneth", 50, {"age": 57, "role": "hargrave_literary_estate_executor", "location": "royal_court_downstairs", "emotional": "quiet_scholarly_curiosity -> startled_genuine_admiration", "knowledge_gained": "Witnessed Winter Quarters' bare-boards sideways-chair staging firsthand from Row Four"}, "Kenneth Hargrave attended Winter Quarters incognito and was deeply struck by its austere craft")}""",
        "",
        "JULIAN",
        "Good evening, Mr. Hargrave. No sales pitch from me; you paid for your own seat in Row Four and you owe nobody in this room a polite review. Hannah and Callum built that sideways-chair silence on raw timber because Tessa had to cut thirteen thousand pounds of scenery in January to keep this stage independent. Since you are standing in Sloane Square by choice tonight, I will ask you only one straight question before we lock the doors: when Alistair Finch signed your uncle's literary estate for October, did you personally authorize him to use the Hargrave name to bar UK arts trusts from backing our August Edinburgh twin-bill?",
        "",
        "Kenneth lowers his folded Playbill slowly, his mild academic expression tightening into crisp, sharp focus.",
        "",
        "KENNETH",
        f"""Bar UK arts trusts from Edinburgh? What on earth are you talking about, Mr. Kaczmarek? I signed a standard autumn West End commercial license with Alistair Finch covering October through January, plus a quiet donor gala in London. My uncle started his career on bare boards in Scotland in nineteen seventy-two; I would never authorize an exclusion clause against an Edinburgh repertory run. {sc("M", "person_or_agent", "npc_kenneth", 75, {"emotional": "startled_genuine_admiration -> crisp_unsettled_vigilance", "cognitive_beliefs": "False belief shattered: learned Finch may be using Hargrave estate exclusivity to block UK trusts from funding Edinburgh", "knowledge_gained": "Learned two UK trusts including Caledonian Arts Trust cited Hargrave October exclusivity to withdraw £85K from Edinburgh"}, "Julian's blunt question alerted Kenneth Hargrave to Finch's unauthorized sponsor-exclusion tactics")}""",
        "",
        "HANNAH",
        "Then check your own patronage schedule Monday morning, Kenneth, because Caledonian Arts Trust pulled eighty-five thousand pounds off Tessa's desk Wednesday citing Hargrave gala exclusivity. And do not take Julian's word or mine; ask your own solicitor to pull the donor addendum.",
        "",
        "CALLUM",
        "Also tell Alistair Finch our bare chair is still cheaper than velvet drapes, and it travels nicely on a train north.",
        "",
        "Kenneth slips his folded Playbill neatly inside his tweed breast pocket, polite yet noticeably cooler toward Mayfair.",
        "",
        "KENNETH",
        "I am bound by an executed October contract, Miss Doyle, so do not imagine I can tear up West End agreements over one evening. Still, nobody puts my uncle's signature on a boycott without my ink. Give me a week to inspect Finch's patronage paperwork, Tessa. Goodnight to all four of you.",
    ])

    beat131 = {
        "turn_metadata": {
            "beat_id": 131,
            "scene_title": "The Hargrave Executor in Row Four",
            "location_id": "royal_court_downstairs",
            "in_world_timestamp": "2027-04-09T21:40:00Z",
            "in_world_day_label": "Friday, Apr 9, 2027 | 10:40 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "2 days 8 hours 25 minutes",
            "calendar_check": "Advances monotonically +2d 8h 25m from Beat 130 (Wed Apr 7 13:15:00Z -> Fri Apr 9 21:40:00Z; 10:40 PM BST London).",
            "why_cut_here": "Introduces Kenneth Hargrave organically via his own curiosity over bare-boards craft, cracking Alistair Finch's patronage wall with grounded realism (Kenneth refuses to tear up October, yet will audit Finch's donor addendum).",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants straight truth from Kenneth Hargrave about whether the estate authorized Finch's Edinburgh sponsor lockout; Kenneth wants to protect his uncle's legacy without breaching his own October deal.",
                    "what_if_they_fail": "If Finch's patronage exclusivity goes unchallenged, UK trusts stay frozen through June 15.",
                    "why_now": "Kenneth just experienced Callum's sideways chair and Hannah's bare-timber stillness firsthand in Row Four.",
                },
                "value_charge_flip": "finch_hargrave_monolith: airtight_patronage_wall -> first_hairline_crack_inside_estate",
                "active_opposition_and_clock": "Sunday St. Mark Clause Four close (48h away); Finch's October contract still legally binds Kenneth.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Alistair Finch leveraged the prestigious Hargrave name to intimidate UK trusts without the executor's knowledge. SHOULD: Expose the discrepancy with unadorned facts rather than flattering a literary heir into an unrealistic betrayal.",
            "pressure_and_dilemma": "Kenneth cannot break his signed October West End contract with Finch, yet he refuses to let Martin Hargrave's name front an anti-Edinburgh boycott.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian flies back to New York Sunday morning ahead of Week 21 close; Simone wraps Montreal in eight days.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Royal Court holds 100% sellout while St. Mark approaches Sunday's Clause Four verdict.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Bare-boards craft wins Kenneth Hargrave's genuine respect and triggers an internal check on Finch's Caledonian Trust lockout.",
                },
            ],
            "who_knows_what": {
                "npc_kenneth": {
                    "knows": [
                        "Winter Quarters on raw boards achieved rare theatrical stillness with zero velvet scenery",
                        "Caledonian Arts Trust cited Hargrave October exclusivity to withdraw £85,000 from Royal Court's Edinburgh twin-bill",
                    ],
                    "falsely_believes": [
                        "Finch's donor exclusivity might just be an overzealous Mayfair solicitor's boilerplate rather than a targeted Edinburgh ambush",
                    ],
                    "hides": [
                        "Growing private regret that he signed October to Alistair Finch before ever seeing Tessa Byrne's company work",
                    ],
                    "must_not_know": [
                        "That Finch is also quietly pitching Edinburgh's patronage chair to steal Royal Court's August Royal Lyceum slot",
                    ],
                    "nested_tom": [
                        "Kenneth believes Hannah Doyle and Julian spoke plainly without trying to manipulate him, which makes him far more inclined to check Finch's files",
                    ],
                },
                "npc_hannah": {
                    "knows": [
                        "Kenneth Hargrave paid for his own Row Four return and had zero idea Finch used his uncle's name against Edinburgh trusts",
                    ],
                    "falsely_believes": [
                        "St. Mark will clear ninety percent cleanly Sunday so Clause Four stays un-triggered",
                    ],
                    "hides": [
                        "Quiet pleasure watching Callum's sideways chair rattle Alistair Finch's own autumn flagship executor",
                    ],
                    "must_not_know": [
                        "That St. Mark's Saturday gross is already slipping toward 89.1%",
                    ],
                    "nested_tom": [
                        "Hannah believes Kenneth Hargrave is a principled former solicitor who will pull Finch's addendum first thing Monday",
                    ],
                },
            },
            "cause_and_effect": "Following Beat 130's £85K Caledonian Trust withdrawal, Kenneth Hargrave attends Winter Quarters incognito -> Because of that, Julian and Hannah confront him plainly with zero spin -> Irreversible consequence: Kenneth commits to auditing Finch's Hargrave patronage addenda next week, opening a real institutional crack.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_kenneth",
                    "obvious_cliche_reaction": "Immediately cancels Alistair Finch's West End contract on the spot and hands the Hargrave estate to Julian.",
                    "original_chosen_reaction": "States plainly he is bound by his executed October contract and will not breach it—yet refuses to let anyone affix his uncle's name to an Edinburgh boycott without inspecting the paperwork.",
                    "new_light_reframe": "Preserves grounded legal realism while turning Kenneth into a credible, restrained adult stakeholder.",
                    "voice_fingerprint_check": "Measured former-solicitor literary executor tone ('nobody puts my uncle's signature on a boycott without my ink').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Effortless restraint resisting his old habit of charming an influential stranger.",
                    "whole_life_pressure": "Morning phone alert from Claire showed Thursday Broadway attendance stuck at 88.8%.",
                    "sensory_perceptions": {
                        "sight": "Kenneth Hargrave's folded Playbill tucked neatly inside worn tweed.",
                        "hearing": "Distant London Underground rumble beneath Sloane Square.",
                        "touch_and_kinesthetics": "Raw Chelsea timber solid beneath his boots.",
                        "smell": "Dusty stage wood and evening drizzle.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 114 watching Tessa slash £13,000 of period scenery—never guessing that exact austerity would win over Martin Hargrave's nephew."],
                    "emotions": {
                        "surface_emotion": "dry_unhurried_candor",
                        "hidden_underlying_emotion": "quiet_gratitude_that_pure_craft_speaks_for_itself",
                    },
                    "needs": ["Let Kenneth verify Finch's paperwork on his own terms and fly back to New York for Sunday's Clause Four close"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_kenneth",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce protective loyalty to his late uncle's anti-establishment Scottish roots.",
                    "whole_life_pressure": "His solicitor at Lincoln's Inn is on holiday until Tuesday morning.",
                    "sensory_perceptions": {
                        "sight": "One plain wooden chair angled sideways under an unadorned overhead bulb.",
                        "hearing": "Hannah Doyle's crisp, unsentimental voice across the empty front rows.",
                        "touch_and_kinesthetics": "Creased Playbill edge warm in his fingers.",
                        "smell": "Old cedar boards and rain.",
                        "taste": "Dry red wine from interval.",
                    },
                    "triggered_memories": ["Watching his uncle Martin argue with West End impresarios in nineteen-eighty over padded sets."],
                    "emotions": {
                        "surface_emotion": "courteous_measured_restraint",
                        "hidden_underlying_emotion": "quiet_offense_at_alistair_finch_overreach",
                    },
                    "needs": ["Obtain Finch's exact Caledonian Arts Trust sponsorship addendum from his solicitor"],
                    "intentions": "Leave cleanly without making rash promises and inspect Finch's donor clauses Monday.",
                    "internal_monologue": "My uncle built his career on bare timber in Edinburgh, not locking out regional arts trusts so a Mayfair producer can sell corporate tables. Alistair has some careful explaining to do on Monday.",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Easy, grounded pride sharing the stage with Callum and Julian peer to peer.",
                    "whole_life_pressure": "Two shows tomorrow on a slightly sore left ankle.",
                    "sensory_perceptions": {
                        "sight": "Julian keeping his hands comfortably in his coat pockets without pitching once.",
                        "hearing": "Callum tossing a dry Scottish jab from beside the probate table.",
                        "touch_and_kinesthetics": "Warm wool scarf loose around her collarbone.",
                        "smell": "Stage dust and mint.",
                        "taste": "Honey lozenge.",
                    },
                    "triggered_memories": ["Beat 124 signing the corner of Julian's stitched notebook on these exact boards."],
                    "emotions": {
                        "surface_emotion": "dry_amused_poise",
                        "hidden_underlying_emotion": "fierce_determination_to_make_edinburgh_happen",
                    },
                    "needs": ["Give Kenneth the clean facts and get home before midnight"],
                    "intentions": "Let Kenneth walk out on his own judgment without pushing.",
                    "internal_monologue": "Julian did not try to charm him once. Just laid the raw fact on the floor and stepped back. Watch Kenneth Hargrave pull that Caledonian file Monday.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Tight-wired exhaustion watching Friday evening Broadway receipts stall at 89.2%.",
                    "whole_life_pressure": "Bridge investor Ronald Weiss demanded an email update Sunday at 5:30 PM sharp.",
                    "sensory_perceptions": {
                        "sight": "St. Mark's live box-office screen glowing 89.2% in her dim office.",
                        "hearing": "Act Two applause filtering muffled through brick.",
                        "touch_and_kinesthetics": "Cold fountain pen rolled tightly across her desk blotter.",
                        "smell": "Cold coffee and ledger paper.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Beat 94 watching Julian put his Q1 royalties on the walnut table."],
                    "emotions": {
                        "surface_emotion": "grim_accounting_focus",
                        "hidden_underlying_emotion": "dread_that_sunday_triggers_clause_four_live",
                    },
                    "needs": ["Find two hundred paying weekend patrons without breaking her zero-discount vow"],
                    "intentions": "Wait for Sunday matinee final count with Greg Okafor and Julian.",
                    "internal_monologue": "Eighty-nine-point-two Friday night. Unless Saturday and Sunday pull a miracle out of April rain, Clause Four hits both our bank accounts at five-twenty Sunday afternoon.",
                    "offscreen_activity": "Audits Friday evening Broadway box office at 89.2% and prepares the formal Clause Four compliance tally for Sunday's dual-city meeting.",
                },
            ],
        },
        "screenplay_beat": {"script": script131},
        "player_handoff": {
            "active_dilemma": "Kenneth Hargrave just left Sloane Square ready to audit Alistair Finch's donor paperwork—now Julian flies back to Manhattan straight into Sunday's live Clause Four box-office verdict.",
            "prompt": "Step into St. Mark's mezzanine Sunday at 5:20 PM EDT as Week 21 closes at 89.1% and Clause Four fires for the first time.",
        },
    }

    # =========================================================================
    # BEAT 132: Sun Apr 11, 2027 - 21:20:00Z (+1d 23h 40m from Beat 131)
    # St. Mark Mezzanine Lounge, NYC (5:20 PM EDT / 10:20 PM BST London video).
    # CLAUSE FOUR FIRES LIVE! Week 21 closes at 89.1% (two straight weeks under
    # 90.0%). Greg Okafor & Gareth Price formally suspend 100% of Martha's and
    # Julian's front-end fees while cast payroll runs untouched!
    # Genuine ugly friction: Martha snaps bitterly at Daniel and Julian over
    # paying real bills on noble ideals; Simone texts Montreal wraps Friday.
    # =========================================================================
    p132 = (
        "Forty-eight hours later on Sunday evening, April 11, at 5:20 PM EDT back in St. Mark's mezzanine lounge "
        "minutes after Sunday matinee bows, with Tessa Byrne, Daniel, and Gareth Price connected live on video from "
        "Royal Court while Greg Okafor stamps Week Twenty-One's audited Broadway gross at eighty-nine-point-one "
        "percent, our Transatlantic Co-Op Charter's Clause Four fires for the first time in real life: two straight "
        "weeks below ninety-point-zero percent automatically freezing one hundred percent of Martha Rosen's producer "
        "fees and my director front-end fees while cast and crew payroll keeps running untouched. When Martha snaps "
        "bitterly across the walnut table at Daniel and me that living lean sounds poetic until real invoices hit "
        "zero cash, and my phone lights up with Simone's text confirming Montreal wraps this Friday night, I countersign "
        "Greg's automatic fee-suspension order with an empty checking cushion and refuse to flinch or soothe Martha "
        "with empty comfort: "
        '"Stamp it at five-twenty-two PM, Greg and Gareth. Two consecutive weeks under ninety percent, eighty-nine-'
        "point-four and eighty-nine-point-one, and Clause Four freezes my director fees and Martha's producer fees "
        "to zero effective Monday morning while Naomi, Rafael, Claire, and every union stagehand collect one hundred "
        "percent of scale. You have every right to be angry at the math, Martha; my own thirty-five thousand pounds "
        "stay locked in Chelsea until late May, so nobody at this table is playing noble tourist. Simone just texted "
        "that Montreal wraps Friday night, which means Tuesday at two PM we put all five leads on one live transatlantic "
        'call, lock the co-lead split and rotating deputy rules in ink for Harriet Benton, and earn back ninety '
        'percent without a single cheat."'
    )
    script132 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - EARLY EVENING",
        "",
        "5:20 PM EDT. Gray twilight presses on tall glass. Greg Okafor lays Week Twenty-One's audited 89.1% sheet atop the Co-Op Charter before Julian, Martha Rosen, Naomi Delgado, Rafael, and Claire while Tessa, Daniel, and Gareth Price watch live on screen from London.",
        "",
        "GREG",
        f"""Week Twenty-One audited close: eighty-nine-point-one percent. Following Week Twenty at eighty-nine-point-four, Clause Four of the Transatlantic Co-Op Guild Charter activates automatically at five-twenty-two PM. Cast, playwright, and stage-management payroll continue at full scale; producer and director front-end fees suspend to zero until St. Mark clears ninety-point-zero for two consecutive weeks. {sc("N", "rule_or_effect", "trg_transatlantic_coop_guild_charter", 100, {"activation_status": "firing", "intensity_level": "clause_four_automatic_fee_freeze_active_at_89_4pct_and_89_1pct"}, "Clause Four fired live after two consecutive weeks below 90.0%, freezing Martha's and Julian's front-end fees", trigger_id="trg_transatlantic_coop_guild_charter")}""",
        "",
        "Martha pushes her chair back half a foot with a sharp scrape, her composure cracking into blunt, unvarnished frustration.",
        "",
        "MARTHA",
        f"""Congratulations, everybody! Open-ledger governance works! Try telling my office landlord and two twitchy bridge lenders that noble transparency pays May utility bills! Daniel sits comfortably in Chelsea behind a ten-week sellout, Julian plays monk until May recoupment, and I get to stare at zero producer fees while Harriet Benton asks why Broadway is bleeding! {sc("M", "person_or_agent", "npc_martha", 75, {"emotional": "sharp_cornered_investor_strain -> raw_unvarnished_financial_resentment"}, "Martha vented genuine bitterness as Clause Four froze her producer fees to zero")}""",
        "",
        "DANIEL (ON SCREEN)",
        "Wait a second, Martha: forty thousand pounds of my own advance are still frozen in London escrow right beside Julian's thirty-five thousand, so spare me the comfort speech.",
        "",
        "Julian picks up Greg's black pen, countersigns the automatic fee-freeze ledger cleanly, and checks a glowing Montreal text beside his elbow.",
        "",
        "JULIAN",
        f"""Stamp it at five-twenty-two PM, Greg and Gareth. Two consecutive weeks under ninety percent, eighty-nine-point-four and eighty-nine-point-one, and Clause Four freezes my director fees and Martha's producer fees to zero effective Monday morning while Naomi, Rafael, Claire, and every union stagehand collect one hundred percent of scale. You have every right to be angry at the math, Martha; my own thirty-five thousand pounds stay locked in Chelsea until late May, so nobody at this table is playing noble tourist. Simone just texted that Montreal wraps Friday night, which means Tuesday at two PM we put all five leads on one live transatlantic call, lock the co-lead split and rotating deputy rules in ink for Harriet Benton, and earn back ninety percent without a single cheat. {sc("M", "person_or_agent", "pc_julian", 75, {"financial_state": "wired_35k_personal_savings_locked_until_may_AND_broadway_director_fees_frozen_to_zero_under_clause_four", "emotional": "calm_forensic_focus -> stark_unflinching_accountability"}, "Julian countersigned Clause Four's automatic zero-fee suspension while personally illiquid until May")}""",
        "",
        "GARETH (ON SCREEN)",
        "Equity UK countersigns London's mirror copy at ten-twenty-four PM. For the record, Martha, Harriet Benton asked specifically whether you two would honor Clause Four when it actually drew blood. You just handed her the loudest proof possible.",
        "",
        "Naomi Delgado glances from Julian's dry signature straight to Martha, her voice quiet and unexpectedly steel-edged.",
        "",
        "NAOMI",
        "Tuesday at two PM on Beat One's white spike tape, Julian. Just tell Simone before she steps off that Montreal plane that I am not trading my permanent co-lead billing for matinee scraps to rescue anyone's fee freeze.",
        "",
        "TESSA (ON SCREEN)",
        "All five actors Tuesday at two New York, seven London. And Martha, catch your breath tonight; Kenneth Hargrave walked into our stalls Friday night and did not like hearing Alistair Finch borrowed his uncle's name.",
    ])

    beat132 = {
        "turn_metadata": {
            "beat_id": 132,
            "scene_title": "Eighty-Nine Point One: Clause Four Fires",
            "location_id": "st_mark_mezzanine_lounge",
            "in_world_timestamp": "2027-04-11T21:20:00Z",
            "in_world_day_label": "Sunday, Apr 11, 2027 | 5:20 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 23 hours 40 minutes",
            "calendar_check": "Advances monotonically +1d 23h 40m from Beat 131 (Fri Apr 9 21:40:00Z -> Sun Apr 11 21:20:00Z; 5:20 PM EDT NYC / 10:20 PM BST London).",
            "why_cut_here": "Pays off Season 3's signature governance trigger live: Clause Four freezes Martha's and Julian's front-end fees while Julian is already illiquid until May, sparking genuine ugly money friction and setting up Tuesday's five-lead showdown.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Greg and Gareth enforce Clause Four's automatic fee suspension; Martha wants financial oxygen and snaps at Daniel and Julian; Naomi demands her permanent billing survive Simone's return.",
                    "what_if_they_fail": "If Martha's investors revolt or the five leads fracture Tuesday, Harriet freezes NT's £60K and Edinburgh dies.",
                    "why_now": "Week 21 closed 89.1% at 5:20 PM, crossing Clause Four's two-week threshold simultaneously with Simone's Montreal wrap date.",
                },
                "value_charge_flip": "financial_solvency: thin_margin -> active_zero_fee_freeze_under_clause_four",
                "active_opposition_and_clock": "Two consecutive weeks >=90.0% required to thaw fees; Harriet Benton's five-lead deputy requirement; June 15 £240K gate.",
                "someone_behaves_badly": "Martha lashes out bitterly at Daniel and Julian over real rent and invoices, and Naomi lays down a cold pre-emptive line against Simone before Simone even lands.",
            },
            "core_problem": "IS: Clause Four's automatic fee freeze just hit Julian and Martha with real personal hardship while Simone's return looms over Naomi's earned Broadway throne. SHOULD: Honor the painful rule transparently and let all five leads forge the split-bill compact together Tuesday.",
            "pressure_and_dilemma": "Julian now draws zero Broadway director fees while his £35,000 remains locked in London until late May—making every personal and institutional decision carry genuine material sting.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone texts from Montreal that her shoot wraps Friday; Julian must not hide his zero-fee financial reality when she returns to Grove Street.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "CLAUSE FOUR FIRES LIVE: 89.4% + 89.1% freezes 100% of Julian's and Martha's front-end fees while protecting full cast payroll.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Collides directly with Clause Four: Gareth notes honoring the freeze proves governance to Harriet Benton, while Tuesday's five-lead council must unify both ensembles.",
                },
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": [
                        "Her producer fees and Julian's director fees are officially frozen to zero until St. Mark hits 90.0% for two straight weeks",
                        "Kenneth Hargrave visited Royal Court Friday and was rattled by Finch's Caledonian exclusivity",
                    ],
                    "falsely_believes": [
                        "Simone will quietly accept taking six evening performances a week once she sees St. Mark's 89.1% ledger",
                    ],
                    "hides": [
                        "A quiet impulse to email Simone's agent privately later this week if advance sales stay flat",
                    ],
                    "must_not_know": [
                        "That Alistair Finch is about to pitch Edinburgh's patronage chair £150,000 directly for the Royal Lyceum slot",
                    ],
                    "nested_tom": [
                        "Martha believes Julian's calm countersignature hides genuine anxiety over living on zero fees until late May",
                    ],
                },
                "npc_naomi": {
                    "knows": [
                        "Julian signed his own zero-fee suspension without trying to bend Clause Four or squeeze cast payroll",
                        "Simone wraps Montreal Friday and returns to Manhattan next week",
                    ],
                    "falsely_believes": [
                        "Tuesday's five-lead council may still tilt toward Simone as the original lead and Julian's partner",
                    ],
                    "hides": [
                        "Genuine respect for Julian taking the financial hit himself, paired with fierce resolve never to yield her 4/4 parity",
                    ],
                    "must_not_know": [
                        "How fiercely Julian intends to lock himself out of private tie-breaking on Tuesday",
                    ],
                    "nested_tom": [
                        "Naomi believes Hannah Doyle in London will back her immediately if anyone tries to demote her to matinee cover",
                    ],
                },
            },
            "cause_and_effect": "Following Beat 131's London visit, St. Mark closes Week 21 at 89.1% -> Because of that, Clause Four fires automatically, freezing Martha's and Julian's fees while Simone announces her Friday Montreal wrap -> Irreversible consequence: Julian faces real personal illiquidity and convenes all five leads Tuesday on Beat 1's white spike tape.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Smiles bravely and praises open-ledger democracy while losing her income.",
                    "original_chosen_reaction": "Snaps bitterly across the walnut table about rent, lenders, and Daniel sitting behind a London sellout.",
                    "new_light_reframe": "Delivers raw, authentic HBO financial pressure where noble rules genuinely hurt good people.",
                    "voice_fingerprint_check": "Unfiltered Broadway producer bite ('Try telling my office landlord that noble transparency pays May utility bills').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, quiet gut-check realizing his bank account now runs strictly on fumes until late-May London recoupment.",
                    "whole_life_pressure": "April loft rent cleared ten days ago; May rent will be razor-tight unless he cuts every personal expense.",
                    "sensory_perceptions": {
                        "sight": "Greg Okafor's crisp red SUSPENDED stamp across the producer/director fee column.",
                        "hearing": "Martha's chair legs scraping sharply over hardwood.",
                        "touch_and_kinesthetics": "Cool black pen barrel steady in his fingers.",
                        "smell": "Rain-damp brick and stale Sunday coffee.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Beat 113 wiring £35,000 of his own New York savings—feeling the permanent second wave of that choice today."],
                    "emotions": {
                        "surface_emotion": "level_unflinching_accountability",
                        "hidden_underlying_emotion": "acute_material_pressure_mixed_with_pride_in_keeping_his_word",
                    },
                    "needs": ["Unite all five leads Tuesday on clean deputy rules without playing favoritism between Simone and Naomi"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Fight-or-flight producer adrenaline surging against her own signed Co-Op Charter.",
                    "whole_life_pressure": "Ronald Weiss expects her 5:30 PM Sunday gross email in eight minutes.",
                    "sensory_perceptions": {
                        "sight": "The 89.1% decimal glowing stubbornly on Claire's printout.",
                        "hearing": "Daniel's sharp reply crackling across the transatlantic speaker.",
                        "touch_and_kinesthetics": "Tight heat across her shoulders as she pushes away from the table.",
                        "smell": "Ink and lemon polish.",
                        "taste": "Dry metallic stress.",
                    },
                    "triggered_memories": ["Beat 58 cutting her own producing royalty in half to survive Arthur Lindholm."],
                    "emotions": {
                        "surface_emotion": "sharp_bitter_frustration",
                        "hidden_underlying_emotion": "grudging_respect_that_julian_did_not_flinch_when_signing",
                    },
                    "needs": ["Keep St. Mark alive past April without letting bridge investors pull the plug on Edinburgh"],
                    "intentions": "Send Weiss the honest numbers and look for every legal way to lift Week 22 back past 90%.",
                    "internal_monologue": "I snapped at Daniel and Julian, and half of me meant every syllable. Zero producer fees hurts. Yet Gareth is right about one thing: if Harriet Benton sees we actually bled for our own clause, maybe South Bank stays in the boat.",
                },
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Protective pride bracing for Simone's return while silently respecting Julian's personal integrity.",
                    "whole_life_pressure": "Needs to call her mother in Chicago after evening dinner to confirm summer sublet dates if Edinburgh happens.",
                    "sensory_perceptions": {
                        "sight": "Julian signing his own zero-fee freeze without looking up for praise.",
                        "hearing": "Tessa mentioning Kenneth Hargrave over the London link.",
                        "touch_and_kinesthetics": "Hands tucked calm inside her jacket pockets.",
                        "smell": "Cool April air drifting up the stairwell.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Beat 66 standing on Beat 1's worn white spike tape refusing to imitate Simone."],
                    "emotions": {
                        "surface_emotion": "steady_steel_vigilance",
                        "hidden_underlying_emotion": "quiet_respect_for_julian_paired_with_real_nerves_about_tuesday",
                    },
                    "needs": ["Lock an explicit 4/4 co-lead split and rotating deputy rule Tuesday before Simone steps onstage"],
                    "intentions": "Stand on Beat 1's white spike tape Tuesday and claim full peer footing.",
                    "internal_monologue": "He signed his own pay down to zero right in front of us while his London money is still locked up. Fine, I trust his spine. Tuesday at two we see whether Simone and I can share one marquee without either of us shrinking.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Restless creative readiness as her six-week Montreal shoot enters its final four shooting days.",
                    "whole_life_pressure": "Final exterior dawn pickup in Old Montreal calls at 5:30 AM Monday.",
                    "sensory_perceptions": {
                        "sight": "Her packed suitcases waiting beside Katrin Lindstrom's final marked script.",
                        "hearing": "April thaw dripping outside her Montreal hotel window.",
                        "touch_and_kinesthetics": "Warm ceramic mug cradled in both palms.",
                        "smell": "Cedar soap and wet spring snow.",
                        "taste": "Chamomile tea.",
                    },
                    "triggered_memories": ["Beat 127 closing the laptop with Julian in Quebec snow and saying yes to all five leads sharing Scotland."],
                    "emotions": {
                        "surface_emotion": "bright_grounded_anticipation",
                        "hidden_underlying_emotion": "quiet_concern_sensing_broadway_pressures_mounting_behind_julian_brief_texts",
                    },
                    "needs": ["Join Tuesday's transatlantic five-lead council from Montreal and get home to Grove Street Saturday"],
                    "intentions": "Dial into Tuesday 2:00 PM EDT ready to back Naomi's full parity.",
                    "internal_monologue": "Four more shooting days and I am back on Grove Street. Julian's text about Tuesday's five-lead call was clipped; I bet Martha is panicking over Easter numbers and Naomi is already sharpening her elbows. Good. Let us put the rules in daylight Tuesday.",
                    "offscreen_activity": "Confirms Friday Montreal film wrap to Julian and clears her Tuesday 2:00 PM lunch break to join the five-lead Co-Op council live on video.",
                },
            ],
        },
        "screenplay_beat": {"script": script132},
        "player_handoff": {
            "active_dilemma": "Clause Four has fired live, freezing Julian's and Martha's front-end fees while Naomi draws a hard line ahead of Simone's homecoming.",
            "prompt": "Convene all five leads Tuesday at 2:00 PM EDT on Beat 1's worn white spike tape (linked live to London and Montreal) to forge the Five-Lead Rotating Deputy & Split-Bill Compact.",
        },
    }

    return [(p129, beat129), (p130, beat130), (p131, beat131), (p132, beat132)]


def build_chunk_11_part_b() -> list[tuple[str, dict[str, Any]]]:
    """Beats 133-136: The Five-Lead Deputy Compact (Plants New Trigger #1), Alistair Finch at South Bank, Grove Street Homecoming Intimacy, Dawn Reckoning."""

    # =========================================================================
    # BEAT 133: Tue Apr 13, 2027 - 18:00:00Z (+1d 20h 40m from Beat 132)
    # St. Mark Rehearsal Stage (Beat 1's worn white spike tape!) + London &
    # Montreal Live Video (2:00 PM EDT / 7:00 PM BST).
    # REAL ENSEMBLE FRICTION + CALLBACK TO BEAT 1 SPIKE TAPE & BEAT 124
    # CORNER-SIGNED STITCHED NOTEBOOK!
    # Hannah Doyle catches Julian starting to sketch a tie-breaker schedule in
    # his corner-signed notebook and stops him cold!
    # PLANTS NEW TRIGGER #1: trg_five_lead_deputy_rotation_compact
    # =========================================================================
    p133 = (
        "Two days later on Tuesday afternoon, April 13, at 2:00 PM EDT on St. Mark's work-lit stage beside Beat One's "
        "worn white spike tape with Naomi Delgado, Rafael, Claire, Martha, and Greg Okafor gathered around the large "
        "rehearsal monitor linking Hannah Doyle, Callum Reid, Daniel, Tessa, and Gareth Price in London plus Simone "
        "calling live from her Montreal trailer, real ensemble friction flares fast when Naomi refuses to accept "
        "matinee scraps upon Simone's return and Rafael admits splitting two different Act Two rhythms four nights "
        "each is grinding his focus down. Caught mid-reflex pulling out my corner-signed stitched notebook to sketch "
        "a clean director's tie-breaker grid, I freeze the instant Hannah Doyle calls my bluff from London, snap the "
        "notebook shut without writing one line, and lock the Five-Lead Rotating Deputy and Split-Bill Compact straight "
        "into Greg's and Gareth's open Equity minutes: "
        '"Fair catch, Hannah; notebook closed, pen back in my pocket. I almost slid straight back into Row Ten '
        "scheduling five grown actors like chess pieces. Put this into both union books right now as our Five-Lead "
        "Rotating Deputy and Split-Bill Compact: first, starting next week at St. Mark, Simone and Naomi split the "
        "eight-show week dead even four and four with equal prime evening slots and permanent above-the-title co-lead "
        "billing, zero solo-star stunts to chase Clause Four; second, across both St. Mark and Edinburgh's rotating "
        "twin-bill stage, all five leads rotate one weekly Lead Actor Deputy chairing timing, diagonal, and chair "
        "adjustments under open minutes, beginning with Naomi Delgado next Tuesday; third, I am barred permanently "
        "from private back-channel coaching or breaking a tie between co-leads, and one breach suspends my Edinburgh "
        'rehearsal-floor credentials for seventy-two hours automatically. Write your own calendar, all five of you."'
    )
    script133 = "\n".join([
        "INT. ST. MARK REPERTORY - REHEARSAL STAGE - AFTERNOON",
        "",
        "2:00 PM EDT. Harsh work-lights shine over Beat One's scuffed white spike tape. Naomi Delgado, Rafael, Claire, Martha, and Greg Okafor face a wide rolling monitor showing Hannah Doyle, Callum Reid, Daniel, Tessa, and Gareth in London beside Simone's Montreal window.",
        "",
        "RAFAEL",
        "Let us not pretend this is easy, everybody. Playing Simone's warm stillness four nights and Naomi's frostier diagonal four shows is going to chew up my knees and my timing unless we lock clean rest blocks in writing.",
        "",
        "NAOMI",
        "And I am not taking three Wednesday-Saturday matinees plus one Tuesday evening so Martha can bill Simone as Broadway's savior. Four even shows, two prime evenings each, or put it in front of Greg right now.",
        "",
        "SIMONE (ON SCREEN)",
        "Naomi is one hundred percent right, Rafael. I never asked for six evenings, and I am not stepping onto that white spike tape over her earned marquee. Four and four, dead equal.",
        "",
        "Julian flips open his corner-signed stitched notebook and uncorks a pen, opening his mouth to propose an alternating evening block. From London, Hannah taps her glass screen twice, cutting him dead short.",
        "",
        "HANNAH (ON SCREEN)",
        f"""Hold on, Julian. Put that notebook back in your wool coat right now. You had me sign that corner peer to peer in March; if you start drawing tie-breaker grids for five leads from Row Four, Harriet Benton will smell old director habits from South Bank. {sc("M", "person_or_agent", "npc_hannah", 50, {"emotional": "serene_unsentimental_peer_peace -> crisp_watchful_stewardship"}, "Hannah caught Julian's scheduling reflex live on the five-lead call and checked it peer to peer")}""",
        "",
        "Julian snaps the stitched notebook shut cleanly and pockets the pen with both hands open.",
        "",
        "JULIAN",
        "Fair catch, Hannah; notebook closed, pen back in my pocket. I almost slid straight back into Row Ten scheduling five grown actors like chess pieces. Put this into both union books right now as our Five-Lead Rotating Deputy and Split-Bill Compact: first, starting next week at St. Mark, Simone and Naomi split the eight-show week dead even four and four with equal prime evening slots and permanent above-the-title co-lead billing, zero solo-star stunts to chase Clause Four; second, across both St. Mark and Edinburgh's rotating twin-bill stage, all five leads rotate one weekly Lead Actor Deputy chairing timing, diagonal, and chair adjustments under open minutes, beginning with Naomi Delgado next Tuesday; third, I am barred permanently from private back-channel coaching or breaking a tie between co-leads, and one breach suspends my Edinburgh rehearsal-floor credentials for seventy-two hours automatically. Write your own calendar, all five of you.",
        "",
        "GREG",
        f"""Logged and witnessed under Equity US and Equity UK open minutes at two-oh-eight PM. Exceptions strictly certified medical vocal absence verified by Claire or Gareth, or unanimous five-actor written revision. {sc("N", "rule_or_effect", "trg_five_lead_deputy_rotation_compact", 100, {"name": "The Five-Lead Rotating Deputy & Split-Bill Compact", "activation_status": "active", "condition": "Governs St. Mark's post-Montreal 4/4 alternating co-lead split between Simone and Naomi Delgado with equal prime evenings AND Edinburgh's shared rotating stage across all five leads: each week rotates one Lead Actor Deputy (starting with Naomi Delgado) who chairs timing, diagonal, and chair adjustments under open Equity US/UK minutes; Julian is strictly barred from private back-channel coaching, breaking co-lead ties privately, or altering marquee billing to escape Clause Four, with any breach automatically suspending his Edinburgh rehearsal-floor credentials for 72 hours.", "exceptions": ["Certified medical vocal absence verified by Claire or Gareth Price", "Unanimous five-actor written revision logged in open Equity minutes"], "hard_invariants": ["Protects Naomi Delgado's permanent above-the-title co-lead sovereignty and Hannah/Callum's Chelsea authorship so Clause Four's financial pressure never reverts the Co-Op into star-hierarchy favoritism or Svengali control"], "intensity_driver": "five_lead_rotating_deputy_sovereignty_and_72h_floor_suspension_rail", "cooldown_or_timer_hours": 1512.0}, "Ratified Five-Lead Rotating Deputy & Split-Bill Compact across Broadway, London, and Montreal under open Equity US/UK minutes", trigger_id="trg_five_lead_deputy_rotation_compact", targets=["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"])}""",
        "",
        "CALLUM (ON SCREEN)",
        "Naomi chairing Week One Deputy next Tuesday, Hannah taking Week Two in Chelsea, Rafael taking Week Three? Brilliant. Send that straight to Harriet Benton, Daniel.",
        "",
        "Naomi nods once toward Simone on screen, the sharp guard in her shoulders easing an inch.",
        "",
        "NAOMI",
        f"""Four and four, equal prime nights, and my gavel next Tuesday at two PM on this exact tape. Agreed, Simone. {sc("M", "person_or_agent", "npc_naomi", 50, {"emotional": "steady_steel_vigilance -> earned_vigilant_partnership", "social_relational": "elected_week_one_rotating_lead_deputy_with_locked_4_4_co_lead_parity"}, "Naomi accepted Week One Rotating Lead Deputy and locked equal 4/4 co-lead billing with Simone")}""",
    ])

    beat133 = {
        "turn_metadata": {
            "beat_id": 133,
            "scene_title": "The Five-Lead Deputy Compact",
            "location_id": "st_mark_rehearsal_stage",
            "in_world_timestamp": "2027-04-13T18:00:00Z",
            "in_world_day_label": "Tuesday, Apr 13, 2027 | 2:00 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 20 hours 40 minutes",
            "calendar_check": "Advances monotonically +1d 20h 40m from Beat 132 (Sun Apr 11 21:20:00Z -> Tue Apr 13 18:00:00Z; 2:00 PM EDT NYC / 7:00 PM BST London).",
            "why_cut_here": "Weaves Season 1 Beat 1 white spike tape and Season 2 Beat 124 corner-signed notebook into a live five-lead governance breakthrough, planting New Trigger #1 (trg_five_lead_deputy_rotation_compact) with a sharp 72-hour floor-suspension penalty against Julian.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Naomi wants guaranteed 4/4 parity; Rafael wants protected recovery between two rhythms; Hannah wants Julian's scheduling hand permanently off actor governance.",
                    "what_if_they_fail": "Without a signed five-lead deputy compact, Harriet Benton withholds NT's £60K co-commission and Broadway's split bill implodes next week.",
                    "why_now": "Simone returns in four days and Harriet Benton demanded five-actor written deputy proof this week.",
                },
                "value_charge_flip": "ensemble_alignment: territorial_friction -> formal_five_lead_rotating_deputy_compact",
                "active_opposition_and_clock": "Clause Four fee freeze active; Harriet Benton's technical deck review in London Thursday; Alistair Finch's patronage maneuver.",
                "someone_behaves_badly": "Julian momentarily slips into his old organizer reflex reaching for his notebook to draw a tie-breaker grid, and Hannah cuts him off bluntly on open transatlantic video.",
            },
            "core_problem": "IS: Even reformed directors still reach for the pen when five strong actors collide over real schedules. SHOULD: True ensemble sovereignty means locking Julian out of private tie-breaking and putting Naomi Delgado in the Week One Deputy chair.",
            "pressure_and_dilemma": "Handing Week One Deputy authority to Naomi protects ensemble integrity and satisfies Harriet Benton, yet eliminates Martha's shortcut for escaping Clause Four via a solo Simone box-office push.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone joins openly on video from Montreal, reinforcing zero back-channel advantage over Naomi.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "New Trigger #1 explicitly forbids overriding Naomi's billing to escape Clause Four's ongoing zero-fee freeze.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Directly operationalizes Edinburgh's five-lead rotating rehearsal deputy mandate demanded by Harriet Benton.",
                },
            ],
            "who_knows_what": {
                "npc_naomi": {
                    "knows": [
                        "Simone publicly backed a dead-even 4/4 co-lead split with equal prime evenings",
                        "She holds the Week One Rotating Lead Deputy gavel starting next Tuesday",
                        "Julian accepted a 72-hour Edinburgh floor-suspension penalty if he ever breaks a tie privately",
                    ],
                    "falsely_believes": [
                        "Martha has now completely given up on trying to give Simone extra evening performances next week",
                    ],
                    "hides": [
                        "Quiet exhilaration realizing she will actually chair the rehearsal room on Beat 1's tape next Tuesday",
                    ],
                    "must_not_know": [
                        "That Martha will still quietly test Simone's agent Saturday night if Week 22 advance stalls under 90%",
                    ],
                    "nested_tom": [
                        "Naomi believes Hannah Doyle calling Julian out on his notebook proved London's open-minutes culture is real",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "All five leads ratified trg_five_lead_deputy_rotation_compact with Naomi chairing Week One",
                        "Julian accepted the 72-hour floor-suspension rule cleanly without ego defense",
                    ],
                    "falsely_believes": [
                        "Julian's personal finances have enough cushion to ride out a two-week Clause Four freeze comfortably",
                    ],
                    "hides": [
                        "Fierce quiet affection watching Julian snap that notebook shut the instant Hannah checked him",
                    ],
                    "must_not_know": [
                        "How bare Julian's personal New York checking account actually is until late-May London recoupment",
                    ],
                    "nested_tom": [
                        "Simone believes Julian will tell her straight on Grove Street Saturday night if money is biting hard",
                    ],
                },
            },
            "cause_and_effect": "Clause Four's Beat 132 fee freeze triggers Naomi's billing anxiety and Harriet's deputy demand -> Because of that, Hannah catches Julian's scheduling reflex on Beat 1's white spike tape and all five leads ratify trg_five_lead_deputy_rotation_compact -> Irreversible consequence: Naomi Delgado chairs Week One Deputy next Tuesday and Julian is bound by a 72-hour suspension rail.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Stays silent out of gratitude for March 5.",
                    "original_chosen_reaction": "Taps the monitor glass twice and tells Julian plainly to pocket the corner-signed notebook before he drafts a director's tie-breaker.",
                    "new_light_reframe": "Pays off Beat 124's 'peer to peer' notebook signing with real, sharp utility rather than nostalgia.",
                    "voice_fingerprint_check": "Crisp, unsentimental Dublin-London candor ('Harriet Benton will smell old director habits from South Bank').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Old problem-solver reflex momentarily reached for the pen; genuine relief snapping the notebook closed when Hannah checked him.",
                    "whole_life_pressure": "Flying economy back to London tomorrow night for Thursday's South Bank deck review with Harriet Benton.",
                    "sensory_perceptions": {
                        "sight": "Scuffed white spike tape from Beat 1 beneath Naomi's black boots.",
                        "hearing": "Hannah's crisp tap against her London monitor glass.",
                        "touch_and_kinesthetics": "Stitched cloth notebook sliding smoothly back into his wool pocket.",
                        "smell": "Stage rosin and warm monitor electronics.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 1 clicking brass on this exact tape—now handing the gavel to Naomi Delgado in daylight."],
                    "emotions": {
                        "surface_emotion": "wry_humbled_steadiness",
                        "hidden_underlying_emotion": "deep_pride_watching_five_equals_claim_the_room",
                    },
                    "needs": ["Carry this signed deputy compact and Daniel's modular deck blueprint straight to Harriet Benton in London Thursday"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Alert vigilance shifting into grounded authority as Simone backs 4/4 without flinching.",
                    "whole_life_pressure": "Evening call in five hours with a slightly stiff right calf.",
                    "sensory_perceptions": {
                        "sight": "Simone smiling calmly from the Montreal video window beside Hannah and Callum.",
                        "hearing": "Greg Okafor logging the 72-hour director suspension clause cleanly.",
                        "touch_and_kinesthetics": "Warmth returning to her shoulders as she uncrosses her arms.",
                        "smell": "Old Broadway wood and cold spring draft.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 67 signing Standby Sovereignty when Martha barely knew her name."],
                    "emotions": {
                        "surface_emotion": "cool_earned_command",
                        "hidden_underlying_emotion": "quiet_thrill_taking_the_week_one_deputy_chair",
                    },
                    "needs": ["Prepare a clean, fair rehearsal agenda for Tuesday when Simone steps back onto St. Mark's boards"],
                    "intentions": "Shake Rafael's hand and prep tonight's show.",
                    "internal_monologue": "Four and four, equal prime nights, and Hannah Doyle just put Julian back in his seat on live video. Tuesday at two I hold the room on this tape.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Honest physical fatigue from eight shows a week plus mounting Edinburgh prep.",
                    "whole_life_pressure": "Physical therapist warned him yesterday to ice his knees after every two-show day.",
                    "sensory_perceptions": {
                        "sight": "Claire penciling protected rest blocks straight into the April grid.",
                        "hearing": "Callum joking from London about sharing the deputy gavel.",
                        "touch_and_kinesthetics": "Dull ache behind his left knee easing as he shifts weight.",
                        "smell": "Stage dust.",
                        "taste": "Mint gum.",
                    },
                    "triggered_memories": ["Beat 17 telling Julian in a diner he was tired of being doorway furniture."],
                    "emotions": {
                        "surface_emotion": "blunt_practical_grit",
                        "hidden_underlying_emotion": "deep_belonging_inside_this_five_actor_coalition",
                    },
                    "needs": ["Protect his physical stamina through the 4/4 split so both Simone and Naomi get his sharpest work"],
                    "intentions": "Map his recovery blocks cleanly with Claire and Naomi.",
                    "internal_monologue": "Two killer co-leads, four nights each, and Scotland waiting in August. My knees are going to complain, and I would not trade this room for a single commercial contract on Broadway.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_harriet",
                    "entity_type": "human",
                    "unconscious_effects": "Sharpening skepticism ahead of Thursday's South Bank deck review after hearing Mayfair whispers about St. Mark's Clause Four freeze.",
                    "whole_life_pressure": "National Theatre patrons' committee meets at 4:00 PM Thursday right before her meeting with Julian and Daniel.",
                    "sensory_perceptions": {
                        "sight": "Alistair Finch's name listed unexpectedly as a guest on Thursday's South Bank patrons' corridor schedule.",
                        "hearing": "Thames barges humming past concrete walkways outside.",
                        "touch_and_kinesthetics": "Fountain pen tapping once on her calendar.",
                        "smell": "South Bank espresso and concrete rain.",
                        "taste": "Strong dark roast.",
                    },
                    "triggered_memories": ["Watching Alistair Finch charm two corporate donors at an Olivier reception last autumn."],
                    "emotions": {
                        "surface_emotion": "crisp_institutional_alertness",
                        "hidden_underlying_emotion": "annoyance_seeing_finch_circle_south_bank_donors",
                    },
                    "needs": ["Receive Daniel's modular deck blueprint and the signed five-lead compact before Finch poisons her board"],
                    "intentions": "Review Daniel's drawings Thursday afternoon at 4:30 PM sharp.",
                    "internal_monologue": "Alistair Finch taking tea with a Caledonian trustee on our own South Bank corridor forty-eight hours after St. Mark froze fees? Julian better bring real paper Thursday.",
                    "offscreen_activity": "Spots Alistair Finch scheduled to meet a Caledonian Arts Trust trustee in the National Theatre patrons' wing Thursday afternoon ahead of Julian's deck review.",
                },
            ],
        },
        "screenplay_beat": {"script": script133},
        "player_handoff": {
            "active_dilemma": "All five leads ratified trg_five_lead_deputy_rotation_compact—now Julian flies lean back to London for Thursday's South Bank deck review where Alistair Finch is already moving on Edinburgh's Royal Lyceum slot.",
            "prompt": "Arrive at the National Theatre corridor Thursday at 4:30 PM BST with Daniel and Tessa right as Alistair Finch steps out of the patrons' wing beside a Caledonian Trust trustee.",
        },
    }

    # =========================================================================
    # BEAT 134: Thu Apr 15, 2027 - 15:30:00Z (+1d 21h 30m from Beat 133)
    # National Theatre South Bank Corridor, London (4:30 PM BST).
    # Collision with ALISTAIR FINCH outside Harriet Benton's office!
    # Finch smoothly reveals he just pitched Edinburgh's corporate patronage
    # chair a £150,000 sponsor match for an August "Hargrave Centenary Preview"
    # directly targeting the Co-Op's Royal Lyceum slot the instant St. Mark's
    # Clause Four fee freeze hit London trade whispers!
    # =========================================================================
    p134 = (
        "Forty-five hours later on Thursday afternoon, April 15, at 4:30 PM BST in the concrete-and-glass corridor of "
        "the National Theatre on London's South Bank, carrying Daniel's modular bare-timber twin-bill deck drawings "
        "and Greg's stamped Five-Lead Deputy Compact beside Daniel and Tessa Byrne outside Harriet Benton's office, "
        "we come face to face with Alistair Finch stepping smoothly out of the patrons' wing beside a silver-haired "
        "Caledonian Arts Trust trustee who hurries politely past us. When Finch smiles with dry Mayfair polish, "
        "congratulates me on Clause Four freezing my Broadway fees to zero, and casually informs Tessa he just offered "
        "Edinburgh's corporate patronage chair a one-hundred-fifty-thousand-pound sponsor match for an August Hargrave "
        "Centenary Preview at the Royal Lyceum Theatre, I do not take the bait or raise my voice in Harriet's hallway "
        "and answer him flatly right as Harriet opens her office door: "
        '"Always generous with other people\'s schedules, Alistair. Funny you mention Martin Hargrave\'s centenary '
        "match while standing outside the National Theatre: last Friday night Kenneth Hargrave bought his own "
        "thirty-five-pound return in Row Four at Sloane Square, watched Hannah and Callum stop four hundred Londoners "
        "cold on raw boards, and had zero idea you put his uncle's estate name on a Caledonian Arts Trust boycott of "
        "Edinburgh. Harriet, here is Daniel's single bare-timber rotating deck blueprint cutting freight in half plus "
        "our five-lead deputy compact stamped by both Equity unions. Let us talk real theater inside while Alistair "
        'explains his patronage addenda to Kenneth Hargrave."'
    )
    script134 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - REPERTOIRE CORRIDOR - AFTERNOON",
        "",
        "4:30 PM BST. Thames light glints off concrete walkways outside tall glass. Alistair Finch steps calmly out of the patrons' suite as a Caledonian Trust trustee slips past Julian, Daniel, and Tessa holding rolled blueprints.",
        "",
        "ALISTAIR",
        f"""Julian. Flying economy back across the Atlantic while Clause Four freezes your Broadway director fees to zero? Truly monastic devotion. Do give Tessa my compliments on Royal Court's ten-week sellout, though you ought to know before troubling Harriet Benton: an hour ago I offered Edinburgh's corporate patronage chair a one-hundred-fifty-thousand-pound commercial sponsor match for an August Hargrave Centenary Preview at the Royal Lyceum. Festivals adore certainty when independent Co-Ops start bleeding cash in April. {sc("W", "grp_production_equity", "grp_production_equity", 75, {"external_stance": "alistair_finch_pitched_150k_hargrave_centenary_preview_targeting_royal_lyceum_august_slot"}, "Alistair Finch launched a direct £150,000 commercial counter-bid targeting the Co-Op's Royal Lyceum Edinburgh slot")}""",
        "",
        "Tessa's color rises half a shade, though she holds her rolled budget steady beside Daniel.",
        "",
        "TESSA",
        "You leaked our Clause Four fee freeze to Edinburgh's patronage chair before our own union ink dried, Alistair. That is not commercial competition; that is a targeted ambush.",
        "",
        "Harriet Benton opens her glass office door quietly, catching every syllable without interrupting. Julian meets Finch's smooth smile completely level.",
        "",
        "JULIAN",
        "Always generous with other people's schedules, Alistair. Funny you mention Martin Hargrave's centenary match while standing outside the National Theatre: last Friday night Kenneth Hargrave bought his own thirty-five-pound return in Row Four at Sloane Square, watched Hannah and Callum stop four hundred Londoners cold on raw boards, and had zero idea you put his uncle's estate name on a Caledonian Arts Trust boycott of Edinburgh. Harriet, here is Daniel's single bare-timber rotating deck blueprint cutting freight in half plus our five-lead deputy compact stamped by both Equity unions. Let us talk real theater inside while Alistair explains his patronage addenda to Kenneth Hargrave.",
        "",
        "For one crisp half-second, the smooth Mayfair poise leaves Alistair Finch's eyes entirely before cool calculation snaps back into place.",
        "",
        "ALISTAIR",
        f"""Kenneth visited Sloane Square without mentioning it? How quaint. Still, executors do not write two-hundred-forty-thousand-pound touring cheques, Julian, and Kenneth's October license is airtight. Let us see whether Moira MacLeod's board waits politely until June fifteenth once London's trades print your Broadway fee freeze next week. Good afternoon, Harriet. {sc("M", "person_or_agent", "npc_alistair", 75, {"emotional": "dry_triumphant_poise -> sharply_stung_tactical_acceleration", "knowledge_gained": "Learned Kenneth Hargrave attended Winter Quarters incognito and knows about the Caledonian Trust exclusion clause"}, "Julian's revelation rattled Finch into accelerating press leaks and boardroom pressure before Kenneth audits his addenda")}""",
        "",
        "Finch strides briskly toward the South Bank lifts. Harriet Benton gestures Julian, Daniel, and Tessa inside, shutting the glass door firmly.",
        "",
        "HARRIET",
        f"""Well, you certainly rattled him over Kenneth Hargrave, Julian. Now put Daniel's deck blueprint and your five-lead compact on my desk, because Alistair is not bluffing about one thing: Moira MacLeod just texted me ten minutes ago saying her patronage chair wants an emergency inspection at Royal Court next Friday. {sc("M", "person_or_agent", "npc_harriet", 50, {"emotional": "guarded_institutional_scrutiny -> crisp_allied_urgency", "knowledge_gained": "Received Daniel's modular deck blueprint and stamped Five-Lead Deputy Compact; confirmed Moira MacLeod flies to London next Friday"}, "Harriet noted Finch's genuine flinch and warned Moira MacLeod is flying down to inspect Royal Court next Friday")}""",
    ])

    beat134 = {
        "turn_metadata": {
            "beat_id": 134,
            "scene_title": "Alistair Finch at the South Bank",
            "location_id": "national_theatre_corridor",
            "in_world_timestamp": "2027-04-15T15:30:00Z",
            "in_world_day_label": "Thursday, Apr 15, 2027 | 4:30 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "1 day 21 hours 30 minutes",
            "calendar_check": "Advances monotonically +1d 21h 30m from Beat 133 (Tue Apr 13 18:00:00Z -> Thu Apr 15 15:30:00Z; 4:30 PM BST London).",
            "why_cut_here": "Escalates Season 3's primary antagonism sharply: Alistair Finch launches a direct £150,000 Hargrave counter-bid for the Royal Lyceum August slot while Julian's Kenneth Hargrave reveal genuinely stings Finch, setting up Moira MacLeod's in-person inspection next Friday.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Finch wants to rattle Julian and steal Edinburgh's Royal Lyceum slot via £150K sponsor match; Julian wants Harriet's £60K locked and Finch's Hargrave bluff exposed.",
                    "what_if_they_fail": "If EIF's patronage chair swaps Royal Lyceum to Finch before June 15, NT's £60K co-commission collapses instantly.",
                    "why_now": "Finch struck within 72 hours of Clause Four freezing Julian's fees, right outside Harriet's door.",
                },
                "value_charge_flip": "lyceum_slot_security: June_15_runway -> threatened_by_150k_finch_counterbid_and_next_friday_audit",
                "active_opposition_and_clock": "Finch's £150K Lyceum counter-bid; upcoming London trade leak of Clause Four freeze; Moira MacLeod flying to London next Friday Apr 23.",
                "someone_behaves_badly": "Alistair Finch smoothly taunts Julian in a public National Theatre hallway over his frozen fees and economy airfare.",
            },
            "core_problem": "IS: Alistair Finch just turned June 15 from a quiet fundraising horizon into an active venue war for the Royal Lyceum Theatre. SHOULD: Deliver undeniable technical and five-actor proof to Harriet while letting Kenneth Hargrave's audit crack Finch's flank.",
            "pressure_and_dilemma": "Julian must keep Harriet Benton committed today, fly back to New York for Simone's Saturday homecoming, and survive Finch's imminent trade leak before Moira arrives next Friday.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone wraps Montreal tomorrow night and lands in New York Saturday; Julian flies back Saturday morning to meet her on Grove Street.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Finch weaponizes St. Mark's Clause Four zero-fee freeze in front of Edinburgh's patronage chair and London trade press.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Finch's £150K Hargrave Centenary Preview directly attacks the Royal Lyceum August slot ahead of June 15.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Julian hands the stamped Five-Lead Deputy Compact directly to Harriet Benton as concrete proof of governance.",
                },
            ],
            "who_knows_what": {
                "npc_alistair": {
                    "knows": [
                        "Kenneth Hargrave visited Winter Quarters incognito Friday night and heard about Caledonian Arts Trust's exclusion clause",
                        "Daniel drafted a modular bare-timber twin-bill deck and all five leads signed an Equity-stamped deputy compact",
                    ],
                    "falsely_believes": [
                        "He can smooth things over with Kenneth Hargrave before Kenneth inspects the Caledonian sponsorship addendum",
                    ],
                    "hides": [
                        "Real alarm that Kenneth could issue a public estate clarification voiding his Scottish sponsor exclusions",
                    ],
                    "must_not_know": [
                        "That Kenneth's Lincoln's Inn solicitor already requested the Caledonian donor schedule directly from the trust",
                    ],
                    "nested_tom": [
                        "Alistair believes leaking St. Mark's Clause Four fee freeze to London trades next week will spook Martha's New York bridge investors fast enough to kill Edinburgh before Kenneth reacts",
                    ],
                },
                "npc_harriet": {
                    "knows": [
                        "Alistair Finch pitched EIF's patronage chair £150K for an August Hargrave preview targeting the Royal Lyceum",
                        "Finch visibly flinched when Julian revealed Kenneth Hargrave visited Royal Court incognito",
                        "Moira MacLeod is flying to London next Friday to inspect Royal Court's bare stage and solvency",
                    ],
                    "falsely_believes": [
                        "St. Mark's 4/4 co-lead split will run cleanly without Martha trying to tamper with next week's schedule",
                    ],
                    "hides": [
                        "Growing admiration for Julian's restraint under open provocation",
                    ],
                    "must_not_know": [
                        "That Martha's bridge investors are already threatening to cap Broadway's Edinburgh escrow contribution",
                    ],
                    "nested_tom": [
                        "Harriet believes Daniel's modular deck blueprint plus the five-lead compact gives her enough steel to defend £60K at South Bank if Moira holds the Lyceum",
                    ],
                },
            },
            "cause_and_effect": "After Beat 133's five-lead compact, Julian delivers the blueprint and union pact to South Bank -> Because of that, Finch ambushes them with his £150K Lyceum counter-bid and Julian counters with Kenneth Hargrave's incognito Row Four visit -> Irreversible consequence: Finch accelerates a London trade leak while Moira MacLeod books an emergency London inspection for next Friday.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Loses his temper and screams threats in the National Theatre hallway.",
                    "original_chosen_reaction": "Lets a single crisp half-second crack show at Kenneth Hargrave's name, then pivots effortlessly back to arithmetic and next week's trade press.",
                    "new_light_reframe": "Keeps Alistair Finch genuinely dangerous, intelligent, and grounded in real London commercial power.",
                    "voice_fingerprint_check": "Velvet-blade West End impresario cadence ('executors do not write two-hundred-forty-thousand-pound touring cheques').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, cold satisfaction seeing Finch blink for half a second at Kenneth's name without raising his own voice.",
                    "whole_life_pressure": "Harriet's meeting runs until 6:00 PM; Friday morning economy return flight to JFK gets him to Grove Street right as Simone unpacks from Montreal.",
                    "sensory_perceptions": {
                        "sight": "Finch's immaculate charcoal cuff pausing half an inch above his leather case.",
                        "hearing": "Thames wind tapping the South Bank corridor glass.",
                        "touch_and_kinesthetics": "Heavy rolled blueprint tube solid against his palm.",
                        "smell": "Fresh architectural plotter ink and cold river air.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Beat 70 meeting Alistair Finch by St. Mark's steel freight elevator—recognizing the exact same velvet knife five months later."],
                    "emotions": {
                        "surface_emotion": "razor_unruffled_command",
                        "hidden_underlying_emotion": "mounting_awareness_of_how_tight_the_may_clock_is_getting",
                    },
                    "needs": ["Close Harriet's blueprint review cleanly and fly home to meet Simone on Grove Street Saturday"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Instant damage-control reflex calculating how fast he must call Kenneth Hargrave's Hampstead house.",
                    "whole_life_pressure": "Dinner with two West End commercial syndicate leads at Wilton's in ninety minutes.",
                    "sensory_perceptions": {
                        "sight": "Harriet Benton standing inside her open doorway catching the entire exchange.",
                        "hearing": "Julian delivering Kenneth's thirty-five-pound ticket detail without a shred of drama.",
                        "touch_and_kinesthetics": "Cool leather briefcase grip tightening subtly.",
                        "smell": "Concrete hallway and rain.",
                        "taste": "Dry sherry.",
                    },
                    "triggered_memories": ["Beat 116 watching Owen Pritchard run Sunday's front page right outside Sloane Square."],
                    "emotions": {
                        "surface_emotion": "cool_aristocratic_dismissal",
                        "hidden_underlying_emotion": "sharp_irritation_that_kenneth_hargrave_went_rogue_to_chelsea",
                    },
                    "needs": ["Contain Kenneth Hargrave and accelerate the London trade story on St. Mark's Clause Four freeze"],
                    "intentions": "Call his PR stringer from the car to drop Broadway's Clause Four freeze into London trades early next week.",
                    "internal_monologue": "Kenneth bought a return ticket to Sloane Square without a word to my office. Irritating. Time to let London's theater trades publish St. Mark's Clause Four fee freeze before Moira MacLeod boards her train south.",
                },
                {
                    "character_id": "npc_harriet",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp producer instinct recognizing she just witnessed a real shift in leverage.",
                    "whole_life_pressure": "Must brief NT's finance chair before Friday noon.",
                    "sensory_perceptions": {
                        "sight": "Daniel's clean pencil annotations sticking out of the rolled blueprint tube.",
                        "hearing": "Finch's polished footsteps receding toward the South Bank lifts.",
                        "touch_and_kinesthetics": "Cool brass handle of her glass office door.",
                        "smell": "Paper and brewed coffee.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Hearing Alistair brag last autumn that subsidized houses always cave when real money speaks."],
                    "emotions": {
                        "surface_emotion": "brisk_focused_determination",
                        "hidden_underlying_emotion": "genuine_relish_watching_finch_flinch",
                    },
                    "needs": ["Inspect Daniel's modular deck numbers right now and coordinate with Moira ahead of next Friday"],
                    "intentions": "Walk through the blueprint with Daniel, Tessa, and Julian immediately.",
                    "internal_monologue": "Finch actually blinked when Julian said Kenneth Hargrave's name. If Daniel's bare-boards rotating deck math checks out inside this office, I am going to fight for our sixty thousand.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical exhaustion mixed with bright relief as her final Montreal film scene wraps tomorrow night.",
                    "whole_life_pressure": "Packing six weeks of wardrobe and books into two suitcases before Saturday morning's flight to LaGuardia.",
                    "sensory_perceptions": {
                        "sight": "Late afternoon Quebec sunlight across her final call sheet.",
                        "hearing": "Film crew calling wrap on setup four.",
                        "touch_and_kinesthetics": "Wool scarf soft against her neck.",
                        "smell": "Camera tape and strong craft-services coffee.",
                        "taste": "Hot lemon ginger tea.",
                    },
                    "triggered_memories": ["Beat 64 dropping her spare brass Grove Street house key into Julian's open palm."],
                    "emotions": {
                        "surface_emotion": "warm_steady_focus",
                        "hidden_underlying_emotion": "keen_longing_to_be_home_on_grove_street_with_julian_saturday_night",
                    },
                    "needs": ["Finish Friday's wrap clean and step back through her own Grove Street front door Saturday"],
                    "intentions": "Text Julian her Saturday LaGuardia landing time so he can meet her at Grove Street with his spare key.",
                    "internal_monologue": "One more shooting day and six weeks of Quebec snow are in the can. Saturday night I unlock Grove Street, drop both suitcases in the hall, and finally get Julian Kaczmarek in the same time zone without a laptop between us.",
                    "offscreen_activity": "Completes her penultimate Montreal shoot day and texts Julian her Saturday afternoon LaGuardia arrival time ahead of their Grove Street homecoming.",
                },
            ],
        },
        "screenplay_beat": {"script": script134},
        "player_handoff": {
            "active_dilemma": "Finch just aimed a £150K Hargrave counter-bid straight at Edinburgh's Royal Lyceum slot and Moira MacLeod flies down next Friday—now Julian flies back to New York as Simone wraps Montreal and returns home to Grove Street.",
            "prompt": "Unlock Simone's Grove Street walk-up Saturday night using Beat 64's ordinary spare brass key, leaving every London and Broadway ledger at the door under trg_offstage_parity_vow.",
        },
    }

    # =========================================================================
    # BEAT 135: Sat Apr 17, 2027 - 10:15 PM EDT -> 2027-04-18T02:15:00Z (+2d 10h 45m)
    # Simone's Grove Street Walk-Up, West Village - NYC.
    # EARNED CONSENSUAL ADULT INTIMACY SEQUENCE #1:
    # 50% non-graphic soft-erotic literary prose (kissing, caressing, skin
    # warmth, neck/collarbone/lips, breath, physical closeness, unguarded
    # emotional parity) + 50% crisp HBO FADE TO BLACK cutting directly into
    # Beat 136's dawn reckoning!
    # Callback to Beat 64 Grove Street spare brass key!
    # Julian tells Simone the unvarnished truth about Clause Four freezing his
    # fees to zero while his £35K stays locked until May—zero stoic armor.
    # =========================================================================
    p135 = (
        "Two and a half days later on Saturday night, April 17, at 10:15 PM EDT in the warm fourth-floor hush of "
        "Simone's Grove Street walk-up, hours after Simone's Montreal film wrapped and landed back at LaGuardia, I "
        "turn the ordinary spare brass key she placed in my palm five months ago inside the deadbolt, drop my damp "
        "wool coat over the hall chair beside her two unpacked Montreal suitcases with zero theater folders or London "
        "spreadsheets anywhere in sight, and stop cleanly in the low amber lamplight when she steps out of the kitchen "
        "in a soft cotton knit holding two glasses of red wine. Honoring our Offstage Parity Rule without hiding how "
        "sharp this week's financial squeeze actually feels behind stoic director calm, I answer her quiet look "
        "straight before closing the last step between us: "
        '"Welcome home from Quebec snow, Simone. Zero spreadsheets in my pockets tonight, just your spare brass key '
        "and one plain truth before I touch a glass because I promised never to feed you polished bravery across this "
        "threshold. St. Mark closed eighty-nine-point-one Sunday, Clause Four froze my director fees to zero while my "
        "London savings stay locked until late May, and Alistair Finch is swinging a hundred-fifty-thousand-pound "
        "hammer at Edinburgh's Royal Lyceum. Saying it out loud in your kitchen feels a hundred times cleaner than "
        'carrying it alone on an economy red-eye. Now tell me if Montreal finally let you breathe, and come here."'
    )
    script135 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - NIGHT",
        "",
        "10:15 PM EDT. April breeze moves sheer curtains beside two unpacked Montreal suitcases by the hall door. Low amber lamplight warms exposed brick. Julian pockets Simone's ordinary spare brass key and drapes his coat over a wooden chair as Simone pauses in a soft dark knit with two glasses of red wine.",
        "",
        "JULIAN",
        "Welcome home from Quebec snow, Simone. Zero spreadsheets in my pockets tonight, just your spare brass key and one plain truth before I touch a glass because I promised never to feed you polished bravery across this threshold. St. Mark closed eighty-nine-point-one Sunday, Clause Four froze my director fees to zero while my London savings stay locked until late May, and Alistair Finch is swinging a hundred-fifty-thousand-pound hammer at Edinburgh's Royal Lyceum. Saying it out loud in your kitchen feels a hundred times cleaner than carrying it alone on an economy red-eye. Now tell me if Montreal finally let you breathe, and come here.",
        "",
        "Simone sets both wine glasses softly onto the oak counter, her gaze clear, warm, and wholly unarmored as she crosses the floorboards into his reach.",
        "",
        "SIMONE",
        f"""Six weeks of snow lights, zero wasted takes, and Katrin wrapped the final close-up last night without asking me to soften one syllable. And thank you for not walking through my front door pretending Clause Four does not hurt your wallet, Julian. You backed Naomi's four-and-four split cleanly on Tuesday even while your own fees sat frozen at zero. That is the man I gave my key to. {sc("M", "person_or_agent", "npc_simone", 50, {"location": "simone_apartment", "emotional": "luminous_unguarded_sensual_joy -> deeply_grounded_homecoming_closeness", "knowledge_gained": "Learned Julian's Broadway fees are frozen to zero under Clause Four while his £35K stays locked until May and Finch pitched £150K at the Royal Lyceum"}, "Julian honored Offstage Parity completely by sharing his real financial vulnerability on Simone's homecoming night")}""",
        "",
        "Her palms lift gently along his jawline, thumbs brushing the tired warmth beneath his cheekbones as she draws his mouth slowly down onto hers.",
        "",
        "SIMONE",
        "No London flights, no Forty-Fourth Street ledgers, and zero oceans between us until sunrise. Kiss me like you actually missed me, Julian.",
        "",
        "His mouth meets hers unhurried and warm, lips parting smoothly as her fingers slip beneath his open collar to trace the steady heat at the nape of his neck. Julian's palms glide down the soft curve of her waist, drawing her flush against his chest while quiet breath mingles close in the amber hush.",
        "",
        "Slowly his lips trace from the corner of her mouth along the flushed hollow below her ear, lingering warm against the pulse along her throat and smooth collarbone as she tilts her head back with a soft, unguarded exhale.",
        "",
        "SIMONE",
        f"""Right there. Stay slow, stay right where I can feel your hands warm on my skin. Help me slip this sweater off, Julian. {sc("M", "person_or_agent", "pc_julian", 50, {"location": "simone_apartment", "emotional": "razor_unruffled_command -> deeply_grounded_intimate_parity"}, "Julian met Simone in complete unhurried adult closeness on Grove Street under Offstage Parity")}""",
        "",
        "Warm fingers ease the soft dark knit gently over her shoulders, skin meeting heated skin without haste or performance as she kisses him deep once more by the hallway trim and guides him unhurriedly into the darkened bedroom.",
        "",
        "FADE TO BLACK.",
    ])

    beat135 = {
        "turn_metadata": {
            "beat_id": 135,
            "scene_title": "Grove Street After Quebec Snow",
            "location_id": "simone_apartment",
            "in_world_timestamp": "2027-04-18T02:15:00Z",
            "in_world_day_label": "Saturday, Apr 17, 2027 | 10:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 10 hours 45 minutes",
            "calendar_check": "Advances monotonically +2d 10h 45m from Beat 134 (Thu Apr 15 15:30:00Z -> Sun Apr 18 02:15:00Z; Saturday Apr 17 10:15 PM EDT in NYC).",
            "why_cut_here": "Delivers Season 3's earned Grove Street homecoming intimacy sequence (50% non-graphic soft-erotic prose + 50% crisp HBO fade-to-black) honoring Beat 64's spare brass key and trg_offstage_parity_vow right before Sunday dawn's sharp professional collision.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Simone want one wholly unarmored night home together in the same zip code after six weeks across oceans and real financial pressure.",
                    "what_if_they_fail": "If Julian hides his real financial strain behind stoic charm, distance creeps back inside Grove Street.",
                    "why_now": "Simone just landed home from six weeks in Montreal; Tuesday's joint Broadway rehearsal with Naomi looms three days away.",
                },
                "value_charge_flip": "transatlantic_strain: five_time_zones_and_zero_fee_stress -> unarmored_adult_homecoming_parity",
                "active_opposition_and_clock": "Clause Four fee freeze active; Martha Rosen nervously eyeing Week 22 overnight advance offscreen.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Real financial scarcity and institutional pressure make it tempting to perform stoic invulnerability. SHOULD: Under trg_offstage_parity_vow, Julian lays the honest cost down at the door and meets Simone wholly as an adult equal.",
            "pressure_and_dilemma": "Savoring one genuine unmasked evening off the clock while knowing Broadway's 4/4 split and Martha's nervous investors wake up at dawn.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Peak healthy activation: Julian names his Clause Four financial sting straight with zero games before total adult closeness.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Julian's zero-fee reality under Clause Four is spoken honestly on the threshold, then left cleanly outside the bedroom.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Finch's £150K Lyceum hammer is acknowledged plainly and set aside until sunrise.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Simone explicitly honors Julian backing Naomi's 4/4 parity despite his frozen fees.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian's Broadway director fees are frozen to zero under Clause Four while his £35K stays locked until May",
                        "Alistair Finch pitched £150K at Edinburgh's patronage chair targeting the Royal Lyceum slot",
                    ],
                    "falsely_believes": [
                        "Martha Rosen fully accepted Tuesday's dead-even 4/4 co-lead split without trying any backstage workaround",
                    ],
                    "hides": [
                        "Deep quiet joy feeling her own West Village floorboards under her feet with Julian beside her",
                    ],
                    "must_not_know": [
                        "That Martha Rosen is composing a late-night email to Simone's agent right now pitching a six-evening homecoming blitz",
                    ],
                    "nested_tom": [
                        "Simone believes Julian sharing his financial squeeze without pride proves their adult parity is rock solid",
                    ],
                },
            },
            "cause_and_effect": "After Beat 134's South Bank clash, Julian flies back to New York for Simone's Montreal homecoming -> Because of that, Julian honors Beat 64's spare key and trg_offstage_parity_vow with complete candor before an unmasked intimate night -> Irreversible consequence: Deepened adult parity stands ready to be tested immediately at dawn by Martha's overnight email.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Offers immediately to write Julian a personal check or cancel Naomi's nights to fix his money.",
                    "original_chosen_reaction": "Respects his pride and Naomi's 4/4 sovereignty completely, honoring his candor without rescuing him, and pulls him cleanly into unhurried closeness.",
                    "new_light_reframe": "Models real adult parity where intimacy does not blur into financial paternalism or breaking ensemble promises.",
                    "voice_fingerprint_check": "Warm, direct, unsentimental Simone Baptiste rhythm ('pretending Clause Four does not hurt your wallet').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical exhale dropping three weeks of transatlantic tension the instant he sets the truth down honestly.",
                    "whole_life_pressure": "Phone stays silenced in his coat pocket by the hall chair until morning.",
                    "sensory_perceptions": {
                        "sight": "Amber lamplight warm along Simone's cheekbones and dark eyes.",
                        "hearing": "April breeze brushing West Village fire-escape iron.",
                        "touch_and_kinesthetics": "Warmth of her palms along his jaw and smooth skin beneath soft knit.",
                        "smell": "Cedar, rain, and warm skin.",
                        "taste": "Warm lips and faint red wine.",
                    },
                    "triggered_memories": ["Beat 64 receiving her spare brass house key on white spike tape—turning it cleanly in the lock tonight."],
                    "emotions": {
                        "surface_emotion": "quiet_unmasked_tenderness",
                        "hidden_underlying_emotion": "profound_belonging_without_a_single_wall_left_up",
                    },
                    "needs": ["Stay wholly present with Simone until morning"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Six weeks of physical longing dissolving into warm, unhurried ease.",
                    "whole_life_pressure": "Two suitcases still need unpacking Sunday afternoon before Monday rest and Tuesday rehearsal.",
                    "sensory_perceptions": {
                        "sight": "Julian dropping his wool coat onto the hall chair with zero folders.",
                        "hearing": "His steady breath warm beside her ear.",
                        "touch_and_kinesthetics": "His warm palms curving around her waist and lips tracing her collarbone.",
                        "smell": "London rain faint in his shirt collar and warm cedar soap.",
                        "taste": "Red wine and warm breath.",
                    },
                    "triggered_memories": ["Beat 127 snow falling outside Montreal glass wishing they were back on Grove Street."],
                    "emotions": {
                        "surface_emotion": "radiant_unhurried_desire",
                        "hidden_underlying_emotion": "deep_settled_trust_seeing_him_speak_about_scarcity_without_armor",
                    },
                    "needs": ["Hold tonight wholly theirs before Sunday morning wakes up"],
                    "intentions": "Draw Julian into the bedroom and leave both continents outside the latch.",
                    "internal_monologue": "He did not hide the zero fee, he did not hide Finch's hundred and fifty grand, and he did not touch Naomi's four nights. Finally home.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Midnight financial panic creeping past her better judgment as Week 22 Saturday advance hovers at 89.6%.",
                    "whole_life_pressure": "Bridge investor Ronald Weiss emailed at 9:40 PM threatening to cap Broadway's Edinburgh escrow contribution at £45,000 if Week 22 misses 90%.",
                    "sensory_perceptions": {
                        "sight": "Her glowing laptop draft addressed to Simone's agent sitting ready to send.",
                        "hearing": "Quiet Upper West Side radiator clicking.",
                        "touch_and_kinesthetics": "Cold fingertips poised over the trackpad.",
                        "smell": "Cold peppermint tea.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Beat 93 getting caught emailing Simone's agent before January Cure—knowing she is skating right up to that edge again."],
                    "emotions": {
                        "surface_emotion": "tight_rationalizing_urgency",
                        "hidden_underlying_emotion": "guilt_mixed_with_desperation_to_save_edinburgh_escrow",
                    },
                    "needs": ["Push Week 22 past 90.0% so Weiss does not gut Edinburgh's escrow"],
                    "intentions": "Send Simone's agent a 'hypothetical promotional query' pitching six prime evening slots for Simone's homecoming week.",
                    "internal_monologue": "It is not an order; it is just a question to her agent. Six homecoming evenings with Simone above the title puts us at ninety-three percent overnight, thaws Julian's fees, and shuts Ronald Weiss up. Forgive me, Naomi.",
                    "offscreen_activity": "Emails Simone's agent late Saturday night floating a 'homecoming showcase' giving Simone six prime evening slots next week to pull St. Mark past 90%.",
                },
            ],
        },
        "screenplay_beat": {"script": script135},
        "player_handoff": {
            "active_dilemma": "Grove Street homecoming shines in total adult parity—until Sunday dawn arrives with Martha's overnight email sitting on Simone's kitchen counter.",
            "prompt": "Cut past the fade-to-black to Sunday morning at 7:45 AM EDT in Simone's sunlit kitchen as Martha's overnight email to Simone's agent collides head-on with trg_offstage_parity_vow and trg_five_lead_deputy_rotation_compact.",
        },
    }

    # =========================================================================
    # BEAT 136: Sun Apr 18, 2027 - 11:45:00Z (+9h 30m from Beat 135)
    # Simone's Grove Street Kitchen - NYC (7:45 AM EDT).
    # CRISP HBO DAWN AFTERMATH RECKONING! FADE IN.
    # LIVE TRIPLE TRIGGER COLLISION: trg_offstage_parity_vow vs
    # trg_five_lead_deputy_rotation_compact vs trg_transatlantic_coop_guild_charter!
    # Martha emailed Simone's agent at midnight pitching 6 prime evening slots
    # for Simone to break Clause Four's fee freeze! Simone confronts Julian
    # straight without cheap softness: did he know, and does he truly trust
    # five equals to raise £240K without one star carrying the poster?
    # =========================================================================
    p136 = (
        "Cutting nine hours and thirty minutes past the fade-to-black straight into pale Sunday dawn, April 18, at "
        "7:45 AM EDT in Simone's sunlit Grove Street kitchen, pouring two stoneware mugs of hot black coffee while "
        "her phone buzzes sharply on the wooden counter with a forwarded midnight email from her agent revealing "
        "Martha Rosen quietly pitched a six-evening Simone homecoming blitz next week to drag St. Mark past ninety "
        "percent and thaw my frozen fees. Watching Simone slide the glowing screen flat beside my mug with razor-clear "
        "morning eyes and ask bluntly whether I knew Martha was going behind Naomi Delgado's back AND whether I "
        "honestly believe five rotating equals can raise two hundred forty thousand pounds without a single star "
        "carrying the poster, I set my coffee down without dodging a single millimeter of the heat: "
        '"No, I had zero idea Martha emailed your agent at midnight, Simone, and if I had whispered one word to '
        "encourage it, my own Five-Lead Compact would ban me from Edinburgh's rehearsal floor for seventy-two hours. "
        "Call your agent right now and tell Martha flatly that Tuesday's four-and-four split stands untouched, and I "
        "will tell Martha to her face before Sunday matinee that if she ever pitches behind Naomi's back again I "
        "log her straight onto Greg Okafor's open ledger. And here is my honest answer to your harder question: "
        "yes, part of my gut still wakes up at four AM wondering whether five equals without a billionaire can clear "
        "two hundred forty thousand pounds by June fifteenth. Still, the second we sacrifice Naomi Delgado to thaw "
        'my bank account, Alistair Finch wins the entire argument before we ever reach Scotland."'
    )
    script136 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - KITCHEN - MORNING",
        "",
        "FADE IN.",
        "",
        "7:45 AM EDT. Pale April sun crosses two stoneware coffee mugs and an unpacked Montreal duffel. Simone sits on a wooden stool in an oversized white linen shirt, sliding her lit phone cleanly across the oak counter toward Julian.",
        "",
        "SIMONE",
        f"""Before we touch toast, Julian, read what my agent forwarded at seven-thirty. Sent from Martha Rosen's office at eleven-forty-two last night: 'Hypothetical homecoming showcase, six prime evenings for Simone next week to lift St. Mark past ninety percent, thaw Clause Four director fees, and calm our bridge lenders ahead of Edinburgh.' Tell me straight under our rule, no hedging: did you know Martha was sending that behind Naomi Delgado's back? And look at me honestly when you answer the second half: with your own fees at zero and Finch swinging one hundred fifty grand at Scotland, do you actually believe five equals can raise two hundred forty thousand pounds without putting one star back on the poster? {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "deeply_grounded_homecoming_closeness -> razor_lucid_morning_reckoning", "knowledge_gained": "Read Martha's midnight email to her agent pitching a 6-evening solo homecoming blitz to thaw Clause Four fees"}, "Martha's midnight email triggered a sharp morning parity reckoning across the kitchen counter")}""",
        "",
        "Julian reads the forwarded email once without touching the screen, sets his mug squarely on the wood, and meets her unblinking gaze.",
        "",
        "JULIAN",
        "No, I had zero idea Martha emailed your agent at midnight, Simone, and if I had whispered one word to encourage it, my own Five-Lead Compact would ban me from Edinburgh's rehearsal floor for seventy-two hours. Call your agent right now and tell Martha flatly that Tuesday's four-and-four split stands untouched, and I will tell Martha to her face before Sunday matinee that if she ever pitches behind Naomi's back again I log her straight onto Greg Okafor's open ledger. And here is my honest answer to your harder question: yes, part of my gut still wakes up at four AM wondering whether five equals without a billionaire can clear two hundred forty thousand pounds by June fifteenth. Still, the second we sacrifice Naomi Delgado to thaw my bank account, Alistair Finch wins the entire argument before we ever reach Scotland.",
        "",
        "Silence holds clean across the sunlit kitchen for two steady beats. Slowly Simone picks up her phone, taps out a sharp two-line refusal to her agent, and hits send before setting it face-down.",
        "",
        "SIMONE",
        f"""Sent. 'Four and four as signed Tuesday, equal billing with Naomi Delgado, zero exceptions.' Look at how fast Martha slipped when her investor leaned on her, Julian. And thank you for admitting you wake up at four AM doubting the math too. I trust a man who tells me he is scared of June fifteenth way more than a director promising easy miracles. {sc("M", "person_or_agent", "npc_simone", 25, {"emotional": "razor_lucid_morning_reckoning -> steady_fierce_solidarity"}, "Simone shut down Martha's 6-evening blitz immediately and trusted Julian's unvarnished candor")}""",
        "",
        "She slides a buttered piece of toast onto his plate, one corner of her mouth lifting wryly.",
        "",
        "SIMONE",
        "Wait until Naomi Delgado chairs our Tuesday rehearsal at two PM, Julian. She is going to test whether I actually meant every word of that email, and you get to sit in Row Four with your mouth taped shut.",
    ])

    beat136 = {
        "turn_metadata": {
            "beat_id": 136,
            "scene_title": "Dawn Aftermath: Four Nights Each",
            "location_id": "simone_apartment",
            "in_world_timestamp": "2027-04-18T11:45:00Z",
            "in_world_day_label": "Sunday, Apr 18, 2027 | 7:45 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 30 minutes",
            "calendar_check": "Advances monotonically +9h 30m from Beat 135 (Sun Apr 18 02:15:00Z -> Sun Apr 18 11:45:00Z; 7:45 AM EDT in NYC).",
            "why_cut_here": "Pays off Beat 135's fade-to-black with razor-sharp HBO dawn reckoning colliding three live triggers (trg_offstage_parity_vow, trg_five_lead_deputy_rotation_compact, trg_transatlantic_coop_guild_charter) without softening a single real tension.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Simone demands unvarnished truth from Julian about Martha's midnight back-channel email and his real faith in their five-lead Co-Op math.",
                    "what_if_they_fail": "If Simone takes six evenings, Naomi's sovereignty fractures and the five-lead Edinburgh pact dies before Tuesday.",
                    "why_now": "7:45 AM Sunday dawn, right after Simone's agent forwarded Martha's 11:42 PM email and 48 hours before Naomi chairs Week One Deputy.",
                },
                "value_charge_flip": "morning_trust: tested_by_martha_midnight_email -> tempered_harder_through_honest_doubt",
                "active_opposition_and_clock": "Martha's panicked investor Ronald Weiss; Tuesday 2:00 PM joint rehearsal under Naomi's deputy gavel; Friday Moira MacLeod London inspection.",
                "someone_behaves_badly": "Martha Rosen tried a midnight back-channel email to Simone's agent to override Naomi Delgado's signed 4/4 split (callback to Beat 93's panic!).",
            },
            "core_problem": "IS: Financial terror under Clause Four tempted Martha to break the spirit of the 4/4 pact overnight, tempting Julian and Simone with an easy exit. SHOULD: Reject the shortcut completely while admitting real 4:00 AM fear of the June 15 gate honestly.",
            "pressure_and_dilemma": "Turning down six guaranteed Simone evenings keeps Julian's fees frozen longer and risks Week 22 staying below 90%, yet preserves the sole moral and ensemble foundation capable of surviving Edinburgh.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Tested cleanly at dawn: Simone asks a brutal direct question and Julian answers without director polish or evasion.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Martha tried to evade Clause Four's ongoing fee freeze via Simone's agent; Simone and Julian refuse to break the charter.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Both confront honestly how steep £240,000 by June 15 looks without star-billing shortcuts.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Directly protects Naomi Delgado's 4/4 split and warns Julian he must stay silent in Row Four Tuesday under Naomi's gavel.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Martha Rosen emailed her agent at 11:42 PM pitching six Simone evenings to thaw Clause Four",
                        "Julian had zero involvement and honestly wakes up at 4 AM doubting the £240K math yet refuses to betray Naomi",
                        "Her agent just sent Martha a flat refusal locking 4/4 parity",
                    ],
                    "falsely_believes": [
                        "Tuesday afternoon's joint technical check with Naomi Delgado will go smoothly once Naomi sees she refused Martha's pitch",
                    ],
                    "hides": [
                        "Sharp competitive pride bracing to stand beside Naomi on Beat 1's white spike tape for the first time since Naomi became co-lead",
                    ],
                    "must_not_know": [
                        "How sharply Naomi will challenge Simone's warmer pacing during Tuesday's Edinburgh twin-bill deck check",
                    ],
                    "nested_tom": [
                        "Simone believes Julian will genuinely keep his mouth shut in Row Four Tuesday even when sparks fly between two leads",
                    ],
                },
            },
            "cause_and_effect": "Martha's offscreen Beat 135 midnight email arrives at dawn on Grove Street -> Because of that, trg_offstage_parity_vow and trg_five_lead_deputy_rotation_compact collide cleanly at breakfast and Simone kills the 6-evening blitz -> Irreversible consequence: Both leads walk into Tuesday's rehearsal under Naomi's deputy gavel with real craft tension alive.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Explodes accusing Julian of conspiring with Martha, OR sighs romantically and ignores the email.",
                    "original_chosen_reaction": "Slides the phone cleanly across the oak counter, demands straight truth on both Martha's email and Julian's real doubt over £240K, then shuts Martha down in two crisp lines.",
                    "new_light_reframe": "Demonstrates mature, sharp HBO partnership where romance never dulls critical intelligence.",
                    "voice_fingerprint_check": "Crisp, clear-eyed Simone Baptiste voice ('I trust a man who tells me he is scared of June fifteenth').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp flare of anger at Martha's midnight relapse, balanced by quiet gratitude that Simone checked him straight instead of stewing.",
                    "whole_life_pressure": "Needs to confront Martha privately before Sunday matinee without triggering an ugly backstage blowup before curtain.",
                    "sensory_perceptions": {
                        "sight": "Sunlight cutting across Simone's glowing phone screen beside two stoneware mugs.",
                        "hearing": "Soft chime as Simone's refusal email shoots back to her agent.",
                        "touch_and_kinesthetics": "Warm ceramic mug steady beneath his fingertips.",
                        "smell": "Toasted sourdough and dark coffee.",
                        "taste": "Bitter black espresso.",
                    },
                    "triggered_memories": ["Beat 93 waking up at Grove Street to Naomi calling about Martha's 40% flash codes—recognizing Martha's panic signature instantly."],
                    "emotions": {
                        "surface_emotion": "frank_unsentimental_clarity",
                        "hidden_underlying_emotion": "real_4am_anxiety_about_june_15_tempered_by_deep_trust_in_simone",
                    },
                    "needs": ["Hold Martha to the Co-Op line cleanly and prepare to sit hands-off in Row Four Tuesday under Naomi's gavel"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Instinctive pride refusing to ever let her name be used to shrink another actress's earned billing.",
                    "whole_life_pressure": "Jet lag and six weeks of Montreal luggage waiting to be unpacked before evening.",
                    "sensory_perceptions": {
                        "sight": "Julian setting his mug down cleanly and looking straight into her eyes without dodging.",
                        "hearing": "West Village street sweepers humming four floors below.",
                        "touch_and_kinesthetics": "Crisp white linen sleeves pushed past her wrists.",
                        "smell": "Hot coffee and buttered toast.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 122 sliding her spare brass key across this exact counter refusing to pretend closeness erases hard math."],
                    "emotions": {
                        "surface_emotion": "cool_clear_eyed_steadiness",
                        "hidden_underlying_emotion": "warm_fierce_respect_for_julian_owning_his_4am_doubt",
                    },
                    "needs": ["Walk onto Beat 1's white spike tape Tuesday ready to meet Naomi Delgado peer to peer"],
                    "intentions": "Finish breakfast, unpack, and rest before Tuesday's two o'clock call.",
                    "internal_monologue": "Martha panicked again right on schedule, and Julian did not blink once. Tuesday at two Naomi holds the gavel on Beat One's tape; let us see what happens when two co-leads actually build one stage together.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp sting of embarrassment as Simone's two-line refusal lands in her inbox before nine AM.",
                    "whole_life_pressure": "Sunday matinee advance sits at 89.8%—two tenths shy of breaking the slide—and Ronald Weiss expects Monday's wire schedule.",
                    "sensory_perceptions": {
                        "sight": "Simone's agent's crisp reply sitting bold at the top of her phone screen.",
                        "hearing": "Coffee pot sputtering in her quiet apartment.",
                        "touch_and_kinesthetics": "Thumb pausing over her glasses frame.",
                        "smell": "Dark roast coffee.",
                        "taste": "Dry toast.",
                    },
                    "triggered_memories": ["Beat 94 tearing up her flash-code sheet in front of Greg Okafor."],
                    "emotions": {
                        "surface_emotion": "clipped_chastened_realism",
                        "hidden_underlying_emotion": "dread_over_ronald_weiss_capping_edinburgh_escrow_next_week",
                    },
                    "needs": ["Accept Simone's refusal cleanly and face Julian without making excuses"],
                    "intentions": "Drop the solo-evening push completely and brace for Ronald Weiss's Monday call.",
                    "internal_monologue": "Two lines from Simone's agent and I can already hear Julian's voice before he even walks into the lobby. Fine. Four and four it stays. Now pray Naomi's Wednesday matinee breaks ninety before London trades print our freeze.",
                    "offscreen_activity": "Receives Simone's flat refusal of the six-evening showcase, drops the proposal immediately, and prepares for Week 22 under the locked 4/4 co-lead split.",
                },
            ],
        },
        "screenplay_beat": {"script": script136},
        "player_handoff": {
            "active_dilemma": "Simone shut down Martha's midnight six-evening bypass cleanly—now Tuesday arrives for Simone's first day back on Beat 1's worn white spike tape with Naomi Delgado chairing the rehearsal room as Week One Rotating Lead Deputy.",
            "prompt": "Take your silent seat in Row Four Tuesday at 2:00 PM EDT with your corner-signed notebook shut as Simone and Naomi clash live over pacing and diagonal geometry under trg_five_lead_deputy_rotation_compact.",
        },
    }

    return [(p133, beat133), (p134, beat134), (p135, beat135), (p136, beat136)]


def build_chunk_11_part_c() -> list[tuple[str, dict[str, Any]]]:
    """Beats 137-140: Two Leads on White Spike Tape, 90.6% & Trade Ambush, Moira MacLeod Inspects Bare Boards, The May Fifteenth Gate (Plants New Trigger #2)."""

    # =========================================================================
    # BEAT 137: Tue Apr 20, 2027 - 18:10:00Z (+2d 6h 25m from Beat 136)
    # St. Mark Rehearsal Stage (Beat 1's worn white spike tape!) - NYC (2:10 PM EDT).
    # LIVE TEST OF trg_five_lead_deputy_rotation_compact!
    # Naomi Delgado chairs Week One Rotating Lead Deputy! Simone returns from
    # Montreal and genuinely clashes with Naomi over diagonal timing for the
    # shared Edinburgh twin-bill deck! Both glance at Row Four; Julian refuses
    # to break the tie (honoring the 72-hour suspension rail), pushing them into
    # an electrifying peer-to-peer breakthrough on Beat 1's exact tape!
    # =========================================================================
    p137 = (
        "Two days later on Tuesday afternoon, April 20, at 2:10 PM EDT inside St. Mark's bright work-lit auditorium "
        "during Simone's first joint rehearsal back from Montreal alongside Naomi Delgado, Rafael, and Claire while "
        "Daniel listens on speaker from London over his modular deck grid, genuine high-craft friction snaps across "
        "Beat One's worn white spike tape as Week One Rotating Lead Deputy Naomi Delgado calls hold on Simone's "
        "warmer porch pacing to test Edinburgh's shared diagonal rail mark. When Simone bristles sharply at being "
        "clocked like a subway schedule and both co-leads look straight down into Row Four expecting me to break the "
        "tie, I keep Hannah's corner-signed stitched notebook closed across my knee, refuse to step onto the boards "
        "under our seventy-two-hour suspension rail, and throw full authorship cleanly back onto the tape: "
        '"Do not look at Row Four for a referee, both of you, because under the compact we signed with Greg and '
        "Gareth, one tie-breaking note from me suspends my Edinburgh floor badge for seventy-two hours. Naomi holds "
        "the Week One Deputy gavel today, Simone owns her four nights on that porch, and Rafael has to survive both "
        "of you without losing his knees. Claire is holding the open minutes pen; solve the three-foot rail mark "
        'between the two of you right on Beat One\'s white spike tape without asking a director to pick a winner."'
    )
    script137 = "\n".join([
        "INT. ST. MARK REPERTORY - REHEARSAL STAGE - AFTERNOON",
        "",
        "2:10 PM EDT. Bright work-lights wash Beat One's scuffed white spike tape and a taped chalk outline of Edinburgh's tighter rotating deck. Naomi Delgado lowers her script sharply beside Rafael as Simone stops mid-cross.",
        "",
        "NAOMI",
        "Hold there, Claire. Simone, when you float two extra beats by the window frame before hitting the diagonal, Rafael hits the narrow Edinburgh rail mark late and loses his sightline for Act Two's turn.",
        "",
        "Simone exhales one crisp, impatient breath, stepping cleanly onto the worn white tape with cool pride.",
        "",
        "SIMONE",
        f"""I spent six weeks shooting snow exteriors, Naomi, not forgetting how to hold a three-count silence on my own porch. You are clocking my breath like a subway dispatcher just because your version cuts straight into the doorframe! {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "steady_fierce_solidarity -> sharp_competitive_craft_friction"}, "Simone bristled genuinely when Naomi called hold on her warmer porch pacing under the deputy gavel")}""",
        "",
        "RAFAEL",
        "Hey, both of you take half a breath before we tear the clapboard off the deck. Julian, you sat through three months of both rhythms; tell us which rail mark keeps the porch alive on a smaller Scottish stage.",
        "",
        "Both Simone and Naomi glance simultaneously toward Row Four. Julian keeps his corner-signed stitched notebook shut flat on his knee without leaning forward.",
        "",
        "JULIAN",
        "Do not look at Row Four for a referee, both of you, because under the compact we signed with Greg and Gareth, one tie-breaking note from me suspends my Edinburgh floor badge for seventy-two hours. Naomi holds the Week One Deputy gavel today, Simone owns her four nights on that porch, and Rafael has to survive both of you without losing his knees. Claire is holding the open minutes pen; solve the three-foot rail mark between the two of you right on Beat One's white spike tape without asking a director to pick a winner.",
        "",
        "Silence settles taut over the taped deck for three full beats. Naomi looks down at the chalked Edinburgh arc, then straight across at Simone, dropping every hint of territorial armor.",
        "",
        "NAOMI",
        f"""Fine. No referee. Listen, Simone: I am not asking you to play my frost. Keep your two warm beats by the window; just let Rafael plant his left boot six inches upstage of the chalk arc so my sharper angle AND your slower turn hit the exact same lighting spill without rewiring Scotland. {sc("M", "person_or_agent", "npc_naomi", 50, {"emotional": "earned_vigilant_partnership -> sharp_generous_deputy_command"}, "Naomi stepped up cleanly as Week One Deputy and designed a shared lighting-spill solution preserving both actresses' distinct rhythms")}""",
        "",
        "Simone studies the chalked arc for one keen second, then lets out a dry, genuine laugh of craft recognition.",
        "",
        "SIMONE",
        f"""Six inches upstage lets Rafael pivot into my warmth on Thursday AND slam into your frost on Wednesday without moving a single Edinburgh lamp. Fair play, Deputy Delgado. Log that mark in ink, Claire. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "sharp_competitive_craft_friction -> genuine_peer_craft_respect"}, "Simone recognized Naomi's superior spatial geometry and ratified the shared Edinburgh mark cleanly")}""",
        "",
        "DANIEL (V.O.)",
        "Wait, that six-inch upstage pivot just shaved two hundred pounds of custom rail rigging off my London blueprint! Claire, send me the tape measurements before five!",
        "",
        "CLAIRE",
        "Logged on open Equity minutes at two-eighteen PM: shared pivot discovered jointly by Naomi Delgado and Simone Baptiste, zero director tie-break.",
    ])

    beat137 = {
        "turn_metadata": {
            "beat_id": 137,
            "scene_title": "Two Leads on White Spike Tape",
            "location_id": "st_mark_rehearsal_stage",
            "in_world_timestamp": "2027-04-20T18:10:00Z",
            "in_world_day_label": "Tuesday, Apr 20, 2027 | 2:10 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 6 hours 25 minutes",
            "calendar_check": "Advances monotonically +2d 6h 25m from Beat 136 (Sun Apr 18 11:45:00Z -> Tue Apr 20 18:10:00Z; 2:10 PM EDT NYC).",
            "why_cut_here": "Tests trg_five_lead_deputy_rotation_compact live with genuine friction between Simone and Naomi on Beat 1's worn white spike tape; Julian refuses to arbitrate from Row Four, triggering an authentic ensemble breakthrough that also improves Daniel's Edinburgh modular deck.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Naomi wants her Week One Deputy call respected on Edinburgh's tight chalk arc; Simone refuses to flatten her distinct porch rhythm; Rafael wants one physical mark that protects both shows.",
                    "what_if_they_fail": "If Julian steps in to pick a winner, he triggers his own 72-hour suspension and proves Harriet Benton's fear that five equals cannot self-govern.",
                    "why_now": "First joint rehearsal after Simone's Montreal return, 24 hours before Wednesday matinee and 72 hours before Moira MacLeod inspects Royal Court.",
                },
                "value_charge_flip": "dual_lead_cohesion: sharp_ego_clash -> authentic_shared_craft_breakthrough",
                "active_opposition_and_clock": "72-hour floor-suspension rail; Clause Four ongoing zero-fee freeze; Alistair Finch's impending London trade leak.",
                "someone_behaves_badly": "Simone briefly snaps at Naomi ('clocking my breath like a subway dispatcher') before swallowing her pride when Naomi offers a genuinely smarter spatial fix.",
            },
            "core_problem": "IS: Putting two sovereign Broadway leads onto one tight Scottish deck triggers real territorial sparks. SHOULD: Julian holds hands-off discipline in Row Four so shared ensemble craft solves what autocratic refereeing would break.",
            "pressure_and_dilemma": "Intervening would end the awkward silence in five seconds while destroying Naomi's deputy legitimacy; staying silent risks an ugly blowup yet unlocks genuine creative flow.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Onstage rehearsal room; Julian shows zero personal favoritism toward Simone in front of Naomi and Rafael.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Open-minutes rehearsal discipline holds cleanly while Clause Four's fee freeze waits on Week 22's box-office close.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Naomi and Simone's six-inch pivot directly cuts £200 of custom rigging off Daniel's modular Edinburgh deck.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "First live operational test: Naomi chairs Week One Deputy, Julian refuses to break the tie under the 72-hour rail, and both co-leads ratify the fix cleanly.",
                },
            ],
            "who_knows_what": {
                "npc_naomi": {
                    "knows": [
                        "Julian refused to favor Simone from Row Four even when Simone snapped at her",
                        "Simone accepted Naomi's six-inch upstage pivot peer to peer with zero lingering frost",
                    ],
                    "falsely_believes": [
                        "Tomorrow's Wednesday matinee will pass without any press ambush from London",
                    ],
                    "hides": [
                        "Rare, bright exhilaration realizing she and Simone just elevated the play beyond what either built alone",
                    ],
                    "must_not_know": [
                        "That Alistair Finch's London trade story on St. Mark's Clause Four freeze hits online tomorrow afternoon",
                    ],
                    "nested_tom": [
                        "Naomi believes Julian's refusal to play referee today sealed trust across the entire Broadway cast",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "Naomi Delgado earned every inch of her Week One Deputy gavel and found a spatial fix that protected Simone's warmer pacing",
                        "Julian treated her with complete professional neutrality onstage",
                    ],
                    "falsely_believes": [
                        "Martha's nervous bridge investor will settle down once tomorrow's matinee crosses ninety percent",
                    ],
                    "hides": [
                        "Quiet relief realizing she does not have to shrink or fight Naomi to keep her own voice on Beat 1's tape",
                    ],
                    "must_not_know": [
                        "That Ronald Weiss is about to slap a £45,000 cap on Broadway's Edinburgh escrow contribution tomorrow afternoon",
                    ],
                    "nested_tom": [
                        "Simone believes Naomi and Hannah Doyle are going to spark like flint and steel in Scotland—in the best possible way",
                    ],
                },
            },
            "cause_and_effect": "Following Beat 136's dawn commitment to 4/4 parity, Simone steps back onto Beat 1's worn tape under Naomi's deputy gavel -> Because of that, real pacing friction flares and Julian honors the 72-hour tie-break ban -> Irreversible consequence: Naomi and Simone forge a shared six-inch upstage pivot cutting Edinburgh rigging costs and cementing dual-lead sovereignty.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Either acts saintly with zero ego or storms off stage in a diva meltdown.",
                    "original_chosen_reaction": "Snaps sharply in honest craft pride, then instantly laughs and credits 'Deputy Delgado' the second Naomi's spatial geometry proves genuinely smarter.",
                    "new_light_reframe": "Shows authentic professional greatness rooted in shared flow rather than ego protection.",
                    "voice_fingerprint_check": "Sharp, generous, unsentimental Simone cadence ('clocking my breath like a subway dispatcher... Fair play, Deputy Delgado').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Instant muscular stillness keeping his notebook shut in Row Four as real creative flow ignites onstage without him.",
                    "whole_life_pressure": "Booked another lean Thursday night economy flight to London to meet Moira MacLeod Friday afternoon.",
                    "sensory_perceptions": {
                        "sight": "Chalk arc of Edinburgh's smaller deck intersecting Beat 1's scuffed white spike tape.",
                        "hearing": "Daniel cheering over speaker from London about cutting rigging costs.",
                        "touch_and_kinesthetics": "Closed cloth spine of Hannah's signed notebook resting calm on his knee.",
                        "smell": "Chalk dust and warm theater pine.",
                        "taste": "Plain tap water.",
                    },
                    "triggered_memories": ["Beat 118 staying silent in Row Four while Hannah and Callum invented the sideways chair in Chelsea."],
                    "emotions": {
                        "surface_emotion": "quiet_grounded_stillness",
                        "hidden_underlying_emotion": "deep_earned_joy_watching_two_leads_build_something_he_never_could_have_forced",
                    },
                    "needs": ["Protect tomorrow's matinee momentum and prepare for Finch's promised trade strike"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp focus turning a territorial flashpoint into pure architectural stagecraft.",
                    "whole_life_pressure": "Takes Wednesday matinee tomorrow under live Week 22 box-office pressure.",
                    "sensory_perceptions": {
                        "sight": "Rafael's boot testing the exact six-inch upstage mark between both lighting cones.",
                        "hearing": "Simone calling her 'Deputy Delgado' with zero sting left.",
                        "touch_and_kinesthetics": "Warmth easing across her shoulders as she lowers her prompt-book.",
                        "smell": "Stage chalk and coffee.",
                        "taste": "Mint lozenge.",
                    },
                    "triggered_memories": ["Beat 69 finding her diagonal doorframe mark opposite Rafael on this exact floor."],
                    "emotions": {
                        "surface_emotion": "crisp_satisfied_command",
                        "hidden_underlying_emotion": "genuine_camaraderie_with_simone_at_last",
                    },
                    "needs": ["Deliver a blistering Wednesday matinee tomorrow to lift Week 22 back over 90%"],
                    "intentions": "Run the six-inch pivot once clean with Rafael before breaking for evening half-hour.",
                    "internal_monologue": "She snapped, Julian kept his mouth shut, and ten seconds later we fixed both plays on one chalk line. Tomorrow afternoon I put ninety-point-six on Martha's board myself.",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Competitive spark melting cleanly into genuine artistic flow the moment Naomi honors her warmer pacing.",
                    "whole_life_pressure": "Returns to her first Broadway evening performance Thursday night under the 4/4 split.",
                    "sensory_perceptions": {
                        "sight": "Julian sitting completely relaxed in Row Four with his closed notebook.",
                        "hearing": "Claire's black pen scratching cleanly across the open minutes ledger.",
                        "touch_and_kinesthetics": "Familiar worn tape solid under her sneakers.",
                        "smell": "Old Broadway cedar and warm stage lamps.",
                        "taste": "Cool water.",
                    },
                    "triggered_memories": ["Beat 1 standing on this exact white spike tape snapping at Julian over a brass lighter."],
                    "emotions": {
                        "surface_emotion": "bright_wry_respect",
                        "hidden_underlying_emotion": "exhilarated_anticipation_for_thursday_night_and_scotland",
                    },
                    "needs": ["Lock the six-inch pivot with Rafael so Thursday night's return sings effortlessly"],
                    "intentions": "Step back onto the window mark and test the new geometry live.",
                    "internal_monologue": "Okay, Naomi Delgado is the real thing. She did not flatten my beat; she widened the floor for both of us. And look at Julian sitting back there smiling without touching a single cue.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_owen",
                    "entity_type": "human",
                    "unconscious_effects": "Dry Fleet Street nose instantly spotting Alistair Finch's PR fingerprints on a fresh London trade blog draft.",
                    "whole_life_pressure": "Filing his midweek arts brief by 6:00 PM London time.",
                    "sensory_perceptions": {
                        "sight": "London StageWire advance proof titled 'Transatlantic Co-Op Freezes Director Pay Amid Edinburgh Funding Crunch.'",
                        "hearing": "London Bridge newsroom phones humming.",
                        "touch_and_kinesthetics": "Pen tapping once against his desk mug.",
                        "smell": "Newsroom espresso and wet wool.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Beat 102 realizing Alistair Finch tried to use him with a cropped Donmar memo."],
                    "emotions": {
                        "surface_emotion": "unsentimental_journalistic_alertness",
                        "hidden_underlying_emotion": "dry_amusement_at_finch_recycling_entry_02b_again",
                    },
                    "needs": ["Call Nadia Osei in New York to cross-check St. Mark's Wednesday matinee figures before tomorrow afternoon"],
                    "intentions": "Ring Nadia and Julian tomorrow once the trade blog goes live so both sides stay strictly on the record.",
                    "internal_monologue": "Finch's PR shop just fed a trade blog St. Mark's Clause Four fee freeze alongside another whisper about Entry Zero-Two-B. Time to ring Nadia Osei tomorrow afternoon and get the actual numbers.",
                    "offscreen_activity": "Intercepts a London trade blog's pre-publication draft leaking St. Mark's Clause Four freeze and prepares to contact Nadia Osei and Julian tomorrow.",
                },
            ],
        },
        "screenplay_beat": {"script": script137},
        "player_handoff": {
            "active_dilemma": "Naomi and Simone just conquered Beat 1's white spike tape peer to peer—now Wednesday afternoon arrives with Naomi's matinee hitting 90.6% right as Finch's London trade leak and Ronald Weiss's investor cap collide.",
            "prompt": "Meet Martha, Nadia Osei, and Owen Pritchard on speaker in St. Mark's mezzanine Wednesday at 4:45 PM EDT when Weiss demands a private personal guarantee to lift his £45,000 Edinburgh escrow cap.",
        },
    }

    # =========================================================================
    # BEAT 138: Wed Apr 21, 2027 - 20:45:00Z (+1d 2h 35m from Beat 137)
    # St. Mark Mezzanine Lounge, NYC (4:45 PM EDT / 9:45 PM BST London).
    # YES-BUT-WORSE REVERSAL!
    # YES: Naomi Delgado & Rafael just pushed Wednesday matinee to 90.6%!
    # BUT WORSE: A London trade blog just published Finch's leaked story on
    # Clause Four's zero-fee freeze + Entry 02-B calling the Co-Op "insolvent,"
    # spooking Martha's bridge investor Ronald Weiss into capping St. Mark's
    # Edinburgh escrow share at £45,000 UNLESS Julian signs a quiet personal
    # side-guarantee! Julian refuses to fake solvency while illiquid until May!
    # =========================================================================
    p138 = (
        "Twenty-six hours later on Wednesday afternoon, April 21, at 4:45 PM EDT inside St. Mark's mezzanine lounge "
        "minutes after Naomi Delgado and Rafael close a blistering Wednesday matinee at ninety-point-six percent "
        "capacity, breaking Broadway's two-week sub-ninety slide cleanly on their own craft, I sit across from Martha "
        "Rosen and New York Times reporter Nadia Osei with Owen Pritchard and Tessa Byrne connected on speaker from "
        "London as a fresh London StageWire trade hit lands simultaneously in both cities leaking Clause Four's "
        "zero-fee freeze, recycling Entry Zero-Two-B and File Forty-Four-B gossip, and branding our Co-Op effectively "
        "insolvent ahead of Edinburgh. When Martha slides bridge investor Ronald Weiss's furious four-thirty email "
        "across the walnut table capping St. Mark's Edinburgh escrow contribution at forty-five thousand pounds unless "
        "I sign a quiet personal side-guarantee off the books tonight, I push Weiss's side-guarantee straight back "
        "unmarked in front of both journalists and answer plain on the record: "
        '"Put this straight into both notebooks, Nadia and Owen: yes, Clause Four froze my director fees and Martha\'s '
        "producer fees Sunday night after two eighty-nine-percent weeks, and yes, Naomi Delgado and Rafael just drove "
        "Wednesday matinee straight back up to ninety-point-six percent with zero discounts and zero demotions. Tell "
        "London StageWire that an open-ledger guild charter doing exactly what its union signatories wrote in March is "
        "not insolvency; it is why cast payroll never missed a nickel. And Martha, send Ronald Weiss a crisp answer "
        "from me right now: my thirty-five thousand pounds of savings sit locked in Chelsea recoupment until late May "
        "and my Broadway fees are frozen at zero, so I will not sign a dishonest personal side-guarantee pretending "
        "to hold cash I do not own. Accept his forty-five-thousand-pound cap in daylight, fly me to London tomorrow "
        'night, and we face Moira MacLeod Friday with zero fake paper."'
    )
    script138 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - LATE AFTERNOON",
        "",
        "4:45 PM EDT. Late afternoon light cuts across the walnut table. Martha Rosen lays a printed email from bridge investor Ronald Weiss beside Nadia Osei's open spiral pad as Owen Pritchard and Tessa Byrne speak live from London.",
        "",
        "NADIA",
        "Naomi Delgado and Rafael just hit ninety-point-six percent on a Wednesday matinee, Martha, breaking your two-week dip cleanly. Still, London StageWire went live twenty minutes ago claiming your Co-Op froze director pay out of creeping insolvency and whispering about Entry Zero-Two-B again to spook Edinburgh sponsors.",
        "",
        "OWEN (V.O.)",
        "Alistair Finch's Mayfair PR stringer sent that exact trade draft around Fleet Street at lunch, Julian. I am not running anonymous panic, yet Moira MacLeod's patronage chair in Edinburgh already forwarded the link straight to Tessa's board chair.",
        "",
        "Martha taps Ronald Weiss's email sharply against the walnut, her voice tight and urgent.",
        "",
        "MARTHA",
        f"""Worse than Fleet Street: my domestic bridge investor Ronald Weiss read that StageWire headline ten minutes ago and capped St. Mark's Edinburgh touring escrow at forty-five thousand pounds flat, thirty-five thousand below our planned Broadway share! He says he lifts the cap tonight ONLY if you sign a quiet personal indemnity guarantee backing the difference off the union ledger, Julian! {sc("W", "grp_production_equity", "grp_production_equity", 75, {"resources": "weiss_capped_st_mark_edinburgh_escrow_at_45k_after_stagewire_clause_four_leak_creating_35k_new_shortfall"}, "Finch's StageWire leak spooked Martha's investor Ronald Weiss into capping St. Mark's Edinburgh escrow at £45,000")}""",
        "",
        "Julian slides Weiss's unsigned indemnity sheet smoothly back across the walnut grain without picking up a pen.",
        "",
        "JULIAN",
        "Put this straight into both notebooks, Nadia and Owen: yes, Clause Four froze my director fees and Martha's producer fees Sunday night after two eighty-nine-percent weeks, and yes, Naomi Delgado and Rafael just drove Wednesday matinee straight back up to ninety-point-six percent with zero discounts and zero demotions. Tell London StageWire that an open-ledger guild charter doing exactly what its union signatories wrote in March is not insolvency; it is why cast payroll never missed a nickel. And Martha, send Ronald Weiss a crisp answer from me right now: my thirty-five thousand pounds of savings sit locked in Chelsea recoupment until late May and my Broadway fees are frozen at zero, so I will not sign a dishonest personal side-guarantee pretending to hold cash I do not own. Accept his forty-five-thousand-pound cap in daylight, fly me to London tomorrow night, and we face Moira MacLeod Friday with zero fake paper.",
        "",
        "Nadia Osei stops writing for one crisp beat, eyeing Julian with unmistakable journalistic respect.",
        "",
        "NADIA",
        f"""Turning down an off-book investor indemnity straight on the record while admitting you are personally broke until May recoupment? That kills StageWire's insolvency spin dead in New York tomorrow morning, Julian. {sc("M", "person_or_agent", "npc_nadia", 50, {"emotional": "sharp_verified_conviction -> energized_investigative_clarity", "knowledge_gained": "Learned Julian's £35K savings are locked until May and he refused Weiss's off-book personal guarantee on the record"}, "Nadia learned Julian's true illiquidity and saw him refuse dishonest off-book paper in broad daylight")}""",
        "",
        "TESSA (V.O.)",
        "Honest paper still leaves us bleeding thirty-five thousand pounds deeper right before Moira MacLeod and Harriet Benton walk onto our bare boards Friday at three PM, Julian. Pack your wool coat; Friday afternoon decides whether we keep the Royal Lyceum.",
        "",
        "MARTHA",
        f"""Fine! Zero fake guarantees! I am logging Weiss's forty-five-thousand-pound cap straight onto the open Co-Op sheet, and Simone takes her first Thursday night back tomorrow with ninety-one percent already in the box! {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "clipped_chastened_realism -> fierce_clear_eyed_grit"}, "Martha accepted Julian's refusal of off-book paper and rallied behind St. Mark's 90.6% recovery")}""",
    ])

    beat138 = {
        "turn_metadata": {
            "beat_id": 138,
            "scene_title": "Ninety Point Six and the Trade Ambush",
            "location_id": "st_mark_mezzanine_lounge",
            "in_world_timestamp": "2027-04-21T20:45:00Z",
            "in_world_day_label": "Wednesday, Apr 21, 2027 | 4:45 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 2 hours 35 minutes",
            "calendar_check": "Advances monotonically +1d 2h 35m from Beat 137 (Tue Apr 20 18:10:00Z -> Wed Apr 21 20:45:00Z; 4:45 PM EDT NYC / 9:45 PM BST London).",
            "why_cut_here": "Executes a classic prestige-drama 'yes, but worse' turn: Naomi breaks the sub-90% slide at 90.6%, yet Alistair Finch's StageWire leak spooks Ronald Weiss into capping Broadway's Edinburgh escrow at £45K unless Julian signs a dishonest off-book guarantee.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Martha wants Julian to sign Weiss's off-book personal guarantee to preserve £35K of Edinburgh escrow; Julian refuses dishonest paper on the record before Nadia and Owen.",
                    "what_if_they_fail": "Accepting Weiss's £45K cap cuts another £35K out of the Edinburgh pool 48 hours before Moira MacLeod's Friday London inspection.",
                    "why_now": "StageWire just published Finch's leak twenty minutes ago right as Naomi's 90.6% matinee closed.",
                },
                "value_charge_flip": "broadway_recovery: 90_6pct_relief -> hit_by_stagewire_leak_and_35k_weiss_escrow_cap",
                "active_opposition_and_clock": "Finch's StageWire leak circulating to EIF's patronage chair; Weiss's £45K escrow cap; Moira MacLeod's Friday 3:00 PM London inspection.",
                "someone_behaves_badly": "Finch's PR stringer recycles Entry 02-B and Clause Four as 'insolvency,' and Ronald Weiss tries to extort a secret off-ledger personal indemnity.",
            },
            "core_problem": "IS: Telling the unvarnished truth about Clause Four and Julian's locked £35K kills the press spin yet costs £35,000 in immediate Broadway touring escrow. SHOULD: Never poison the open-ledger Co-Op with fake off-book guarantees.",
            "pressure_and_dilemma": "Sign a fraudulent personal guarantee while illiquid to keep £80K from New York, OR tell the truth in front of two reporters and walk into Moira MacLeod's Friday inspection £35,000 leaner.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone prepares for Thursday's 4/4 return evening (already 91% booked) before Julian flies overnight to London.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Naomi's 90.6% starts the clock back toward thawing Clause Four while Julian refuses an off-ledger side guarantee that would betray the Charter's open-book invariant.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Weiss's £45K cap compounds Finch's £85K UK sponsor loss directly ahead of Moira MacLeod's Friday inspection.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Naomi's 90.6% matinee validates her earned sovereignty under the 4/4 split without needing solo-star stunts.",
                },
            ],
            "who_knows_what": {
                "npc_nadia": {
                    "knows": [
                        "Julian's £35,000 personal savings remain locked in Royal Court recoupment until late May",
                        "Julian refused Ronald Weiss's off-book personal guarantee on the record",
                        "Naomi Delgado and Rafael lifted Wednesday matinee to 90.6% with zero discounts",
                    ],
                    "falsely_believes": [
                        "Publishing a sharp counter-dispatch tomorrow will calm Edinburgh's patronage committee automatically",
                    ],
                    "hides": [
                        "Genuine admiration realizing Julian's integrity actually holds even when he is broke",
                    ],
                    "must_not_know": [
                        "That Edinburgh's patronage chair is already demanding an interim May 15 solvency gate before June 15",
                    ],
                    "nested_tom": [
                        "Nadia believes Owen Pritchard is already digging into who fed StageWire the Clause Four draft",
                    ],
                },
                "npc_owen": {
                    "knows": [
                        "Alistair Finch's Mayfair PR stringer shopped the Clause Four freeze around Fleet Street at lunch",
                        "Moira MacLeod's patronage chair forwarded the StageWire link straight to Sir Malcolm Aldridge",
                    ],
                    "falsely_believes": [
                        "Kenneth Hargrave has stayed completely out of London's Edinburgh patronage fight",
                    ],
                    "hides": [
                        "Quiet journalist's itch to investigate Finch's Caledonian Arts Trust exclusivity clauses",
                    ],
                    "must_not_know": [
                        "That Kenneth Hargrave's solicitor just obtained the unauthorized Caledonian sponsorship addendum",
                    ],
                    "nested_tom": [
                        "Owen believes Finch is playing far harder for August Edinburgh than any normal October West End producer should",
                    ],
                },
            },
            "cause_and_effect": "After Beat 137's rehearsal breakthrough, Naomi pushes Wednesday matinee to 90.6% -> Because of that, Finch drops his StageWire leak anyway, spooking Ronald Weiss into capping Broadway escrow at £45K -> Irreversible consequence: Julian refuses off-book paper in front of Nadia and Owen and flies to London £35,000 shorter for Moira's Friday inspection.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Fights Julian angrily for ten minutes trying to force him to sign Weiss's guarantee.",
                    "original_chosen_reaction": "Registers instantly that Julian is literally broke until May, accepts zero fake paper cleanly, and pivots immediately to Simone's 91% Thursday advance.",
                    "new_light_reframe": "Shows Martha's growth from Season 1 producer panic into tough, clear-eyed Co-Op partnership.",
                    "voice_fingerprint_check": "Brisk, unsentimental New York producer grit ('Zero fake guarantees! I am logging Weiss's forty-five-thousand-pound cap straight onto the open Co-Op sheet').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-headed stubbornness refusing to stain an honest ledger with fake collateral even as the financial vise tightens.",
                    "whole_life_pressure": "Flying overnight to Heathrow after Simone's Thursday evening return curtain so he does not miss her first night back on Forty-Fourth Street.",
                    "sensory_perceptions": {
                        "sight": "Weiss's printed indemnity clause sliding cleanly across polished walnut.",
                        "hearing": "Owen Pritchard's crisp Fleet Street tone crackling from London.",
                        "touch_and_kinesthetics": "Dry cool wood under his fingertips.",
                        "smell": "Afternoon espresso and ink.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 42 deeding the brass lighter into File 44-B—watching Finch's stringer still try to wave old smoke five months later."],
                    "emotions": {
                        "surface_emotion": "stark_unbending_candor",
                        "hidden_underlying_emotion": "grave_awareness_of_the_widening_edinburgh_funding_hole",
                    },
                    "needs": ["Face Moira MacLeod and Harriet Benton in London Friday with open books and a concrete path to save the Lyceum slot"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nadia",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp satisfaction seeing her Season 1-2 reporting validated by real live sacrifice.",
                    "whole_life_pressure": "Arts desk deadline hits 7:00 PM tonight for Thursday morning's digital edition.",
                    "sensory_perceptions": {
                        "sight": "Julian pushing Weiss's sheet away without even blinking toward her recorder.",
                        "hearing": "Martha snapping the cap straight onto the open Co-Op spreadsheet.",
                        "touch_and_kinesthetics": "Spiral notebook balanced firmly on her knee.",
                        "smell": "Warm coffee and rain clearing outside.",
                        "taste": "Sparkling water.",
                    },
                    "triggered_memories": ["Beat 43 listening to Julian dismantle his own myth on tape—seeing the exact same honesty now when money is actually gone."],
                    "emotions": {
                        "surface_emotion": "crisp_investigative_energy",
                        "hidden_underlying_emotion": "deep_professional_respect_for_this_company",
                    },
                    "needs": ["File an airtight morning column putting St. Mark's 90.6% recovery and open Clause Four governance on the record"],
                    "intentions": "Confirm two final decimals with Claire and file before seven.",
                    "internal_monologue": "Thirty-five thousand locked in London, Broadway fees at zero, and he still refuses an off-book investor indemnity right in front of two reporters. Wait until Finch reads the Times tomorrow morning.",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Relief mixed with tight arithmetic anxiety as she drops the illusion of secret cushions for good.",
                    "whole_life_pressure": "Must dial into Royal Court's boardroom Friday at 12:20 PM New York time opposite Moira MacLeod.",
                    "sensory_perceptions": {
                        "sight": "90.6% stamped bold on Claire's matinee tally beside 91% Thursday advance.",
                        "hearing": "Tessa warning from London that Friday afternoon decides the Lyceum.",
                        "touch_and_kinesthetics": "Warm pen cap clicked securely shut.",
                        "smell": "Paper toner.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Beat 126 warning Tessa and Daniel that Clause Four would draw real blood."],
                    "emotions": {
                        "surface_emotion": "tough_unsentimental_resolve",
                        "hidden_underlying_emotion": "fierce_loyalty_to_the_company_they_built",
                    },
                    "needs": ["Hold Thursday through Sunday above 90% and fight beside Tessa in Friday's boardroom call"],
                    "intentions": "Send Weiss his refusal email immediately and prep Friday's open escrow table.",
                    "internal_monologue": "Forty-five grand capped out of New York, zero fake paper, and ninety-one percent booked for Simone's return tomorrow. Let Moira MacLeod look at real honest books Friday.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_moira",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp frustration watching her corporate patronage chair wave Alistair Finch's £150K Hargrave bid and the StageWire leak across her Edinburgh desk.",
                    "whole_life_pressure": "Boarded the 10:00 AM East Coast train to London tomorrow with a strict mandate from her chairman to inspect Royal Court's finances before May.",
                    "sensory_perceptions": {
                        "sight": "Printed copy of StageWire's Clause Four leak clipped to Alistair Finch's £150K Lyceum proposal.",
                        "hearing": "Edinburgh rain rattling tall Princes Street windows.",
                        "touch_and_kinesthetics": "Heavy festival binder tucked neatly into her leather satchel.",
                        "smell": "Wet wool and black tea.",
                        "taste": "Bitter breakfast tea.",
                    },
                    "triggered_memories": ["Promising Tessa Byrne in March that Edinburgh still belonged to real work, not West End cheque books."],
                    "emotions": {
                        "surface_emotion": "grim_scottish_pragmatism",
                        "hidden_underlying_emotion": "determination_to_give_royal_court_one_fair_but_brutal_solvency_gate",
                    },
                    "needs": ["Inspect Royal Court's bare stage and ledger in person Friday with Harriet Benton"],
                    "intentions": "Demand a real interim May solvency checkpoint if Julian wants to keep the Lyceum slot out of Finch's hands.",
                    "internal_monologue": "My chairman just handed me StageWire's headline right beside Alistair Finch's hundred-fifty-thousand-pound cheque. If Julian and Tessa want the Royal Lyceum, Friday afternoon they have to give me hard interim escrow dates I can defend.",
                    "offscreen_activity": "Receives StageWire's Clause Four leak from EIF's patronage chair and prepares an interim May solvency ultimatum ahead of Friday's London inspection.",
                },
            ],
        },
        "screenplay_beat": {"script": script138},
        "player_handoff": {
            "active_dilemma": "Naomi hit 90.6% yet Finch's StageWire leak spooked Weiss into capping Broadway's Edinburgh escrow at £45K—now Julian flies to London to meet Moira MacLeod and Harriet Benton on Royal Court's bare boards Friday.",
            "prompt": "Stand on Royal Court's stripped £13,000 bare timber Friday at 3:00 PM BST as Moira MacLeod and Harriet Benton walk the floor beside Hannah Doyle and Callum Reid.",
        },
    }

    # =========================================================================
    # BEAT 139: Fri Apr 23, 2027 - 14:00:00Z (+1d 17h 15m from Beat 138)
    # Royal Court Downstairs Stage, London (3:00 PM BST).
    # MOIRA MACLEOD IN PERSON ON TESSA'S STRIPPED £13K BARE TIMBER!
    # Moira and Harriet inspect Callum's sideways chair and Daniel's modular
    # twin-bill deck (with Naomi & Simone's 6-inch upstage pivot chalked!).
    # Moira loves the bare-boards craft—yet delivers brutal Scottish reality:
    # Finch's £150K Lyceum bid + StageWire leak forced EIF's patronage chair
    # to demand interim solvency BEFORE June 15, or the Co-Op gets bumped into
    # a 180-seat fringe annex (which kills NT's £60K co-commission)!
    # =========================================================================
    p139 = (
        "Forty-one hours later on Friday afternoon, April 23, at 3:00 PM BST back on Royal Court's quiet raw wooden "
        "boards in Sloane Square after flying overnight from Simone's radiant ninety-one-point-four percent Thursday "
        "return curtain in New York, I stand beside Hannah Doyle, Callum Reid, Daniel, Tessa Byrne, and Gareth Price "
        "as Edinburgh International Festival drama head Moira MacLeod walks the stripped thirteen-thousand-pound timber "
        "floor in person alongside National Theatre producer Harriet Benton, inspecting Callum's sideways wooden chair "
        "and the fresh chalk line marking Naomi Delgado and Simone's six-inch upstage pivot. When Moira admires the "
        "austere stagecraft openly yet breaks hard Scottish truth across the boards that Alistair Finch's one-hundred-"
        "fifty-thousand-pound Hargrave counter-bid plus Wednesday's StageWire leak forced her patronage chairman to "
        "threaten bumping our twin-bill out of the Royal Lyceum into a one-hundred-eighty-seat fringe annex unless we "
        "prove interim solvency BEFORE June fifteenth, I meet both women's steady gazes across the raw timber without "
        "blinking: "
        '"I will not ask you to ignore your chairman\'s arithmetic, Moira, and I am not going to pretend bumping us '
        "into a one-hundred-eighty-seat annex leaves this twin-bill alive, because Harriet's sixty-thousand-pound "
        "National Theatre co-commission dies the second we lose the Royal Lyceum. Look down at that chalked six-inch "
        "pivot beneath your boots: Naomi Delgado and Simone built that mark themselves Tuesday while I sat silent in "
        "Row Four, and Simone just closed Thursday night on Forty-Fourth Street at ninety-one-point-four percent right "
        "behind Naomi's ninety-point-six. Walk upstairs into Sir Malcolm's boardroom with us at five-twenty right now, "
        "Moira and Harriet, put Martha Rosen on the transatlantic wire, and let us write an audited May fifteenth "
        'interim solvency gate AND a formal patronage audit into Alistair Finch\'s unauthorized Caledonian boycotts."'
    )
    script139 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS STAGE - AFTERNOON",
        "",
        "3:00 PM BST. One harsh overhead work-lamp cuts across Tessa's stripped bare boards, Callum's sideways wooden chair, and Daniel's chalked twin-bill arc. Moira MacLeod crouches once to touch the six-inch pivot line beside Harriet Benton, Hannah Doyle, Callum, Daniel, Tessa, Gareth, and Julian.",
        "",
        "MOIRA",
        f"""God, Daniel, it really is just bare timber, one chair, and forty pounds of chalk. No wonder Alistair Finch lost twenty percent of his West End bookings. Now hear the ugly half before we go upstairs, Julian: my patronage chairman waved Wednesday's StageWire leak right beside Finch's one-hundred-fifty-thousand-pound Hargrave preview offer yesterday morning. Unless you prove verified interim solvency well before June fifteenth, my board bumps your twin-bill out of the Royal Lyceum into a one-hundred-eighty-seat fringe annex. {sc("W", "grp_production_equity", "grp_production_equity", 75, {"alert_level": "eif_patronage_chair_threatening_lyceum_demotion_to_180_seat_fringe_annex"}, "Moira MacLeod warned EIF's patronage chair will bump the Co-Op out of the Royal Lyceum without verified interim solvency")}""",
        "",
        "Harriet Benton speaks evenly from beside the probate table, tapping Daniel's modular deck drawings.",
        "",
        "HARRIET",
        "And I have to be brutally straight with all of you: the National Theatre's sixty-thousand-pound co-commission is tied legally to the Royal Lyceum's six-hundred-fifty-seat capacity. Drop to a fringe annex, and South Bank's funding lapses automatically.",
        "",
        "HANNAH",
        "Hold on, Moira. Tell your chairman that Finch is not offering you clean money; he locked eighty-five thousand pounds of Caledonian Arts Trust grants out of Edinburgh using Martin Hargrave's name without Kenneth Hargrave's ink.",
        "",
        "CALLUM",
        "And notice how nobody in Mayfair mentions we have been sold one hundred percent solid on these exact bare boards for seven straight weeks.",
        "",
        "JULIAN",
        "I will not ask you to ignore your chairman's arithmetic, Moira, and I am not going to pretend bumping us into a one-hundred-eighty-seat annex leaves this twin-bill alive, because Harriet's sixty-thousand-pound National Theatre co-commission dies the second we lose the Royal Lyceum. Look down at that chalked six-inch pivot beneath your boots: Naomi Delgado and Simone built that mark themselves Tuesday while I sat silent in Row Four, and Simone just closed Thursday night on Forty-Fourth Street at ninety-one-point-four percent right behind Naomi's ninety-point-six. Walk upstairs into Sir Malcolm's boardroom with us at five-twenty right now, Moira and Harriet, put Martha Rosen on the transatlantic wire, and let us write an audited May fifteenth interim solvency gate AND a formal patronage audit into Alistair Finch's unauthorized Caledonian boycotts.",
        "",
        "Moira MacLeod straightens slowly off the chalk mark, studying Julian and Hannah with sharp Scottish respect.",
        "",
        "MOIRA",
        f"""An audited May fifteenth interim escrow gate in black ink paired with a formal patronage-exclusivity audit if Kenneth Hargrave actually puts something on letterhead? Now that is a fight I can carry back to my chairman Monday morning. Five-twenty upstairs, Tessa. Bring every real penny on your books, and zero fairy tales. {sc("M", "person_or_agent", "npc_moira", 50, {"location": "royal_court_downstairs", "emotional": "alert_patronage_pressure -> galvanized_unsentimental_fairness", "knowledge_gained": "Inspected Royal Court's stripped £13K bare boards and Naomi/Simone's chalked pivot; agreed to negotiate a binding May 15 interim Lyceum gate upstairs"}, "Moira respected the bare-boards craft and agreed to formalize a May 15 interim escrow and patronage audit gate")}""",
    ])

    beat139 = {
        "turn_metadata": {
            "beat_id": 139,
            "scene_title": "Moira MacLeod Inspects the Bare Boards",
            "location_id": "royal_court_downstairs",
            "in_world_timestamp": "2027-04-23T14:00:00Z",
            "in_world_day_label": "Friday, Apr 23, 2027 | 3:00 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "1 day 17 hours 15 minutes",
            "calendar_check": "Advances monotonically +1d 17h 15m from Beat 138 (Wed Apr 21 20:45:00Z -> Fri Apr 23 14:00:00Z; 3:00 PM BST London).",
            "why_cut_here": "Brings Moira MacLeod and Harriet Benton physically onto Tessa's Beat 114 stripped bare boards beside Callum's Beat 118 sideways chair and Naomi/Simone's Beat 137 chalked pivot, turning June 15 into an acute May 15 Royal Lyceum survival gate.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Moira needs defendable interim escrow proof before her chairman swaps Royal Lyceum to Finch; Julian wants the Lyceum locked and Finch's Caledonian boycotts formally audited.",
                    "what_if_they_fail": "Demotion to a 180-seat fringe annex automatically kills NT's £60K co-commission and cripples Edinburgh's Twin-Bill.",
                    "why_now": "Moira's chairman forced an April inspection after Finch's £150K bid collided with Wednesday's StageWire leak.",
                },
                "value_charge_flip": "edinburgh_runway: june_15_distant_gate -> compressed_to_may_15_lyceum_checkpoint",
                "active_opposition_and_clock": "EIF patronage chair threatening 180-seat annex demotion; NT £60K tied strictly to Royal Lyceum; 5:20 PM boardroom drafting session.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Even glowing craft on bare boards cannot stop a festival chairman from reallocating the Royal Lyceum if June 15 looks unverified after a trade leak. SHOULD: Trade vague patience for a hard, transparent May 15 interim escrow gate paired with an official patronage-interference audit.",
            "pressure_and_dilemma": "Accepting a May 15 interim checkpoint compresses their fundraising runway by a full month—BEFORE Julian's and Daniel's late-May London recoupment clears!",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone crushed Thursday night at 91.4% in New York before Julian caught the Heathrow overnight.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Broadway's 90.6% + 91.4% rebound proves Clause Four did not break the company even as StageWire tried to spin it.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "The Royal Lyceum slot and NT's £60K co-commission now face immediate threat ahead of June 15.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Naomi and Simone's six-inch upstage chalk pivot physically proves five-actor authorship right under Moira's and Harriet's boots.",
                },
            ],
            "who_knows_what": {
                "npc_moira": {
                    "knows": [
                        "Royal Court's bare boards and Daniel's modular chalk pivot are genuinely extraordinary low-cost theater",
                        "St. Mark just bounced back to 90.6% (Naomi) and 91.4% (Simone)",
                        "Hannah Doyle claims Kenneth Hargrave never authorized Finch's Caledonian sponsor exclusions",
                    ],
                    "falsely_believes": [
                        "Royal Court's ten-week sellout recoupment will already be liquid in Julian's and Daniel's pockets before May 15",
                    ],
                    "hides": [
                        "Fierce quiet hope that Kenneth Hargrave actually sends written proof so she can shut her chairman's Mayfair lobby down",
                    ],
                    "must_not_know": [
                        "That Julian's £35K and Daniel's £40K remain locked in Royal Court recoupment escrow until late May, AFTER May 15",
                    ],
                    "nested_tom": [
                        "Moira believes Julian proposing a hard May 15 gate himself shows he is not bluffing about solvency",
                    ],
                },
            },
            "cause_and_effect": "Following Beat 138's StageWire leak and Weiss's £45K cap, Moira MacLeod inspects Royal Court's bare stage with Harriet Benton -> Because of that, Moira warns EIF's chair will bump them to a 180-seat annex killing NT's £60K -> Irreversible consequence: Both sides head upstairs to Sir Malcolm's boardroom at 5:20 PM to draft a binding May 15 Lyceum solvency and patronage-audit gate.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_moira",
                    "obvious_cliche_reaction": "Either waves away her board's rules out of love for art or acts hostile to Julian.",
                    "original_chosen_reaction": "Crouches to admire the forty-pound chalk line with genuine joy, then lays down the 180-seat annex hammer without flinching.",
                    "new_light_reframe": "Balances authentic artistic passion with iron institutional accountability.",
                    "voice_fingerprint_check": "Crisp Scottish festival realism ('just bare timber, one chair, and forty pounds of chalk... zero fairy tales').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Razor strategic focus turning a time-compression threat into a two-edged audit weapon against Alistair Finch.",
                    "whole_life_pressure": "Running on three hours of red-eye economy sleep after watching Simone's Thursday Broadway return.",
                    "sensory_perceptions": {
                        "sight": "Moira's boots beside the chalked six-inch arc on Tessa's raw Chelsea boards.",
                        "hearing": "Harriet laying out the exact 650-seat Lyceum condition for South Bank's £60K.",
                        "touch_and_kinesthetics": "Dry fatigue behind his eyes steadied by cool stage air.",
                        "smell": "Sawdust and chalk.",
                        "taste": "Bitter black tea.",
                    },
                    "triggered_memories": ["Beat 114 cutting £13K off the set to survive 4:45 PM—realizing every scar from Season 2 is now their strongest armor."],
                    "emotions": {
                        "surface_emotion": "steady_unsentimental_resolve",
                        "hidden_underlying_emotion": "sharp_awareness_that_may_15_falls_two_weeks_before_his_own_recoupment_clears",
                    },
                    "needs": ["Draft a clean, airtight May 15 Lyceum gate upstairs that puts Finch's sponsor lockouts on formal audit too"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_moira",
                    "entity_type": "human",
                    "unconscious_effects": "Deep festival-programmer instinct recognizing genuine lightning on bare timber while refusing to get burned by unpaid touring bills.",
                    "whole_life_pressure": "Must catch the 8:00 PM King's Cross sleeper train back to Edinburgh tonight.",
                    "sensory_perceptions": {
                        "sight": "Callum's plain wooden chair sitting sideways in stark work-lamp light.",
                        "hearing": "Hannah Doyle pointing straight at Alistair Finch's unauthorized Hargrave boycott.",
                        "touch_and_kinesthetics": "Fine white chalk dust brushing off her fingertips.",
                        "smell": "Old Chelsea theater timber.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Mounting raw Scottish plays in the nineties before corporate hospitality suites took over August."],
                    "emotions": {
                        "surface_emotion": "blunt_unsentimental_respect",
                        "hidden_underlying_emotion": "eagerness_to_audit_finch_if_kenneth_hargrave_speaks_up",
                    },
                    "needs": ["Lock an explicit May 15 interim escrow figure in Sir Malcolm's boardroom before boarding her train"],
                    "intentions": "Walk upstairs and put real May 15 numbers into black ink.",
                    "internal_monologue": "This twin-bill belongs in the Royal Lyceum, not stuffed into a fringe annex while Alistair Finch pours champagne for corporate tables. Give me ninety thousand verified by May fifteenth and written proof from Kenneth Hargrave, and I will bury my chairman's memo myself.",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, fierce solidarity standing beside Callum and Julian defending the twin-bill.",
                    "whole_life_pressure": "Evening performance calls in four hours; Kenneth Hargrave texted her twenty minutes ago asking to meet Sunday at noon.",
                    "sensory_perceptions": {
                        "sight": "Moira crouching cleanly to examine Naomi and Simone's chalk line.",
                        "hearing": "Harriet confirming the Lyceum's 650-seat threshold.",
                        "touch_and_kinesthetics": "Phone resting warm in her cardigan pocket with Kenneth's Sunday noon message.",
                        "smell": "Warm work-lamp dust.",
                        "taste": "Ginger tea.",
                    },
                    "triggered_memories": ["Beat 131 watching Kenneth Hargrave's quiet shock when he heard Caledonian Trust used his uncle's name."],
                    "emotions": {
                        "surface_emotion": "cool_ready_grit",
                        "hidden_underlying_emotion": "electric_anticipation_for_kenneth_hargrave_sunday_meeting",
                    },
                    "needs": ["Let Julian and Tessa lock the May 15 patronage-audit clause upstairs before telling Julian about Kenneth's Sunday text"],
                    "intentions": "Catch Julian on the stairs after the boardroom meeting with Kenneth's Sunday invitation.",
                    "internal_monologue": "Kenneth Hargrave just texted asking to see Julian and me at a Chelsea bookshop cafe Sunday noon. Get that patronage-audit clause written into Moira's contract upstairs right now, Julian.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_kenneth",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, quiet outrage after his Lincoln's Inn solicitor just handed him the exact Caledonian Arts Trust donor addendum.",
                    "whole_life_pressure": "Drafting a tightly worded, legally watertight estate clarification letter so he never breaches his own October West End license.",
                    "sensory_perceptions": {
                        "sight": "Clause 7(c) 'Edinburgh August Non-Competition Covenant' printed under Hargrave Estate letterhead without his signature.",
                        "hearing": "Quiet Hampstead study clock ticking.",
                        "touch_and_kinesthetics": "Heavy fountain pen poised calmly over cream stationery.",
                        "smell": "Fountain-pen ink and old leather volumes.",
                        "taste": "Earl Grey.",
                    },
                    "triggered_memories": ["Beat 131 listening to Hannah Doyle tell him plainly to pull his own donor addendum."],
                    "emotions": {
                        "surface_emotion": "icy_solicitor_precision",
                        "hidden_underlying_emotion": "deep_indignation_at_alistair_finch_forging_literary_exclusivity",
                    },
                    "needs": ["Meet Julian and Hannah Doyle in daylight Sunday noon with his signed estate clarification letter"],
                    "intentions": "Hand Julian and Hannah a formal signed letter confirming the Hargrave Estate authorized zero August Edinburgh sponsor exclusions.",
                    "internal_monologue": "An 'Edinburgh August Non-Competition Covenant' tucked into a Caledonian donor schedule under my uncle's name without my signature. Alistair pushed one inch past the contract he actually owns. Sunday at twelve-thirty I put the truth on estate letterhead.",
                    "offscreen_activity": "Receives Finch's unauthorized Caledonian donor addendum from his solicitor, drafts a formal Hargrave Estate clarification letter, and texts Hannah Doyle to meet Sunday at 12:30 PM.",
                },
            ],
        },
        "screenplay_beat": {"script": script139},
        "player_handoff": {
            "active_dilemma": "Moira MacLeod agreed to lock the Royal Lyceum behind an audited May 15 interim gate and a formal patronage-interference audit—now Julian steps into Sir Malcolm's boardroom at 5:20 PM to draft New Trigger #2.",
            "prompt": "Enter Royal Court's boardroom at 5:20 PM BST with Moira MacLeod, Harriet Benton, Sir Malcolm, Tessa, Daniel, Gareth, and Martha on screen to ratify trg_lyceum_slot_solvency_escrow_gate.",
        },
    }

    # =========================================================================
    # BEAT 140: Fri Apr 23, 2027 - 16:20:00Z (+2h 20m from Beat 139)
    # Royal Court Boardroom, London (5:20 PM BST / 12:20 PM EDT NYC video).
    # PLANTS NEW TRIGGER #2: trg_lyceum_slot_solvency_escrow_gate!
    # Locks Royal Lyceum August slot behind TWO synchronized arms:
    # (a) Audited May 15 £90,000 interim conflict-free Co-Op escrow tranche
    #     (zero secret commercial loans, zero deferred wages, zero billionaire
    #     capital — brutal because Julian's & Daniel's recoupment doesn't clear
    #     until LATE MAY, AFTER May 15!);
    # (b) Moira MacLeod's formal Festival patronage audit into Alistair Finch's
    #     sponsor-exclusivity lockouts (proving interference voids Finch's
    #     Caledonian veto!).
    # At exit, Hannah catches Julian at the door: Kenneth Hargrave wants to
    # meet them in daylight Sunday at 12:30 PM!
    # =========================================================================
    p140 = (
        "Two hours and twenty minutes later at 5:20 PM BST around Sir Malcolm Aldridge's oak boardroom table with "
        "Moira MacLeod, Harriet Benton, Tessa Byrne, Daniel, and Gareth Price beside Martha Rosen live on screen from "
        "New York, refusing both secret commercial debt and surrendering the Royal Lyceum to a fringe annex, I lay "
        "down our exact reciprocal May Fifteenth Lyceum Slot and Anti-Exclusivity Escrow Audit in black ink so every "
        "hard tooth cuts both ways: "
        '"Write both halves side by side on your Festival letterhead, Moira, and let Sir Malcolm, Harriet, Martha, '
        "and Gareth countersign right here at five-twenty. First, to lock the Royal Lyceum evening slot and keep "
        "Harriet's sixty-thousand-pound National Theatre co-commission intact ahead of June fifteenth's full two "
        "hundred forty thousand, our Co-Op clears an audited interim tranche of ninety thousand conflict-free pounds "
        "into Equity-witnessed escrow by five PM on May fifteenth, with zero secret commercial loans, zero deferred "
        "actor wages, and zero unratified billionaire capital; miss ninety thousand by one pound, and we accept "
        "automatic reassignment out of the Lyceum without appeal. Second, in exchange for accepting a checkpoint two "
        "weeks before our own Chelsea recoupment clears, Edinburgh International Festival opens a formal patronage-"
        "exclusivity audit the moment we deliver verified written proof that Alistair Finch imposed unauthorized "
        "August sponsor boycotts under the Hargrave Estate name, voiding any Caledonian patronage veto against our "
        'slot. Fair steel on both sides, Moira?"'
    )
    script140 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - BOARDROOM - LATE AFTERNOON",
        "",
        "5:20 PM BST. Crisp evening sun crosses the oak table. Moira MacLeod, Harriet Benton, Sir Malcolm Aldridge, Tessa, Daniel, Gareth Price, and Julian sit facing Martha Rosen live on the boardroom monitor.",
        "",
        "JULIAN",
        "Write both halves side by side on your Festival letterhead, Moira, and let Sir Malcolm, Harriet, Martha, and Gareth countersign right here at five-twenty. First, to lock the Royal Lyceum evening slot and keep Harriet's sixty-thousand-pound National Theatre co-commission intact ahead of June fifteenth's full two hundred forty thousand, our Co-Op clears an audited interim tranche of ninety thousand conflict-free pounds into Equity-witnessed escrow by five PM on May fifteenth, with zero secret commercial loans, zero deferred actor wages, and zero unratified billionaire capital; miss ninety thousand by one pound, and we accept automatic reassignment out of the Lyceum without appeal. Second, in exchange for accepting a checkpoint two weeks before our own Chelsea recoupment clears, Edinburgh International Festival opens a formal patronage-exclusivity audit the moment we deliver verified written proof that Alistair Finch imposed unauthorized August sponsor boycotts under the Hargrave Estate name, voiding any Caledonian patronage veto against our slot. Fair steel on both sides, Moira?",
        "",
        "Moira MacLeod studies Julian across the oak for two cool beats, then uncorks her fountain pen and signs cleanly beside Sir Malcolm.",
        "",
        "MOIRA",
        f"""Ninety thousand verified by May fifteenth, zero secret debt, and a binding Festival patronage audit if you deliver written proof on Alistair Finch's donor clauses. Exceptions strictly certified venue force majeure or joint emergency extension signed by Harriet and myself. Signed at five-twenty-six PM. {sc("N", "rule_or_effect", "trg_lyceum_slot_solvency_escrow_gate", 100, {"name": "The Lyceum Slot & Anti-Exclusivity Escrow Audit", "activation_status": "active", "condition": "Locks Edinburgh International Festival's prime Royal Lyceum Theatre evening twin-bill slot for August 2027 contingent on two synchronized milestones: (a) an interim £90,000 conflict-free Co-Op escrow tranche verified by 5:00 PM May 15 (ahead of June 15's full £240,000 cutoff and two weeks before Julian/Daniel's late-May London recoupment), and (b) Moira MacLeod's formal Festival patronage audit verifying zero unlawful sponsor-exclusivity lockouts by Alistair Finch's Hargrave West End gala; missing May 15's £90,000 shifts the Co-Op to a 180-seat fringe annex and voids National Theatre's £60,000 co-commission, while verified proof of Finch's sponsor-boycott interference voids his Caledonian patronage veto.", "exceptions": ["Certified festival venue force majeure closure", "Joint National Theatre and EIF emergency extension signed jointly by Moira MacLeod and Harriet Benton"], "hard_invariants": ["Forbids bridging May 15 or June 15 with secret commercial loans, deferred actor wages, or unratified billionaire capital, forcing open-ledger solvency"], "intensity_driver": "may_15_90k_interim_lyceum_gate_and_anti_exclusivity_patronage_audit", "cooldown_or_timer_hours": 528.0}, "Ratified May 15 £90,000 Lyceum interim escrow gate and formal Festival patronage-exclusivity audit", trigger_id="trg_lyceum_slot_solvency_escrow_gate", targets=["pc_julian", "npc_tessa", "npc_martha", "npc_moira", "npc_harriet", "npc_sir_malcolm", "npc_alistair", "npc_kenneth", "npc_daniel"])}""",
        "",
        "HARRIET",
        "National Theatre countersigns. Clear ninety thousand by May fifteenth and our sixty thousand stays bolted straight onto the Royal Lyceum.",
        "",
        "MARTHA (ON SCREEN)",
        "Great. Ronald Weiss capped Broadway's escrow at forty-five thousand pounds, Tessa has three thousand in immediate Chelsea patron deposits, which means we are sitting at forty-eight thousand against ninety thousand with twenty-two days left and zero recoupment cash until late May. Thank God we like impossible arithmetic.",
        "",
        "SIR MALCOLM",
        "Logged honestly, Martha: forty-eight thousand verified, forty-two thousand to raise cleanly in daylight before May fifteenth.",
        "",
        "The oak boardroom door cracks open softly as Moira gathers her satchel for King's Cross. Hannah Doyle leans cleanly inside holding her lit phone.",
        "",
        "HANNAH",
        "Hope you got that patronage-audit clause in ink, Julian. Kenneth Hargrave just texted: Chelsea bookshop cafe, Sunday twelve-thirty sharp, bring Julian and leave Gareth on notice so nothing happens behind closed doors.",
    ])

    beat140 = {
        "turn_metadata": {
            "beat_id": 140,
            "scene_title": "The May Fifteenth Gate",
            "location_id": "royal_court_boardroom",
            "in_world_timestamp": "2027-04-23T16:20:00Z",
            "in_world_day_label": "Friday, Apr 23, 2027 | 5:20 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 20 minutes",
            "calendar_check": "Advances monotonically +2h 20m from Beat 139 (Fri Apr 23 14:00:00Z -> Fri Apr 23 16:20:00Z; 5:20 PM BST London / 12:20 PM EDT NYC).",
            "why_cut_here": "Plants New Trigger #2 (trg_lyceum_slot_solvency_escrow_gate) locking a brutal £90,000 May 15 interim escrow checkpoint (£48K verified vs £90K = £42K short!) paired with a formal patronage-exclusivity audit—right as Hannah delivers Kenneth Hargrave's Sunday noon summons.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants Moira to bind EIF to a formal patronage audit against Finch; Moira and Harriet lock the Co-Op to £90,000 verified by May 15.",
                    "what_if_they_fail": "Falling even £1 short of £90K on May 15 forfeits the Royal Lyceum and NT's £60K co-commission automatically.",
                    "why_now": "5:20 PM Friday right before Moira boards her train back to Edinburgh to answer her chairman Monday morning.",
                },
                "value_charge_flip": "lyceum_battle: threatened_by_whisper_campaign -> formal_two_edged_may_15_gate_42k_short",
                "active_opposition_and_clock": "May 15 5:00 PM £90,000 checkpoint (22 days away, £42K short before late-May recoupment); Kenneth Hargrave Sunday 12:30 PM meeting.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: The Co-Op holds only £48,000 verified (£45K Weiss-capped Broadway + £3K Chelsea deposits) against a £90,000 May 15 cutoff falling two weeks before Julian's and Daniel's recoupment unlocks. SHOULD: Use the newly ratified patronage-audit clause to crack Finch's Caledonian blockade via Kenneth Hargrave's Sunday meeting.",
            "pressure_and_dilemma": "Julian bound the Co-Op to an unforgiving £42,000 May 15 gap to buy the legal lever needed to break Alistair Finch's patronage blockade.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian remains in London through Sunday noon's Kenneth Hargrave meeting before returning to Manhattan Monday.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Open-ledger invariant forbids bridging the £42,000 gap with secret commercial loans or deferred cast wages.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Now gated directly by New Trigger #2's May 15 £90,000 Lyceum checkpoint ahead of June 15's £240,000 final cutoff.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Hannah Doyle's explicit request to keep Gareth Price notified preserves open-minutes discipline heading into Sunday's cafe meeting.",
                },
            ],
            "who_knows_what": {
                "npc_moira": {
                    "knows": [
                        "The Co-Op currently holds £48,000 verified against May 15's £90,000 Lyceum checkpoint",
                        "Kenneth Hargrave invited Julian and Hannah to meet Sunday noon",
                    ],
                    "falsely_believes": [
                        "Breaking Alistair Finch's Caledonian boycott will quickly bring £42,000 back into the Co-Op's escrow before May 15",
                    ],
                    "hides": [
                        "Quiet respect watching Sir Malcolm, Tessa, and Martha put £48,000 honestly on the table without padding one decimal",
                    ],
                    "must_not_know": [
                        "That Alistair Finch is already quietly lobbying Royal Court's two dissenting Beat 115 Finance trustees to block any advance against May recoupment",
                    ],
                    "nested_tom": [
                        "Moira believes Kenneth Hargrave would never invite Hannah and Julian Sunday noon unless he found something real in Finch's paperwork",
                    ],
                },
                "npc_sir_malcolm": {
                    "knows": [
                        "Royal Court is legally bound to May 15's £90,000 Lyceum interim gate with £48,000 currently verified",
                        "Julian's £35K and Daniel's £40K recoupment cannot legally release until late May",
                    ],
                    "falsely_believes": [
                        "His two dissenting Finance Committee trustees from January's 7-2 vote have fully accepted the Co-Op Charter",
                    ],
                    "hides": [
                        "Quiet unease knowing forty-two thousand pounds in twenty-two days leaves zero margin for boardroom friction",
                    ],
                    "must_not_know": [
                        "That Alistair Finch is about to hand those exact two Finance trustees a statutory pretext to demand a September lock-up on Julian's and Daniel's recoupment",
                    ],
                    "nested_tom": [
                        "Sir Malcolm believes Moira's patronage audit could reopen Caledonian Arts Trust grants just in time",
                    ],
                },
            },
            "cause_and_effect": "Following Beat 139's stage inspection, Julian co-drafts trg_lyceum_slot_solvency_escrow_gate with Moira, Harriet, Sir Malcolm, and Martha -> Because of that, the Royal Lyceum slot hinges on clearing £42,000 by May 15 AND proving Finch's patronage interference -> Irreversible consequence: Hannah delivers Kenneth Hargrave's Sunday 12:30 PM cafe summons right as the 22-day clock starts ticking.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Panics and refuses to sign May 15.",
                    "original_chosen_reaction": "Calls out the brutal £48K-vs-£90K gap with bone-dry dark humor ('Thank God we like impossible arithmetic') and puts her ink on the open ledger anyway.",
                    "new_light_reframe": "Elevates Martha into a sharp, battle-hardened Co-Op partner who counts every real penny.",
                    "voice_fingerprint_check": "Dry Manhattan realist punch ('forty-eight thousand against ninety thousand with twenty-two days left').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline-clear calm accepting a steep £42,000 wall because the patronage-audit lever is finally bolted in ink.",
                    "whole_life_pressure": "St. Mark's Friday and Saturday split-bill numbers decide whether Week 22 closes above 90.0% Sunday evening.",
                    "sensory_perceptions": {
                        "sight": "Moira's dark fountain-pen ink drying beside Harriet Benton's and Sir Malcolm's signatures.",
                        "hearing": "Hannah delivering Kenneth Hargrave's Sunday noon message from the cracked oak doorway.",
                        "touch_and_kinesthetics": "Warm oak armrest steady under his palm.",
                        "smell": "Old Chelsea leather chairs and fresh ink.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Beat 114 watching £28,000 close in seven minutes—knowing £42,000 in twenty-two days requires every clean lever they own."],
                    "emotions": {
                        "surface_emotion": "cool_focused_determination",
                        "hidden_underlying_emotion": "electric_hope_at_kenneth_hargrave_sunday_summons",
                    },
                    "needs": ["Meet Kenneth Hargrave cleanly in daylight Sunday noon with Hannah Doyle and Gareth's open-minutes awareness"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_sir_malcolm",
                    "entity_type": "human",
                    "unconscious_effects": "City-solicitor satisfaction admiring a tightly drafted bilateral gate with clear triggers and zero fuzzy language.",
                    "whole_life_pressure": "Finance Committee quarterly governance packet circulates Tuesday morning.",
                    "sensory_perceptions": {
                        "sight": "£48,000 written cleanly in black ink beneath £90,000.",
                        "hearing": "Martha Rosen's dry laughter crackling from Manhattan.",
                        "touch_and_kinesthetics": "Tortoiseshell spectacles folded cleanly into his waistcoat.",
                        "smell": "Polished oak and Earl Grey.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Beat 115's tense 7-2 roll call warning Julian that charity law is pure arithmetic."],
                    "emotions": {
                        "surface_emotion": "austere_measured_approval",
                        "hidden_underlying_emotion": "cautious_watchfulness_over_how_finance_committee_receives_may_15",
                    },
                    "needs": ["Circulate the signed May 15 gate transparently to Royal Court's full board Monday"],
                    "intentions": "See Moira and Harriet out cleanly and log the signed gate into charity minutes.",
                    "internal_monologue": "Forty-two thousand pounds short before May fifteenth is razor-tight, yet putting Alistair Finch's donor exclusives under an official Edinburgh audit is the sharpest governance stroke Julian has pulled all spring.",
                },
                {
                    "character_id": "npc_moira",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp satisfaction walking out with a binding document her chairman cannot dismiss as soft sentiment.",
                    "whole_life_pressure": "Sleeper train leaves King's Cross in two hours and twenty minutes.",
                    "sensory_perceptions": {
                        "sight": "Hannah Doyle standing clear in the doorway with Kenneth Hargrave's text.",
                        "hearing": "Harriet locking NT's £60K squarely onto the Lyceum clause.",
                        "touch_and_kinesthetics": "Leather satchel strap settling heavy on her shoulder.",
                        "smell": "Cool Chelsea hallway air.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Watching Finch's patron chair grin over a £150K cheque two days ago."],
                    "emotions": {
                        "surface_emotion": "brisk_businesslike_readiness",
                        "hidden_underlying_emotion": "sharp_eagerness_to_open_that_patronage_audit_monday",
                    },
                    "needs": ["Catch her train north and wait for whatever Kenneth Hargrave puts on letterhead Sunday"],
                    "intentions": "Shake hands cleanly and head straight to King's Cross.",
                    "internal_monologue": "Ninety thousand by May fifteenth or the Lyceum moves, and if Kenneth Hargrave hands them letterhead Sunday, I open the patronage audit Monday at nine sharp.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, anticipatory strategist's reflex realizing Kenneth Hargrave has gone silent since Thursday afternoon.",
                    "whole_life_pressure": "Hargrave gala invitation proofs lock next week.",
                    "sensory_perceptions": {
                        "sight": "Two unanswered polite emails to Kenneth Hargrave glowing on his Mayfair desk monitor.",
                        "hearing": "Quiet chime of a private message from a City colleague on Royal Court's Finance Committee.",
                        "touch_and_kinesthetics": "Crystal tumbler cool beneath his fingertips.",
                        "smell": "Cedar and single malt.",
                        "taste": "Peat whisky.",
                    },
                    "triggered_memories": ["Beat 115 learning two Royal Court Finance trustees dissented against bare-stage solvency on a 7-2 vote."],
                    "emotions": {
                        "surface_emotion": "icy_preemptive_calculation",
                        "hidden_underlying_emotion": "keen_alarm_that_kenneth_hargrave_is_about_to_undercut_caledonian_trust",
                    },
                    "needs": ["Build an immediate secondary financial firewall blocking Royal Court from advancing any May recoupment toward May 15"],
                    "intentions": "Invite Royal Court's two dissenting Finance trustees to quiet Monday breakfast via a City intermediary to raise statutory creditor-subordination objections.",
                    "internal_monologue": "Kenneth has not returned two calls since Thursday, which means he pulled the Caledonian schedule. Fine. Even if Edinburgh audits Caledonian, two nervous Finance trustees on Sir Malcolm's own board can lock Julian's and Daniel's recoupment past September and starve May fifteenth cold.",
                    "offscreen_activity": "Notices Kenneth Hargrave's silence and activates a City-law channel to Royal Court's two dissenting Beat 115 Finance trustees to demand a statutory recoupment lock-up through September.",
                },
            ],
        },
        "screenplay_beat": {"script": script140},
        "player_handoff": {
            "active_dilemma": "New Trigger #2 (trg_lyceum_slot_solvency_escrow_gate) is live: £48K verified vs £90K due May 15 (£42K short), with a formal Festival patronage audit ready to trigger the second Kenneth Hargrave speaks.",
            "prompt": "Meet Kenneth Hargrave in broad daylight Sunday at 12:30 PM BST at a Chelsea bookshop cafe beside Hannah Doyle with Gareth Price logged in advance.",
        },
    }

    return [(p137, beat137), (p138, beat138), (p139, beat139), (p140, beat140)]


def build_chunk_11_part_d() -> list[tuple[str, dict[str, Any]]]:
    """Beats 141-144: Kenneth Hargrave's Estate Letter, 91.8% 4/4 Split-Bill Proof, Grove Street Quiet Before May, Season 3 Act I Cliffhanger (18 Days, £42K Short)."""

    # =========================================================================
    # BEAT 141: Sun Apr 25, 2027 - 11:30:00Z (+1d 19h 10m from Beat 140)
    # Chelsea Bookshop Cafe near Sloane Square, London (12:30 PM BST).
    # KENNETH HARGRAVE'S UNCOMFORTABLE RECEIPT!
    # Open daylight meeting with Gareth Price logged in advance (zero closed-
    # door deals!). Kenneth shows Clause 7(c) "Edinburgh August Non-Competition
    # Covenant" that Finch tucked under Hargrave Estate letterhead without
    # Kenneth's signature. Grounded realism: Kenneth honors his executed
    # October West End contract yet hands Julian a signed Estate Clarification
    # Letter directly arming Moira MacLeod's patronage audit!
    # =========================================================================
    p141 = (
        "Two days later on Sunday at 12:30 PM BST in the sunlit window bay of a quiet Chelsea bookshop cafe three "
        "blocks off Sloane Square, with Equity UK deputy Gareth Price notified openly on our daily log so zero "
        "backroom whispers touch this table, I sit beside Hannah Doyle opposite Hargrave Literary Estate executor "
        "Kenneth Hargrave as he lays a photocopied Caledonian Arts Trust donor addendum beside his teapot highlighting "
        "an unauthorized Clause Seven-C Edinburgh August Non-Competition Covenant printed under his uncle's estate "
        "name without his signature. When Kenneth sets a second cream-bond letter signed in fountain ink beside it "
        "while warning plainly that he will still honor his executed October West End commercial license with Alistair "
        "Finch rather than turn into a courtroom crusader, I do not ask him for one millimeter beyond the truth he "
        "brought into daylight: "
        '"We would never ask you to break an executed October contract, Kenneth, because the whole reason this '
        "company survived winter is honoring what sits in black ink. Look at what you actually just gave us in plain "
        "daylight: a formal, signed clarification on Hargrave Literary Estate letterhead confirming your estate never "
        "authorized Alistair Finch's Clause Seven-C August sponsor exclusion against Edinburgh. Under the audit gate "
        "Moira MacLeod countersigned Friday afternoon, putting that exact letter onto Edinburgh International "
        "Festival's desk tonight triggers an official patronage-interference review Monday morning and strips Finch "
        "of his Caledonian boycott shield. Thank you for checking your own paperwork instead of taking a Mayfair "
        'dinner pitch on faith."'
    )
    script141 = "\n".join([
        "INT. CHELSEA BOOKSHOP CAFE - DAY",
        "",
        "12:30 PM BST. Crisp Sunday light falls across narrow wooden tables and stacked paperbacks. Kenneth Hargrave slides a highlighted Caledonian Arts Trust schedule beside a cream-bond Hargrave Estate letter across from Julian and Hannah Doyle.",
        "",
        "KENNETH",
        f"""Read Clause Seven-C, Julian and Hannah: 'Edinburgh August Non-Competition Covenant,' tucked into Caledonian Arts Trust's donor addendum under Hargrave Literary Estate stationery without my initials or my solicitor's review. Let me be wholly unsentimental before either of you mistakes me for a savior: Alistair Finch holds a valid, executed West End license for October, and as a former solicitor I honor signed commercial contracts. I am not pulling October from his theatre. {sc("M", "person_or_agent", "npc_kenneth", 75, {"location": "chelsea_bookshop_cafe", "emotional": "icy_solicitor_precision -> firm_principled_restraint", "social_relational": "delivered_signed_hargrave_estate_clarification_letter_without_breaching_october_license"}, "Kenneth Hargrave exposed Finch's unauthorized Clause 7(c) covenant and delivered a signed estate clarification letter")}""",
        "",
        "Hannah lifts the cream-bond estate letter by one corner, reading Kenneth's crisp fountain ink aloud with dry approval.",
        "",
        "HANNAH",
        "'The Hargrave Literary Estate has authorized zero August festival funding exclusions, and any sponsor covenant restricting Edinburgh International Festival grants under the Estate's name is void.' Clean, surgical, and zero melodrama. Gareth Price logged this meeting in open daylight at noon, Kenneth, so nobody can whisper about backroom plots.",
        "",
        "JULIAN",
        "We would never ask you to break an executed October contract, Kenneth, because the whole reason this company survived winter is honoring what sits in black ink. Look at what you actually just gave us in plain daylight: a formal, signed clarification on Hargrave Literary Estate letterhead confirming your estate never authorized Alistair Finch's Clause Seven-C August sponsor exclusion against Edinburgh. Under the audit gate Moira MacLeod countersigned Friday afternoon, putting that exact letter onto Edinburgh International Festival's desk tonight triggers an official patronage-interference review Monday morning and strips Finch of his Caledonian boycott shield. Thank you for checking your own paperwork instead of taking a Mayfair dinner pitch on faith.",
        "",
        "Kenneth pours himself a calm half-cup of Earl Grey, meeting Julian's eyes with quiet British irony.",
        "",
        "KENNETH",
        "My solicitor sent Alistair a courtesy copy at eleven AM so there is zero ambush in Mayfair either. Fair warning, Julian: Alistair Finch did not sound contrite on the telephone ten minutes ago; he sounded like a man already moving pieces onto a different chessboard. Send that letter straight to Edinburgh tonight, and watch your London boardroom tomorrow morning.",
        "",
        "HANNAH",
        f"""A courtesy copy hit Mayfair at eleven? Good. Let Alistair sweat over Sunday lunch while Moira MacLeod opens his patronage file Monday at nine. {sc("N", "rule_or_effect", "trg_lyceum_slot_solvency_escrow_gate", 50, {"intensity_level": "hargrave_estate_letter_arms_moira_patronage_audit_against_finch"}, "Kenneth Hargrave's signed estate clarification letter armed the patronage-audit prong of trg_lyceum_slot_solvency_escrow_gate", trigger_id="trg_lyceum_slot_solvency_escrow_gate")}""",
    ])

    beat141 = {
        "turn_metadata": {
            "beat_id": 141,
            "scene_title": "Kenneth Hargrave's Uncomfortable Receipt",
            "location_id": "chelsea_bookshop_cafe",
            "in_world_timestamp": "2027-04-25T11:30:00Z",
            "in_world_day_label": "Sunday, Apr 25, 2027 | 12:30 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "1 day 19 hours 10 minutes",
            "calendar_check": "Advances monotonically +1d 19h 10m from Beat 140 (Fri Apr 23 16:20:00Z -> Sun Apr 25 11:30:00Z; 12:30 PM BST London).",
            "why_cut_here": "Pays off Kenneth Hargrave's grounded solicitor arc cleanly—no unrealistic cancellation of October, just a surgical signed Hargrave Estate clarification letter arming Moira's patronage audit while warning Alistair Finch is already pivoting to a London boardroom counter-strike.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Hannah want verified written proof of Finch's unauthorized sponsor exclusions; Kenneth wants his uncle's name cleared without breaking his own October contract.",
                    "what_if_they_fail": "Without letterhead proof, Moira MacLeod cannot open the Festival patronage audit Monday morning.",
                    "why_now": "Kenneth's solicitor already sent Alistair a courtesy copy at 11:00 AM, starting an immediate Mayfair counter-clock.",
                },
                "value_charge_flip": "patronage_audit_leverage: unproven_claim -> armed_with_signed_hargrave_letter_while_finch_pivots",
                "active_opposition_and_clock": "Alistair Finch already alerted at 11:00 AM and moving on Royal Court's boardroom; May 15 £90K gate (20 days left).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Alistair Finch forged literary-estate exclusivity into Caledonian Arts Trust's schedule, yet still holds a valid October commercial license and deep City ties. SHOULD: Accept Kenneth's measured legal truth cleanly and transmit it to Moira MacLeod immediately while bracing for Finch's counter-move.",
            "pressure_and_dilemma": "Triggering Moira's patronage audit strips Finch's Caledonian shield—and guarantees Finch escalates his secondary attack against Royal Court's May 15 escrow Monday morning.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian flies back to New York Monday morning to spend dark-day evening with Simone at Grove Street.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Open-minutes compliance maintained by logging Sunday's cafe meeting with Gareth Price at noon.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Kenneth's letter directly attacks Alistair Finch's sponsor-starvation strategy ahead of June 15.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Hannah Doyle joins Julian peer to peer under Gareth's open-minutes notice.",
                },
                {
                    "trigger_id": "trg_lyceum_slot_solvency_escrow_gate",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_tessa", "npc_martha", "npc_moira", "npc_harriet", "npc_sir_malcolm", "npc_alistair", "npc_kenneth", "npc_daniel"],
                    "interaction_or_collision": "Directly arms the patronage-audit prong of New Trigger #2 ahead of Monday morning in Edinburgh.",
                },
            ],
            "who_knows_what": {
                "npc_kenneth": {
                    "knows": [
                        "Finch inserted Clause 7(c) 'Edinburgh August Non-Competition Covenant' under Hargrave Estate letterhead without authorization",
                        "Finch received his solicitor's courtesy copy at 11:00 AM and immediately pivoted coldly rather than apologizing",
                    ],
                    "falsely_believes": [
                        "His clarification letter will settle Finch's interference cleanly without triggering a fresh charity-board war at Royal Court",
                    ],
                    "hides": [
                        "Deep quiet relief knowing he protected his uncle's Scottish legacy cleanly within the law",
                    ],
                    "must_not_know": [
                        "That Finch is already mobilizing Royal Court's two dissenting Finance trustees to lock up Julian's and Daniel's recoupment until September",
                    ],
                    "nested_tom": [
                        "Kenneth believes Julian and Hannah are far steadier stewards of serious British theater than Alistair Finch will ever be",
                    ],
                },
            },
            "cause_and_effect": "Following Beat 140's May 15 gate signing, Julian and Hannah meet Kenneth Hargrave in daylight -> Because of that, Kenneth delivers a signed Hargrave Estate clarification letter voiding Finch's Clause 7(c) sponsor exclusions -> Irreversible consequence: Moira's patronage audit activates Monday while Finch, already warned at 11 AM, accelerates his Royal Court Finance Committee counter-strike.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_kenneth",
                    "obvious_cliche_reaction": "Dramatically tears up his October West End contract and joins the Co-Op.",
                    "original_chosen_reaction": "Honors his signed October license strictly as a former solicitor, sends Finch a formal 11 AM courtesy copy with zero sneakiness, and warns Julian calmly to watch Royal Court's boardroom tomorrow.",
                    "new_light_reframe": "Maintains prestige-TV institutional realism where principled adults operate strictly inside real legal boundaries.",
                    "voice_fingerprint_check": "Dry, measured Hampstead former-solicitor elegance ('as a former solicitor I honor signed commercial contracts... watch your London boardroom tomorrow morning').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp strategic respect for Kenneth's restraint paired with immediate alertness at Kenneth's warning about Mayfair's 11 AM reaction.",
                    "whole_life_pressure": "St. Mark's Sunday matinee closes in five hours (10:30 PM London / 5:30 PM New York), deciding Week 22's 4/4 co-lead tally.",
                    "sensory_perceptions": {
                        "sight": "Crisp fountain-pen ink signing off the Hargrave Literary Estate clarification on cream bond.",
                        "hearing": "Quiet bookshop espresso grinder and Chelsea Sunday chatter.",
                        "touch_and_kinesthetics": "Heavy textured bond paper cool between his fingers.",
                        "smell": "Earl Grey and sunlit paperbacks.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 100 spotting the corporate duplex notch on Entry 02-B—watching another Mayfair overreach collapse under plain paperwork."],
                    "emotions": {
                        "surface_emotion": "calm_unsentimental_gratitude",
                        "hidden_underlying_emotion": "wary_urgency_wondering_what_chessboard_finch_just_switched_to",
                    },
                    "needs": ["Scan Kenneth's letter straight to Moira MacLeod and Tessa, then hear St. Mark's Week 22 split-bill tally tonight"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_kenneth",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet solicitor's satisfaction restoring exact legal truth without theatrical grandstanding.",
                    "whole_life_pressure": "Sunday lunch with his sister in Hampstead at 2:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Hannah Doyle reading his exact wording with unmistakable approval.",
                        "hearing": "Teacup clinking softly against porcelain saucer.",
                        "touch_and_kinesthetics": "Warm china handle in his right hand.",
                        "smell": "Bergamot tea and warm pastry.",
                        "taste": "Earl Grey.",
                    },
                    "triggered_memories": ["Hearing Alistair Finch's chilly silence on the telephone at eleven-twenty when Clause 7(c) was read aloud."],
                    "emotions": {
                        "surface_emotion": "composed_dry_courtesy",
                        "hidden_underlying_emotion": "quiet_pride_protecting_his_uncle_name",
                    },
                    "needs": ["Ensure Julian understands Finch is already moving elsewhere before leaving for Hampstead"],
                    "intentions": "Finish his tea calmly and step back out of theatre warfare cleanly.",
                    "internal_monologue": "Alistair barely paused two seconds on the phone before asking whether I had spoken to Royal Court's board. He is already aiming at Sir Malcolm's finance trustees; I hope Julian heard my warning.",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp exhilaration watching a clean legal blow land in broad daylight with zero dirty leaks.",
                    "whole_life_pressure": "Sunday matinee at Royal Court calls in ninety minutes.",
                    "sensory_perceptions": {
                        "sight": "Sunbeams catching the cream Hargrave Estate crest across the table.",
                        "hearing": "Kenneth calmly telling them Finch did not sound contrite at eleven AM.",
                        "touch_and_kinesthetics": "Crisp fold of the photocopied Caledonian schedule under her thumb.",
                        "smell": "Books and roasted coffee.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Beat 101 pinning Julian's notebook shut to stop an anonymous leak—seeing clean daylight win far harder today."],
                    "emotions": {
                        "surface_emotion": "razor_dry_satisfaction",
                        "hidden_underlying_emotion": "watchful_alertness_about_royal_court_boardroom_tomorrow",
                    },
                    "needs": ["Get Kenneth's letter scanned to Tessa and Moira before her two o'clock curtain"],
                    "intentions": "Walk back toward Sloane Square beside Julian and warn Tessa immediately.",
                    "internal_monologue": "Not one anonymous leak, not one dirty trick, and Kenneth Hargrave just cut Finch's Caledonian shield straight in half. Now let us warn Sir Malcolm before Alistair hits his Finance Committee.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Icily disciplined counter-punching within minutes of receiving Kenneth's 11:00 AM solicitor notice.",
                    "whole_life_pressure": "Sunday afternoon private tea arranged at the Garrick with Royal Court's two dissenting Finance Committee trustees from January's 7-2 vote.",
                    "sensory_perceptions": {
                        "sight": "Kenneth's formal clarification letter lying neatly folded beside his Charity Commission statutory notes.",
                        "hearing": "Soft Mayfair street hum outside his study.",
                        "touch_and_kinesthetics": "Cool silver cufflink fastened neatly at his wrist.",
                        "smell": "Shoe polish and rain-washed stone.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Beat 115 learning two Royal Court Finance trustees dissented over bare-stage solvency and creditor exposure."],
                    "emotions": {
                        "surface_emotion": "smooth_unflustered_steel",
                        "hidden_underlying_emotion": "cold_satisfaction_holding_a_sharper_statutory_club_in_reserve",
                    },
                    "needs": ["Brief the two Finance trustees on demanding an irrevocable September creditor lock-up from Julian and Daniel before Royal Court signs any Edinburgh indemnity"],
                    "intentions": "Meet his City intermediary at 3:00 PM so the statutory finance objection lands on Sir Malcolm's desk Monday morning.",
                    "internal_monologue": "Kenneth voided Caledonian's exclusion clause. Well played. Let us see how Edinburgh's May fifteenth ninety-thousand-pound checkpoint survives when Sir Malcolm's own Finance Committee demands an irrevocable September lock-up on Julian's and Daniel's recoupment Monday morning.",
                    "offscreen_activity": "Responds to Kenneth's 11 AM notice by triggering his statutory creditor-lockup flank through Royal Court's two dissenting Beat 115 Finance trustees AND nudging two cautious corporate bridge patrons out of May's pool.",
                },
            ],
        },
        "screenplay_beat": {"script": script141},
        "player_handoff": {
            "active_dilemma": "Kenneth Hargrave handed over the signed Estate Clarification Letter arming Moira's patronage audit—now Sunday evening arrives for St. Mark's first full 4/4 alternating co-lead tally.",
            "prompt": "Connect live from Royal Court's quiet stalls Sunday at 10:30 PM BST (5:30 PM EDT NYC) as Greg Okafor certifies St. Mark's Week 22 close at 91.8%.",
        },
    }

    # =========================================================================
    # BEAT 142: Sun Apr 25, 2027 - 21:30:00Z (+10h 00m from Beat 141)
    # Royal Court Downstairs Stalls -> Live Link to St. Mark Lobby (10:30 PM BST / 5:30 PM EDT).
    # YES-BUT-COST CONTINUITY!
    # St. Mark's first full 4/4 alternating co-lead week (Simone 4 nights +
    # Naomi Delgado 4 shows, zero discounts, zero demotions) closes at 91.8%!
    # Greg Okafor certifies Week One back above 90.0%!
    # BUT Martha reminds everyone brutally: Clause Four requires TWO consecutive
    # weeks >=90.0% to thaw director/producer fees, so Julian & Martha stay at
    # ZERO through next Sunday while £42,000 remains missing before May 15!
    # =========================================================================
    p142 = (
        "Ten hours later on Sunday night, April 25, at 10:30 PM BST in Royal Court's quiet downstairs stalls after "
        "scanning Kenneth Hargrave's signed estate letter straight to Moira MacLeod's Edinburgh desk, I sit beside "
        "Tessa Byrne, Daniel, Hannah Doyle, Callum Reid, and Gareth Price as Claire's transatlantic speaker opens "
        "from St. Mark's buzzing lobby in Manhattan where Greg Okafor, Martha Rosen, Simone, Naomi Delgado, and "
        "Rafael just closed Broadway's first full four-and-four co-lead alternating week at ninety-one-point-eight "
        "percent audited capacity with zero discount codes and zero marquee demotions. Even as both rooms cheer "
        "breaking the two-week sub-ninety slide cleanly, I keep my eye flat on the exact hard calendar ahead before "
        "boarding tomorrow morning's flight back to New York: "
        '"Ninety-one-point-eight percent across four shows for Naomi and four nights for Simone, zero solo-star '
        "stunts, zero forty-percent flash codes, and our six-inch pivot holding every seat in the house. Greg, log "
        "Week One back above ninety-point-zero cleanly, and thank you to every actor on that floor for proving our "
        "Five-Lead Compact works in real box-office weather. Now hear Martha's math straight without sugarcoating it: "
        "Clause Four stays frozen until St. Mark holds ninety percent a second straight week next Sunday, so my "
        "fees and Martha's stay at zero all week, and Moira MacLeod's ninety-thousand-pound May fifteenth Lyceum "
        "gate sits twenty days away with forty-two thousand pounds still unverified. Tessa, send Kenneth's letter "
        "straight to Sir Malcolm tonight, and Simone, keep the Grove Street kettle warm; I land at JFK tomorrow "
        'afternoon for our dark day before Tuesday\'s full Co-Op board link."'
    )
    script142 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS STALLS - NIGHT",
        "",
        "10:30 PM BST. One warm stage lamp glows over empty Chelsea seats. Julian sits beside Tessa, Daniel, Hannah, Callum, and Gareth around a speakerphone connecting St. Mark's lobby in New York.",
        "",
        "GREG (V.O.)",
        f"""Certified Week Twenty-Two audited close at St. Mark: ninety-one-point-eight percent paid capacity across four performances by Naomi Delgado and four evenings by Simone Baptiste, zero discounting, zero contract rollbacks. First qualifying week above Clause Four's ninety-point-zero threshold logged at five-thirty-one New York time. {sc("W", "grp_production_equity", "grp_production_equity", 50, {"resources": "st_mark_week_22_rebounded_to_91_8pct_under_4_4_split_logging_week_one_of_two_toward_clause_four_thaw"}, "St. Mark rebounded to 91.8% under the locked 4/4 co-lead split, logging Week One of two toward thawing Clause Four")}""",
        "",
        "RAFAEL (V.O.)",
        "Both rhythms, zero wasted breath, and ninety-one-point-eight on the scoreboard! Tell Alistair Finch's trade blog to chew on that over breakfast, Callum!",
        "",
        "NAOMI (V.O.)",
        "And Week One Rotating Deputy passes cleanly to Hannah Doyle in Chelsea tomorrow morning. Your gavel, Hannah.",
        "",
        "HANNAH",
        "Accepted cleanly, Naomi. Ninety-one-point-eight under four-and-four parity is the loudest answer you could have handed South Bank.",
        "",
        "MARTHA (V.O.)",
        "Before anybody pops corks in Chelsea, read Clause Four's fine print: we need TWO consecutive weeks above ninety percent to unfreeze producer and director fees. Julian and I stay at zero cash all week, Weiss's forty-five-thousand-pound cap still sits on our ledger, and we are still forty-two thousand pounds shy of Moira's May fifteenth Lyceum cutoff!",
        "",
        "JULIAN",
        "Ninety-one-point-eight percent across four shows for Naomi and four nights for Simone, zero solo-star stunts, zero forty-percent flash codes, and our six-inch pivot holding every seat in the house. Greg, log Week One back above ninety-point-zero cleanly, and thank you to every actor on that floor for proving our Five-Lead Compact works in real box-office weather. Now hear Martha's math straight without sugarcoating it: Clause Four stays frozen until St. Mark holds ninety percent a second straight week next Sunday, so my fees and Martha's stay at zero all week, and Moira MacLeod's ninety-thousand-pound May fifteenth Lyceum gate sits twenty days away with forty-two thousand pounds still unverified. Tessa, send Kenneth's letter straight to Sir Malcolm tonight, and Simone, keep the Grove Street kettle warm; I land at JFK tomorrow afternoon for our dark day before Tuesday's full Co-Op board link.",
        "",
        "SIMONE (V.O.)",
        f"""Kettle stays warm, Julian, and leave May fifteenth in your coat pocket tomorrow night. Goodnight, London. {sc("M", "person_or_agent", "npc_simone", 25, {"emotional": "genuine_peer_craft_respect -> warm_grounded_pride"}, "Simone celebrated St. Mark's 91.8% 4/4 split triumph with Naomi and invited Julian home to Grove Street for Monday dark day")}""",
        "",
        "TESSA",
        "Moira just texted confirmation: Kenneth Hargrave's letter landed in Edinburgh, and her patronage audit opens Monday nine AM sharp. Fly safe, Julian.",
    ])

    beat142 = {
        "turn_metadata": {
            "beat_id": 142,
            "scene_title": "Four Nights Each, Ninety-One Point Eight",
            "location_id": "royal_court_downstairs",
            "in_world_timestamp": "2027-04-25T21:30:00Z",
            "in_world_day_label": "Sunday, Apr 25, 2027 | 10:30 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 0 minutes",
            "calendar_check": "Advances monotonically +10h 00m from Beat 141 (Sun Apr 25 11:30:00Z -> Sun Apr 25 21:30:00Z; 10:30 PM BST London / 5:30 PM EDT NYC).",
            "why_cut_here": "Rewards the 4/4 split-bill and five-lead deputy compact with real box-office proof (91.8%) while strictly honoring Clause Four's brutal two-week recovery rule and the £42,000 May 15 deficit.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The Broadway cast proves 4/4 parity beats 90% cleanly; Martha insists nobody lose sight of the still-frozen fees and £42K May 15 hole.",
                    "what_if_they_fail": "One bad Week 23 resets Clause Four's thaw clock while May 15 approaches with £42,000 missing.",
                    "why_now": "Sunday 5:30 PM EDT audit close simultaneously with Moira MacLeod confirming receipt of Kenneth Hargrave's estate letter.",
                },
                "value_charge_flip": "broadway_momentum: sub_90_bleed -> 91_8pct_rebound_yet_still_frozen_and_42k_short",
                "active_opposition_and_clock": "Clause Four requires Week 23 >=90.0% to thaw fees; May 15 £90K gate (20 days); Alistair Finch's unseen Sunday Finance Committee flank.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Shared ensemble craft proved itself at 91.8% without star demotions, yet Clause Four keeps Julian's and Martha's fees at zero for another week and £42,000 remains missing before May 15. SHOULD: Honor both the earned triumph and the unvarnished remaining wall without premature celebration.",
            "pressure_and_dilemma": "Even as Moira opens Monday's patronage audit, Finch's Sunday afternoon counter-move is already silently rolling toward Sir Malcolm's Finance Committee.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone explicitly sets the Offstage Parity boundary ahead of Monday dark day on Grove Street.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Week One of two qualifying weeks above 90.0% logged at 91.8%; fees remain strictly frozen through next Sunday.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Naomi passes Week One Deputy gavel cleanly to Hannah Doyle for Week Two in Chelsea.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "First formal rotation executed seamlessly: Naomi hands Week Two Deputy authority to Hannah Doyle on open union record.",
                },
                {
                    "trigger_id": "trg_lyceum_slot_solvency_escrow_gate",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_tessa", "npc_martha", "npc_moira", "npc_harriet", "npc_sir_malcolm", "npc_alistair", "npc_kenneth", "npc_daniel"],
                    "interaction_or_collision": "Moira MacLeod confirms Kenneth Hargrave's letter opens the formal Festival patronage audit Monday at 9:00 AM.",
                },
            ],
            "who_knows_what": {
                "npc_tessa": {
                    "knows": [
                        "St. Mark closed Week 22 at 91.8% under the 4/4 co-lead split",
                        "Moira MacLeod confirmed Kenneth Hargrave's letter opens the patronage audit Monday at 9:00 AM",
                    ],
                    "falsely_believes": [
                        "Monday's patronage audit will give Royal Court a clean, uncontested run to raise the remaining £42,000 before May 15",
                    ],
                    "hides": [
                        "Fierce quiet joy hearing Naomi hand the deputy gavel straight to Hannah Doyle across the Atlantic",
                    ],
                    "must_not_know": [
                        "That Royal Court's two dissenting Finance Committee trustees are drafting an emergency creditor-lockup motion right now after afternoon tea with Finch's City intermediary",
                    ],
                    "nested_tom": [
                        "Tessa believes Alistair Finch is finally on his heels for the first time since March",
                    ],
                },
            },
            "cause_and_effect": "Following Beat 141's Kenneth Hargrave letter, St. Mark closes its first 4/4 split week at 91.8% while Moira confirms Monday's patronage audit -> Because of that, Naomi hands Week Two Deputy authority cleanly to Hannah while Clause Four keeps fees frozen one more week -> Irreversible consequence: Julian flies home for Monday dark day right before Finch's hidden Tuesday morning boardroom counter-strike.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Celebrates as if Clause Four is magically over.",
                    "original_chosen_reaction": "Cuts cleanly through the applause to recite Clause Four's exact two-week thaw requirement and the remaining £42,000 hole.",
                    "new_light_reframe": "Keeps the economic stakes relentlessly honest and grounded.",
                    "voice_fingerprint_check": "Crisp accountant-producer realism ('Before anybody pops corks in Chelsea, read Clause Four's fine print').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, steady warmth hearing both companies stand tall on their own feet without a single manipulation.",
                    "whole_life_pressure": "Early morning economy flight back to JFK Monday so he reaches Grove Street by dusk.",
                    "sensory_perceptions": {
                        "sight": "Hannah Doyle smiling wryly across the bare timber accepting Naomi's deputy gavel.",
                        "hearing": "Simone's calm voice promising to keep the Grove Street kettle warm.",
                        "touch_and_kinesthetics": "Corner-signed notebook tucked warm inside his wool coat.",
                        "smell": "Old Chelsea theater wood and cool night air.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 128 listening to twin ghost lights across both oceans—hearing the same honest pulse survive its first brutal spring storm."],
                    "emotions": {
                        "surface_emotion": "grounded_unsentimental_pride",
                        "hidden_underlying_emotion": "quiet_longing_for_one_peaceful_monday_night_on_grove_street",
                    },
                    "needs": ["Get home to Simone Monday evening and brace for Tuesday's full Co-Op board link"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine artistic delight taking Week Two Deputy authority right behind Naomi Delgado.",
                    "whole_life_pressure": "Two days of Edinburgh twin-bill transition rehearsals with Callum start Tuesday.",
                    "sensory_perceptions": {
                        "sight": "Tessa reading Moira's patronage-audit confirmation off her phone.",
                        "hearing": "Naomi handing off the deputy gavel with zero territorial residue.",
                        "touch_and_kinesthetics": "Light wool coat draped across her shoulders.",
                        "smell": "Stage timber.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Beat 128 telling Naomi over speaker she would meet her on the boards in Scotland peer to peer."],
                    "emotions": {
                        "surface_emotion": "luminous_dry_satisfaction",
                        "hidden_underlying_emotion": "watchful_unease_remembering_kenneth_hargrave_warning_about_tomorrow_morning",
                    },
                    "needs": ["Keep Tessa and Sir Malcolm alert Monday morning in case Finch strikes Royal Court's board"],
                    "intentions": "Walk out into Chelsea air beside Tessa and flag Kenneth's boardroom warning one more time.",
                    "internal_monologue": "Ninety-one-point-eight percent across four nights each, and Moira opens the patronage audit at nine tomorrow. Still, Kenneth Hargrave does not give idle warnings; I am calling Sir Malcolm's clerk before lunch.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sir_malcolm",
                    "entity_type": "human",
                    "unconscious_effects": "Unaware that his two dissenting Finance Committee trustees are already drafting a formal statutory motion for Monday morning.",
                    "whole_life_pressure": "Preparing his brief for Tuesday afternoon's joint Co-Op board link.",
                    "sensory_perceptions": {
                        "sight": "Tessa's forwarded scan of Kenneth Hargrave's estate letter glowing on his Kensington study tablet.",
                        "hearing": "Rain tapping garden panes.",
                        "touch_and_kinesthetics": "Reading glasses resting light on his nose.",
                        "smell": "Beeswax polish and old books.",
                        "taste": "Chamomile.",
                    },
                    "triggered_memories": ["Beat 115's 7-2 split roll call when those exact two Finance trustees warned about zero cash cushion."],
                    "emotions": {
                        "surface_emotion": "quiet_vindicated_satisfaction",
                        "hidden_underlying_emotion": "cautious_awareness_that_42k_in_20_days_is_still_steep",
                    },
                    "needs": ["Present Kenneth's letter cleanly to the full board Monday morning"],
                    "intentions": "Read his Finance Committee inbox Monday at 8:30 AM.",
                    "internal_monologue": "A splendidly crisp letter from Kenneth Hargrave. Tomorrow morning we circulate it to the Finance Committee and see how quickly Caledonian Arts Trust reopens our grant.",
                    "offscreen_activity": "Receives Kenneth Hargrave's letter Sunday night, unaware that Royal Court's two dissenting Finance trustees are preparing an emergency statutory creditor-lockup demand for Monday morning.",
                },
            ],
        },
        "screenplay_beat": {"script": script142},
        "player_handoff": {
            "active_dilemma": "St. Mark rebounded to 91.8% under the 4/4 split while Clause Four keeps fees frozen one more week and Moira opens Monday's patronage audit.",
            "prompt": "Arrive back at Simone's Grove Street walk-up Monday evening dark day for one unguarded breath of adult parity before Tuesday morning's explosive Act I Cliffhanger.",
        },
    }

    # =========================================================================
    # BEAT 143: Mon Apr 26, 2027 - 22:15:00Z (+1d 0h 45m from Beat 142)
    # Simone's Grove Street Walk-Up - NYC (6:15 PM EDT, Monday Dark Day).
    # EARNED ADULT INTIMACY SEQUENCE #2 (50% non-graphic soft-erotic warmth /
    # 50% crisp HBO FADE TO BLACK cutting directly into Beat 144's Tuesday
    # morning Act I Cliffhanger!).
    # Under trg_offstage_parity_vow: zero spreadsheets, zero notebooks, honest
    # tenderness before May 15's storm breaks tomorrow morning!
    # =========================================================================
    p143 = (
        "Twenty-five hours later on Monday evening, April 26, at 6:15 PM EDT back inside Simone's warm West Village "
        "walk-up on Broadway's dark day after landing from Heathrow, I drop my worn canvas duffel beside the radiator "
        "and set both my phone and Hannah's corner-signed notebook completely silent inside the hallway coat pocket "
        "without bringing a single London balance sheet into the kitchen. Stepping up beside Simone at the sunlit "
        "window where late April amber light slants across the brick, I honor our Offstage Parity Rule cleanly before "
        "tomorrow morning's full transatlantic Co-Op link wakes both cities up: "
        '"Phone silenced in the hall coat, notebook shut, and zero May fifteenth arithmetic allowed past that '
        "deadbolt until ten AM tomorrow. I flew straight off Heathrow to catch one honest dark-day evening with you "
        "in the same zip code, Simone, because watching you and Naomi turn four-and-four parity into ninety-one-point-"
        "eight percent without a single shortcut reminded me what this whole year is actually for. Tell me to pour "
        'two glasses of cold water and stop talking, and stay right here with me while the light fades."'
    )
    script143 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - EARLY EVENING",
        "",
        "6:15 PM EDT. Warm golden dusk slants across brick walls and worn floorboards. Julian drops his travel bag beside the radiator, leaving phone and stitched notebook sealed in his hall coat as Simone turns from the open window in a soft cream linen shirt.",
        "",
        "JULIAN",
        "Phone silenced in the hall coat, notebook shut, and zero May fifteenth arithmetic allowed past that deadbolt until ten AM tomorrow. I flew straight off Heathrow to catch one honest dark-day evening with you in the same zip code, Simone, because watching you and Naomi turn four-and-four parity into ninety-one-point-eight percent without a single shortcut reminded me what this whole year is actually for. Tell me to pour two glasses of cold water and stop talking, and stay right here with me while the light fades.",
        "",
        "Simone smiles slowly, stepping easily out of the golden window light into his reach, resting both warm hands flat against the linen over his chest.",
        "",
        "SIMONE",
        f"""Pour water later, Julian. Four shows for Naomi, four nights for me, zero apologies on either side, and Rafael did not drop a single beat all week. And look at you actually putting your phone inside the hallway coat before I even had to raise two fingers. Whatever Alistair Finch throws at Sir Malcolm tomorrow morning can wait sixteen hours. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "warm_grounded_pride -> luminous_unhurried_intimacy"}, "Simone met Julian in complete unguarded parity on Monday dark day before Tuesday's boardroom storm")}""",
        "",
        "She slides her warm fingers up along the nape of his neck and tilts her face smoothly to his. His mouth finds hers slow and deep in the quiet dusk, lips parting warm beneath unhurried pressure as his palms settle steady along the curve of her waist.",
        "",
        "SIMONE",
        "Stay right there. Let me feel your breath warm on my neck instead of across five time zones.",
        "",
        "His lips trace slowly along her jawline down to the soft heated hollow beneath her ear and across her smooth collarbone as her fingers curl lightly into his open collar, quiet laughter and warm breath mingling close while amber light deepens toward twilight.",
        "",
        "SIMONE",
        f"""Zero director armor, zero clocks ticking in the dark, just you and me until Tuesday wakes up. Come inside with me, Julian. {sc("M", "person_or_agent", "pc_julian", 50, {"location": "simone_apartment", "emotional": "grounded_unsentimental_pride -> deeply_settled_adult_closeness"}, "Julian honored Offstage Parity completely on Grove Street dark day ahead of Tuesday's Act I climax")}""",
        "",
        "Warm hands slide softly beneath the hem of her cream linen shirt, skin meeting warm skin without rush as she kisses him unhurriedly once more at the bedroom doorway and eases the wooden door quietly shut.",
        "",
        "FADE TO BLACK.",
    ])

    beat143 = {
        "turn_metadata": {
            "beat_id": 143,
            "scene_title": "Quiet Before the May Clock",
            "location_id": "simone_apartment",
            "in_world_timestamp": "2027-04-26T22:15:00Z",
            "in_world_day_label": "Monday, Apr 26, 2027 | 6:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 0 hours 45 minutes",
            "calendar_check": "Advances monotonically +1d 0h 45m from Beat 142 (Sun Apr 25 21:30:00Z -> Mon Apr 26 22:15:00Z; 6:15 PM EDT NYC).",
            "why_cut_here": "Provides an earned, glowing HBO contrast breath of consensual adult intimacy (50% non-graphic soft-erotic prose / 50% crisp fade-to-black) under trg_offstage_parity_vow right before Beat 144's devastating Tuesday morning Act I Cliffhanger.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Simone claim one wholly unpressured dark-day evening together before May 15's financial crucible accelerates tomorrow.",
                    "what_if_they_fail": "Letting transatlantic crisis consume every shared hour turns partnership back into a war room.",
                    "why_now": "Monday dark day in Manhattan, sixteen hours before Tuesday 10:00 AM's emergency transatlantic Co-Op link.",
                },
                "value_charge_flip": "emotional_center: transatlantic_exhaustion -> deep_unarmored_adult_presence_before_the_storm",
                "active_opposition_and_clock": "Tuesday 10:00 AM EDT / 3:00 PM BST emergency Co-Op link (where Finch's Monday London counter-strike will drop).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Eighteen days remain until May 15's £90,000 gate and Finch is already moving in London. SHOULD: Protect one genuine unmasked evening of belonging under trg_offstage_parity_vow so neither partner forgets what they are actually fighting to keep alive.",
            "pressure_and_dilemma": "Leaving phones silent in the hall coat means walking into Tuesday morning's 10:00 AM link completely blind to what Alistair Finch just triggered in London on Monday.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian voluntarily silences his phone and shuts his notebook at the door without needing a reminder, achieving full adult parity.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "St. Mark's 91.8% week holds intact while Clause Four's freeze waits on Week 23.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Left cleanly outside the deadbolt until Tuesday morning at 10:00 AM.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Simone celebrates the 4/4 alternating triumph beside Naomi without a trace of ego competition.",
                },
                {
                    "trigger_id": "trg_lyceum_slot_solvency_escrow_gate",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_tessa", "npc_martha", "npc_moira", "npc_harriet", "npc_sir_malcolm", "npc_alistair", "npc_kenneth", "npc_daniel"],
                    "interaction_or_collision": "Meanwhile in London Monday, Finch's counter-move against Royal Court's Finance Committee is already unfolding off-screen.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian silenced his phone and shut his notebook without being asked",
                        "St. Mark closed 91.8% cleanly across four nights each for herself and Naomi",
                    ],
                    "falsely_believes": [
                        "Tomorrow morning's 10:00 AM Co-Op link will mostly deliver good news from Moira MacLeod's patronage audit",
                    ],
                    "hides": [
                        "Deep quiet joy feeling wholly unguarded beside Julian in late April dusk",
                    ],
                    "must_not_know": [
                        "That Royal Court's two dissenting Finance trustees just filed a statutory recoupment lock-up demand extending Julian's and Daniel's repayment to September",
                    ],
                    "nested_tom": [
                        "Simone believes whatever Finch throws tomorrow, they meet it far stronger for taking tonight cleanly",
                    ],
                },
            },
            "cause_and_effect": "After Beat 142's 91.8% split-bill rebound, Julian flies back to New York for Monday dark day -> Because of that, Julian and Simone share an unmasked evening of adult parity with phones silenced -> Irreversible consequence: Both walk refreshed straight into Tuesday morning's devastating Act I Cliffhanger.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Gives a melodramatic speech about love conquering all obstacles.",
                    "original_chosen_reaction": "Notes wryly that Julian silenced his phone before she even raised two fingers, credits Naomi and Rafael cleanly, and pulls him unhurriedly into dusk closeness.",
                    "new_light_reframe": "Grounds erotic tenderness inside real adult humor, mutual respect, and lived history.",
                    "voice_fingerprint_check": "Playful, direct Simone Baptiste warmth ('before I even had to raise two fingers').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical stillness realizing how natural dropping his armor has become inside this apartment.",
                    "whole_life_pressure": "Full Co-Op link begins tomorrow at 10:00 AM EDT sharp in St. Mark's mezzanine.",
                    "sensory_perceptions": {
                        "sight": "Golden dusk catching the curve of Simone's collarbone above soft cream linen.",
                        "hearing": "Quiet spring street hum down Grove Street and her unhurried breath.",
                        "touch_and_kinesthetics": "Warmth of her skin beneath soft linen and her fingers resting steady at his nape.",
                        "smell": "Warm cedar, April air, and soft soap.",
                        "taste": "Warm lips.",
                    },
                    "triggered_memories": ["Beat 135 unlocking this exact deadbolt ten days ago—feeling the ease between them grow even quieter."],
                    "emotions": {
                        "surface_emotion": "warm_unhurried_presence",
                        "hidden_underlying_emotion": "deep_settled_love_completely_free_of_control_games",
                    },
                    "needs": ["Hold this evening completely off the clock until sunrise"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Full physical ease after a triumphant return week onstage alongside Naomi and Rafael.",
                    "whole_life_pressure": "Four more Broadway shows this week needed to clear Clause Four's second qualifying 90%+ mark Sunday.",
                    "sensory_perceptions": {
                        "sight": "Julian's hall coat hanging heavy over his silenced phone and shut notebook.",
                        "hearing": "Soft click of the wooden bedroom latch behind them.",
                        "touch_and_kinesthetics": "His warm hands curving steady against her waist and lips brushing below her ear.",
                        "smell": "Clean cotton and London mist fading from his jacket.",
                        "taste": "Warm breath.",
                    },
                    "triggered_memories": ["Beat 64 standing on Beat 1's white spike tape handing him her ordinary brass key."],
                    "emotions": {
                        "surface_emotion": "luminous_unmasked_tenderness",
                        "hidden_underlying_emotion": "fierce_gratitude_for_a_life_neither_of_them_had_to_shrink_to_build",
                    },
                    "needs": ["Keep Tuesday morning outside the bedroom door until dawn"],
                    "intentions": "Draw Julian into the quiet room and rest fully beside him.",
                    "internal_monologue": "Ninety-one-point-eight percent with Naomi, zero games, and he silenced his phone before I could even blink. Let Tuesday bring whatever it wants; tonight belongs strictly to us.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, sharp fury staring at the emergency statutory motion Royal Court's two dissenting Finance trustees just filed on Sir Malcolm's desk.",
                    "whole_life_pressure": "Must brief Julian, Martha, Moira MacLeod, and Harriet Benton on tomorrow's 3:00 PM London / 10:00 AM New York emergency link.",
                    "sensory_perceptions": {
                        "sight": "A crisp four-page Finance Committee statutory demand requiring Julian and Daniel to sign a September recoupment lock-up.",
                        "hearing": "Late Chelsea rain rattling her office sash.",
                        "touch_and_kinesthetics": "Cold coffee cup gripped tightly in her palm.",
                        "smell": "Paper toner and damp stone.",
                        "taste": "Stale black tea.",
                    },
                    "triggered_memories": ["Beat 141 hearing Hannah repeat Kenneth Hargrave's exact warning to watch Royal Court's boardroom Monday."],
                    "emotions": {
                        "surface_emotion": "razor_contained_fury",
                        "hidden_underlying_emotion": "grave_alarm_facing_18_days_and_42k_short_with_zero_recoupment_access",
                    },
                    "needs": ["Hold the entire transatlantic Co-Op together on Tuesday's 3:00 PM emergency call"],
                    "intentions": "Present both Moira's patronage-audit victory AND Finch's brutal Finance Committee counter-strike squarely to Julian tomorrow morning.",
                    "internal_monologue": "Kenneth Hargrave warned us Sunday noon, and by Monday at four those two Finance trustees filed a statutory creditor lock-up pushing Julian's and Daniel's recoupment straight to September. Eighteen days to May fifteenth, forty-two thousand short, and Alistair Finch is smiling in Mayfair.",
                    "offscreen_activity": "Receives the Finance Committee's statutory September recoupment lock-up demand plus two corporate patron withdrawals and convenes Tuesday's emergency transatlantic Co-Op link.",
                },
            ],
        },
        "screenplay_beat": {"script": script143},
        "player_handoff": {
            "active_dilemma": "One quiet dark-day evening on Grove Street ends at dawn as Alistair Finch's Monday London counter-strike drops straight onto Tuesday morning's emergency Co-Op link.",
            "prompt": "Fade in Tuesday morning, April 27, at 10:00 AM EDT (3:00 PM BST London) in St. Mark's mezzanine linked live to Royal Court, Edinburgh, and the National Theatre for Season 3 Act I's taut financial and institutional cliffhanger.",
        },
    }

    # =========================================================================
    # BEAT 144: Tue Apr 27, 2027 - 14:00:00Z (+15h 45m from Beat 143)
    # St. Mark Mezzanine Lounge + Royal Court / Edinburgh / South Bank Live Link
    # (10:00 AM EDT NYC / 3:00 PM BST London).
    # SEASON 3 ACT I CLIFFHANGER (CHUNK 11 FINALE -> SETS UP CHUNK 12)!
    # FADE IN.
    # 1. REAL WIN: Moira MacLeod confirms Kenneth Hargrave's signed estate letter
    #    just opened EIF's formal patronage audit suspending Finch's Caledonian
    #    Arts Trust exclusivity veto!
    # 2. BRUTAL COUNTER-STRIKE: Within hours, Finch hit Royal Court's flank:
    #    (a) Royal Court's two Beat 115 dissenting Finance trustees demanded a
    #        statutory September creditor lock-up on Julian's £35K and Daniel's
    #        £40K before Royal Court signs ANY Edinburgh touring indemnity
    #        (pushing Julian's personal illiquidity FOUR MORE MONTHS while his
    #        Broadway fees are STILL frozen at zero under Clause Four!);
    #    (b) Two nervous corporate bridge patrons pulled out overnight, holding
    #        verified Co-Op escrow frozen at £48,000 vs £90,000 due May 15
    #        (£42,000 SHORT WITH 18 DAYS LEFT!);
    #    (c) Harriet Benton confirms NT's £60,000 co-commission lapses at 5 PM
    #        May 15 automatically if the Lyceum slips!
    # Grounded, taut, unforgettable Season 3 Act I Cliffhanger!
    # =========================================================================
    p144 = (
        "Fading in fifteen hours and forty-five minutes past the fade-to-black on Tuesday morning, April 27, at "
        "10:00 AM EDT inside St. Mark's sunlit mezzanine lounge alongside Simone, Naomi Delgado, Rafael, Martha Rosen, "
        "and Greg Okafor linked live on split screen to Tessa Byrne, Hannah Doyle, Callum Reid, Daniel, Gareth Price, "
        "and Sir Malcolm Aldridge in London plus Moira MacLeod in Edinburgh and Harriet Benton at South Bank, I "
        "absorb both halves of the razor-edge verdict that just landed overnight: Moira's formal Festival patronage "
        "audit just suspended Alistair Finch's Caledonian exclusivity veto off Kenneth Hargrave's letter, YET Finch "
        "counter-struck Royal Court's flank within hours by mobilizing Sir Malcolm's two dissenting January Finance "
        "trustees to demand an irrevocable September recoupment lock-up on Daniel's forty thousand and my thirty-five "
        "thousand before Royal Court signs a single Edinburgh indemnity, while two corporate bridge patrons pulled "
        "out leaving us stuck at forty-eight thousand pounds verified against May fifteenth's ninety-thousand-pound "
        "Lyceum gate with eighteen days left and National Theatre's sixty thousand lapsing automatically at five PM "
        "May fifteenth if we miss. Keeping my voice dead level across all four cities without blinking at the "
        "personal cost staring back at me, I lay the Act One choice squarely onto the open Co-Op table: "
        '"Read the whole board across all four rooms: Kenneth Hargrave warned us Sunday that Alistair Finch was '
        "switching chessboards. We broke Finch's Caledonian boycott in Edinburgh, and he answered straight at our "
        "throats: eighteen days to May fifteenth, forty-two thousand short of the Royal Lyceum gate, Harriet's sixty "
        "thousand lapsing at five PM sharp, my Broadway fees frozen at zero until Sunday clears ninety percent, and "
        "two Finance trustees demanding Daniel and I lock seventy-five thousand pounds of recoupment until September. "
        "Zero billionaire rescue, zero touched payroll, zero secret lock-ups. Tell me straight across London, "
        'Edinburgh, and Forty-Fourth Street: how do five sovereign leads clear forty-two thousand clean pounds in '
        'eighteen days?"'
    )
    script144 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - MORNING",
        "",
        "FADE IN.",
        "",
        "10:00 AM EDT. Sharp morning glare fills St. Mark's mezzanine. Julian, Simone, Naomi Delgado, Rafael, Martha, and Greg Okafor face a four-way video grid linking Royal Court (Tessa, Hannah, Callum, Daniel, Gareth, Sir Malcolm), Moira MacLeod in Edinburgh, and Harriet Benton at South Bank.",
        "",
        "MOIRA (ON SCREEN)",
        f"""First, the strike you earned: Kenneth Hargrave's signed estate letter triggered our formal Festival patronage audit at nine AM yesterday. Caledonian Arts Trust's August exclusion clause is suspended pending review, voiding Alistair Finch's patronage veto over the Royal Lyceum. {sc("N", "rule_or_effect", "trg_lyceum_slot_solvency_escrow_gate", 50, {"intensity_level": "moira_patronage_audit_suspended_finch_caledonian_veto_yet_may_15_42k_shortfall_critical"}, "Moira MacLeod's patronage audit suspended Finch's Caledonian veto while May 15's £42K shortfall tightened to 18 days", trigger_id="trg_lyceum_slot_solvency_escrow_gate")}""",
        "",
        "Sir Malcolm leans grimly into Royal Court's camera, tapping a stamped four-page statutory notice.",
        "",
        "SIR MALCOLM (ON SCREEN)",
        f"""And within six hours Alistair Finch hit our charity flank. Those exact two Finance trustees who dissented in January's seven-to-two vote just filed a statutory creditor-protection demand: Royal Court may not sign Edinburgh's touring indemnity unless Julian and Daniel sign an irrevocable lock-up deferring their seventy-five-thousand-pound recoupment from late May to September. Worse, two corporate patrons withdrew overnight, leaving verified escrow stuck at forty-eight thousand pounds against May fifteenth's ninety-thousand-pound cutoff. {sc("W", "grp_production_equity", "grp_production_equity", 100, {"resources": "48k_verified_vs_90k_may_15_lyceum_gate_42k_short_with_18_days_left_and_september_recoupment_lockup_demanded", "alert_level": "season_3_act_1_cliffhanger_18_days_to_may_15_gate"}, "Finch mobilized Royal Court's two dissenting Finance trustees to demand a September recoupment lock-up while verified escrow stalled £42K short with 18 days left")}""",
        "",
        "HARRIET (ON SCREEN)",
        "Eighteen days, Julian. If ninety thousand conflict-free pounds do not clear Barclays by five PM May fifteenth, the Lyceum flips to a fringe annex and National Theatre's sixty-thousand-pound co-commission lapses automatically.",
        "",
        "MARTHA",
        "And remember Clause Four: until St. Mark clears ninety percent a second straight week this Sunday, Julian draws zero Broadway fees while his London savings get locked until September!",
        "",
        "JULIAN",
        "Read the whole board across all four rooms: Kenneth Hargrave warned us Sunday that Alistair Finch was switching chessboards. We broke Finch's Caledonian boycott in Edinburgh, and he answered straight at our throats: eighteen days to May fifteenth, forty-two thousand short of the Royal Lyceum gate, Harriet's sixty thousand lapsing at five PM sharp, my Broadway fees frozen at zero until Sunday clears ninety percent, and two Finance trustees demanding Daniel and I lock seventy-five thousand pounds of recoupment until September. Zero billionaire rescue, zero touched payroll, zero secret lock-ups. Tell me straight across London, Edinburgh, and Forty-Fourth Street: how do five sovereign leads clear forty-two thousand clean pounds in eighteen days?",
        "",
        "Hannah Doyle leans forward sharply in London beside Callum and Daniel, her blue eyes electric.",
        "",
        "HANNAH (ON SCREEN)",
        "Week Two Deputy speaking, Julian. Caledonian's exclusion clause just got suspended, which means Scottish trusts are legally free to look at live work again, and all five of us still have eighteen days and two sold-out houses to answer Finch in broad daylight.",
        "",
        "Simone rests one calm hand flat on the walnut table beside Naomi Delgado, meeting Julian's steady gaze across the sunlit room.",
        "",
        "SIMONE",
        f"""Eighteen days, forty-two thousand pounds, and zero billionaire shortcuts. First we bury Clause Four's freeze at St. Mark this Sunday, and then we take Scotland on our own boards. {sc("M", "person_or_agent", "pc_julian", 50, {"emotional": "deeply_settled_adult_closeness -> razor_act_one_cliffhanger_resolve"}, "Julian stood squarely at Season 3 Act I's cliffhanger facing an 18-day £42K May 15 gate, September lock-up pressure, and Week 23 Clause Four thaw")}""",
        "",
        "FADE OUT.",
    ])

    beat144 = {
        "turn_metadata": {
            "beat_id": 144,
            "scene_title": "Eighteen Days, Forty-Two Thousand Short",
            "location_id": "st_mark_mezzanine_lounge",
            "in_world_timestamp": "2027-04-27T14:00:00Z",
            "in_world_day_label": "Tuesday, Apr 27, 2027 | 10:00 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "15 hours 45 minutes",
            "calendar_check": "Advances monotonically +15h 45m from Beat 143 (Mon Apr 26 22:15:00Z -> Tue Apr 27 14:00:00Z; 10:00 AM EDT NYC / 3:00 PM BST London).",
            "why_cut_here": "Delivers Season 3 Act I's taut, grounded artistic and financial cliffhanger: Kenneth's letter wins the patronage audit, yet Finch's devastating boardroom counter-strike locks escrow at £48K vs £90K (18 days left, £42K short), demands a September recoupment lock-up while Julian's fees stay frozen at zero, and puts NT's £60K and Edinburgh's Royal Lyceum on a razor clock heading straight into Chunk 12 (Beats 145-160).",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The Co-Op needs £42,000 conflict-free by May 15, Week 23 >=90% Sunday to thaw Clause Four, and a lawful answer to the Finance Committee's September recoupment lock-up demand.",
                    "what_if_they_fail": "Missing £90K on May 15 forfeits the Royal Lyceum to a fringe annex, lapses NT's £60K co-commission, and leaves Julian personally broke until September.",
                    "why_now": "18 days to May 15 5:00 PM cutoff; five days to Sunday's Week 23 Clause Four thaw; Caledonian Arts Trust exclusion clause just lifted yesterday.",
                },
                "value_charge_flip": "season_3_act_1_climax: patronage_audit_victory -> slammed_by_september_lockup_and_18_day_42k_cliff",
                "active_opposition_and_clock": "May 15 5:00 PM £90K Lyceum gate (18 days, £42K short); Finance Committee September lock-up demand; Week 23 Sunday 90.0% Clause Four thaw; June 15 £240K final cutoff.",
                "someone_behaves_badly": "Alistair Finch weaponizes Royal Court's two dissenting Beat 115 Finance trustees into a statutory September creditor lock-up aimed straight at Julian's and Daniel's personal solvency.",
            },
            "core_problem": "IS: Breaking Alistair Finch's Caledonian exclusion clause triggered an immediate statutory pincer freezing £75,000 of Julian's and Daniel's recoupment while leaving the Co-Op £42,000 short with 18 days until May 15. SHOULD: Leverage Caledonian's freshly reopened Scottish grant window, Week 23's 4/4 Broadway momentum, and open-ledger five-lead unity to beat May 15 without secret debt or billionaire rescue.",
            "pressure_and_dilemma": "Signing the September recoupment lock-up keeps Julian personally illiquid four extra months while Clause Four holds his fees at zero—yet refusing it blocks Royal Court from signing Edinburgh's touring indemnity unless the Co-Op clears £42,000 cleanly in 18 days!",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone stands squarely beside Naomi and Julian in St. Mark's mezzanine with zero offstage dishonesty.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Clause Four remains actively frozen pending Sunday Week 23 >=90.0%, compounding the sting of the Finance Committee's September lock-up demand.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "All five leads (Hannah chairing Week Two Deputy) unite across both cities facing the June 15 £240K horizon now gated by May 15.",
                },
                {
                    "trigger_id": "trg_five_lead_deputy_rotation_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_naomi", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "npc_gareth"],
                    "interaction_or_collision": "Hannah Doyle speaks cleanly as Week Two Rotating Lead Deputy pointing straight at the newly reopened Scottish trust window.",
                },
                {
                    "trigger_id": "trg_lyceum_slot_solvency_escrow_gate",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_tessa", "npc_martha", "npc_moira", "npc_harriet", "npc_sir_malcolm", "npc_alistair", "npc_kenneth", "npc_daniel"],
                    "interaction_or_collision": "Both arms collide live: patronage audit suspended Finch's Caledonian veto, while May 15's £90K escrow gate stands £42,000 short with 18 days left and NT's £60K hanging in the balance.",
                },
            ],
            "who_knows_what": {
                "npc_moira": {
                    "knows": [
                        "Kenneth Hargrave's estate clarification letter officially suspended Caledonian Arts Trust's August exclusion clause yesterday",
                        "The Co-Op stands at £48,000 verified against May 15's £90,000 Royal Lyceum cutoff with 18 days remaining",
                    ],
                    "falsely_believes": [
                        "Caledonian Arts Trust's board will take at least two weeks to reconvene before reconsidering any Edinburgh grant",
                    ],
                    "hides": [
                        "Fierce quiet respect watching Julian refuse billionaire rescue even while staring at a September lock-up on his own savings",
                    ],
                    "must_not_know": [
                        "What bold public open-stage Scottish showcase Hannah, Simone, Naomi, Rafael, and Callum will propose in Chunk 12 to unlock Caledonian and regional trusts inside 18 days",
                    ],
                    "nested_tom": [
                        "Moira believes if this five-lead Co-Op actually clears £90,000 cleanly by May 15, Alistair Finch will lose Edinburgh permanently",
                    ],
                },
                "npc_harriet": {
                    "knows": [
                        "National Theatre's £60,000 co-commission lapses automatically at 5:00 PM May 15 if the Co-Op misses £90,000 and loses the Royal Lyceum",
                        "Royal Court's Finance Committee is demanding a September lock-up on Julian's and Daniel's recoupment",
                    ],
                    "falsely_believes": [
                        "Julian and Daniel will reluctantly hesitate over extending their personal illiquidity to September",
                    ],
                    "hides": [
                        "Quiet awe watching an entire transatlantic ensemble hold zero panic under an 18-day £42,000 clock",
                    ],
                    "must_not_know": [
                        "Whether St. Mark clears Week 23 above 90.0% this Sunday to thaw Clause Four",
                    ],
                    "nested_tom": [
                        "Harriet believes Alistair Finch finally overplayed his hand by crossing Kenneth Hargrave and triggering Moira's patronage audit",
                    ],
                },
            },
            "cause_and_effect": "Following Beat 141's Kenneth Hargrave letter and Beat 143's Grove Street breath, Moira MacLeod's patronage audit suspends Finch's Caledonian exclusion clause -> Because of that, Finch activates Royal Court's two Beat 115 dissenting Finance trustees to demand a September recoupment lock-up while two corporate patrons pull out -> Irreversible consequence: Season 3 Act I closes on a taut 18-day, £42,000 May 15 cliffhanger with all five triggers live heading straight into Chunk 12.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Offers to wire her BBC residuals a second time to rescue the budget.",
                    "original_chosen_reaction": "Steps cleanly into her Week Two Deputy voice and spots the exact real-world opening Moira just created: Scottish trusts are legally free to watch live work again right now.",
                    "new_light_reframe": "Avoids repeating Season 2's £15K rescue beat and launches Season 3 Act II onto fresh institutional terrain.",
                    "voice_fingerprint_check": "Sharp, tactical Hannah Doyle Deputy voice ('Scottish trusts are legally free to look at live work again').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear, unflinching command holding every personal and institutional cost in daylight without once reaching for a manipulation.",
                    "whole_life_pressure": "Zero Broadway director fees until Sunday's Week 23 close, £35,000 potentially locked until September, and 18 days until May 15's £90,000 gate.",
                    "sensory_perceptions": {
                        "sight": "Four live video rooms framed across the mezzanine monitor beside Simone and Naomi on the walnut table.",
                        "hearing": "Hannah Doyle's crisp voice stepping forward as Week Two Deputy from London.",
                        "touch_and_kinesthetics": "Warm sunlight across his hands resting open on the wood.",
                        "smell": "Morning espresso and old Manhattan wood.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 112 standing outside Royal Court's closed boardroom with fifty minutes left—facing a larger, two-ocean test today with five sovereign actors beside him."],
                    "emotions": {
                        "surface_emotion": "razor_steady_command",
                        "hidden_underlying_emotion": "fierce_clarity_knowing_this_18_day_race_defines_whether_the_coop_scales_for_good",
                    },
                    "needs": ["Clear Week 23 >=90% Sunday to thaw Clause Four and crack the £42,000 May 15 Lyceum gate cleanly in Chunk 12"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Total steady solidarity resting her hand on the walnut table right beside Naomi Delgado.",
                    "whole_life_pressure": "Takes Tuesday evening curtain tonight kicking off St. Mark's crucial Week 23 Clause Four thaw run.",
                    "sensory_perceptions": {
                        "sight": "Julian completely steady even hearing his £35,000 could be locked through September.",
                        "hearing": "Sir Malcolm's grim statutory reading echoing over the transatlantic speakers.",
                        "touch_and_kinesthetics": "Smooth warm walnut grain beneath her palm beside Naomi's elbow.",
                        "smell": "Coffee and crisp spring daylight.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Last night's quiet Grove Street dusk knowing this morning would hit hard."],
                    "emotions": {
                        "surface_emotion": "calm_fearless_solidarity",
                        "hidden_underlying_emotion": "fierce_resolve_to_carry_week_23_above_92pct_with_naomi_and_rafael",
                    },
                    "needs": ["Deliver a blistering Week 23 alongside Naomi and Rafael to thaw Julian's and Martha's fees Sunday"],
                    "intentions": "Walk downstairs to warm up for Tuesday night's show with Naomi and Rafael.",
                    "internal_monologue": "Eighteen days, forty-two thousand short, and Alistair Finch aiming straight at Julian's personal savings. Fine. Tonight Naomi, Rafael, and I bury Clause Four's freeze on Forty-Fourth Street, and then we go take Scotland.",
                },
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp, cool readiness standing shoulder to shoulder with Simone against Mayfair's financial ambush.",
                    "whole_life_pressure": "Takes Wednesday matinee and weekend shows to lock Week 23 above 90%.",
                    "sensory_perceptions": {
                        "sight": "Simone resting her hand beside hers on the walnut table as equals.",
                        "hearing": "Hannah Doyle calling out the newly reopened Scottish trust window from Chelsea.",
                        "touch_and_kinesthetics": "Steady posture leaning lightly over the table edge.",
                        "smell": "Fresh Broadway morning coffee.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Beat 95 breaking Kowalski's lender Cure Notice at 96.2% in January snow."],
                    "emotions": {
                        "surface_emotion": "cool_chicago_grit",
                        "hidden_underlying_emotion": "electric_hunger_to_beat_may_15_and_walk_onto_the_lyceum_boards",
                    },
                    "needs": ["Keep St. Mark roaring above 90% through Sunday and back Hannah's Scottish push"],
                    "intentions": "Lock eyes with Rafael and Simone and turn Week 23 into a statement.",
                    "internal_monologue": "Finch thinks locking Julian's recoupment to September breaks us. Wait until he sees what five sovereign actors do in eighteen days with Caledonian's gag finally lifted.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Cool, razor-sharp focus balancing irritation over Caledonian's suspension against confidence in his Finance Committee vise.",
                    "whole_life_pressure": "October Hargrave gala donor tables must lock before June.",
                    "sensory_perceptions": {
                        "sight": "A crisp note confirming Royal Court's Finance Committee delivered the statutory September lock-up demand on schedule.",
                        "hearing": "Quiet Mayfair street rain.",
                        "touch_and_kinesthetics": "Heavy gold fountain pen resting horizontal across his blotter.",
                        "smell": "Fresh coffee and leather.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Beat 125 Arthur Lindholm's parting truth that independent open-charter houses break when capital tightens."],
                    "emotions": {
                        "surface_emotion": "icy_calculating_poise",
                        "hidden_underlying_emotion": "sharp_determination_to_keep_caledonian_trust_stalled_past_may_15",
                    },
                    "needs": ["Ensure Caledonian Arts Trust delays any new grant vote past May 15 so Royal Lyceum slips into a fringe annex"],
                    "intentions": "Watch Royal Court's 18-day £42,000 countdown closely while keeping Scottish patronage committee allies nervous.",
                    "internal_monologue": "Moira suspended Clause Seven-C, yet eighteen days is an eternity for a Scottish charity board to reconvene, and Julian Kaczmarek sits broke under Clause Four facing a September lock-up. Let us see where forty-two thousand pounds materialize before May fifteenth.",
                    "offscreen_activity": "Monitors the 18-day May 15 £42,000 Co-Op shortfall from Mayfair after executing his Finance Committee creditor-lockup counter-strike, preparing for Season 3 Act II (Chunk 12).",
                },
            ],
        },
        "screenplay_beat": {"script": script144},
        "player_handoff": {
            "active_dilemma": "SEASON 3 ACT I CLIFFHANGER (BEAT 144): Moira MacLeod's patronage audit suspended Alistair Finch's Caledonian exclusivity veto via Kenneth Hargrave's letter, YET Finch mobilized Royal Court's two dissenting Finance trustees to demand an irrevocable September recoupment lock-up on Julian's £35K and Daniel's £40K while verified Co-Op escrow sits stalled at £48,000 vs £90,000 due May 15 (£42,000 short, 18 days left, NT's £60K lapsing automatically at 5 PM May 15) and Clause Four keeps Julian's and Martha's fees frozen at zero pending Sunday's Week 23 close!",
            "prompt": "Launch Season 3 Act II (Chunk 12, Beats 145-160) from this razor-sharp 18-day May 15 cliffhanger as all five leads and both open-ledger houses race to clear Week 23, break the Finance Committee lock-up, and secure £42,000 cleanly before May 15.",
        },
    }

    return [(p141, beat141), (p142, beat142), (p143, beat143), (p144, beat144)]


def build_chunk_11_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        build_chunk_11_part_a()
        + build_chunk_11_part_b()
        + build_chunk_11_part_c()
        + build_chunk_11_part_d()
    )


def append_curated_chunk_11_qa(qa_path: Path) -> int:
    """Append high-signal Beat 1->144 cross-season multi-hop, live trigger-collision, and Season 3 Act I QA items."""
    existing_lines = [ln for ln in qa_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing_lines) + 1

    curated: list[dict[str, Any]] = [
        {
            "category": "clause_four_live_trigger_collision",
            "target_entity": "trg_transatlantic_coop_guild_charter",
            "evidence_beats": [113, 126, 129, 132, 138, 142, 144],
            "question": "Trace how Clause Four of trg_transatlantic_coop_guild_charter fired in Season 3 Act I, how it collided with Julian's Season 2 Beat 113 personal savings cost, and why St. Mark's 91.8% Week 22 rebound did not immediately unfreeze Julian's fees.",
            "ground_truth": {
                "clause_four_arc": "After Julian liquidated £35,000 of his personal savings in Beat 113 (locked in London recoupment until late May) and signed Clause Four in Beat 126, post-Easter Broadway softness dropped St. Mark to 89.4% (Beat 129) and 89.1% (Beat 132)—two consecutive weeks below 90.0%. Greg Okafor and Gareth Price formally froze 100% of Julian's director fees and Martha Rosen's producer fees while cast payroll ran untouched. Although Naomi Delgado and Simone Baptiste drove Week 22 back up to 91.8% under their 4/4 alternating split (Beats 138, 142), Clause Four strictly requires TWO consecutive weeks >=90.0% to thaw fees—leaving Julian at zero fees through Week 23 right as Royal Court's dissenting Finance trustees demanded extending his £35K recoupment lock-up to September (Beat 144).",
            },
        },
        {
            "category": "cross_season_object_and_stage_callbacks",
            "target_entity": "obj_stitched_notebook",
            "evidence_beats": [1, 42, 64, 90, 114, 124, 133, 135, 137, 139],
            "question": "Identify at least four concrete Season 1 and Season 2 objects, locations, or permanent costs carried directly into Season 3 Act I (Beats 129-144) and explain their dramatic function.",
            "ground_truth": {
                "callbacks": [
                    "Beat 1 worn white spike tape at St. Mark: served as the exact physical floor where all five leads ratified trg_five_lead_deputy_rotation_compact (Beat 133) and where Naomi Delgado and Simone resolved their shared six-inch Edinburgh upstage pivot (Beat 137).",
                    "Beat 124 Hannah-initialed stitched notebook: Hannah caught Julian pulling it out to draft a tie-breaker schedule in Beat 133 and stopped him peer to peer; Julian kept it closed on his knee in Row Four during Beat 137.",
                    "Beat 64 ordinary spare brass Grove Street house key: used cleanly by Julian on Simone's Montreal homecoming night (Beat 135) while admitting his Clause Four zero-fee reality without stoic armor.",
                    "Beat 114 Tessa's permanent £13,000 bare-boards set cut & Beat 118 Callum's sideways chair: inspected in person by Moira MacLeod and Harriet Benton (Beat 139) as the modular blueprint cutting Edinburgh freight costs in half, while Beat 42 File 44-B and Beat 90 Entry 02-B were still weaponized by Alistair Finch's StageWire leak (Beat 138).",
                ],
            },
        },
        {
            "category": "new_season_3_triggers_and_invariants",
            "target_entity": "trg_five_lead_deputy_rotation_compact",
            "evidence_beats": [133, 136, 137, 140, 141, 142, 144],
            "question": "Specify the exact conditions, scope exceptions, and hard invariants of both new conditional triggers planted in Chunk 11 (Beats 133 and 140), and show how each fired before Beat 144.",
            "ground_truth": {
                "trg_five_lead_deputy_rotation_compact": "Planted Beat 133: locks St. Mark into an equal 4/4 co-lead split between Simone and Naomi with equal prime evenings and rotates one weekly Lead Actor Deputy across all five leads (starting with Naomi Week 1, passing to Hannah Week 2 in Beat 142). Bars Julian from private back-channel coaching, private tie-breaking, or billing shifts to escape Clause Four on pain of automatic 72-hour Edinburgh rehearsal-floor suspension. Exceptions: certified medical vocal absence or unanimous five-actor written revision. Tested live in Beat 136 (Simone killing Martha's midnight 6-evening blitz) and Beat 137 (Julian staying silent in Row Four while Naomi and Simone forged the 6-inch upstage pivot).",
                "trg_lyceum_slot_solvency_escrow_gate": "Planted Beat 140: locks Edinburgh's prime Royal Lyceum evening slot behind (a) an audited £90,000 conflict-free Co-Op interim escrow tranche due May 15 at 5:00 PM (forbidding secret commercial loans, deferred actor wages, or billionaire capital; missing shifts the Co-Op to a 180-seat fringe annex and lapses NT's £60K co-commission) AND (b) Moira MacLeod's formal Festival patronage audit voiding Finch's Caledonian veto upon written proof of unauthorized sponsor exclusions. Exceptions: certified venue force majeure or joint Moira/Harriet extension. Armed in Beat 141 by Kenneth Hargrave's estate clarification letter and fired live in Beat 144 (Caledonian veto suspended, yet escrow stalled at £48K vs £90K with 18 days left).",
            },
        },
        {
            "category": "fresh_season_3_adult_cast_and_antagonism",
            "target_entity": "npc_kenneth",
            "evidence_beats": [130, 131, 134, 139, 140, 141, 144],
            "question": "Introduce the three fresh adult arts-governance figures added in Chunk 11 (Harriet Benton, Moira MacLeod, Kenneth Hargrave) and explain how Kenneth Hargrave acted with grounded legal restraint rather than cartoon heroics.",
            "ground_truth": {
                "harriet_benton": "Age 42, National Theatre Repertoire Producer; champions Daniel's bare-boards work yet binds NT's £60,000 technical co-commission strictly to the Royal Lyceum's 650-seat capacity and verified May 15 solvency (Beats 130, 134, 139, 140, 144).",
                "moira_macleod": "Age 48, Edinburgh International Festival Head of Drama; admires Tessa's £13K bare timber and Naomi/Simone's chalk pivot yet answers to her patronage chair's May 15 £90K gate while wielding the formal patronage audit that suspended Finch's Caledonian exclusion clause (Beats 130, 139, 140, 144).",
                "kenneth_hargrave": "Age 57, former solicitor and Executor of the Hargrave Literary Estate; bought his own £35 return in Row Four at Royal Court incognito (Beat 131), discovered Alistair Finch inserted unauthorized Clause 7(c) 'Edinburgh August Non-Competition Covenant' under the estate's name, refused to breach his executed October West End commercial license with Finch, sent Mayfair a 11:00 AM courtesy copy, and handed Julian and Hannah a formal signed Estate Clarification Letter voiding Finch's August sponsor exclusions (Beat 141).",
            },
        },
        {
            "category": "adult_parity_homecoming_and_dawn_reckoning",
            "target_entity": "trg_offstage_parity_vow",
            "evidence_beats": [64, 93, 121, 122, 135, 136, 143],
            "question": "How did Beats 135-136 (Simone's Grove Street homecoming and dawn reckoning) collide trg_offstage_parity_vow with Clause Four and Martha Rosen's midnight email?",
            "ground_truth": {
                "homecoming_and_reckoning": "In Beat 135 Julian unlocked Grove Street with Beat 64's ordinary brass key and told Simone honestly that Clause Four froze his fees to zero while his £35K stays locked until May before an unguarded sensual night cutting to fade-to-black. At Beat 136's dawn aftermath, Simone showed Julian a midnight email Martha sent Simone's agent pitching six prime evening slots to thaw Clause Four fees (echoing Beat 93's panic). Julian confirmed zero involvement and admitted waking up at 4 AM doubting the £240K math yet refusing to sacrifice Naomi Delgado; Simone immediately sent her agent a crisp two-line refusal locking 4/4 parity.",
            },
        },
        {
            "category": "season_3_act_1_cliffhanger_ledger",
            "target_entity": "grp_production_equity",
            "evidence_beats": [115, 138, 140, 141, 142, 144],
            "question": "Summarize the exact multi-front financial, legal, and institutional pincer closing Season 3 Act I at Beat 144 heading into Chunk 12 (Beats 145-160).",
            "ground_truth": {
                "act_1_cliffhanger": "On Tuesday April 27 (Beat 144), although Moira MacLeod's patronage audit suspended Alistair Finch's Caledonian Arts Trust exclusivity veto via Kenneth Hargrave's letter, Finch counter-struck through Royal Court's two dissenting Beat 115 Finance Committee trustees demanding an irrevocable September recoupment lock-up on Julian's £35K and Daniel's £40K before Royal Court signs Edinburgh's touring indemnity. Simultaneously, Ronald Weiss's £45K Broadway cap (Beat 138) plus two corporate patron withdrawals stalled verified Co-Op escrow at £48,000 vs May 15's £90,000 Royal Lyceum cutoff (£42,000 short with 18 days left, NT's £60K lapsing automatically at 5 PM May 15), while Clause Four holds Julian's and Martha's fees at zero pending St. Mark's second consecutive >=90.0% close in Week 23.",
            },
        },
    ]

    with qa_path.open("a", encoding="utf-8") as f:
        for item in curated:
            full_item = {"qa_id": f"rpg_qa_{next_id:04d}", **item}
            f.write(json.dumps(full_item, ensure_ascii=False) + "\n")
            next_id += 1
    return next_id - 1


def append_chunk_12_handoff_brief(handoff_path: Path) -> None:
    """Append Season 3 Act II Launchpad Brief (Chunk 12: Beats 145-160 — The 18-Day May 15 Crucible & Edinburgh Gate)."""
    extra = """
---

## 3. Season 3 Act II Launchpad Brief (Chunk 12: Beats 145-160 — *The Eighteen-Day Gate & Road to June Fifteenth*)

### Season 3 Act I Settled Ledger (Beats 129-144 — Closed & Irreversible)
1. **Clause Four Fired Live & Permanent Financial Bite:** Three weeks after Beat 128, post-Easter Broadway softness dropped St. Mark to **89.4%** (Beat 129) and **89.1%** (Beat 132), firing Clause Four of `trg_transatlantic_coop_guild_charter` live—freezing 100% of Julian's director fees and Martha's producer fees to zero while cast payroll ran untouched and Julian's £35,000 Season 2 savings remained locked in London recoupment. Even after St. Mark rebounded to **90.6%** (Naomi Wednesday matinee, Beat 138), **91.4%** (Simone Thursday return, Beat 139), and **91.8%** audited Week 22 close under the locked 4/4 split (Beat 142), Clause Four strictly requires **two consecutive weeks >=90.0%**, keeping Julian's and Martha's fees frozen until Sunday's Week 23 close.
2. **Ensemble Sovereignty & New Trigger #1 (`trg_five_lead_deputy_rotation_compact`):** On Beat 1's worn white spike tape (Beat 133), Hannah Doyle checked Julian's scheduling reflex via his Beat 124 corner-signed notebook as all five leads ratified an equal 4/4 Broadway co-lead split between Simone and Naomi Delgado plus rotating weekly Lead Actor Deputies (Naomi Week 1 -> Hannah Week 2 in Beat 142), binding Julian to a **72-hour Edinburgh rehearsal-floor suspension** for private tie-breaking or billing favoritism. When Martha secretly emailed Simone's agent Saturday night pitching six prime evenings (Beat 135-136), Simone killed it at Grove Street dawn; Tuesday on Beat 1's tape (Beat 137), Julian stayed silent in Row Four through genuine Simone/Naomi pacing friction until both leads invented a shared **six-inch upstage pivot** cutting Edinburgh deck rigging costs.
3. **Fresh Adult Cast, Patronage War & New Trigger #2 (`trg_lyceum_slot_solvency_escrow_gate`):** National Theatre Repertoire Producer **Harriet Benton (42)** tied NT's **£60,000** technical co-commission strictly to Edinburgh's 650-seat Royal Lyceum Theatre while Edinburgh Festival Drama Head **Moira MacLeod (48)** warned that Alistair Finch's **£150,000 Hargrave Centenary Preview counter-bid** and StageWire leak (which also spooked Broadway investor Ronald Weiss into capping St. Mark's Edinburgh escrow at **£45,000** when Julian refused a dishonest off-book indemnity, Beat 138) threatened demotion to a 180-seat fringe annex (Beats 130, 134, 139). In Beat 140, Julian co-drafted `trg_lyceum_slot_solvency_escrow_gate`: **£90,000 verified conflict-free escrow by 5:00 PM May 15** paired with a formal Festival patronage audit. Former solicitor **Kenneth Hargrave (57)** (Hargrave Literary Estate executor) attended *Winter Quarters* incognito in Row Four (Beat 131), discovered Finch's unauthorized Clause 7(c) *Edinburgh August Non-Competition Covenant* in Caledonian Arts Trust's schedule, honored his executed October West End license cleanly, and handed Julian and Hannah a signed **Hargrave Estate Clarification Letter** (Beat 141).
4. **Act I Cliffhanger (Beat 144 — Tuesday, April 27, 2027):** Moira MacLeod's patronage audit just **suspended Finch's Caledonian Arts Trust exclusivity veto**, reopening Scottish trusts—YET Finch counter-struck within hours via Royal Court's **two dissenting Beat 115 Finance trustees**, demanding Julian (£35K) and Daniel (£40K) sign an **irrevocable September recoupment lock-up** before Royal Court signs Edinburgh's touring indemnity, while two corporate withdrawals stalled verified Co-Op escrow at **£48,000 vs £90,000 due May 15 (£42,000 short, 18 days left)** with National Theatre's **£60,000** co-commission lapsing automatically at 5:00 PM May 15 if the Lyceum slips!

### Active Triggers Entering Chunk 12 (All 5 Live & Colliding)
1. **`trg_offstage_parity_vow`** (`active` — Julian & Simone): Peak healed adult parity tested cleanly across Montreal homecoming and Grove Street dark day (Beats 135-136, 143).
2. **`trg_transatlantic_coop_guild_charter`** (`active` / `firing` — Clause Four fee freeze active through Week 23 Sunday close; open-ledger invariant forbids secret loans or deferred wages).
3. **`trg_edinburgh_national_repertoire_crucible`** (`active` / `firing` — Hard **June 15 £240,000** self-financed Co-Op touring cutoff + 5-lead rotating Edinburgh twin-bill).
4. **`trg_five_lead_deputy_rotation_compact`** (`active` / `firing` — Planted Beat 133: 4/4 Broadway split, rotating weekly Lead Actor Deputies with Hannah Doyle now chairing Week 2, 72-hour floor-suspension rail against Julian).
5. **`trg_lyceum_slot_solvency_escrow_gate`** (`active` / `firing` — Planted Beat 140: **May 15 5:00 PM £90,000** conflict-free Royal Lyceum interim gate, currently £48K verified / **£42K short with 18 days left**, NT's £60K bound to Lyceum, Finch's Caledonian exclusion veto newly suspended).
"""
    with handoff_path.open("a", encoding="utf-8") as f:
        f.write(extra)


def main() -> None:
    engine = ensure_chunk_10_checkpoint()
    beats = build_chunk_11_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 11, got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_metrics: list[dict[str, Any]] = []

    print(
        f"Building Chunk 11 Season 3 Act I (Beats 129-144) for {engine.title} "
        f"from checkpoint beat_count={engine.beat_count}..."
    )
    for offset, (player_input, beat_json) in enumerate(beats, start=129):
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

    assert engine.beat_count == 144, f"Expected 144 cumulative beats, got {engine.beat_count}"

    chronicle_summary = (
        "Three weeks after Season 2's twin ghost lights, post-Easter softness drops St. Mark to 89.4% and 89.1%, "
        "firing Clause Four live to freeze Julian's and Martha's fees while Julian's £35,000 savings stay locked in "
        "Chelsea until May. On Beat 1's worn white spike tape, Hannah checks Julian via his corner-signed notebook "
        "as all five leads ratify trg_five_lead_deputy_rotation_compact locking a 4/4 split and rotating deputies. "
        "After Simone wraps Montreal, Grove Street homecoming parity kills Martha's midnight six-evening blitz, and "
        "Naomi and Simone forge a shared six-inch Edinburgh pivot hands-off. When Alistair Finch pulls £85,000 in "
        "Hargrave grants and bids £150,000 for Edinburgh's Royal Lyceum, Julian co-drafts "
        "trg_lyceum_slot_solvency_escrow_gate with Moira MacLeod and Harriet Benton. Kenneth Hargrave's estate letter "
        "suspends Finch's Caledonian veto as St. Mark hits 91.8%, yet Finch mobilizes Royal Court's dissenting "
        "Finance trustees into a September lock-up demand, stranding escrow £42,000 short with 18 days to May 15."
    )
    engine.arc_summaries.append({
        "chunk_index": 11,
        "beat_range": "129-144",
        "time_span": "2027-04-05T14:30:00Z -> 2027-04-27T14:00:00Z (21d 23h 30m across 16 sequential beats)",
        "summary": chronicle_summary,
    })

    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    em_dash_count = sp_text.count("—")
    assert em_dash_count == 0, f"FULL_SCREENPLAY.fountain contains {em_dash_count} em-dashes!"

    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    total_qa_with_curated = append_curated_chunk_11_qa(OUT_DIR / "benchmark_qa.jsonl")
    qa_info["total_qa_items"] = total_qa_with_curated

    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=12,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_12_handoff.md",
    )
    append_chunk_12_handoff_brief(handoff_path)

    chunk11_words = sum(m["clean_words"] for m in beat_metrics)
    cum_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    cum_total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    all_triggers = {tid: tr.status for tid, tr in engine.triggers.items()}

    summary = {
        "cumulative_beats": engine.beat_count,
        "chunk_11_beats": len(beats),
        "chunk_11_errors": total_errors,
        "chunk_11_warnings": total_warnings,
        "chunk_11_visible_words": chunk11_words,
        "chunk_11_avg_dialogue_ratio": round(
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
        "chunk_11_beat_metrics": beat_metrics,
        "screenplay": sp_info,
        "benchmark_qa": qa_info,
        "handoff_path": str(handoff_path),
        "world_state_path": str(OUT_DIR / "world_state.json"),
        "beats_jsonl_path": str(OUT_DIR / "beats.jsonl"),
    }
    print("\n=== CHUNK 11 (SEASON 3 ACT I) BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
