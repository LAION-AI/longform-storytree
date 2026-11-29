#!/usr/bin/env python3
"""Build Chunk 10 (Beats 113-128, Season 2 Finale: Sloane Square Verdict & Opening Curtain)
for Scenario 02: The Fourth Wall Rehearsal.

Resumes reproducibly from the verified Chunk 9 checkpoint (beat_count == 112,
running build_chunk_09.py first if needed), advances 16 sequential HBO-grade beats
(Beats 113-128) with monotonic ISO timestamps, validates every beat via validate_beat()
asserting 0 errors, 0 warnings, 350-500 visible words, and >=80% dialogue discipline,
folds all inline W/M/N state changes, explicitly retires all 7 completed Season 2
triggers cleanly while keeping trg_offstage_parity_vow active and planting 2 grounded
Season 3 hooks/triggers (trg_transatlantic_coop_guild_charter and
trg_edinburgh_national_repertoire_crucible), honors 50% soft-erotic / 50% fade-to-black
adult intimacy with dawn aftermath reckoning, delivers permanent financial/institutional
costs with zero fairy-tale resets, closes on a Beat 1 / Beat 64 dual-city final curtain
at 9:15 PM, appends a ~150-word Season 2 Finale chronicle summary to engine.arc_summaries,
and exports:
  - world_state.json (128 cumulative beats)
  - beats.jsonl (128 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 128 beats, zero em-dashes)
  - benchmark_qa.jsonl (cross-season Beat 1->128 multi-hop & trigger-closure QA)
  - chunk_11_handoff.md (Season 3 Launchpad handoff brief with settled Season 2 ledger)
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
CHUNK9_SCRIPT = OUT_DIR / "build_chunk_09.py"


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


def ensure_chunk_09_checkpoint() -> RPGStateEngine:
    """Ensure OUT_DIR holds the exact Beat-112 Chunk 9 checkpoint before loading."""
    ws_path = OUT_DIR / "world_state.json"
    needs_rebuild = True
    if ws_path.exists():
        try:
            data = json.loads(ws_path.read_text(encoding="utf-8"))
            if int(data.get("beat_count", -1)) == 112:
                needs_rebuild = False
        except Exception:
            needs_rebuild = True

    if needs_rebuild:
        print("Rebuilding verified Chunk 9 checkpoint (Beats 1-112) first...")
        subprocess.run([sys.executable, str(CHUNK9_SCRIPT)], check=True)

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 112, f"Expected Chunk 9 checkpoint at beat_count==112, got {engine.beat_count}"
    return engine


def build_chunk_10_part_a() -> list[tuple[str, dict[str, Any]]]:
    """Beats 113-116: The Fused 50-Minute Gambit, 4:43 PM Bare-Boards Escrow, 7-2 Roll Call, 6:00 PM Print Lock."""

    # =========================================================================
    # BEAT 113: Fri Jan 15, 2027 - 16:02:00Z (+7 minutes)
    # Royal Court Downstairs Cafe, Sloane Square.
    # Julian fuses Door 1 and Door 2 on live press tape before Owen Pritchard,
    # staking £35,000 of his own personal liquid savings plus 100% of his
    # Year-One London royalties and placing his signed 5:00 PM resignation sheet
    # on Owen's marble table. FRICTION BEAT: Owen refuses to act as cheerleader.
    # =========================================================================
    p113 = (
        "Seven minutes after Sir Malcolm shuts the boardroom door, I refuse the false binary between Martha's court "
        "motion and a daylight appeal, walk straight down the timber stairs with Hannah Doyle, Daniel, Tessa Byrne, "
        "and Gareth Price on live Manhattan speaker, and sit square across Owen Pritchard's marble cafe table at "
        "4:02 PM GMT. Setting my signed five o'clock Clean-Hands resignation letter beside his tape recorder along "
        "with my own thirty-five-thousand-pound liquid New York bank transfer authorization and Daniel's subordinated "
        "royalty pledge, I lay both fused levers openly on the record: "
        '"Switch your recorder on, Owen, because we are opening both doors in daylight with forty-three minutes '
        "left. Martha Rosen and Greg Okafor are filing an emergency Manhattan release motion on Arthur Lindholm's "
        "November nineteenth waiver right this minute while Tessa delivers our Charity Commission clearing file "
        "upstairs. Because London banks will not wait for Manhattan judges, we are launching a live public "
        "Transatlantic Guild and Patron Bond right here on your press line: thirty-five thousand pounds of my own "
        "remaining New York savings wired immediately, one hundred percent of Daniel's and my first-year London "
        "royalties subordinated behind cast pay, plus Robert Gallagher's Chelsea subscribers. And if four-forty-five "
        'fails by one single pound, that signed resignation sheet beside your cup becomes your six o\'clock front page."'
    )
    script113 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS CAFE - LATE AFTERNOON",
        "",
        "4:02 PM. Espresso steam drifts near rain-streaked glass. Julian sets a bank transfer sheet and a signed five o'clock resignation letter beside Owen Pritchard's digital recorder as Hannah, Daniel, Tessa, and Gareth flank the table with Martha and Simone live on speaker.",
        "",
        "JULIAN",
        "Switch your recorder on, Owen, because we are opening both doors in daylight with forty-three minutes left. Martha Rosen and Greg Okafor are filing an emergency Manhattan release motion on Arthur Lindholm's November nineteenth waiver right this minute while Tessa delivers our Charity Commission clearing file upstairs. Because London banks will not wait for Manhattan judges, we are launching a live public Transatlantic Guild and Patron Bond right here on your press line: thirty-five thousand pounds of my own remaining New York savings wired immediately, one hundred percent of Daniel's and my first-year London royalties subordinated behind cast pay, plus Robert Gallagher's Chelsea subscribers. And if four-forty-five fails by one single pound, that signed resignation sheet beside your cup becomes your six o'clock front page.",
        "",
        "Owen Pritchard clicks his red record light on without smiling, sliding the resignation sheet half an inch closer with two dry fingers.",
        "",
        "OWEN",
        f"""Hold on, Julian. I am an arts correspondent for the Sunday Times, not a crowd-funding auctioneer for broke Broadway directors. Do not mistake my presence here for sympathy. If I ring Zurich and Alistair Finch right now, I am asking them about one verifiable scandal: whether Arthur Lindholm froze Martha Rosen's hundred-and-ten-thousand-pound wire in direct breach of a signed November nineteenth Broadway settlement release. Hand me Greg Okafor's stamped copy of that clause, not theatrical martyrdom. {sc("M", "person_or_agent", "npc_owen", 25, {"emotional": "electrified_investigative_hunt -> razor_unsentimental_prosecution", "knowledge_gained": "Received Julian's signed 5 PM resignation contingency and Equity US/UK proof of Lindholm's Beat 59 settlement waiver"}, "Owen refused press cheerleading and demanded primary legal proof of Lindholm's Beat 59 release breach")}""",
        "",
        "Gareth Price slides the highlighted Beat 59 settlement release flat across the marble right under Owen's lens.",
        "",
        "GARETH",
        "Paragraph Seven explicitly excludes post-floor Broadway co-production surplus, Owen. Equity US and Equity UK counsel both countersigned the notice ten minutes ago. Ask Zurich why a billionaire invoked an expired audit clause at one-thirty in the morning New York time.",
        "",
        "SIMONE (V.O.)",
        "And put my name on the record beside Robert Gallagher's patrons, Owen. St. Mark closed ninety-four-point-four percent cleanly while I stood in Montreal snow. If London patrons want proof this company pays its own way without Zurich leashes, Martha is posting the audited ledger online at four-oh-five.",
        "",
        "Tessa checks her watch, gripping her leather escrow folder tightly against her wool coat.",
        "",
        "TESSA",
        f"""Thirty-nine minutes to four-forty-five. Robert Gallagher already called four Chelsea foundation trustees from New York; Julian's thirty-five thousand clears our Barclays desk inside ten minutes, wiping his personal New York cushion to zero. Owen, make your call to Mayfair. I am going back upstairs to Sir Malcolm's auditors. {sc("M", "person_or_agent", "pc_julian", 50, {"emotional": "deeply_grounded_intimate_parity -> stark_all_in_resolve", "financial_state": "wired_35k_personal_savings_depleting_cushion"}, "Julian wired £35,000 of his own personal liquid savings into the emergency Co-Op Bond and staked his signed 5 PM resignation publicly")}""",
        "",
        "HANNAH",
        "Ring Alistair Finch on speaker if you like, Owen. Ask him whether he enjoys explaining a cropped 2023 memo and an illegal Broadway bank freeze in the same Sunday edition.",
    ])

    beat113 = {
        "turn_metadata": {
            "beat_id": 113,
            "scene_title": "Both Doors Open in Daylight",
            "location_id": "royal_court_cafe",
            "in_world_timestamp": "2027-01-15T16:02:00Z",
            "in_world_day_label": "Friday, Jan 15, 2027 | 4:02 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "7 minutes",
            "calendar_check": "Advances monotonically +7m from Beat 112 (Friday Jan 15 15:55:00Z -> 16:02:00Z).",
            "why_cut_here": "Pays off Beat 112's cliffhanger immediately by fusing both 50-minute doors at steep personal financial cost (£35,000 of Julian's own liquid savings + 100% Year-1 London royalties + his signed 5 PM resignation placed before Owen Pritchard), while Owen's cold journalistic friction forces primary proof rather than cheap press heroics.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Gareth want Owen Pritchard to verify Lindholm's Beat 59 waiver breach live before 4:45 PM while Tessa rallies £110,000 in Chelsea; Owen wants hard documentary proof without playing PR savior.",
                    "what_if_they_fail": "Julian loses his £35K savings cushion, resigns publicly on Sunday Times tape at 5:00 PM, and Winter Quarters dies.",
                    "why_now": "43 minutes remain until 4:45 PM Charity Commission escrow verification.",
                },
                "value_charge_flip": "leverage: cornered_by_zurich -> exposed_all_in_daylight_at_personal_solvency_cost",
                "active_opposition_and_clock": "43 minutes to 4:45 PM bank verification; Owen Pritchard's skeptical scrutiny; Lindholm's Paragraph 7 bank freeze.",
                "someone_behaves_badly": "Owen Pritchard coldly refuses to play sympathetic savior, snapping that he is not a crowd-funding auctioneer for broke Broadway directors and demanding hard legal proof before lifting a finger.",
            },
            "core_problem": "IS: Martha's £110,000 wire cannot clear Friday afternoon even with a Manhattan court filing, forcing Julian to liquidate his own last £35,000 savings cushion while facing a skeptical reporter. SHOULD: Winning in daylight requires real skin in the game and primary documents, never press charm.",
            "pressure_and_dilemma": "Julian risks personal financial ruin and public live-tape resignation if the emergency Chelsea bond still falls short of £110,000 in 39 minutes.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone joins live from JFK/Manhattan as a full co-equal partner putting her own name on Owen's record.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Both Atlantic companies mobilize openly without touching St. Mark's 92% winter payroll.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Broadway cast payroll and Naomi's Friday curtain handoff stay strictly insulated.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Every pound of the emergency Co-Op Bond and Julian's signed 5 PM resignation sits in open view.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Zero secret back-channels; Hannah stands on the record beside Gareth and Julian.",
                },
                {
                    "trigger_id": "trg_january_bridge_cure_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "Martha posts St. Mark's audited post-floor surplus ledger openly without touching January cast reserves.",
                },
                {
                    "trigger_id": "trg_boardroom_watermark_audit_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_gareth", "npc_tessa", "npc_daniel", "npc_sir_malcolm", "npc_philippa"],
                    "interaction_or_collision": "Julian places his signed 5:00 PM resignation sheet visibly on Owen Pritchard's table honoring the guillotine clause verbatim.",
                },
                {
                    "trigger_id": "trg_transatlantic_arts_escrow_counteroffer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_tessa", "npc_martha", "npc_daniel", "npc_sir_malcolm", "npc_lindholm", "npc_hannah", "npc_gareth"],
                    "interaction_or_collision": "Races the final 39 minutes to replace Martha's frozen £110K with cleared conflict-free cash before 4:45 PM.",
                },
            ],
            "who_knows_what": {
                "npc_owen": {
                    "knows": [
                        "Julian just wired £35,000 of his personal liquid savings and placed a signed 5:00 PM resignation sheet on the table",
                        "Equity US & UK counsel certified that Lindholm's November 19 Broadway release excluded post-floor co-production surplus from Paragraph 7",
                    ],
                    "falsely_believes": [
                        "Tessa and Gallagher probably cannot clear the remaining £75,000 inside thirty-nine minutes",
                    ],
                    "hides": [
                        "Sharp Fleet Street exhilaration holding a verified billionaire bad-faith bank freeze ninety minutes before print lock",
                    ],
                    "must_not_know": [
                        "That Hannah Doyle is about to stake her own £15,000 commercial residual upstairs inside the boardroom",
                    ],
                    "nested_tom": [
                        "Owen believes calling Arthur Lindholm's Zurich counsel right now will reveal whether Lindholm bluffed on Paragraph 7",
                    ],
                },
                "npc_tessa": {
                    "knows": [
                        "Julian liquidated his last £35,000 savings cushion and Robert Gallagher is calling four Chelsea trustees live",
                        "Thirty-nine minutes remain before Sir Malcolm's external auditors lock the escrow screen",
                    ],
                    "falsely_believes": [
                        "Robert Gallagher's four Chelsea trustees alone will clear the entire remaining £75,000 before 4:45 PM",
                    ],
                    "hides": [
                        "Cold dread knowing she may have to slash Royal Court's Spring 2027 technical set budget to raw boards if patrons come up short",
                    ],
                    "must_not_know": [
                        "That Martha's Manhattan judge will grant only a Monday 9 AM Show-Cause hearing rather than an instant Friday unfreeze",
                    ],
                    "nested_tom": [
                        "Tessa believes Sir Malcolm wants an excuse to vote with Royal Court if the external auditors sign off cleanly",
                    ],
                },
            },
            "cause_and_effect": "Beat 112 puts two 50-minute doors in Julian's hands -> Because of that, Julian fuses Martha's Manhattan motion with an immediate public Co-Op Bond funded by his own £35,000 savings while handing Owen Pritchard Lindholm's Beat 59 waiver breach -> Irreversible consequence: Julian empties his personal financial cushion and puts Owen's Fleet Street spotlight straight onto Zurich with 39 minutes left.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_owen",
                    "obvious_cliche_reaction": "Smiles admiringly and promises to help Julian raise money through his newspaper.",
                    "original_chosen_reaction": "Rejects theatrical martyrdom coldly, reminding Julian he is a journalist, not an auctioneer, and demands stamped primary proof of Lindholm's Beat 59 waiver breach.",
                    "new_light_reframe": "Preserves sharp Fleet Street integrity so his eventual 6:00 PM front page feels thoroughly earned.",
                    "voice_fingerprint_check": "Dry, unsentimental British broadsheet bluntness ('crowd-funding auctioneer for broke Broadway directors').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Strange, crisp lightness watching his last thirty-five thousand pounds leave his account with zero instinct to hedge.",
                    "whole_life_pressure": "April rent in Manhattan and spring living costs now depend entirely on recouping Winter Quarters.",
                    "sensory_perceptions": {
                        "sight": "Owen's red recorder light glowing steady beside the signed five o'clock resignation page.",
                        "hearing": "Espresso steam hissing behind Simone's clear transatlantic voice.",
                        "touch_and_kinesthetics": "Cold marble tabletop beneath his forearms.",
                        "smell": "Dark roasted espresso and damp Chelsea wool.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Season 1 Beat 40 turning down Lindholm's $150,000 bonus—this time spending his own last savings instead."],
                    "emotions": {
                        "surface_emotion": "level_unblinking_resolve",
                        "hidden_underlying_emotion": "quiet_stark_peace_having_nothing_left_to_hide_behind",
                    },
                    "needs": ["Get upstairs to Sir Malcolm's boardroom before 4:40 PM and verify every cleared pound"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_owen",
                    "entity_type": "human",
                    "unconscious_effects": "Instinctive press skepticism refusing to let any charming director use his column as a free fundraiser.",
                    "whole_life_pressure": "Deputy editor at London Bridge wants a hard headline lock by 5:15 PM for Sunday's front page.",
                    "sensory_perceptions": {
                        "sight": "Yellow-highlighted Paragraph Seven release stamped by both Equity UK and US counsel.",
                        "hearing": "Hannah Doyle daring him to put Alistair Finch on speaker.",
                        "touch_and_kinesthetics": "Plastic recorder casing warm in his grip.",
                        "smell": "Fresh coffee and wet pavement drifting through the door.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Watching a slick West End syndicate bully a regional rep out of its lease in 2024 with nobody checking the contract fine print."],
                    "emotions": {
                        "surface_emotion": "frosty_journalistic_detachment",
                        "hidden_underlying_emotion": "electric_investigative_drive_dialing_zurich_for_right_of_reply",
                    },
                    "needs": ["Get Zurich and Alistair Finch's on-the-record reply before 4:45 PM"],
                    "intentions": "Photograph Gareth's Beat 59 clause and dial Arthur Lindholm's London counsel immediately.",
                    "internal_monologue": "He actually emptied his own bank account and put a signed resignation letter next to my cup. Fine, no charity from me, yet that Beat Fifty-Nine waiver turns Lindholm's freeze into front-page dynamite.",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Silently calculating the exact balance sitting in her Barclays residual account if Chelsea patrons fall short upstairs.",
                    "whole_life_pressure": "Needs to call her sister back about weekend train times once five o'clock passes.",
                    "sensory_perceptions": {
                        "sight": "Julian's Barclays transfer receipt lying flat without a flicker of theatrics.",
                        "hearing": "Owen's dry refusal to cheerlead and Gareth's crisp union phrasing.",
                        "touch_and_kinesthetics": "Wool scarf tucked tight beneath her chin.",
                        "smell": "Rain and steamed milk.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Swearing in 2023 she would never trust another director's word—watching this one empty his own pocket for Daniel's play."],
                    "emotions": {
                        "surface_emotion": "cool_combative_poise",
                        "hidden_underlying_emotion": "fierce_quiet_determination_not_to_let_shortfall_kill_this_room",
                    },
                    "needs": ["Follow Tessa upstairs to the boardroom and see the real auditor ledger at 4:40 PM"],
                    "intentions": "Keep eyes locked on the Barclays total upstairs and decide whether to commit her own £15,000 residual.",
                    "internal_monologue": "He just burned his own financial safety net in front of a Sunday Times reporter without asking anyone to clap. If we are short upstairs at four-forty, I am not watching Alistair Finch win over fifteen thousand pounds.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Blazing Broadway courtroom grit refusing to let Lindholm stall unpunished.",
                    "whole_life_pressure": "Standing outside a Manhattan commercial judge's chambers at 11:02 AM EST with St. Mark's Friday payroll closing at 2 PM.",
                    "sensory_perceptions": {
                        "sight": "Her banking attorney hurrying out of chambers clutching an expedited Monday Show-Cause Order.",
                        "hearing": "Courthouse marble echoes and Greg Okafor murmuring updates into his collar.",
                        "touch_and_kinesthetics": "Heavy cashmere coat damp from Centre Street slush.",
                        "smell": "Wet stone and old courthouse radiator heat.",
                        "taste": "Sharp black coffee.",
                    },
                    "triggered_memories": ["Standing on November 19 realizing nobody rescues an independent producer except her own nerve."],
                    "emotions": {
                        "surface_emotion": "fierce_frustrated_urgency",
                        "hidden_underlying_emotion": "sharp_dread_that_monday_morning_court_release_comes_too_late_for_london_445pm",
                    },
                    "needs": ["Tell Tessa and Julian immediately that Manhattan granted a Monday 9 AM Show-Cause Order, not a Friday 4:45 PM bank unfreeze"],
                    "intentions": "Call Tessa's boardroom speaker with the blunt legal truth at 4:38 PM GMT.",
                    "internal_monologue": "Judge Halpern shredded Lindholm's bad-faith freeze and set an expedited Monday nine AM release, which saves my wire next week—and does not move one pound past London clearing before four-forty-five today. Hold on, Chelsea.",
                    "offscreen_activity": "Secures an expedited Monday 9 AM Manhattan Show-Cause Order dismantling Lindholm's Paragraph 7 hold, yet confirms bank clearing cannot unfreeze her £110K before London's 4:45 PM Friday cutoff.",
                },
            ],
        },
        "screenplay_beat": {"script": script113},
        "player_handoff": {
            "active_dilemma": "Julian liquidated £35,000 of his own savings and put Owen Pritchard onto Lindholm's illegal Beat 59 waiver breach, yet 39 minutes remain and Martha's Manhattan judge cannot unfreeze her £110,000 wire before London banks shut at 4:45 PM.",
            "prompt": "Jump ahead 38 minutes to 4:40 PM GMT inside Sir Malcolm Aldridge's boardroom with external auditors watching a £28,000 gap and five minutes left on the clock.",
        },
    }

    # =========================================================================
    # BEAT 114: Fri Jan 15, 2027 - 16:40:00Z (+38 minutes)
    # Royal Court Boardroom. FIVE MINUTES TO 4:45 PM ESCROW CUTOFF!
    # Realistic legal cost: Manhattan judge granted Monday 9 AM Show-Cause
    # (no magic instant wire). Chelsea Co-Op Bond + Julian's £35K cleared £82K,
    # leaving a brutal £28,000 hole. Hannah Doyle commits £15,000 of her own
    # film residual under Equity UK escrow AND Tessa permanently slashes £13,000
    # from Spring 2027 set/technical design—forcing Winter Quarters onto raw
    # bare boards! External auditors verify £380,000 at 4:43 PM.
    # EXPLICITLY RETIRES trg_transatlantic_arts_escrow_counteroffer!
    # =========================================================================
    p114 = (
        "Thirty-eight minutes later at 4:40 PM GMT inside Royal Court's quiet oak boardroom, with external auditors "
        "watching a Barclays screen stuck at three hundred fifty-two thousand pounds after Martha's Manhattan judge "
        "grants only a Monday nine AM Show-Cause release, I look straight at the brutal twenty-eight-thousand-pound "
        "hole, the faxed ultimatum from Arthur Lindholm's Zurich counsel threatening to yank Zurich's facility at "
        "five o'clock, and Sir Malcolm's unbending statutory watch, and refuse to ask anyone for charity or bend "
        "charity law by a single penny: "
        '"Two hundred seventy thousand cleared before four o\'clock, plus thirty-five thousand from my own account '
        "and forty-seven thousand wired in thirty minutes by Robert Gallagher's Chelsea subscribers and Equity UK's "
        "solidarity desk. That puts us at three hundred fifty-two thousand pounds, Sir Malcolm, twenty-eight thousand "
        "short with five minutes left, because Martha's Manhattan order releases Monday morning, not today. I will "
        "not ask your auditors to fudge one statutory rule, and I will not ask actors to work unpaid. Tessa, tell "
        "the auditors what our actual bare-stage operating minimum is if we strip every scenic luxury off Winter "
        'Quarters and stage Daniel\'s play on raw boards under house work-lamps."'
    )
    script114 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - BOARDROOM - LATE AFTERNOON",
        "",
        "4:40 PM. Rain taps high Chelsea glass. External auditors sit beside Sir Malcolm Aldridge studying a Barclays escrow screen reading £352,000 as Julian, Tessa, Daniel, Hannah, Callum, and Gareth stand across the oak table.",
        "",
        "JULIAN",
        "Two hundred seventy thousand cleared before four o'clock, plus thirty-five thousand from my own account and forty-seven thousand wired in thirty minutes by Robert Gallagher's Chelsea subscribers and Equity UK's solidarity desk. That puts us at three hundred fifty-two thousand pounds, Sir Malcolm, twenty-eight thousand short with five minutes left, because Martha's Manhattan order releases Monday morning, not today. I will not ask your auditors to fudge one statutory rule, and I will not ask actors to work unpaid. Tessa, tell the auditors what our actual bare-stage operating minimum is if we strip every scenic luxury off Winter Quarters and stage Daniel's play on raw boards under house work-lamps.",
        "",
        "SIR MALCOLM",
        "Arthur Lindholm's Zurich counsel just faxed notice that his facility withdraws at five o'clock sharp unless we reject any clearing delay. Charity law is arithmetic, Julian: three hundred eighty thousand verified, or a budget reduction certified by our external auditors in the next four minutes.",
        "",
        "Tessa pulls a red-lined production cost sheet from her folder and slides it squarely under the senior auditor's pen.",
        "",
        "TESSA",
        f"""We cancel the custom rotating probate wall, the period timber framing, and the auxiliary lighting rig right now. That trims thirteen thousand pounds permanently off Royal Court's statutory production requirement, dropping our floor to three hundred sixty-seven thousand. No scenic polish, Julian: raw wooden boards, one probate table, and house work-lamps for ten straight weeks. {sc("W", "loc_rehearsal_stage", "loc_rehearsal_stage", 50, {"physical_condition": "stripped_permanently_to_raw_wooden_boards_and_house_work_lamps"}, "Tessa permanently cut £13,000 from Winter Quarters scenic budget to close the statutory escrow gap")}""",
        "",
        "DANIEL",
        "Fine. My play never needed mahogany wainscoting anyway. Still leaves fifteen thousand pounds in three minutes.",
        "",
        "Hannah Doyle steps briskly to the oak table, tapping her Barclays banking app open beside Gareth Price's Equity UK escrow counter-signature.",
        "",
        "HANNAH",
        f"""Fifteen thousand pounds from my autumn BBC residual account, wired directly into Equity UK's conflict-free production escrow, first repaid Monday when Martha Rosen's Manhattan court order unfreezes Broadway's surplus. Do not get sentimental, Julian; I am buying my own spring stage and keeping Alistair Finch off Sloane Square, not forgiving 2023. Gareth, witness the transfer hash. {sc("M", "person_or_agent", "npc_hannah", 75, {"emotional": "blistering_unbreakable_defiance -> fierce_sovereign_agency", "social_relational": "staked_15k_personal_residual_under_equity_escrow_to_close_380k_gap"}, "Hannah Doyle staked £15,000 of her own BBC residual under Equity UK escrow to close the final statutory gap")}""",
        "",
        "At 4:43 PM the senior auditor refreshes the Barclays screen, stamps Tessa's revised budget sheet in black ink, and slides it solemnly to Sir Malcolm.",
        "",
        "SIR MALCOLM",
        f"""Four-forty-three PM. External audit certifies three hundred sixty-seven thousand pounds cleared conflict-free against the revised bare-stage requirement. The replacement escrow is legally satisfied. Wait outside, all of you; the full board votes on the record at five o'clock sharp. {sc("N", "rule_or_effect", "trg_transatlantic_arts_escrow_counteroffer", 100, {"activation_status": "active -> expired", "intensity_level": "fulfilled_at_443pm_via_personal_savings_hannah_escrow_and_13k_bare_boards_cut"}, "External auditors verified the conflict-free replacement escrow at 4:43 PM GMT at permanent financial and scenic cost", trigger_id="trg_transatlantic_arts_escrow_counteroffer", targets=["pc_julian", "npc_tessa", "npc_martha", "npc_daniel", "npc_sir_malcolm", "npc_lindholm", "npc_hannah", "npc_gareth"])}""",
    ])

    beat114 = {
        "turn_metadata": {
            "beat_id": 114,
            "scene_title": "Seven Minutes to Four-Forty-Five",
            "location_id": "royal_court_boardroom",
            "in_world_timestamp": "2027-01-15T16:40:00Z",
            "in_world_day_label": "Friday, Jan 15, 2027 | 4:40 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "38 minutes",
            "calendar_check": "Advances monotonically +38m from Beat 113 (Friday Jan 15 16:02:00Z -> 16:40:00Z).",
            "why_cut_here": "Delivers a genuinely earned, steeply costed escrow victory at 4:43 PM with zero magic bank clearing: Martha's Manhattan judge gives only a Monday release, forcing Tessa to permanently slash £13,000 of scenic budget (stripping Winter Quarters to raw wooden boards) and Hannah Doyle to stake £15,000 of her own BBC residuals strictly under Equity UK escrow, cleanly retiring trg_transatlantic_arts_escrow_counteroffer.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian, Tessa, Daniel, and Hannah must satisfy Royal Court's external auditors by 4:45 PM sharp without breaking charity law; Sir Malcolm enforces statutory arithmetic.",
                    "what_if_they_fail": "Zurich's £380K facility stands by default, triggering Julian's 5:00 PM resignation and Daniel's 5:01 PM Guild withdrawal.",
                    "why_now": "Five minutes remain on the 4:45 PM statutory escrow clock.",
                },
                "value_charge_flip": "solvency: 28k_short_at_440pm -> verified_at_443pm_via_permanent_bare_boards_austerity_and_personal_stake",
                "active_opposition_and_clock": "4:45 PM Charity Commission external auditor cutoff; Lindholm's faxed 5:00 PM withdrawal ultimatum.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Even with Julian's £35K savings and Gallagher's Chelsea patrons, £28,000 is missing because Manhattan courts cannot unfreeze international wires instantaneously. SHOULD: Solving it requires real irreversible trade-offs, stripping scenic polish permanently and testing whether Hannah trusts this room with her own money.",
            "pressure_and_dilemma": "Stripping £13,000 of set design leaves Winter Quarters exposed on raw boards against Alistair Finch's lavish West End production, while Hannah risks £15,000 of her own income on a director she once walked out on.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone's public Broadway ledger backing helped mobilize Gallagher's Chelsea subscribers before 4:40 PM.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "St. Mark's 92% reserve remains untouched while London clears conflict-free capital.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Broadway payroll remains wholly ring-fenced.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Gareth witnesses Hannah's £15,000 Equity UK escrow hash openly in front of Royal Court's external auditors.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Hannah acts strictly on sovereign professional interest, explicitly rejecting cheap 2023 sentimentality.",
                },
                {
                    "trigger_id": "trg_january_bridge_cure_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "Martha's Monday Show-Cause Order preserves St. Mark's post-floor surplus cleanly to repay Hannah Monday.",
                },
                {
                    "trigger_id": "trg_boardroom_watermark_audit_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_gareth", "npc_tessa", "npc_daniel", "npc_sir_malcolm", "npc_philippa"],
                    "interaction_or_collision": "Escrow clearance now puts the 5:00 PM on-the-record trustee roll call strictly in motion.",
                },
                {
                    "trigger_id": "trg_transatlantic_arts_escrow_counteroffer",
                    "status": "expired_explicitly",
                    "targets": ["pc_julian", "npc_tessa", "npc_martha", "npc_daniel", "npc_sir_malcolm", "npc_lindholm", "npc_hannah", "npc_gareth"],
                    "interaction_or_collision": "Fulfilled and retired cleanly at 4:43 PM GMT via verified bare-stage budget reduction (£13K), Julian's liquid savings (£35K), Gallagher/Equity bond (£47K), and Hannah's Equity-escrowed £15K bridge.",
                },
            ],
            "who_knows_what": {
                "npc_sir_malcolm": {
                    "knows": [
                        "External auditors stamped £367,000 cleared conflict-free against Tessa's revised bare-stage budget at 4:43 PM",
                        "Arthur Lindholm threatened by fax to withdraw Zurich's facility at 5:00 PM",
                    ],
                    "falsely_believes": [
                        "All nine trustees will vote unanimously now that statutory solvency is verified",
                    ],
                    "hides": [
                        "Deep, austere admiration watching artists put their own personal capital on the oak table instead of bluffing",
                    ],
                    "must_not_know": [
                        "That two conservative City trustees still intend to vote against Julian personally at 5:00 PM over reputational risk",
                    ],
                    "nested_tom": [
                        "Sir Malcolm believes Owen Pritchard downstairs will print a devastating rebuke of Zurich once the 5:00 PM vote closes",
                    ],
                },
                "npc_hannah": {
                    "knows": [
                        "Her £15,000 BBC residual sits protected in Equity UK escrow for repayment once Martha's Monday Manhattan order clears",
                        "Winter Quarters is permanently stripped down to raw boards and house work-lamps",
                    ],
                    "falsely_believes": [
                        "Callum Reid will embrace bare-boards minimalism immediately without pushing back during tech",
                    ],
                    "hides": [
                        "Sharp adrenaline realizing she just risked fifteen thousand pounds alongside Julian without feeling coerced for a single second",
                    ],
                    "must_not_know": [
                        "That two board trustees are still preparing to vote No at five o'clock",
                    ],
                    "nested_tom": [
                        "Hannah believes Julian heard her boundary loud and clear: staking her own money is peer solidarity, not cheap absolution",
                    ],
                },
            },
            "cause_and_effect": "Martha's Manhattan judge grants only a Monday release -> Because of that, Tessa permanently slashes £13,000 of scenic design to bare boards and Hannah stakes £15,000 under Equity UK escrow -> Irreversible consequence: External auditors certify solvency at 4:43 PM, retiring trg_transatlantic_arts_escrow_counteroffer and forcing an on-the-record 5:00 PM trustee roll call.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Tears up, hugs Julian, and says she forgives everything from 2023.",
                    "original_chosen_reaction": "Wires £15,000 strictly under Equity UK escrow with unsentimental sharpness, explicitly warning Julian not to mistake peer agency for forgiving 2023.",
                    "new_light_reframe": "Deepens Hannah's integrity and keeps Season 2's thematic edge razor-clean.",
                    "voice_fingerprint_check": "Crisp, unsentimental British professional steel ('buying my own spring stage, not forgiving 2023').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Humbled stillness watching Hannah Doyle wire £15,000 on her own sovereign terms without a shred of sentimentality.",
                    "whole_life_pressure": "Seventeen minutes until the 5:00 PM Emergency Board Vote decides whether every sacrifice stands.",
                    "sensory_perceptions": {
                        "sight": "Black auditor ink stamping Tessa's red-lined bare-stage ledger at 4:43 PM.",
                        "hearing": "Sir Malcolm's stiff baritone announcing legal satisfaction.",
                        "touch_and_kinesthetics": "Warmth of Gareth's hand patting his wool sleeve once as they step back.",
                        "smell": "Beeswax polish and rain-cooled paper.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Hearing Hannah ask on an empty Sloane Square stage in Beat 85 whether he could ever stand beside equals."],
                    "emotions": {
                        "surface_emotion": "grave_unshaken_focus",
                        "hidden_underlying_emotion": "profound_unsentimental_gratitude_for_a_room_nobody_can_buy",
                    },
                    "needs": ["Wait cleanly through the 5:00 PM trustee roll call without interfering"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Practical artistic director triage already visualizing how raw wooden boards will sharpen Daniel's text.",
                    "whole_life_pressure": "Must notify her scenic designer at 5:30 PM that the £13,000 rotating wall is permanently dead.",
                    "sensory_perceptions": {
                        "sight": "Barclays escrow green tick glowing beside Gareth's witness code.",
                        "hearing": "Daniel instantly surrendering mahogany wainscoting without blinking.",
                        "touch_and_kinesthetics": "Red pen still gripped warm in her fingers.",
                        "smell": "Old mahogany and damp Chelsea wool.",
                        "taste": "Cold tea.",
                    },
                    "triggered_memories": ["Directing her first fringe hit in 2008 on three borrowed crates and two work-lamps."],
                    "emotions": {
                        "surface_emotion": "crisply_vindicated_command",
                        "hidden_underlying_emotion": "fierce_relief_mixed_with_sharp_awareness_of_how_thin_their_spring_margin_now_is",
                    },
                    "needs": ["Hold seven votes inside the 5:00 PM boardroom roll call"],
                    "intentions": "Step inside the trustee roll call as ex-officio artistic director and defend the bare-stage spring season.",
                    "internal_monologue": "Thirteen thousand pounds gone from scenic design, which means ten weeks on raw boards against Alistair Finch's velvet West End gloss. Good. Let the writing and actors carry every inch.",
                },
                {
                    "character_id": "npc_sir_malcolm",
                    "entity_type": "human",
                    "unconscious_effects": "Lifelong City-solicitor respect for people who balance a statutory ledger honestly under impossible pressure.",
                    "whole_life_pressure": "Full nine-member trustee quorum waiting across the hall in Committee Room Two.",
                    "sensory_perceptions": {
                        "sight": "Hannah's Barclays transfer hash verified beside Tessa's red-lined production budget.",
                        "hearing": "The wall clock ticking past 4:43 PM.",
                        "touch_and_kinesthetics": "Heavy fountain pen clicking crisply into his waistcoat pocket.",
                        "smell": "Ink, beeswax, and winter rain.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Watching Philippa Shaw claim yesterday that artists never put real money behind principle."],
                    "emotions": {
                        "surface_emotion": "austere_impartial_formality",
                        "hidden_underlying_emotion": "quiet_respect_knowing_zurich_just_lost_its_financial_leverage",
                    },
                    "needs": ["Convene the 5:00 PM on-the-record roll call cleanly under Charity Commission statutes"],
                    "intentions": "Call the nine remaining trustees to order and hold an open-minutes recorded vote.",
                    "internal_monologue": "They cleared statutory verification with two minutes to spare without asking me to bend one paragraph of charity law. Now let us see how many City trustees still have cold feet at five o'clock.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_lindholm",
                    "entity_type": "human",
                    "unconscious_effects": "Cool alpine irritation after Owen Pritchard just telephoned his London counsel quoting Beat 59's Paragraph 7 exclusion verbatim.",
                    "whole_life_pressure": "Private jet slot at Farnborough queued for 7:30 PM back to Zurich.",
                    "sensory_perceptions": {
                        "sight": "Alistair Finch pacing silently beside the Connaught tall window.",
                        "hearing": "His Manhattan lawyer conceding on speaker that Judge Halpern just set a Monday 9 AM Show-Cause Order.",
                        "touch_and_kinesthetics": "Cool porcelain rim against his palm.",
                        "smell": "Walnut polish and espresso.",
                        "taste": "Bitter coffee.",
                    },
                    "triggered_memories": ["Realizing his November 19 Manhattan settlement release had an exclusion his associate missed."],
                    "emotions": {
                        "surface_emotion": "icy_patrician_control",
                        "hidden_underlying_emotion": "sharp_strategic_pivot_toward_winning_the_commercial_spring_box_office_instead",
                    },
                    "needs": ["Verify Royal Court's 5:00 PM vote result before deciding his exact parting statement"],
                    "intentions": "Instruct his driver to swing past Sloane Square at 6:05 PM once Owen Pritchard locks print.",
                    "internal_monologue": "Judge Halpern granted a Monday Show-Cause, Owen Pritchard has Beat Fifty-Nine verbatim, and if Malcolm's auditors just cleared them, Sloane Square is lost. Very well; Alistair's play opens at Duke of York's three nights before theirs with full commercial guns.",
                    "offscreen_activity": "Learns of Owen Pritchard's right-of-reply inquiry and Judge Halpern's Monday Show-Cause Order at the Connaught, calmly pivoting his strategy to Finch's commercial Duke of York's launch.",
                },
            ],
        },
        "screenplay_beat": {"script": script114},
        "player_handoff": {
            "active_dilemma": "External auditors certified the conflict-free £367,000 bare-stage escrow at 4:43 PM, retiring trg_transatlantic_arts_escrow_counteroffer at permanent personal and scenic cost—yet nine trustees now convene behind closed doors for the 5:00 PM on-the-record verdict.",
            "prompt": "Jump ahead 24 minutes to 5:04 PM GMT as the oak boardroom doors swing open for Sir Malcolm Aldridge's on-the-record roll-call verdict and the final reckoning of trg_boardroom_watermark_audit_pact.",
        },
    }

    # =========================================================================
    # BEAT 115: Fri Jan 15, 2027 - 17:04:00Z (+24 minutes)
    # Royal Court Boardroom. THE FIVE O'CLOCK VERDICT!
    # Realistic friction (NOT a unanimous fairy tale!): 7-2 on-record roll call!
    # Two conservative City trustees still vote No over reputational risk and
    # bare-boards austerity. Sir Malcolm ratifies Winter Quarters, rejects
    # Zurich permanently, embeds Gareth's open-minutes charter, and tears
    # Julian's 5 PM resignation sheet cleanly in half—while warning Julian
    # that there is zero corporate safety net if March slips below 88%!
    # EXPLICITLY RETIRES trg_boardroom_watermark_audit_pact!
    # =========================================================================
    p115 = (
        "Twenty-four minutes later at 5:04 PM GMT, when the heavy oak boardroom doors swing open and Sir Malcolm "
        "Aldridge invites Tessa, Gareth, Daniel, Hannah, Callum, and me back to the table while two tight-lipped "
        "City trustees gather their briefcases and file past us without shaking hands, I stand straight across "
        "from the chair with my pocket empty and accept the recorded verdict without triumphalism or spin: "
        '"Give us the exact roll call for Equity UK\'s ledger, Sir Malcolm, dissents and all. If two trustees voted '
        "against me on reputational risk and bare-stage solvency, their objections belong in open minutes right "
        "beside the tally. Tell us what this board just ratified, what conditions stay welded onto our spring run, "
        'and whether my five o\'clock Clean-Hands resignation stands or tears cleanly today."'
    )
    script115 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - BOARDROOM - EARLY EVENING",
        "",
        "5:04 PM. Two grey-suited City trustees pass Julian and Hannah stiffly in the doorway without nodding. Inside, Sir Malcolm Aldridge lays a crisp stamped roll-call tally on the oak table opposite Julian, Tessa, Daniel, Hannah, Callum, and Gareth.",
        "",
        "JULIAN",
        "Give us the exact roll call for Equity UK's ledger, Sir Malcolm, dissents and all. If two trustees voted against me on reputational risk and bare-stage solvency, their objections belong in open minutes right beside the tally. Tell us what this board just ratified, what conditions stay welded onto our spring run, and whether my five o'clock Clean-Hands resignation stands or tears cleanly today.",
        "",
        "SIR MALCOLM",
        f"""Seven to two on a recorded roll call, logged verbatim for the Charity Commission and Equity UK. Both dissents came from our finance committee, citing reputational volatility and zero commercial contingency now that Zurich's three hundred eighty thousand pounds is formally declined. They are not fools, Julian, so do not smirk as they leave. Seven trustees voted to ratify Winter Quarters for March fifth opening on raw boards, embed Gareth Price's open-minutes charter into permanent house governance, and confirm Philippa Shaw's permanent removal. {sc("W", "grp_production_equity", "grp_production_equity", 100, {"alert_level": "royal_court_7_to_2_ratified_zurich_rejected", "external_stance": "winter_quarters_spring_2027_ratified_open_minutes_permanent_zero_zurich_net"}, "Royal Court trustees voted 7-2 on the record to ratify Winter Quarters and reject Lindholm's Zurich facility permanently")}""",
        "",
        "Sir Malcolm picks up the copy of Julian's unsigned five o'clock Clean-Hands resignation sheet, tears it cleanly once down the middle, and sets both halves neatly beside Gareth's binder.",
        "",
        "SIR MALCOLM",
        f"""Your seventy-two-hour Clean-Hands Audit Pact is fulfilled cleanly and closed on the record. Yet hear me plainly: there is no billionaire cushion left under this theatre. If Winter Quarters drops below eighty-eight percent paid capacity in March, or if one unlogged rehearsal breach hits Equity's desk, those two dissenting votes become six overnight. {sc("N", "rule_or_effect", "trg_boardroom_watermark_audit_pact", 100, {"activation_status": "active -> expired", "intensity_level": "fulfilled_cleanly_at_504pm_7_to_2_roll_call_mole_removed"}, "72-hour Clean-Hands Audit Pact fulfilled at 5:04 PM GMT with Philippa removed and 7-2 open roll-call ratification", trigger_id="trg_boardroom_watermark_audit_pact", targets=["pc_julian", "npc_hannah", "npc_gareth", "npc_tessa", "npc_daniel", "npc_sir_malcolm", "npc_philippa"])}""",
        "",
        "Daniel lets out one low, stunned exhale and tucks his stamped Dramatists Guild withdrawal envelope back into his jacket.",
        "",
        "DANIEL",
        "Five-oh-five PM, and my Guild rights stay right here in Sloane Square. Seven to two in daylight beats nine to zero in a velvet trap.",
        "",
        "GARETH",
        f"""Logged and sealed: seven to two, zero anonymous counter-leaks, zero Zurich hooks, and open rehearsal minutes written straight into Royal Court's bylaws. Tessa, call Owen Pritchard downstairs before his six o'clock print lock shuts. {sc("M", "person_or_agent", "npc_sir_malcolm", 50, {"emotional": "solemn_unbending_countdown -> austere_vindicated_stewardship"}, "Sir Malcolm upheld charity law cleanly and delivered the 7-2 open verdict")}""",
        "",
        "CALLUM",
        "Raw boards, work-lamps, and eighty-eight percent minimum in March? Bloody brilliant. Give me two hours sleep and a pint before we start tech.",
        "",
        "HANNAH",
        "One pint, Callum, then Monday ten AM sharp. We still have an opening night to earn.",
    ])

    beat115 = {
        "turn_metadata": {
            "beat_id": 115,
            "scene_title": "The Five O'Clock Roll Call",
            "location_id": "royal_court_boardroom",
            "in_world_timestamp": "2027-01-15T17:04:00Z",
            "in_world_day_label": "Friday, Jan 15, 2027 | 5:04 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "24 minutes",
            "calendar_check": "Advances monotonically +24m from Beat 114 (Friday Jan 15 16:40:00Z -> 17:04:00Z).",
            "why_cut_here": "Delivers the climactic 5:00 PM Emergency Board Verdict with realistic institutional friction (7-2 split roll call with two Finance Committee trustees refusing to shake hands and Sir Malcolm warning of an 88% March solvency floor with zero billionaire cushion), cleanly retiring trg_boardroom_watermark_audit_pact.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian, Tessa, Daniel, and Hannah want recorded board ratification of Winter Quarters; Sir Malcolm demands they face the real 7-2 fragility and 88% spring survival threshold.",
                    "what_if_they_fail": "Any complacency or March box-office dip turns the two dissenting votes into a majority.",
                    "why_now": "5:04 PM immediately after the Emergency Board Vote closes, 56 minutes before Owen Pritchard's 6:00 PM Sunday Times print lock.",
                },
                "value_charge_flip": "royal_court_fate: existential_guillotine -> 7_to_2_ratified_with_zero_safety_net",
                "active_opposition_and_clock": "56 minutes to Owen Pritchard's 6:00 PM print lock; two hostile Finance Committee trustees watching March box office; zero commercial cushion.",
                "someone_behaves_badly": "Two conservative City finance trustees refuse to shake Julian's or Hannah's hands on the way out and record formal dissents over reputational risk and bare-stage solvency.",
            },
            "core_problem": "IS: Royal Court survives Zurich's takeover on a 7-2 roll call, retiring the 72-hour resignation guillotine. SHOULD: Victory without a billionaire cushion means every March ticket and every rehearsal minute now carries unforgiving accountability.",
            "pressure_and_dilemma": "They saved the play only by stripping away financial armor, leaving March 5's opening night as a make-or-break public test against Alistair Finch's well-funded West End rival.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian prepares to call Simone before her 8 PM EST Broadway curtain with the honest 7-2 news.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Royal Court's Spring 2027 open-door charter is formally ratified against Lindholm's syndicate.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "St. Mark prepares for tonight's Friday Broadway show undisturbed.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Board embeds Gareth Price's open-minutes charter directly into permanent Royal Court governance.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Sir Malcolm warns any unlogged rehearsal breach immediately flips the board against them.",
                },
                {
                    "trigger_id": "trg_january_bridge_cure_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "Awaits Monday Manhattan court unfreeze and January closing certification.",
                },
                {
                    "trigger_id": "trg_boardroom_watermark_audit_pact",
                    "status": "expired_explicitly",
                    "targets": ["pc_julian", "npc_hannah", "npc_gareth", "npc_tessa", "npc_daniel", "npc_sir_malcolm", "npc_philippa"],
                    "interaction_or_collision": "Cleanly fulfilled and explicitly retired at 5:04 PM GMT: mole unmasked and removed cleanly, zero anonymous leaks, 7-2 recorded vote achieved, resignation sheet torn.",
                },
            ],
            "who_knows_what": {
                "npc_sir_malcolm": {
                    "knows": [
                        "Royal Court ratified Winter Quarters 7-2 on an open roll call and permanently removed Philippa Shaw",
                        "Two Finance Committee trustees dissented on solvency and reputational grounds",
                    ],
                    "falsely_believes": [
                        "Arthur Lindholm will withdraw quietly to Zurich without appearing near Sloane Square tonight",
                    ],
                    "hides": [
                        "Rare quiet pride that Royal Court stood on its own two feet without selling its soul to Mayfair",
                    ],
                    "must_not_know": [
                        "That Arthur Lindholm's Bentley is already pulling toward Sloane Square for 6:10 PM",
                    ],
                    "nested_tom": [
                        "Sir Malcolm believes Julian took the 88% March warning seriously rather than celebrating prematurely",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Winter Quarters opens March 5 on bare wooden boards with his Guild rights intact",
                        "His £40,000 advance and Julian's £35,000 savings remain locked until spring box-office recoupment",
                    ],
                    "falsely_believes": [
                        "Owen Pritchard's Sunday Times front page will be an unvarnished triumphal piece praising Julian",
                    ],
                    "hides": [
                        "Quiet awe realizing he never once regretted betting his play on this room",
                    ],
                    "must_not_know": [
                        "That Owen Pritchard is still printing Beat 90's Entry 02-B and Beat 43's confession verbatim inside the Sunday lead",
                    ],
                    "nested_tom": [
                        "Daniel believes Tessa's bare-boards cut actually fits Winter Quarters' stark inheritance drama better than period paneling",
                    ],
                },
            },
            "cause_and_effect": "External auditors certify £367,000 bare-stage escrow at 4:43 PM -> Because of that, Sir Malcolm holds a 5:00 PM on-the-record trustee roll call resulting in a tense 7-2 ratification -> Irreversible consequence: Zurich is permanently rejected, trg_boardroom_watermark_audit_pact retires cleanly, and Owen Pritchard receives the final verdict ahead of 6:00 PM print lock.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_sir_malcolm",
                    "obvious_cliche_reaction": "Announces a joyful unanimous 9-0 standing ovation from the trustees.",
                    "original_chosen_reaction": "Reports an unvarnished 7-2 split roll call, defends the two dissenters as rational finance minds, and pins an 88% March survival floor straight onto Julian's chest.",
                    "new_light_reframe": "Keeps institutional politics grounded, sharp, and genuinely risky.",
                    "voice_fingerprint_check": "Measured City-solicitor candor ('They are not fools, Julian, so do not smirk as they leave').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep grounded steadiness seeing the torn resignation sheet without feeling any rush of Svengali vanity.",
                    "whole_life_pressure": "Needs to notify Simone and Martha immediately and face Owen Pritchard at 6:00 PM print lock.",
                    "sensory_perceptions": {
                        "sight": "Two neat paper halves of his resignation sitting beside Gareth's open-minutes binder.",
                        "hearing": "Callum laughing dryly about raw boards and eighty-eight percent capacity.",
                        "touch_and_kinesthetics": "Plain stitched blank notebook resting light inside his wool jacket.",
                        "smell": "Beeswax oak and wet Chelsea air.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Season 1 Beat 59 hearing Martha halve her royalty for a 92% Broadway floor—now living that exact razor-thin discipline in London."],
                    "emotions": {
                        "surface_emotion": "steady_unsentimental_readiness",
                        "hidden_underlying_emotion": "quiet_certainty_that_every_cost_paid_today_was_worth_the_freedom",
                    },
                    "needs": ["Walk downstairs for Owen Pritchard's 6:00 PM print lock and hear what Sunday's paper actually prints"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gareth",
                    "entity_type": "human",
                    "unconscious_effects": "Deep union satisfaction watching an open-minutes clause survive a billionaire ambush and become permanent Royal Court governance.",
                    "whole_life_pressure": "Must email Greg Okafor in Manhattan before 5:15 PM so Equity US logs the joint victory.",
                    "sensory_perceptions": {
                        "sight": "Sir Malcolm's stamped 7-2 roll-call page sitting cleanly in his union folio.",
                        "hearing": "Daniel returning his Guild withdrawal letter to his coat pocket.",
                        "touch_and_kinesthetics": "Brass binder rings clicking shut cleanly.",
                        "smell": "Ink and rain-damp tweed.",
                        "taste": "Cold tea.",
                    },
                    "triggered_memories": ["Looking at watermarked Entry 02-B seventy-two hours ago thinking the open charter might die in its crib."],
                    "emotions": {
                        "surface_emotion": "dry_professional_pride",
                        "hidden_underlying_emotion": "fierce_hope_that_this_transatlantic_union_model_sets_a_permanent_precedent",
                    },
                    "needs": ["Log the final 7-2 roll call and brief Owen Pritchard downstairs"],
                    "intentions": "Hand Tessa the stamped union minute and step down to Sloane Square's steps.",
                    "internal_monologue": "Open minutes written permanently into Royal Court bylaws on a recorded seven-to-two vote. Wait until Greg Okafor reads this in Manhattan.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet creative fire already stripping every leftover piece of parlor furniture out of his Act Two stage directions.",
                    "whole_life_pressure": "Needs to rewrite two technical stage cues over the weekend to fit Tessa's bare-boards floor.",
                    "sensory_perceptions": {
                        "sight": "Tessa exhaling quietly beside the red-lined budget sheet.",
                        "hearing": "Sir Malcolm warning about two Finance Committee dissents.",
                        "touch_and_kinesthetics": "Thick Guild envelope sliding back into his wool chest pocket.",
                        "smell": "Old mahogany and ink.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Season 1 Beat 1 snapping his red pen in Row Four convinced Julian only cared about ego tricks."],
                    "emotions": {
                        "surface_emotion": "dry_relieved_wit",
                        "hidden_underlying_emotion": "profound_artistic_respect_for_everyone_at_this_table",
                    },
                    "needs": ["Get downstairs, tell Simone and Martha, and prepare Monday's bare-stage rewrite"],
                    "intentions": "Walk downstairs beside Julian and Hannah to catch Owen Pritchard right after 6:00 PM lock.",
                    "internal_monologue": "Seven to two in daylight, raw boards, and zero Zurich hooks. Season One me would never have believed Julian emptied his own bank account to keep my script free.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Cold professional calculation shifting instantly from boardroom ambush to commercial West End box-office warfare.",
                    "whole_life_pressure": "Duke of York's final press-night seating for The Harbour Lease closes Tuesday.",
                    "sensory_perceptions": {
                        "sight": "Wet Sloane Square streetlights gleaming past the dark Bentley's side window.",
                        "hearing": "Arthur Lindholm receiving a brief text confirming Royal Court's 7-2 vote.",
                        "touch_and_kinesthetics": "Warm leather armrest under his gloved knuckles.",
                        "smell": "Fine leather and damp cashmere.",
                        "taste": "Dry gin.",
                    },
                    "triggered_memories": ["Hearing Owen Pritchard ask him on the phone forty minutes ago why paragraph four vanished off Hannah Doyle's 2023 memo."],
                    "emotions": {
                        "surface_emotion": "polished_unruffled_poise",
                        "hidden_underlying_emotion": "sharp_stung_determination_to_bury_winter_quarters_commercially_with_the_harbour_lease",
                    },
                    "needs": ["Keep Arthur Lindholm committed to backing The Harbour Lease's West End commercial push"],
                    "intentions": "Stand beside Lindholm outside Sloane Square at 6:10 PM and remind Julian that March press night is still undecided.",
                    "internal_monologue": "Seven to two, and Owen Pritchard is going to singe my name over Philippa Shaw on Sunday. Fine. Let Royal Court try surviving ten weeks on raw boards while The Harbour Lease sells out the Duke of York's at a hundred forty-five pounds a seat.",
                    "offscreen_activity": "Rides with Arthur Lindholm toward Sloane Square after learning of the 7-2 vote, already pivoting full West End marketing behind The Harbour Lease's March 2 opening.",
                },
            ],
        },
        "screenplay_beat": {"script": script115},
        "player_handoff": {
            "active_dilemma": "Royal Court ratified Winter Quarters 7-2 on an open roll call, retiring trg_boardroom_watermark_audit_pact—yet Owen Pritchard is locking Sunday's front page at 6:00 PM sharp, and Arthur Lindholm has not left Chelsea yet.",
            "prompt": "Jump ahead 66 minutes to 6:10 PM GMT outside Royal Court's lit Sloane Square steps as Owen Pritchard delivers his unvarnished print-lock headline and Arthur Lindholm steps from a dark Bentley across the rain-slick curb.",
        },
    }

    # =========================================================================
    # BEAT 116: Fri Jan 15, 2027 - 18:10:00Z (+1 hour 6 minutes)
    # Outside Royal Court Theatre, Sloane Square Steps.
    # 6:00 PM Sunday Times print lock just closed! Owen Pritchard refuses
    # hagiography: his front page nails Lindholm's freeze & Finch's cropped
    # memo AND prints Julian's Entry 02-B + Beat 43 confession verbatim!
    # Arthur Lindholm & Alistair Finch deliver a dry, chilling West End
    # challenge (The Harbour Lease opens 3 nights before Winter Quarters).
    # =========================================================================
    p116 = (
        "One hour and six minutes later at 6:10 PM GMT, stepping out onto Royal Court's rain-slick Sloane Square "
        "steps beside Tessa Byrne and Hannah Doyle just as Owen Pritchard slips his phone into his raincoat pocket "
        "after locking Sunday's front page, and watching a dark Bentley idle at the curb while Arthur Lindholm and "
        "Alistair Finch step calmly beneath the awning, I keep my voice level and meet both the journalist and the "
        "billionaire without flinching or asking for a soft headline: "
        '"You locked six o\'clock print ten minutes ago, Owen, so give me the exact headline before Sunday morning '
        "hits the newsstands, and tell me straight whether you kept Entry Zero-Two-B in the piece too. And good "
        "evening, Arthur, Alistair. If you drove down from Mayfair in Chelsea rain just to inspect our seven-to-two "
        "boardroom minutes, save the fuel: Tessa posted the audited bare-stage ledger online five minutes ago, and "
        'Simone just walked through St. Mark\'s stage door in New York for tonight\'s eight o\'clock curtain."'
    )
    script116 = "\n".join([
        "EXT. ROYAL COURT THEATRE LONDON - SLOANE SQUARE STEPS - EVENING",
        "",
        "6:10 PM. Cold drizzle shines across Sloane Square flagstones. Julian stands under the lit canopy with Tessa and Hannah as Owen Pritchard buttons his raincoat and Arthur Lindholm steps smoothly from an idling Bentley beside Alistair Finch.",
        "",
        "JULIAN",
        "You locked six o'clock print ten minutes ago, Owen, so give me the exact headline before Sunday morning hits the newsstands, and tell me straight whether you kept Entry Zero-Two-B in the piece too. And good evening, Arthur, Alistair. If you drove down from Mayfair in Chelsea rain just to inspect our seven-to-two boardroom minutes, save the fuel: Tessa posted the audited bare-stage ledger online five minutes ago, and Simone just walked through St. Mark's stage door in New York for tonight's eight o'clock curtain.",
        "",
        "Owen glances dryly from Julian toward Arthur Lindholm, lifting his leather satchel onto one shoulder.",
        "",
        "OWEN",
        f"""Headline reads: 'How a Billionaire's Freeze and a Cropped Memo Failed to Buy Sloane Square.' Yes, Julian, I printed Entry Zero-Two-B and your November New York Times confession verbatim in column three, because I do not write hagiographies for any director. The public gets the whole messy record, including Philippa Shaw's forty-five-thousand-pound retainer and Arthur's bad-faith Broadway hold. Goodnight, gentlemen. {sc("W", "grp_production_equity", "grp_production_equity", 75, {"external_stance": "sunday_times_front_page_locked_exposing_zurich_freeze_and_printing_full_unvarnished_record"}, "Owen Pritchard locked Sunday Times front page at 6:00 PM exposing Lindholm's freeze and Finch's cropped memo alongside Julian's full record")}""",
        "",
        "Owen walks briskly toward Sloane Square station. Arthur Lindholm studies Julian with cool, unhurried patrician precision, unbothered by the drizzle.",
        "",
        "LINDHOLM",
        f"""Credit where earned, Julian. Emptying your own New York account and stripping Tessa's set down to raw timber to clear four-forty-three showed genuine spine. My Manhattan counsel informs me Judge Halpern will lift the hold Monday morning, so Martha Rosen gets her hundred and ten thousand pounds back, plus my legal costs. Sloane Square is yours for ten weeks. {sc("M", "person_or_agent", "npc_lindholm", 50, {"emotional": "surgical_velvet_checkmate -> frosty_strategic_concession", "knowledge_gained": "Conceded Royal Court's 7-2 vote and Manhattan Show-Cause Order directly to Julian while shifting battle to March commercial opening"}, "Lindholm conceded Sloane Square cleanly while pointing straight at March commercial competition")}""",
        "",
        "Alistair Finch adjusts his cashmere scarf with dry, razor-edged West End poise.",
        "",
        "ALISTAIR",
        "Do not confuse winning a charity board vote with surviving London's spring box office, Tessa. The Harbour Lease opens at the Duke of York's on March second, three nights ahead of your bare wooden boards, already seventy percent sold at commercial West End rates. Enjoy your austere purity.",
        "",
        "HANNAH",
        "Keep your velvet curtains dry, Alistair. On March fifth we will see which audience remembers a single line on the walk home.",
        "",
        "TESSA",
        "And Julian, your phone is vibrating. Martha Rosen just texted from Forty-Fourth Street: Naomi handed the stage cleanly back to Simone, house is ninety-five percent, and Monday morning Manhattan court settles our score.",
    ])

    beat116 = {
        "turn_metadata": {
            "beat_id": 116,
            "scene_title": "Six O'Clock Print Lock",
            "location_id": "sloane_square_steps",
            "in_world_timestamp": "2027-01-15T18:10:00Z",
            "in_world_day_label": "Friday, Jan 15, 2027 | 6:10 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 6 minutes",
            "calendar_check": "Advances monotonically +1h 06m from Beat 115 (Friday Jan 15 17:04:00Z -> 18:10:00Z).",
            "why_cut_here": "Closes the Friday 72-hour thriller arc cleanly at 6:10 PM: Owen Pritchard's locked Sunday Times front page exposes Zurich without canonizing Julian (printing Entry 02-B & Beat 43 verbatim), while Arthur Lindholm concedes Sloane Square with patrician grace and Alistair Finch locks March 2 vs. March 5 commercial West End stakes.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants the unvarnished Sunday Times verdict and to face Zurich cleanly; Lindholm and Finch want to prove commercial West End gravity still rules March.",
                    "what_if_they_fail": "If Winter Quarters falters on bare boards against The Harbour Lease's 70% West End advance, Lindholm's commercial thesis still wins.",
                    "why_now": "Ten minutes past 6:00 PM Sunday Times print lock as Friday's transatlantic crisis hands off to the eight-week sprint to March opening night.",
                },
                "value_charge_flip": "public_narrative: zurich_smear_threat -> unvarnished_truth_in_print_facing_commercial_spring_duel",
                "active_opposition_and_clock": "The Harbour Lease opening March 2 at Duke of York's (70% sold) vs. Winter Quarters bare-boards opening March 5 with an 88% survival floor.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: They defeated Lindholm's boardroom vise in daylight and kept the public record honest, warts and all. SHOULD: Now the real test shifts back to where theater actually lives: whether stripped-down craft outlasts glossy commercial muscle in March.",
            "pressure_and_dilemma": "Owen Pritchard printed Julian's flaws right beside Lindholm's freeze, leaving Julian zero heroic mythology to hide behind while Finch holds a three-day head start at Duke of York's.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone enters St. Mark's stage door cleanly at 95% capacity after Naomi's triumph.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Lindholm concedes Royal Court's open charter face-to-face on Sloane Square.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Naomi Delgado hands Friday night cleanly back to Simone at 95% advance.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Open-minutes discipline now governs the entire technical sprint to March 5.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Hannah holds the artistic edge cleanly against Finch's March 2 West End challenge.",
                },
                {
                    "trigger_id": "trg_january_bridge_cure_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "Lindholm confirms Judge Halpern's Monday morning release returns Martha's £110K plus legal costs.",
                },
            ],
            "who_knows_what": {
                "npc_lindholm": {
                    "knows": [
                        "Owen Pritchard locked a Sunday Times front page exposing Zurich's bad-faith freeze and Finch's cropped memo",
                        "Manhattan court will release Martha's £110,000 plus legal fees Monday morning",
                    ],
                    "falsely_believes": [
                        "Royal Court's stripped bare-boards austerity will look cramped and underfunded next to The Harbour Lease on March 5",
                    ],
                    "hides": [
                        "Genuine cold respect that Julian paid £35,000 of his own money instead of folding",
                    ],
                    "must_not_know": [
                        "That Tessa, Martha, Daniel, and Julian will soon convert this survival pact into a permanent transatlantic co-op guild model",
                    ],
                    "nested_tom": [
                        "Lindholm believes Alistair Finch's commercial West End momentum will still prove big capital outlasts small independent houses",
                    ],
                },
                "npc_owen": {
                    "knows": [
                        "Sunday's front page is locked with both Zurich's freeze and Julian's full Entry 02-B/Beat 43 record intact",
                    ],
                    "falsely_believes": [
                        "His professional intersection with Julian and Hannah is mostly over until March 5 reviews",
                    ],
                    "hides": [
                        "Quiet journalist's satisfaction watching a genuinely rare public accountability story go to press cleanly",
                    ],
                    "must_not_know": [
                        "That he will find himself standing beside Robert Gallagher outside Sloane Square in late February comparing both rival openings",
                    ],
                    "nested_tom": [
                        "Owen believes Julian respected him more for refusing to scrub Entry 02-B out of column three",
                    ],
                },
            },
            "cause_and_effect": "Royal Court's 7-2 verdict reaches Owen Pritchard before 6:00 PM -> Because of that, Owen locks an unvarnished Sunday Times front page exposing Zurich while keeping Julian's full record public, and Lindholm & Finch concede Sloane Square while pivoting directly to March's West End duel -> Irreversible consequence: Part A's 72-hour legal war closes cleanly and launches the final sprint toward Broadway's handoff and London's March 5 Opening Curtain.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lindholm",
                    "obvious_cliche_reaction": "Rages wildly in the rain swearing melodramatic vengeance.",
                    "original_chosen_reaction": "Pays crisp patrician credit to Julian's spine, concedes Monday's Manhattan court ruling matter-of-factly, and steps back to let Alistair Finch press commercial West End arithmetic.",
                    "new_light_reframe": "Preserves Lindholm's chilling HBO-grade dignity as an institutional capitalist rather than a cartoon villain.",
                    "voice_fingerprint_check": "Measured alpine economy ('Credit where earned, Julian... Sloane Square is yours for ten weeks').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Unexpected calm watching Arthur Lindholm concede without needing a single parting jab.",
                    "whole_life_pressure": "Exhausted from 72 hours on four hours of sleep; needs to eat dinner and wait for Monday's Manhattan release.",
                    "sensory_perceptions": {
                        "sight": "Red Bentley taillights dissolving cleanly into Sloane Square drizzle.",
                        "hearing": "Owen calling out column three's unvarnished record without apology.",
                        "touch_and_kinesthetics": "Cold mist beading lightly on his coat lapels.",
                        "smell": "Wet London pavement and bus exhaust.",
                        "taste": "Clean rain air.",
                    },
                    "triggered_memories": ["Season 1 Beat 59 watching Lindholm walk out of St. Mark's mezzanine without raising his voice."],
                    "emotions": {
                        "surface_emotion": "cool_spent_lucidity",
                        "hidden_underlying_emotion": "quiet_relief_that_the_whole_truth_sits_in_print_with_zero_masks_left",
                    },
                    "needs": ["Advance cleanly into Monday's Manhattan court release and Broadway's January bridge certification"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp artistic relish already relishing the contrast between Finch's £145 velvet spectacle and Royal Court's raw timber.",
                    "whole_life_pressure": "Still has not answered her sister's text; stomach growling hard after skipping lunch.",
                    "sensory_perceptions": {
                        "sight": "Alistair Finch smoothing his cashmere scarf as the Bentley pulls off.",
                        "hearing": "Tessa reading Martha's 95% Broadway text aloud.",
                        "touch_and_kinesthetics": "Cold flagstones through leather boot soles.",
                        "smell": "Chelsea rain and roasted chestnuts near the tube.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Playing bare-stage Beckett in Dublin at twenty-four when the whole audience sat dead silent."],
                    "emotions": {
                        "surface_emotion": "wry_combative_ease",
                        "hidden_underlying_emotion": "genuine_excitement_for_march_fifth",
                    },
                    "needs": ["Grab hot food with the company and rest before Monday rehearsal"],
                    "intentions": "Wait for Tessa to finish reading Martha's text and head across to the pub.",
                    "internal_monologue": "Owen printed the whole unvarnished record, Arthur admitted Monday's court loss, and Alistair just handed us the best artistic contrast in London. Now let us actually build the play.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Deep steady exhilaration walking back into her St. Mark dressing room after Naomi Delgado held Broadway at 94.4%.",
                    "whole_life_pressure": "Half-hour call for Friday's 8:00 PM Broadway performance approaches in 90 minutes.",
                    "sensory_perceptions": {
                        "sight": "Naomi Delgado's neat handwritten sticky note on the dressing mirror: 'House is warm, go kill it.'",
                        "hearing": "Rafael warming up scales cheerfully two doors down.",
                        "touch_and_kinesthetics": "Warm wooden dressing table under her palms.",
                        "smell": "Stage makeup powder and winter wool.",
                        "taste": "Honey-lemon tea.",
                    },
                    "triggered_memories": ["Standing on Chelsea floorboards eighteen hours ago telling Julian to go burn Lindholm's script down."],
                    "emotions": {
                        "surface_emotion": "radiant_focused_calm",
                        "hidden_underlying_emotion": "deep_pride_hearing_royal_court_cleared_7_to_2_and_julian_put_his_own_skin_in",
                    },
                    "needs": ["Deliver a blistering Friday night Broadway show with Rafael and celebrate with Julian on Monday's video bridge"],
                    "intentions": "Read Julian's quick text after 6:10 PM, pocket her phone cleanly, and step into vocal warmups.",
                    "internal_monologue": "Seven to two, raw boards, and he emptied his own New York cushion rather than ask anyone for charity. Naomi left the house glowing at ninety-five percent; time to earn our end of Forty-Fourth Street.",
                    "offscreen_activity": "Enters St. Mark Theatre in Manhattan ahead of Friday's 8:00 PM curtain, receiving Naomi Delgado's warm dressing-room note and preparing to hold St. Mark's 95% winter run.",
                },
            ],
        },
        "screenplay_beat": {"script": script116},
        "player_handoff": {
            "active_dilemma": "Owen Pritchard locked Sunday's front page printing the full truth (Zurich's bad-faith freeze AND Entry 02-B verbatim), Arthur Lindholm conceded Sloane Square while Alistair Finch aimed The Harbour Lease at March 2, and St. Mark holds 95% in New York.",
            "prompt": "Jump ahead past Sunday's explosive Sunday Times publication to Monday afternoon, January 18, at 4:30 PM GMT (11:30 AM EST) as Manhattan court officially lifts Lindholm's freeze and both cities convene live on video to retire trg_january_bridge_cure_compact.",
        },
    }

    return [(p113, beat113), (p114, beat114), (p115, beat115), (p116, beat116)]


def build_chunk_10_part_b() -> list[tuple[str, dict[str, Any]]]:
    """Beats 117-120: Manhattan Court Release & Cure Closure, Bare-Boards Tech Clash, Rival West End Verdict, Naomi's Broadway Marquee."""

    # =========================================================================
    # BEAT 117: Mon Jan 18, 2027 - 16:30:00Z (+2 days 22 hours 20 minutes)
    # Royal Court Tessa's Office (Live Video Bridge with St. Mark Green Room).
    # Sunday's Sunday Times front page exploded across London; Monday morning
    # Judge Halpern officially lifted Lindholm's Paragraph 7 freeze and
    # assessed legal fees against Zurich, freeing Martha's £110K to repay
    # Hannah's £15K residual & emergency bridge patrons immediately while
    # Julian's £35K savings & Daniel's £40K advance stay locked until May
    # recoupment! Greg Okafor certifies St. Mark's 95.3% January bridge.
    # EXPLICITLY RETIRES trg_january_bridge_cure_compact!
    # =========================================================================
    p117 = (
        "Nearly three days later on Monday afternoon, January 18, at 4:30 PM GMT inside Tessa Byrne's sunlit office "
        "with yesterday's folded Sunday Times front page lying across the desk beside Barclays' cleared wire receipts, "
        "I sit beside Tessa, Daniel, Hannah Doyle, and Gareth Price facing Martha Rosen, Greg Okafor, Simone, Naomi "
        "Delgado, Rafael, and Claire on the wide transatlantic video screen after Judge Halpern lifts Arthur "
        "Lindholm's Broadway freeze in Manhattan court, keeping the real permanent costs squarely in daylight: "
        '"Read the exact ledger aloud across both rooms, Martha and Greg, so nobody mistakes Monday\'s court ruling '
        "for a fairy tale. Judge Halpern lifted Lindholm's bad-faith freeze and hit Zurich for legal fees, which "
        "means Martha's hundred and ten thousand clears right now to repay Hannah's fifteen-thousand-pound BBC "
        "residual and every Chelsea emergency bridge lender in full before Tuesday. Daniel's forty thousand and my "
        "own thirty-five thousand stay locked in Royal Court recoupment escrow until May, so I am living lean "
        "through spring. Greg, give us St. Mark's audited January close so we can retire the January Bridge Cure "
        'Compact cleanly on both unions\' books."'
    )
    script117 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - TESSA'S OFFICE - LATE AFTERNOON",
        "",
        "4:30 PM GMT. Yesterday's Sunday Times front page rests beside stamped Barclays receipts. Julian, Tessa, Daniel, Hannah, and Gareth face St. Mark's green room live on screen: Martha, Greg Okafor, Simone, Naomi, Rafael, and Claire.",
        "",
        "JULIAN",
        "Read the exact ledger aloud across both rooms, Martha and Greg, so nobody mistakes Monday's court ruling for a fairy tale. Judge Halpern lifted Lindholm's bad-faith freeze and hit Zurich for legal fees, which means Martha's hundred and ten thousand clears right now to repay Hannah's fifteen-thousand-pound BBC residual and every Chelsea emergency bridge lender in full before Tuesday. Daniel's forty thousand and my own thirty-five thousand stay locked in Royal Court recoupment escrow until May, so I am living lean through spring. Greg, give us St. Mark's audited January close so we can retire the January Bridge Cure Compact cleanly on both unions' books.",
        "",
        "Martha lifts a crisp court seal toward the webcam from St. Mark's green room with fierce, unguarded satisfaction.",
        "",
        "MARTHA (ON SCREEN)",
        f"""Judge Halpern called Lindholm's Paragraph Seven freeze a textbook bad-faith stall and ordered Zurich to pay every cent of our court costs. My hundred and ten thousand cleared Royal Court's account twenty minutes ago, Tessa, so wire Hannah Doyle her fifteen thousand first thing and clear Robert Gallagher's bridge pledges cleanly. St. Mark never touched one dollar of winter cast payroll. {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "blazing_combat_urgency -> fiercely_vindicated_resolve", "knowledge_gained": "Judge Halpern lifted Lindholm's bad-faith freeze with legal fees, releasing £110K to repay Hannah and Chelsea bridge patrons cleanly"}, "Manhattan court lifted Lindholm's Paragraph 7 freeze and cleared Martha's £110K co-production advance")}""",
        "",
        "Greg Okafor steps smoothly beside Martha, stamping St. Mark's yellow Equity compliance sheet flat on the table.",
        "",
        "GREG (ON SCREEN)",
        f"""Audited January box-office ledger certified: St. Mark closed Week Nine at ninety-five-point-three percent capacity with zero flash discounts, zero non-compete interference on Simone's March Montreal shoot, and lender David Kowalski's Cure Notice permanently extinguished. As of eleven-thirty New York time, the January Bridge Cure Compact is satisfied in full and retired from our active union docket. {sc("N", "rule_or_effect", "trg_january_bridge_cure_compact", 100, {"activation_status": "active -> expired", "intensity_level": "fulfilled_at_95_3pct_cure_cleared_lindholm_freeze_lifted"}, "Greg Okafor certified St. Mark's 95.3% January compliance and Manhattan court release, permanently retiring trg_january_bridge_cure_compact", trigger_id="trg_january_bridge_cure_compact", targets=["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"])}""",
        "",
        "Hannah Doyle glances at her phone as Tessa's Barclays repayment confirmation chimes once, giving Martha a dry British nod.",
        "",
        "HANNAH",
        "Fifteen thousand pounds landed back in my account cleanly. Thank you, Martha, and thank you, Greg. That leaves Julian and Daniel still carrying seventy-five thousand pounds of subordinated risk on raw wooden boards.",
        "",
        "SIMONE (ON SCREEN)",
        "Good, keep him honest, Hannah. Rafael and Naomi are running diagonal porch rehearsals every Tuesday so March first hands over without a single tremor. And Julian, buy groceries before you spend your last fifty quid on espresso.",
        "",
        "RAFAEL (ON SCREEN)",
        "Ninety-five-point-three percent, Kaczmarek, zero flash codes, zero tricks. Go survive your bare-boards tech in Chelsea and we will see you March first on Forty-Fourth Street.",
    ])

    beat117 = {
        "turn_metadata": {
            "beat_id": 117,
            "scene_title": "Monday Clearance Across Five Time Zones",
            "location_id": "royal_court_tessa_office",
            "in_world_timestamp": "2027-01-18T16:30:00Z",
            "in_world_day_label": "Monday, Jan 18, 2027 | 4:30 PM GMT (11:30 AM EST)",
        },
        "author_simulation": {
            "time_step_duration": "2 days 22 hours 20 minutes",
            "calendar_check": "Advances monotonically +2d 22h 20m from Beat 116 (Friday Jan 15 18:10:00Z -> Monday Jan 18 16:30:00Z).",
            "why_cut_here": "Pays off Manhattan's Monday Show-Cause hearing cleanly without erasing permanent costs: Hannah's £15K and Chelsea bridge patrons get repaid immediately while Julian's £35K and Daniel's £40K stay locked in May recoupment escrow, and Greg Okafor certifies St. Mark's 95.3% January close to explicitly retire trg_january_bridge_cure_compact.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian, Martha, and Greg want clean union certification closing January's Broadway Cure Window and repaying Hannah's emergency bridge immediately.",
                    "what_if_they_fail": "Unpaid Chelsea bridge pledges or open lender covenants would threaten March's transatlantic operations.",
                    "why_now": "Twenty minutes after Judge Halpern's Monday morning Manhattan release clears Barclays.",
                },
                "value_charge_flip": "transatlantic_solvency: emergency_bridge_strain -> broadway_cure_retired_with_creator_capital_permanently_at_risk",
                "active_opposition_and_clock": "Six weeks left until Alistair Finch's March 2 West End opening and Royal Court's March 5 bare-boards Opening Night.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Broadway's winter cure is cleanly defeated and Hannah's emergency bridge repaid, yet Julian and Daniel remain personally exposed for £75,000 until May recoupment. SHOULD: True ensemble solidarity keeps actors whole while creators bear the real entrepreneurial risk.",
            "pressure_and_dilemma": "Julian must steer Winter Quarters through six brutal weeks of stripped-down bare-boards rehearsals knowing his own personal solvency depends on crossing Sir Malcolm's 88% March threshold.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone teases Julian warmly and honestly across five time zones about buying groceries while living lean.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Broadway's January 92%+ floor clears at 95.3% with zero non-competes while London pivots into full rehearsal.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Naomi Delgado and Rafael continue Tuesday diagonal rehearsals cleanly ahead of Simone's March 1 Montreal departure.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "All repayments and subordinated balances logged cleanly on Gareth's union docket.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Full bare-boards technical rehearsal sprint begins tomorrow under open Equity UK witness.",
                },
                {
                    "trigger_id": "trg_january_bridge_cure_compact",
                    "status": "expired_explicitly",
                    "targets": ["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "Retired cleanly on both Equity US and UK ledgers after St. Mark closed January at 95.3% and Judge Halpern lifted Lindholm's freeze.",
                },
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": [
                        "Judge Halpern lifted Lindholm's freeze with legal fees and St. Mark closed January cleanly at 95.3%",
                        "Julian and Daniel still hold £75,000 subordinated inside Royal Court until May recoupment",
                    ],
                    "falsely_believes": [
                        "Once Winter Quarters opens in March, independent theaters can return to normal single-show financing",
                    ],
                    "hides": [
                        "Growing conviction that independent Broadway and London houses need a permanent co-op guild model so no billionaire can corner them again",
                    ],
                    "must_not_know": [
                        "That bare-boards tech exhaustion will ignite a sharp backstage flare-up with Callum Reid in three weeks",
                    ],
                    "nested_tom": [
                        "Martha believes Naomi Delgado has already earned permanent principal co-billing on Forty-Fourth Street",
                    ],
                },
                "npc_greg": {
                    "knows": [
                        "Every clause of the January Bridge Cure Compact was honored cleanly without discounting or non-competes",
                    ],
                    "falsely_believes": [
                        "His cross-Atlantic coordination with Gareth Price is finished for the winter",
                    ],
                    "hides": [
                        "Deep professional satisfaction watching both Equity unions shut down a billionaire's freeze together",
                    ],
                    "must_not_know": [
                        "That Martha and Tessa will soon invite both unions to co-sign a permanent Transatlantic Co-Op Charter",
                    ],
                    "nested_tom": [
                        "Greg believes Julian proved he can lead without ever needing a private trick again",
                    ],
                },
            },
            "cause_and_effect": "Owen Pritchard's Sunday Times front page hits newsstands and Judge Halpern lifts Lindholm's freeze Monday morning -> Because of that, Martha's £110K repays Hannah and Chelsea bridge patrons while Greg certifies St. Mark's 95.3% January close -> Irreversible consequence: trg_january_bridge_cure_compact retires cleanly while Julian and Daniel shoulder £75K of bare-boards recoupment risk into February tech.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Offers to leave her £15,000 in permanently out of newfound devotion.",
                    "original_chosen_reaction": "Accepts her exact repayment briskly and unsentimentally, pointing directly at the £75,000 subordinated burden still sitting on Julian and Daniel.",
                    "new_light_reframe": "Maintains realistic financial boundaries and adult peer parity.",
                    "voice_fingerprint_check": "Dry, grounded British exactitude ('Fifteen thousand pounds landed back in my account cleanly').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet warmth hearing Simone tease him about buying groceries across five time zones.",
                    "whole_life_pressure": "Three weeks until London bare-boards tech dress; bank balance stripped down to basic spring rent.",
                    "sensory_perceptions": {
                        "sight": "Simone smiling cleanly beside Naomi and Rafael on Tessa's sunlit video monitor.",
                        "hearing": "Greg Okafor stamping St. Mark's Cure Notice permanently retired.",
                        "touch_and_kinesthetics": "Warm wooden chair arm steady beneath his wrists.",
                        "smell": "Fresh newsprint and hot tea.",
                        "taste": "Plain black tea.",
                    },
                    "triggered_memories": ["Season 2 Beat 93 staring at St. Mark's 91.4% lender Cure Notice wondering if both cities would collapse together."],
                    "emotions": {
                        "surface_emotion": "steady_grounded_relief",
                        "hidden_underlying_emotion": "sharp_quiet_focus_knowing_the_hardest_craft_work_on_raw_boards_starts_now",
                    },
                    "needs": ["Advance into February bare-boards technical rehearsals in Sloane Square"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet exhilaration seeing Martha's £110,000 settle every Chelsea emergency bridge cleanly.",
                    "whole_life_pressure": "Must meet Royal Court's lighting chief at 5:30 PM to plot work-lamp angles for the stripped stage.",
                    "sensory_perceptions": {
                        "sight": "Barclays confirmation ticks clearing Hannah's £15,000 and Robert Gallagher's Chelsea pledges.",
                        "hearing": "Martha's crisp New York triumph echoing off Chelsea walls.",
                        "touch_and_kinesthetics": "Folded Sunday Times paper warm under her elbow.",
                        "smell": "Paper ink and winter sun through dusty glass.",
                        "taste": "Earl Grey.",
                    },
                    "triggered_memories": ["Sitting in this exact room six days ago staring at Philippa's leaked photocopy thinking Royal Court was dead."],
                    "emotions": {
                        "surface_emotion": "composed_brisk_satisfaction",
                        "hidden_underlying_emotion": "keen_anticipation_wondering_how_raw_boards_will_test_the_cast_in_tech",
                    },
                    "needs": ["Keep rehearsal rooms disciplined through February bare-boards tech"],
                    "intentions": "Send the final repayment receipts to Sir Malcolm's auditors and head downstairs to lighting.",
                    "internal_monologue": "Every emergency patron repaid before Tuesday, Hannah whole, and January Broadway locked at ninety-five-point-three. Now let us see what happens when Callum and Hannah actually live inside raw boards for twelve hours a day.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_callum",
                    "entity_type": "human",
                    "unconscious_effects": "Physical fatigue already building from long Act Two line runs while quietly missing a proper scenic wall to lean against.",
                    "whole_life_pressure": "Subletting a cramped flat in Clapham with a broken radiator through January cold.",
                    "sensory_perceptions": {
                        "sight": "Stark unpainted timber floor stretching empty under two overhead work-lamps downstairs.",
                        "hearing": "Stage carpenters unscrewing the last remnant of the cancelled mahogany frame.",
                        "touch_and_kinesthetics": "Cold wooden chair seat chilling through worn jeans.",
                        "smell": "Fresh sawdust and cold brick.",
                        "taste": "Lukewarm mug coffee.",
                    },
                    "triggered_memories": ["Running a bare fringe show in Glasgow where raw glare exposed every small hesitation."],
                    "emotions": {
                        "surface_emotion": "game_working_actor_grit",
                        "hidden_underlying_emotion": "creeping_irritation_that_losing_the_set_puts_all_pressure_naked_onto_his_shoulders",
                    },
                    "needs": ["Find physical anchors on an empty floor before technical dress"],
                    "intentions": "Keep rehearsing hard, though exhaustion will test his temper come February tech.",
                    "internal_monologue": "Raw boards sound noble in a boardroom. Standing under bare overhead lamps for ten hours straight with nowhere to hide is going to chew all of us up by February.",
                    "offscreen_activity": "Walks the freshly stripped bare wooden stage downstairs alone, feeling the stark exposure of Tessa's £13,000 scenic cut firsthand.",
                },
            ],
        },
        "screenplay_beat": {"script": script117},
        "player_handoff": {
            "active_dilemma": "Manhattan court lifted Lindholm's freeze, Hannah and Chelsea bridge patrons are repaid cleanly, and trg_january_bridge_cure_compact is retired—leaving Julian and Daniel carrying £75,000 of subordinated risk straight into brutal February bare-boards tech rehearsals.",
            "prompt": "Jump ahead twenty days to Sunday night, February 7, at 8:15 PM GMT during Winter Quarters' grueling bare-boards technical dress at Royal Court when raw exhaustion and Tessa's £13,000 set cut spark a live onstage collision with Callum Reid.",
        },
    }

    # =========================================================================
    # BEAT 118: Sun Feb 7, 2027 - 20:15:00Z (+20 days 3 hours 45 minutes)
    # Royal Court Downstairs Stage. FRICTION BEAT (someone_behaves_badly)!
    # Exhausted bare-boards technical dress: Callum Reid snaps mid-scene over
    # the harsh overhead work-lamp glare and Tessa's £13K stripped set,
    # accusing Daniel of writing a courtroom lecture and snapping at Julian
    # for secretly loving monastic directorial austerity!
    # Julian stays hands-off in Row Four—no Svengali lecture, no cues—letting
    # Daniel answer bluntly and Hannah & Callum forge a devastating physical
    # discovery with the wooden chair under Gareth Price's open minutes.
    # =========================================================================
    p118 = (
        "Twenty days later on Sunday evening, February 7, at 8:15 PM GMT during our tenth straight hour of bare-boards "
        "technical dress in Sloane Square, when exhausted Callum Reid breaks mid-speech under the blinding overhead "
        "work-lamp glare, shoves his wooden chair back with a sharp scrape, and snaps at Daniel and me from the apron "
        "that stripping thirteen thousand pounds of scenery turned Act Two into an arid courtroom lecture, I keep my "
        "pen down in Row Four, refuse to climb onstage or soothe him with directorial polish, and let the friction "
        "stand completely in the open before Gareth Price's ledger: "
        '"Hold tech right there, lights up half, and Gareth, leave that chair scrape in tonight\'s open minutes. I am '
        "not walking onto your boards to lecture you on noble poverty, Callum, because you are right about one thing: "
        "that overhead lamp is brutal and losing the probate wall left you and Hannah exposed with zero furniture to "
        "hide behind. If my silence in Row Four feels like monastic smugness after ten hours on cold timber, call it "
        "straight to my face. Daniel, do not defend your script from the stalls, and Hannah, do not rescue me. What "
        'does that wooden chair actually need to do in Act Two so neither of you is trapped under a spotlight?"'
    )
    script118 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS STAGE - NIGHT",
        "",
        "8:15 PM. Tenth hour of tech. Harsh work-lamps glare over unpainted boards. Callum shoves his wooden chair back, squinting at Julian and Daniel in Row Four beside Hannah and Gareth.",
        "",
        "CALLUM",
        f"""Stop! Bloody stop! I have stood under that bare bulb since eleven squinting through inheritance law while the stalls nod like monks! Cutting thirteen thousand pounds did not make Act Two pure, Daniel; it turned a dying house into an interrogation room! And spare me the quiet stare from Row Four, Julian: part of you loves watching us sweat on raw timber for the critics! {sc("M", "person_or_agent", "npc_callum", 50, {"emotional": "steady_unshakeable_grit -> exhausted_combative_frustration"}, "Ten hours of harsh bare-boards tech glare pushed Callum to snap openly at Daniel and Julian")}""",
        "",
        "Silence hangs sharp across the cold auditorium. Julian keeps both hands flat on the Row Four armrest without standing.",
        "",
        "JULIAN",
        "Hold tech right there, lights up half, and Gareth, leave that chair scrape in tonight's open minutes. I am not walking onto your boards to lecture you on noble poverty, Callum, because you are right about one thing: that overhead lamp is brutal and losing the probate wall left you and Hannah exposed with zero furniture to hide behind. If my silence in Row Four feels like monastic smugness after ten hours on cold timber, call it straight to my face. Daniel, do not defend your script from the stalls, and Hannah, do not rescue me. What does that wooden chair actually need to do in Act Two so neither of you is trapped under a spotlight?",
        "",
        "Daniel rubs his tired brow once, answering Callum plainly without pride or defensiveness.",
        "",
        "DANIEL",
        "He is right about the glare, Julian. When I wrote the probate argument, the brother had a doorframe to lean on so he did not look like a witness on trial. Cut two lines of exposition on page seventy-two if the floor feels empty, Callum.",
        "",
        "Hannah walks quietly across the raw boards, pulls Callum's shoved chair straight out of the overhead pool of glare, and turns it sideways facing the dark wing rather than the audience.",
        "",
        "HANNAH",
        f"""Keep your lines, Daniel. Look where Callum just kicked the chair, three feet off the hot spot. If I put the tin key on the table and you sit sideways in half-shadow refusing to look at me while you answer, the overhead bulb stops interrogating you and starts burning me instead. Try it once, Callum, no director notes, just you and me. {sc("M", "person_or_agent", "npc_hannah", 50, {"emotional": "fierce_sovereign_agency -> electric_collaborative_flow"}, "Hannah turned Callum's angry chair scrape into a sovereign physical staging breakthrough in Act Two")}""",
        "",
        "Callum exhales once, drops onto the angled wooden chair in half-shadow, and throws Hannah the exact cutting line with sudden, devastating stillness.",
        "",
        "CALLUM",
        f"""Bloody hell. Sitting sideways out of the glare makes every word land like a blade. Sorry I snapped at your beard, Daniel, and cheers for staying in Row Four, Julian. {sc("M", "person_or_agent", "npc_callum", 50, {"emotional": "exhausted_combative_frustration -> galvanized_sovereign_ownership"}, "Callum discovered genuine uncoerced physical command using the angled chair and half-shadow")}""",
        "",
        "GARETH",
        "Logged verbatim at eight-twenty-one PM: actor dispute over lighting glare, zero directorial coercion, Chair Move invented jointly by Hannah Doyle and Callum Reid. Take fifteen minutes, everybody.",
    ])

    beat118 = {
        "turn_metadata": {
            "beat_id": 118,
            "scene_title": "Raw Boards and Angry Work-Lamps",
            "location_id": "royal_court_downstairs",
            "in_world_timestamp": "2027-02-07T20:15:00Z",
            "in_world_day_label": "Sunday, Feb 7, 2027 | 8:15 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "20 days 3 hours 45 minutes",
            "calendar_check": "Advances monotonically +20d 3h 45m from Beat 117 (Monday Jan 18 16:30:00Z -> Sunday Feb 7 20:15:00Z).",
            "why_cut_here": "Pays off the real permanent consequence of Tessa's £13,000 bare-boards cut AND proves Season 2's core thematic reckoning in action (never naming any framework aloud): under exhaustion and genuine friction (Callum snapping angrily at Daniel and Julian), Julian refuses Svengali ego or polished control, leaving space for Hannah and Callum to turn anger and raw timber into sovereign creative flow logged openly by Gareth.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Callum wants relief from exposing bare-boards glare; Julian wants genuine actor-owned staging rather than obedient compliance.",
                    "what_if_they_fail": "If Julian steps onstage to impose a clever blocking fix, he reverts to old autocracy and kills the cast's hard-won ownership.",
                    "why_now": "Tenth hour of Sunday technical dress, four weeks before March 5 Opening Night.",
                },
                "value_charge_flip": "rehearsal_room: exhausted_resentful_fracture -> sovereign_ensemble_discovery_under_austerity",
                "active_opposition_and_clock": "Physical austerity of the £13K set cut; ten-hour tech fatigue; 26 days to Press Opening Night.",
                "someone_behaves_badly": "Callum Reid loses his temper mid-scene, shoves his chair across the floor, calls Act Two an arid interrogation room, and accuses Julian of secretly enjoying austere minimalism to impress critics.",
            },
            "core_problem": "IS: Stripping £13,000 of scenic design creates real physical harshness that wears down working actors during long tech hours. SHOULD: True shared ensemble authority survives anger cleanly and converts real material limits into sharper art than fear ever could.",
            "pressure_and_dilemma": "Julian could smoothly impose a brilliant directorial fix from the stage in thirty seconds, reclaiming central authority—or hold Row Four through Callum's sting so the actors own the discovery themselves.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Quiet nightly phone calls with New York Simone keep Julian grounded without directorial vanity.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Open-charter ensemble discipline proves itself on London's bare boards under pressure.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Across the Atlantic, Naomi Delgado and Rafael finalize March 1 handoff blocking cleanly.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Gareth logs the entire lighting dispute and actors' chair invention verbatim without scrubbing conflict.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Zero biographical extraction or cadence cues; Callum speaks bluntly to Julian's face without fear of retaliation.",
                },
            ],
            "who_knows_what": {
                "npc_callum": {
                    "knows": [
                        "Julian absorbed his angry pushback without pulling rank, and turning the chair sideways into half-shadow unlocked Act Two completely",
                    ],
                    "falsely_believes": [
                        "That harsh lighting moment was just a lucky accidental fix rather than the whole visual signature that will stun critics on March 5",
                    ],
                    "hides": [
                        "Fierce quiet respect realizing he can lose his temper honestly in Julian's room and come out stronger",
                    ],
                    "must_not_know": [
                        "That Alistair Finch's The Harbour Lease is already drawing £145 corporate sellouts down the road at Duke of York's",
                    ],
                    "nested_tom": [
                        "Callum believes Hannah Doyle now completely trusts Julian's hands-off Row Four discipline",
                    ],
                },
                "npc_hannah": {
                    "knows": [
                        "Julian had the exact technical answer ready and deliberately stayed silent in Row Four so she and Callum owned the discovery",
                    ],
                    "falsely_believes": [
                        "Her final conversation with Julian on Opening Night will just be a brief polite handshake",
                    ],
                    "hides": [
                        "Startled, unsentimental warmth realizing this is the finest rehearsal room she has stood inside in ten years",
                    ],
                    "must_not_know": [
                        "That National Theatre scouts are quietly booking seats for March 5 Press Opening Night",
                    ],
                    "nested_tom": [
                        "Hannah believes Julian genuinely outgrew the need to be the smartest ego in the room",
                    ],
                },
            },
            "cause_and_effect": "Tessa's Beat 114 £13,000 bare-boards cut exposes the cast to harsh tech glare -> Because of that, exhausted Callum snaps openly at Daniel and Julian, and Julian holds Row Four hands-off -> Irreversible consequence: Hannah and Callum invent the devastating sideways-chair half-shadow staging that becomes Winter Quarters' defining theatrical image.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_callum",
                    "obvious_cliche_reaction": "Gives a tearful speech thanking Julian for teaching him artistic courage.",
                    "original_chosen_reaction": "Snaps irritably under glare, accuses Julian of liking austere suffering for critics, then laughs dryly once the sideways chair works and apologizes to Daniel's beard.",
                    "new_light_reframe": "Makes creative breakthrough feel messy, sweaty, and authentically theatrical.",
                    "voice_fingerprint_check": "Blunt working-class British stage candor ('Bloody hell... Sorry I snapped at your beard, Daniel').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Old directorial impulse itching for half a second to climb onto the stage and fix the chair angle himself—then letting it pass cleanly without resistance.",
                    "whole_life_pressure": "Three weeks until London previews and his 48-hour flight back to New York for Simone's March 1 Montreal send-off.",
                    "sensory_perceptions": {
                        "sight": "Callum sitting sideways in half-shadow while the stark overhead bulb pins Hannah cleanly beside the tin key.",
                        "hearing": "The sharp wooden scrape followed by sudden breathless silence across the whole house.",
                        "touch_and_kinesthetics": "Cool red velvet armrest steady beneath his open hands.",
                        "smell": "Hot stage lamp filaments and unpainted timber.",
                        "taste": "Stale theater water.",
                    },
                    "triggered_memories": ["Season 1 Beat 1 walking eight inches from Simone with a brass lighter thinking only his hand could make a scene catch fire."],
                    "emotions": {
                        "surface_emotion": "calm_unflinching_presence",
                        "hidden_underlying_emotion": "deep_quiet_exhilaration_watching_actors_outshine_anything_he_could_have_dictated",
                    },
                    "needs": ["Carry this sovereign bare-boards clarity cleanly into late-February previews"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Pure creative flow lighting up the instant she noticed the shadow edge three feet outside the bulb.",
                    "whole_life_pressure": "Knees stiff from standing on uncarpeted timber since eleven AM.",
                    "sensory_perceptions": {
                        "sight": "Callum's silhouette cutting sharp in half-shadow across the probate table.",
                        "hearing": "Gareth's dry pen scratching the open minute cleanly.",
                        "touch_and_kinesthetics": "Rough wooden chair back warm from Callum's palms.",
                        "smell": "Sawdust and warm tungsten light.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["2023 Donmar where questioning a lighting cue got an actor frozen out for two days—watching Julian leave the chair scrape in open minutes instead."],
                    "emotions": {
                        "surface_emotion": "crisp_electric_command",
                        "hidden_underlying_emotion": "quiet_certainty_that_winter_quarters_is_going_to_shake_london",
                    },
                    "needs": ["Lock this sideways-chair turn into Monday's lighting plot before previews open"],
                    "intentions": "Grab tea with Callum during the fifteen-minute break and refine the tin-key timing.",
                    "internal_monologue": "He stayed in Row Four, took Callum's jab straight on the chin, and let us invent the best staging beat of the whole play. That is the real proof, not any press quote.",
                },
                {
                    "character_id": "npc_callum",
                    "entity_type": "human",
                    "unconscious_effects": "Instant release of three weeks of cramped-flat exhaustion the moment his feet found half-shadow.",
                    "whole_life_pressure": "Last tube back to Clapham leaves at 11:30 PM; needs to call his landlord about the radiator.",
                    "sensory_perceptions": {
                        "sight": "Overhead bulb suddenly lighting Hannah's face like a Caravaggio painting while his own eyes rest cool in shadow.",
                        "hearing": "Daniel offering to cut exposition without ego.",
                        "touch_and_kinesthetics": "Solid timber rungs steady beneath his boots.",
                        "smell": "Dusty stage floor and hot lamp glass.",
                        "taste": "Dry coffee.",
                    },
                    "triggered_memories": ["Every tyrannical director who ever screamed back when an actor questioned a mark."],
                    "emotions": {
                        "surface_emotion": "sheepish_electrified_grit",
                        "hidden_underlying_emotion": "fierce_loyalty_to_this_bare_boards_company",
                    },
                    "needs": ["Catch fifteen minutes of air and nail the Act Two run before hard out"],
                    "intentions": "Apologize briskly to Daniel and run the sideways-chair turn twice cleanly after break.",
                    "internal_monologue": "Sitting sideways turns the glare right onto her and lets every line cut twice as sharp. First time in my career I snapped at a director and got handed the keys to the scene instead of a lecture.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Polished West End satisfaction watching Duke of York's ornate period harbor set glide smoothly into preview tech.",
                    "whole_life_pressure": "Three corporate hospitality suites booked for The Harbour Lease's late-February preview week.",
                    "sensory_perceptions": {
                        "sight": "Gilded harbor wainscoting and silk drapes rising cleanly under warm amber rigs.",
                        "hearing": "His press agent confirming £145 top-price corporate bookings holding strong.",
                        "touch_and_kinesthetics": "Heavy linen program proof smooth between his fingers.",
                        "smell": "Fresh scenic paint and dry claret.",
                        "taste": "Bordeaux.",
                    },
                    "triggered_memories": ["Seeing Royal Court's stripped budget sheet on Owen Pritchard's Sunday Times page."],
                    "emotions": {
                        "surface_emotion": "serene_commercial_confidence",
                        "hidden_underlying_emotion": "nagging_awareness_that_the_harbour_lease_feels_slightly_safer_than_electric",
                    },
                    "needs": ["Lock glowing early West End buzz before Winter Quarters opens March 5"],
                    "intentions": "Invite Owen Pritchard and Robert Gallagher to early previews at Duke of York's later this month.",
                    "internal_monologue": "Handsome timber, plush seats, seventy percent sold at West End prices, and a prestigious British literary estate already returning my calls for autumn. Let Julian enjoy his bare bulb in Chelsea.",
                    "offscreen_activity": "Oversees glossy technical rehearsals for The Harbour Lease at the Duke of York's while quietly opening autumn talks with a prominent British literary estate.",
                },
            ],
        },
        "screenplay_beat": {"script": script118},
        "player_handoff": {
            "active_dilemma": "Callum's bare-boards tech blowup turned into the defining half-shadow staging discovery of Winter Quarters—and now late February brings the first real head-to-head verdict between Alistair Finch's glossy West End preview and Royal Court's raw timber.",
            "prompt": "Jump ahead nineteen days to Friday night, February 26, at 10:40 PM GMT outside Royal Court's stage door as senior critic Robert Gallagher and Sunday Times reporter Owen Pritchard weigh Alistair Finch's rival Duke of York's preview straight against Royal Court's final preview.",
        },
    }

    # =========================================================================
    # BEAT 119: Fri Feb 26, 2027 - 22:40:00Z (+19 days 2 hours 25 minutes)
    # Royal Court Stage Door & Sloane Square Alley.
    # Head-to-head West End reality check! Robert Gallagher (flown from NYC)
    # and Owen Pritchard just saw Alistair Finch's The Harbour Lease earlier
    # this week AND Royal Court's final preview tonight!
    # Realistic nuance: Finch's play is NOT a laughable flop (it is slick,
    # handsome, selling £145 corporate seats cleanly), yet hermetically sealed—
    # while Hannah & Callum's sideways-chair silence tonight froze 400 people!
    # Finch sends Tessa a crisp courier note teasing his autumn literary estate.
    # =========================================================================
    p119 = (
        "Nineteen days later on Friday night, February 26, at 10:40 PM GMT outside Royal Court's lit brick stage door "
        "minutes after our final London preview curtain drops, stepping into crisp Chelsea air beside Tessa Byrne "
        "and Daniel to find Robert Gallagher, just off the New York flight, standing over two half-pints with Owen "
        "Pritchard right as a courier hands Tessa a thick cream card embossed from the Duke of York's, I ask both "
        "critics for the unvarnished comparison before I board tomorrow night's flight to New York for Simone's "
        "Montreal send-off: "
        '"Give it to me blunt without flattering my empty wallet, Robert and Owen. Both of you saw Alistair '
        "Finch's preview of The Harbour Lease at the Duke of York's this week, and both of you just sat through our "
        "final bare-boards preview tonight. Tell me honestly how strong Finch's show actually is against our eighty-"
        "eight-percent March floor, and Tessa, read whatever polite threat Alistair just sent over in cream stationery "
        'before I fly home to Forty-Fourth Street tomorrow."'
    )
    script119 = "\n".join([
        "EXT. ROYAL COURT THEATRE LONDON - STAGE DOOR ALLEY - NIGHT",
        "",
        "10:40 PM. Cold February mist rings the brick stage-door lamp. Robert Gallagher and Owen Pritchard hold glass tumblers outside the pub wall as Julian, Tessa, and Daniel step out and a courier passes Tessa a thick cream envelope.",
        "",
        "JULIAN",
        "Give it to me blunt without flattering my empty wallet, Robert and Owen. Both of you saw Alistair Finch's preview of The Harbour Lease at the Duke of York's this week, and both of you just sat through our final bare-boards preview tonight. Tell me honestly how strong Finch's show actually is against our eighty-eight-percent March floor, and Tessa, read whatever polite threat Alistair just sent over in cream stationery before I fly home to Forty-Fourth Street tomorrow.",
        "",
        "Robert Gallagher tucks his heavy tweed scarf tighter, speaking with unhurried, unsentimental critical precision.",
        "",
        "GALLAGHER",
        f"""Do not let anyone tell you The Harbour Lease is rubbish, Julian; it is not. Finch mounted a handsome, expensive period drama with fine silk tailoring and two dependable television leads. Corporate tourists will happily pay one hundred forty-five pounds a seat through Easter, which means he is real competition for spring press oxygen. Yet every single pause in that theater felt vacuum-sealed inside velvet. Tonight in Chelsea, when Callum turned that wooden chair sideways into half-shadow and Hannah laid that tin key down, four hundred strangers forgot to breathe for four full seconds. {sc("M", "person_or_agent", "npc_gallagher", 50, {"emotional": "profoundly_moved_critical_conviction -> razor_incandescent_anticipation", "knowledge_gained": "Compared Finch's slick commercial Duke of York's preview directly against Winter Quarters' devastating bare-boards final preview"}, "Gallagher gave a nuanced real-world critical comparison confirming Finch's commercial polish vs. Royal Court's living fire")}""",
        "",
        "Owen Pritchard lifts his glass dryly, nodding once toward Daniel.",
        "",
        "OWEN",
        "Robert is dead right. Alistair will collect tidy three-star reviews and healthy West End tourist money for eight weeks. You lot have no scenery, no corporate hospitality suites, and the sharpest living Act Two I have seen in London since before the pandemic. March fifth is going to be loud.",
        "",
        "Tessa slits Alistair Finch's embossed cream card cleanly with her thumb and reads two crisp lines aloud in the lamplight.",
        "",
        "TESSA",
        f"""Listen to Alistair's manners: 'Warm congratulations on surviving winter previews, Tessa. Our March second gala is sold solid, and our autumn acquisition of the Hargrave literary estate closes Monday. Best regards, Alistair.' Translation: win March fifth or not, he is already locking up autumn's prestige London houses before independent theaters can breathe. {sc("M", "person_or_agent", "npc_tessa", 25, {"knowledge_gained": "Learned Alistair Finch is closing an autumn West End deal with the Hargrave literary estate while selling out The Harbour Lease's March 2 gala"}, "Tessa decoded Alistair Finch's backstage card signaling his next autumn West End power play")}""",
        "",
        "DANIEL",
        "Let him buy all the silk curtains in Mayfair. Julian, catch your plane to New York tomorrow, watch Naomi take St. Mark cleanly on Monday, say a proper goodbye to Simone before Montreal, and be back in Row Four by Friday night.",
        "",
        "GALLAGHER",
        "And tell Martha Rosen I expect an honest ledger after Opening Night. London and Broadway both need a way to survive men like Finch without passing hats every January.",
    ])

    beat119 = {
        "turn_metadata": {
            "beat_id": 119,
            "scene_title": "Velvet Gloss vs. Chelsea Timber",
            "location_id": "royal_court_stage_door",
            "in_world_timestamp": "2027-02-26T22:40:00Z",
            "in_world_day_label": "Friday, Feb 26, 2027 | 10:40 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "19 days 2 hours 25 minutes",
            "calendar_check": "Advances monotonically +19d 2h 25m from Beat 118 (Sunday Feb 7 20:15:00Z -> Friday Feb 26 22:40:00Z).",
            "why_cut_here": "Delivers an honest, realistic non-cartoon verdict on Alistair Finch's rival play The Harbour Lease (slick, commercially viable at £145 corporate tickets, NOT an absurd flop—yet hermetically sealed next to Hannah & Callum's living bare-boards silence) while seeding Finch's autumn Hargrave literary estate move and Gallagher's push for a permanent post-Opening co-op ledger.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants an unvarnished critical reality check before flying to New York for Simone's Montreal departure; Gallagher and Owen confirm both Royal Court's artistic thunder and Finch's real commercial durability.",
                    "what_if_they_fail": "Even if March 5 wins reviews, Finch's autumn literary-estate lock could squeeze independent open-charter houses off major London stages.",
                    "why_now": "Final preview night before Julian's 48-hour flight to Broadway and seven days before March 5 Press Opening Night.",
                },
                "value_charge_flip": "rival_duel: abstract_march_threat -> clear_eyed_artistic_edge_against_durable_west_end_capital",
                "active_opposition_and_clock": "The Harbour Lease gala March 2; Finch's autumn Hargrave literary estate deal; Winter Quarters Press Night March 5.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Royal Court's bare-boards artistry is genuinely transcendent, yet Finch's slick West End play will still sell commercial seats and expand into autumn prestige properties. SHOULD: Winning one night is not enough—both cities must build a durable economic model that survives past spring.",
            "pressure_and_dilemma": "Julian leaves London for 48 hours right before Press Opening Week to honor Simone's Montreal departure and Naomi's Broadway takeover, trusting Hannah, Callum, Tessa, and Daniel completely on Sloane Square.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian flies to New York specifically to honor Simone's March 1 departure in person under equal adult partnership.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Both plays approach March convergence: Naomi takes St. Mark cleanly while Winter Quarters hits Press Night.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "48 hours until Naomi Delgado officially assumes Broadway above-the-title billing.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Open-minutes rehearsal discipline held cleanly through every single February preview.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Gallagher confirms Hannah and Callum's four-second bare-boards silence landed cleanly with zero Svengali tricks.",
                },
            ],
            "who_knows_what": {
                "npc_gallagher": {
                    "knows": [
                        "The Harbour Lease is commercially slick and tourist-proof at £145 yet emotionally sealed",
                        "Hannah and Callum's sideways-chair bare-boards silence stopped 400 Chelsea patrons cold tonight",
                    ],
                    "falsely_believes": [
                        "Julian is already financially flush again after Martha's January Manhattan court win",
                    ],
                    "hides": [
                        "Quiet excitement knowing his March 6 review is going to shake both sides of the Atlantic",
                    ],
                    "must_not_know": [
                        "That National Theatre's repertoire director is already quietly exploring an August Edinburgh twin-bill invitation",
                    ],
                    "nested_tom": [
                        "Gallagher believes Martha and Tessa must turn this winter coalition into a permanent transatlantic structure",
                    ],
                },
                "npc_tessa": {
                    "knows": [
                        "Alistair Finch is closing an autumn West End prestige transfer with the Hargrave literary estate Monday",
                        "Winter Quarters' final preview just left Robert Gallagher and Owen Pritchard stunned",
                    ],
                    "falsely_believes": [
                        "She will have a quiet April after March 5 Press Opening Night to figure out autumn financing",
                    ],
                    "hides": [
                        "First quiet stirrings of a bold co-op charter idea with Martha Rosen once Opening Night reviews print",
                    ],
                    "must_not_know": [
                        "That National Theatre scouts sat in Row Six tonight and loved what they saw",
                    ],
                    "nested_tom": [
                        "Tessa believes Julian trusting the company for 48 hours right before Press Week proves his growth more than any speech",
                    ],
                },
            },
            "cause_and_effect": "Winter Quarters completes its bare-boards final preview the same week The Harbour Lease previews at Duke of York's -> Because of that, Gallagher and Owen confirm Royal Court holds devastating living superiority against Finch's slick commercial gloss while Finch signals an autumn literary-estate strike -> Irreversible consequence: Julian flies cleanly to New York for Simone and Naomi's March 1 Broadway handoff while the seed of Season 3's Co-Op Charter takes root.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gallagher",
                    "obvious_cliche_reaction": "Laughs that Alistair Finch's play is a humiliating disaster nobody will buy tickets to.",
                    "original_chosen_reaction": "Gives a realistic, seasoned theater critic's verdict: Finch's play is handsome, competent, and commercially lucrative at £145 a ticket, yet emotionally airless beside Chelsea's raw timber.",
                    "new_light_reframe": "Honors real theatrical economics and keeps Alistair Finch a genuine enduring rival.",
                    "voice_fingerprint_check": "Gravelly, authoritative New York theater-critic cadence ('vacuum-sealed inside velvet').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep steady calm realizing he can fly to New York for 48 hours right before Press Opening Week without panicking over losing control of Sloane Square.",
                    "whole_life_pressure": "Heathrow red-eye booked tomorrow; six-week Montreal separation from Simone begins Tuesday dawn.",
                    "sensory_perceptions": {
                        "sight": "Finch's embossed cream card gleaming cold under the brick stage-door lamp.",
                        "hearing": "Gallagher describing four hundred Londoners forgetting to breathe over Callum's sideways chair.",
                        "touch_and_kinesthetics": "Simone's spare brass Grove Street key warm in his coat pocket.",
                        "smell": "Cold February mist, pub hops, damp brick.",
                        "taste": "Crisp night air.",
                    },
                    "triggered_memories": ["Season 1 Beat 56 watching Gallagher sit in St. Mark's Row Four—now hearing him describe the exact same uncoerced silence in London."],
                    "emotions": {
                        "surface_emotion": "measured_wry_readiness",
                        "hidden_underlying_emotion": "fierce_longing_to_hold_simone_in_west_village_before_montreal",
                    },
                    "needs": ["Fly to New York, honor Naomi Delgado's Broadway marquee takeover, and meet Simone cleanly on Grove Street"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Thirty years of jaded theater-going suddenly recharged by watching bare wood beat silk curtains.",
                    "whole_life_pressure": "Jet-lagged from New York; must file a sharp London dispatch by Sunday evening.",
                    "sensory_perceptions": {
                        "sight": "Julian standing easy and un-theatrical in a worn wool coat beside Daniel and Tessa.",
                        "hearing": "Tessa reading Alistair Finch's chilly autumn note aloud.",
                        "touch_and_kinesthetics": "Cold glass tumbler sweating against his gloved palm.",
                        "smell": "London drizzle and bitter ale.",
                        "taste": "Dry cask bitter.",
                    },
                    "triggered_memories": ["Watching Simone and Rafael hold seven seconds of silence on Forty-Fourth Street in November."],
                    "emotions": {
                        "surface_emotion": "gravelly_measured_authority",
                        "hidden_underlying_emotion": "deep_gratitude_watching_two_atlantic_rooms_refuse_to_sell_out",
                    },
                    "needs": ["Save his strongest prose for March 5 Press Opening Night"],
                    "intentions": "Finish his half-pint with Owen Pritchard and head back to his Kensington hotel.",
                    "internal_monologue": "Finch's show will make money and leave zero mark on anyone's bones. Tonight's sideways chair in half-shadow is going to live in London memory for twenty years.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet electric focus polishing her own Act Two pacing ahead of Monday's official Broadway marquee handoff.",
                    "whole_life_pressure": "Her mother and younger brother are flying in from Chicago for Tuesday night's above-the-title debut.",
                    "sensory_perceptions": {
                        "sight": "Fresh Broadway poster proof resting on Claire's stage-manager desk with her name printed equal size beside Rafael's.",
                        "hearing": "Friday night audience filing out of St. Mark's lobby buzzing warmly.",
                        "touch_and_kinesthetics": "Worn script spine smooth under her thumbs.",
                        "smell": "Stage rosin and winter wool.",
                        "taste": "Mint tea.",
                    },
                    "triggered_memories": ["Refusing comp tickets in Beat 65 because she wanted to earn Beat 1's white spike tape cleanly on her own terms."],
                    "emotions": {
                        "surface_emotion": "cool_grounded_command",
                        "hidden_underlying_emotion": "profound_pride_walking_onto_forty_fourth_street_as_nobody_s_placeholder",
                    },
                    "needs": ["Claim Monday's handoff cleanly opposite Rafael and Simone"],
                    "intentions": "Rest over the weekend and meet Julian, Simone, Martha, Rafael, and Claire onstage Monday at 3:30 PM.",
                    "internal_monologue": "Above the title beside Rafael, ninety-four-point-eight percent advance through March, and my mother sitting in Row Six Tuesday night. Never once copied a single breath of Simone's, and Simone respects me all the more for it.",
                    "offscreen_activity": "Inspects her newly printed above-the-title St. Mark marquee proof backstage in New York ahead of Monday's formal March 1 handoff.",
                },
            ],
        },
        "screenplay_beat": {"script": script119},
        "player_handoff": {
            "active_dilemma": "Robert Gallagher and Owen Pritchard confirmed Royal Court's bare-boards power against Finch's slick West End rival while Finch telegraphed an autumn literary-estate strike—and now Julian flies 48 hours back to New York for Simone's Montreal send-off and Naomi Delgado's official Broadway takeover.",
            "prompt": "Jump ahead to Monday afternoon, March 1, at 3:30 PM EST on St. Mark's stage in New York as Simone departs cleanly for Montreal, Naomi Delgado claims permanent above-the-title Broadway sovereignty opposite Rafael, and trg_standby_sovereignty_clause retires.",
        },
    }

    # =========================================================================
    # BEAT 120: Mon Mar 1, 2027 - 20:30:00Z (+2 days 21 hours 50 minutes)
    # St. Mark Repertory Stage, West 44th Street, NYC (3:30 PM EST).
    # NAOMI DELGADO'S EARNED BROADWAY SOVEREIGNTY!
    # Standing on Beat 1's worn white spike tape, Simone hands off cleanly for
    # her 6-week Montreal film shoot; Naomi steps permanently into above-the-
    # title billing opposite Rafael (94.8% March advance!) with Martha signing
    # Naomi's permanent co-lead/alternate Broadway contract!
    # EXPLICITLY RETIRES trg_standby_sovereignty_clause!
    # =========================================================================
    p120 = (
        "Nearly three days later on Monday afternoon, March 1, at 3:30 PM EST back under St. Mark's familiar warm "
        "house lights on West Forty-Fourth Street, stepping onto Beat One's worn white spike tape beside Simone, "
        "Naomi Delgado, Rafael, Martha Rosen, and Claire with forty-eight hours in New York before I fly back for "
        "Royal Court's Friday opening, I leave my hands in my coat pockets with zero Row Ten notes and salute Naomi's "
        "permanent Broadway command cleanly: "
        '"Ninety-four-point-eight percent advance bookings straight through March, Naomi, with your name printed full '
        "height beside Rafael's outside on Forty-Fourth Street and not one single note from me since December. You "
        "walked into this room three months ago refusing free balcony comps because you wanted your own diagonal "
        "porch rhythm rather than a carbon copy, and you beat a winter snowstorm and a lender Cure Notice without "
        "blinking. Martha, put Naomi's permanent principal contract on Claire's lectern right now so we retire the "
        "Standby Sovereignty Clause cleanly today, and Simone, go make your Montreal film knowing St. Mark belongs "
        'to two sovereign leads who do not need a director watching from Row Ten."'
    )
    script120 = "\n".join([
        "INT. ST. MARK REPERTORY, BROADWAY - MAIN STAGE - AFTERNOON",
        "",
        "3:30 PM EST. Warm work-lights glow over Beat One's scuffed white spike tape. Julian stands hands in coat pockets beside Simone, Naomi Delgado, Rafael, Martha Rosen, and Claire as a fresh marquee proof rests on the stage-management lectern.",
        "",
        "JULIAN",
        "Ninety-four-point-eight percent advance bookings straight through March, Naomi, with your name printed full height beside Rafael's outside on Forty-Fourth Street and not one single note from me since December. You walked into this room three months ago refusing free balcony comps because you wanted your own diagonal porch rhythm rather than a carbon copy, and you beat a winter snowstorm and a lender Cure Notice without blinking. Martha, put Naomi's permanent principal contract on Claire's lectern right now so we retire the Standby Sovereignty Clause cleanly today, and Simone, go make your Montreal film knowing St. Mark belongs to two sovereign leads who do not need a director watching from Row Ten.",
        "",
        "Martha Rosen slides a crisp Actors' Equity principal contract across Claire's wooden lectern with zero hesitation and a sharp, genuine grin.",
        "",
        "MARTHA",
        f"""Signed and countersigned with Greg Okafor this morning: permanent above-the-title principal through Simone's six-week Montreal shoot, transitioning straight into permanent co-lead alternate billing when Simone returns in late April. No recast hammer, no standby ceiling, and ninety-four-point-eight percent paid advance across March. Consider the Standby Sovereignty Clause fulfilled and closed forever. {sc("N", "rule_or_effect", "trg_standby_sovereignty_clause", 100, {"activation_status": "active -> expired", "intensity_level": "fulfilled_permanently_naomi_above_the_title_94_8pct_advance"}, "Martha executed Naomi Delgado's permanent above-the-title Broadway principal contract cleanly retiring trg_standby_sovereignty_clause", trigger_id="trg_standby_sovereignty_clause", targets=["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"])}""",
        "",
        "Naomi Delgado signs cleanly above Equity's seal, lifting her eyes straight to Rafael and Simone with unhurried Chicago steel.",
        "",
        "NAOMI",
        f"""My mother and brother land from O'Hare tomorrow afternoon, Martha, and they are seeing a Broadway lead who never imitated anybody's breath. Simone, kill it in Montreal snow; Rafael and I will keep the porch floorboards hot until you get back. {sc("M", "person_or_agent", "npc_naomi", 75, {"emotional": "radiant_unshakeable_command -> serene_earned_broadway_sovereignty", "social_relational": "signed_permanent_above_the_title_principal_contract_at_st_mark"}, "Naomi Delgado claimed permanent above-the-title Broadway sovereignty at St. Mark")}""",
        "",
        "Rafael taps two knuckles lightly against the painted wooden porch sill and salutes Naomi cleanly.",
        "",
        "RAFAEL",
        f"""Six weeks of frostier diagonals and zero wasted pauses. Bring warm socks to Quebec, Baptiste, and tell Hannah Doyle in London we expect a standing ovation Friday night, Kaczmarek. {sc("M", "person_or_agent", "npc_rafael", 25, {"emotional": "galvanized_unshakeable_solidarity -> easy_veteran_command"}, "Rafael celebrated Naomi's permanent Broadway co-lead transition cleanly")}""",
        "",
        "CLAIRE",
        "Standby Sovereignty retired on the prompt-book at three-thirty-six PM. House is clean, marquee swaps at six, and half-hour call stays sharp. Good luck in Montreal, Simone.",
        "",
        "Simone hugs Naomi briefly without theater tears, picks up her wool coat from Row Four, and looks squarely at Julian.",
        "",
        "SIMONE",
        "Our cab to Grove Street is waiting outside, Julian. One last quiet night off Forty-Fourth Street before dawn trains and Heathrow.",
    ])

    beat120 = {
        "turn_metadata": {
            "beat_id": 120,
            "scene_title": "Passing the Marquee Clean",
            "location_id": "st_mark_main_stage",
            "in_world_timestamp": "2027-03-01T20:30:00Z",
            "in_world_day_label": "Monday, Mar 1, 2027 | 3:30 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 days 21 hours 50 minutes",
            "calendar_check": "Advances monotonically +2d 21h 50m from Beat 119 (Friday Feb 26 22:40:00Z -> Monday Mar 1 20:30:00Z; 3:30 PM EST in New York).",
            "why_cut_here": "Pays off Naomi Delgado's entire Season 2 arc from Beat 65's refusal of free balcony comps to permanent above-the-title Broadway co-lead sovereignty opposite Rafael at 94.8% March advance, cleanly retiring trg_standby_sovereignty_clause while setting up Julian and Simone's intimate pre-departure evening at Grove Street.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian, Simone, and Martha want to hand St. Mark's Broadway marquee to Naomi Delgado permanently with zero hierarchy or recast threats.",
                    "what_if_they_fail": "If Naomi remained a temporary standby, St. Mark's open-charter ethos would ring hollow the moment Simone boarded for Montreal.",
                    "why_now": "Monday 3:30 PM EST right before St. Mark swaps the marquee at 6:00 PM and Simone leaves at dawn.",
                },
                "value_charge_flip": "standby_status: temporary_understudy_probation -> permanent_above_the_title_broadway_sovereignty",
                "active_opposition_and_clock": "Simone leaves for six weeks in Montreal tomorrow dawn; Julian flies back to London tomorrow evening for March 5 Press Opening Night.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Season 2's Broadway domestic test resolves at 94.8% advance with Naomi Delgado claiming permanent co-lead equality. SHOULD: Now Julian and Simone must face their own six-week continental separation honestly off theater property without hiding behind work.",
            "pressure_and_dilemma": "With both careers surging on separate continents, tonight at Grove Street is their only unguarded night together before Montreal snow and London's Press Night.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone leaves St. Mark cleanly beside Julian for one unguarded night at Grove Street.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Simone's negotiated six-week Montreal film leave launches seamlessly with zero coercive non-competes.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "expired_explicitly",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Fulfilled completely and explicitly retired as Naomi signs permanent above-the-title principal/co-lead alternate billing at 94.8% advance.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Four days remain until Winter Quarters Press Opening Night in Sloane Square.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Hannah and Callum run London final previews cleanly while Julian honors New York.",
                },
            ],
            "who_knows_what": {
                "npc_naomi": {
                    "knows": [
                        "She holds permanent above-the-title principal and co-lead alternate billing at St. Mark with 94.8% March advance",
                        "Her mother and brother arrive from Chicago tomorrow for her marquee debut",
                    ],
                    "falsely_believes": [
                        "Her biggest career leap of 2027 ends here on Forty-Fourth Street",
                    ],
                    "hides": [
                        "Quiet breathless awe signing an above-the-title Broadway principal contract she built strictly on her own craft",
                    ],
                    "must_not_know": [
                        "That Edinburgh International Festival & National Theatre will soon invite both Broadway and London companies into an August twin-bill repertory",
                    ],
                    "nested_tom": [
                        "Naomi believes Simone leaving freely without jealousy proved this company's culture is real",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "St. Mark is rock-solid in Naomi and Rafael's hands while she shoots six weeks in Montreal",
                        "Julian flies back to London tomorrow evening for Friday's Opening Night",
                    ],
                    "falsely_believes": [
                        "Tonight's goodbye at Grove Street will stay purely warm without forcing an overdue conversation about what happens after April",
                    ],
                    "hides": [
                        "Sharp quiet ache realizing six weeks apart across two booming careers will test their adult parity harder than any boardroom fight",
                    ],
                    "must_not_know": [
                        "That Julian is already planning to fly to Montreal for a weekend overlap once Winter Quarters settles in mid-March",
                    ],
                    "nested_tom": [
                        "Simone believes Julian flying 48 hours across the Atlantic purely for today's handoff proves he shows up in person when it counts",
                    ],
                },
            },
            "cause_and_effect": "Julian flies 48 hours from London to New York ahead of Simone's Montreal departure -> Because of that, Martha signs Naomi Delgado's permanent above-the-title principal contract on Beat 1's worn white spike tape -> Irreversible consequence: trg_standby_sovereignty_clause retires cleanly at 94.8% advance and Julian & Simone head to Grove Street for their final night before continental separation.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_naomi",
                    "obvious_cliche_reaction": "Weeps loudly hugging Julian and calling him her mentor.",
                    "original_chosen_reaction": "Signs cleanly with steady Chicago steel, mentions her mother and brother flying in from O'Hare, and promises Simone she and Rafael will keep the floorboards hot.",
                    "new_light_reframe": "Honors Naomi's fiercely independent dignity from Beat 65 straight through Finale.",
                    "voice_fingerprint_check": "Crisp, self-possessed Chicago stage grit ('never imitated anybody's breath').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Unexpected pang of quiet wonder standing on Beat 1's scuffed white tape with empty pockets and zero impulse to tweak a single mark.",
                    "whole_life_pressure": "Seven hours until late night at Grove Street; tomorrow night's flight to Heathrow for March 5 Press Opening Night.",
                    "sensory_perceptions": {
                        "sight": "Naomi Delgado's name printed full-height beside Rafael's on the fresh marquee sheet.",
                        "hearing": "Claire logging Standby Sovereignty retired cleanly on the prompt-book.",
                        "touch_and_kinesthetics": "Warm wool coat lining resting easy across his shoulders.",
                        "smell": "Old Broadway wood polish and winter street air.",
                        "taste": "Clean coffee.",
                    },
                    "triggered_memories": ["Season 1 Beat 1 clicking a brass lighter on this exact scuffed white tape—now watching two sovereign leads own the stage completely."],
                    "emotions": {
                        "surface_emotion": "serene_unarmored_pride",
                        "hidden_underlying_emotion": "deep_unhurried_pull_toward_simone_before_montreal_dawn",
                    },
                    "needs": ["Leave West Forty-Fourth Street cleanly behind and spend tonight wholly present with Simone on Grove Street"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Lightness lifting off her shoulders as Naomi signs cleanly without a flicker of rivalry.",
                    "whole_life_pressure": "Suitcase packed at Grove Street for tomorrow's 8:15 AM Montreal flight; script pages tabbed for Katrin Lindstrom's Day One shoot.",
                    "sensory_perceptions": {
                        "sight": "Julian waiting easy by the stage lip with his hands simply in his pockets.",
                        "hearing": "Rafael teasing her about warm socks for Quebec.",
                        "touch_and_kinesthetics": "Heavy dark wool coat settled firmly over her shoulders.",
                        "smell": "Stage rosin and late-winter West Forty-Fourth Street chill.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Season 1 Beat 64 handing Julian her spare brass Grove Street key on this exact stage."],
                    "emotions": {
                        "surface_emotion": "warm_poised_ease",
                        "hidden_underlying_emotion": "intense_unguarded_wanting_for_one_quiet_night_off_clock_before_dawn",
                    },
                    "needs": ["Get Julian straight back to Grove Street with both phones switched silent"],
                    "intentions": "Step through the stage door beside Julian into the waiting West Village cab.",
                    "internal_monologue": "Naomi owns that marquee completely, Rafael is grinning like a shark, and Julian flew five time zones just to stand here for forty-eight hours. Tonight belongs strictly to Grove Street.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp opening-week focus stepping onstage in London four days ahead of Press Opening Night.",
                    "whole_life_pressure": "Two final preview performances before Friday's March 5 critics' curtain.",
                    "sensory_perceptions": {
                        "sight": "Royal Court's stripped wooden stage glowing clean under house lamps at 8:30 PM London time.",
                        "hearing": "London preview crowd murmuring softly before blackout.",
                        "touch_and_kinesthetics": "Cool tin probate key resting solid inside her coat pocket.",
                        "smell": "Old Chelsea timber and cold evening rain.",
                        "taste": "Warm ginger tea.",
                    },
                    "triggered_memories": ["Hearing Callum nail the sideways-chair silence last week while Julian sat totally still in Row Four."],
                    "emotions": {
                        "surface_emotion": "razor_focused_command",
                        "hidden_underlying_emotion": "quiet_certainty_that_friday_night_is_theirs",
                    },
                    "needs": ["Hold Monday night's preview razor-sharp without Julian in the house"],
                    "intentions": "Step into the wings beside Callum and prove Royal Court breathes cleanly on its own.",
                    "internal_monologue": "Julian is in New York tonight for Simone and Naomi, and nobody in this London green room feels unsteady for a second. That says everything.",
                    "offscreen_activity": "Leads Monday evening's preview of Winter Quarters cleanly at Royal Court alongside Callum Reid with zero directorial supervision.",
                },
            ],
        },
        "screenplay_beat": {"script": script120},
        "player_handoff": {
            "active_dilemma": "Naomi Delgado signed her permanent above-the-title Broadway principal contract at 94.8% advance, retiring trg_standby_sovereignty_clause—and now Julian and Simone share one last unguarded West Village night on Grove Street before Montreal snow and London's March 5 Opening Curtain.",
            "prompt": "Jump ahead seven hours and forty minutes to Monday night, March 1, at 11:10 PM EST inside Simone's quiet Grove Street walk-up under trg_offstage_parity_vow for an earned, unmasked night before dawn.",
        },
    }

    return [(p117, beat117), (p118, beat118), (p119, beat119), (p120, beat120)]


def build_chunk_10_part_c() -> list[tuple[str, dict[str, Any]]]:
    """Beats 121-124: Grove Street Intimacy, Dawn Reckoning, Royal Court Opening Curtain Climax, Unsentimental Peace with Hannah."""

    # =========================================================================
    # BEAT 121: Tue Mar 2, 2027 - 04:10:00Z (+7 hours 40 minutes)
    # Simone's Grove Street Walk-Up, West Village (Mon Mar 1, 11:10 PM EST).
    # EARNED CONSENSUAL ADULT SENSUAL SEQUENCE #1 (50% non-graphic soft-erotic
    # literary prose / 50% crisp HBO fade-to-black under trg_offstage_parity_vow).
    # =========================================================================
    p121 = (
        "Seven hours and forty minutes later at 11:10 PM EST inside Simone's warm Grove Street walk-up with both of "
        "our phones switched silent on the kitchen table and her Montreal suitcase resting zipped beside the hallway "
        "coat rack, I set down my half-empty wineglass under the amber floor lamp, step straight into her quiet "
        "reach without a single piece of theater armor or clever framing, and answer the Offstage Parity Rule with "
        "the plain truth I have been carrying since Chelsea: "
        '"Both phones stay dead until six-forty-five, Simone, and zero talk about March fifth reviews or Montreal '
        "call sheets tonight. Here is the unguarded truth before dawn splits us across two countries for six weeks: "
        "I am proud of Naomi, I am ready for London, and I am still terrified of walking into an empty flat in "
        "Chelsea knowing you are snowed into Quebec for a month and a half. I spent ten years thinking distance kept "
        "me sharp, and all it ever kept me was half-alive. Come here, slow, and let me hold you without watching a "
        'single clock tonight."'
    )
    script121 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP, WEST VILLAGE - NIGHT",
        "",
        "11:10 PM EST. Soft amber light warms brick walls and a zipped Montreal suitcase by the hall door. Both phones lie silent face-down on the kitchen counter as Julian steps cleanly into Simone's reach.",
        "",
        "JULIAN",
        "Both phones stay dead until six-forty-five, Simone, and zero talk about March fifth reviews or Montreal call sheets tonight. Here is the unguarded truth before dawn splits us across two countries for six weeks: I am proud of Naomi, I am ready for London, and I am still terrified of walking into an empty flat in Chelsea knowing you are snowed into Quebec for a month and a half. I spent ten years thinking distance kept me sharp, and all it ever kept me was half-alive. Come here, slow, and let me hold you without watching a single clock tonight.",
        "",
        "Simone sets her mug quietly onto the oak shelf, stepping close until her palms rest warm and steady over his wool sweater right above his ribs.",
        "",
        "SIMONE",
        f"""Look at you, saying the actual quiet part out loud without a single director's metaphor. Good, because I did not want polite bravery tonight either. Six weeks in Quebec snow is a long stretch when the one person who finally meets me without a mask is sleeping five hours ahead in Chelsea. Stop talking for a minute, Julian. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "warm_poised_ease -> deeply_unguarded_sensual_closeness", "social_relational": "peak_unmasked_grove_street_intimacy_before_montreal_departure"}, "Julian's unvarnished emotional honesty deepened total adult parity on Grove Street")}""",
        "",
        "Her mouth rises smoothly to meet his in the soft amber glow, lips parting warm and unhurried beneath his kiss as Julian's hands slide gently along the curve of her waist to draw her fully against him.",
        "",
        "SIMONE",
        "Take your sweater off. Stay close where I can feel your skin warm against mine.",
        "",
        "His lips trace slowly along her jaw down to the soft hollow of her throat and smooth collarbone as her fingers thread gently through his hair, low breath mingling between them while his knit sweater slips quietly onto the armchair beside hers.",
        "",
        "SIMONE",
        f"""Right there. No stage lights, no Atlantic ocean between us until sunrise. Just stay right here with me. {sc("M", "person_or_agent", "pc_julian", 50, {"emotional": "serene_unarmored_pride -> deeply_grounded_intimate_trust"}, "Julian met Simone in total unhurried adult closeness under trg_offstage_parity_vow")}""",
        "",
        "Their foreheads rest together in warm silence for one slow beat as she takes his hand and draws him unhurriedly through the shadowed bedroom doorway, the latch clicking softly shut behind them.",
        "",
        "FADE TO BLACK.",
    ])

    beat121 = {
        "turn_metadata": {
            "beat_id": 121,
            "scene_title": "Grove Street Before Montreal",
            "location_id": "simone_apartment",
            "in_world_timestamp": "2027-03-02T04:10:00Z",
            "in_world_day_label": "Monday, Mar 1, 2027 | 11:10 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 40 minutes",
            "calendar_check": "Advances monotonically +7h 40m from Beat 120 (Monday Mar 1 20:30:00Z -> Tuesday Mar 2 04:10:00Z; 11:10 PM EST Monday in New York).",
            "why_cut_here": "Honors earned consensual adult sensual pacing (50% non-graphic soft-erotic literary prose paired with 50% crisp HBO fade-to-black) strictly under trg_offstage_parity_vow before cutting directly into Beat 122's unsentimental dawn aftermath reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath" if False else "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Simone want one wholly unmasked, clock-free night of equal adult closeness before six weeks across two continents.",
                    "what_if_they_fail": "Hiding behind brave professional polish would slowly widen the five-hour ocean between them into polite distance.",
                    "why_now": "11:10 PM EST, seven hours before Simone's Montreal departure and Julian's Heathrow return.",
                },
                "value_charge_flip": "intimacy: poised_pre_departure_armor -> unguarded_mutual_presence_before_separation",
                "active_opposition_and_clock": "Dawn departure clocks: Simone's 8:15 AM Montreal flight and Julian's Heathrow return for March 5 Press Opening Night.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Both careers are peaking on opposite sides of the Atlantic, threatening to pull them back into self-protective distance. SHOULD: Adult parity means speaking the fear of separation plainly and meeting without masks before the morning clocks resume.",
            "pressure_and_dilemma": "Opening completely right before six weeks apart makes dawn harder, yet staying armored would betray everything trg_offstage_parity_vow was built to protect.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Zero stage cues, zero clever evasion; both speak plain personal truth and meet in total consensual parity.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Both cities run cleanly tonight while Julian and Simone take one night off the clock.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "London previews run smoothly under Tessa and Gareth ahead of Friday opening.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Zero rehearsal intrusion from New York.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian admitted straight out that he is terrified of walking into an empty Chelsea flat for six weeks",
                        "Neither reached for a single career excuse or stage metaphor tonight",
                    ],
                    "falsely_believes": [
                        "Morning coffee will stay simple enough that she will not have to press him about April's continental collision",
                    ],
                    "hides": [
                        "Fierce quiet awareness that loving an ambitious equal means refusing to let post-April drift go unnamed tomorrow morning",
                    ],
                    "must_not_know": [
                        "That Julian is already checking mid-March flight schedules to Montreal after Winter Quarters opens",
                    ],
                    "nested_tom": [
                        "Simone believes Julian finally prefers real unguarded closeness to every illusion of control he ever chased",
                    ],
                },
            },
            "cause_and_effect": "Naomi claims St. Mark cleanly in Beat 120 -> Because of that, Julian and Simone return to Grove Street with zero stage crisis between them and meet in total unguarded parity -> Irreversible consequence: Deepened adult intimacy sharpens the honest morning reckoning over post-April life in Beat 122.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Delivers a sweeping melodramatic vow that love conquers all distance forever.",
                    "original_chosen_reaction": "Teases his blunt candor softly, names her own ache over Quebec snow without sentimentality, and meets him in grounded, tactile adult closeness.",
                    "new_light_reframe": "Keeps their intimacy fiercely grown-up, sensual, and unmistakably HBO.",
                    "voice_fingerprint_check": "Warm, incisive, grounded West Village cadence ('saying the actual quiet part out loud without a single director's metaphor').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Every last reflex of strategic armor dissolving completely in the quiet amber warmth of her apartment.",
                    "whole_life_pressure": "6:45 AM alarm sits silent on the counter; dawn suitcases wait for Montreal and Heathrow.",
                    "sensory_perceptions": {
                        "sight": "Soft amber lamp light warming Simone's dark hair and smooth collarbone.",
                        "hearing": "Low shared breath and distant West Village traffic below the third-floor window.",
                        "touch_and_kinesthetics": "Warmth of her hands resting solid against his ribs and soft lips beneath his.",
                        "smell": "Cedar soap, warm skin, faint red wine.",
                        "taste": "Dry Merlot and warmth.",
                    },
                    "triggered_memories": ["Season 1 Beat 13 when Simone first drew the Offstage Parity Rule across this same floor—realizing tonight how cleanly it saved him."],
                    "emotions": {
                        "surface_emotion": "unguarded_quiet_tenderness",
                        "hidden_underlying_emotion": "deep_settled_certainty_that_he_will_never_trade_this_parity_for_control_again",
                    },
                    "needs": ["Stay fully present with Simone until sunrise"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Complete trust letting her lower every shield while keeping her sharp adult intelligence intact.",
                    "whole_life_pressure": "Cab to LaGuardia booked for 7:15 AM tomorrow morning for Montreal snow shoot.",
                    "sensory_perceptions": {
                        "sight": "Julian's steady eyes holding hers completely unmasked in low lamp light.",
                        "hearing": "His quiet confession breaking the silence without a single polished flourish.",
                        "touch_and_kinesthetics": "Warmth of his palms along her waist and lips tracing her neck.",
                        "smell": "Clean wool, cedar, faint winter cold from the street.",
                        "taste": "Red wine and warm breath.",
                    },
                    "triggered_memories": ["Chelsea January 14 turning phones face-down before Lindholm's dawn freeze hit."],
                    "emotions": {
                        "surface_emotion": "deep_unhurried_warmth",
                        "hidden_underlying_emotion": "fierce_adult_clarity_knowing_tomorrow_morning_they_must_name_april_honestly",
                    },
                    "needs": ["Hold tonight wholly off the clock before sunrise brings two airports"],
                    "intentions": "Draw Julian gently into the bedroom and shut the door on five time zones until dawn.",
                    "internal_monologue": "No brass lighter, no clever framing, just a man telling me straight he hates walking into an empty flat without me. Tonight we take every quiet hour before sunrise.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Restless opening-week anticipation reviewing his final March 5 Winter Quarters proof pages at 4:10 AM London time.",
                    "whole_life_pressure": "Three days until Press Opening Night at Royal Court.",
                    "sensory_perceptions": {
                        "sight": "Clean final script proof sitting beside his cold Chelsea kettle.",
                        "hearing": "Early London milk float humming softly past Sloane Street.",
                        "touch_and_kinesthetics": "Wool blanket draped over his shoulders.",
                        "smell": "Paper ink and cold tea.",
                        "taste": "Dry toast.",
                    },
                    "triggered_memories": ["Leaving two yellow opening pages on St. Mark's Row Four armrest in Season 1 Beat 64."],
                    "emotions": {
                        "surface_emotion": "quiet_sleepless_focus",
                        "hidden_underlying_emotion": "fierce_gratitude_knowing_his_play_opens_on_its_own_feet_friday",
                    },
                    "needs": ["Get four hours of sleep before Tuesday final notes with Hannah and Callum"],
                    "intentions": "Close his script proof cleanly and wait for Julian's Heathrow arrival Wednesday morning.",
                    "internal_monologue": "Three nights until London critics walk into Sloane Square and see raw timber beat velvet. Rest well in New York, Julian; we have the house steady.",
                    "offscreen_activity": "Finishes proofing final Winter Quarters opening-night pages in London ahead of Julian's Wednesday return.",
                },
            ],
        },
        "screenplay_beat": {"script": script121},
        "player_handoff": {
            "active_dilemma": "Julian and Simone shared an unmasked, clock-free West Village night—and now crisp HBO morning light cuts straight into dawn aftermath with two packed suitcases waiting by the door.",
            "prompt": "Fade in seven hours and forty minutes later at Tuesday dawn, March 2, at 6:50 AM EST inside Simone's Grove Street kitchen for the unvarnished aftermath reckoning over what happens after April across two continents.",
        },
    }

    # =========================================================================
    # BEAT 122: Tue Mar 2, 2027 - 11:50:00Z (+7 hours 40 minutes)
    # Simone's Grove Street Kitchen, NYC (Tue Mar 2, 6:50 AM EST).
    # FADE IN — HBO DAWN AFTERMATH RECKONING & FRICTION BEAT!
    # Two suitcases by the door; Simone sets the spare brass Grove Street key
    # beside the espresso pot and refuses polite silence over April's looming
    # continental collision: she will NOT shrink into a long-distance footnote
    # if London keeps pulling him across the ocean, nor ask him to shrink for
    # her! Julian answers straight without smooth deflection.
    # =========================================================================
    p122 = (
        "Cutting seven hours and forty minutes past the fade-to-black straight into pale Tuesday dawn at 6:50 AM EST "
        "in Simone's Grove Street kitchen, with her Montreal suitcase and my Heathrow duffel standing side by side "
        "near the front latch and espresso hissing softly on the stove, when Simone slides her spare brass house key "
        "half an inch beside my coffee mug and confronts the exact post-April fault line between our two careers "
        "without letting last night's closeness blur a single hard edge, I set my cup down calmly and answer her "
        "with zero charming dodge: "
        '"Leave that key right where it is, Simone, and do not soften a single word of what you are asking. If '
        "Winter Quarters hits Friday night, London will keep pulling at my coat all spring while St. Mark and your "
        "Montreal film pull you across two cities, and I will not lie to you with glossy vows that distance is easy. "
        "Here is what I actually put on this counter: I am not asking you to sit in a West Village walk-up waiting "
        "for my flight schedule, and I am not letting London turn you into a polite Sunday phone call. The second "
        "Royal Court settles past Opening Week, I am flying straight to Montreal on March twelfth on my own dime so "
        'we build April face to face instead of across five time zones. Hold me to that date."'
    )
    script122 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - KITCHEN - DAWN",
        "",
        "FADE IN.",
        "",
        "6:50 AM EST. Pale March light hits two packed suitcases by the hall door. Espresso hisses on the burner. Simone slides the spare brass Grove Street key beside Julian's mug, meeting his eyes cleanly with zero morning softness.",
        "",
        "SIMONE",
        f"""Before my cab honks at seven-fifteen, Julian, we are not pretending last night solved April. Last night was real, and I am not taking one second of it back. Yet hear me straight: I am shooting six weeks in Montreal, Naomi holds Forty-Fourth Street until late April, and if Friday night at Royal Court explodes the way Robert Gallagher thinks it will, London offers are going to stack up on your desk by Monday morning. I will not shrink into an easy West Village stopover whenever your flights line up, and I will not ask you to cut your own career down to fit mine. So tell me plain right now: what are we actually doing after April? {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "deeply_unguarded_sensual_closeness -> razor_candid_morning_reckoning"}, "Simone pressed Julian directly at dawn over post-April continental friction without romantic deflection")}""",
        "",
        "Julian sets his stoneware mug flat beside the brass house key, keeping his eyes dead steady on hers.",
        "",
        "JULIAN",
        "Leave that key right where it is, Simone, and do not soften a single word of what you are asking. If Winter Quarters hits Friday night, London will keep pulling at my coat all spring while St. Mark and your Montreal film pull you across two cities, and I will not lie to you with glossy vows that distance is easy. Here is what I actually put on this counter: I am not asking you to sit in a West Village walk-up waiting for my flight schedule, and I am not letting London turn you into a polite Sunday phone call. The second Royal Court settles past Opening Week, I am flying straight to Montreal on March twelfth on my own dime so we build April face to face instead of across five time zones. Hold me to that date.",
        "",
        "A yellow cab horn taps once three floors below on Grove Street. Simone studies him for two silent seconds, then picks up the brass house key and drops it cleanly back into Julian's coat pocket.",
        "",
        "SIMONE",
        f"""March twelfth, Friday night in Montreal, on your own dime, with zero rehearsed excuses if London boards try to double-book you. You show up in Quebec snow and we figure out spring like two grown adults who refuse to own each other. Now go open Daniel's play on raw wooden boards and make Alistair Finch regret every silk curtain in Mayfair. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "razor_candid_morning_reckoning -> grounded_fierce_partnership", "knowledge_gained": "Locked Julian to a concrete March 12 Montreal overlap to negotiate post-April life face to face"}, "Simone accepted Julian's concrete March 12 commitment and returned the Grove Street key cleanly")}""",
        "",
        "She pulls her heavy wool coat on, kisses his mouth once hard and unhurried at the threshold, and steps out onto the wooden stairwell with her rolling suitcase.",
        "",
        "SIMONE",
        "Text me from the back rail Friday night the second Hannah drops that tin key. March twelfth, Julian.",
    ])

    beat122 = {
        "turn_metadata": {
            "beat_id": 122,
            "scene_title": "Morning Light and Two Suitcases",
            "location_id": "simone_apartment",
            "in_world_timestamp": "2027-03-02T11:50:00Z",
            "in_world_day_label": "Tuesday, Mar 2, 2027 | 6:50 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 40 minutes",
            "calendar_check": "Advances monotonically +7h 40m from Beat 121 (Tuesday Mar 2 04:10:00Z -> 11:50:00Z; 6:50 AM EST Tuesday in New York).",
            "why_cut_here": "Executes the textbook HBO fade-to-black aftermath reckoning: cuts directly from unmasked night into sharp morning daylight where Simone refuses cozy illusions and pins Julian down on post-April transatlantic parity, locking in Beat 127's concrete March 12 Montreal rendezvous.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Simone demands an honest concrete answer on how two surging careers survive past April without turning her into a stopover; Julian offers a verifiable March 12 Montreal commitment instead of smooth rhetoric.",
                    "what_if_they_fail": "Unspoken career resentment turns genuine adult parity into polite long-distance erosion.",
                    "why_now": "Twenty-five minutes before Simone's LaGuardia cab arrives and hours before Julian flies back to London for Press Night.",
                },
                "value_charge_flip": "relational_clarity: warm_morning_afterglow -> sharpened_adult_compact_with_march_12_deadline",
                "active_opposition_and_clock": "Cab waiting at 7:15 AM; six-week Montreal shoot; March 5 Royal Court Opening Night; March 12 Montreal overlap test.",
                "someone_behaves_badly": "Simone refuses to let romantic morning warmth smooth over hard career math, sliding the Grove Street spare key back across the counter and challenging Julian bluntly not to turn her into a convenient West Village stopover.",
            },
            "core_problem": "IS: Loving an equal while both careers expand across two continents creates real structural friction that intimacy alone cannot erase. SHOULD: Honest parity means confronting that friction in daylight and putting real calendar commitments on the counter.",
            "pressure_and_dilemma": "Julian is personally stretched thin financially until May recoupment, yet committing to fly to Montreal March 12 on his own dime proves he prioritizes Simone's equality over effortless convenience.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Passes its toughest adult test at dawn: Simone asks the hard question bluntly, Julian answers without a single smooth dodge, and the Grove Street key stays in his pocket.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Simone departs for Montreal cleanly while Julian heads back for Royal Court Opening Night.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Three days remain until March 5 Press Opening Night.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Final London preview week converges on Friday night's opening curtain.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian committed cleanly to fly to Montreal Friday night March 12 on his own dime after Winter Quarters settles",
                        "She keeps her spare Grove Street key in his pocket on honest, unsentimental adult terms",
                    ],
                    "falsely_believes": [
                        "March 12 in Montreal will simply be about their spring schedule between New York and London",
                    ],
                    "hides": [
                        "Deep fierce respect realizing he never flinched or got defensive when she slid the key onto the counter",
                    ],
                    "must_not_know": [
                        "That Edinburgh International Festival & National Theatre will drop an August twin-bill repertory invitation straight onto their Montreal table on March 12",
                    ],
                    "nested_tom": [
                        "Simone believes Julian will stand totally hands-off at Royal Court's back rail Friday night and crush London on honest craft",
                    ],
                },
            },
            "cause_and_effect": "Beat 121's unmasked night deepens their bond -> Because of that, Simone confronts April's continental fault line candidly at dawn without sentimental evasion, securing Julian's concrete March 12 Montreal commitment -> Irreversible consequence: Both depart for separate countries with trg_offstage_parity_vow sharper than ever as Julian returns to Sloane Square for Opening Night.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Wipes a tear and quietly accepts whatever schedule Julian offers.",
                    "original_chosen_reaction": "Slides the Grove Street spare key directly beside his coffee cup at 6:50 AM and refuses to let last night's closeness obscure April's real career tension.",
                    "new_light_reframe": "Makes their adult relationship genuinely electric, mutual, and immune to passive sentimentality.",
                    "voice_fingerprint_check": "Crisp, unsentimental West Village steel ('we are not pretending last night solved April').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Instant surge of deep respect watching her slide the brass key beside his cup instead of swallowing her concern.",
                    "whole_life_pressure": "Evening flight JFK-LHR tonight; March 12 flight to Montreal will squeeze his lean spring cash even tighter.",
                    "sensory_perceptions": {
                        "sight": "Pale March light catching the brass house key beside his espresso mug and her rolling suitcase.",
                        "hearing": "Yellow cab horn tapping softly three floors down on Grove Street.",
                        "touch_and_kinesthetics": "Warmth of her quick hard kiss at the door and cool brass key dropping back into his wool pocket.",
                        "smell": "Fresh stove-top espresso and crisp winter air from the stairwell.",
                        "taste": "Rich dark espresso.",
                    },
                    "triggered_memories": ["Season 1 Beat 64 receiving this exact key on St. Mark's stage—realizing adult parity is never won once, it is earned every morning."],
                    "emotions": {
                        "surface_emotion": "steady_lucid_resolve",
                        "hidden_underlying_emotion": "fierce_gratitude_loving_a_woman_who_refuses_to_let_him_coast",
                    },
                    "needs": ["Fly back to London tonight and stand hands-off at Royal Court's back rail for March 5 Press Opening Night"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp relief hearing Julian answer her directly with a concrete date instead of pretty metaphors.",
                    "whole_life_pressure": "Cab waiting outside; security line at LaGuardia plus Katrin Lindstrom's 2 PM Montreal costume fitting.",
                    "sensory_perceptions": {
                        "sight": "Julian setting his mug cleanly down without flinching when she slid the key out.",
                        "hearing": "Her rolling suitcase wheels clattering briskly down Grove Street stairs.",
                        "touch_and_kinesthetics": "Heavy wool coat collar warm against her chin.",
                        "smell": "Stove-top espresso and crisp March street chill.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Season 1 Beat 36 locking her boundary when he slipped—marveling at how effortlessly he met her honesty today."],
                    "emotions": {
                        "surface_emotion": "sharp_grounded_poise",
                        "hidden_underlying_emotion": "deep_warm_conviction_heading_into_montreal_with_march_twelfth_locked",
                    },
                    "needs": ["Catch her flight to Montreal cleanly and wait for Julian's Friday Opening Night text"],
                    "intentions": "Ride to LaGuardia completely focused on Katrin Lindstrom's Day One shoot.",
                    "internal_monologue": "He did not blink, did not flatter, and put March twelfth straight on the counter on his own dime. Go burn Sloane Square down on Friday night, Julian.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "High-gloss opening-night nerves hiding beneath sleek West End champagne polish as The Harbour Lease opens tonight at Duke of York's.",
                    "whole_life_pressure": "March 2 Press Gala curtain rises at 7:00 PM GMT in St. Martin's Lane.",
                    "sensory_perceptions": {
                        "sight": "Photographers lining Duke of York's red carpet in crisp early-March chill.",
                        "hearing": "Champagne flutes clinking inside the dress circle bar.",
                        "touch_and_kinesthetics": "Freshly pressed dinner-jacket cuff smooth on his wrist.",
                        "smell": "Cold rain and expensive cologne.",
                        "taste": "Dry vintage champagne.",
                    },
                    "triggered_memories": ["Owen Pritchard's guarded poker face leaving previews last week."],
                    "emotions": {
                        "surface_emotion": "suave_west_end_command",
                        "hidden_underlying_emotion": "cold_unease_knowing_three_star_polite_reviews_will_not_survive_a_sloane_square_thunderbolt",
                    },
                    "needs": ["Secure strong opening-night press before Royal Court opens Friday"],
                    "intentions": "Host tonight's March 2 gala smoothly and finalize the Hargrave literary estate option.",
                    "internal_monologue": "Tonight is ours, sleek and sold solid. Let us see whether Chelsea's bare wooden boards actually live up to Robert Gallagher's whisper on Friday.",
                    "offscreen_activity": "Opens The Harbour Lease at the Duke of York's March 2 Press Gala to glossy applause and polite three-star commercial notices while locking his autumn Hargrave estate option.",
                },
            ],
        },
        "screenplay_beat": {"script": script122},
        "player_handoff": {
            "active_dilemma": "Simone departed cleanly for Montreal with March 12 locked on honest adult terms, Alistair Finch just opened The Harbour Lease to polite glossy West End press, and now Friday night arrives in Sloane Square for Winter Quarters' Press Opening Curtain.",
            "prompt": "Jump ahead three days and ten hours to Friday night, March 5, at 9:45 PM GMT at the back rail of Royal Court's packed downstairs auditorium as Hannah Doyle and Callum Reid hit Act Two's bare-boards climax on Press Opening Night—retiring trg_winter_quarters_no_ghosts_protocol and trg_royal_court_open_minutes.",
        },
    }

    # =========================================================================
    # BEAT 123: Fri Mar 5, 2027 - 21:45:00Z (+3 days 9 hours 55 minutes)
    # Royal Court Downstairs Auditorium & Stage, London (9:45 PM GMT).
    # SEASON 2 ONSTAGE CLIMAX: OPENING CURTAIN OF WINTER QUARTERS!
    # Julian stands completely hands-off at the back sound rail (echoing
    # Season 1 Beat 56 at St. Mark). On stripped wooden boards under harsh
    # house work-lamps, Callum pivots his chair into half-shadow and Hannah
    # holds four devastating seconds of sovereign silence over the tin key
    # before Robert Gallagher, Owen Pritchard, Nadia Osei, Sir Malcolm,
    # Tessa, Daniel, and Gareth. Thunderous sustained ovation!
    # EXPLICITLY RETIRES trg_winter_quarters_no_ghosts_protocol AND
    # trg_royal_court_open_minutes!
    # =========================================================================
    p123 = (
        "Three days and ten hours later on Friday night, March 5, at 9:45 PM GMT at the shadowed back sound rail of "
        "Royal Court's packed downstairs house, with zero director's intercom near my coat and Simone's blank "
        "stitched notebook resting closed inside my pocket, I watch completely hands-off as Callum Reid swings his "
        "plain wooden chair sideways into half-shadow under Tessa's harsh overhead work-lamp and Hannah Doyle sets "
        "the tin probate key onto raw timber across four breathless seconds of sovereign Chelsea silence in front of "
        "Robert Gallagher, Owen Pritchard, Nadia Osei, Sir Malcolm Aldridge, Tessa Byrne, Daniel, and Gareth Price. "
        "When the final blackout snaps and four hundred Londoners erupt onto their feet while Gareth closes the "
        "rehearsal ledger cleanly, I step down the side aisle toward Tessa, Daniel, and Gareth once the curtain "
        "calls settle and honor the company's triumph without claiming a single bow: "
        '"Four full seconds of dead silence on bare wooden boards, Daniel, and not one whisper from the back rail. '
        "Look at Row Four: Robert Gallagher is standing, Owen Pritchard stopped taking notes ten minutes ago, Nadia "
        "Osei is grinning straight across the aisle, and even Sir Malcolm's two dissenting Finance trustees are "
        "clapping on their feet. Gareth, stamp tonight's final entry closed so we formally retire both the No-Ghosts "
        "Covenant and the Sloane Square Open-Minutes transfer trigger into permanent house bylaws. Daniel, go take "
        'your author\'s bow beside Hannah and Callum; I am waiting right here on the side aisle."'
    )
    script123 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS AUDITORIUM - NIGHT",
        "",
        "9:45 PM GMT. Packed four-hundred-seat house dead silent. Under one harsh work-lamp on raw timber, Callum sits sideways in half-shadow as Hannah lays the tin key gently down for four breathless seconds before the final line. Blackout. Four hundred Londoners erupt standing as Julian walks down the side aisle to Daniel, Tessa, Gareth, and Sir Malcolm.",
        "",
        "JULIAN",
        "Four full seconds of dead silence on bare wooden boards, Daniel, and not one whisper from the back rail. Look at Row Four: Robert Gallagher is standing, Owen Pritchard stopped taking notes ten minutes ago, Nadia Osei is grinning straight across the aisle, and even Sir Malcolm's two dissenting Finance trustees are clapping on their feet. Gareth, stamp tonight's final entry closed so we formally retire both the No-Ghosts Covenant and the Sloane Square Open-Minutes transfer trigger into permanent house bylaws. Daniel, go take your author's bow beside Hannah and Callum; I am waiting right here on the side aisle.",
        "",
        "Gareth Price stamps the final open page of Royal Court's rehearsal binder firmly beneath the house exit light with deep, unsentimental union pride.",
        "",
        "GARETH",
        f"""Opening Night logged and closed at nine-forty-eight PM: zero biographical extraction, zero closed-door notes, and every actor discovery credited openly in ink. The Winter Quarters No-Ghosts Covenant and the Sloane Square Open-Minutes transfer charter are fulfilled in full and embedded permanently into Royal Court governance. {sc("N", "rule_or_effect", "trg_winter_quarters_no_ghosts_protocol", 100, {"activation_status": "active -> expired", "intensity_level": "fulfilled_permanently_opening_night_sovereign_triumph_zero_ghosts"}, "Winter Quarters opened to a standing ovation with zero biographical extraction or closed-door violations, retiring trg_winter_quarters_no_ghosts_protocol", trigger_id="trg_winter_quarters_no_ghosts_protocol", targets=["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"])} {sc("N", "rule_or_effect", "trg_royal_court_open_minutes", 100, {"activation_status": "active -> expired", "intensity_level": "fulfilled_and_embedded_into_permanent_royal_court_bylaws"}, "Royal Court Spring 2027 transfer succeeded under open minutes now permanently written into house bylaws, retiring trg_royal_court_open_minutes", trigger_id="trg_royal_court_open_minutes", targets=["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"])}""",
        "",
        "Daniel steps briskly toward the stage stairs, clapping Julian's shoulder once with fierce, quiet joy.",
        "",
        "DANIEL",
        f"""Sixteen weeks ago I wanted to punch you in Row Four, Julian. Tonight four hundred Chelsea strangers forgot to breathe on raw timber. Wait right here. {sc("M", "person_or_agent", "npc_daniel", 75, {"emotional": "galvanized_all_in_authorship -> incandescent_earned_triumph"}, "Daniel witnessed Winter Quarters take London on bare wooden boards with zero compromises")}""",
        "",
        "Nadia Osei leans past Robert Gallagher from Row Four, holding her notebook aloft over the applause.",
        "",
        "NADIA",
        "Wait until New York reads this tomorrow morning, Julian! And look two rows behind Robert: the National Theatre's repertoire producer has not stopped whispering to Tessa since Act One!",
        "",
        "Tessa laughs once in the aisle glow as Sir Malcolm Aldridge extends one dry, firm City handshake to Julian.",
        "",
        "SIR MALCOLM",
        f"""Those two finance trustees just whispered that they owe you an apology, Julian, and I told them not to bother; the box office tomorrow morning will speak louder. Well done. {sc("M", "person_or_agent", "npc_sir_malcolm", 50, {"emotional": "austere_vindicated_stewardship -> profound_unsentimental_respect"}, "Sir Malcolm acknowledged Julian's Opening Night triumph cleanly after witnessing the sustained ovation")}""",
        "",
        "TESSA",
        "Give the press twenty minutes in the bar, Julian, then come back onstage. Hannah asked for five quiet minutes on the boards once the house clears.",
    ])

    beat123 = {
        "turn_metadata": {
            "beat_id": 123,
            "scene_title": "Opening Curtain at Sloane Square",
            "location_id": "royal_court_downstairs",
            "in_world_timestamp": "2027-03-05T21:45:00Z",
            "in_world_day_label": "Friday, Mar 5, 2027 | 9:45 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "3 days 9 hours 55 minutes",
            "calendar_check": "Advances monotonically +3d 9h 55m from Beat 122 (Tuesday Mar 2 11:50:00Z -> Friday Mar 5 21:45:00Z; 9:45 PM GMT in London).",
            "why_cut_here": "Delivers Season 2's unforgettable onstage theatrical climax mirroring Season 1 Beat 56: Julian stands totally hands-off at the back sound rail as Hannah and Callum's bare-boards sideways-chair silence detonates London before Gallagher, Owen, Nadia, Sir Malcolm, and National Theatre scouts—cleanly retiring both trg_winter_quarters_no_ghosts_protocol and trg_royal_court_open_minutes while setting up Hannah's private empty-stage reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The entire Royal Court company wants bare-boards sovereign craft to conquer London without a single Svengali shortcut; London critics and trustees demand living proof.",
                    "what_if_they_fail": "Anything less than electric living fire leaves Royal Court stranded beneath an 88% March solvency floor and Julian financially ruined.",
                    "why_now": "9:45 PM GMT Press Opening Curtain of Winter Quarters at Royal Court.",
                },
                "value_charge_flip": "season_2_proof: foreign_stage_trial -> undeniable_sovereign_london_triumph",
                "active_opposition_and_clock": "Tomorrow morning's print reviews and real post-Opening financial ledger await; Hannah requests five quiet minutes onstage after press drinks clear.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Julian proved across an ocean under open Equity UK minutes that genuine creative flow and shared ensemble authority outlast fear and silk spectacle. SHOULD: Even on Opening Night, Julian stays off the bow spotlight and prepares to face Hannah Doyle without cheap absolution.",
            "pressure_and_dilemma": "National Theatre scouts are already circling in Row Six, yet morning's financial reality and Hannah's final unsentimental verdict still wait.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian prepares to text Simone in Montreal the instant he leaves the aisle, honoring her Beat 122 parting line.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Royal Court's actor-ratified Spring 2027 opening achieves full theatrical vindication.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "expired_explicitly",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Fulfilled completely on Opening Night and embedded permanently into Royal Court house governance.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "expired_explicitly",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Retired cleanly by Gareth Price at 9:48 PM with zero biographical mining, zero closed-door notes, and sovereign actor authorship verified onstage.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": [
                        "Four hundred Londoners stood roaring over a staging breakthrough she and Callum invented completely free of directorial coercion",
                        "Julian stayed at the back rail and refused to step onto the curtain-call spotlight",
                    ],
                    "falsely_believes": [
                        "Julian might expect warm sentimental forgiveness for 2023 Donmar when they meet onstage at 11:20 PM",
                    ],
                    "hides": [
                        "Profound, quiet artistic liberation realizing 2023 no longer owns a single corner of her craft",
                    ],
                    "must_not_know": [
                        "That National Theatre's repertoire producer just whispered to Tessa about an August Edinburgh twin-bill",
                    ],
                    "nested_tom": [
                        "Hannah believes Julian earned peer respect the hardest possible way and deserves an honest, unsentimental closing word",
                    ],
                },
                "npc_nadia": {
                    "knows": [
                        "Winter Quarters just delivered one of London's sharpest bare-stage openings in a decade",
                        "The National Theatre's repertoire producer sat two rows behind Robert Gallagher whispering intensely to Tessa",
                    ],
                    "falsely_believes": [
                        "Julian's financial gamble is already completely paid back by tonight's sellout buzz",
                    ],
                    "hides": [
                        "Thrilled journalistic vindication seeing her November NYT story arc pay off across two oceans",
                    ],
                    "must_not_know": [
                        "That Julian's £35,000 personal savings stays locked until May recoupment",
                    ],
                    "nested_tom": [
                        "Nadia believes Robert Gallagher and Owen Pritchard are both writing five-star notices tonight",
                    ],
                },
            },
            "cause_and_effect": "Ten weeks of open-minutes discipline and Callum & Hannah's bare-boards sideways-chair discovery culminate on March 5 Press Opening Night -> Because of that, Winter Quarters detonates Royal Court into a standing ovation before London & New York press and National Theatre scouts -> Irreversible consequence: Both London rehearsal triggers retire into permanent house bylaws as Hannah waits for Julian on the empty stage.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_sir_malcolm",
                    "obvious_cliche_reaction": "Embraces Julian emotionally and apologizes profusely for doubting him.",
                    "original_chosen_reaction": "Offers one dry, firm City handshake and notes bluntly that he told the two dissenting trustees not to bother apologizing because tomorrow's box office speaks louder.",
                    "new_light_reframe": "Preserves Sir Malcolm's unmistakable stiff-upper-lip British realism right through victory.",
                    "voice_fingerprint_check": "Crisp retired-solicitor economy ('told them not to bother; the box office tomorrow morning will speak louder').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Pure, weightless stillness watching Daniel climb onto the stage to bow beside Hannah and Callum while his own feet stay content in the aisle.",
                    "whole_life_pressure": "Must text Simone in Montreal immediately as promised, then meet Hannah alone onstage at 11:20 PM.",
                    "sensory_perceptions": {
                        "sight": "Four hundred standing silhouettes glowing beneath Royal Court's warm auditorium sconces.",
                        "hearing": "Thunderous Chelsea applause echoing off raw timber boards.",
                        "touch_and_kinesthetics": "Daniel's solid grip clapping his wool shoulder and Sir Malcolm's dry handshake.",
                        "smell": "Warm house lamps, wool coats, faint champagne drifting from the lobby bar.",
                        "taste": "Clean evening air.",
                    },
                    "triggered_memories": ["Season 1 Beat 56 standing hands-off at St. Mark's back rail—now feeling the exact same living stillness on a foreign stage."],
                    "emotions": {
                        "surface_emotion": "serene_unarmored_satisfaction",
                        "hidden_underlying_emotion": "deep_quiet_readiness_to_hear_hannah_doyle_on_the_empty_stage_at_eleven_twenty",
                    },
                    "needs": ["Text Simone in Montreal and meet Hannah Doyle cleanly on Royal Court's empty stage"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Overwhelming validation watching his stripped-down inheritance play roar without mahogany or melodrama.",
                    "whole_life_pressure": "Forty thousand pounds still subordinated until May—tonight just made recoupment look real.",
                    "sensory_perceptions": {
                        "sight": "Hannah and Callum gesturing him cheerfully up the wooden steps into the applause.",
                        "hearing": "Four hundred voices rising cleanly as he steps onto the bare apron.",
                        "touch_and_kinesthetics": "Warm wool of Julian's shoulder beneath his hand before climbing.",
                        "smell": "Sawdust and warm stage bulbs.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Season 1 Beat 1 swearing Julian was ruining his text for ego—laughing at how far they walked together."],
                    "emotions": {
                        "surface_emotion": "fierce_grinning_joy",
                        "hidden_underlying_emotion": "profound_artistic_brotherhood_with_julian_and_the_cast",
                    },
                    "needs": ["Take his bow beside Hannah and Callum and toast the company in the bar"],
                    "intentions": "Step up onto the raw timber apron and share the ovation openly.",
                    "internal_monologue": "Four seconds of dead silence in Chelsea on raw boards, and Julian stayed in the aisle so the actors and writer took the light. Best night of my writing life.",
                },
                {
                    "character_id": "npc_gareth",
                    "entity_type": "human",
                    "unconscious_effects": "Deep union satisfaction watching an open-minutes ledger outlive every cynic in Mayfair.",
                    "whole_life_pressure": "Must send Greg Okafor the final stamped Opening Night closure scan before midnight.",
                    "sensory_perceptions": {
                        "sight": "Crisp blue union stamp drying cleanly across the closing page of the Winter Quarters binder.",
                        "hearing": "Sustained London cheering pouring down the stalls.",
                        "touch_and_kinesthetics": "Heavy leather ledger closing solid between his palms.",
                        "smell": "Stamp ink and warm auditorium air.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Walking into Sloane Square in Beat 86 prepared to police a famous Broadway bully—leaving tonight with a blueprint for British theater."],
                    "emotions": {
                        "surface_emotion": "composed_union_pride",
                        "hidden_underlying_emotion": "quiet_anticipation_knowing_martha_and_tessa_will_call_him_monday_about_making_this_permanent",
                    },
                    "needs": ["Lock the stamped ledger in Tessa's office and witness the stage clear"],
                    "intentions": "Wait respectfully at the wing door while Hannah and Julian speak at 11:20 PM.",
                    "internal_monologue": "No-Ghosts retired clean, Open Minutes written into Royal Court bylaws permanently, and not a single actor compromised. Greg Okafor is going to frame this scan.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Warm electric joy reading Julian's crisp 9:50 PM GMT text inside her heated Montreal trailer between late-afternoon snow setups.",
                    "whole_life_pressure": "Katrin Lindstrom calls her back to snowy exterior camera marks in twelve minutes.",
                    "sensory_perceptions": {
                        "sight": "Julian's message glowing clean: 'Four seconds dead silent on bare timber. Back rail hands-off. Gallery standing.'",
                        "hearing": "Quebec crew calling five minutes to rolling outside her trailer door.",
                        "touch_and_kinesthetics": "Thick parka sleeves warming her chilled wrists.",
                        "smell": "Pine smoke and hot thermos coffee.",
                        "taste": "Sweet maple coffee.",
                    },
                    "triggered_memories": ["Standing on St. Mark's stage in November hearing seven seconds of stunned blackout silence."],
                    "emotions": {
                        "surface_emotion": "radiant_quiet_pride",
                        "hidden_underlying_emotion": "fierce_anticipation_counting_seven_days_until_julian_lands_in_montreal_march_twelfth",
                    },
                    "needs": ["Send one crisp celebratory reply and step back onto Katrin's camera mark"],
                    "intentions": "Text Julian 'Seven days to Montreal. Tell Hannah well played' and pull her snow boots on.",
                    "internal_monologue": "Four seconds dead silent on bare timber, standing hands-off at the back rail. Seven days until he walks into Quebec snow.",
                    "offscreen_activity": "Receives Julian's Opening Night text inside her Montreal film trailer and replies warmly while stepping back onto Katrin Lindstrom's snowy camera set.",
                },
            ],
        },
        "screenplay_beat": {"script": script123},
        "player_handoff": {
            "active_dilemma": "Winter Quarters conquered London on bare wooden boards, cleanly retiring both London rehearsal triggers into permanent Royal Court governance—and now Hannah Doyle waits on the quiet empty stage where she first challenged Julian in Beat 85.",
            "prompt": "Jump ahead ninety-five minutes to 11:20 PM GMT on Royal Court's empty downstairs stage beneath the warm work lamp for Julian's hard-won, unsentimental closing reckoning with Hannah Doyle.",
        },
    }

    # =========================================================================
    # BEAT 124: Fri Mar 5, 2027 - 23:20:00Z (+1 hour 35 minutes)
    # Royal Court Downstairs Stage (Empty After Press Night).
    # HARD-WON UNSENTIMENTAL ARTISTIC PEACE WITH HANNAH DOYLE!
    # Exact spatial echo of Beat 85's icy empty-stage cold read.
    # ZERO cheap erasure of 2023 Donmar: Hannah explicitly says 2023 stays on
    # the permanent record alongside Entry 02-B—yet Julian proved on a foreign
    # stage under open minutes that real craft outlasts fear. She signs the
    # corner of Simone's stitched notebook beside Gareth's closing minute:
    # peer to peer, neither owing the other a ghost.
    # =========================================================================
    p124 = (
        "Ninety-five minutes later at 11:20 PM GMT, once the press bar empties and Gareth Price and Tessa Byrne "
        "finish locking the lobby glass at the top of the stairs, I walk back down onto Royal Court's quiet bare "
        "wooden stage where Hannah Doyle stands alone beside the probate table and the angled wooden chair, right "
        "where she first tested me empty-handed in December. Drawing Simone's plain stitched notebook from my wool "
        "coat and laying it flat beside the tin key without asking for absolution or rewriting history, I meet her "
        "eyes squarely as an equal: "
        '"Ten weeks ago on this exact timber, Hannah, you told me not to ask you to forgive 2023 Donmar, and I am '
        "still not asking tonight. Whatever happened in that room four years ago stays on the record right beside "
        "Entry Zero-Two-B in Equity's binder; tonight does not erase one line of it. I only wanted to stand on "
        "these raw boards once after the crowd went home and thank you straight for pinning my notebook shut in "
        "January when my old reflex reached for a dirty leak, and for trusting Callum's chair tonight. Tell me "
        'plainly where you and I stand now that the curtain is up."'
    )
    script124 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS STAGE - LATE NIGHT",
        "",
        "11:20 PM GMT. Empty stalls fade into soft shadow behind one warm stage lamp. Hannah Doyle stands in her heavy wool coat beside the probate table and Callum's angled wooden chair as Julian steps onto the raw timber and sets his plain stitched notebook beside the tin key.",
        "",
        "JULIAN",
        "Ten weeks ago on this exact timber, Hannah, you told me not to ask you to forgive 2023 Donmar, and I am still not asking tonight. Whatever happened in that room four years ago stays on the record right beside Entry Zero-Two-B in Equity's binder; tonight does not erase one line of it. I only wanted to stand on these raw boards once after the crowd went home and thank you straight for pinning my notebook shut in January when my old reflex reached for a dirty leak, and for trusting Callum's chair tonight. Tell me plainly where you and I stand now that the curtain is up.",
        "",
        "Hannah looks down at the plain stitched notebook beside the tin key, a dry, unguarded half-smile softening the sharp corner of her mouth.",
        "",
        "HANNAH",
        f"""You finally learned how to stand in an empty theater without auditioning for grace, Julian. No, 2023 Donmar does not vanish, and neither does Entry Zero-Two-B. Both stay in ink so neither of us ever lies about where we came from. What died tonight is the ghost between us. You emptied your own New York savings without asking for applause, you stayed quiet in Row Four when Callum lost his temper, and you let four hundred people hear two actors breathe without your thumb on the pulse. {sc("M", "person_or_agent", "npc_hannah", 75, {"emotional": "electric_collaborative_flow -> serene_unsentimental_peer_peace", "social_relational": "reached_hard_won_unsentimental_artistic_peace_with_julian_without_erasing_2023"}, "Hannah Doyle reached hard-won unsentimental artistic peace with Julian while preserving 2023 Donmar truthfully on the record")}""",
        "",
        "Hannah lifts a plain black biro from her coat pocket, opens the stitched notebook's first blank corner, writes one crisp date and her initials right below Gareth's closing minute stamp, and slides it smoothly back across the timber.",
        "",
        "HANNAH",
        "Peer to peer, Julian. Neither of us owes the other a ghost anymore, and if Daniel ever writes a third play half as sharp as this one under open Equity minutes, send it to my agent first, not Alistair Finch.",
        "",
        "From the top of the aisle steps, Tessa calls softly down beside Gareth Price holding her brass theater keys.",
        "",
        "TESSA",
        "Morning papers hit the desk at ten-thirty sharp tomorrow, you two, along with Martha Rosen on speaker from New York and Sir Malcolm's real balance sheet. Go sleep before London wakes up.",
        "",
        "Hannah slings her scarf neatly over one shoulder and touches the wooden chair back once in passing.",
        "",
        "HANNAH",
        f"""Goodnight, Julian. Tell Simone in Montreal she picked the right notebook for your coat pocket. {sc("W", "obj_stitched_notebook", "obj_stitched_notebook", 50, {"physical_condition": "corner_signed_by_hannah_beside_gareth_closing_minute"}, "Hannah Doyle corner-signed Simone's stitched notebook marking unsentimental peer peace")}""",
    ])

    beat124 = {
        "turn_metadata": {
            "beat_id": 124,
            "scene_title": "Unsentimental Peace in the Wings",
            "location_id": "royal_court_downstairs",
            "in_world_timestamp": "2027-03-05T23:20:00Z",
            "in_world_day_label": "Friday, Mar 5, 2027 | 11:20 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 35 minutes",
            "calendar_check": "Advances monotonically +1h 35m from Beat 123 (Friday Mar 5 21:45:00Z -> 23:20:00Z).",
            "why_cut_here": "Closes Hannah Doyle's two-season arc with complete HBO moral maturity: zero cheap forgiveness or erasure of 2023 Donmar, instead establishing hard-won, unsentimental peer peace on the exact empty boards of Beat 85 as Hannah signs the corner of Simone's stitched notebook.",
            "dramaturgy_pulse": {
                "beat_function": "resolution" if False else "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants plain truth with Hannah without angling for easy forgiveness; Hannah wants to bury the ghost cleanly while keeping historical accountability intact.",
                    "what_if_they_fail": "Sentimental whitewashing would cheapen both her 2023 injury and the ten weeks of real work they just earned.",
                    "why_now": "11:20 PM Opening Night on the exact empty stage where Beat 85's cold read began.",
                },
                "value_charge_flip": "julian_hannah_bond: guarded_historical_reckoning -> unsentimental_equal_artistic_peace",
                "active_opposition_and_clock": "10:30 AM tomorrow: print reviews collide with Sir Malcolm and Martha's stark permanent balance sheet.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Triumph often tempts people to rewrite past harm into tidy redemption myths. SHOULD: Real moral growth keeps 2023 Donmar and Entry 02-B truthfully in ink while letting the living present move forward peer to peer.",
            "pressure_and_dilemma": "Julian must carry this clear-eyed humility directly into Saturday morning's financial reckoning when rave reviews meet an empty personal bank account and zero commercial cushion.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Hannah warmly acknowledges Simone's blank stitched notebook gift as the true counterweight to the vaulted brass lighter.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Awaits Saturday morning's final audited dual-city review before formal Season 2 closure.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": [
                        "Julian did not ask for cheap absolution and kept 2023 Donmar truthfully on the record",
                        "They now stand peer to peer without owing each other a single ghost",
                    ],
                    "falsely_believes": [
                        "Her ten-week run at Royal Court is her only 2027 engagement with Winter Quarters",
                    ],
                    "hides": [
                        "Quiet deep gladness realizing she can step onstage tomorrow night carrying zero bitterness from 2023",
                    ],
                    "must_not_know": [
                        "That National Theatre and Edinburgh Festival are about to invite Winter Quarters into an August twin-bill repertory",
                    ],
                    "nested_tom": [
                        "Hannah believes Julian and Simone have built something genuinely rare across five time zones",
                    ],
                },
            },
            "cause_and_effect": "Opening Night proves uncoerced bare-boards craft before London in Beat 123 -> Because of that, Julian and Hannah meet on Beat 85's empty stage without seeking cheap erasure of 2023 -> Irreversible consequence: Hannah corner-signs Simone's stitched notebook marking unsentimental peer peace, closing Season 2's core thematic arc cleanly ahead of Saturday morning's financial ledger.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Breaks down crying, embraces Julian, and declares 2023 completely forgotten.",
                    "original_chosen_reaction": "Insists 2023 Donmar and Entry 02-B stay permanently in ink, quietly buries the ghost between them, and initials Simone's stitched notebook corner peer to peer.",
                    "new_light_reframe": "Elevates their reconciliation into authentic adult dignity worthy of prestige drama.",
                    "voice_fingerprint_check": "Incisive, dry, un-melodramatic London stage poise ('without auditioning for grace').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet weight lifting off his chest as Hannah initials Simone's stitched notebook without erasing a single word of history.",
                    "whole_life_pressure": "Saturday 10:30 AM boardroom ledger meeting with Sir Malcolm, Tessa, and Martha Rosen awaits.",
                    "sensory_perceptions": {
                        "sight": "Fresh black biro initials drying cleanly in the corner of Simone's stitched notebook.",
                        "hearing": "Tessa's brass theater keys jingling softly near the top aisle door.",
                        "touch_and_kinesthetics": "Warm plain paper cover sliding back into his wool pocket beside Simone's Grove Street key.",
                        "smell": "Unpainted timber, warm lamp glass, quiet midnight Chelsea air.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Season 1 Beat 52 facing Hannah across a Ninth Avenue coffee booth wondering if 2023 would follow him into every rehearsal room forever."],
                    "emotions": {
                        "surface_emotion": "quiet_grounded_peace",
                        "hidden_underlying_emotion": "profound_unhurried_gratitude_knowing_his_ghosts_no_longer_run_his_hands",
                    },
                    "needs": ["Get real sleep and face Saturday morning's reviews and real balance sheet squarely"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Unexpected lightness walking off the boards knowing she answered 2023 with her own highest work rather than bitterness.",
                    "whole_life_pressure": "Two shows Saturday (matinee and evening) starting tomorrow afternoon.",
                    "sensory_perceptions": {
                        "sight": "Callum's sideways wooden chair casting one sharp quiet shadow across the timber.",
                        "hearing": "Julian thanking her bluntly for pinning his notebook shut in January.",
                        "touch_and_kinesthetics": "Smooth wooden chair rail under her fingertips as she passes.",
                        "smell": "Old stage dust and rain outside Sloane Square.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Walking out of Donmar Warehouse in 2023 convinced theater always rewarded bullies in the end."],
                    "emotions": {
                        "surface_emotion": "dry_luminous_ease",
                        "hidden_underlying_emotion": "quiet_fierce_joy_looking_forward_to_ten_sold_out_weeks",
                    },
                    "needs": ["Get home to Notting Hill and rest before tomorrow's Saturday double"],
                    "intentions": "Walk out into Sloane Square beside Gareth and Tessa with a clean heart.",
                    "internal_monologue": "He never once asked me to pretend 2023 did not happen. That is why I signed his notebook. Peer to peer, and ten weeks of full houses ahead.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp Broadway producer brain already drafting a blueprint to turn two winter survivals into a permanent independent transatlantic shield.",
                    "whole_life_pressure": "St. Mark's Friday night gross report just hit 95.1% with Naomi Delgado and Rafael—yet without Lindholm's $2.2M cushion, autumn still looks perilously thin.",
                    "sensory_perceptions": {
                        "sight": "Two spreadsheets glowing side by side on her Upper West Side desk: St. Mark's 94.6% winter average and Royal Court's razor-thin spring margin.",
                        "hearing": "Rain ticking against Central Park West glass at 6:20 PM New York time.",
                        "touch_and_kinesthetics": "Warm pencil balanced briskly between two fingers.",
                        "smell": "Paper and hot herbal tea.",
                        "taste": "Peppermint tea.",
                    },
                    "triggered_memories": ["Arthur Lindholm's icy Zurich cable that landed in her inbox an hour ago paying Manhattan court fees while warning independent houses will get priced out by autumn."],
                    "emotions": {
                        "surface_emotion": "focused_tactical_grit",
                        "hidden_underlying_emotion": "fierce_determination_to_propose_a_permanent_co_op_charter_on_monday",
                    },
                    "needs": ["Put the brutal real balance sheet and Lindholm's Zurich warning straight onto Tessa and Sir Malcolm's table at 10:30 AM GMT tomorrow"],
                    "intentions": "Dial into Royal Court's Saturday morning boardroom meeting with zero illusion and a bold structural next step.",
                    "internal_monologue": "Naomi hit ninety-five-point-one tonight, London just exploded for Julian and Hannah, and Arthur Lindholm just wired our court costs with a velvet warning about autumn touring venues. Time to show Tessa and Sir Malcolm the real ledger tomorrow morning.",
                    "offscreen_activity": "Reviews St. Mark's 95.1% Friday gross alongside Arthur Lindholm's chilly Zurich legal-fee settlement cable and prepares stark permanent-cost numbers for Saturday's 10:30 AM GMT call.",
                },
            ],
        },
        "screenplay_beat": {"script": script124},
        "player_handoff": {
            "active_dilemma": "Hannah Doyle and Julian reached hard-won, unsentimental peer peace without erasing 2023 Donmar—and now Saturday morning arrives with five-star reviews colliding directly against the stark permanent financial ledger and Arthur Lindholm's final Zurich cable.",
            "prompt": "Jump ahead eleven hours and ten minutes to Saturday morning, March 6, at 10:30 AM GMT inside Royal Court's boardroom as morning raves sell out ten weeks while Sir Malcolm and Martha lay bare the permanent financial cost—retiring trg_london_open_door_compact cleanly.",
        },
    }

    return [(p121, beat121), (p122, beat122), (p123, beat123), (p124, beat124)]


def build_chunk_10_part_d() -> list[tuple[str, dict[str, Any]]]:
    """Beats 125-128: Real Financial Ledger, Transatlantic Co-Op Charter, Edinburgh Hook + Montreal Intimacy, Dual-City 9:15 PM Final Curtain."""

    # =========================================================================
    # BEAT 125: Sat Mar 6, 2027 - 10:30:00Z (+11 hours 10 minutes)
    # Royal Court Boardroom, London (10:30 AM GMT).
    # Morning raves from Gallagher, Owen Pritchard & Nadia Osei sell out all
    # 10 weeks of Winter Quarters in two hours while The Harbour Lease softens
    # in word-of-mouth. REAL PERMANENT COSTS: Julian's £35K savings & Daniel's
    # £40K advance stay locked until May recoupment, razor-thin margins with
    # zero billionaire net, and Arthur Lindholm sends one final chilly Zurich
    # cable settling Manhattan fees while warning independent houses will still
    # be priced out of autumn touring venues!
    # EXPLICITLY RETIRES trg_london_open_door_compact!
    # =========================================================================
    p125 = (
        "Eleven hours and ten minutes later on Saturday morning, March 6, at 10:30 AM GMT inside Royal Court's sunlit "
        "boardroom, with Robert Gallagher's five-star notice, Owen Pritchard's early digital rave, and Nadia Osei's "
        "New York Times dispatch spread across the oak beside Tessa's box-office printout showing all ten weeks sold "
        "out in two hours, I listen steadily beside Tessa, Daniel, and Sir Malcolm Aldridge as Martha Rosen connects "
        "live on speaker from Manhattan holding Arthur Lindholm's final Zurich cable, refusing to let five-star "
        "reviews mask the permanent financial cost sitting on our books: "
        '"Ten sold-out weeks on Sloane Square and ninety-four-point-six percent winter average at St. Mark close '
        "every promise we signed in November, Martha and Sir Malcolm, so let us retire the Spring Floor and Open-Door "
        "London Charter cleanly right now. Now drop the victory champagne and read the real ledger aloud without "
        "blinking. My thirty-five thousand pounds of savings and Daniel's forty thousand stay locked in recoupment "
        "escrow until late May, neither house holds a corporate cash cushion anymore, and Arthur Lindholm just sent "
        "his final Zurich cable settling Manhattan's court fees. Read us his last paragraph verbatim, Martha, because "
        'if he is right about autumn commercial venues pricing independent houses out, five stars will not save us in October."'
    )
    script125 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - BOARDROOM - MORNING",
        "",
        "10:30 AM GMT. Crisp spring sun crosses morning reviews from Robert Gallagher, Owen Pritchard, and Nadia Osei beside a stamped ten-week sellout report. Julian, Tessa, Daniel, and Sir Malcolm sit around the oak table as Martha Rosen speaks live from New York.",
        "",
        "JULIAN",
        "Ten sold-out weeks on Sloane Square and ninety-four-point-six percent winter average at St. Mark close every promise we signed in November, Martha and Sir Malcolm, so let us retire the Spring Floor and Open-Door London Charter cleanly right now. Now drop the victory champagne and read the real ledger aloud without blinking. My thirty-five thousand pounds of savings and Daniel's forty thousand stay locked in recoupment escrow until late May, neither house holds a corporate cash cushion anymore, and Arthur Lindholm just sent his final Zurich cable settling Manhattan's court fees. Read us his last paragraph verbatim, Martha, because if he is right about autumn commercial venues pricing independent houses out, five stars will not save us in October.",
        "",
        "Martha's sharp New York voice crackles evenly across the oak table, unsentimental and dead focused.",
        "",
        "MARTHA (V.O.)",
        f"""Here is Lindholm's closing paragraph word for word: 'Legal costs settled in full. My theatrical division closes its ledger on St. Mark permanently. Enjoy your spring notices, Martha; independent open-charter houses still lack institutional scale, and commercial syndicates will price you off every major autumn touring stage before November.' Cold bastard, and he is half-right. St. Mark closed ninety-four-point-six percent without touching a dime of non-competes, yet without his two-point-two-million war chest, both our houses run razor-thin. {sc("M", "person_or_agent", "npc_lindholm", 50, {"social_relational": "settled_manhattan_court_fees_and_closed_st_mark_file_permanently"}, "Arthur Lindholm settled court fees and exited St. Mark's ledger while warning independent houses lack autumn scale")}""",
        "",
        "Sir Malcolm adjusts his tortoiseshell spectacles, tapping the ten-week sellout sheet beside Royal Court's cash-flow column.",
        "",
        "SIR MALCOLM",
        f"""Our ten-week sellout clears eighty-eight percent cleanly and guarantees recoupment by late May, Julian, yet you remain personally illiquid until then and Royal Court holds zero commercial transfer reserve. Still, credit due: both halves of your November charter, Broadway above ninety-two percent without non-competes and an actor-ratified London opening, are fulfilled in full. Consider that compact retired with honour. {sc("N", "rule_or_effect", "trg_london_open_door_compact", 100, {"activation_status": "active -> expired", "intensity_level": "fulfilled_permanently_broadway_94_6pct_and_royal_court_ten_week_sellout"}, "Both Season 2 transatlantic mandates achieved in full, retiring trg_london_open_door_compact cleanly", trigger_id="trg_london_open_door_compact", targets=["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"])}""",
        "",
        "Tessa glances across the table at Daniel and Julian, tapping a fresh folder stamped with Equity UK and US letterhead.",
        "",
        "TESSA",
        "Meanwhile The Harbour Lease already dropped twenty percent in secondary bookings after Owen's morning piece, which only means Alistair Finch will push twice as hard with his Hargrave literary estate this autumn. Martha, you hinted at a structural answer last night.",
        "",
        "MARTHA (V.O.)",
        "I am sending Tessa and Gareth a draft charter before Monday noon. If single independent theaters get crushed alone by commercial syndicates, stop acting like single theaters. Convene both boards and both unions Monday at two PM London time.",
        "",
        "DANIEL",
        "A permanent Broadway-London co-op guild model? Careful what you wish for, Martha; Sir Malcolm's finance committee is going to read every clause with a magnifying glass.",
    ])

    beat125 = {
        "turn_metadata": {
            "beat_id": 125,
            "scene_title": "Morning Papers and the Real Ledger",
            "location_id": "royal_court_boardroom",
            "in_world_timestamp": "2027-03-06T10:30:00Z",
            "in_world_day_label": "Saturday, Mar 6, 2027 | 10:30 AM GMT",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 10 minutes",
            "calendar_check": "Advances monotonically +11h 10m from Beat 124 (Friday Mar 5 23:20:00Z -> Saturday Mar 6 10:30:00Z).",
            "why_cut_here": "Refuses a costless fairy-tale victory lap after Opening Night: pairs the 10-week sellout and rave notices with Julian's real spring personal illiquidity, razor-thin dual-house margins, and Arthur Lindholm's chilly parting economic truth—cleanly retiring Season 2's overarching trg_london_open_door_compact while launching Monday's Co-Op Charter debate.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian, Tessa, and Martha want to face permanent financial reality honestly so autumn syndicates cannot undo their spring triumph; Sir Malcolm demands disciplined balance-sheet realism.",
                    "what_if_they_fail": "Even a ten-week sellout leaves both independent houses exposed to being priced out of autumn commercial venues by Finch's syndicate.",
                    "why_now": "Saturday 10:30 AM as five-star reviews sell out Chelsea while Arthur Lindholm's closing Zurich cable lands on Martha's desk.",
                },
                "value_charge_flip": "season_2_aftermath: euphoric_five_star_sellout -> stark_permanent_cost_requiring_new_institutional_model",
                "active_opposition_and_clock": "Razor-thin independent margins; Julian illiquid until May recoupment; Alistair Finch pivoting to the autumn Hargrave literary estate.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Season 2's twin mandate is fulfilled completely, yet losing Lindholm's $2.2M commercial war chest leaves real permanent fragility on both sides of the Atlantic. SHOULD: Independent open-charter theater must build its own durable cooperative scale before autumn rather than relying on one-off miracles.",
            "pressure_and_dilemma": "Merging St. Mark and Royal Court into a permanent open-ledger Co-Op guild risks tying both houses' solvency together if one season dips.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Six days left until Julian honors his Beat 122 March 12 Montreal flight despite his lean spring bank balance.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "expired_explicitly",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Fulfilled completely and explicitly retired: St. Mark held 94.6% average cleanly without non-competes while Royal Court opened under permanent open minutes to a ten-week sellout.",
                },
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": [
                        "Arthur Lindholm settled Manhattan legal costs and closed his St. Mark file permanently while warning independent houses lack autumn touring scale",
                        "St. Mark averaged 94.6% cleanly across winter without Lindholm's capital",
                    ],
                    "falsely_believes": [
                        "Tessa and Daniel will accept her Co-Op Charter Monday without realizing how brutally a 90% automatic fee-suspension clause bites",
                    ],
                    "hides": [
                        "Sharp entrepreneurial thrill drafting the first real transatlantic open-ledger guild co-op blueprint",
                    ],
                    "must_not_know": [
                        "That National Theatre's repertoire director is already preparing an official Edinburgh August Twin-Bill invitation for next week",
                    ],
                    "nested_tom": [
                        "Martha believes Sir Malcolm will only back a Co-Op Charter if creator and producer fees bear the first loss automatically",
                    ],
                },
                "npc_sir_malcolm": {
                    "knows": [
                        "Winter Quarters sold out its entire ten-week run in two hours, securing May recoupment",
                        "Royal Court still lacks any commercial autumn transfer cushion",
                    ],
                    "falsely_believes": [
                        "Martha Rosen's Monday draft will be a mild marketing alliance rather than a binding joint open-ledger Co-Op charter",
                    ],
                    "hides": [
                        "Respectful curiosity about what Martha Rosen puts on the table Monday at 2:00 PM",
                    ],
                    "must_not_know": [
                        "That Edinburgh International Festival is about to knock on Tessa's door",
                    ],
                    "nested_tom": [
                        "Sir Malcolm believes Julian has earned the right to help shape Royal Court's institutional next chapter",
                    ],
                },
            },
            "cause_and_effect": "Opening Night raves sell out ten weeks while Lindholm's closing Zurich cable warns independent houses lack autumn scale -> Because of that, trg_london_open_door_compact retires cleanly and Martha convenes both boards and both unions Monday at 2:00 PM -> Irreversible consequence: Season 2's completed arc pivots organically into Season 3's first structural hook.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Cheers that Arthur Lindholm is ruined forever and everybody is rich.",
                    "original_chosen_reaction": "Reads Lindholm's chilling parting economic warning aloud verbatim, admits he is half-right about independent scale, and proposes uniting both theaters structurally before Monday.",
                    "new_light_reframe": "Grounds Season 3 in authentic theatrical economics rather than contrived villains.",
                    "voice_fingerprint_check": "Blunt, razor-shrewd Broadway producer pragmatism ('Cold bastard, and he is half-right').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed calm reading five-star notices while knowing his own checking account stays tight until late May.",
                    "whole_life_pressure": "Needs to budget his March 12 Montreal flight cleanly out of lean spring cash while preparing for Monday's Co-Op boardroom session.",
                    "sensory_perceptions": {
                        "sight": "Gallagher, Owen, and Nadia's rave reviews fanned neatly beside Sir Malcolm's stark cash-flow sheet.",
                        "hearing": "Martha reading Lindholm's icy closing cable cleanly over speaker.",
                        "touch_and_kinesthetics": "Warm ceramic mug resting beside his knuckles on polished oak.",
                        "smell": "Fresh newspaper print and Chelsea spring air.",
                        "taste": "Plain black coffee.",
                    },
                    "triggered_memories": ["Season 1 Beat 59 when Martha halved her own royalty—recognizing that same iron realism turning into a permanent blueprint."],
                    "emotions": {
                        "surface_emotion": "steady_unsentimental_clarity",
                        "hidden_underlying_emotion": "quiet_anticipation_ready_to_build_something_bigger_than_one_hit_play",
                    },
                    "needs": ["Convene Monday's 2:00 PM transatlantic Co-Op session with clear eyes on the real financial risks"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Energized institutional vision already connecting Martha's transatlantic co-op blueprint with the National Theatre whisper she heard in Row Six last night.",
                    "whole_life_pressure": "Must wait for National Theatre's formal written confirmation before telling Julian or Daniel so she never overpromises.",
                    "sensory_perceptions": {
                        "sight": "Ten-week sellout printout stamped cleanly in Royal Court blue.",
                        "hearing": "Daniel joking about Sir Malcolm's finance committee reading every line with a magnifying glass.",
                        "touch_and_kinesthetics": "Heavy Equity UK/US draft folder solid under her palm.",
                        "smell": "Morning coffee and newsprint.",
                        "taste": "Earl Grey.",
                    },
                    "triggered_memories": ["January 12 thinking Royal Court would be swallowed whole by Mayfair before Easter."],
                    "emotions": {
                        "surface_emotion": "crisp_forward_command",
                        "hidden_underlying_emotion": "electric_hope_holding_national_theatre_s_quiet_edinburgh_whisper_until_it_is_in_writing",
                    },
                    "needs": ["Prepare Sir Malcolm and Gareth for Monday's 2:00 PM Co-Op Charter session"],
                    "intentions": "Review Martha's draft charter Sunday and convene Monday's historic transatlantic board call.",
                    "internal_monologue": "Ten weeks sold out in two hours, Finch's secondary bookings slipping, and Martha about to put a permanent Broadway-London Co-Op blueprint on Malcolm's oak table. Wait until they hear what National Theatre puts in writing next week.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Cold West End sting watching secondary bookings on The Harbour Lease dip twenty percent overnight right after Owen Pritchard's Chelsea rave.",
                    "whole_life_pressure": "Signing final legal deeds Monday morning on the Hargrave literary estate for autumn.",
                    "sensory_perceptions": {
                        "sight": "Owen Pritchard's five-star Winter Quarters notice folded flat on his Mayfair breakfast tray beside The Harbour Lease's three-star clipping.",
                        "hearing": "His commercial general manager confirming group-sales inquiries slowed this morning.",
                        "touch_and_kinesthetics": "Silver coffee pot cool under his linen napkin.",
                        "smell": "Toasted brioche and newsprint.",
                        "taste": "Strong black coffee.",
                    },
                    "triggered_memories": ["Arthur Lindholm telling him last week that commercial scale always outlasts boutique critical darlings."],
                    "emotions": {
                        "surface_emotion": "clipped_patrician_cool",
                        "hidden_underlying_emotion": "sharp_competitive_resolve_to_crush_any_co_op_experiment_this_autumn_with_the_hargrave_estate",
                    },
                    "needs": ["Lock the Hargrave literary estate Monday and secure prime autumn West End press slots"],
                    "intentions": "Sign the Hargrave estate deeds cleanly and watch whether Royal Court's lean budget survives past summer.",
                    "internal_monologue": "Enjoy your five-star bare timber in March, Julian. The Harbour Lease still clears its nut on Easter tourists, and come autumn the Hargrave estate will lock up every major West End review slot before Chelsea can even rent a van.",
                    "offscreen_activity": "Absorbs The Harbour Lease's 20% secondary-booking dip over breakfast in Mayfair and accelerates final closing on the prestigious autumn Hargrave literary estate transfer.",
                },
            ],
        },
        "screenplay_beat": {"script": script125},
        "player_handoff": {
            "active_dilemma": "Winter Quarters sold out all ten weeks and trg_london_open_door_compact retired cleanly, yet permanent financial fragility remains—and Martha Rosen has summoned both boards and both unions for Monday at 2:00 PM to debate a permanent Broadway-London Co-Op Guild Charter.",
            "prompt": "Jump ahead two days to Monday afternoon, March 8, at 2:00 PM GMT inside Royal Court's boardroom linked live to St. Mark as Martha, Tessa, Daniel, Gareth, Greg, Sir Malcolm, and Julian hammer out and sign Season 3 Hook #1 (trg_transatlantic_coop_guild_charter) under sharp real financial friction.",
        },
    }

    # =========================================================================
    # BEAT 126: Mon Mar 8, 2027 - 14:00:00Z (+2 days 3 hours 30 minutes)
    # Royal Court Boardroom (Live Video Bridge to St. Mark, NYC — 2:00 PM GMT / 9:00 AM EST).
    # SEASON 3 HOOK #1 PLANTED + FRICTION BEAT (someone_behaves_badly)!
    # Martha Rosen, Tessa Byrne, Daniel, Julian, Gareth Price, Greg Okafor,
    # and Sir Malcolm debate and sign trg_transatlantic_coop_guild_charter!
    # Realistic friction: Martha bluntly snaps at Tessa and Daniel that this
    # Co-Op Guild model has brutal teeth—no billionaire rescue buyouts without
    # unanimous Ensemble & Guild Council ratification, AND if either house dips
    # below 90.0% across two consecutive weeks, producer and director front-end
    # fees automatically freeze to protect cast payroll—warning it could
    # bankrupt both theaters in one bad autumn season!
    # =========================================================================
    p126 = (
        "Two days later on Monday afternoon, March 8, at 2:00 PM GMT inside Royal Court's boardroom with Martha "
        "Rosen and Greg Okafor live on the transatlantic screen from St. Mark alongside Tessa Byrne, Daniel, Gareth "
        "Price, and Sir Malcolm Aldridge, reading Martha's unsparing twelve-month Broadway-London Co-Op Guild Charter "
        "clause by clause as she bluntly warns Tessa and Daniel that its ninety-percent automatic fee-suspension "
        "floor could wipe both theaters out in one bad autumn season without billionaire rescue money, I pick up "
        "Sir Malcolm's pen cleanly and bind myself to the exact hard teeth of the charter: "
        '"Martha is right not to sugarcoat a single line of Clause Four, Daniel and Tessa. If we turn this winter\'s '
        "survival coalition into a permanent Broadway-London Co-Op Guild Charter, it cannot be a warm press release; "
        "it has to carry real risk. No billionaire equity buyouts without unanimous Ensemble and Guild Council "
        "ratification, open-book profit sharing with actors, writers, and stage managers on every co-production, "
        "and if either St. Mark or Royal Court drops below ninety-point-zero percent paid capacity for two straight "
        "weeks, producer and director front-end fees freeze automatically so cast payroll never bleeds first. Put my "
        'signature right under Martha\'s and Tessa\'s; we live by the exact standard we fought for."'
    )
    script126 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - BOARDROOM - AFTERNOON",
        "",
        "2:00 PM GMT. Thick blue-bound charter drafts sit open across the oak table before Julian, Tessa, Daniel, Gareth Price, and Sir Malcolm as Martha Rosen and Greg Okafor join live on video from Manhattan.",
        "",
        "MARTHA (ON SCREEN)",
        "Stop smiling like we just invented theater utopia, Tessa and Daniel, and read Clause Four twice! If you sign this Transatlantic Co-Op Guild Charter today, you lock out every billionaire rescue buyout unless actors, writers, and both Equity unions vote yes unanimously. Worse: if either St. Mark or Royal Court slips below ninety percent paid capacity for two straight weeks, my producer fees and Julian's director fees freeze to zero automatically while cast payroll keeps running! One bad autumn storm without an institutional anchor transfer could bankrupt both houses together. Tell me you actually understand that before anybody touches ink!",
        "",
        "Silence settles cool over the oak table. Julian lifts Sir Malcolm's pen calmly and meets Martha's glare squarely on screen.",
        "",
        "JULIAN",
        "Martha is right not to sugarcoat a single line of Clause Four, Daniel and Tessa. If we turn this winter's survival coalition into a permanent Broadway-London Co-Op Guild Charter, it cannot be a warm press release; it has to carry real risk. No billionaire equity buyouts without unanimous Ensemble and Guild Council ratification, open-book profit sharing with actors, writers, and stage managers on every co-production, and if either St. Mark or Royal Court drops below ninety-point-zero percent paid capacity for two straight weeks, producer and director front-end fees freeze automatically so cast payroll never bleeds first. Put my signature right under Martha's and Tessa's; we live by the exact standard we fought for.",
        "",
        "Sir Malcolm studies Clause Four for two silent seconds, then signs squarely as Royal Court Chair beside Tessa's clean ink.",
        "",
        "SIR MALCOLM",
        f"""Audited quarterly solvency review written into Schedule B, zero hidden cross-subsidies, and creators absorbing downside risk ahead of staff payroll. For the first time in thirty years of charity law, a theatrical charter makes fiscal sense. Signed. {sc("N", "rule_or_effect", "trg_transatlantic_coop_guild_charter", 100, {"name": "The St. Mark & Sloane Square Open-Ledger Co-Op Charter", "activation_status": "active", "condition": "Binds St. Mark (Broadway) and Royal Court (London) for 12 months under a joint open-ledger Co-Op Guild model co-witnessed by Equity US (Greg Okafor) and Equity UK (Gareth Price): open-book profit sharing across cast, playwrights, and stage management; zero commercial billionaire buyouts without unanimous Ensemble & Guild Council ratification; and automatic suspension of producer and director front-end fees whenever either house falls below 90.0% capacity for two consecutive weeks.", "exceptions": ["Certified force majeure theater closures", "Unanimous emergency liquidity bridge ratified jointly by Equity US, Equity UK, Dramatists Guild, and both boards"], "hard_invariants": ["Forbids shifting commercial box-office risk onto actors' payroll or open rehearsal minutes while making independent survival brutally accountable to real ticket demand"], "intensity_driver": "season_3_permanent_co_op_model_under_90pct_automatic_fee_freeze_friction", "cooldown_or_timer_hours": 2160.0}, "Martha, Tessa, Sir Malcolm, Daniel, Julian, Gareth, and Greg ratified the permanent 12-month Transatlantic Co-Op Guild Charter", trigger_id="trg_transatlantic_coop_guild_charter", targets=["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"])}""",
        "",
        "Daniel signs cleanly below Julian's name, glancing up toward Greg Okafor and Gareth Price.",
        "",
        "DANIEL",
        "Dramatists Guild riders locked straight into the Co-Op template too, Martha. Every pause, every profit point, in daylight.",
        "",
        "GREG (ON SCREEN)",
        f"""Equity US countersigns beside Gareth Price right now. Two cities, one open-ledger guild standard. {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "fiercely_vindicated_resolve -> taut_pioneering_grit", "social_relational": "co_founded_permanent_transatlantic_coop_guild_charter_with_tessa_and_both_unions"}, "Martha co-founded the permanent Broadway-London Co-Op Guild Charter while warning starkly of its autumn vulnerability")}""",
        "",
        "GARETH",
        "And Martha, since you mentioned needing an anchor institutional transfer before autumn, ask Tessa what letter just landed from the National Theatre's repertoire desk ten minutes ago.",
    ])

    beat126 = {
        "turn_metadata": {
            "beat_id": 126,
            "scene_title": "The Transatlantic Co-Op Charter",
            "location_id": "royal_court_boardroom",
            "in_world_timestamp": "2027-03-08T14:00:00Z",
            "in_world_day_label": "Monday, Mar 8, 2027 | 2:00 PM GMT (9:00 AM EST)",
        },
        "author_simulation": {
            "time_step_duration": "2 days 3 hours 30 minutes",
            "calendar_check": "Advances monotonically +2d 3h 30m from Beat 125 (Saturday Mar 6 10:30:00Z -> Monday Mar 8 14:00:00Z).",
            "why_cut_here": "Plants Season 3 Hook #1 (trg_transatlantic_coop_guild_charter) with real financial teeth and genuine friction—Martha bluntly warns Tessa and Daniel that the 90% automatic fee-suspension clause and ban on unilateral billionaire rescue buyouts could sink both houses in one bad autumn—just as Gareth drops the live teaser of the National Theatre repertoire letter.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Martha wants Tessa, Daniel, Julian, and Sir Malcolm to grasp the brutal financial downside of a true Co-Op Guild model before signing; Julian and Sir Malcolm embrace the exact accountability.",
                    "what_if_they_fail": "Signing an idealistic pact without institutional touring scale leaves both theaters fatally exposed come autumn.",
                    "why_now": "Monday 2:00 PM GMT transatlantic board session right before Julian flies to Montreal Friday to honor Simone's March 12 date.",
                },
                "value_charge_flip": "institutional_future: two_fragile_single_houses -> historic_transatlantic_coop_bound_by_brutal_90pct_risk_floor",
                "active_opposition_and_clock": "90.0% automatic fee-freeze covenant; Alistair Finch's autumn Hargrave literary estate deal; National Theatre's incoming letter.",
                "someone_behaves_badly": "Martha Rosen sharply interrupts Tessa and Daniel's optimistic mood, snapping at them not to grin like they invented theater utopia and laying bare how Clause Four's automatic 90% fee freeze could bankrupt both houses in one bad autumn.",
            },
            "core_problem": "IS: Independent open-charter theater now has a permanent joint Broadway-London Co-Op legal structure with real union teeth. SHOULD: Without an anchor institutional transfer this summer, Finch's West End commercial syndicate could still starve the Co-Op model out by autumn.",
            "pressure_and_dilemma": "Accepting Clause Four's 90% automatic fee-freeze forces Julian, Martha, Tessa, and Daniel to prove independent co-op theater can scale into major festival/national venues without taking billionaire money.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Four days remain until Julian keeps his Beat 122 March 12 Montreal promise to Simone.",
                },
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": [
                        "All seven principals just signed the 12-month Transatlantic Co-Op Guild Charter with Clause Four's 90% automatic fee suspension intact",
                        "A formal letter from the National Theatre's repertoire desk just reached Tessa ten minutes ago",
                    ],
                    "falsely_believes": [
                        "The National Theatre letter is only a standard autumn transfer inquiry for Winter Quarters alone",
                    ],
                    "hides": [
                        "Quiet awe watching Sir Malcolm Aldridge actually sign onto a union-backed open-ledger Broadway-London Co-Op",
                    ],
                    "must_not_know": [
                        "That the invitation actually proposes a massive August Edinburgh & National Theatre Twin-Bill pairing BOTH Winter Quarters AND The Glass Porch with a £240K self-financed June 15 solvency gate",
                    ],
                    "nested_tom": [
                        "Martha believes Julian will carry this Co-Op discipline cleanly into whatever Tessa opens next",
                    ],
                },
                "npc_tessa": {
                    "knows": [
                        "National Theatre and Edinburgh International Festival want an August Twin-Bill pairing both plays on one rotating stage",
                        "They need full company sign-off and £240,000 self-financed Co-Op touring solvency by June 15",
                    ],
                    "falsely_believes": [
                        "She should wait until Julian reaches Simone in Montreal Friday to lay the full August Twin-Bill contract in front of both of them together",
                    ],
                    "hides": [
                        "Electric excitement knowing both Simone and Hannah could share one August festival stage under open minutes",
                    ],
                    "must_not_know": [
                        "Whether Simone and Naomi will both embrace a shared August repertory crossover",
                    ],
                    "nested_tom": [
                        "Tessa believes presenting the Edinburgh Twin-Bill jointly to Julian and Simone in Montreal honors trg_offstage_parity_vow cleanly",
                    ],
                },
            },
            "cause_and_effect": "Saturday's stark balance sheet exposes both independent houses' autumn vulnerability -> Because of that, Martha, Tessa, Daniel, Julian, Sir Malcolm, Gareth, and Greg sign trg_transatlantic_coop_guild_charter with Clause Four's brutal 90% fee-suspension teeth -> Irreversible consequence: Season 3 Hook #1 locks into world state just as National Theatre's letter arrives for Montreal.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Gives a warm sentimental speech celebrating their forever family of artists.",
                    "original_chosen_reaction": "Snaps sharply at Tessa and Daniel not to grin like utopians, forcing everyone to confront Clause Four's real bankruptcy danger before touching ink.",
                    "new_light_reframe": "Makes Season 3's Co-Op Guild model feel authentically high-stakes, fragile, and dramatic.",
                    "voice_fingerprint_check": "Acid-sharp veteran Broadway producer candor ('Stop smiling like we just invented theater utopia').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet steady pride putting his ink directly beneath Martha's brutal Clause Four without flinching.",
                    "whole_life_pressure": "Four days until his Friday March 12 flight to Montreal to honor Simone's dawn challenge.",
                    "sensory_perceptions": {
                        "sight": "Blue-bound Transatlantic Co-Op Charter drying with seven signatures across oak.",
                        "hearing": "Gareth hinting softly at Tessa's National Theatre repertoire letter.",
                        "touch_and_kinesthetics": "Sir Malcolm's heavy fountain pen resting solid in his palm.",
                        "smell": "Beeswax oak, ink, fresh London spring rain.",
                        "taste": "Plain black tea.",
                    },
                    "triggered_memories": ["Season 1 Beat 39 refusing Lindholm's $1.8M leash—now building an institution no billionaire can leash."],
                    "emotions": {
                        "surface_emotion": "measured_unyielding_resolve",
                        "hidden_underlying_emotion": "keen_curiosity_about_national_theatre_s_letter_and_impatience_for_friday_in_montreal",
                    },
                    "needs": ["Keep his March 12 Montreal promise to Simone and review National Theatre's formal offer together"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_sir_malcolm",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine legal admiration watching Martha Rosen force harsh fiscal discipline onto idealists.",
                    "whole_life_pressure": "Needs to circulate Schedule B's quarterly audit calendar to Royal Court's full board by Friday.",
                    "sensory_perceptions": {
                        "sight": "Martha Rosen's fierce scowl glowing sharp on the boardroom monitor.",
                        "hearing": "Daniel locking Dramatists Guild riders seamlessly into the Co-Op text.",
                        "touch_and_kinesthetics": "Cool cream charter paper crisp beneath his pen nib.",
                        "smell": "Fountain ink and beeswax polish.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Thirty years of City boards talking vaguely about sustainability while quietly begging private oligarchs for bailouts."],
                    "emotions": {
                        "surface_emotion": "dry_austere_approval",
                        "hidden_underlying_emotion": "unexpected_pride_signing_his_name_to_a_truly_honest_institutional_experiment",
                    },
                    "needs": ["Keep Schedule B's quarterly solvency checks airtight through summer"],
                    "intentions": "Collect his copy of the signed charter and ask Tessa quietly about the National Theatre envelope.",
                    "internal_monologue": "Martha Rosen is terrifying and entirely right about Clause Four. For once in my life, a theatrical board just wrote fiscal discipline straight into an actors' charter.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Focused calm wrapping Week Two of Katrin Lindstrom's snowy Quebec shoot while counting four days to Friday night.",
                    "whole_life_pressure": "Cold March wind chapping her hands on exterior location; weekend break starts Friday at 6:00 PM EST.",
                    "sensory_perceptions": {
                        "sight": "White Quebec birch trees glistening beyond her heated hotel loft window.",
                        "hearing": "Wind rattling Montreal double-pane glass.",
                        "touch_and_kinesthetics": "Warm flannel robe tucked around her shoulders after exterior filming.",
                        "smell": "Pine snow and roasted garlic from downstairs.",
                        "taste": "Warm spiced tea.",
                    },
                    "triggered_memories": ["Sliding the Grove Street brass key across the dawn counter six days ago testing whether Julian would dodge."],
                    "emotions": {
                        "surface_emotion": "composed_focused_warmth",
                        "hidden_underlying_emotion": "quiet_thrilled_anticipation_for_julian_s_march_twelfth_arrival",
                    },
                    "needs": ["Finish Friday afternoon's exterior sequence cleanly and open her loft door to Julian at 9:15 PM"],
                    "intentions": "Keep Friday evening totally clear of film-set calls once Katrin wraps at six.",
                    "internal_monologue": "Four days until Friday night in Quebec snow. Let us see what London and New York cooked up while I was standing in drifts.",
                    "offscreen_activity": "Wraps Week Two exteriors on Katrin Lindstrom's Montreal set and clears her Friday March 12 evening completely for Julian's promised overlap.",
                },
            ],
        },
        "screenplay_beat": {"script": script126},
        "player_handoff": {
            "active_dilemma": "Season 3 Hook #1 (trg_transatlantic_coop_guild_charter) is signed with brutal 90% automatic fee-suspension teeth—and Tessa just received an official National Theatre repertoire letter she wants Julian and Simone to open together Friday night in Montreal.",
            "prompt": "Jump ahead four days and twelve hours to Friday night, March 12, at 9:15 PM EST inside Simone's snowbound Montreal loft as Julian honors his Beat 122 promise, opens Season 3 Hook #2 (trg_edinburgh_national_repertoire_crucible) with Tessa and Simone, then shuts the laptop cleanly under trg_offstage_parity_vow for their second earned adult intimate sequence.",
        },
    }

    # =========================================================================
    # BEAT 127: Sat Mar 13, 2027 - 02:15:00Z (+4 days 12 hours 15 minutes)
    # Simone's Montreal Hotel Loft (Fri Mar 12, 9:15 PM EST).
    # SEASON 3 HOOK #2 PLANTED + EARNED CONSENSUAL ADULT SENSUAL SEQUENCE #2
    # (50% non-graphic soft-erotic literary prose / 50% crisp HBO fade-to-black)!
    # Julian keeps his March 12 promise on his own dime! Tessa & Daniel connect
    # briefly on laptop to deliver the official August 2027 Edinburgh International
    # Festival & National Theatre Twin-Bill Repertory invitation pairing BOTH
    # Winter Quarters (Hannah & Callum) AND The Glass Porch (Naomi, Rafael, &
    # Simone!)—just as Alistair Finch locks his autumn Hargrave West End transfer!
    # PLANTS trg_edinburgh_national_repertoire_crucible!
    # Then Julian shuts the laptop cleanly under trg_offstage_parity_vow and
    # steps into Simone's snowbound warmth -> FADE TO BLACK!
    # =========================================================================
    p127 = (
        "Four days and twelve hours later on Friday night, March 12, at 9:15 PM EST inside Simone's snowbound "
        "Montreal hotel loft, honoring my Beat 122 dawn promise on my own dime while Quebec snow falls thick past "
        "tall amber-lit windows, I read Tessa Byrne's forwarded Edinburgh International Festival and National Theatre "
        "Twin-Bill invitation straight beside Simone on the open laptop as Tessa speaks briefly from late-night "
        "London, accept the August repertory crucible on strict Co-Op rotating-deputy terms with a hard June "
        "fifteenth two-hundred-forty-thousand-pound self-financed solvency gate, and then snap the laptop completely "
        "shut across the room under the Offstage Parity Rule to meet Simone cleanly without a single schedule left "
        "between us: "
        '"Tell the National Theatre and Edinburgh yes in principle tonight, Tessa, strictly under our new Co-Op '
        "Charter and zero billionaire money: Winter Quarters and The Glass Porch sharing one August festival stage, "
        "with Hannah, Simone, Naomi, Rafael, and Callum rotating ensemble rehearsal leadership under open Equity "
        "minutes and a hard June fifteenth cutoff to clear two hundred forty thousand pounds self-financed against "
        "Alistair Finch's autumn Hargrave push. Send the contract to Sloane Square for Sunday night, and goodnight, "
        "London. Laptop shut, Simone. March twelfth as promised, snow outside the glass, and zero theater clocks "
        'left in this room until sunrise."'
    )
    script127 = "\n".join([
        "INT. SIMONE'S MONTREAL HOTEL LOFT - NIGHT",
        "",
        "9:15 PM EST. Thick Quebec snow drifts past tall dark glass. Julian sits close beside Simone on the low sofa reading Tessa Byrne's official Edinburgh International Festival and National Theatre Twin-Bill PDF while Tessa speaks briefly from London.",
        "",
        "TESSA (ON SCREEN)",
        "Alistair Finch just signed the Hargrave literary estate for October West End press, Julian, and the National Theatre answered three hours ago: an August 2027 Edinburgh International Festival Twin-Bill pairing Winter Quarters with Hannah and Callum right beside The Glass Porch with Simone, Naomi, and Rafael on one rotating festival stage. The catch is brutal: zero billionaire rescue equity, rotating actor rehearsal deputies, and two hundred forty thousand pounds self-financed by our new Co-Op before June fifteenth or the slot dies.",
        "",
        "Simone glances from the glowing contract straight into Julian's eyes with a quick, fearless spark of recognition.",
        "",
        "SIMONE",
        "All five of us rotating one August stage in Scotland, Naomi and Hannah and Rafael and Callum under open minutes, while Finch buys velvet drapes for October? Tell Tessa yes right now, Julian, and then close that laptop before I throw it into Quebec snow.",
        "",
        "JULIAN",
        "Tell the National Theatre and Edinburgh yes in principle tonight, Tessa, strictly under our new Co-Op Charter and zero billionaire money: Winter Quarters and The Glass Porch sharing one August festival stage, with Hannah, Simone, Naomi, Rafael, and Callum rotating ensemble rehearsal leadership under open Equity minutes and a hard June fifteenth cutoff to clear two hundred forty thousand pounds self-financed against Alistair Finch's autumn Hargrave push. Send the contract to Sloane Square for Sunday night, and goodnight, London. Laptop shut, Simone. March twelfth as promised, snow outside the glass, and zero theater clocks left in this room until sunrise.",
        "",
        "Tessa laughs softly as Julian clicks the screen dark and sets the closed laptop cleanly across the room.",
        "",
        "TESSA (ON SCREEN)",
        f"""Edinburgh Crucible logged and sent for Sunday night, you two. Enjoy Montreal snow! {sc("N", "rule_or_effect", "trg_edinburgh_national_repertoire_crucible", 100, {"name": "The August Edinburgh & National Theatre Repertoire Crucible", "activation_status": "active", "condition": "Commits the Broadway-London Co-Op to mount an August 2027 Edinburgh International Festival & National Theatre Twin-Bill pairing Winter Quarters (Hannah Doyle & Callum Reid) and The Glass Porch (Simone, Naomi Delgado, & Rafael) on one shared rotating stage: requires rotating actor-led rehearsal deputies under permanent open Equity minutes with zero autocratic director reversion, and enforces a hard June 15 £240,000 self-financed Co-Op touring solvency cutoff with zero billionaire rescue capital while Alistair Finch prepares his autumn Hargrave estate West End push.", "exceptions": ["Unanimous five-actor and dual-board scheduling revision signed in daylight"], "hard_invariants": ["Tests whether shared ensemble authority and open-ledger Co-Op economics can scale across two overlapping repertory companies without surrendering to central autocracy or billionaire capital"], "intensity_driver": "season_3_june_15_240k_self_financed_edinburgh_twin_bill_gate", "cooldown_or_timer_hours": 2256.0}, "Julian, Simone, and Tessa accepted the August 2027 Edinburgh & National Theatre Twin-Bill Crucible under strict Co-Op and June 15 £240K self-financed terms", trigger_id="trg_edinburgh_national_repertoire_crucible", targets=["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"])}""",
        "",
        "Julian returns smoothly to the amber-lit sofa. Simone leans straight into his warmth, lifting her hands to cup the cold-reddened line of his jaw with an unhurried, quiet smile.",
        "",
        "SIMONE",
        f"""March twelfth, on your own dime, and you even brought Scotland in your coat pocket. Now stop thinking about June fifteenth and kiss me properly, Julian. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "grounded_fierce_partnership -> luminous_unguarded_sensual_joy", "social_relational": "celebrated_march_12_promise_kept_in_montreal_with_full_adult_parity"}, "Julian honored his Beat 122 March 12 promise cleanly, deepening total adult parity in Montreal")}""",
        "",
        "His mouth finds hers slow and warm against the hush of falling snow, lips parting easily as her fingers slip beneath his open flannel collar and his palms trace the soft curve of her waist and warm shoulder.",
        "",
        "SIMONE",
        "Stay right here where I can feel your breath on my neck. No five time zones tonight.",
        "",
        "Julian's lips brush gently along her jaw to the warm pulse below her ear and smooth collarbone, soft unhurried laughter mingling with quiet breath as she draws him down into the warm glow beside the snowy window and reaches lightly to click the brass lamp dark.",
        "",
        "FADE TO BLACK.",
    ])

    beat127 = {
        "turn_metadata": {
            "beat_id": 127,
            "scene_title": "Edinburgh Calling and Quebec Snow",
            "location_id": "montreal_hotel_loft",
            "in_world_timestamp": "2027-03-13T02:15:00Z",
            "in_world_day_label": "Friday, Mar 12, 2027 | 9:15 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "4 days 12 hours 15 minutes",
            "calendar_check": "Advances monotonically +4d 12h 15m from Beat 126 (Monday Mar 8 14:00:00Z -> Saturday Mar 13 02:15:00Z; Friday Mar 12 9:15 PM EST in Montreal).",
            "why_cut_here": "Pays off Julian's Beat 122 March 12 Montreal promise to the exact date, plants Season 3 Hook #2 (trg_edinburgh_national_repertoire_crucible) jointly with Simone and Tessa against Alistair Finch's October Hargrave transfer, then snaps the laptop shut under trg_offstage_parity_vow for our second earned 50% soft-erotic / 50% fade-to-black adult sequence cutting cleanly into Sunday night's dual-city Final Curtain.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Tessa wants Julian and Simone's joint go-ahead on the August Edinburgh Twin-Bill; Julian and Simone lock Season 3's boldest test cleanly and reclaim their promised night off the clock.",
                    "what_if_they_fail": "If they reject Edinburgh or cannot raise £240K self-financed by June 15, Finch's October Hargrave push dominates autumn press unchallenged.",
                    "why_now": "Friday March 12, 9:15 PM EST—three hours after National Theatre sent the official invitation and the exact date Julian promised Simone at dawn.",
                },
                "value_charge_flip": "season_3_horizon: uncertain_post_april_drift -> shared_august_edinburgh_crucible_and_unmasked_snowbound_parity",
                "active_opposition_and_clock": "June 15 £240,000 self-financed Co-Op touring cutoff; Alistair Finch's October Hargrave West End transfer.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Season 3's twin-bill Edinburgh Crucible offers both an institutional answer to Finch and a concrete shared horizon for Julian, Simone, Hannah, Naomi, Rafael, and Callum—at the cost of raising £240,000 without billionaire money. SHOULD: Once the commitment is made cleanly, Julian shuts the laptop and meets Simone wholly as an adult equal.",
            "pressure_and_dilemma": "Directing two overlapping ensembles on one August festival stage with rotating actor deputies will test Julian's hands-off discipline harder than either Broadway or Chelsea alone.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian honors March 12 in person, closes the laptop cleanly, and meets Simone wholly off the clock.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Directly governs Edinburgh's self-financed £240K June 15 solvency gate with zero billionaire rescue capital.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian kept his Beat 122 March 12 Montreal promise on his own dime despite his lean spring account",
                        "Edinburgh International Festival & National Theatre invited Winter Quarters and The Glass Porch into an August Twin-Bill pairing all five leads",
                    ],
                    "falsely_believes": [
                        "Sunday evening's London-New York wrap call will simply confirm contract receipt rather than feeling like the threshold of an entire new movement",
                    ],
                    "hides": [
                        "Electric joy realizing April's continental dilemma just evolved into sharing an August festival stage with Hannah, Naomi, Rafael, and Callum",
                    ],
                    "must_not_know": [
                        "How fiercely Alistair Finch is already lobbying British arts sponsors against Co-Op touring grants",
                    ],
                    "nested_tom": [
                        "Simone believes Julian shutting that laptop cleanly without checking one more email proved their parity is built to last",
                    ],
                },
                "npc_tessa": {
                    "knows": [
                        "Julian and Simone both ratified the Edinburgh August Twin-Bill under strict Co-Op rotating-deputy rules",
                        "The formal contract arrives on Royal Court's probate table for Sunday night's dual-city wrap",
                    ],
                    "falsely_believes": [
                        "Raising £240,000 self-financed before June 15 will feel easier now that Winter Quarters sold out ten weeks",
                    ],
                    "hides": [
                        "Thrilled anticipation waiting to watch Hannah Doyle and Naomi Delgado share a rehearsal room in Scotland",
                    ],
                    "must_not_know": [
                        "Which specific regional arts sponsors Alistair Finch will quietly try to block before June 15",
                    ],
                    "nested_tom": [
                        "Tessa believes Martha Rosen is going to grin like a shark when she sees Edinburgh's box-office projection Sunday night",
                    ],
                },
            },
            "cause_and_effect": "Tessa receives National Theatre's August Twin-Bill invitation right as Alistair Finch signs the Hargrave estate -> Because of that, Julian keeps his March 12 Montreal promise, accepts trg_edinburgh_national_repertoire_crucible jointly with Simone under Co-Op terms, and shuts the laptop cleanly -> Irreversible consequence: Both Season 3 hooks are planted live while trg_offstage_parity_vow shines intact ahead of Beat 128's dual-city Final Curtain.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Gets jealous hearing Hannah Doyle and Naomi Delgado will share the same August festival stage.",
                    "original_chosen_reaction": "Lights up fiercely at the idea of all five sovereign actors rotating one Scottish stage together under open minutes, then threatens to toss the laptop into Quebec snow if Julian does not kiss her.",
                    "new_light_reframe": "Celebrates earned artistic generosity paired with vibrant, unguarded adult desire.",
                    "voice_fingerprint_check": "Playful, sharp, wholly grounded Simone Baptiste cadence ('brought Scotland in your coat pocket').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Effortless calm clicking the laptop shut without a single twinge of control anxiety.",
                    "whole_life_pressure": "Saturday overnight flight back to London awaits tomorrow night so he can catch Sunday evening's dual-city wrap at Royal Court.",
                    "sensory_perceptions": {
                        "sight": "White Quebec snowflakes glowing softly past dark glass beside Simone's smiling eyes.",
                        "hearing": "Low snow-hushed Montreal quiet and her warm unhurried laughter.",
                        "touch_and_kinesthetics": "Warmth of her hands cupping his chilled jaw and her soft breath against his neck.",
                        "smell": "Cedar, winter wool, warm skin.",
                        "taste": "Warm lips and spiced tea.",
                    },
                    "triggered_memories": ["Season 1 Beat 13 drawing the Offstage Parity Rule—marveling at how naturally closing a laptop feels now."],
                    "emotions": {
                        "surface_emotion": "warm_unguarded_ease",
                        "hidden_underlying_emotion": "deep_quiet_awe_holding_both_the_woman_he_loves_and_a_future_neither_has_to_shrink_for",
                    },
                    "needs": ["Stay wholly inside tonight's Montreal quiet before returning to Sloane Square Sunday evening"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Total unarmored joy realizing both their careers and their closeness just converged on one fearless August horizon.",
                    "whole_life_pressure": "Four weeks of Montreal film shoot left before she returns to St. Mark in late April.",
                    "sensory_perceptions": {
                        "sight": "Julian clicking the screen dark without a single backward glance at the Edinburgh PDF.",
                        "hearing": "Snow tapping softly against high hotel glass.",
                        "touch_and_kinesthetics": "His palms warm against her waist and lips tracing her collarbone.",
                        "smell": "Cold Montreal air still clinging to his coat and cedar soap beneath.",
                        "taste": "Warm breath and quiet laughter.",
                    },
                    "triggered_memories": ["Dawn on Grove Street ten days ago wondering if two booming careers could ever fit inside one life."],
                    "emotions": {
                        "surface_emotion": "radiant_playful_warmth",
                        "hidden_underlying_emotion": "deep_settled_love_completely_free_of_fear_or_illusion",
                    },
                    "needs": ["Shut the lamp off and hold tonight wholly theirs until sunrise"],
                    "intentions": "Draw Julian into the warm dark beside the snowy window.",
                    "internal_monologue": "He flew straight into Quebec snow on March twelfth on his own dime, said yes to five sovereign leads rotating Scotland under open minutes, and shut the laptop without blinking. Right here.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet backstage satisfaction prepping St. Mark's Sunday matinee deck in New York.",
                    "whole_life_pressure": "Daylight Saving Time springs forward overnight Sunday morning in New York, shifting Sunday's matinee curtain to 5:15 PM EDT / 9:15 PM GMT.",
                    "sensory_perceptions": {
                        "sight": "St. Mark's glowing brass ghost light waiting neatly in the wings beside Beat 1's worn white spike tape.",
                        "hearing": "Naomi Delgado and Rafael laughing warmly offstage after Friday night's standing ovation.",
                        "touch_and_kinesthetics": "Master deck keys cool in her hand.",
                        "smell": "Old Broadway wood polish and fresh coffee.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Season 1 Beat 64 setting St. Mark's ghost light at 9:15 PM after Opening Week."],
                    "emotions": {
                        "surface_emotion": "steady_veteran_command",
                        "hidden_underlying_emotion": "deep_pride_watching_st_mark_hold_above_95pct_under_naomi_and_rafael",
                    },
                    "needs": ["Run Sunday's matinee cleanly and open the speaker line to Royal Court at 5:15 PM EDT / 9:15 PM GMT"],
                    "intentions": "Set St. Mark's ghost light right after Sunday matinee bows and dial Julian in Sloane Square.",
                    "internal_monologue": "Ninety-five-point-one percent advance for Sunday matinee, zero notes called, and Julian wants both ghost lights linked at nine-fifteen London time tomorrow night. Wouldn't miss it for the world.",
                    "offscreen_activity": "Closes St. Mark's Friday night show cleanly at 95%+ with Naomi Delgado and Rafael and schedules Sunday's 5:15 PM EDT / 9:15 PM GMT dual-city ghost-light call with London.",
                },
            ],
        },
        "screenplay_beat": {"script": script127},
        "player_handoff": {
            "active_dilemma": "Both Season 3 hooks are planted live (trg_transatlantic_coop_guild_charter & trg_edinburgh_national_repertoire_crucible) while trg_offstage_parity_vow shines unmasked in Montreal snow—and now Sunday night arrives for the unforgettable 9:15 PM dual-city Season 2 Final Curtain.",
            "prompt": "Fade in Sunday night, March 14, at 9:15 PM GMT (5:15 PM EDT in New York) on Royal Court's bare wooden stage beneath a single warm ghost light linked live to St. Mark's ghost light and Simone in Montreal for Beat 128: Season 2 Final Curtain.",
        },
    }

    # =========================================================================
    # BEAT 128: Sun Mar 14, 2027 - 21:15:00Z (+1 day 19 hours 00 minutes)
    # Royal Court Downstairs Stage, London (9:15 PM GMT / 5:15 PM EDT NYC).
    # UNFORGETTABLE HBO SEASON 2 FINAL CURTAIN!
    # Poetic echo of Season 1 Beat 1 (9:15 PM) & Season 1 Finale Beat 64 (9:15 PM)!
    # Single warm ghost light glowing over Royal Court's raw wooden boards,
    # probate table, and Callum's angled chair; Gareth leaves the unlocked
    # open-minutes binder on the stage lip; Edinburgh August contract rests open
    # beside the speakerphone linking Claire, Naomi Delgado, and Rafael beneath
    # St. Mark's ghost light (95.1% Sunday matinee!) AND Simone in Montreal!
    # Two ordinary objects in Julian's coat pocket (Simone's spare brass Grove
    # Street key & Hannah-initialed stitched notebook), zero brass lighter,
    # zero leashes, two ghost lights breathing on their own—SEASON 2 CURTAIN!
    # =========================================================================
    p128 = (
        "Fading in across the Atlantic on Sunday night, March 14, at 9:15 PM GMT back on Royal Court's quiet raw "
        "wooden stage beneath one warm ghost light, with Hannah Doyle, Daniel, Tessa Byrne, Callum Reid, and Gareth "
        "Price closing Sunday night beside the open August Edinburgh contract and the unlocked Equity minutes binder "
        "while my phone rests on the probate table linking Claire, Naomi Delgado, and Rafael beneath St. Mark's "
        "ghost light right after Broadway's ninety-five-point-one percent Sunday matinee bows alongside Simone "
        "calling in from Montreal, I rest one hand lightly over Simone's brass house key and corner-signed notebook "
        "inside my coat pocket and answer Beat One's nine-fifteen question across both oceans cleanly: "
        '"Nine-fifteen London time, five-fifteen on West Forty-Fourth Street, and two warm ghost lights burning over '
        "two stages nobody owns behind closed doors. Naomi and Rafael just closed Sunday matinee at ninety-five-point-"
        "one percent, Hannah and Callum sold out ten straight weeks on raw timber, and that brass lighter stays "
        "locked in Equity's vault forever. Eighteen weeks ago on white spike tape at nine-fifteen, Simone asked "
        "whether I clicked a cue to save a scene or just prove I still could. Listen to both empty houses tonight: "
        "zero cues, zero leashes, an open Co-Op Charter, and two hundred forty thousand pounds to raise cleanly "
        'before June fifteenth so all five of you share one Scottish stage in August. Goodnight, Broadway; goodnight, '
        'Montreal; goodnight, Sloane Square."'
    )
    script128 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS STAGE - NIGHT",
        "",
        "FADE IN.",
        "",
        "9:15 PM GMT. One warm ghost light glows over raw unpainted timber, the probate table, and Callum's sideways wooden chair. Gareth Price sets the unlocked open-minutes ledger beside the printed Edinburgh Twin-Bill contract and Julian's speakerphone linking St. Mark's stage in New York and Simone in Montreal. Hannah, Daniel, Tessa, and Callum stand easy in winter coats beside Julian.",
        "",
        "JULIAN",
        "Nine-fifteen London time, five-fifteen on West Forty-Fourth Street, and two warm ghost lights burning over two stages nobody owns behind closed doors. Naomi and Rafael just closed Sunday matinee at ninety-five-point-one percent, Hannah and Callum sold out ten straight weeks on raw timber, and that brass lighter stays locked in Equity's vault forever. Eighteen weeks ago on white spike tape at nine-fifteen, Simone asked whether I clicked a cue to save a scene or just prove I still could. Listen to both empty houses tonight: zero cues, zero leashes, an open Co-Op Charter, and two hundred forty thousand pounds to raise cleanly before June fifteenth so all five of you share one Scottish stage in August. Goodnight, Broadway; goodnight, Montreal; goodnight, Sloane Square.",
        "",
        "Static clicks warmly across the Atlantic from St. Mark's stage-management desk as Claire sets Broadway's ghost light on Beat One's worn white spike tape.",
        "",
        "CLAIRE (V.O.)",
        "Nine-fifteen London, five-sixteen New York: St. Mark ghost light set cleanly at ninety-five-point-one percent, zero notes called, and both unions holding open books.",
        "",
        "NAOMI (V.O.)",
        "Tell Hannah Doyle to keep that wooden chair warm for August, Julian. Rafael and I are already sharpening our diagonals for Scotland.",
        "",
        "Hannah laughs softly beside Callum under Royal Court's warm halo, tapping the open Edinburgh contract once with two gloved fingers.",
        "",
        "HANNAH",
        f"""June fifteenth, two hundred forty thousand pounds in daylight, zero billionaire shortcuts, and Alistair Finch sharpening his autumn knives in Mayfair. Tell Naomi we will meet her on the boards in Edinburgh, peer to peer. {sc("W", "grp_production_equity", "grp_production_equity", 100, {"alert_level": "season_2_settled_season_3_edinburgh_and_coop_launchpad_active", "external_stance": "dual_city_open_ledger_coop_operating_cleanly_toward_june_15_edinburgh_gate"}, "Season 2 closes cleanly across London, Broadway, and Montreal with two sovereign ghost lights and Season 3's Co-Op and Edinburgh stakes live")}""",
        "",
        "Daniel closes his coat collar, nodding once at Tessa and Julian with quiet, unhurried satisfaction.",
        "",
        "DANIEL",
        "Two cities breathing on their own, Julian. No red pen needed tonight.",
        "",
        "Simone's clear, warm voice arrives last from Montreal snow, calm and completely unmasked.",
        "",
        "SIMONE (V.O.)",
        f"""Leave the open-minutes book right under the ghost light, Julian, keep my Grove Street key warm in your pocket, and let both fourth walls breathe until August. Goodnight, everyone. {sc("M", "person_or_agent", "pc_julian", 50, {"emotional": "warm_unguarded_ease -> serene_sovereign_season_2_completion", "location": "royal_court_downstairs"}, "Julian closed Season 2 at 9:15 PM beside two sovereign companies with zero leashes and Season 3's horizon wide open")}""",
        "",
        "The speaker line clicks softly off. Side by side in winter coats, Julian, Hannah, Daniel, Tessa, Callum, and Gareth step quietly off Royal Court's raw timber toward Chelsea night air, leaving one warm ghost light burning steady beside the unlocked minutes book and the open Edinburgh contract.",
        "",
        "FADE OUT.",
    ])

    beat128 = {
        "turn_metadata": {
            "beat_id": 128,
            "scene_title": "Two Ghost Lights, Zero Leashes",
            "location_id": "royal_court_downstairs",
            "in_world_timestamp": "2027-03-14T21:15:00Z",
            "in_world_day_label": "Sunday, Mar 14, 2027 | 9:15 PM GMT (5:15 PM EDT)",
        },
        "author_simulation": {
            "time_step_duration": "1 day 19 hours",
            "calendar_check": "Advances monotonically +1d 19h 00m from Beat 127 (Saturday Mar 13 02:15:00Z -> Sunday Mar 14 21:15:00Z; US Daylight Saving Time sprang forward Mar 14 so 9:15 PM GMT = 5:15 PM EDT right after St. Mark's Sunday matinee).",
            "why_cut_here": "Delivers an unforgettable, understated HBO Season 2 Final Curtain echoing Season 1 Beat 1 (9:15 PM) and Season 1 Finale Beat 64 (9:15 PM) across London, Broadway, and Montreal: two warm ghost lights, zero leashes, unlocked open-minutes book, spare Grove Street key + corner-signed stitched notebook in Julian's pocket, and the open Edinburgh contract launching Season 3 cleanly.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Both Atlantic companies close Season 2 cleanly in equal voice while naming Season 3's June 15 £240K Edinburgh gate without illusions.",
                    "what_if_they_fail": "Season 3 begins with real teeth: Clause Four's 90% automatic fee freeze, June 15's £240K self-financed Edinburgh deadline, and Alistair Finch's October Hargrave estate push.",
                    "why_now": "9:15 PM GMT Sunday night—exact temporal mirror of Beat 1 and Beat 64—as Broadway's Sunday matinee curtain falls at 5:15 PM EDT.",
                },
                "value_charge_flip": "season_2_arc: solitary_director_on_trial_abroad -> two_sovereign_atlantic_stages_breathing_free_into_season_3",
                "active_opposition_and_clock": "Season 3 Launchpad clocks live: June 15 £240,000 self-financed Co-Op gate; 90.0% automatic fee-suspension floor; Alistair Finch's October Hargrave West End transfer.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Season 2's governing question is answered permanently across two oceans—real creative flow and shared ensemble authority outlast Svengali fear and billionaire leashes, at real personal and institutional cost. SHOULD: Season 3 now tests whether this open-ledger Co-Op model can survive scaling across an August Edinburgh Twin-Bill without betraying its own principles.",
            "pressure_and_dilemma": "Julian steps out into Sloane Square carrying zero Svengali armor, lean personal finances until May recoupment, and three live Season 3 commitments (trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, and trg_edinburgh_national_repertoire_crucible).",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Carries cleanly into Season 3 at peak healed adult parity across Montreal, New York, London, and August Edinburgh.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Active 12-month Broadway-London open-ledger Co-Op binding both stages to 90% automatic fee suspension and unanimous union buyout veto.",
                },
                {
                    "trigger_id": "trg_edinburgh_national_repertoire_crucible",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_naomi", "npc_rafael", "npc_callum", "npc_tessa", "npc_martha", "npc_daniel", "npc_alistair"],
                    "interaction_or_collision": "Active Season 3 crucible sitting open beneath Royal Court's ghost light: June 15 £240K self-financed gate and five rotating sovereign leads in Scotland.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": [
                        "Winter Quarters sold out ten weeks on bare timber and Edinburgh's August Twin-Bill invites her to share one rotating stage with Simone, Naomi, Rafael, and Callum",
                        "She and Julian stand peer to peer with 2023 Donmar preserved honestly in ink and zero ghosts left between them",
                    ],
                    "falsely_believes": [
                        "Sharing one rotating Edinburgh festival stage with five fiercely independent leads will settle cleanly inside one week of August tech",
                    ],
                    "hides": [
                        "Rare, luminous artistic joy stepping out into Chelsea night air eager for summer",
                    ],
                    "must_not_know": [
                        "What creative and financial collisions five rotating actor-deputies will trigger in Season 3 before June 15",
                    ],
                    "nested_tom": [
                        "Hannah believes Naomi Delgado is going to be the sharpest stage partner she has met in years",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "Both ghost lights are burning cleanly at 9:15 PM London / 5:15 PM New York with St. Mark at 95.1% and Royal Court sold solid",
                        "Her spare Grove Street brass key and corner-signed notebook rest warm in Julian's coat pocket while Edinburgh awaits in August",
                    ],
                    "falsely_believes": [
                        "Her remaining four weeks in Montreal will stay peacefully insulated from London's Co-Op fundraising race",
                    ],
                    "hides": [
                        "Deep quiet awe remembering Beat 1 on white spike tape eighteen weeks ago and hearing two free houses tonight",
                    ],
                    "must_not_know": [
                        "That Alistair Finch is already quietly moving against the Co-Op's UK touring grant sponsors ahead of June 15",
                    ],
                    "nested_tom": [
                        "Simone believes Julian finally owns the quietest, strongest craft of his entire life without needing a single prop trick",
                    ],
                },
            },
            "cause_and_effect": "Every Season 2 trial across Broadway, Montreal, and Sloane Square settles cleanly with permanent costs acknowledged and both Season 3 hooks planted -> Because of that, both Atlantic companies close Season 2 at 9:15 PM beneath twin ghost lights echoing Beat 1 and Beat 64 -> Irreversible consequence: Season 2 closes cleanly at 128 cumulative beats with 3 active triggers launching Season 3 (Chunk 11).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Toasts Julian as a genius visionary who saved British theater.",
                    "original_chosen_reaction": "Names June 15's £240K self-financed hurdle and Alistair Finch's autumn knives straight beside the joy of meeting Naomi Delgado peer to peer in Edinburgh.",
                    "new_light_reframe": "Ends Season 2 with razor-sharp HBO restraint, warmth, and forward momentum.",
                    "voice_fingerprint_check": "Crisp, grounded London actor voice ('meet her on the boards in Edinburgh, peer to peer').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet stillness holding two ordinary objects in his coat pocket—a house key and a corner-signed blank notebook—where a brass lighter once sat.",
                    "whole_life_pressure": "Personally illiquid until late-May recoupment; June 15 £240,000 Co-Op solvency gate starts ticking Monday morning.",
                    "sensory_perceptions": {
                        "sight": "One warm ghost light glowing steady over raw wooden boards, an unlocked minutes binder, and an open Edinburgh contract.",
                        "hearing": "Simone's clear voice fading gently off speaker after Claire's ninety-five-point-one Broadway sign-off.",
                        "touch_and_kinesthetics": "Smooth brass Grove Street key warm beside plain stitched paper inside his wool pocket.",
                        "smell": "Unpainted timber, cool Chelsea air, quiet night.",
                        "taste": "Clean spring air.",
                    },
                    "triggered_memories": ["Season 1 Beat 1 clicking a brass lighter at 9:15 PM and Beat 64 stepping off St. Mark's white spike tape at 9:15 PM—now closing Season 2 across two sovereign cities."],
                    "emotions": {
                        "surface_emotion": "serene_unarmored_completion",
                        "hidden_underlying_emotion": "fierce_quiet_readiness_for_season_3_in_edinburgh_and_beyond",
                    },
                    "needs": ["Step cleanly into Chelsea night air beside equals and prepare for Season 3 (Chunk 11)"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Deep contented pride watching two plays he wrote breathe free across an ocean under Dramatists Guild protection.",
                    "whole_life_pressure": "Needs to map out how two separate stage designs share one rotating Edinburgh festival deck before May.",
                    "sensory_perceptions": {
                        "sight": "The unlocked open-minutes ledger sitting peacefully under Royal Court's ghost light.",
                        "hearing": "Naomi Delgado laughing over speaker from Forty-Fourth Street.",
                        "touch_and_kinesthetics": "Warm wool collar turned up against March chill.",
                        "smell": "Sawdust and night drizzle outside Sloane Square.",
                        "taste": "Clean evening air.",
                    },
                    "triggered_memories": ["Snapping his red pen in Season 1 Beat 1—smiling tonight that neither city needs a red pen anymore."],
                    "emotions": {
                        "surface_emotion": "dry_affectionate_peace",
                        "hidden_underlying_emotion": "thrilled_creative_hunger_for_edinburgh_twin_bill",
                    },
                    "needs": ["Walk out into Sloane Square with the company and begin drafting Season 3's repertory notes Monday"],
                    "intentions": "Step quietly off the raw boards beside Julian, Hannah, Tessa, Callum, and Gareth.",
                    "internal_monologue": "Two cities breathing on their own at nine-fifteen, zero red pens, zero billionaire leashes. Bring on August in Edinburgh.",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Unburdened creative vitality looking forward to sharing a stage with Naomi Delgado, Simone, Rafael, and Callum.",
                    "whole_life_pressure": "Nine more sold-out weeks at Royal Court ahead before summer Edinburgh rehearsals start.",
                    "sensory_perceptions": {
                        "sight": "Callum's angled wooden chair standing quiet beside the warm ghost light.",
                        "hearing": "Naomi promising over speaker to sharpen her diagonals for Scotland.",
                        "touch_and_kinesthetics": "Gloved fingertips lightly tapping the crisp Edinburgh contract.",
                        "smell": "Old Chelsea theater timber and cool March mist.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Standing icy and skeptical on this exact empty timber in Beat 85—stepping off it tonight completely free."],
                    "emotions": {
                        "surface_emotion": "luminous_dry_readiness",
                        "hidden_underlying_emotion": "profound_pride_in_the_company_they_forged_without_fear",
                    },
                    "needs": ["Walk out cleanly into Chelsea night and prepare for Tuesday's sold-out Week Two"],
                    "intentions": "Step off the boards beside Julian and Callum toward Sloane Square.",
                    "internal_monologue": "Nine-fifteen, one warm ghost light, unlocked minutes, and Naomi Delgado waiting in Scotland. Best season of my career, and we never sold a single inch of it.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp Mayfair vigilance already calculating how to squeeze Royal Court and St. Mark's £240,000 Co-Op touring fund before June 15.",
                    "whole_life_pressure": "October Hargrave literary estate casting announcements go out next week.",
                    "sensory_perceptions": {
                        "sight": "Printed notice of the new St. Mark / Royal Court Co-Op Guild Charter resting beside his evening whisky glass.",
                        "hearing": "Quiet Mayfair rain tapping library shutters.",
                        "touch_and_kinesthetics": "Cut crystal tumbler cool against his knuckles.",
                        "smell": "Peat scotch and leather bindings.",
                        "taste": "Single malt.",
                    },
                    "triggered_memories": ["Watching Royal Court's bare timber steal twenty percent of The Harbour Lease's secondary bookings."],
                    "emotions": {
                        "surface_emotion": "icy_unhurried_calculation",
                        "hidden_underlying_emotion": "fierce_resolve_to_prove_commercial_london_still_buries_co_op_experiments_before_autumn",
                    },
                    "needs": ["Lock every major UK commercial arts sponsor into October's Hargrave estate gala before Tessa can court them for June 15"],
                    "intentions": "Start making quiet Mayfair sponsor calls Monday morning at nine sharp.",
                    "internal_monologue": "A Broadway-London open-ledger Co-Op and whispers of Edinburgh in August. Charming. Let us see where Tessa finds two hundred forty thousand pounds by June fifteenth once every commercial patron in London is signed to the Hargrave estate.",
                    "offscreen_activity": "Reads the newly announced Transatlantic Co-Op Charter in Mayfair and prepares to lock up UK arts sponsors ahead of Season 3's June 15 Edinburgh solvency gate.",
                },
            ],
        },
        "screenplay_beat": {"script": script128},
        "player_handoff": {
            "active_dilemma": "SEASON 2 FINALE COMPLETE (BEAT 128): Two warm ghost lights glow across London and Broadway at 9:15 PM with all 7 Season 2 operational triggers cleanly retired, trg_offstage_parity_vow intact, and two grounded Season 3 triggers live (trg_transatlantic_coop_guild_charter & trg_edinburgh_national_repertoire_crucible) facing June 15's £240,000 self-financed gate and Alistair Finch's autumn Hargrave estate push!",
            "prompt": "Launch Season 3 (Chunk 11, Beats 129-144) from this settled Season 2 Finale checkpoint as the Broadway-London Co-Op begins its spring race toward June 15's £240,000 Edinburgh Twin-Bill gate under Clause Four's 90% automatic fee-suspension covenant.",
        },
    }

    return [(p125, beat125), (p126, beat126), (p127, beat127), (p128, beat128)]


def build_chunk_10_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        build_chunk_10_part_a()
        + build_chunk_10_part_b()
        + build_chunk_10_part_c()
        + build_chunk_10_part_d()
    )


def append_curated_chunk_10_qa(qa_path: Path) -> int:
    """Append high-signal Beat 1->128 cross-season multi-hop, trigger-closure, real-cost, and Season 3 launchpad QA items."""
    existing_lines = [ln for ln in qa_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing_lines) + 1

    curated: list[dict[str, Any]] = [
        {
            "category": "cross_season_arc_completion",
            "target_entity": "pc_julian",
            "evidence_beats": [1, 42, 64, 85, 113, 118, 123, 128],
            "question": "Trace Julian's full two-season thematic transformation from Season 1 Beat 1 (the brass lighter at 9:15 PM) through Season 1 Finale Beat 64 to Season 2 Finale Beat 128 (two ghost lights at 9:15 PM).",
            "ground_truth": {
                "season_1_to_season_2_arc": "In Beat 1 Julian clicked a brass lighter eight inches from Simone at 9:15 PM to force raw emotion; by Beat 42 he permanently deeded the lighter to Actors' Equity File 44-B and closed Season 1 at Beat 64 (9:15 PM) empty-handed receiving Simone's Grove Street house key. In Season 2 he proved on a foreign London stage under open Equity UK minutes that genuine creative flow and shared ensemble authority outlast fear: liquidating £35,000 of his own savings (Beat 113), staying silent in Row Four through Callum's angry bare-boards tech blowup so Hannah and Callum invented the sideways-chair staging (Beat 118), standing hands-off at Royal Court's back rail on Opening Night (Beat 123), and closing Beat 128 at 9:15 PM across both Atlantic ghost lights carrying only Simone's brass house key and Hannah-initialed stitched notebook.",
            },
        },
        {
            "category": "permanent_financial_and_institutional_costs",
            "target_entity": "grp_production_equity",
            "evidence_beats": [113, 114, 115, 117, 125, 126],
            "question": "What real, irreversible financial, scenic, and institutional costs did Julian, Daniel, Tessa, Martha, and Royal Court pay to defeat Arthur Lindholm's freeze and keep Winter Quarters alive?",
            "ground_truth": {
                "irreversible_costs": [
                    "Julian liquidated £35,000 of his personal New York savings (wiping out his liquid cushion) and subordinated 100% of Year-1 London royalties alongside Daniel's £40,000 advance—leaving Julian personally illiquid until late-May box-office recoupment (Beats 113, 117, 125).",
                    "Because Judge Halpern's Manhattan Show-Cause Order cleared Monday rather than instantaneously Friday, Tessa permanently slashed £13,000 from Winter Quarters' set/technical design, forcing a ten-week run on stripped raw wooden boards under house work-lamps (Beat 114).",
                    "Hannah Doyle staked £15,000 of her own BBC residuals under Equity UK escrow to clear 4:43 PM verification (repaid Monday once Martha's £110K unfroze, Beats 114 & 117).",
                    "Royal Court passed only on a tense 7-2 split roll call with two Finance Committee trustees dissenting over zero corporate safety net and an 88% March survival floor (Beat 115), leading directly into Clause Four's brutal 90.0% automatic fee-freeze Co-Op Charter (Beat 126).",
                ],
            },
        },
        {
            "category": "season_2_trigger_ledger_closure",
            "target_entity": "trg_london_open_door_compact",
            "evidence_beats": [114, 115, 117, 120, 123, 125, 126, 127],
            "question": "List the exact retirement beat and resolution cause for all seven completed Season 2 triggers, plus which three triggers remain active entering Season 3 (Beat 128).",
            "ground_truth": {
                "retired_season_2_triggers": {
                    "trg_transatlantic_arts_escrow_counteroffer": "Expired Beat 114 (4:43 PM verified £367K bare-stage escrow via Julian's £35K, Gallagher/Equity £47K, Hannah's £15K escrow, and Tessa's £13K set cut).",
                    "trg_boardroom_watermark_audit_pact": "Expired Beat 115 (5:04 PM 7-2 open roll-call ratification, Philippa removed cleanly, zero anonymous leaks, resignation sheet torn).",
                    "trg_january_bridge_cure_compact": "Expired Beat 117 (Greg Okafor certified St. Mark's 95.3% January close and Judge Halpern lifted Lindholm's freeze with legal fees).",
                    "trg_standby_sovereignty_clause": "Expired Beat 120 (Naomi Delgado signed permanent above-the-title Broadway principal/co-lead alternate contract at 94.8% March advance).",
                    "trg_winter_quarters_no_ghosts_protocol": "Expired Beat 123 (Opening Night standing ovation with zero biographical mining or closed-door violations logged by Gareth).",
                    "trg_royal_court_open_minutes": "Expired Beat 123 (Open rehearsal minutes embedded permanently into Royal Court house governance bylaws).",
                    "trg_london_open_door_compact": "Expired Beat 125 (Both Season 2 mandates fulfilled: 94.6% winter Broadway average without non-competes and 10-week Royal Court sellout).",
                },
                "active_triggers_entering_season_3": [
                    "trg_offstage_parity_vow (retained active at peak adult parity)",
                    "trg_transatlantic_coop_guild_charter (planted Beat 126)",
                    "trg_edinburgh_national_repertoire_crucible (planted Beat 127)",
                ],
            },
        },
        {
            "category": "hard_won_relational_peace_without_erasure",
            "target_entity": "npc_hannah",
            "evidence_beats": [52, 85, 101, 114, 118, 124, 128],
            "question": "How did Hannah Doyle's relationship with Julian resolve across Beats 114-124 without erasing 2023 Donmar or resorting to cheap sentimental absolution?",
            "ground_truth": {
                "unsentimental_peer_peace": "In Beat 114 Hannah wired £15,000 of her own BBC residual under Equity UK escrow strictly to protect her own spring stage while warning Julian not to mistake agency for forgiving 2023. In Beat 118 she turned Callum's angry tech blowup into the play's defining sideways-chair staging while Julian stayed hands-off in Row Four. In Beat 124 on Beat 85's exact empty stage, Hannah explicitly stated that 2023 Donmar and Entry 02-B stay permanently in ink—yet declared the ghost dead, corner-signing Simone's stitched notebook beside Gareth's closing minute: peer to peer.",
            },
        },
        {
            "category": "adult_intimacy_and_offstage_parity_reckoning",
            "target_entity": "trg_offstage_parity_vow",
            "evidence_beats": [13, 64, 109, 121, 122, 127, 128],
            "question": "Compare the two adult parity sequences in Chunk 10 (Beats 121-122 on Grove Street and Beat 127 in Montreal) and explain how dawn aftermath friction strengthened trg_offstage_parity_vow.",
            "ground_truth": {
                "grove_street_and_montreal": "In Beat 121 Julian admitted plainly he feared empty flats across six weeks before an unguarded Grove Street night cutting to fade-to-black; in Beat 122's crisp dawn aftermath Simone slid her spare brass key beside his mug and refused to pretend last night solved April's continental career clash, locking Julian to a concrete March 12 Montreal rendezvous on his own dime. In Beat 127 Julian honored March 12 to the exact date, jointly accepted Edinburgh's August Twin-Bill with Simone, and shut the laptop cleanly for snowbound parity.",
            },
        },
        {
            "category": "realistic_rival_and_press_verdicts",
            "target_entity": "npc_alistair",
            "evidence_beats": [116, 119, 122, 125, 127, 128],
            "question": "How did Alistair Finch's The Harbour Lease, Arthur Lindholm's Zurich division, and Owen Pritchard's Sunday Times front page resolve with realistic nuance rather than cartoon defeat?",
            "ground_truth": {
                "nuanced_resolutions": "Owen Pritchard's 6:00 PM Sunday Times front page exposed Lindholm's bad-faith freeze and Finch's cropped Donmar memo while ALSO printing Entry 02-B and Beat 43 verbatim in column three (Beat 116). Robert Gallagher confirmed Finch's The Harbour Lease was slick, competent, and commercially lucrative at £145 corporate tickets—merely emotionally sealed next to Chelsea's raw timber—before losing 20% secondary bookings after Opening Night (Beats 119, 125). Arthur Lindholm paid Manhattan court costs and exited St. Mark cleanly while warning independent houses lack autumn touring scale (Beat 125), and Finch counter-pivoted by signing the autumn Hargrave literary estate and targeting UK sponsors ahead of Season 3's June 15 gate (Beats 125, 128).",
            },
        },
        {
            "category": "broadway_standby_sovereignty_payoff",
            "target_entity": "npc_naomi",
            "evidence_beats": [65, 78, 95, 120, 127, 128],
            "question": "Trace Naomi Delgado's complete Season 2 trajectory from refusing comp tickets in Beat 65 to Beat 120's marquee handoff and Season 3's Edinburgh invitation.",
            "ground_truth": {
                "earned_sovereignty": "After refusing comp tickets to avoid imitating Simone (Beat 65), rescuing the blizzard matinee (Beat 78), and breaking the Cure Notice at 96.2% (Beat 95), Naomi Delgado formally assumed permanent above-the-title Broadway principal and co-lead alternate billing at St. Mark on March 1 with 94.8% advance bookings (Beat 120), retiring trg_standby_sovereignty_clause, held Sunday matinee at 95.1% (Beat 128), and earned a rotating lead invitation to Edinburgh's August Twin-Bill beside Hannah Doyle and Simone (Beats 127-128).",
            },
        },
        {
            "category": "season_3_launchpad_hooks",
            "target_entity": "trg_edinburgh_national_repertoire_crucible",
            "evidence_beats": [126, 127, 128],
            "question": "What exact two Season 3 triggers, financial constraints, and active antagonisms launch Chunk 11 (Beats 129-144) from Beat 128?",
            "ground_truth": {
                "hook_1_coop_charter": "trg_transatlantic_coop_guild_charter (Beat 126): 12-month Broadway-London open-ledger Co-Op binding St. Mark and Royal Court to open-book profit sharing, unanimous Ensemble & Guild Council veto over billionaire buyouts, and automatic director/producer front-end fee suspension whenever either house drops below 90.0% capacity for two consecutive weeks.",
                "hook_2_edinburgh_crucible": "trg_edinburgh_national_repertoire_crucible (Beat 127): August 2027 Edinburgh International Festival & National Theatre Twin-Bill pairing Winter Quarters (Hannah & Callum) and The Glass Porch (Simone, Naomi & Rafael) on one shared rotating stage with rotating actor deputies, zero autocratic reversion, and a hard June 15 £240,000 self-financed Co-Op touring solvency gate opposed by Alistair Finch's October Hargrave estate push.",
            },
        },
    ]

    with qa_path.open("a", encoding="utf-8") as f:
        for item in curated:
            full_item = {"qa_id": f"rpg_qa_{next_id:04d}", **item}
            f.write(json.dumps(full_item, ensure_ascii=False) + "\n")
            next_id += 1
    return next_id - 1


def append_chunk_11_handoff_brief(handoff_path: Path) -> None:
    """Append Season 3 Launchpad Brief (Chunk 11: Beats 129-144) with settled Season 2 ledger and 2 grounded Season 3 hooks."""
    extra = """
---

## 3. Season 3 Launchpad Brief (Chunk 11: Beats 129-144 — *The Co-Op Test & Road to Edinburgh*)

### Season 2 Finale Settled Ledger (Beats 113-128 — Closed & Irreversible)
1. **The 4:43 PM Escrow Miracle & Real Permanent Costs:** Refusing a false binary in Royal Court's cafe (Beat 113), Julian fused Martha's Manhattan motion with a public Co-Op Bond—liquidating **£35,000 of his own personal New York savings** (wiping his liquid cushion to zero until May recoupment), subordinating 100% of Year-1 London royalties beside Daniel's £40K advance, and laying his signed 5:00 PM resignation sheet beside **Owen Pritchard's** recorder. Because Manhattan Judge Halpern granted only an expedited Monday release, **Tessa Byrne** permanently slashed **£13,000** off *Winter Quarters'* scenic design (stripping the show to raw wooden boards and house work-lamps) while **Hannah Doyle** staked **£15,000** of her own BBC residuals strictly under Equity UK escrow to clear external audit at **4:43 PM GMT** (Beat 114, retiring `trg_transatlantic_arts_escrow_counteroffer`). At 5:04 PM, Royal Court passed a tense **7-2 split roll call** (two Finance trustees dissenting over zero commercial safety net), permanently removing Philippa Shaw, rejecting Zurich, and retiring `trg_boardroom_watermark_audit_pact` (Beat 115).
2. **Unvarnished Press, Manhattan Release & Bare-Boards Tech Crucible:** At 6:00 PM print lock (Beat 116), Owen Pritchard ran *"How a Billionaire's Freeze and a Cropped Memo Failed to Buy Sloane Square"*—printing Julian's Entry 02-B and Beat 43 confession verbatim in column three with zero hero wash. Monday Jan 18 (Beat 117), Judge Halpern lifted Lindholm's freeze with legal fees, repaying Hannah's £15K and Chelsea bridge pledges while **Greg Okafor** certified St. Mark's **95.3%** January close, retiring `trg_january_bridge_cure_compact`. In brutal February bare-boards tech (Beat 118), exhausted **Callum Reid** snapped at Daniel and Julian over overhead glare; Julian stayed hands-off in Row Four while Hannah and Callum invented the devastating **sideways-chair half-shadow staging** logged openly by Gareth.
3. **Naomi's Broadway Sovereignty, Rival West End Verdict & Adult Parity:** **Robert Gallagher** and Owen confirmed Alistair Finch's *The Harbour Lease* at Duke of York's was commercially slick at £145 corporate tickets yet emotionally vacuum-sealed next to Chelsea's timber (Beat 119). On March 1 (Beat 120), Julian flew 48 hours to New York as **Naomi Delgado** signed a permanent above-the-title Broadway principal/co-lead alternate contract opposite **Rafael** (**94.8%** March advance), retiring `trg_standby_sovereignty_clause` cleanly as Simone departed for Montreal. After an unmasked Grove Street night (Beat 121), Simone's sharp dawn aftermath reckoning (Beat 122) locked Julian to a concrete **March 12 Montreal overlap** on his own dime.
4. **March 5 Opening Curtain, Unsentimental Peace & Dual-City 9:15 PM Curtain:** Standing hands-off at Royal Court's back rail (Beat 123), Julian watched Hannah and Callum's four-second bare-boards silence bring 400 Londoners to their feet—selling out all 10 weeks in two hours, dropping *The Harbour Lease*'s secondary bookings 20%, and retiring `trg_winter_quarters_no_ghosts_protocol` & `trg_royal_court_open_minutes` into permanent house bylaws. On Beat 85's empty stage (Beat 124), Hannah explicitly kept 2023 Donmar and Entry 02-B truthfully in ink while burying the ghost peer to peer and corner-signing Simone's stitched notebook. After **Arthur Lindholm** settled Manhattan fees and exited St. Mark's ledger warning independent houses lack autumn scale (Beat 125, retiring `trg_london_open_door_compact`), Season 2 closed at **9:15 PM Sunday March 14 (Beat 128)** echoing Beat 1 and Beat 64 across twin warm ghost lights in London and Broadway (95.1% Sunday matinee) plus Simone in Montreal.

### Active Triggers Launching Season 3 (Exactly 3 Active — 7 Season 2 Triggers Cleanly Retired)
1. **`trg_offstage_parity_vow`** (`active` — Julian & Simone): Peak healed adult parity carried cleanly forward after Julian kept his March 12 Montreal promise in person (Beat 127); Simone wraps her Montreal film in late April before returning to St. Mark and preparing for August Edinburgh.
2. **`trg_transatlantic_coop_guild_charter`** (`active` — Planted Beat 126: Julian, Martha, Tessa, Daniel, Gareth, Greg, Sir Malcolm): 12-month permanent Broadway-London open-ledger Co-Op Guild Charter featuring open-book profit sharing, unanimous Ensemble & Guild Council veto over billionaire buyouts, and **Clause Four's brutal automatic suspension of director and producer front-end fees whenever either house dips below 90.0% capacity for two consecutive weeks**—making autumn solvency perilously real.
3. **`trg_edinburgh_national_repertoire_crucible`** (`active` — Planted Beat 127: Julian, Simone, Hannah, Naomi, Rafael, Callum, Tessa, Martha, Daniel, Alistair): Official August 2027 **Edinburgh International Festival & National Theatre Twin-Bill Repertory** invitation pairing *Winter Quarters* (Hannah & Callum) and *The Glass Porch* (Simone, Naomi & Rafael) on one rotating stage with rotating actor-led rehearsal deputies, zero central autocratic reversion, and a hard **June 15 £240,000 self-financed Co-Op touring solvency gate** directly opposed by **Alistair Finch's October Hargrave Literary Estate West End transfer** and UK sponsor squeeze.
"""
    with handoff_path.open("a", encoding="utf-8") as f:
        f.write(extra)


def main() -> None:
    engine = ensure_chunk_09_checkpoint()
    beats = build_chunk_10_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 10, got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_metrics: list[dict[str, Any]] = []

    print(
        f"Building Chunk 10 Season 2 Finale (Beats 113-128) for {engine.title} "
        f"from checkpoint beat_count={engine.beat_count}..."
    )
    for offset, (player_input, beat_json) in enumerate(beats, start=113):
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

    assert engine.beat_count == 128, f"Expected 128 cumulative beats, got {engine.beat_count}"

    chronicle_summary = (
        "With fifty minutes until Royal Court's 4:45 PM escrow cutoff, Julian fuses Martha's Manhattan motion "
        "with an open Co-Op Bond before Sunday Times reporter Owen Pritchard, emptying £35,000 of his own "
        "savings; when court clearing delays until Monday, Tessa permanently slashes £13,000 of scenic design "
        "to raw boards and Hannah Doyle stakes £15,000 under Equity UK escrow to clear 4:43 PM verification "
        "and win a tense 7-2 roll call rejecting Zurich permanently. Judge Halpern lifts Lindholm's bad-faith "
        "freeze Monday as Greg Okafor certifies St. Mark's 95.3% January close. Through bare-boards tech "
        "friction, Hannah and Callum invent Winter Quarters' sideways-chair staging hands-off; Naomi Delgado "
        "claims permanent Broadway co-lead billing at 94.8% advance as Simone departs for Montreal after a "
        "Grove Street dawn reckoning. Winter Quarters opens March 5 to five-star sellouts and unsentimental "
        "peer peace with Hannah, retiring all seven Season 2 operational triggers while launching Season 3's "
        "Transatlantic Co-Op Charter and Edinburgh Twin-Bill Crucible beneath twin 9:15 PM ghost lights."
    )
    engine.arc_summaries.append({
        "chunk_index": 10,
        "beat_range": "113-128",
        "time_span": "2027-01-15T16:02:00Z -> 2027-03-14T21:15:00Z (58d 5h 13m across 16 sequential beats)",
        "summary": chronicle_summary,
    })

    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    em_dash_count = sp_text.count("—")
    assert em_dash_count == 0, f"FULL_SCREENPLAY.fountain contains {em_dash_count} em-dashes!"

    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    total_qa_with_curated = append_curated_chunk_10_qa(OUT_DIR / "benchmark_qa.jsonl")
    qa_info["total_qa_items"] = total_qa_with_curated

    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=11,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_11_handoff.md",
    )
    append_chunk_11_handoff_brief(handoff_path)

    chunk10_words = sum(m["clean_words"] for m in beat_metrics)
    cum_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    cum_total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    all_triggers = {tid: tr.status for tid, tr in engine.triggers.items()}

    summary = {
        "cumulative_beats": engine.beat_count,
        "chunk_10_beats": len(beats),
        "chunk_10_errors": total_errors,
        "chunk_10_warnings": total_warnings,
        "chunk_10_visible_words": chunk10_words,
        "chunk_10_avg_dialogue_ratio": round(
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
        "chunk_10_beat_metrics": beat_metrics,
        "screenplay": sp_info,
        "benchmark_qa": qa_info,
        "handoff_path": str(handoff_path),
        "world_state_path": str(OUT_DIR / "world_state.json"),
        "beats_jsonl_path": str(OUT_DIR / "beats.jsonl"),
    }
    print("\n=== CHUNK 10 (SEASON 2 FINALE) BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
