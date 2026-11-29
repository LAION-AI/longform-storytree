#!/usr/bin/env python3
"""Build Chunk 16 (Beats 209-224, Season 4 Act II: The Cross-Thames Clean-Glass Front & October Fourteenth)
for Scenario 02: The Fourth Wall Rehearsal.

Resumes reproducibly from the verified Chunk 15 checkpoint (beat_count == 208,
running build_chunk_15.py first if needed), advances 16 sequential HBO-grade beats
(Beats 209-224) with monotonic ISO timestamps (2027-10-05T15:51:00Z ->
2027-10-14T17:15:00Z), validates every beat via validate_beat() asserting 0 errors,
0 warnings, 350-500 visible words, >=80% dialogue discipline, zero em-dashes, and
zero en-dashes, folds all inline W/M/N state changes, picks up LIVE on Lyttelton's
Sitka spruce deck nine minutes before Thames Broadcast's 5:00 PM cutoff with Peter
Halvorsen's unsigned Covent Garden streaming addendum, retires
trg_blind_lens_acoustic_test_protocol cleanly into permanent brass-pinned hardware
standards, plants two tightly plotted Season 4 Act II conditional triggers
(trg_cross_thames_clean_glass_union_front & trg_broadway_clause_four_winter_bridge),
honors St. Mark Broadway's brutal Week 40 89.8% Clause Four firing without cheap
miracles, elevates Beat 180's Associate Director Nadia Patel (25) inside Covent
Garden's 13-to-1 Equity ballot, stages a razor-sharp velvet stalls summit with
Alistair Finch at Duke of York's, delivers two earned consensual adult sensual
sequences under trg_offstage_parity_vow (50% non-graphic soft-erotic prose / 50%
crisp HBO fade-to-black into dawn reckoning), closes on a taut October 14 Twin
Thames Opening Night cliffhanger (Beat 224), appends a ~140-word Chunk 16 chronicle
summary to engine.arc_summaries, and exports:
  - world_state.json (224 cumulative beats)
  - beats.jsonl (224 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 224 beats, zero em-dashes, zero en-dashes)
  - benchmark_qa.jsonl (cross-season Beat 1->224 multi-hop & trigger QA)
  - chunk_17_handoff.md (Season 4 Act III handoff brief for Beats 225-240)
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
CHUNK15_SCRIPT = OUT_DIR / "build_chunk_15.py"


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


def ensure_chunk_15_checkpoint() -> RPGStateEngine:
    """Ensure OUT_DIR holds the exact Beat-208 Chunk 15 checkpoint before loading."""
    ws_path = OUT_DIR / "world_state.json"
    needs_rebuild = True
    if ws_path.exists():
        try:
            data = json.loads(ws_path.read_text(encoding="utf-8"))
            if int(data.get("beat_count", -1)) == 208:
                needs_rebuild = False
        except Exception:
            needs_rebuild = True

    if needs_rebuild:
        print("Rebuilding verified Chunk 15 checkpoint (Beats 1-208) first...")
        subprocess.run([sys.executable, str(CHUNK15_SCRIPT)], check=True)

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 208, f"Expected Chunk 15 checkpoint at beat_count==208, got {engine.beat_count}"
    return engine


def build_chunk_16_part_a() -> list[tuple[str, dict[str, Any]]]:
    """Beats 209-212: Nine Minutes to Five, Brass Pins Over Buyouts, Sixty Minutes on Waterloo Terrace, Alistair Finch at the Box Office."""

    # =========================================================================
    # BEAT 209: Tue Oct 5, 2027 - 15:51:00Z (+6m from Beat 208; 4:51 PM BST / 11:51 AM EDT)
    # National Theatre South Bank, Lyttelton Stage.
    # Live continuation nine minutes before Thames Broadcast's 5:00 PM BST cutoff.
    # Martha snaps hard across Manhattan speaker questioning why Halvorsen gets a
    # voice while St. Mark sits at 89.9%. Imogen and Priya grill Halvorsen on
    # whether Nadia Patel and his Covent Garden cast will actually hold the line.
    # Daniel names his agonizing personal price to lift his single veto on Nordic
    # Art-House's £280K Clean-Glass offer: ZERO cameras on October 14 Opening Night;
    # three full unrecorded live weeks on Scottish spruce before ONE November capture
    # night, which delays Nordic's cash wire and slams Martha's Broadway cushion.
    # =========================================================================
    p209 = (
        "Nine minutes before Thames Broadcast's five o'clock cutoff on Lyttelton's Sitka spruce deck, "
        "I keep my boots square beside Beat One's white spike tape as Martha Rosen slashes across the "
        "Manhattan monitor demanding why Peter Halvorsen, who sat in Row Six clicking a silver pen in "
        "November and led King's Theatre in August, gets a seat inside our ten-minute endowment vote "
        "while St. Mark hovers at eighty-nine-point-nine percent. Listening sharply as Imogen Adeyemi "
        "and Priya Subramanian press Halvorsen on whether Associate Director Nadia Patel and his "
        "fourteen Covent Garden actors will actually hold a union line under breach threats, and as "
        "Daniel sets his red pen beside Ewan's brass pin naming his brutal price to lift his veto, "
        "zero cameras on October fourteenth Opening Night and three full unrecorded live weeks before "
        "one November capture, I cut clean across the deadlock with four minutes left: "
        '"Stop treating Peter Halvorsen like a saint or a spy, Martha; he crossed Waterloo Bridge '
        "because Alistair Finch just handed him a zero-residual American streaming rider that guts "
        "his own Covent Garden actors. And hear Daniel's price without flinching: three unrecorded "
        "live weeks before one brass-pinned November capture means Nordic Art-House's two hundred "
        "eighty thousand will NOT clear before Sunday's Broadway close, leaving St. Mark staring "
        "straight at Clause Four's cliff. Four minutes to five o'clock, everybody: nobody signs a "
        'flat buyout to save my Broadway fee. Call the unanimous roll right now."'
    )
    script209 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON STAGE - LATE AFTERNOON",
        "",
        "4:51 PM BST / 11:51 AM EDT. Nine minutes to five. Peter Halvorsen stands ten feet off Beat 1's white spike tape holding his unsigned Covent Garden rider as Martha Rosen cuts sharply across the Manhattan monitor.",
        "",
        "MARTHA (ON SCREEN)",
        f"""Wait one bloody minute! Last November Peter Halvorsen sat in Row Six clicking a silver pen during Act Two, and two months ago he opened King's Theatre four blocks from us! Now St. Mark sits at eighty-nine-point-nine percent, Thames Broadcast's four hundred fifty thousand expires in eight minutes, and we are taking union sermons from Alistair Finch's own director?! {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "desperate_fiduciary_collision_with_unions -> razor_blunt_cross_thames_hostility"}, "Martha snapped across Manhattan speaker challenging Halvorsen's sudden presence nine minutes before 5:00 PM")}""",
        "",
        "HALVORSEN",
        "Fair memory, Martha; I deserved that shot. I did not walk across Waterloo Bridge asking for absolution or a seat on your board. Alistair's solicitors threatened me with breach action at ten AM because I refused to sign away perpetual streaming residuals for Nadia Patel and fourteen Covent Garden actors. I am offering Priya Subramanian two London houses instead of one.",
        "",
        "IMOGEN",
        "Fine words on our spruce, Peter, yet answer straight: if Finch threatens to fire you before supper, do Nadia Patel and your fourteen actors hold the line with you, or do you leave us standing alone at five-oh-one?",
        "",
        "HALVORSEN",
        "Nadia is polling our green room under Equity UK rules right now. Three commercial leads are terrified of being blackballed; eleven are already furious. Nobody here gets a clean promise without bruises, Imogen.",
        "",
        "Daniel lowers his red pen flat beside Ewan MacAllister's machined brass focus-lock pin, voice quiet and unyielding.",
        "",
        "DANIEL",
        f"""Listen to my exact price before five o'clock strikes, Julian and Martha. Wide Lens One shook me, and Imogen backing Priya moved me more than I expected. I will lift my single veto on Nordic Art-House's two hundred eighty thousand ONLY on one iron line: zero cameras inside this room on October fourteenth Opening Night. Both plays breathe wholly unrecorded on Scottish spruce for three live weeks, then ONE brass-pinned capture night in November. {sc("M", "person_or_agent", "npc_daniel", 50, {"emotional": "incandescent_caught_red_handed_vindication -> austere_costed_compromise", "cognitive_beliefs": "Committed to lifting his single veto only if Opening Night Oct 14 stays strictly unrecorded for three live weeks"}, "Daniel set his three-week unrecorded live-first condition beside Ewan's brass focus-lock pin")}""",
        "",
        "MARTHA (ON SCREEN)",
        "Three live weeks?! Daniel, delaying capture to November means Nordic's wire misses Sunday's Week Forty Broadway close! You are locking Julian and me straight into Clause Four!",
        "",
        "JULIAN",
        f"""Stop treating Peter Halvorsen like a saint or a spy, Martha; he crossed Waterloo Bridge because Alistair Finch just handed him a zero-residual American streaming rider that guts his own Covent Garden actors. And hear Daniel's price without flinching: three unrecorded live weeks before one brass-pinned November capture means Nordic Art-House's two hundred eighty thousand will NOT clear before Sunday's Broadway close, leaving St. Mark staring straight at Clause Four's cliff. Four minutes to five o'clock, everybody: nobody signs a flat buyout to save my Broadway fee. Call the unanimous roll right now. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "razor_season_4_act_1_cliffhanger_command -> steady_costed_coalition_resolve"}, "Julian refused to hide the Broadway cost of Daniel's three-week unrecorded gate and called the 4:56 PM roll")}""",
        "",
        "PRIYA",
        "Four minutes to five sharp, Gareth. Open Equity UK and US roll call on Thames Broadcast versus Cross-Thames Clean-Glass.",
    ])

    beat209 = {
        "turn_metadata": {
            "beat_id": 209,
            "scene_title": "Nine Minutes to Five: Daniel's Price",
            "location_id": "loc_lyttelton_stage",
            "in_world_timestamp": "2027-10-05T15:51:00Z",
            "in_world_day_label": "Tuesday, Oct 05, 2027 | 4:51 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "6 minutes",
            "calendar_check": "Advances monotonically +6m from Beat 208 (Tue Oct 5 15:45:00Z -> 15:51:00Z; 4:51 PM BST London / 11:51 AM EDT NYC). 9 minutes remain before Thames Broadcast's 5:00 PM BST cutoff.",
            "why_cut_here": "Picks up live on Lyttelton's spruce deck with zero hand-waving, forcing real friction between Martha's Broadway survival dread, Halvorsen's bruised Covent Garden reality, and Daniel's costly three-week unrecorded Opening Night price right before 5:00 PM strikes.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Martha wants immediate £450K endowment relief before Sunday's Broadway close; Daniel wants three unrecorded live weeks before any brass-pinned capture; Halvorsen wants Priya and South Bank to build a two-house residual front.",
                    "what_if_they_fail": "Thames Broadcast expires at 5:00 PM with a shattered coalition and Alistair Finch locks zero-residual streaming across the West End.",
                    "why_now": "4:51 PM BST, nine minutes before Thames Broadcast's immovable 5:00 PM deadline.",
                },
                "value_charge_flip": "coalition_hope: exhilarating -> brutally_costed_across_manhattan_and_london",
                "active_opposition_and_clock": "9 minutes to Thames Broadcast 5:00 PM BST cutoff; St. Mark hovering at 89.9% under Week One Clause Four Strike; Finch's 6:00 PM breach threat hanging over Halvorsen.",
                "someone_behaves_badly": "Martha Rosen cuts sharply across the transatlantic link attacking Halvorsen's Beat 45 Row Six history and lashing out at Daniel for delaying Nordic's wire past Week 40.",
            },
            "core_problem": "IS: Forming a clean cross-Thames coalition costs £170,000 immediately and delays Nordic's £280K wire past Sunday's 89.9% Broadway cliff. SHOULD: Every partner accept the real price in daylight rather than buying fake unanimity.",
            "pressure_and_dilemma": "Accepting Daniel's 3-week unrecorded live gate and rejecting Thames Broadcast's £450K saves union residuals and live Opening Night purity at the direct expense of leaving Martha and Julian exposed to Clause Four in Manhattan.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Onstage governance stays strictly open-ledger with zero private cues between Julian and Simone.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "St. Mark at 89.9% after Week 39's 89.7% Strike collides head-on with Daniel's three-week wire delay.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "October 14 Opening Night stays strictly unrecorded on Scottish spruce under Daniel's condition, keeping live theatrical rivalry across the Thames sharp.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Four minutes remain before Thames Broadcast's £450K expires; Daniel offers to lift his veto solely for a November brass-pinned Nordic capture.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "Imogen Adeyemi exercises full fifth co-lead skepticism, testing Halvorsen directly on Covent Garden cast solidarity before casting her equal vote.",
                },
                {
                    "trigger_id": "trg_blind_lens_acoustic_test_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_clive", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_priya", "npc_martha", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Sept 28's 15.4 dB wool-baffled test and Ewan's brass focus-lock pins serve as the exact physical proof letting Daniel drop his absolute ban without compromising live air.",
                },
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": [
                        "Peter Halvorsen crossed Waterloo Bridge with an unsigned Covent Garden zero-residual streaming addendum",
                        "Daniel demands three unrecorded live weeks starting Oct 14, delaying Nordic's £280K wire past Week 40's Sunday close",
                    ],
                    "falsely_believes": [
                        "Daniel still underestimates how fast St. Mark could bleed out if Week 40 misses 90.0%",
                    ],
                    "hides": [
                        "Bitter exhaustion knowing Julian is about to absorb zero Broadway fees beside her without flinching",
                    ],
                    "must_not_know": [
                        "That Alistair Finch's Covent Garden solicitors are already drafting a 60-minute breach notice that will hit Halvorsen's phone at 5:04 PM",
                    ],
                    "nested_tom": [
                        "Martha believes Julian knows she is speaking out of real responsibility for forty Broadway union jobs rather than greed",
                    ],
                },
                "npc_halvorsen": {
                    "knows": [
                        "Daniel has NOT blindly said yes to cameras and demands three unrecorded live weeks before any November brass-pinned shoot",
                        "Nadia Patel is polling Duke of York's fourteen actors under Equity UK rules right now, with three leads scared of Finch's blackballing",
                    ],
                    "falsely_believes": [
                        "Alistair Finch will not discover his South Bank crossing until tomorrow morning",
                    ],
                    "hides": [
                        "Sharp admiration hearing Imogen Adeyemi grill him with zero deference",
                    ],
                    "must_not_know": [
                        "That a Covent Garden stage-door runner spotted him crossing Waterloo Bridge and already tipped Finch's office",
                    ],
                    "nested_tom": [
                        "Halvorsen believes Daniel's three-week unrecorded rule actually makes a two-house Clean-Glass stand even harder for Finch to paint as a publicity stunt",
                    ],
                },
            },
            "cause_and_effect": "Beat 208's arrival of Peter Halvorsen ten minutes before 5:00 PM -> Because of that, Martha attacks the Broadway cost, Imogen tests Covent Garden cast resolve, and Daniel names his costly three-week unrecorded Opening Night price -> Irreversible consequence: the company enters the 5:00 PM unanimous roll call with zero illusions about what rejecting £450K costs.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Drops his veto completely out of sudden solidarity and welcomes cameras on Opening Night.",
                    "original_chosen_reaction": "Concedes brass-pinned wide glass ONLY after three full unrecorded live weeks on Scottish spruce, deliberately accepting the financial collision with Martha's Week 40 Broadway deadline.",
                    "new_light_reframe": "Proves compromise between principled adults still leaves real blood on the ledger.",
                    "voice_fingerprint_check": "Taut playwright precision anchoring text and silence ('Both plays breathe wholly unrecorded on Scottish spruce for three live weeks').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed steadiness refusing to gloss over Martha's Broadway pain just because Halvorsen's crossing feels historic.",
                    "whole_life_pressure": "Four minutes until 5:00 PM BST; St. Mark sitting at 89.9% with his own Broadway fees on the line.",
                    "sensory_perceptions": {
                        "sight": "Daniel's red pen resting motionless beside Ewan's bright machined brass focus-lock pin on Sitka spruce.",
                        "hearing": "Martha's rasped Manhattan urgency cracking off Lyttelton's concrete back wall.",
                        "touch_and_kinesthetics": "Cool spruce beneath his boots; empty coat pockets.",
                        "smell": "Kiln-dried Sitka spruce and cold coffee.",
                        "taste": "Dry mouth from talking all afternoon.",
                    },
                    "triggered_memories": ["Beat 126 signing Clause Four knowing producer and director fees freeze first when ticket weather turns."],
                    "emotions": {
                        "surface_emotion": "steady_costed_coalition_resolve",
                        "hidden_underlying_emotion": "fierce_protective_loyalty_toward_both_marthas_broadway_crew_and_priyas_union_line",
                    },
                    "needs": ["Hold the unanimous roll call cleanly before 5:00 PM strikes without bullying Martha or Daniel"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Deep ache between protecting an unrecorded opening night and watching Martha face winter alone.",
                    "whole_life_pressure": "Final script lock for Lyttelton programmes prints Thursday morning.",
                    "sensory_perceptions": {
                        "sight": "Ewan's gleaming brass focus-lock pin sitting beside his worn red pen.",
                        "hearing": "Martha shouting across five time zones about Week Forty.",
                        "touch_and_kinesthetics": "Cold brass edge against his thumb.",
                        "smell": "Resin timber and autumn river draft.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Beat 191 slamming his palm on Folder Two in Edinburgh swearing cameras turn breath into glass."],
                    "emotions": {
                        "surface_emotion": "austere_costed_compromise",
                        "hidden_underlying_emotion": "quiet_guilt_knowing_his_three_week_gate_hurts_martha_this_sunday",
                    },
                    "needs": ["Preserve three unrecorded live weeks on Scottish spruce while honoring Imogen's working-class cinema vision"],
                    "intentions": "Hold firm on three unrecorded weeks and sign only if every actor and union accepts the exact cost.",
                    "internal_monologue": "Martha hates me right now and she has half a right to. Still, if cameras roll on Opening Night October fourteenth, the play never lives once without glass watching it.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nadia_patel",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp twenty-five-year-old nerve balancing her first paid West End Associate credit against genuine loyalty to her actors.",
                    "whole_life_pressure": "Rent due on her Brixton flat share Friday; three senior Covent Garden actors asking what happens if Finch sues them.",
                    "sensory_perceptions": {
                        "sight": "Fourteen Duke of York's cast members crowded around a battered tea urn in Covent Garden.",
                        "hearing": "Low anxious argument over Alistair Finch's US streaming memo.",
                        "touch_and_kinesthetics": "Eleven signed lines on a lined Equity UK sheet trembling slightly in her dry grip.",
                        "smell": "Old velvet dust and instant coffee.",
                        "taste": "Mint lozenge.",
                    },
                    "triggered_memories": ["Beat 180 stepping onto Royal Court's raw timber and carrying Daniel's three-count silence back to Covent Garden."],
                    "emotions": {
                        "surface_emotion": "crisp_organized_grit",
                        "hidden_underlying_emotion": "sharp_fear_that_crossing_alistair_finch_might_end_her_west_end_career_before_october_fourteen",
                    },
                    "needs": ["Carry the verified Covent Garden cast signatures straight across Waterloo Bridge to Priya and Peter"],
                    "intentions": "Finish the green-room poll honestly without coercing the three reluctant leads, then walk straight to South Bank.",
                    "internal_monologue": "Eleven signatures out of fourteen, and three terrified leads refusing to touch ink. Peter crossed the river on nerve; now I walk across with the honest count.",
                    "offscreen_activity": "Polls Duke of York's fourteen actors in Covent Garden under Equity UK rules, collecting eleven signatures while three commercial leads withhold theirs out of fear of blackballing.",
                },
            ],
        },
        "screenplay_beat": {"script": script209},
        "player_handoff": {
            "active_dilemma": "Four minutes remain until Thames Broadcast's 5:00 PM BST £450K cutoff: Daniel's three-week unrecorded live-first gate preserves Oct 14 yet delays Nordic's £280K wire past Sunday's 89.9% Broadway close, while Peter Halvorsen stands ready to sign a two-house Clean-Glass standard.",
            "prompt": "Advance nine minutes to 5:00 PM BST on Lyttelton's spruce deck to execute the irreversible roll call, retire the Sept 28 Acoustic Test Protocol into permanent brass-pinned specs, and plant the Cross-Thames Clean-Glass Front.",
        },
    }

    # =========================================================================
    # BEAT 210: Tue Oct 5, 2027 - 16:00:00Z (+9m from Beat 209; 5:00 PM BST / 12:00 PM EDT)
    # National Theatre South Bank, Lyttelton Stage.
    # 5:00 PM BST strikes! Thames Broadcast's £450K flat buyout dies irreversibly.
    # Unanimous rejection logged (Martha logs a stark abstention-in-protest without
    # breaking the union line).
    # RETIRES trg_blind_lens_acoustic_test_protocol (expired_explicitly -> converted
    # into permanent hardware standards: <=18.0 dB baffles + Ewan's brass lock pins).
    # PLANTS NEW TRIGGER #1: trg_cross_thames_clean_glass_union_front!
    # At 5:04 PM, Alistair Finch's Covent Garden solicitors hit Halvorsen's phone with
    # a 60-minute formal breach demand threatening £180,000 streaming damages!
    # =========================================================================
    p210 = (
        "At five o'clock sharp on Claire's glowing deck clock, as Thames Broadcast's four-hundred-fifty-"
        "thousand-pound flat buyout dies permanently on the record with all five leads, Daniel, Claire, "
        "Tessa, Harriet, and both Equity unions voting no while Martha Rosen logs a blunt protest "
        "abstention over our Broadway cushion without breaking solidarity, I lift Ewan MacAllister's "
        "machined brass focus-lock pin cleanly onto Gareth Price's open ledger beside Clive Henshaw's "
        "Nordic Art-House rider and Peter Halvorsen's unsigned Covent Garden sheet. As Halvorsen's "
        "phone buzzes hard at five-oh-four with a sixty-minute breach ultimatum from Alistair Finch's "
        "solicitors threatening one hundred eighty thousand pounds in streaming damages, I seal both "
        "union records in broad daylight: "
        "\"Five o'clock strikes clean, Priya and Gareth: Thames Broadcast's flat buyout is dead forever. "
        "Retire our September twenty-eighth Blind-Lens Acoustic Test Protocol fulfilled on open minutes, "
        "converting fifteen-point-four-decibel wool baffles and Ewan's machined brass focus-lock pins "
        "into permanent hardware law. Now stamp our Cross-Thames Clean-Glass Perpetual Residual Front "
        "across Equity UK, Equity US, and Dramatists Guild: Nordic Art-House's two hundred eighty "
        "thousand binds strictly to Daniel's three unrecorded live weeks starting October fourteenth, "
        "full perpetual equal-pool residuals, and a joint two-house broadcast stoppage trigger if "
        "Alistair Finch puts zero-residual cameras inside Covent Garden or South Bank. Peter, Owen "
        'Pritchard is waiting outside on Waterloo Terrace; if Finch wants a sixty-minute war, let us answer in daylight."'
    )
    script210 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON STAGE - LATE AFTERNOON",
        "",
        "5:00 PM BST / 12:00 PM EDT. Claire's digital deck clock rolls to 17:00:00. Simone, Imogen, Rafael, Hannah, Callum, Daniel, Tessa, Harriet, Clive, Priya, Gareth, and Peter Halvorsen circle Ewan's brass pins as Martha watches grimly on screen.",
        "",
        "CLAIRE",
        "Five o'clock sharp. Roll certified: Simone, Imogen, Rafael, Hannah, Callum, Daniel, Tessa, Harriet, myself, Equity UK, and Equity US all vote NO on Thames Broadcast's buyout. Martha Rosen logs a formal fiduciary protest abstention without breaking unanimity.",
        "",
        "MARTHA (ON SCREEN)",
        "Put my exact words in ink, Gareth: I am not crossing Equity's residual line, and I want it recorded in daylight that delaying Nordic's cash to November leaves St. Mark naked this Sunday.",
        "",
        "PRIYA",
        f"""Logged verbatim at five-oh-one, Martha. Thames Broadcast's four hundred fifty thousand expires permanently, and September twenty-eighth's single-night Blind-Lens Acoustic Test Protocol retires cleanly into permanent union hardware specifications. {sc("N", "rule_or_effect", "trg_blind_lens_acoustic_test_protocol", 75, {"activation_status": "active -> expired"}, "Sept 28 Blind-Lens Test Protocol formally retired and converted into permanent Cross-Thames Clean-Glass hardware standards", trigger_id="trg_blind_lens_acoustic_test_protocol")}""",
        "",
        "Clive Henshaw slides Nordic Art-House's Copenhagen execution sheet beside Ewan's brass pins, signing cleanly alongside Daniel and Peter Halvorsen.",
        "",
        "CLIVE",
        "Nordic Art-House accepts Daniel's three unrecorded live weeks, single fixed brass-pinned thirty-five-millimeter glass, and Priya's perpetual equal-pool residuals. Two hundred eighty thousand stands committed for November capture.",
        "",
        "JULIAN",
        f"""Five o'clock strikes clean, Priya and Gareth: Thames Broadcast's flat buyout is dead forever. Retire our September twenty-eighth Blind-Lens Acoustic Test Protocol fulfilled on open minutes, converting fifteen-point-four-decibel wool baffles and Ewan's machined brass focus-lock pins into permanent hardware law. Now stamp our Cross-Thames Clean-Glass Perpetual Residual Front across Equity UK, Equity US, and Dramatists Guild: Nordic Art-House's two hundred eighty thousand binds strictly to Daniel's three unrecorded live weeks starting October fourteenth, full perpetual equal-pool residuals, and a joint two-house broadcast stoppage trigger if Alistair Finch puts zero-residual cameras inside Covent Garden or South Bank. Peter, Owen Pritchard is waiting outside on Waterloo Terrace; if Finch wants a sixty-minute war, let us answer in daylight. {sc("N", "rule_or_effect", "trg_cross_thames_clean_glass_union_front", 100, {"name": "The Cross-Thames Clean-Glass Perpetual Residual Front", "activation_status": "active", "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"], "condition": "Unites National Theatre South Bank and Duke of York's Covent Garden under Equity UK/US Clean-Glass standards: zero flat buyouts, physical brass focus-lock pins machined by Ewan MacAllister under <=18.0 dB wool baffles, Daniel's three-week unrecorded Opening Night live-first rule, full perpetual equal-pool residuals, and an automatic two-house Equity broadcast equipment refusal if Alistair Finch or Thames Broadcast attempts unauthorized filming.", "exceptions": ["Unanimous open-minutes written amendment across both companies, Dramatists Guild, and Equity UK/US", "Certified theatre structural emergency"], "hard_invariants": ["Forbids trading perpetual global streaming residuals or Opening Night live unrecorded intimacy for emergency commercial bridge cash"], "intensity_driver": "finch_60_minute_180k_breach_demand_served_on_halvorsen", "cooldown_or_timer_hours": 216.0}, "Julian, Daniel, Priya, Clive, Halvorsen, and both Equity unions signed the Cross-Thames Clean-Glass Perpetual Residual Front at 5:02 PM BST", trigger_id="trg_cross_thames_clean_glass_union_front", targets=["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"])}""",
        "",
        "At 5:04 PM Peter Halvorsen's phone vibrates sharply in his palm. He reads one crisp solicitor's email without flinching and turns the glass toward Priya.",
        "",
        "HALVORSEN",
        f"""Speak of Mayfair. Someone spotted me crossing Waterloo Bridge. Alistair's solicitors just served a sixty-minute breach ultimatum: return to Covent Garden and sign the US streaming rider by six-oh-four PM, or face immediate suspension and a one-hundred-eighty-thousand-pound damages claim. {sc("W", "group_or_faction", "grp_production_equity", 50, {"alert_level": "thames_450k_expired_cross_thames_clean_glass_front_live_finch_180k_breach_threat_on_halvorsen"}, "Thames Broadcast £450K expired permanently as Finch served Halvorsen a 60-minute £180K breach demand")}""",
        "",
        "SIMONE",
        "Sixty minutes. Then let us walk outside onto Waterloo Terrace right now; Nadia Patel just texted Hannah she is halfway across the bridge.",
    ])

    beat210 = {
        "turn_metadata": {
            "beat_id": 210,
            "scene_title": "Five O'Clock: Brass Pins Over Buyouts",
            "location_id": "loc_lyttelton_stage",
            "in_world_timestamp": "2027-10-05T16:00:00Z",
            "in_world_day_label": "Tuesday, Oct 05, 2027 | 5:00 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "9 minutes",
            "calendar_check": "Advances monotonically +9m from Beat 209 (15:51:00Z -> 16:00:00Z; Tue Oct 5, 5:00 PM BST / 12:00 PM EDT). Thames Broadcast 5:00 PM cutoff expires live.",
            "why_cut_here": "Executes the irreversible 5:00 PM rejection of Thames Broadcast's £450K flat buyout, retires trg_blind_lens_acoustic_test_protocol cleanly into permanent hardware law, plants trg_cross_thames_clean_glass_union_front, and lands Finch's immediate 60-minute £180K breach counter-strike on Halvorsen.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian, Priya, and Daniel want to lock the two-house Clean-Glass Front cleanly at 5:00 PM; Finch's solicitors want to crush Halvorsen inside 60 minutes before Covent Garden mutinies.",
                    "what_if_they_fail": "Halvorsen gets isolated and destroyed in Covent Garden while South Bank stands £170K poorer with Broadway exposed.",
                    "why_now": "5:00 PM BST cutoff strikes and Finch serves a 6:04 PM breach deadline immediately.",
                },
                "value_charge_flip": "union_triumph: + -> instantly_counter_struck_by_180k_breach_writ",
                "active_opposition_and_clock": "60 minutes to Finch's 6:04 PM breach ultimatum; 9 days to Oct 14 twin openings; St. Mark hovering at 89.9% entering Week 40.",
                "someone_behaves_badly": "Martha Rosen records a stark, chilly protest abstention on open Equity minutes, refusing warm theater camaraderie while Broadway remains exposed.",
            },
            "core_problem": "IS: Winning the 5:00 PM union vote instantly burns £170K of commercial cash and triggers a £180K personal breach threat against Peter Halvorsen. SHOULD: Hold both banks of the Thames together in broad daylight without bluffing.",
            "pressure_and_dilemma": "Halvorsen faces personal financial ruin and loss of Duke of York's unless his cast and Nadia Patel stand beside Equity UK before 6:04 PM.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone backs Julian seamlessly onstage without crossing into offstage domestic territory.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Martha logs her protest abstention directly tied to Clause Four's Week One Strike and St. Mark's 89.9% exposure.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Nine days to October 14 twin openings across Waterloo Bridge; both productions now sit inside a live industrial clash.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Thames Broadcast's £450K dies permanently at 5:00 PM; Nordic's £280K shifts to conditional November capture after Daniel's three unrecorded live weeks.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "Imogen Adeyemi casts her full equal fifth vote rejecting Thames Broadcast and signing the Clean-Glass Front.",
                },
                {
                    "trigger_id": "trg_blind_lens_acoustic_test_protocol",
                    "status": "expired_explicitly",
                    "targets": ["pc_julian", "npc_clive", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_priya", "npc_martha", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Retired cleanly on open Equity minutes as its 15.4 dB wool-baffle and brass focus-lock pin specifications convert permanently into trg_cross_thames_clean_glass_union_front.",
                },
            ],
            "who_knows_what": {
                "npc_priya": {
                    "knows": [
                        "Thames Broadcast's £450K buyout expired cleanly at 5:00 PM",
                        "Alistair Finch's solicitors just served Halvorsen a 60-minute £180K breach ultimatum expiring at 6:04 PM",
                    ],
                    "falsely_believes": [
                        "Finch's 60-minute breach letter is purely an intimidation bluff he will not carry through nine days before Opening Night",
                    ],
                    "hides": [
                        "Electric professional resolve knowing two major London houses signing one perpetual residual front is career-defining union law",
                    ],
                    "must_not_know": [
                        "That Finch is genuinely willing to suspend Halvorsen tomorrow and offer Nadia Patel the Director credit at triple pay",
                    ],
                    "nested_tom": [
                        "Priya believes Alistair Finch never expected Halvorsen to put his own neck inside Equity UK's ledger at 5:02 PM",
                    ],
                },
                "npc_alistair": {
                    "knows": [
                        "A Covent Garden runner confirmed Peter Halvorsen crossed Waterloo Bridge onto National Theatre property ahead of 5:00 PM",
                        "His solicitors just served Halvorsen a 60-minute £180K breach demand expiring at 6:04 PM",
                    ],
                    "falsely_believes": [
                        "Facing £180K personal exposure and loss of his West End credit will snap Halvorsen straight back across the river by six o'clock",
                    ],
                    "hides": [
                        "Cold fury realizing his own director just undermined his Garrick Club streaming leverage in broad daylight",
                    ],
                    "must_not_know": [
                        "That Nadia Patel already collected eleven of fourteen Duke of York's cast signatures and is crossing Waterloo Bridge right now",
                    ],
                    "nested_tom": [
                        "Alistair believes Thames Broadcast's managing director will retaliate swiftly against National Theatre's winter sponsorship if South Bank turns this public",
                    ],
                },
            },
            "cause_and_effect": "5:00 PM BST strikes on Lyttelton's deck -> Because of that, Thames Broadcast's £450K dies irreversibly, trg_blind_lens_acoustic_test_protocol retires into permanent brass-pinned standards, and trg_cross_thames_clean_glass_union_front activates across both banks -> Irreversible consequence: Alistair Finch immediately serves Halvorsen a 60-minute £180K breach ultimatum, forcing a daylight confrontation on Waterloo Terrace.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Applauds tearfully at the historic union vote and forgets Broadway's deficit.",
                    "original_chosen_reaction": "Refuses to break Equity's line yet logs a formal, unsentimental protest abstention on open minutes documenting St. Mark's naked Sunday exposure.",
                    "new_light_reframe": "Honors Martha's sharp adult intelligence: she can respect labor integrity while still screaming about solvency.",
                    "voice_fingerprint_check": "Blunt, ledger-first Manhattan producer cadence ('I am not crossing Equity's residual line, and I want it recorded in daylight').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp exhilaration tempered immediately by Finch's 5:04 PM strike on Halvorsen.",
                    "whole_life_pressure": "Zero Broadway cushion if Sunday slips; 60 minutes on Halvorsen's breach clock.",
                    "sensory_perceptions": {
                        "sight": "Red Equity stamp drying across the new Cross-Thames Clean-Glass Front right beside Ewan's brass pins.",
                        "hearing": "Halvorsen's phone buzzing harshly in the post-vote quiet.",
                        "touch_and_kinesthetics": "Warm steel edge of Claire's console under his palm.",
                        "smell": "Resinous timber and sharp union stamp ink.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 42 deeding the brass lighter into File 44-B to break Lindholm's billing rider."],
                    "emotions": {
                        "surface_emotion": "razor_institutional_command",
                        "hidden_underlying_emotion": "sober_respect_for_martha_logging_her_dissent_without_betraying_the_cast",
                    },
                    "needs": ["Meet Nadia Patel and Owen Pritchard openly on Waterloo Terrace before 6:04 PM expires"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clive",
                    "entity_type": "human",
                    "unconscious_effects": "Humbled relief signing Nordic Art-House's Clean-Glass sheet beside Ewan's physical brass lock pins.",
                    "whole_life_pressure": "Thames Broadcast's managing director will almost certainly blacklist him from commercial UK broadcast work by tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "His own dry signature sitting beside Daniel's red ink and Ewan's brass pins.",
                        "hearing": "Finch's 60-minute breach demand cracking across the deck.",
                        "touch_and_kinesthetics": "Heavy weight of his acoustic lens satchel against his hip.",
                        "smell": "Scottish wood and rain mist.",
                        "taste": "Stale canteen espresso.",
                    },
                    "triggered_memories": ["Beat 203 watching wide Lens One hold Imogen and Callum honest without moving a millimeter."],
                    "emotions": {
                        "surface_emotion": "unsentimental_craft_commitment",
                        "hidden_underlying_emotion": "quiet_worry_that_nordic_art_house_in_copenhagen_will_flinch_if_thames_sues",
                    },
                    "needs": ["Keep Nordic Art-House's Copenhagen board steady as London turns loud"],
                    "intentions": "Ring Copenhagen tonight to lock the November Clean-Glass capture terms before Thames Broadcast poisons European distributors.",
                    "internal_monologue": "Well, my commercial career at Thames Broadcast just died at five-oh-one. Good. At least I finally signed a lens contract I am not ashamed to show an actor.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-cold strategic anger refusing to let a South Bank charity board dictate West End streaming economics.",
                    "whole_life_pressure": "Duke of York's US streaming partner expects balcony rigging clearance by Saturday morning.",
                    "sensory_perceptions": {
                        "sight": "Rain gathering on St. Martin's Lane marquee lights outside his Covent Garden office.",
                        "hearing": "His solicitor confirming the 5:04 PM breach notice landed in Halvorsen's inbox.",
                        "touch_and_kinesthetics": "Crisp linen cuff smoothed neat beside a silver fountain pen.",
                        "smell": "Cedar cologne and damp London wool.",
                        "taste": "Dry sherry.",
                    },
                    "triggered_memories": ["Beat 179 losing his Sloane Square quorum when Halvorsen marched six apprentices straight into Royal Court."],
                    "emotions": {
                        "surface_emotion": "surgical_west_end_retaliation",
                        "hidden_underlying_emotion": "sharp_irritation_that_halvorsen_chose_julian_over_mayfair_a_second_time",
                    },
                    "needs": ["Contain Covent Garden's cast immediately and squeeze National Theatre's winter corporate donors"],
                    "intentions": "Dial Thames Broadcast's managing director before six o'clock to coordinate pressure on Harriet Benton's board.",
                    "internal_monologue": "Twice now Peter has walked into Julian Kaczmarek's theatre behind my back. If he is not back on St. Martin's Lane by six-oh-four, he learns what a real commercial suspension looks like.",
                    "offscreen_activity": "Confirms his solicitors served the 60-minute £180K breach notice on Halvorsen at 5:04 PM and places an immediate call to Thames Broadcast's managing director.",
                },
            ],
        },
        "screenplay_beat": {"script": script210},
        "player_handoff": {
            "active_dilemma": "Thames Broadcast's £450K buyout is dead, trg_cross_thames_clean_glass_union_front is live, and Alistair Finch's solicitors just hit Peter Halvorsen with a 60-minute £180K breach demand as Associate Director Nadia Patel crosses Waterloo Bridge and Owen Pritchard waits on the terrace.",
            "prompt": "Advance seventy-five minutes to 6:15 PM BST on Waterloo Terrace to face Finch's expired 6:04 PM breach clock alongside Nadia Patel, Peter Halvorsen, Priya Subramanian, Hannah Doyle, and Sunday Times correspondent Owen Pritchard.",
        },
    }

    # =========================================================================
    # BEAT 211: Tue Oct 5, 2027 - 17:15:00Z (+1h 15m from Beat 210; 6:15 PM BST / 1:15 PM EDT)
    # South Bank Riverwalk Terrace / Cafe beside Waterloo Bridge.
    # 11 minutes past Finch's 6:04 PM breach deadline! Halvorsen did NOT crawl back.
    # Beat 180's Associate Director Nadia Patel (25) arrives across Waterloo Bridge
    # carrying Duke of York's Equity petition (11 of 14 actors signed; 3 commercial
    # leads holding out in fear of blackballing). Sharp friction: Nadia pushes back
    # hard on BOTH Halvorsen and Julian: if Finch fires Halvorsen tomorrow, her first
    # paid West End Associate credit evaporates overnight!
    # Priya locks Equity UK's 48-hour dispute notice; Owen Pritchard takes the
    # entire Cross-Thames Clean-Glass Front on the record for Wednesday's front page!
    # =========================================================================
    p211 = (
        "Seventy-five minutes later at six-fifteen PM on South Bank's glass-walled riverwalk terrace "
        "overlooking Waterloo Bridge, eleven minutes past Alistair Finch's six-oh-four breach deadline, "
        "I sit openly beside Peter Halvorsen, Priya Subramanian, and Hannah Doyle opposite Sunday Times "
        "correspondent Owen Pritchard as twenty-five-year-old Associate Director Nadia Patel strides in "
        "out of Thames mist carrying Duke of York's green-room petition. Watching Nadia lay eleven "
        "verified cast signatures out of fourteen onto the metal table and snap bluntly at both "
        "Halvorsen and me that Finch already warned Covent Garden he will yank Halvorsen's credit and "
        "wipe out her first paid West End Associate post by Thursday noon, I keep my voice level "
        "without pretending to command her rehearsal room: "
        '"Nobody at this table is asking you to play martyr for South Bank, Nadia. Four months ago '
        "you walked into Sloane Square past Alistair's seven-thirty memo and carried a three-count "
        "pause straight back to Covent Garden because you wanted honest rooms, not slogans. Eleven "
        "actors out of fourteen signing under breach threats is real spine, and those three nervous "
        "leads have real mortgages too. Put the whole clean truth onto Owen Pritchard's tape right "
        "now, Priya: Equity UK's forty-eight-hour dispute notice, Ewan's brass-pinned glass, and zero "
        'anonymous smears. Covent Garden decides its own fight tomorrow morning, Nadia, not me."'
    )
    script211 = "\n".join([
        "EXT. SOUTH BANK RIVERWALK - WATERLOO TERRACE CAFE - DUSK",
        "",
        "6:15 PM BST. River lamps shimmer across dark Thames water. Julian, Peter Halvorsen, Priya Subramanian, and Hannah Doyle sit with Owen Pritchard's red-lit recorder as NADIA PATEL (25, rain-damp trench coat, crisp yellow legal sheet) stops beside the iron table.",
        "",
        "NADIA PATEL",
        f"""Eleven minutes past six-oh-four, Peter, so Alistair's solicitor already rang our stage door announcing your formal suspension review tomorrow morning. Here is the honest green-room sheet: eleven of our fourteen actors signed Equity's residual petition. Three senior commercial leads refused because Finch's casting office controls half of Shaftesbury Avenue. {sc("M", "person_or_agent", "npc_nadia_patel", 50, {"location": "loc_waterloo_bridge_walk", "emotional": "crisp_organized_grit -> sharp_unsentimental_confrontation", "knowledge_gained": "Confirmed eleven of fourteen Duke of York's actors signed the Equity UK residual petition while three leads held back"}, "Nadia Patel delivered Duke of York's 11-of-14 cast petition across Waterloo Bridge past Finch's 6:04 PM deadline")}""",
        "",
        "She sets the damp yellow sheet squarely between Halvorsen's unclicked silver pen and Julian's coffee cup, eyes steady and unflinching.",
        "",
        "NADIA PATEL",
        "And forgive me for breaking the historic mood, Julian and Peter, yet hear what nobody on South Bank is paying tonight: if Alistair suspends Peter tomorrow and brings in a compliant replacement director before Saturday's US camera rig arrives, my first paid West End Associate credit vanishes with my Brixton rent due Friday. Do not turn Covent Garden into your noble chess square.",
        "",
        "HALVORSEN",
        "She is right to throw that straight in my face, Owen. Print it plain: I risked my own credit and hers without guaranteeing a safe landing. That is why I am not ordering Nadia or a single Covent Garden actor across a picket line.",
        "",
        "PRIYA",
        f"""Equity UK legal counsel just logged a formal forty-eight-hour Industrial Dispute Notice covering Duke of York's streaming addendum, Nadia. Under British union law, Alistair cannot dismiss an associate or cast member for attending a lawful Equity ballot without facing an immediate High Court labor injunction. {sc("N", "rule_or_effect", "trg_cross_thames_clean_glass_union_front", 50, {"activation_status": "firing", "intensity_level": "equity_uk_48h_dispute_notice_served_11_of_14_covent_garden_cast_signed"}, "Priya Subramanian served Equity UK's 48-hour dispute notice protecting Duke of York's cast and Nadia Patel", trigger_id="trg_cross_thames_clean_glass_union_front")}""",
        "",
        "JULIAN",
        f"""Nobody at this table is asking you to play martyr for South Bank, Nadia. Four months ago you walked into Sloane Square past Alistair's seven-thirty memo and carried a three-count pause straight back to Covent Garden because you wanted honest rooms, not slogans. Eleven actors out of fourteen signing under breach threats is real spine, and those three nervous leads have real mortgages too. Put the whole clean truth onto Owen Pritchard's tape right now, Priya: Equity UK's forty-eight-hour dispute notice, Ewan's brass-pinned glass, and zero anonymous smears. Covent Garden decides its own fight tomorrow morning, Nadia, not me. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_waterloo_bridge_walk", "emotional": "razor_institutional_command -> restrained_peer_solidarity"}, "Julian refused to direct Covent Garden's internal fight and honored Nadia Patel's independent risk on the record")}""",
        "",
        "HANNAH",
        "Listen to Julian, Nadia: he finally learned not to spend somebody else's rent money from across a river. Whatever your fourteen actors vote, Equity's shield stands behind you.",
        "",
        "Owen Pritchard clicks his silver recorder off with sharp Fleet Street relish, tucking his wet notebook inside his raincoat.",
        "",
        "OWEN",
        f"""Wednesday front page locks in four hours: 'Rival Directors Unite Across the Thames Against Zero-Residual Streaming.' Brace yourselves tomorrow afternoon, everybody; Alistair Finch reads breakfast papers faster than anyone in Mayfair. {sc("M", "person_or_agent", "npc_owen", 50, {"location": "loc_waterloo_bridge_walk", "emotional": "electrified_watchful_patience -> razor_front_page_launch", "knowledge_gained": "Recorded the Cross-Thames Clean-Glass Front, 11-of-14 Covent Garden petition, and Finch's £180K breach ultimatum on the record"}, "Owen Pritchard locked Wednesday morning's Sunday Times digital/print front page exposing Finch's zero-residual breach ultimatum")}""",
    ])

    beat211 = {
        "turn_metadata": {
            "beat_id": 211,
            "scene_title": "Sixty Minutes on Waterloo Terrace",
            "location_id": "loc_waterloo_bridge_walk",
            "in_world_timestamp": "2027-10-05T17:15:00Z",
            "in_world_day_label": "Tuesday, Oct 05, 2027 | 6:15 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 15 minutes",
            "calendar_check": "Advances monotonically +1h 15m from Beat 210 (16:00:00Z -> 17:15:00Z; Tue Oct 5, 6:15 PM BST / 1:15 PM EDT). 11 minutes past Finch's 6:04 PM deadline.",
            "why_cut_here": "Pays off Nadia Patel's Covent Garden return with genuine working-class adult stakes (her Brixton rent and first Associate credit vs. three frightened commercial leads), locks Equity UK's 48-hour dispute shield, and hands Owen Pritchard Wednesday's front page.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nadia Patel wants honest recognition that Covent Garden bears real career risk; Priya wants lawful union protection before Finch fires anyone; Owen wants verified on-the-record fire for Wednesday morning.",
                    "what_if_they_fail": "Finch crushes Halvorsen and intimidates Covent Garden's cast quietly behind closed doors before Saturday's camera rig arrives.",
                    "why_now": "6:15 PM BST, eleven minutes past Finch's breach deadline and four hours before Owen's print lock.",
                },
                "value_charge_flip": "cross_thames_momentum: defiant -> razor_exposed_to_breakfast_retaliation",
                "active_opposition_and_clock": "Finch's morning suspension review on Halvorsen; Saturday morning US camera load-in at Duke of York's; 9 days to Oct 14.",
                "someone_behaves_badly": "Nadia Patel snaps sharply across both older directors, refusing to let South Bank turn her Brixton rent and first West End credit into an inspirational footnote.",
            },
            "core_problem": "IS: Eleven Covent Garden actors signed, yet three nervous commercial leads and Nadia Patel's first West End credit hang directly in Alistair Finch's firing line. SHOULD: Back Covent Garden with lawful Equity UK shields without hijacking Nadia's agency.",
            "pressure_and_dilemma": "Going public on Owen Pritchard's Wednesday front page protects Nadia and the eleven actors from quiet burial, yet virtually guarantees Alistair Finch escalates against National Theatre South Bank itself tomorrow.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone remains back at Lyttelton wrapping notes with Imogen; Julian keeps terrace work wholly transparent with Hannah and Priya present.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "St. Mark sits at 89.9% entering Wednesday with zero cash cushion from London while this public battle unfolds.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Both Oct 14 opening productions are now front-page headlines across London nine days before curtain.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Nordic's £280K Clean-Glass conditional contract now stands publicly opposite Finch's zero-residual American platform.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "Five-lead parity on South Bank models the exact cast solidarity Nadia Patel just carried across Waterloo Bridge.",
                },
                {
                    "trigger_id": "trg_cross_thames_clean_glass_union_front",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"],
                    "interaction_or_collision": "Priya's 48-hour Equity UK Industrial Dispute Notice arms the newly signed front with real statutory teeth ahead of Finch's morning review.",
                },
            ],
            "who_knows_what": {
                "npc_nadia_patel": {
                    "knows": [
                        "Equity UK just served a lawful 48-hour Industrial Dispute Notice shielding Duke of York's cast ballot",
                        "Owen Pritchard is putting the Cross-Thames Clean-Glass Front onto Wednesday's front page",
                    ],
                    "falsely_believes": [
                        "If Alistair suspends Peter tomorrow, Alistair will hire an outside veteran West End standby director rather than try to buy her directly",
                    ],
                    "hides": [
                        "Genuine relief hearing Julian refuse to direct her room from across the river",
                    ],
                    "must_not_know": [
                        "That Alistair Finch is about to dangle full West End Director billing and triple salary straight in front of her once Halvorsen is suspended",
                    ],
                    "nested_tom": [
                        "Nadia believes those three nervous senior leads will reconsider once Owen Pritchard's headline hits Covent Garden tomorrow morning",
                    ],
                },
                "npc_owen": {
                    "knows": [
                        "Both Lyttelton and Halvorsen signed a joint Clean-Glass Residual Front backed by Ewan's brass focus-lock pins and 11 of 14 Covent Garden actors",
                        "Finch served Halvorsen a 60-minute £180K breach demand at 5:04 PM",
                    ],
                    "falsely_believes": [
                        "National Theatre South Bank's general corporate sponsors are wholly insulated from Thames Broadcast's anger",
                    ],
                    "hides": [
                        "Rare journalist exhilaration knowing this piece will dominate London cultural politics all week",
                    ],
                    "must_not_know": [
                        "That Thames Broadcast's managing director is already preparing to yank £90,000 from National Theatre's winter education fund tomorrow",
                    ],
                    "nested_tom": [
                        "Owen believes Alistair Finch will show up on South Bank himself before Wednesday dusk once this front page hits",
                    ],
                },
            },
            "cause_and_effect": "Halvorsen lets Finch's 6:04 PM breach ultimatum pass -> Because of that, Nadia Patel delivers 11-of-14 Covent Garden signatures onto Waterloo Terrace, Priya triggers Equity UK's 48-hour dispute shield, and Owen Pritchard locks Wednesday's front page -> Irreversible consequence: Alistair Finch retaliates directly against National Theatre South Bank's corporate funding and suspends Halvorsen Wednesday morning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nadia_patel",
                    "obvious_cliche_reaction": "Arrives heroically proclaiming all fourteen actors walked out in tearful devotion to Julian.",
                    "original_chosen_reaction": "Delivers an imperfect 11-of-14 tally, names her Brixton rent due Friday, and sharply warns both older directors not to spend her first West End credit as a chess piece.",
                    "new_light_reframe": "Turns a Beat 180 apprentice into a fierce, fully dimensional adult artist with real skin in the game.",
                    "voice_fingerprint_check": "Crisp, practical young-London grit ('my first paid West End Associate credit vanishes with my Brixton rent due Friday').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded respect hearing Nadia Patel push straight back at him without awe.",
                    "whole_life_pressure": "Cold Thames dusk settling in; Simone waiting back near Borough once evening notes close.",
                    "sensory_perceptions": {
                        "sight": "Eleven wet ink signatures on Nadia's yellow Equity sheet under amber terrace lamps.",
                        "hearing": "Thames clipper engines droning beneath Waterloo Bridge.",
                        "touch_and_kinesthetics": "Warm paper espresso cup cooling between his hands.",
                        "smell": "River mist, wet wool, and roasted coffee.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Beat 179 Nadia Patel asking him straight why young directors should ever surrender control of the floor."],
                    "emotions": {
                        "surface_emotion": "restrained_peer_solidarity",
                        "hidden_underlying_emotion": "sharp_awareness_that_alistair_finch_will_hit_back_twice_as_hard_tomorrow",
                    },
                    "needs": ["Keep South Bank's support strictly lawful and hands-off while bracing Harriet for Wednesday's headlines"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce, dry satisfaction watching a twenty-five-year-old woman refuse to flatter two famous male directors.",
                    "whole_life_pressure": "Morning vocal session with Callum and Imogen at 10 AM sharp.",
                    "sensory_perceptions": {
                        "sight": "Nadia Patel's damp trench collar and unblinking eyes across the metal table.",
                        "hearing": "Owen clicking his recorder shut with crisp finality.",
                        "touch_and_kinesthetics": "Chilled fingers tucked inside wool coat pockets.",
                        "smell": "Rain off Thames stone.",
                        "taste": "Hot black tea.",
                    },
                    "triggered_memories": ["Beat 101 pinning Julian's stitched notebook shut in Royal Court stalls when his strategist reflex reached for a shortcut."],
                    "emotions": {
                        "surface_emotion": "dry_unsentimental_backing",
                        "hidden_underlying_emotion": "deep_pride_watching_nadia_patel_claim_her_own_room",
                    },
                    "needs": ["Ensure Equity UK's shield holds tight around Covent Garden's cast tomorrow"],
                    "intentions": "Walk back with Julian and Priya to warn Tessa and Harriet before Wednesday morning's front page detonates.",
                    "internal_monologue": "Eleven out of fourteen under a Mayfair threat, and she told both Julian and Peter straight off about her Brixton rent. Good girl. Alistair Finch has no idea who he is dealing with.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_harriet",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp institutional vigilance preparing National Theatre's finance chair for tomorrow's media blast.",
                    "whole_life_pressure": "National Theatre's winter education budget already runs £40K lean before any corporate sponsor blinks.",
                    "sensory_perceptions": {
                        "sight": "Evening river glare from her third-floor South Bank desk.",
                        "hearing": "Voicemail ping from National Theatre's Head of Corporate Sponsorship.",
                        "touch_and_kinesthetics": "Silver spectacles folded flat beside Lyttelton's 91.8% early October advance chart.",
                        "smell": "Paper toner and rain air.",
                        "taste": "Cold green tea.",
                    },
                    "triggered_memories": ["Beat 196 watching the quartet throw her BBC television star fallback into the bin."],
                    "emotions": {
                        "surface_emotion": "poised_institutional_alertness",
                        "hidden_underlying_emotion": "cold_premonition_that_thames_broadcast_is_about_to_weaponize_unrelated_south_bank_grants",
                    },
                    "needs": ["Verify every Thames Broadcast corporate grant link before Wednesday morning's board briefing"],
                    "intentions": "Pull National Theatre's corporate sponsorship ledger tonight so Alistair Finch cannot ambush her blind tomorrow.",
                    "internal_monologue": "If Owen puts two rival directors uniting on Wednesday's front page, Thames Broadcast will not sit politely at the Garrick. Pull every corporate education sponsorship file before nine AM.",
                    "offscreen_activity": "Pulls National Theatre's corporate sponsorship ledger ahead of Wednesday morning's front-page fallout.",
                },
            ],
        },
        "screenplay_beat": {"script": script211},
        "player_handoff": {
            "active_dilemma": "Owen Pritchard just locked Wednesday's front page exposing the Cross-Thames Clean-Glass Front and Finch's £180K breach ultimatum, leaving Nadia Patel's Covent Garden credit and South Bank's corporate sponsors squarely in Alistair Finch's crosshairs.",
            "prompt": "Advance twenty-one hours and fifteen minutes to Wednesday afternoon at 3:30 PM BST in National Theatre's River Boardroom as Alistair Finch arrives in person opposite Harriet Benton, Kenneth Hargrave, Priya Subramanian, Daniel, Tessa, and Julian.",
        },
    }

    # =========================================================================
    # BEAT 212: Wed Oct 6, 2027 - 14:30:00Z (+21h 15m from Beat 211; 3:30 PM BST / 10:30 AM EDT)
    # National Theatre South Bank, River Boardroom.
    # Hours after Owen Pritchard's Wednesday front page detonates across London.
    # Alistair Finch requests a formal daylight sit-down with Harriet Benton,
    # Tessa, Julian, Daniel, Priya, and Kenneth Hargrave (who rode down from
    # Lincoln's Inn furious). Finch is razor-cool and legally lethal:
    # 1. Confirms he SUSPENDED Peter Halvorsen from Duke of York's this morning
    #    pending Friday's breach hearing (leaving Nadia Patel holding an impossible chair).
    # 2. Drops his heaviest dagger onto Harriet Benton's lap: Thames Broadcast's
    #    managing director just froze £90,000 in UNRELATED National Theatre winter
    #    education sponsorship unless South Bank distances itself from Priya's boycott!
    # Harriet stays upright before Finch, then warns Julian starkly after Finch leaves
    # that South Bank's finance committee just summoned her for Friday afternoon!
    # =========================================================================
    p212 = (
        "Twenty-one hours later on Wednesday afternoon, October 6, at three-thirty PM inside National "
        "Theatre's sunlit River Boardroom, hours after Owen Pritchard's front-page story shook both "
        "banks of the Thames, I sit beside Harriet Benton, Tessa Byrne, Daniel, Priya Subramanian, "
        "and a grim-faced Kenneth Hargrave opposite Alistair Finch. Listening completely still as "
        "Finch confirms with glacial Mayfair manners that he formally suspended Peter Halvorsen from "
        "Duke of York's this morning pending Friday's breach hearing AND slides a stamped letter from "
        "Thames Broadcast's managing director across the oak freezing ninety thousand pounds of "
        "unrelated National Theatre winter youth-education grants unless South Bank dissociates from "
        "our Cross-Thames Front, I leave his letter untouched on the wood and answer straight: "
        '"Always surgical, Alistair: when your solicitors could not scare Peter Halvorsen back across '
        "the bridge by six-oh-four, you suspended your own director eight days before Opening Night "
        "and sent Thames Broadcast after National Theatre's winter education budget instead. Notice "
        "who is sitting quietly beside Tessa, Alistair: Kenneth Hargrave rode over from Lincoln's Inn "
        "with his uncle's executed October license open on his knee, and Priya Subramanian already "
        "filed Equity UK's forty-eight-hour dispute notice protecting Covent Garden's cast. Harriet "
        "answers strictly to her own board, not Mayfair threats; walk back across Waterloo Bridge "
        'and ask yourself who is actually directing Hargrave on October fourteenth."'
    )
    script212 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - RIVER BOARDROOM - AFTERNOON",
        "",
        "3:30 PM BST. Crisp autumn sun glances off grey Thames water. Alistair Finch sits immaculate in dark wool across from Julian, Harriet Benton, Tessa Byrne, Daniel, Priya Subramanian, and Kenneth Hargrave beside Owen Pritchard's folded Wednesday front page.",
        "",
        "ALISTAIR",
        f"""Splendid Fleet Street theatre this morning, Julian. Let us spare ourselves moral lectures and review two clean commercial facts. First, at nine AM today I formally suspended Peter Halvorsen from Duke of York's rehearsal room pending Friday's breach hearing, leaving Associate Director Nadia Patel running blocking under lawful producer authority. Second, Harriet, read what Thames Broadcast's managing director just emailed your finance director at two-fifteen. {sc("M", "person_or_agent", "npc_alistair", 50, {"location": "loc_nt_river_room", "emotional": "razor_surgical_competitive_pressure -> glacial_institutional_counterstrike", "knowledge_gained": "Formally suspended Peter Halvorsen at 9:00 AM and delivered Thames Broadcast's £90K South Bank sponsorship freeze"}, "Alistair Finch suspended Halvorsen from Duke of York's and delivered Thames Broadcast's £90K National Theatre sponsorship freeze")}""",
        "",
        "Finch slides a crisp letterhead sheet smoothly toward Harriet Benton's silver spectacles.",
        "",
        "ALISTAIR",
        "Thames Broadcast has suspended ninety thousand pounds in unrelated winter National Theatre education sponsorship pending formal confirmation that South Bank is NOT organizing an industry boycott of licensed West End broadcasts. Your finance committee meets Friday, Harriet; do weigh eighty-nine hundred pounds of applause against ninety thousand pounds of regional school budgets.",
        "",
        "KENNETH",
        "Wait one moment, Alistair! Nobody consulted the Hargrave Literary Estate before you signed an American zero-residual streaming contract OR suspended Peter Halvorsen! My clerk is auditing Schedule Nine of your October license right now!",
        "",
        "ALISTAIR",
        "Audit away, Kenneth; my solicitors drafted every syllable of October's live stage rights, and Saturday's camera load-in proceeds unless an actual Equity ballot stops it.",
        "",
        "JULIAN",
        f"""Always surgical, Alistair: when your solicitors could not scare Peter Halvorsen back across the bridge by six-oh-four, you suspended your own director eight days before Opening Night and sent Thames Broadcast after National Theatre's winter education budget instead. Notice who is sitting quietly beside Tessa, Alistair: Kenneth Hargrave rode over from Lincoln's Inn with his uncle's executed October license open on his knee, and Priya Subramanian already filed Equity UK's forty-eight-hour dispute notice protecting Covent Garden's cast. Harriet answers strictly to her own board, not Mayfair threats; walk back across Waterloo Bridge and ask yourself who is actually directing Hargrave on October fourteenth. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_nt_river_room", "emotional": "restrained_peer_solidarity -> razor_unblinking_counterpressure"}, "Julian challenged Finch's suspension of Halvorsen and £90K sponsor squeeze beside Kenneth Hargrave and Priya Subramanian")}""",
        "",
        "Finch rises with dry, wholly unruffled elegance, buttoning his dark jacket.",
        "",
        "ALISTAIR",
        "Oh, do not fret over who directs Hargrave on October fourteenth, Julian; ambitious twenty-five-year-olds rarely turn down a West End mainstage debut when offered fair terms. Good afternoon, Harriet.",
        "",
        "The glass door clicks shut behind Finch. Harriet Benton sets the Thames Broadcast letter flat, her poised color draining half a shade as she looks straight at Julian.",
        "",
        "HARRIET",
        f"""He was not bluffing on one syllable, Julian. My finance chair just summoned me for Friday at four PM over that ninety thousand pounds. If Nordic's two hundred eighty thousand does not lock clean AND Lyttelton misses ninety-four percent next week, I lose my chair. {sc("M", "person_or_agent", "npc_harriet", 50, {"emotional": "poised_institutional_alertness -> stark_career_jeopardy", "knowledge_gained": "Thames Broadcast froze £90,000 in National Theatre winter education grants and her finance chair summoned her for Friday 4:00 PM"}, "Harriet revealed her own South Bank chair is on the line Friday over Thames Broadcast's £90K freeze")}""",
    ])

    beat212 = {
        "turn_metadata": {
            "beat_id": 212,
            "scene_title": "Alistair Finch at the Lyttelton Box Office",
            "location_id": "loc_nt_river_room",
            "in_world_timestamp": "2027-10-06T14:30:00Z",
            "in_world_day_label": "Wednesday, Oct 06, 2027 | 3:30 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "21 hours 15 minutes",
            "calendar_check": "Advances monotonically +21h 15m from Beat 211 (Tue Oct 5 17:15:00Z -> Wed Oct 6 14:30:00Z; Wed 3:30 PM BST / 10:30 AM EDT). 8 days to Oct 14 twin openings.",
            "why_cut_here": "Delivers Alistair Finch's devastating, non-cartoonish institutional counter-stroke (Halvorsen suspended, £90K frozen off National Theatre's unrelated education grants, subtle chilling hint that he is about to tempt Nadia Patel directly) and puts Harriet Benton's own career genuinely at stake.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Alistair Finch wants Harriet Benton to dissociate South Bank from Priya's Cross-Thames Front before Friday's finance review; Julian and Kenneth want to hold South Bank steady while auditing Schedule Nine.",
                    "what_if_they_fail": "Harriet loses her National Theatre post Friday, South Bank pulls back from Nordic's Clean-Glass stand, and Finch breaks Covent Garden open through Nadia Patel.",
                    "why_now": "Wednesday 3:30 PM, hours after Owen's front page, 48 hours before Harriet's Friday 4:00 PM finance hearing.",
                },
                "value_charge_flip": "institutional_security: solid -> severely_threatened_on_both_banks",
                "active_opposition_and_clock": "Friday 4:00 PM NT finance hearing over £90K freeze; Friday morning Halvorsen breach review; Saturday Covent Garden US camera rig load-in; Sunday St. Mark Week 40 close.",
                "someone_behaves_badly": "Alistair Finch weaponizes regional schoolchildren's winter education grants with calm aristocratic courtesy, then casually drops a barbed hint about buying Nadia Patel's ambition.",
            },
            "core_problem": "IS: Standing beside Peter Halvorsen just cost National Theatre £90,000 in unrelated education money and put Harriet Benton's job plus Nadia Patel's integrity directly in Finch's vise. SHOULD: Hold the Cross-Thames Front without stepping across the bridge to puppeteer Covent Garden.",
            "pressure_and_dilemma": "Pressuring Harriet to sacrifice school grants makes the Co-Op look callous; folding to Thames Broadcast kills perpetual residuals across British theatre.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Finch's hint about tempting Nadia Patel awakens Julian's old strategist urge to intervene across the river, setting up tonight's Southwark parity reckoning.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "St. Mark's Sunday Week 40 close remains critical as London's corporate funding comes under fire.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Harriet warns Lyttelton now faces a brutal 94% Opening Week solvency expectation from her finance committee.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Thames Broadcast escalates from lost bid to active £90K corporate sponsor retaliation against South Bank.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "The five-lead ensemble continues final technical run downstairs unaware yet of Harriet's £90K squeeze.",
                },
                {
                    "trigger_id": "trg_cross_thames_clean_glass_union_front",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"],
                    "interaction_or_collision": "Finch attacks the front on two flanks simultaneously: suspending Halvorsen and squeezing NT's winter corporate funds.",
                },
            ],
            "who_knows_what": {
                "npc_harriet": {
                    "knows": [
                        "Thames Broadcast froze £90,000 in National Theatre winter education sponsorship",
                        "Her finance chair summoned her for Friday at 4:00 PM, putting her post on the line if Nordic's £280K stalls or Lyttelton slips under 94%",
                    ],
                    "falsely_believes": [
                        "Kenneth Hargrave's Schedule Nine audit will probably hit another commercial loophole like Beat 159's regional preview rider",
                    ],
                    "hides": [
                        "Cold personal fear that backing an independent Broadway-Sloane Square Co-Op might end her twelve-year National Theatre climb",
                    ],
                    "must_not_know": [
                        "That Kenneth Hargrave is about to uncover an airtight Schedule Nine non-theatrical digital streaming consent clause Finch never secured",
                    ],
                    "nested_tom": [
                        "Harriet believes Alistair Finch deliberately targeted youth education money because he knows it hurts her board conscience far more than commercial PR",
                    ],
                },
                "npc_kenneth": {
                    "knows": [
                        "Alistair Finch signed a zero-residual US stream and suspended Peter Halvorsen without notifying the Hargrave Literary Estate",
                        "His Lincoln's Inn clerk is auditing Schedule Nine of the executed October license right now",
                    ],
                    "falsely_believes": [
                        "Finch probably secured some hidden subsidiary streaming rider inside Schedule Nine",
                    ],
                    "hides": [
                        "Quiet, incandescent anger at seeing his uncle's name dragged through another commercial bullying fight",
                    ],
                    "must_not_know": [
                        "That his clerk is about to confirm tonight that Schedule Nine expressly bars global digital streaming without executor ink",
                    ],
                    "nested_tom": [
                        "Kenneth believes Julian respected him enough not to beg him to break a contract back in April, so if he finds lawful teeth in Schedule Nine this time, he will use them cleanly",
                    ],
                },
            },
            "cause_and_effect": "Owen Pritchard's Wednesday front page exposes Finch's breach demand -> Because of that, Finch suspends Halvorsen at 9 AM, freezes £90K of NT education grants via Thames Broadcast, and signals he is about to tempt Nadia Patel directly -> Irreversible consequence: Harriet's career hangs on Friday's finance review, Kenneth Hargrave launches a forensic Schedule Nine audit, and Julian carries an acute strategist itch home to Southwark.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Storms in shouting about betrayal and threatening illegal lawsuits.",
                    "original_chosen_reaction": "Enters immaculate, suspends Halvorsen cleanly under contract, weaponizes £90K of unrelated youth education sponsorship with cool logic, and hints softly that ambitious twenty-five-year-olds rarely refuse a West End debut.",
                    "new_light_reframe": "Makes Finch a genuinely formidable HBO-caliber institutional antagonist who never raises his voice.",
                    "voice_fingerprint_check": "Velvet Mayfair arithmetic ('do weigh eighty-nine hundred pounds of applause against ninety thousand pounds of regional school budgets').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp protective reflex flaring straight at Finch's closing line about tempting twenty-five-year-old Nadia Patel.",
                    "whole_life_pressure": "Eight days to October 14; Harriet's job now riding alongside Martha's Broadway floor.",
                    "sensory_perceptions": {
                        "sight": "Thames Broadcast's £90K suspension letter resting flat beside Harriet's folded spectacles.",
                        "hearing": "The quiet click of the River Room glass door shutting behind Finch.",
                        "touch_and_kinesthetics": "Restrained stillness in both hands lying flat on oak.",
                        "smell": "Sharp autumn rain draft and black coffee.",
                        "taste": "Metallic tension.",
                    },
                    "triggered_memories": ["Beat 178 Finch stepping onto Royal Court's bare boards holding his returned cream envelope before issuing his 7:30 AM NDA memo."],
                    "emotions": {
                        "surface_emotion": "razor_unblinking_counterpressure",
                        "hidden_underlying_emotion": "acute_temptation_to_cross_waterloo_bridge_tonight_and_coach_nadia_patel_past_finchs_trap",
                    },
                    "needs": ["Hold steady beside Harriet and Kenneth without slipping back into rescuing another director's room"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_harriet",
                    "entity_type": "human",
                    "unconscious_effects": "Cold institutional shock realizing Thames Broadcast just aimed directly at her career rather than the Co-Op.",
                    "whole_life_pressure": "Friday 4:00 PM finance committee hearing; 48 hours to assemble a survival case.",
                    "sensory_perceptions": {
                        "sight": "£90,000 printed cleanly on Thames Broadcast letterhead.",
                        "hearing": "Tessa exhaling sharply beside Daniel across the table.",
                        "touch_and_kinesthetics": "Cool oak edge beneath rigid fingers.",
                        "smell": "Paper and damp concrete terrace air.",
                        "taste": "Dry bitter tea.",
                    },
                    "triggered_memories": ["Beat 191 laying those two navy South Bank folders on Edinburgh's green-room table thinking £450K would solve everything."],
                    "emotions": {
                        "surface_emotion": "stark_career_jeopardy",
                        "hidden_underlying_emotion": "fierce_refusal_to_grovel_before_alistair_finch_even_if_it_costs_her_office",
                    },
                    "needs": ["Lock Nordic Art-House's £280K escrow and push Lyttelton Opening Week past 94.0% before Friday's committee snaps"],
                    "intentions": "Meet Tessa and Clive tonight to verify Nordic's exact deposit schedule before walking into Friday's boardroom.",
                    "internal_monologue": "Ninety thousand out of regional school matinees. Clever bastard, he knows that exact line makes my trustees flinch. Still, if I kneel to Mayfair today, I do not deserve this office anyway.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Warm grounded focus wrapping afternoon runs on Scottish spruce while sensing the storm upstairs.",
                    "whole_life_pressure": "Picked up fresh sourdough and apples near Borough Market for tonight's quiet dinner at their flat.",
                    "sensory_perceptions": {
                        "sight": "Imogen and Callum locking Act Two's chair seam cleanly on Ewan's spruce.",
                        "hearing": "Claire calling five-minute afternoon break.",
                        "touch_and_kinesthetics": "Warm wool scarf draped around her shoulders as she packs her bag.",
                        "smell": "Resin timber and autumn air.",
                        "taste": "Warm lemon water.",
                    },
                    "triggered_memories": ["Beat 206 catching Julian silently pacing by dark window glass counting 89.7% alone."],
                    "emotions": {
                        "surface_emotion": "steady_ensemble_pride",
                        "hidden_underlying_emotion": "quiet_certainty_that_julian_is_going_to_walk_off_south_bank_tonight_carrying_two_rivers_on_his_back",
                    },
                    "needs": ["Meet Julian on pure Offstage Parity tonight before Alistair Finch steals their evening too"],
                    "intentions": "Walk back over Southwark Bridge and wait for him inside their flat with phones off.",
                    "internal_monologue": "Alistair Finch walked upstairs an hour ago and nobody came back down smiling. Fine. When Julian unlocks our door tonight, I am not letting Mayfair stay for supper.",
                    "offscreen_activity": "Wraps afternoon run-through on Lyttelton's Sitka spruce with Imogen, Rafael, Hannah, and Callum and walks home to their Southwark flat.",
                },
            ],
        },
        "screenplay_beat": {"script": script212},
        "player_handoff": {
            "active_dilemma": "Alistair Finch just suspended Peter Halvorsen, froze £90,000 of National Theatre winter education grants via Thames Broadcast putting Harriet's post in Friday jeopardy, and signaled he is about to tempt 25-year-old Associate Director Nadia Patel directly.",
            "prompt": "Advance seven hours to 10:30 PM BST inside Julian and Simone's quiet Southwark flat under trg_offstage_parity_vow before Thursday morning's Covent Garden reckoning breaks.",
        },
    }

    return [(p209, beat209), (p210, beat210), (p211, beat211), (p212, beat212)]


def build_chunk_16_part_b() -> list[tuple[str, dict[str, Any]]]:
    """Beats 213-216: Two Keys on Borough Brick, Dawn Ledger Covent Garden Breaks, The Brass Pin in Covent Garden, Ewan's Brass Pins Under Load."""

    # =========================================================================
    # BEAT 213: Wed Oct 6, 2027 - 21:30:00Z (+7h from Beat 212; 10:30 PM BST)
    # Southwark Brick Flat, Borough, London.
    # Adult Intimacy #1 (50% non-graphic soft-erotic adult prose / 50% crisp
    # HBO fade-to-black into Beat 214 dawn reckoning) honoring trg_offstage_parity_vow.
    # Phones switched dark beside Beat 64's Grove Street key and London latch key.
    # Simone catches Julian's lingering strategist urge to cross Waterloo Bridge
    # and rescue 25-year-old Nadia Patel; Julian owns it unadorned without armor.
    # =========================================================================
    p213 = (
        "Seven hours later on Wednesday night, October 6, at ten-thirty PM inside our quiet brick flat "
        "near Borough Market as rain drifts softly across dark Southwark slate, I switch both our "
        "phones dark beside Beat Sixty-Four's Grove Street brass key and our plain London latch key "
        "on the narrow oak table under one low amber reading lamp. Pausing near the bookshelves where "
        "Simone stands in a soft charcoal silk slip dress with her hair unpinned across her shoulder, "
        "I answer her quiet, unblinking gaze cleanly under our Offstage Parity Rule before taking a "
        "single step closer: "
        '"Both phones dark beside our two keys, Simone, and zero Mayfair ledgers crossing this floor '
        "tonight. Take the raw truth before I kiss you, because you saw right through me walking over "
        "Southwark Bridge: when Alistair Finch dropped that icy hint about tempting Nadia Patel at "
        "three-thirty, my old strategist reflex itched to cross Waterloo Bridge tonight and guard her "
        "rehearsal room myself. Stopping my boots on this side of the river took everything this year "
        "taught me. Harriet's board, Covent Garden, and Broadway can wait until sunrise; right now "
        'leave the river outside the glass and stay close to me."'
    )
    script213 = "\n".join([
        "INT. SOUTHWARK BRICK FLAT - LONDON - NIGHT",
        "",
        "10:30 PM BST. Autumn drizzle beads dark Southwark panes. One amber lamp warms Beat 64's Grove Street brass key and their London latch key beside two silenced phones. Simone leans easy near the oak shelf in a soft charcoal silk slip dress.",
        "",
        "SIMONE",
        "You walked half of Southwark Bridge staring across toward Covent Garden like you were drafting Nadia Patel's rebuttal in your head, Julian. Good thing you switched your phone off before touching my coat rack.",
        "",
        "JULIAN",
        f"""Both phones dark beside our two keys, Simone, and zero Mayfair ledgers crossing this floor tonight. Take the raw truth before I kiss you, because you saw right through me walking over Southwark Bridge: when Alistair Finch dropped that icy hint about tempting Nadia Patel at three-thirty, my old strategist reflex itched to cross Waterloo Bridge tonight and guard her rehearsal room myself. Stopping my boots on this side of the river took everything this year taught me. Harriet's board, Covent Garden, and Broadway can wait until sunrise; right now leave the river outside the glass and stay close to me. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_southwark_flat", "emotional": "razor_unblinking_counterpressure -> unarmored_southwark_parity"}, "Julian admitted his strategist urge to rescue Nadia Patel cleanly under trg_offstage_parity_vow")}""",
        "",
        "Simone smiles slow and luminous, stepping smoothly across worn oak boards straight into his warmth as both hands cup the chilled sides of his face.",
        "",
        "SIMONE",
        f"""There is the man I actually live with. Nadia Patel stood on Waterloo Terrace yesterday and told both of you straight off about her Brixton rent; she does not need a rescue director crossing the bridge in the rain. And tonight neither of us owes Alistair Finch a single second of our quiet. Come here, Julian. {sc("M", "person_or_agent", "npc_simone", 25, {"location": "loc_southwark_flat", "emotional": "steady_ensemble_pride -> deeply_unarmored_sensual_trust", "social_relational": "deepened_mutual_southwark_home_intimacy_under_offstage_parity"}, "Simone met Julian in complete unguarded parity inside their Borough flat")}""",
        "",
        "Her mouth rises unhurriedly to meet his, lips parting warm beneath his deep, steady kiss as Julian's palms glide gently down smooth charcoal silk along her waist and lower back, drawing her flush against his chest.",
        "",
        "SIMONE",
        "Slow down right here. Let me feel your mouth warm along my throat and your hands steady on me while rain hits the roof.",
        "",
        "His lips trace softly from the corner of her mouth along her heated jawline to the quiet pulse below her ear and across her smooth collarbone. Her fingertips slip open the buttons of his dark cotton shirt, gliding warm over his chest as unhurried breath mingles close in the amber hush.",
        "",
        "SIMONE",
        "Right there, Julian. No Waterloo Bridge, no Friday hearings, just warm skin and quiet breath until dawn wakes up. Come to bed with me.",
        "",
        "Warm palms ease the slender charcoal strap softly off her shoulder, skin meeting heated skin without rush as she kisses him deep once more beside the bedroom doorway and clicks the amber lamp dark.",
        "",
        "FADE TO BLACK.",
    ])

    beat213 = {
        "turn_metadata": {
            "beat_id": 213,
            "scene_title": "Two Keys on Borough Brick",
            "location_id": "loc_southwark_flat",
            "in_world_timestamp": "2027-10-06T21:30:00Z",
            "in_world_day_label": "Wednesday, Oct 06, 2027 | 10:30 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "7 hours",
            "calendar_check": "Advances monotonically +7h from Beat 212 (Wed Oct 6 14:30:00Z -> 21:30:00Z; Wed 10:30 PM BST). Evening off theater property under trg_offstage_parity_vow.",
            "why_cut_here": "Delivers an earned, grounded consensual adult intimacy sequence (50% non-graphic soft-erotic prose + crisp HBO fade-to-black) honoring trg_offstage_parity_vow where Julian openly names his lingering rescue-strategist impulse and chooses real present closeness before Thursday's morning bombshell.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Simone wants Julian fully present inside their flat rather than silently directing Covent Garden from across Southwark Bridge; Julian wants unmasked closeness without hiding his fear for Nadia and Harriet.",
                    "what_if_they_fail": "Unspoken crisis obsession erodes Offstage Parity and turns their shared home back into a war room.",
                    "why_now": "10:30 PM Wednesday after Finch suspended Halvorsen and froze £90K off National Theatre's winter education budget.",
                },
                "value_charge_flip": "relational_presence: distracted_by_waterloo -> deeply_anchored_equal_closeness",
                "active_opposition_and_clock": "41 hours to Harriet's Friday 4:00 PM finance hearing; 4 days to Sunday's St. Mark Week 40 close; Finch moving on Nadia Patel tomorrow morning.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Watching a 25-year-old director get cornered by Mayfair reawakens Julian's old instinct to intervene from afar. SHOULD: Drop solitary strategy at the door and trust grown peers across both rooms.",
            "pressure_and_dilemma": "Honoring Offstage Parity requires putting down the chessboard even while real stakes burn across the river.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Fires cleanly inside their Borough flat; Julian admits his urge to rescue Nadia Patel without evasion, unlocking deeply earned mutual intimacy.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Left outside the latch until morning; Broadway's Week 40 storm approaches.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Eight days remain until October 14 twin openings.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Thames Broadcast's £90K retaliation remains live offstage until tomorrow's morning light.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "Simone's five-lead ensemble stands unified for Thursday tech.",
                },
                {
                    "trigger_id": "trg_cross_thames_clean_glass_union_front",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"],
                    "interaction_or_collision": "Julian deliberately honors his boundary and refuses to meddle across Waterloo Bridge overnight.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian admitted straight that Finch's hint about Nadia Patel triggered his old itch to cross Waterloo Bridge and manage Covent Garden",
                        "He stopped himself at the door and left phones dark beside Beat 64's key and their London key",
                    ],
                    "falsely_believes": [
                        "Alistair Finch will spend Thursday negotiating with lawyers rather than making an immediate triple-salary directing offer straight to Nadia Patel at dawn",
                    ],
                    "hides": [
                        "Deep quiet joy feeling how effortlessly Julian chooses honesty over control inside their flat now",
                    ],
                    "must_not_know": [
                        "That Finch's solicitor is delivering a full West End Director contract to Nadia Patel's Covent Garden desk at 8:00 AM tomorrow",
                    ],
                    "nested_tom": [
                        "Simone believes Nadia Patel will prove far tougher than Alistair Finch expects",
                    ],
                },
            },
            "cause_and_effect": "Finch's Beat 212 parting shot about ambitious 25-year-olds rattles Julian's old strategist reflex -> Because of that, Simone calls him on it cleanly inside their Borough flat under trg_offstage_parity_vow and Julian drops armor immediately -> Irreversible consequence: unmasked adult closeness anchors both of them cleanly before Thursday dawn's Covent Garden shock.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Offers anxious reassurance about how Julian will beat Alistair Finch tomorrow.",
                    "original_chosen_reaction": "Calls out his distracted walk across Southwark Bridge with dry affection, defends Nadia Patel's own spine, and claims their quiet room cleanly without theater armor.",
                    "new_light_reframe": "Deepens their adult partnership as true equals sharing a life rather than a crisis loop.",
                    "voice_fingerprint_check": "Grounded, unsentimental warmth ('she does not need a rescue director crossing the bridge in the rain').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical exhale letting Covent Garden and Harriet's board fall away beside the amber lamp.",
                    "whole_life_pressure": "Phones dark until 8:30 AM; Thursday tech call at Lyttelton starts at 10:30 AM.",
                    "sensory_perceptions": {
                        "sight": "Amber lamp glow softening dark charcoal silk and Beat 64's brass key on the oak table.",
                        "hearing": "Rain tapping Southwark slate roofs.",
                        "touch_and_kinesthetics": "Warm palms resting along his jaw; smooth silk gliding beneath his hands.",
                        "smell": "Rain air and warm cedar soap.",
                        "taste": "Red wine fading into warm closeness.",
                    },
                    "triggered_memories": ["Beat 206 Simone laying her warm hands on his shoulders beside the window to pull him out of solitary spreadsheets."],
                    "emotions": {
                        "surface_emotion": "unarmored_southwark_parity",
                        "hidden_underlying_emotion": "profound_quiet_gratitude_for_a_home_with_zero_performance",
                    },
                    "needs": ["Stay fully present inside their flat until sunrise"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Unarmored sensual ease knowing Julian never once tried to steer her mood or conceal a worry.",
                    "whole_life_pressure": "Vocal warmups at 9:30 AM before Lyttelton afternoon technical run.",
                    "sensory_perceptions": {
                        "sight": "Julian's dark shirt unbuttoned in warm amber lamplight.",
                        "hearing": "Rain ticking steadily along the brickwork outside.",
                        "touch_and_kinesthetics": "Warm lips tracing her jawline and smooth collarbone; steady hands at her waist.",
                        "smell": "Wool rain and warm skin.",
                        "taste": "Warmth.",
                    },
                    "triggered_memories": ["Beat 13 laying down the Offstage Parity Rule across his oak table eleven months ago."],
                    "emotions": {
                        "surface_emotion": "deeply_unarmored_sensual_trust",
                        "hidden_underlying_emotion": "fierce_certainty_that_building_a_shared_life_beats_every_spotlight",
                    },
                    "needs": ["Hold onto this quiet unhurried warmth before Thursday morning hits"],
                    "intentions": "Draw Julian into the bedroom and let the rain wash away Mayfair until sunrise.",
                    "internal_monologue": "Eleven months since that oak table in Hell's Kitchen, and he stopped himself on Southwark Bridge all by himself. Leave Alistair Finch out in the drizzle until morning.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nadia_patel",
                    "entity_type": "human",
                    "unconscious_effects": "Restless midnight nerves staring at her Brixton ceiling while Duke of York's future rests on her morning call.",
                    "whole_life_pressure": "Brixton rent transfer clears Friday; 8:00 AM Covent Garden call with Halvorsen barred from the building.",
                    "sensory_perceptions": {
                        "sight": "Streetlamp stripes across her rented bedroom wall.",
                        "hearing": "Late-night Brixton buses humming down the high road.",
                        "touch_and_kinesthetics": "Marked Hargrave prompt-book resting open beside her pillow.",
                        "smell": "Cold tea and damp brick.",
                        "taste": "Dry mouth.",
                    },
                    "triggered_memories": ["Beat 180 watching Julian stay silent in Row Four while Hannah and Callum solved a broken seam."],
                    "emotions": {
                        "surface_emotion": "taut_midnight_readiness",
                        "hidden_underlying_emotion": "dread_over_what_alistair_finch_is_bringing_to_covent_garden_at_eight_am",
                    },
                    "needs": ["Survive tomorrow's morning call without letting Finch divide her fourteen actors"],
                    "intentions": "Arrive at Duke of York's at 7:45 AM before Alistair's solicitor reaches the cast.",
                    "internal_monologue": "Peter is barred from the stage door tomorrow morning and Alistair wants a word in my office at eight sharp. Do not blink before coffee, Nadia.",
                    "offscreen_activity": "Prepares overnight in Brixton for an 8:00 AM Covent Garden morning call with Alistair Finch while Peter Halvorsen remains suspended outside.",
                },
            ],
        },
        "screenplay_beat": {"script": script213},
        "player_handoff": {
            "active_dilemma": "Morning approaches across Borough roofs after a deeply grounded night under Offstage Parity, with Alistair Finch stepping into Covent Garden at 8:00 AM to test Nadia Patel directly and Manhattan storm forecasts closing in on St. Mark.",
            "prompt": "Cut ten hours and ten minutes past the fade-to-black into Thursday morning at 8:40 AM BST inside the Southwark kitchen as Nadia Patel calls straight from Duke of York's stage door and Martha Rosen's 3:40 AM Manhattan storm update lands.",
        },
    }

    # =========================================================================
    # BEAT 214: Thu Oct 7, 2027 - 07:40:00Z (+10h 10m from Beat 213; 8:40 AM BST / 3:40 AM EDT)
    # Southwark Brick Flat - Kitchen - Morning.
    # Crisp HBO Fade-In aftermath! Phones power back on over two steaming mugs.
    # Double shock:
    # 1. Nadia Patel calls straight from Covent Garden stage-door alley: Alistair
    #    Finch just laid a full West End Director contract for Duke of York's Oct 14
    #    Opening Night on her desk at TRIPLE her Associate salary IF she lets the
    #    zero-residual US streaming crew rig the balcony Saturday morning!
    # 2. Martha Rosen emails at 3:40 AM EDT (couldn't sleep): Nadia Osei's honest
    #    NYT resident-cast profile lifted Thu/Fri advance to 90.3%, YET severe
    #    Atlantic coastal squalls hit Manhattan commuter rail forecasts for Friday
    #    evening, putting Week 40 straight on an 89.9%-90.1% razor's edge!
    # Simone warns Julian straight: DO NOT tell Nadia what to pick; she must
    # walk through her own Schedule Six test on her own spine!
    # =========================================================================
    p214 = (
        "Cutting ten hours and ten minutes past the fade-to-black into crisp Thursday morning light, "
        "October 7, at eight-forty AM inside our Southwark kitchen beside two steaming coffee mugs "
        "and our two brass house keys on the oak counter, I power my phone back on straight into a "
        "morning double-hit. First, Martha Rosen's sleepless three-forty AM Manhattan email reports "
        "Nadia Osei's Times profile lifted St. Mark's midweek advance to ninety-point-three percent "
        "just as Atlantic coastal squalls threaten Friday evening commuter rail walk-ups; second, "
        "Nadia Patel rings tight-voiced straight from Duke of York's alley revealing Alistair Finch "
        "just laid a full West End Director contract at triple salary onto her desk for October "
        "fourteenth IF she clears Saturday's zero-residual US camera load-in. Catching Simone's clear "
        "warning gaze across the mugs, I refuse to preach or steer a twenty-five-year-old artist "
        "across the river: "
        '"Take one slow breath in that alley, Nadia, and hear this first: nobody on South Bank gets '
        "to tell you to throw away triple salary and a twenty-five-year-old West End directing debut "
        "to satisfy our pride. Five months ago Alistair Finch laid triple scale in front of Rafael "
        "Vega with Schedule Six buried inside it, and we told Rafael the exact same thing: read every "
        "clause with Priya Subramanian in broad daylight, look your fourteen actors in the eye, and "
        "choose on your own spine. If you want Kenneth Hargrave and Priya beside you tomorrow "
        "afternoon at two o'clock, our Lyttelton doors stand open; either way, you owe me zero apology.\""
    )
    script214 = "\n".join([
        "INT. SOUTHWARK BRICK FLAT - KITCHEN - MORNING",
        "",
        "FADE IN.",
        "",
        "8:40 AM BST / 3:40 AM EDT. Pale October sun hits two stoneware mugs and both brass house keys on the oak counter. Simone leans steady in a soft oatmeal knit scrolling Martha's 3:40 AM email as Nadia Patel crackles urgent on speaker.",
        "",
        "SIMONE",
        "Manhattan update first before coffee cools: Nadia Osei's resident-cast piece in the Times pushed St. Mark's Thursday advance to ninety-point-three percent, yet Martha says an Atlantic coastal squall line hits New York commuter trains tomorrow night, putting Week Forty right back on a razor's edge.",
        "",
        "NADIA PATEL (V.O.)",
        f"""Sorry to break into breakfast, Julian and Simone. Alistair Finch met me at eight AM inside Covent Garden with Peter barred outside the door. He laid a full West End Director contract for Duke of York's October fourteenth right onto my desk at triple my Associate salary, zero breach threat, on one condition: I sign off on the zero-residual American camera crew rigging our balcony Saturday morning. {sc("M", "person_or_agent", "npc_nadia_patel", 75, {"emotional": "sharp_unsentimental_confrontation -> acute_career_temptation_crucible", "knowledge_gained": "Received Alistair Finch's formal triple-salary West End Director offer contingent on clearing Saturday's zero-residual US camera load-in"}, "Alistair Finch offered Nadia Patel full West End Director billing and triple pay to cross Equity's Clean-Glass line")}""",
        "",
        "NADIA PATEL (V.O.)",
        "My parents worked double factory shifts in Leicester for twenty years, Julian. Triple pay clears my student debt by Christmas and puts my name above St. Martin's Lane at twenty-five. Tell me straight what you think before ten AM call.",
        "",
        "Simone sets her mug quietly beside Julian's hand, dark eyes crystal clear and steady.",
        "",
        "SIMONE",
        "Do not tell her what to pick, Julian. She is twenty-five and standing in Rafael's exact May shoes.",
        "",
        "JULIAN",
        f"""Take one slow breath in that alley, Nadia, and hear this first: nobody on South Bank gets to tell you to throw away triple salary and a twenty-five-year-old West End directing debut to satisfy our pride. Five months ago Alistair Finch laid triple scale in front of Rafael Vega with Schedule Six buried inside it, and we told Rafael the exact same thing: read every clause with Priya Subramanian in broad daylight, look your fourteen actors in the eye, and choose on your own spine. If you want Kenneth Hargrave and Priya beside you tomorrow afternoon at two o'clock, our Lyttelton doors stand open; either way, you owe me zero apology. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "unarmored_southwark_parity -> grounded_non_coercive_clarity"}, "Julian refused to pressure Nadia Patel over Finch's triple-salary West End Director offer, echoing Beat 161's no-cages stance with Rafael")}""",
        "",
        "Silence stretches two crisp seconds over Covent Garden traffic noise before Nadia lets out a dry, steady exhale.",
        "",
        "NADIA PATEL (V.O.)",
        "Thank you for not lecturing me on art, Julian. I am taking Alistair's contract straight to Priya Subramanian at nine-thirty, and then I am putting it face-up in front of all fourteen actors at ten AM call. Wait for tomorrow at two.",
        "",
        "The line clicks off cleanly. Simone slides hot toast across the oak beside Julian's mug.",
        "",
        "SIMONE",
        "Putting Finch's private bribe face-up in front of fourteen actors at ten AM? Oh, Alistair picked the wrong twenty-five-year-old. Drink your coffee; Kenneth Hargrave just texted that his Lincoln's Inn clerk found something sharp in Schedule Nine.",
    ])

    beat214 = {
        "turn_metadata": {
            "beat_id": 214,
            "scene_title": "Dawn Ledger: Covent Garden Breaks",
            "location_id": "loc_southwark_flat",
            "in_world_timestamp": "2027-10-07T07:40:00Z",
            "in_world_day_label": "Thursday, Oct 07, 2027 | 8:40 AM BST",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 10 minutes",
            "calendar_check": "Advances monotonically +10h 10m from Beat 213 (Wed Oct 6 21:30:00Z -> Thu Oct 7 07:40:00Z; Thu 8:40 AM BST / 3:40 AM EDT). 7 days to Oct 14 twin openings.",
            "why_cut_here": "Crisp HBO dawn aftermath colliding Nadia Patel's agonizing Beat 161/Rafael parallel (triple salary & West End directing debut at 25 vs. selling out her cast's residuals) with St. Mark's coastal storm forecast and Kenneth Hargrave's Schedule Nine break.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Finch wants Nadia Patel to trade her cast's residuals for a career-making debut; Nadia wants honest non-manipulative counsel from Julian before 10 AM call.",
                    "what_if_they_fail": "If Julian preaches or coerces Nadia, he breaks his own anti-manipulation growth; if Nadia takes Finch's deal, Saturday's US cameras roll into Covent Garden and shatter the Cross-Thames Front.",
                    "why_now": "8:40 AM Thursday, eighty minutes before Covent Garden's 10:00 AM cast call.",
                },
                "value_charge_flip": "morning_peace: warm -> razor_crucible_across_covent_garden_and_manhattan",
                "active_opposition_and_clock": "80 minutes to 10 AM Covent Garden call; Friday 4:00 PM NT finance hearing; Friday night NYC Atlantic coastal squalls threatening St. Mark's 90.3% advance.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Alistair Finch just targeted Nadia Patel's exact working-class family reality with a wholly legal, career-defining West End directing offer. SHOULD: Leave her sovereign choice completely uncoerced, trusting daylight over moral pressure.",
            "pressure_and_dilemma": "Pressuring Nadia to turn down life-changing money for her Leicester parents is manipulative; letting her choose freely risks losing Covent Garden overnight.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone anchors Julian's instinct effortlessly over breakfast coffee, ensuring he does not slip into directing Nadia's life.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "St. Mark nudged up to 90.3% off Nadia Osei's profile, yet Friday evening coastal squalls directly threaten Clause Four's Week 40 close.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Seven days to October 14 twin openings.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Finch tries to clear Saturday's zero-residual US camera load-in by promoting Nadia Patel over Halvorsen.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "South Bank's five equal leads hold steady heading into Thursday tech.",
                },
                {
                    "trigger_id": "trg_cross_thames_clean_glass_union_front",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"],
                    "interaction_or_collision": "Nadia Patel's choice at 10:00 AM directly decides whether Covent Garden holds the front or breaks before Saturday's cameras arrive.",
                },
            ],
            "who_knows_what": {
                "npc_nadia_patel": {
                    "knows": [
                        "Alistair Finch offered her full West End Director billing and triple salary if she clears Saturday's zero-residual US camera load-in",
                        "Julian refused to lecture or guilt her, echoing Rafael's Beat 161 daylight test and inviting her to bring Priya and Kenneth tomorrow at 2 PM if she chooses",
                    ],
                    "falsely_believes": [
                        "The three reluctant commercial leads at Duke of York's will probably still refuse to vote against Finch's cameras at 10 AM",
                    ],
                    "hides": [
                        "Real physical tremor holding a triple-salary West End Director contract while thinking of her parents' factory shifts in Leicester",
                    ],
                    "must_not_know": [
                        "That Kenneth Hargrave's Lincoln's Inn clerk just found an ironclad Schedule Nine non-theatrical digital streaming consent block that strengthens her cast ballot enormously",
                    ],
                    "nested_tom": [
                        "Nadia believes laying Finch's private bribe face-up in front of all fourteen actors is the only honest way she can look at herself in the mirror",
                    ],
                },
                "npc_martha": {
                    "knows": [
                        "Nadia Osei's Times resident-cast feature lifted St. Mark's Thursday advance to 90.3%",
                        "Severe Atlantic coastal squalls are forecast to disrupt New York commuter rail Friday evening",
                    ],
                    "falsely_believes": [
                        "If Friday's storm stays mild, St. Mark can squeak past 90.0% Sunday and escape Clause Four cleanly",
                    ],
                    "hides": [
                        "Sleepless dread at 3:40 AM EDT staring at live radar maps over Manhattan",
                    ],
                    "must_not_know": [
                        "That Friday's storm will hit walk-ups hard enough to drag Week 40 down to 89.8% and fire Clause Four automatically Sunday night",
                    ],
                    "nested_tom": [
                        "Martha believes Julian will take zero comfort in 90.3% until Sunday's final curtain closes",
                    ],
                },
            },
            "cause_and_effect": "Finch acts on his Beat 212 parting shot by dangling a triple-salary West End directing debut straight in front of Nadia Patel at 8 AM -> Because of that, Julian honors Simone's reminder and refuses to manipulate Nadia, pointing straight back to Rafael's Beat 161 daylight standard -> Irreversible consequence: Nadia resolves to place Finch's private offer face-up before Priya Subramanian and all fourteen Covent Garden actors at 10 AM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nadia_patel",
                    "obvious_cliche_reaction": "Instantly shreds Finch's contract in righteous cinematic rage.",
                    "original_chosen_reaction": "Admits plainly that her parents worked factory shifts in Leicester and triple pay clears her debt by Christmas, then resolves to audit the offer in daylight with Priya and put it face-up before her fourteen actors.",
                    "new_light_reframe": "Makes her refusal in Beat 215 genuinely costly and unforgettable.",
                    "voice_fingerprint_check": "Unvarnished, grounded young working-class candor ('My parents worked double factory shifts in Leicester for twenty years').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet pride catching his own old savior reflex before speaking and letting Simone's single sentence keep him steady.",
                    "whole_life_pressure": "St. Mark coastal storm forecast; Kenneth Hargrave's Schedule Nine text; 10:30 AM Lyttelton tech.",
                    "sensory_perceptions": {
                        "sight": "Steaming black coffee beside two brass house keys in crisp autumn morning sun.",
                        "hearing": "Nadia Patel's tight, brave voice echoing from Covent Garden alley traffic.",
                        "touch_and_kinesthetics": "Warm stoneware mug steadying his palms.",
                        "smell": "Toasted sourdough and dark roast coffee.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Beat 161 telling Rafael Vega with four hundred dollars in his checking account that nobody owes this Co-Op a vow of poverty."],
                    "emotions": {
                        "surface_emotion": "grounded_non_coercive_clarity",
                        "hidden_underlying_emotion": "quiet_hope_that_nadia_and_kenneth_together_crack_finchs_stranglehold_tomorrow",
                    },
                    "needs": ["Read Kenneth Hargrave's Schedule Nine text and prepare for Friday's 2:00 PM Lyttelton caucus"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp admiration watching Julian honor Nadia's autonomy without preaching.",
                    "whole_life_pressure": "Morning vocal session and full Act One-Two crossover run at Lyttelton.",
                    "sensory_perceptions": {
                        "sight": "Kenneth Hargrave's text glowing on her phone beside the butter dish.",
                        "hearing": "Kettle clicking off in the quiet sunlit kitchen.",
                        "touch_and_kinesthetics": "Warm oatmeal knit sleeve brushing Julian's wrist as she passes toast.",
                        "smell": "Warm toast and coffee.",
                        "taste": "Lightly salted butter.",
                    },
                    "triggered_memories": ["Beat 163 watching Rafael lay Schedule Six flat on St. Mark's green-room table in front of Halvorsen."],
                    "emotions": {
                        "surface_emotion": "lucid_morning_steadiness",
                        "hidden_underlying_emotion": "fierce_solidarity_with_nadia_patel_facing_mayfair_at_twenty_five",
                    },
                    "needs": ["Keep South Bank's ensemble focused on Oct 14 craft while Covent Garden votes"],
                    "intentions": "Walk to Lyttelton beside Julian and check Kenneth Hargrave's Schedule Nine finding before lunch.",
                    "internal_monologue": "She is putting Finch's private director offer face-up in front of fourteen actors at ten AM. Alistair just made the worst mistake of his autumn.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_kenneth",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp retired-solicitor vindication holding the exact clause Alistair Finch's lawyers overlooked.",
                    "whole_life_pressure": "Formal executor notice must be drafted cleanly before Friday afternoon without breaching his valid live stage license.",
                    "sensory_perceptions": {
                        "sight": "Red ink underlining Schedule Nine of Martin Hargrave's October West End contract in Lincoln's Inn.",
                        "hearing": "Clerk printing two certified copies on heavy bond.",
                        "touch_and_kinesthetics": "Smooth fountain barrel resting between his fingers.",
                        "smell": "Old vellum files and fresh Earl Grey.",
                        "taste": "Bergamot tea.",
                    },
                    "triggered_memories": ["Beat 159 admitting painfully that his clerk missed Schedule Four's regional out-of-town preview rider."],
                    "emotions": {
                        "surface_emotion": "dry_lincolns_inn_precision",
                        "hidden_underlying_emotion": "quiet_fierce_satisfaction_that_his_uncles_estate_finally_holds_lawful_teeth_against_streaming_exploitation",
                    },
                    "needs": ["Deliver certified Schedule Nine notice cleanly at Lyttelton tomorrow at 2:00 PM alongside Priya and Nadia"],
                    "intentions": "Serve a formal executor courtesy notice on Finch's solicitors tomorrow morning before joining South Bank at 2:00 PM.",
                    "internal_monologue": "Schedule Four caught me sleeping in May, Alistair. Schedule Nine expressly requires executor written consent for any non-theatrical global digital streaming exploitation, and you never asked for my ink.",
                    "offscreen_activity": "Certifies Schedule Nine's non-theatrical digital streaming consent bar with his Lincoln's Inn clerk and notifies Julian ahead of Friday's 2:00 PM caucus.",
                },
            ],
        },
        "screenplay_beat": {"script": script214},
        "player_handoff": {
            "active_dilemma": "Nadia Patel is placing Alistair Finch's triple-salary West End Director offer face-up before Priya Subramanian and all fourteen Duke of York's actors while Kenneth Hargrave prepares his Schedule Nine finding and Harriet's Friday 4:00 PM finance hearing closes in.",
            "prompt": "Advance twenty-nine hours and twenty minutes to Friday afternoon at 2:00 PM BST on Lyttelton's Sitka spruce deck as Nadia Patel, Peter Halvorsen, Priya Subramanian, and Kenneth Hargrave deliver Covent Garden's verdict two hours before Harriet Benton's finance hearing.",
        },
    }

    # =========================================================================
    # BEAT 215: Fri Oct 8, 2027 - 13:00:00Z (+29h 20m from Beat 214; 2:00 PM BST / 9:00 AM EDT)
    # National Theatre South Bank, Lyttelton Stage (open midday Equity caucus).
    # Six days to Oct 14! Two hours before Harriet Benton's 4:00 PM NT finance hearing.
    # Nadia Patel arrives beside suspended Halvorsen, Priya, Kenneth Hargrave,
    # Clive, Ewan, Harriet, Tessa, Daniel, Imogen, and Simone.
    # 1. Nadia admits brutally her hands shook all night turning down triple pay and
    #    a West End debut at 25, lays Finch's unsigned Director contract beside Ewan's
    #    brass pins, and announces Duke of York's cast just voted 13 TO 1 in Priya's
    #    lawful Equity UK ballot refusing zero-residual broadcast equipment while
    #    continuing live Hargrave rehearsals so Finch cannot claim stage breach!
    # 2. Kenneth Hargrave drops his Lincoln's Inn thunderbolt: Schedule Nine of
    #    Martin Hargrave's October license expressly bars global digital streaming
    #    without written executor consent, killing Finch's zero-residual US stream!
    # 3. Real lingering cost: Finch STILL holds Peter Halvorsen suspended under his
    #    £180K breach threat, AND Harriet walks upstairs in two hours to fight for
    #    her job over Thames Broadcast's £90,000 education freeze!
    # =========================================================================
    p215 = (
        "Twenty-nine hours later on Friday afternoon, October 8, at two o'clock inside Lyttelton's "
        "work-lit stalls two hours before Harriet Benton's National Theatre finance hearing, I stand "
        "beside Simone, Imogen Adeyemi, Daniel, Tessa Byrne, Clive Henshaw, and Ewan MacAllister as "
        "Nadia Patel crosses Waterloo Bridge beside suspended Peter Halvorsen, Priya Subramanian, and "
        "Kenneth Hargrave. Listening in hushed respect as Nadia admits without heroics that refusing "
        "triple salary made her hands shake all night before laying Alistair Finch's unsigned Director "
        "contract flat beside Ewan's machined brass focus-lock pins and announcing Duke of York's cast "
        "just voted thirteen to one under Equity UK seal to block zero-residual US cameras while "
        "continuing live Hargrave rehearsals, and as Kenneth Hargrave lays his Schedule Nine digital "
        "streaming veto onto the table, I face Harriet and Halvorsen straight without pretending the "
        "war is won: "
        '"Remember this afternoon for the rest of your career, Nadia: thirteen actors out of fourteen '
        "stood up because you put Alistair's private cheque face-up on the green-room table instead of "
        "signing behind their backs. Combined with Kenneth Hargrave's Schedule Nine streaming bar, "
        "Finch's zero-residual American broadcast is dead before Saturday's trucks even park. Nobody "
        "pops corks yet: Peter still sits suspended under a one-hundred-eighty-thousand-pound breach "
        "threat, Harriet walks into South Bank's finance committee in two hours staring at ninety "
        "thousand frozen pounds, and Martha faces coastal squalls on Forty-Fourth Street tonight. "
        "Ewan and Clive, tomorrow at four-thirty we verify our brass-pinned wide lens dry with zero "
        "tape rolling so Nordic Art-House's Copenhagen desk puts real escrow paper behind Harriet.\""
    )
    script215 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON STAGE - AFTERNOON",
        "",
        "2:00 PM BST / 9:00 AM EDT. Bright work-lamps wash Ewan's Sitka spruce. Nadia Patel sets Alistair Finch's unsigned triple-salary West End Director contract flat beside Ewan's gleaming brass focus-lock pins as Halvorsen, Priya, Kenneth Hargrave, Harriet, Tessa, Daniel, Clive, Imogen, Simone, and Julian gather close.",
        "",
        "NADIA PATEL",
        f"""Do not applaud, anybody, because my hands shook until four AM staring at triple pay and my parents' Leicester mortgage. At ten AM I laid Alistair's Director contract face-up on Duke of York's tea table beside Priya's Equity ballot. Result certified ten minutes ago: thirteen to one! Thirteen actors formally invoked Equity UK's broadcast-equipment refusal barring Saturday's zero-residual US camera crew while continuing full live Hargrave rehearsals so Alistair cannot claim a single breach of stage contract! {sc("M", "person_or_agent", "npc_nadia_patel", 75, {"location": "loc_lyttelton_stage", "emotional": "acute_career_temptation_crucible -> fierce_unshakeable_ensemble_authority", "social_relational": "refused_finch_triple_salary_director_bribe_and_led_13_to_1_covent_garden_equity_ballot"}, "Nadia Patel rejected Finch's triple-pay Director offer and led Duke of York's cast to a 13-to-1 Equity broadcast-equipment refusal")}""",
        "",
        "IMOGEN",
        "Thirteen to one?! Two of those terrified commercial leads actually flipped when they saw you lay Finch's private offer on the table?! Bloody magnificent, Nadia!",
        "",
        "Kenneth Hargrave steps cleanly beside Priya Subramanian, laying a red-ribboned Lincoln's Inn notice directly atop Finch's unsigned Director pages.",
        "",
        "KENNETH",
        f"""And in May Alistair beat me on Schedule Four; today Schedule Nine returns the favor cleanly. Clause Nine of my uncle's October license grants live West End stage performance ONLY; any non-theatrical global digital streaming exploitation requires written Hargrave Estate consent, which Alistair never sought. My solicitors served formal streaming prohibition on Covent Garden at noon. {sc("N", "rule_or_effect", "trg_cross_thames_clean_glass_union_front", 75, {"activation_status": "firing", "intensity_level": "13_to_1_covent_garden_equity_ballot_plus_hargrave_schedule_nine_kills_finch_us_stream"}, "Covent Garden's 13-to-1 Equity ballot and Kenneth Hargrave's Schedule Nine notice killed Alistair Finch's zero-residual US stream", trigger_id="trg_cross_thames_clean_glass_union_front")}""",
        "",
        "HALVORSEN",
        "Zero-residual US streaming is dead on St. Martin's Lane, Priya. Still, do not mistake a blocked camera truck for peace: Alistair just refused to lift my formal suspension and insists he will still pursue one hundred eighty thousand in breach damages unless I resign from your Cross-Thames Front.",
        "",
        "HARRIET",
        "And my National Theatre finance hearing opens in exactly two hours at four PM over Thames Broadcast's ninety-thousand-pound education freeze. I need verifiable Nordic Art-House proof before Monday, Clive.",
        "",
        "JULIAN",
        f"""Remember this afternoon for the rest of your career, Nadia: thirteen actors out of fourteen stood up because you put Alistair's private cheque face-up on the green-room table instead of signing behind their backs. Combined with Kenneth Hargrave's Schedule Nine streaming bar, Finch's zero-residual American broadcast is dead before Saturday's trucks even park. Nobody pops corks yet: Peter still sits suspended under a one-hundred-eighty-thousand-pound breach threat, Harriet walks into South Bank's finance committee in two hours staring at ninety thousand frozen pounds, and Martha faces coastal squalls on Forty-Fourth Street tonight. Ewan and Clive, tomorrow at four-thirty we verify our brass-pinned wide lens dry with zero tape rolling so Nordic Art-House's Copenhagen desk puts real escrow paper behind Harriet. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_lyttelton_stage", "emotional": "grounded_non_coercive_clarity -> razor_mid_act_command"}, "Julian honored Nadia Patel's 13-to-1 triumph and locked Saturday's dry brass-pin verification for Nordic Art-House")}""",
        "",
        "EWAN",
        "Dry hardware check tomorrow at four-thirty, zero frames recorded, brass pins stamped tight by Gareth Price! Let Copenhagen see honest Scottish steel!",
    ])

    beat215 = {
        "turn_metadata": {
            "beat_id": 215,
            "scene_title": "The Brass Pin in Covent Garden",
            "location_id": "loc_lyttelton_stage",
            "in_world_timestamp": "2027-10-08T13:00:00Z",
            "in_world_day_label": "Friday, Oct 08, 2027 | 2:00 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "29 hours 20 minutes",
            "calendar_check": "Advances monotonically +29h 20m from Beat 214 (Thu Oct 7 07:40:00Z -> Fri Oct 8 13:00:00Z; Fri 2:00 PM BST / 9:00 AM EDT). 2 hours before Harriet's 4:00 PM NT finance hearing; 6 days to Oct 14.",
            "why_cut_here": "Delivers a soaring, earned payoff to Nadia Patel's crucible (13-to-1 Equity ballot after putting Finch's private triple-salary bribe face-up in front of her cast) paired with Kenneth Hargrave's surgical Schedule Nine legal strike, while preserving real unresolved pain (Halvorsen still suspended under £180K threat, Harriet walking into her 4 PM finance hearing, NYC coastal squalls looming tonight).",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nadia, Priya, and Kenneth want to permanently kill Finch's zero-residual US camera load-in before Saturday morning; Harriet needs real Nordic escrow backing before her 4 PM finance board snaps.",
                    "what_if_they_fail": "Even with Finch's US stream dead, Finch leaves Halvorsen suspended and Harriet loses her South Bank backing.",
                    "why_now": "Friday 2:00 PM BST, two hours before Harriet's 4:00 PM finance hearing and 18 hours before Saturday's Covent Garden camera trucks.",
                },
                "value_charge_flip": "covent_garden_leverage: finch_dominant -> shattered_on_streaming_yet_still_bleeding_on_suspension_and_funding",
                "active_opposition_and_clock": "2 hours to Harriet's 4:00 PM NT finance hearing; Halvorsen suspended under £180K claim; coastal squalls hitting Manhattan tonight ahead of Sunday's Week 40 Broadway close.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Nadia's 13-to-1 ballot and Kenneth's Schedule Nine veto just killed Alistair Finch's zero-residual US stream cold, yet Finch still holds Halvorsen suspended and Harriet still walks into a hostile 4:00 PM finance hearing. SHOULD: Convert Covent Garden's victory into ironclad Nordic hardware proof without breaking Daniel's unrecorded rule.",
            "pressure_and_dilemma": "Clive needs hardware verification for Copenhagen immediately, yet recording even one frame violates Daniel's three-week unrecorded Opening Night price; dry non-recording verification is the sole clean needle to thread.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian and Simone stand shoulder to shoulder on Lyttelton's spruce with zero backstage games.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Friday night Atlantic coastal squalls in Manhattan sit hours away from testing St. Mark's 90.3% midweek advance.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Six days to Oct 14 twin openings; Duke of York's cast continues live rehearsals under Nadia while Halvorsen stays legally barred from the building.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Dry brass-pin hardware verification set for Saturday 4:30 PM with zero tape rolling to protect Daniel's three-week unrecorded rule while feeding Nordic's Copenhagen underwriters.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "Imogen Adeyemi celebrates Nadia's 13-to-1 solidarity peer to peer.",
                },
                {
                    "trigger_id": "trg_cross_thames_clean_glass_union_front",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"],
                    "interaction_or_collision": "Fires at full statutory force: 13-to-1 Equity ballot + Schedule Nine streaming veto kill Finch's zero-residual US broadcast cold.",
                },
            ],
            "who_knows_what": {
                "npc_nadia_patel": {
                    "knows": [
                        "Duke of York's cast voted 13 to 1 to refuse Saturday's zero-residual camera equipment while continuing live stage rehearsals",
                        "Kenneth Hargrave's Schedule Nine streaming bar legally prevents Finch from running any non-theatrical global digital stream without executor ink",
                    ],
                    "falsely_believes": [
                        "Losing his US streaming contract will force Alistair Finch to reinstate Peter Halvorsen automatically by Saturday morning",
                    ],
                    "hides": [
                        "Quiet, trembling relief knowing her parents' dignity and her fourteen actors both survived intact",
                    ],
                    "must_not_know": [
                        "That Finch will hold Halvorsen suspended through the weekend to leverage a high-stakes Monday commercial settlement inside Duke of York's stalls",
                    ],
                    "nested_tom": [
                        "Nadia believes Julian's refusal to lecture her yesterday morning is the exact reason she felt free enough to walk into that green room honestly",
                    ],
                },
                "npc_alistair": {
                    "knows": [
                        "Nadia Patel rejected his triple-salary Director offer and led a 13-to-1 Equity UK cast ballot blocking Saturday's US camera load-in",
                        "Kenneth Hargrave's solicitors served a formal Schedule Nine streaming prohibition at noon",
                    ],
                    "falsely_believes": [
                        "Nordic Art-House will easily fund South Bank's £280K standalone without needing Duke of York's European co-distribution",
                    ],
                    "hides": [
                        "Sharp grudging respect for a twenty-five-year-old associate director who just outmaneuvered his St. Martin's Lane office without losing a single rehearsal hour",
                    ],
                    "must_not_know": [
                        "That Nordic Art-House's Copenhagen board is about to condition South Bank's immediate £90K advance on dual-house European distribution including Duke of York's",
                    ],
                    "nested_tom": [
                        "Alistair believes holding Halvorsen suspended over the weekend is his strongest remaining lever before Monday settlement talks",
                    ],
                },
            },
            "cause_and_effect": "Nadia Patel lays Finch's private triple-salary offer face-up before Covent Garden's cast -> Because of that, Duke of York's votes 13-to-1 under Equity UK while Kenneth Hargrave serves Schedule Nine's digital streaming prohibition -> Irreversible consequence: Finch's zero-residual US stream dies permanently, yet Halvorsen stays suspended and Harriet enters her 4:00 PM finance hearing demanding Saturday hardware proof for Nordic.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_kenneth",
                    "obvious_cliche_reaction": "Threatens to cancel Finch's entire October play in righteous anger.",
                    "original_chosen_reaction": "Stays scrupulously faithful to his Beat 141 solicitor ethics: leaves Finch's live West End stage license untouched while using Schedule Nine strictly to block unauthorized digital streaming.",
                    "new_light_reframe": "Rewards careful long-horizon contract continuity from Season 3 Beat 159.",
                    "voice_fingerprint_check": "Crisp Lincoln's Inn legal precision ('in May Alistair beat me on Schedule Four; today Schedule Nine returns the favor cleanly').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, fierce admiration watching Beat 180's postgraduate fellow outgrow every director's shadow in the room.",
                    "whole_life_pressure": "Two hours until Harriet's finance hearing; Manhattan storm forecast tonight.",
                    "sensory_perceptions": {
                        "sight": "Finch's crisp unsigned Director contract resting right beside Ewan's gleaming brass pins on raw spruce.",
                        "hearing": "Imogen's delighted Manchester burst cutting across the quiet stalls.",
                        "touch_and_kinesthetics": "Dry, grounded calm standing off the taped deck.",
                        "smell": "Sitka spruce and October rain from the stage door.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 165 reading Rafael's 11:52 PM email turning down triple scale over Schedule Six."],
                    "emotions": {
                        "surface_emotion": "razor_mid_act_command",
                        "hidden_underlying_emotion": "deep_unsentimental_pride_seeing_open_ledgers_multiply_across_a_rival_house",
                    },
                    "needs": ["Keep Saturday's dry brass-pin verification spotless for Copenhagen while bracing for Harriet's board ruling and Sunday's Broadway tally"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nadia_patel",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline settling into rock-solid twenty-five-year-old composure after surviving the hardest night of her life.",
                    "whole_life_pressure": "Brixton rent still clears Friday night; Duke of York's Act Two run starts at 4:00 PM sharp.",
                    "sensory_perceptions": {
                        "sight": "Ewan's bright machined brass pins resting atop Finch's unsigned letterhead.",
                        "hearing": "Kenneth Hargrave's crisp Schedule Nine legal notice echoing off concrete.",
                        "touch_and_kinesthetics": "Steady dry palms finally done shaking.",
                        "smell": "Resin spruce and Earl Grey from Kenneth's thermos.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Beat 179 walking into Sloane Square past Finch's 7:30 AM NDA memo beside five fellow apprentices."],
                    "emotions": {
                        "surface_emotion": "fierce_unshakeable_ensemble_authority",
                        "hidden_underlying_emotion": "sharp_focus_knowing_she_still_has_to_carry_covent_garden_rehearsals_until_halvorsen_returns",
                    },
                    "needs": ["Get back across Waterloo Bridge by 3:45 PM so Duke of York's actors never miss a single live beat"],
                    "intentions": "Collect Priya's stamped 13-to-1 Equity certificate and run Covent Garden Act Two on schedule.",
                    "internal_monologue": "Thirteen to one, and Schedule Nine just locked the balcony doors against those American trucks. Now walk straight back to St. Martin's Lane and rehearse like nobody gets to break this play.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "White-knuckled dread watching Atlantic rain sheets sweep across West Forty-Fourth Street.",
                    "whole_life_pressure": "Half of New Jersey Transit just posted 45-minute coastal squall delays ahead of tonight's 8:00 PM curtain.",
                    "sensory_perceptions": {
                        "sight": "Streaming rain hammering St. Mark's marquee outside the mezzanine glass.",
                        "hearing": "Box-office printer spitting out three storm-delay exchange slips.",
                        "touch_and_kinesthetics": "Cold coffee mug gripped tight beside her Week 40 forecast ledger.",
                        "smell": "Wet wool umbrellas in the lobby below.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Beat 77 watching a December nor'easter drop matinee attendance to 90.9%."],
                    "emotions": {
                        "surface_emotion": "grim_manhattan_storm_watch",
                        "hidden_underlying_emotion": "sinking_certainty_that_friday_night_walkups_are_about_to_drag_week_40_below_ninety",
                    },
                    "needs": ["Hold every paid seat possible tonight and Saturday to keep Week 40 above 90.0%"],
                    "intentions": "Work the lobby beside Greg Okafor and St. Mark's resident leads through tonight's squall.",
                    "internal_monologue": "London just beat Finch's US stream and good for them. Meanwhile New Jersey Transit is flooded out and tonight's walk-ups are drowning right in front of Clause Four.",
                    "offscreen_activity": "Monitors severe Atlantic coastal squalls hitting Manhattan commuter rail ahead of Friday evening's St. Mark performance.",
                },
            ],
        },
        "screenplay_beat": {"script": script215},
        "player_handoff": {
            "active_dilemma": "Nadia Patel's 13-to-1 Equity ballot and Kenneth Hargrave's Schedule Nine bar just killed Alistair Finch's zero-residual US stream, yet Halvorsen remains suspended, Harriet walks into her 4:00 PM NT finance hearing, and Manhattan squalls threaten St. Mark tonight.",
            "prompt": "Advance twenty-six hours and thirty minutes to Saturday afternoon at 4:30 PM BST on Lyttelton's Sitka spruce deck for Ewan's dry brass-pin lens verification, sharp ensemble turnaround friction, and Harriet's bruised South Bank board verdict.",
        },
    }

    # =========================================================================
    # BEAT 216: Sat Oct 9, 2027 - 15:30:00Z (+26h 30m from Beat 215; 4:30 PM BST / 11:30 AM EDT)
    # National Theatre South Bank, Lyttelton Stage.
    # Five days to Oct 14! First full twin-bill technical dress on Ewan's Sitka spruce.
    # 1. Dry hardware check: Ewan MacAllister threads his machined brass focus-lock
    #    pin through Clive's fixed wide 35mm lens inside the 15.4 dB wool baffle while
    #    Gareth Price stamps ZERO media card loaded (honoring Daniel's 3-week live-first
    #    rule while certifying specs for Nordic's Copenhagen officer!).
    # 2. Genuine Friction (someone_behaves_badly): Rafael snaps sharply at Callum
    #    and Imogen when Imogen's faster tempo pushes the 82-second spruce turnaround
    #    down to 76 seconds stressing Rafael's right knee, AND Hannah cuts coldly at
    #    Clive for stepping three feet past the rear baffle rail during notes! Julian
    #    stays silent in Row Four beside Beat 124's shut notebook, letting Imogen
    #    Adeyemi settle both the sightline and the deck rhythm on the wood!
    # 3. Harriet Benton returns from Friday's finance committee with bruised truth:
    #    her board held firm against Thames Broadcast's £90K squeeze ONLY by slapping
    #    a brutal 94.0% Opening-Week Paid-Capacity Floor on Lyttelton AND demanding
    #    Nordic's £280K escrow clear before Oct 14 curtain; right as Martha texts
    #    that Friday's Manhattan squall knocked walk-ups hard ahead of tomorrow!
    # =========================================================================
    p216 = (
        "Twenty-six hours later on Saturday afternoon, October 9, at four-thirty PM inside Lyttelton's "
        "work-lit auditorium five days before October fourteenth, I sit silent in Row Four with Beat "
        "One-Twenty-Four's stitched notebook shut flat on my knee as Gareth Price certifies zero "
        "recording media inside Clive Henshaw's brass-pinned wide thirty-five-millimeter housing so "
        "Copenhagen sees honest hardware without stealing one frame of Daniel's unrecorded air. "
        "When Rafael snaps sharply mid-turnaround because Imogen Adeyemi's faster tempo compressed "
        "our eighty-two-second spruce shift down to seventy-six seconds on his right knee, AND Hannah "
        "Doyle slices coldly across Clive for stepping three paces past the rear baffle rail during "
        "floor notes, I keep my boots off the timber while Imogen chairs the fix on the wood, then "
        "meet Harriet Benton's grim return from South Bank's finance committee squarely: "
        '"Thank you for keeping my mouth shut in Row Four, Imogen; seventy-six seconds looks heroic '
        "until Rafael blows his knee before October fourteenth, and Hannah is dead right that Clive's "
        "boots stay behind the rear circle rail even during dry tech. Now hear Harriet's finance "
        "verdict without sugarcoating a syllable: National Theatre's board stared down Thames "
        "Broadcast's ninety-thousand-pound threat ONLY by bolting a ninety-four-point-zero-percent "
        "Opening-Week paid-capacity mandate onto Lyttelton AND demanding verified Nordic escrow before "
        "Thursday curtain. Meanwhile Martha just messaged that last night's coastal storm hammered "
        "Manhattan walk-ups ahead of tomorrow's Week Forty close. Ten-thirty tomorrow night in the "
        "River Boardroom we face Broadway's exact audited decimal together.\""
    )
    script216 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON STAGE - AFTERNOON",
        "",
        "4:30 PM BST / 11:30 AM EDT. Ewan threads a bright brass focus-lock pin clean through Clive's wide 35mm lens inside the 15.4 dB wool baffle as Gareth Price stamps 'ZERO MEDIA LOADED.' Onstage, Rafael halts hard mid-cross beside Callum's sideways chair and Imogen.",
        "",
        "RAFAEL",
        f"""Hold the deck, Claire! Seventy-six seconds?! Imogen, you shaved six full seconds off the Edinburgh turnaround and forced a sharp right-knee pivot straight off the spruce seam! I survived Schedule Six and eight months on Forty-Fourth Street; do not shred my knee five days before Opening Night! {sc("M", "person_or_agent", "npc_rafael", 50, {"location": "loc_lyttelton_stage", "emotional": "deep_settled_sovereign_vindication -> bristling_physical_friction", "physiological": "healthy -> right_knee_strain_warning_from_76_second_pivot"}, "Rafael snapped during Saturday tech as the compressed 76-second shift strained his chronic Beat 152 right knee")}""",
        "",
        "Clive steps three paces down the rear side aisle toward the stalls rail to check sightlines; Hannah Doyle cuts straight across the house without lowering her voice.",
        "",
        "HANNAH",
        "And stop right there, Clive Henshaw! You stepped three feet past the rear circle baffle while actors are arguing blocking on wood! Brass pin or no brass pin, get back behind the glass rail!",
        "",
        "Clive freezes instantly, lifting both palms apologetically as he steps straight back behind the rear baffle.",
        "",
        "CLIVE",
        "Fair shout, Hannah; my mistake, back behind the rail. And Gareth, confirm for Copenhagen's escrow officer: zero cards loaded, fifteen-point-four decibels certified, brass focus-lock pin completely immobile.",
        "",
        "IMOGEN",
        f"""Hold your fire, Rafael; you are dead right about your knee, and I got greedy chasing speed. Claire, put us back at eighty-two seconds flat on Monday tech, zero tight lateral pivot on stage right, and Ewan can check the spruce seam height. Nobody breaks a partner five days before curtain. {sc("M", "person_or_agent", "npc_imogen", 25, {"emotional": "unbreakable_labor_solidarity_with_priya -> grounded_peer_deputy_command"}, "Imogen owned her tempo overreach cleanly on white spike tape without Row Four interference")}""",
        "",
        "Harriet Benton steps down the center aisle looking bruised and razor-taut, sliding a stamped South Bank board resolution beside Julian in Row Four.",
        "",
        "HARRIET",
        f"""National Theatre's finance board just refused to bow to Thames Broadcast's ninety-thousand-pound freeze, Julian, so I still have a desk. Here is the price they bolted onto my signature: Lyttelton MUST clear ninety-four-point-zero percent paid capacity across Opening Week, AND Nordic Art-House's escrow letter must settle before Thursday's curtain! {sc("N", "rule_or_effect", "trg_south_bank_autumn_repertory_transfer", 75, {"activation_status": "firing", "intensity_level": "nt_finance_board_imposes_94_0pct_opening_week_floor_and_pre_curtain_nordic_escrow"}, "National Theatre finance board imposed a hard 94.0% Opening-Week paid-capacity floor on Lyttelton to offset Thames Broadcast's £90K pullout", trigger_id="trg_south_bank_autumn_repertory_transfer")}""",
        "",
        "Julian keeps Beat 124's stitched notebook closed flat on his knee, glancing once at Martha's grim storm message before answering steady across the stalls.",
        "",
        "JULIAN",
        f"""Thank you for keeping my mouth shut in Row Four, Imogen; seventy-six seconds looks heroic until Rafael blows his knee before October fourteenth, and Hannah is dead right that Clive's boots stay behind the rear circle rail even during dry tech. Now hear Harriet's finance verdict without sugarcoating a syllable: National Theatre's board stared down Thames Broadcast's ninety-thousand-pound threat ONLY by bolting a ninety-four-point-zero-percent Opening-Week paid-capacity mandate onto Lyttelton AND demanding verified Nordic escrow before Thursday curtain. Meanwhile Martha just messaged that last night's coastal storm hammered Manhattan walk-ups ahead of tomorrow's Week Forty close. Ten-thirty tomorrow night in the River Boardroom we face Broadway's exact audited decimal together. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "razor_mid_act_command -> stark_pre_sunday_watchfulness"}, "Julian stayed strictly hands-off in Row Four during tech friction and braced the Co-Op for Sunday's Week 40 Broadway reckoning")}""",
    ])

    beat216 = {
        "turn_metadata": {
            "beat_id": 216,
            "scene_title": "Ewan's Brass Pins Under Load & South Bank's Audit",
            "location_id": "loc_lyttelton_stage",
            "in_world_timestamp": "2027-10-09T15:30:00Z",
            "in_world_day_label": "Saturday, Oct 09, 2027 | 4:30 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "26 hours 30 minutes",
            "calendar_check": "Advances monotonically +26h 30m from Beat 215 (Fri Oct 8 13:00:00Z -> Sat Oct 9 15:30:00Z; Sat 4:30 PM BST / 11:30 AM EDT). 5 days to Oct 14 twin openings.",
            "why_cut_here": "Certifies Ewan's brass focus-lock pin dry (zero frames recorded), delivers authentic ensemble craft friction (Rafael's Beat 152 right knee warning + Hannah snapping at Clive's sightline breach while Imogen owns her pace hands-off), and bolts National Theatre's brutal 94.0% Opening-Week mandate straight onto Sunday's Week 40 Broadway storm.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Harriet needs Nordic escrow and a 94.0% Opening Week to survive NT's board mandate; Rafael needs his right knee protected before Opening Night; Clive needs hardware verification for Copenhagen.",
                    "what_if_they_fail": "Rafael blows his knee before Oct 14 or NT pulls support if Nordic escrow stalls past Thursday.",
                    "why_now": "Saturday 4:30 PM, five days before Oct 14 curtain and 30 hours before Sunday's audited Week 40 Broadway close.",
                },
                "value_charge_flip": "technical_confidence: rising -> strained_by_knee_risk_and_94pct_mandate",
                "active_opposition_and_clock": "NT's new 94.0% Opening-Week floor; pre-curtain Nordic escrow requirement; Sunday 10:35 PM BST St. Mark Week 40 close after coastal storm.",
                "someone_behaves_badly": "Rafael snaps sharply at Imogen over his straining right knee, and Hannah Doyle cuts coldly across the stalls at Clive Henshaw for stepping three feet past the rear baffle rail.",
            },
            "core_problem": "IS: Beating Thames Broadcast's £90K squeeze still leaves Lyttelton strapped to a 94.0% Opening-Week floor, Rafael's knee flagging under faster turns, and Manhattan storm-battered ahead of Sunday. SHOULD: Hold ensemble discipline hands-off while bracing for Sunday's audited Broadway truth.",
            "pressure_and_dilemma": "Speeding up the twin-bill excites the room yet threatens Rafael's physical endurance; defending Harriet's board seat demands real cash proof from Nordic before Thursday without violating Daniel's unrecorded rule.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Strict rehearsal-room formality holds cleanly onstage.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Martha's Friday storm message warns Week 40 walk-ups took a hard hit ahead of Sunday's Clause Four verdict.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "NT finance board imposes a hard 94.0% Opening-Week paid-capacity floor plus pre-curtain Nordic escrow verification.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Zero-media dry hardware verification satisfies Daniel's unrecorded rule while setting up Copenhagen's Monday funding condition.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "Imogen exercises full equal peer leadership, owning her tempo overreach cleanly to protect Rafael's knee with zero director intervention.",
                },
                {
                    "trigger_id": "trg_cross_thames_clean_glass_union_front",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"],
                    "interaction_or_collision": "Ewan's brass focus-lock pin passes Gareth Price's dry physical immobilization audit at 15.4 dB.",
                },
            ],
            "who_knows_what": {
                "npc_rafael": {
                    "knows": [
                        "The 76-second compressed pivot jarred his chronic Beat 152 right knee",
                        "Imogen owned the tempo overreach immediately and moved Monday's reset back to 82 seconds",
                    ],
                    "falsely_believes": [
                        "Slowing Monday's reset back to 82 seconds will be enough by itself to keep his knee quiet through Thursday Opening Night",
                    ],
                    "hides": [
                        "Sharp private worry that his right knee actually stiffened harder than he let on onstage",
                    ],
                    "must_not_know": [
                        "That Wednesday morning's Equity UK physio check will require slowing the shift all the way to 86 seconds with a flush spruce ramp from Ewan",
                    ],
                    "nested_tom": [
                        "Rafael believes Imogen's zero-ego response proved why she truly belongs on Beat 1's white spike tape",
                    ],
                },
                "npc_clive": {
                    "knows": [
                        "Gareth Price certified Ewan's brass focus-lock pin dry with zero recording media at 15.4 dB",
                        "Harriet Benton needs verified Nordic Art-House escrow ahead of Thursday Oct 14 curtain",
                    ],
                    "falsely_believes": [
                        "Delivering today's dry hardware certificate to Copenhagen will automatically trigger an early £90,000 advance on South Bank alone",
                    ],
                    "hides": [
                        "Stung embarrassment after Hannah caught his boots three paces past the rear rail",
                    ],
                    "must_not_know": [
                        "That Nordic's Copenhagen underwriters will require dual-house European distribution including Duke of York's before releasing £90,000 upfront",
                    ],
                    "nested_tom": [
                        "Clive believes Daniel respected him noticeably more once he stepped back behind the rail without arguing with Hannah",
                    ],
                },
            },
            "cause_and_effect": "Saturday's dry brass-pin verification runs alongside full twin-bill tech -> Because of that, Rafael flags his straining knee, Imogen solves tempo friction hands-off, and Harriet reveals NT's 94.0% Opening-Week mandate just as Manhattan's Friday storm hits -> Irreversible consequence: the entire Co-Op converges Sunday night on Broadway's Clause Four verdict.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_imogen",
                    "obvious_cliche_reaction": "Gets defensive and accuses Rafael of resisting fresh energy.",
                    "original_chosen_reaction": "Admits straight she got greedy chasing speed, pulls Monday's shift cleanly back to 82 seconds, and calls Ewan to inspect the spruce seam height.",
                    "new_light_reframe": "Shows authentic ensemble maturity earned during her 10-day integration window.",
                    "voice_fingerprint_check": "Blunt, warm Manchester directness ('you are dead right about your knee, and I got greedy chasing speed').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep grounded pride watching Imogen defuse Rafael's temper without glancing once toward Row Four.",
                    "whole_life_pressure": "Sunday night Week 40 Broadway tally looming; Harriet's 94.0% mandate newly bolted onto next week.",
                    "sensory_perceptions": {
                        "sight": "Bright machined brass pin locked dead across Clive's matte black 35mm barrel.",
                        "hearing": "Hannah's crisp Irish bark echoing off concrete rear walls.",
                        "touch_and_kinesthetics": "Beat 124's full stitched notebook cool and closed across his knee.",
                        "smell": "Resin Sitka spruce and Scottish wool felt.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 152 Rafael rubbing his stiff knee during the 94-second transatlantic deck clash with Callum."],
                    "emotions": {
                        "surface_emotion": "stark_pre_sunday_watchfulness",
                        "hidden_underlying_emotion": "quiet_respect_for_harriet_refusing_to_kneel_to_thames_broadcast_even_under_board_fire",
                    },
                    "needs": ["Convene both continents Sunday night at 10:35 PM BST to face St. Mark's certified Week 40 close honestly"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Protective heat over his body colliding with fierce pride not wanting to look fragile five days before Opening Night.",
                    "whole_life_pressure": "Ice pack waiting in his dressing-room mini-fridge; mother flying from New Jersey Wednesday for Oct 14 Opening Night.",
                    "sensory_perceptions": {
                        "sight": "Fresh white spike tape cutting across pale Sitka spruce right beside Callum's sideways chair.",
                        "hearing": "Imogen owning her pace immediately without patronizing him.",
                        "touch_and_kinesthetics": "Dull hot throb along the outside of his right knee.",
                        "smell": "Timber dust and hot work-lamps.",
                        "taste": "Salt sweat.",
                    },
                    "triggered_memories": ["Beat 152 solving the 82-second crossfade bridge in New York so nobody took a bruise."],
                    "emotions": {
                        "surface_emotion": "bristling_physical_friction",
                        "hidden_underlying_emotion": "quiet_anxiety_that_his_right_knee_may_need_medical_care_before_thursday",
                    },
                    "needs": ["Ice his knee tonight and make sure Monday's reset protects his lateral pivot"],
                    "intentions": "Ice his knee after notes without raising alarms unless it swells further.",
                    "internal_monologue": "Good on Imogen for not making a drama out of it. Ice it hard tonight, wrap it Monday, and do not let Claire see me limp before Thursday.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_greg",
                    "entity_type": "human",
                    "unconscious_effects": "Sober union steadiness auditing Friday night's storm-battered Manhattan ticket stubs beside Martha.",
                    "whole_life_pressure": "Saturday evening and Sunday matinee still left to play before stamping Week 40 official.",
                    "sensory_perceptions": {
                        "sight": "Damp storm receipts stacked neat beside St. Mark's brass box-office grille.",
                        "hearing": "Manhattan wind rattling the West 44th Street awning.",
                        "touch_and_kinesthetics": "Yellow Equity clipboard resting flat across his forearm.",
                        "smell": "Wet pavement and lobby coffee.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Beat 132 stamping Week 21 at 89.1% and triggering Clause Four's very first fee freeze."],
                    "emotions": {
                        "surface_emotion": "unsentimental_union_vigilance",
                        "hidden_underlying_emotion": "quiet_ache_knowing_friday_nights_storm_probably_pushed_week_40_two_tenths_under_ninety",
                    },
                    "needs": ["Audit Saturday night and Sunday matinee to the exact tenth before tomorrow's 5:35 PM EDT transatlantic link"],
                    "intentions": "Verify every single paid ticket honestly with zero rounding or discount shortcuts.",
                    "internal_monologue": "Saturday night looks like ninety-point-six and Sunday matinee should clear ninety-one, yet Friday's storm killed walk-ups dead. Brace yourself, Julian and Martha; tomorrow's decimal is going to sting.",
                    "offscreen_activity": "Audits St. Mark's storm-hit Friday receipts alongside Saturday evening box office ahead of Sunday's certified Week 40 close.",
                },
            ],
        },
        "screenplay_beat": {"script": script216},
        "player_handoff": {
            "active_dilemma": "National Theatre's board just imposed a 94.0% Opening-Week floor and pre-curtain Nordic escrow deadline, Rafael's right knee flagged under compressed tech turns, and Manhattan's Friday storm hit St. Mark right before Sunday's audited Week 40 Clause Four verdict.",
            "prompt": "Advance thirty hours and five minutes to Sunday night at 10:35 PM BST inside National Theatre's River Boardroom linked live to St. Mark for the Midpoint Reversal: Greg Okafor's certified Week 40 Broadway tally.",
        },
    }

    return [(p213, beat213), (p214, beat214), (p215, beat215), (p216, beat216)]


def build_chunk_16_part_c() -> list[tuple[str, dict[str, Any]]]:
    """Beats 217-220: Eighty-Nine Point Eight Clause Four Fires Again, Copenhagen's Arithmetic, Four O'Clock in the Velvet Stalls, Sharing the Poster with Mayfair."""

    # =========================================================================
    # BEAT 217: Sun Oct 10, 2027 - 21:35:00Z (+30h 05m from Beat 216; 10:35 PM BST / 5:35 PM EDT)
    # National Theatre South Bank, River Boardroom linked live to St. Mark NYC.
    # MIDPOINT REVERSAL!
    # Greg Okafor certifies St. Mark's audited Week 40 close at 89.8% (two-tenths
    # short of 90.0%, after Saturday 90.6% and Sunday 91.2% could not erase Friday's
    # coastal squall drop).
    # CLAUSE FOUR FIRES AUTOMATICALLY (Week 39 89.7% + Week 40 89.8%): Julian's
    # Broadway director fees and Martha's producer fees freeze to ZERO entering
    # winter while 40 Broadway union workers collect 100% scale untouched!
    # Raw friction: Martha snaps straight across the Atlantic monitor at Daniel
    # over delaying Nordic's wire and puts a November 15 St. Mark closing notice
    # on the agenda unless a clean winter bridge clears!
    # PLANTS NEW TRIGGER #2: trg_broadway_clause_four_winter_bridge!
    # =========================================================================
    p217 = (
        "Thirty hours later on Sunday night, October 10, at ten-thirty-five PM inside National "
        "Theatre's dim River Boardroom overlooking dark Thames rain, I sit beside Simone, Imogen "
        "Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Tessa Byrne, Harriet Benton, "
        "and Gareth Price facing Martha Rosen and Greg Okafor live on St. Mark's Manhattan monitor. "
        "Watching Greg stamp Week Forty's audited close at eighty-nine-point-eight percent, two "
        "brutal tenths short of ninety after Friday's coastal squall wiped out walk-ups despite "
        "Saturday and Sunday rallying past ninety-one, Clause Four fires automatically to freeze my "
        "Broadway director fees and Martha's producer fees to zero entering winter. When Martha snaps "
        "across the screen at Daniel over delaying Nordic's cash and slaps a November fifteenth "
        "St. Mark closing notice onto the agenda, I countersign Greg's fee freeze without flinching "
        "and lay down our binding Winter Bridge Compact: "
        '"Stamp eighty-nine-point-eight percent in black ink, Greg and Gareth: two straight weeks '
        "under ninety, and Clause Four freezes my director fees and Martha's producer fees to zero "
        "Monday morning while forty Broadway union workers stay paid in full. Nobody sneers at "
        "Martha's closing warning; she is carrying Manhattan rent with zero cushion. Put this "
        "St. Mark Winter Solvency and Resident Bridge Compact into both union ledgers right now: "
        "zero fee waivers, zero discount dumping, and zero billionaire buyouts. St. Mark stays open "
        "past November fifteenth strictly gated on three audited marks inside thirty days: Lyttelton "
        "clearing Harriet's ninety-four-point-zero-percent Opening Week floor, Nordic Art-House's "
        "Clean-Glass escrow deposit clearing Barclays this week without breaking Daniel's three-week "
        "unrecorded rule, and St. Mark holding eighty-eight-point-five minimum while climbing back "
        'past ninety for two straight weeks. Eleven-fifteen tomorrow morning Clive brings Copenhagen\'s answer."'
    )
    script217 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - RIVER BOARDROOM - NIGHT",
        "",
        "10:35 PM BST / 5:35 PM EDT. Rain beads tall river glass. On St. Mark's live monitor, Greg Okafor stamps Week 40's audited 89.8% sheet beside a pale, fierce Martha Rosen as Julian, Simone, Imogen, Rafael, Hannah, Callum, Daniel, Claire, Tessa, Harriet, and Gareth watch from London.",
        "",
        "GREG (ON SCREEN)",
        f"""Audited Week Forty close at St. Mark: eighty-nine-point-eight percent. Saturday hit ninety-point-six and Sunday rallied to ninety-one-point-two, yet Friday's coastal rail squall dropped our seven-day average two-tenths short of ninety. Following Week Thirty-Nine at eighty-nine-point-seven, Clause Four of the Transatlantic Co-Op Guild Charter fires automatically at five-thirty-six PM: producer and director front-end fees freeze to zero effective Monday morning while all forty resident actors, crew, and stage managers stay paid at full scale. {sc("N", "rule_or_effect", "trg_transatlantic_coop_guild_charter", 100, {"activation_status": "firing", "intensity_level": "week_40_89_8pct_clause_four_automatic_fee_freeze_active_entering_winter"}, "St. Mark Week 40 closed at 89.8% following Week 39's 89.7%, firing Clause Four's automatic zero-fee freeze on Julian and Martha", trigger_id="trg_transatlantic_coop_guild_charter")}""",
        "",
        "Martha Rosen slaps a crisp white notice flat beside her Manhattan webcam, voice raw and wholly unvarnished.",
        "",
        "MARTHA (ON SCREEN)",
        f"""There is your poetic arithmetic, Daniel! Eight-nine-point-eight percent! Your noble three-week no-camera rule pushed Nordic's wire straight into November while Friday's storm pushed Julian and me to zero! I am not paying forty Broadway salaries out of thin air in November snow: unless verified escrow cash hits Barclays this week, I am putting a voluntary November fifteenth closing notice for St. Mark on the Co-Op docket tomorrow morning! {sc("M", "person_or_agent", "npc_martha", 75, {"emotional": "razor_blunt_cross_thames_hostility -> stark_winter_closing_ultimatum", "knowledge_gained": "Week 40 closed at 89.8% firing Clause Four's automatic fee freeze"}, "Martha put a voluntary Nov 15 St. Mark closing notice on the docket after Week 40 closed at 89.8%")}""",
        "",
        "DANIEL",
        "Go ahead and throw my three-week rule in my teeth, Martha; I knew it hurt when I said it Tuesday. Yet closing St. Mark while resident actors just fought back to ninety-one-point-two today kills half the reason we built this Co-Op!",
        "",
        "SIMONE",
        "Hold both tempers! Our resident cast rallied to ninety-one-point-two in a storm, Martha; they are not quitting Forty-Fourth Street, and Julian is absorbing zero fees right beside you.",
        "",
        "JULIAN",
        f"""Stamp eighty-nine-point-eight percent in black ink, Greg and Gareth: two straight weeks under ninety, and Clause Four freezes my director fees and Martha's producer fees to zero Monday morning while forty Broadway union workers stay paid in full. Nobody sneers at Martha's closing warning; she is carrying Manhattan rent with zero cushion. Put this St. Mark Winter Solvency and Resident Bridge Compact into both union ledgers right now: zero fee waivers, zero discount dumping, and zero billionaire buyouts. St. Mark stays open past November fifteenth strictly gated on three audited marks inside thirty days: Lyttelton clearing Harriet's ninety-four-point-zero-percent Opening Week floor, Nordic Art-House's Clean-Glass escrow deposit clearing Barclays this week without breaking Daniel's three-week unrecorded rule, and St. Mark holding eighty-eight-point-five minimum while climbing back past ninety for two straight weeks. Eleven-fifteen tomorrow morning Clive brings Copenhagen's answer. {sc("N", "rule_or_effect", "trg_broadway_clause_four_winter_bridge", 100, {"name": "The St. Mark Winter Solvency & Resident Bridge Compact", "activation_status": "active", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"], "condition": "Governs St. Mark Broadway's 30-day winter survival past Martha's Nov 15 closing notice after Week 39 (89.7%) and Week 40 (89.8%) fired Clause Four's automatic zero-fee freeze: bars fee waivers, flash discounts, and billionaire buyouts; keeps St. Mark open strictly contingent on (1) Lyttelton clearing NT Finance's 94.0% Opening-Week floor, (2) a verified Clean-Glass execution deposit clearing Barclays before Oct 14 without violating Daniel's three-week unrecorded live-first rule, and (3) St. Mark holding >=88.5% floor while rebuilding two consecutive >=90.0% weeks to thaw Clause Four.", "exceptions": ["Certified municipal transit or venue force majeure", "Unanimous Ensemble, Playwright, and Dual-Union solvency amendment"], "hard_invariants": ["Forbids waiving Julian's or Martha's Clause Four fee freeze, cutting resident Broadway wages, or trading perpetual streaming residuals for winter bridge cash"], "intensity_driver": "clause_four_frozen_at_89_8pct_awaiting_copenhagen_deposit_verdict", "cooldown_or_timer_hours": 720.0}, "Julian, Martha, Greg, Gareth, Tessa, and Harriet ratified the 30-day St. Mark Winter Solvency & Resident Bridge Compact after Week 40 closed at 89.8%", trigger_id="trg_broadway_clause_four_winter_bridge", targets=["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"])}""",
        "",
        "MARTHA (ON SCREEN)",
        f"""Zero waivers, zero fake cash, and a real November fifteenth floor. Signed, Julian. Bring me clean deposit money at eleven-fifteen tomorrow or start writing our Broadway closing speech. {sc("M", "person_or_agent", "pc_julian", 50, {"financial_state": "35k_personal_savings_returned_clean_but_broadway_director_fees_refrozen_to_zero_under_clause_four_week_40", "emotional": "stark_pre_sunday_watchfulness -> austere_zero_fee_resolve"}, "Julian countersigned Clause Four's automatic Week 40 fee freeze and launched the 30-day St. Mark Winter Bridge Compact")}""",
    ])

    beat217 = {
        "turn_metadata": {
            "beat_id": 217,
            "scene_title": "Eighty-Nine Point Eight: Clause Four Fires Again",
            "location_id": "loc_nt_river_room",
            "in_world_timestamp": "2027-10-10T21:35:00Z",
            "in_world_day_label": "Sunday, Oct 10, 2027 | 10:35 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "30 hours 5 minutes",
            "calendar_check": "Advances monotonically +30h 05m from Beat 216 (Sat Oct 9 15:30:00Z -> Sun Oct 10 21:35:00Z; Sun 10:35 PM BST / 5:35 PM EDT). Certified Week 40 close.",
            "why_cut_here": "Executes the Season 4 Midpoint Gut-Punch without cheap miracles: St. Mark closes Week 40 at 89.8%, firing Clause Four's automatic zero-fee freeze on Julian and Martha, triggering raw adult conflict with Daniel and Martha's Nov 15 closing warning, and planting trg_broadway_clause_four_winter_bridge.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Martha wants immediate verified escrow cash or a responsible Nov 15 Broadway closing notice; Julian wants a disciplined 30-day bridge keeping forty Broadway jobs alive without waiving Clause Four or violating Daniel's live-first rule.",
                    "what_if_they_fail": "St. Mark closes permanently November 15 while South Bank still faces Harriet's 94.0% Opening Week mandate.",
                    "why_now": "Sunday 10:35 PM BST / 5:35 PM EDT as Greg Okafor certifies Week 40 at 89.8%.",
                },
                "value_charge_flip": "transatlantic_solvency: precarious -> clause_four_frozen_under_nov_15_closing_clock",
                "active_opposition_and_clock": "Clause Four active zero-fee freeze; 30-day Nov 15 St. Mark closing clock; 4 days to Oct 14 twin openings & Harriet's pre-curtain Nordic escrow cutoff.",
                "someone_behaves_badly": "Martha Rosen vents raw, bitter fury straight across the Atlantic monitor at Daniel's three-week rule and puts St. Mark's closing notice squarely onto the docket.",
            },
            "core_problem": "IS: St. Mark missed 90.0% by two-tenths in a coastal storm, firing Clause Four live right when rejecting Thames Broadcast's £450K left zero immediate cash cushion. SHOULD: Absorb the real zero-fee penalty honestly and fight for clean upfront escrow tomorrow morning.",
            "pressure_and_dilemma": "Waiving Clause Four destroys the entire Co-Op Guild's moral foundation; refusing a waiver forces Julian and Martha to carry winter risk at zero fees while racing to unlock Copenhagen's execution deposit.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone backs Julian and St. Mark's resident actors sharply in the boardroom with zero offstage blur.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Fires at full deterministic force: Week 39 (89.7%) + Week 40 (89.8%) automatically freeze Julian's and Martha's Broadway front-end fees to zero.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Lyttelton's 94.0% Opening Week mandate is now directly welded onto St. Mark's winter survival.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Nordic Art-House's Monday 11:15 AM deposit ruling now decides BOTH Harriet's Thursday deadline and Martha's November 15 Broadway bridge.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "All five leads stand united witnessing Broadway's Clause Four hit.",
                },
                {
                    "trigger_id": "trg_cross_thames_clean_glass_union_front",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"],
                    "interaction_or_collision": "Refusing flat-fee buyouts directly created this acute cash squeeze, proving union solidarity carries genuine financial teeth.",
                },
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": [
                        "St. Mark closed Week 40 at 89.8%, automatically freezing both her producer fees and Julian's director fees under Clause Four",
                        "St. Mark stays open past November 15 strictly if Lyttelton clears 94.0%, Nordic wires clean execution deposit this week, and Broadway holds >=88.5%",
                    ],
                    "falsely_believes": [
                        "Nordic Art-House can wire a clean deposit tomorrow morning solely off South Bank's dry Saturday hardware check",
                    ],
                    "hides": [
                        "Deep quiet ache realizing she just lashed out at Daniel in front of the entire ensemble out of sheer winter terror",
                    ],
                    "must_not_know": [
                        "That Copenhagen's underwriters will demand a dual-house European deal including Alistair Finch's Duke of York's before advancing £90,000 this week",
                    ],
                    "nested_tom": [
                        "Martha believes Julian took the zero-fee hit without blinking purely to show Greg Okafor and both casts that Clause Four is never negotiable",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "His three-week unrecorded Opening Night rule directly contributed to Martha lacking immediate cash tonight as Clause Four fired at 89.8%",
                        "Tomorrow at 11:15 AM Clive Henshaw delivers Copenhagen's deposit decision",
                    ],
                    "falsely_believes": [
                        "Keeping Alistair Finch completely outside Nordic Art-House's Clean-Glass contract is already settled",
                    ],
                    "hides": [
                        "Heavy knot in his stomach realizing forty Broadway workers' November jobs now depend on Clive's morning envelope",
                    ],
                    "must_not_know": [
                        "That Copenhagen will force a direct Monday 4:00 PM summit inside Alistair Finch's own velvet stalls at Duke of York's",
                    ],
                    "nested_tom": [
                        "Daniel believes Martha hates his three-week rule tonight yet still respects that he never asked for a secret waiver",
                    ],
                },
            },
            "cause_and_effect": "Friday's Atlantic coastal squall drops St. Mark Week 40 to 89.8% -> Because of that, Clause Four automatically freezes Julian's and Martha's fees to zero and Martha threatens a Nov 15 closing notice -> Irreversible consequence: Julian plants trg_broadway_clause_four_winter_bridge, making Clive Henshaw's Monday 11:15 AM Copenhagen deposit verdict an existential hinge for both Manhattan and London.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Stands proudly declaring she does not care about money because Broadway rallied Sunday.",
                    "original_chosen_reaction": "Blasts Daniel's three-week rule straight across five time zones, places a real Nov 15 closing notice on the docket, and signs Julian's Winter Bridge Compact strictly on verifiable cash math.",
                    "new_light_reframe": "Refuses cozy wishful thinking and keeps Broadway's economics razor-authentic.",
                    "voice_fingerprint_check": "Sharp, unsparing Manhattan fiduciary urgency ('Bring me clean deposit money at eleven-fifteen tomorrow or start writing our Broadway closing speech').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sober, steady resolve absorbing a second Clause Four fee freeze without reaching for sympathy or bitterness.",
                    "whole_life_pressure": "Zero Broadway fees starting Monday morning; £35K returned in August is his sole personal cushion; 4 days to Oct 14.",
                    "sensory_perceptions": {
                        "sight": "89.8% stamped stark black on Greg Okafor's Manhattan sheet.",
                        "hearing": "Thames rain drumming against River Boardroom glass while Martha's sharp New York voice echoes.",
                        "touch_and_kinesthetics": "Cool oak table beneath both steady hands.",
                        "smell": "Cold filter coffee and damp wool coats.",
                        "taste": "Flat water.",
                    },
                    "triggered_memories": ["Beat 132 signing his first Clause Four freeze in April when St. Mark hit 89.1%."],
                    "emotions": {
                        "surface_emotion": "austere_zero_fee_resolve",
                        "hidden_underlying_emotion": "quiet_determination_not_to_let_forty_broadway_workers_pay_for_london_principles",
                    },
                    "needs": ["Hear Clive Henshaw's exact Copenhagen deposit arithmetic at 11:15 AM Monday"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Stung integrity absorbing Martha's attack without retreating from his three-week unrecorded Opening Night principle.",
                    "whole_life_pressure": "Lyttelton opening programme proof due back to printers by Tuesday noon.",
                    "sensory_perceptions": {
                        "sight": "Martha's white Nov 15 closing draft lying beside her webcam.",
                        "hearing": "Simone reminding the room that St. Mark's resident cast hit 91.2% today.",
                        "touch_and_kinesthetics": "Red pen gripped motionless inside his jacket pocket.",
                        "smell": "Rain air and ink.",
                        "taste": "Dry bitterness.",
                    },
                    "triggered_memories": ["Beat 147 Julian offering him a guilt-free exit on his Brooklyn mortgage back in April."],
                    "emotions": {
                        "surface_emotion": "guarded_defensive_resolve",
                        "hidden_underlying_emotion": "sharp_ache_watching_julian_take_zero_fees_again_without_blaming_him_once",
                    },
                    "needs": ["Find a way tomorrow morning to unlock Nordic's deposit without surrendering Oct 14's unrecorded air"],
                    "intentions": "Arrive early at 11:15 AM Monday to inspect Clive's Copenhagen paperwork line by line.",
                    "internal_monologue": "Julian did not throw my three-week rule back at me once even while his own pay just hit zero. Tomorrow morning at eleven-fifteen, figure out how to keep both plays alive.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_clive",
                    "entity_type": "human",
                    "unconscious_effects": "Anxious midnight exhaustion translating Copenhagen's blunt financial terms ahead of tomorrow's 11:15 AM briefing.",
                    "whole_life_pressure": "Nordic Art-House's managing partner just emailed final underwriting conditions from Copenhagen.",
                    "sensory_perceptions": {
                        "sight": "Two stark columns glowing on his kitchen laptop: £210K standalone vs. £360K dual-house with £90K upfront.",
                        "hearing": "Night trains rumbling past Vauxhall.",
                        "touch_and_kinesthetics": "Tired stiffness across his shoulders.",
                        "smell": "Cold tea and damp paper.",
                        "taste": "Stale mint.",
                    },
                    "triggered_memories": ["Beat 207 flying home from Copenhagen proud to hand South Bank £280K clean ink."],
                    "emotions": {
                        "surface_emotion": "grave_underwriting_dread",
                        "hidden_underlying_emotion": "realization_that_saving_broadways_winter_bridge_now_forces_julian_straight_into_alistair_finchs_office",
                    },
                    "needs": ["Present Copenhagen's dual-house arithmetic honestly at 11:15 AM without softening a single pound"],
                    "intentions": "Print both Nordic underwriting columns and bring Priya Subramanian straight to the River Boardroom at 11:15 AM.",
                    "internal_monologue": "Copenhagen loves Ewan's brass pins, yet they will not wire ninety thousand upfront without a second marquee title for European cinemas. Julian is going to hate hearing whose theatre unlocks that deposit.",
                    "offscreen_activity": "Receives Nordic Art-House's final Copenhagen underwriting terms conditioning a £90,000 immediate execution deposit on dual-house European distribution.",
                },
            ],
        },
        "screenplay_beat": {"script": script217},
        "player_handoff": {
            "active_dilemma": "MIDPOINT REVERSAL: St. Mark closed Week 40 at 89.8%, automatically firing Clause Four's zero-fee freeze on Julian and Martha and putting a Nov 15 Broadway closing notice on the docket under trg_broadway_clause_four_winter_bridge while all eyes turn to Clive Henshaw's Monday 11:15 AM Copenhagen deposit verdict.",
            "prompt": "Advance twelve hours and forty minutes to Monday morning at 11:15 AM BST inside the River Boardroom as Clive Henshaw unveils Copenhagen's brutal dual-house underwriting arithmetic and Kenneth Hargrave delivers Alistair Finch's 4:00 PM summit request.",
        },
    }

    # =========================================================================
    # BEAT 218: Mon Oct 11, 2027 - 10:15:00Z (+12h 40m from Beat 217; 11:15 AM BST / 6:15 AM EDT)
    # National Theatre South Bank, River Boardroom.
    # Three days to Oct 14 Twin Openings!
    # Clive Henshaw & Priya Subramanian lay Copenhagen's hard underwriting terms on oak:
    # - Standalone Lyttelton (after Daniel's 3-week delay) caps at £210,000 with ZERO
    #   upfront deposit until November capture (killing Martha's Broadway winter bridge
    #   AND failing Harriet's pre-curtain NT finance board requirement!).
    # - Dual-house European theatrical package (Lyttelton + Duke of York's Hargrave,
    #   reinstating Halvorsen under Ewan's brass pins & Priya's perpetual residuals)
    #   expands to £360,000 combined (£220K South Bank + £140K Duke of York's) AND
    #   wires an immediate non-refundable £90,000 execution deposit THIS WEEK!
    # Right at 11:25 AM, Kenneth Hargrave arrives with Alistair Finch's couriered
    # request: a 4:00 PM face-to-face settlement summit inside Duke of York's stalls
    # with Kenneth, Halvorsen, Nadia Patel, Priya Subramanian, and Julian!
    # =========================================================================
    p218 = (
        "Twelve hours and forty minutes later on Monday morning, October 11, at eleven-fifteen AM "
        "inside National Theatre's River Boardroom, three days before Thursday's twin Thames openings, "
        "I sit beside Tessa Byrne, Harriet Benton, Daniel, Simone, and Gareth Price as Clive Henshaw "
        "and Priya Subramanian spread Nordic Art-House's final Copenhagen underwriting sheet across "
        "the oak. Absorbing the brutal two-column trap, standalone Lyttelton capped at two hundred "
        "ten thousand with zero upfront deposit until November versus a three-hundred-sixty-thousand-"
        "pound dual-house European theatrical package wiring ninety thousand pounds immediately this "
        "week IF Duke of York's signs Clean-Glass beside us, just as Kenneth Hargrave steps in with "
        "Alistair Finch's couriered summons for a four o'clock settlement meeting inside Covent "
        "Garden's velvet stalls, I look straight across Daniel, Harriet, and Priya without blinking: "
        '"Look at the exact board Copenhagen just handed us, everybody: standalone South Bank leaves '
        "zero deposit before Thursday, which blows Harriet's board deadline AND hands Martha a "
        "November fifteenth Broadway closing notice while my fees sit at zero. Adding Duke of York's "
        "under Ewan's brass focus-lock pins and Priya's full perpetual residuals unlocks ninety "
        "thousand clean pounds this week, reinstates Peter Halvorsen beside Nadia Patel, and forces "
        "Alistair Finch's own house into union residuals permanently. We do NOT walk into Covent "
        "Garden begging, Daniel; at four o'clock Priya, Kenneth, Peter, Nadia, and I walk straight "
        "into Alistair's velvet stalls in broad daylight, hear every commercial string he tries to "
        'attach, and bring the exact text back to this room for a unanimous vote at six-fifteen."'
    )
    script218 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - RIVER BOARDROOM - LATE MORNING",
        "",
        "11:15 AM BST / 6:15 AM EDT. Crisp autumn light hits Clive Henshaw's two-column Copenhagen underwriting sheet before Julian, Tessa, Harriet, Daniel, Simone, Gareth, and Priya Subramanian.",
        "",
        "CLIVE",
        f"""Read both columns raw, everybody, because Copenhagen refused to sugarcoat a crown. Column One: Lyttelton standalone after Daniel's three-week Opening Night delay drops from two hundred eighty to two hundred ten thousand pounds, with ZERO advance deposit until November capture clears. Column Two: a dual-house London Clean-Glass theatrical double-feature pairing Lyttelton with Duke of York's Hargrave expands Nordic's pool to three hundred sixty thousand combined, two hundred twenty for South Bank, one hundred forty for Covent Garden, AND wires a non-refundable ninety-thousand-pound execution deposit straight to Barclays by Wednesday! {sc("W", "group_or_faction", "grp_production_equity", 50, {"resources": "nordic_standalone_210k_zero_advance_vs_dual_house_360k_with_90k_immediate_barclays_deposit"}, "Clive delivered Copenhagen's underwriting split requiring a dual-house Clean-Glass package to unlock £90K immediate deposit")}""",
        "",
        "HARRIET",
        "Zero advance under Column One breaks my Thursday finance board condition AND leaves Martha Rosen empty-handed under your Winter Bridge Compact! Ninety thousand cleared Wednesday saves both London and Forty-Fourth Street!",
        "",
        "DANIEL",
        "Wait a bloody second! Are you telling me saving Martha's forty Broadway workers now requires doing business with Alistair Finch three days before Opening Night?!",
        "",
        "The glass boardroom door opens quietly. Kenneth Hargrave steps inside holding a heavy cream Mayfair envelope, dry irony glinting behind his spectacles.",
        "",
        "KENNETH",
        f"""Speaking of St. Martin's Lane, Daniel. Schedule Nine and Nadia Patel's thirteen-to-one Equity ballot left Alistair Finch staring at a dead US stream and a suspended director seventy-two hours before opening curtain. Ten minutes ago his solicitors couriered a formal invitation: four o'clock today inside Duke of York's stalls with Priya, Peter Halvorsen, Nadia Patel, Julian, and myself to negotiate a Clean-Glass settlement. {sc("M", "person_or_agent", "npc_kenneth", 25, {"location": "loc_nt_river_room", "emotional": "dry_lincolns_inn_precision -> watchful_diplomatic_steel", "knowledge_gained": "Delivered Alistair Finch's 4:00 PM Duke of York's Clean-Glass settlement summons"}, "Kenneth Hargrave delivered Alistair Finch's invitation to a 4:00 PM summit inside Duke of York's stalls")}""",
        "",
        "PRIYA",
        "If Alistair signs Ewan's brass pins and full Equity UK perpetual residuals across all fourteen Covent Garden actors AND drops Peter's breach suit, British theatre streaming law changes overnight, Daniel. Still, expect him to name a brutal price.",
        "",
        "JULIAN",
        f"""Look at the exact board Copenhagen just handed us, everybody: standalone South Bank leaves zero deposit before Thursday, which blows Harriet's board deadline AND hands Martha a November fifteenth Broadway closing notice while my fees sit at zero. Adding Duke of York's under Ewan's brass focus-lock pins and Priya's full perpetual residuals unlocks ninety thousand clean pounds this week, reinstates Peter Halvorsen beside Nadia Patel, and forces Alistair Finch's own house into union residuals permanently. We do NOT walk into Covent Garden begging, Daniel; at four o'clock Priya, Kenneth, Peter, Nadia, and I walk straight into Alistair's velvet stalls in broad daylight, hear every commercial string he tries to attach, and bring the exact text back to this room for a unanimous vote at six-fifteen. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "austere_zero_fee_resolve -> razor_summit_readiness"}, "Julian accepted Finch's 4:00 PM Duke of York's summit on strict open-minutes ratification terms")}""",
        "",
        "SIMONE",
        "Six-fifteen back on Ewan's spruce with every single comma exposed, Julian. Watch Alistair's fine print; he never gives away velvet for free.",
    ])

    beat218 = {
        "turn_metadata": {
            "beat_id": 218,
            "scene_title": "Copenhagen's Arithmetic & Alistair's Trap",
            "location_id": "loc_nt_river_room",
            "in_world_timestamp": "2027-10-11T10:15:00Z",
            "in_world_day_label": "Monday, Oct 11, 2027 | 11:15 AM BST",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 40 minutes",
            "calendar_check": "Advances monotonically +12h 40m from Beat 217 (Sun Oct 10 21:35:00Z -> Mon Oct 11 10:15:00Z; Mon 11:15 AM BST / 6:15 AM EDT). 3 days to Oct 14 twin openings.",
            "why_cut_here": "Tightens the vise masterfully: Copenhagen refuses to wire £90K upfront on standalone Lyttelton alone, forcing Julian, Priya, Kenneth, Halvorsen, and Nadia Patel straight into Alistair Finch's gilded Covent Garden velvet stalls at 4:00 PM to save BOTH Harriet's board seat and Martha's Broadway winter bridge.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian, Harriet, and Priya need Nordic's immediate £90K execution deposit to save Broadway and NT; Finch needs Kenneth's Schedule Nine consent and Covent Garden's 13-to-1 cast back on board before Thursday.",
                    "what_if_they_fail": "South Bank gets £0 upfront, Harriet's board revolts, and St. Mark moves toward Nov 15 closure.",
                    "why_now": "Monday 11:15 AM, 4 hours 45 minutes before Finch's 4:00 PM Covent Garden summit and 72 hours before Oct 14.",
                },
                "value_charge_flip": "moral_isolation: pure_us_vs_them -> forced_into_mutual_leverage_inside_finchs_house",
                "active_opposition_and_clock": "4:00 PM Duke of York's summit; Wednesday Barclays clearing deadline for Harriet; 30-day Nov 15 St. Mark closing clock.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Pure ideological separation from Mayfair leaves £0 immediate deposit and kills St. Mark's Broadway winter bridge; engaging Finch risks swallowing commercial concessions that enrage Hannah and Daniel. SHOULD: Walk into Covent Garden armed with Schedule Nine and Equity's 13-to-1 ballot, and refuse any secret deal.",
            "pressure_and_dilemma": "Both Alistair Finch and the Co-Op hold real knives at each other's throats now, forcing an unsentimental adult negotiation where neither side walks away untouched.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone keeps Julian anchored on open-minutes ratification at 6:15 PM.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Julian's and Martha's Broadway front-end fees are officially frozen at zero as Monday opens.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Harriet requires Wednesday Barclays escrow clearance ahead of Thursday Oct 14 curtain.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Nordic's £360K dual-house Clean-Glass package (£220K South Bank + £140K Duke of York's) is the sole path to a £90K upfront Barclays deposit.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "All five leads will vote unanimously on Finch's exact text at 6:15 PM.",
                },
                {
                    "trigger_id": "trg_cross_thames_clean_glass_union_front",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"],
                    "interaction_or_collision": "Forces Alistair Finch himself to the table over Ewan's brass pins, Priya's perpetual residuals, and Halvorsen's reinstatement.",
                },
                {
                    "trigger_id": "trg_broadway_clause_four_winter_bridge",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"],
                    "interaction_or_collision": "Condition Two requires a verified Clean-Glass execution deposit clearing Barclays before Oct 14 to keep St. Mark open past Nov 15.",
                },
            ],
            "who_knows_what": {
                "npc_alistair": {
                    "knows": [
                        "Kenneth Hargrave's Schedule Nine notice and Covent Garden's 13-to-1 Equity ballot killed his zero-residual US stream",
                        "Nordic Art-House offered a £360K dual-house Clean-Glass theatrical package that solves South Bank's urgent cash crunch ONLY if Duke of York's signs",
                    ],
                    "falsely_believes": [
                        "Julian's pride over sharing a European poster and letting Hargrave hit cinemas two weeks earlier on Oct 28 might break South Bank's unanimity tonight",
                    ],
                    "hides": [
                        "Sharp commercial admiration realizing a two-house Nordic European release actually strengthens his own West End brand once his US stream died",
                    ],
                    "must_not_know": [
                        "That Thames Broadcast's corporate parent is already preparing an emergency High Court antitrust claim to punish both houses if they sign",
                    ],
                    "nested_tom": [
                        "Alistair believes Hannah Doyle will choke on sharing a cinema poster with Mayfair even if Julian accepts the arithmetic",
                    ],
                },
                "npc_clive": {
                    "knows": [
                        "Copenhagen will wire £90,000 immediate execution deposit by Wednesday solely on the £360K dual-house Clean-Glass package",
                        "Finch invited Julian, Priya, Kenneth, Halvorsen, and Nadia Patel to Duke of York's at 4:00 PM",
                    ],
                    "falsely_believes": [
                        "Finch will insist on adding a second moving close-up lens at Duke of York's",
                    ],
                    "hides": [
                        "Quiet awe that his single wide brass-pinned 35mm concept might actually capture BOTH major London autumn plays",
                    ],
                    "must_not_know": [
                        "That Finch will accept Ewan's brass pins cleanly and demand October 28 first-mover cinema capture instead",
                    ],
                    "nested_tom": [
                        "Clive believes Martha Rosen is going to kiss the telephone if £90,000 clears Barclays by Wednesday",
                    ],
                },
            },
            "cause_and_effect": "Sunday's 89.8% Clause Four freeze makes immediate upfront escrow mandatory -> Because of that, Clive's Monday Copenhagen split forces Julian, Priya, Kenneth, Halvorsen, and Nadia into Alistair Finch's 4:00 PM Duke of York's summit -> Irreversible consequence: the two bitterest rivals in London theatre sit down face to face inside Covent Garden's velvet stalls.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Agrees instantly to partner with Alistair Finch without hesitation.",
                    "original_chosen_reaction": "Recoils sharply at doing business with Finch three days before curtain, insisting every single syllable return to Lyttelton's open spruce floor for unanimous review at 6:15 PM.",
                    "new_light_reframe": "Preserves genuine institutional friction and foreshadows Hannah's fierce pushback in Beat 220.",
                    "voice_fingerprint_check": "Blunt, suspicious Brooklyn playwright cadence ('Are you telling me saving Martha's forty Broadway workers now requires doing business with Alistair Finch three days before Opening Night?!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Razor-clear unsentimental poise stepping straight into his fiercest rival's theatre with zero illusions.",
                    "whole_life_pressure": "First morning under zero Broadway fees; 4 hours 45 minutes to Duke of York's summit.",
                    "sensory_perceptions": {
                        "sight": "Two crisp Copenhagen financial columns laid beside Alistair's cream Mayfair summons.",
                        "hearing": "Daniel's incredulous groan echoing off glass.",
                        "touch_and_kinesthetics": "Cool oak table beneath dry fingertips.",
                        "smell": "Thames rain and crisp bond stationery.",
                        "taste": "Black espresso.",
                    },
                    "triggered_memories": ["Beat 111 walking into the Connaught drawing room flanked by Tessa and Hannah so nothing happened behind closed doors."],
                    "emotions": {
                        "surface_emotion": "razor_summit_readiness",
                        "hidden_underlying_emotion": "curious_edge_wondering_what_exact_price_alistair_finch_will_place_on_his_velvet_table_at_four",
                    },
                    "needs": ["Enter Duke of York's at 4:00 PM with Kenneth, Priya, Halvorsen, and Nadia Patel and bring back every word unfiltered"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_harriet",
                    "entity_type": "human",
                    "unconscious_effects": "Intense relief mixed with sharp caution seeing a real Wednesday Barclays lifeline open up.",
                    "whole_life_pressure": "South Bank's finance director expects proof of Nordic escrow clearance before Thursday 2:00 PM.",
                    "sensory_perceptions": {
                        "sight": "£90,000 immediate execution deposit circled in black ink on Clive's Column Two.",
                        "hearing": "Kenneth Hargrave explaining how Schedule Nine brought Alistair to the table.",
                        "touch_and_kinesthetics": "Silver spectacles gripped lightly between thumb and forefinger.",
                        "smell": "Paper and damp autumn air.",
                        "taste": "Green tea.",
                    },
                    "triggered_memories": ["Beat 212 staring at Thames Broadcast's £90K education suspension letter feeling her career wobble."],
                    "emotions": {
                        "surface_emotion": "taut_pragmatic_hope",
                        "hidden_underlying_emotion": "wary_awareness_that_alistair_finch_never_signs_a_loss_without_extracting_ego_blood",
                    },
                    "needs": ["Clear £90,000 into Barclays by Wednesday so both South Bank and Broadway breathe"],
                    "intentions": "Have National Theatre's legal counsel standing by at 6:15 PM to countersign immediately if the Co-Op ratifies.",
                    "internal_monologue": "Ninety thousand cleared Wednesday answers Thames Broadcast's ninety-thousand freeze pound for pound. Bring back terms the cast can swallow at six-fifteen, Julian.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Dry, steady calm waiting outside Covent Garden's coffee bar beside Nadia Patel ahead of 4:00 PM.",
                    "whole_life_pressure": "Three days to Opening Night; his Covent Garden cast needs him back on the apron tonight.",
                    "sensory_perceptions": {
                        "sight": "Duke of York's gleaming gold lettering across St. Martin's Lane.",
                        "hearing": "Covent Garden midday buskers and delivery vans.",
                        "touch_and_kinesthetics": "Unclicked Beat 45 silver pen tucked neat inside his wool breast pocket.",
                        "smell": "Rain-washed flagstones and espresso.",
                        "taste": "Dark coffee.",
                    },
                    "triggered_memories": ["Beat 169 warning Julian on Lothian Road that Alistair never stops moving pieces."],
                    "emotions": {
                        "surface_emotion": "cool_veteran_resolve",
                        "hidden_underlying_emotion": "fierce_gratitude_toward_nadia_patel_for_keeping_his_cast_whole_while_he_was_locked_out",
                    },
                    "needs": ["Walk back inside Duke of York's at 4:00 PM with Nadia Patel's credit intact and Finch's breach claim burned"],
                    "intentions": "Meet Julian, Priya, and Kenneth outside St. Martin's Lane at 3:55 PM.",
                    "internal_monologue": "Four o'clock in Alistair's own velvet stalls. He knows he lost the US stream; now watch how cleverly he prices his signature for Copenhagen.",
                    "offscreen_activity": "Meets Nadia Patel near St. Martin's Lane to review Duke of York's rehearsal notes ahead of Alistair Finch's 4:00 PM summit.",
                },
            ],
        },
        "screenplay_beat": {"script": script218},
        "player_handoff": {
            "active_dilemma": "Copenhagen requires a dual-house Clean-Glass package (£360K combined) to wire South Bank's urgent £90K execution deposit by Wednesday, sending Julian, Priya, Kenneth, Halvorsen, and Nadia Patel straight into Alistair Finch's 4:00 PM velvet-stalls summit at Duke of York's.",
            "prompt": "Advance four hours and forty-five minutes to 4:00 PM BST inside Duke of York's gilded velvet stalls in Covent Garden to negotiate face to face with Alistair Finch.",
        },
    }

    # =========================================================================
    # BEAT 219: Mon Oct 11, 2027 - 15:00:00Z (+4h 45m from Beat 218; 4:00 PM BST / 11:00 AM EDT)
    # Duke of York's Theatre, St. Martin's Lane, Covent Garden - Velvet Stalls!
    # Iconic HBO negotiation set-piece. Zero cartoonish villains, zero groveling!
    # Alistair Finch sits immaculate in crimson Row Four facing Julian, Priya
    # Subramanian, Kenneth Hargrave, Peter Halvorsen, and Nadia Patel.
    # 1. Finch concedes cleanly that Schedule Nine + 13-to-1 killed his US stream,
    #    drops his £180,000 breach claim against Halvorsen, and reinstates Peter
    #    immediately beside Associate Director Nadia Patel for Oct 14 Opening Night.
    # 2. Finch's brilliant counter-price to unlock Nordic's £360K dual-house pool
    #    (£220K South Bank + £140K Duke of York's, £90K immediate Wednesday deposit)
    #    under Ewan's brass pins & Priya's full perpetual Equity UK/US residuals:
    #    (a) Equal top-tier co-billing beside National Theatre South Bank on Nordic's
    #        European cinema poster (zero "David vs. Goliath" press framing!).
    #    (b) Duke of York's shoots its brass-pinned Clean-Glass night OCTOBER 28,
    #        TWO FULL WEEKS BEFORE Lyttelton's November 11 capture, hitting 400
    #        Manchester/European cinemas FIRST while South Bank honors Daniel's
    #        3-week unrecorded oath!
    # =========================================================================
    p219 = (
        "Four hours and forty-five minutes later on Monday afternoon, October 11, at four o'clock "
        "inside the gilded crimson stalls of Covent Garden's Duke of York's Theatre, I step down the "
        "velvet aisle beside Priya Subramanian, Kenneth Hargrave, Peter Halvorsen, and Nadia Patel "
        "where Alistair Finch waits wholly alone in Row Four beside two clean contract folders. "
        "Listening without a flicker of triumph as Finch cleanly drops his one-hundred-eighty-"
        "thousand-pound breach claim, reinstates Peter Halvorsen beside Nadia Patel effective five "
        "o'clock today, accepts Ewan MacAllister's brass focus-lock pins and Priya's perpetual "
        "Equity UK residuals to unlock Nordic Art-House's three-hundred-sixty-thousand-pound dual-"
        "house package and our ninety-thousand-pound Wednesday deposit, AND then slides his sharp "
        "commercial price across the velvet armrests, equal top-tier London co-billing on Nordic's "
        "European poster plus Duke of York's capturing on October twenty-eighth two full weeks ahead "
        "of Lyttelton's November eleventh shoot, I answer him dead level across Row Four: "
        '"You lost your zero-residual US stream, Alistair, and still turned defeat into first-mover '
        "cinema access across four hundred screens two weeks ahead of us while keeping your Mayfair "
        "logo dead level with the National Theatre. Credit where earned: that is razor-sharp "
        "producing. Put three iron proofs inside your ink right now so I carry honest paper back "
        "across Waterloo Bridge: Peter's breach claim burned permanently, Nadia Patel's Associate "
        "Director credit and full perpetual Equity UK residuals locked for all fourteen Covent Garden "
        "actors alongside Ewan's brass pins, and zero interference with Daniel's three unrecorded "
        "live weeks on Scottish spruce. I do not sign alone, Alistair; our entire Co-Op votes on "
        'your exact text at six-fifteen tonight."'
    )
    script219 = "\n".join([
        "INT. DUKE OF YORK'S THEATRE, COVENT GARDEN - VELVET STALLS - AFTERNOON",
        "",
        "4:00 PM BST. Gilded proscenium boxes glow dimly above crimson velvet Row Four. Alistair Finch waits calmly beside two ivory contract folders as Julian, Priya Subramanian, Kenneth Hargrave, Peter Halvorsen, and Nadia Patel step down the aisle.",
        "",
        "ALISTAIR",
        f"""Welcome to St. Martin's Lane, Julian. Let us behave like professionals rather than pamphlets. Kenneth's Schedule Nine bar and Miss Patel's remarkably disciplined thirteen-to-one ballot buried my American commercial stream permanently. Therefore: my one-hundred-eighty-thousand-pound breach notice against Peter Halvorsen withdraws irrevocably at five o'clock today, Peter resumes full rehearsal command beside Nadia Patel tonight, and Duke of York's joins Nordic Art-House's three-hundred-sixty-thousand-pound Clean-Glass package under Ewan's brass focus-lock pins and Priya's full perpetual Equity UK residuals. {sc("M", "person_or_agent", "npc_alistair", 75, {"location": "loc_duke_of_yorks_stalls", "emotional": "glacial_institutional_counterstrike -> razor_pragmatic_commercial_pivot", "social_relational": "dropped_180k_breach_claim_and_reinstated_halvorsen_to_join_nordic_dual_house_clean_glass"}, "Alistair Finch dropped Halvorsen's £180K breach claim, reinstated him beside Nadia Patel, and agreed to Ewan's brass pins and Priya's perpetual residuals")}""",
        "",
        "HALVORSEN",
        "Wait for the second page, Priya. Alistair never concedes three points without pricing the fourth.",
        "",
        "Alistair smiles thinly, tapping two highlighted paragraphs on his ivory folder with zero warmth and total brilliance.",
        "",
        "ALISTAIR",
        "Naturally, Peter. You need my signature to unlock Nordic's ninety-thousand-pound Wednesday deposit for Harriet's board and Martha's Broadway house. Here is my exact commercial price: first, Duke of York's holds strict equal top-tier London billing beside National Theatre South Bank on Nordic's European cinema release, zero moralizing press slogans. Second, while South Bank honors Daniel's three-week unrecorded oath until November eleventh, Duke of York's captures Hargrave under brass-pinned Clean-Glass on October twenty-eighth, hitting four hundred UK and European cinemas two full weeks FIRST! Can your open republic stomach sharing a poster with Mayfair while I reach Manchester screens before you?",
        "",
        "NADIA PATEL",
        "October twenty-eighth gives our fourteen actors two clean weeks of live performances AND puts perpetual Equity UK residuals in every single contract, Peter. And Kenneth's Schedule Nine consent covers honest theatrical cinema cleanly.",
        "",
        "KENNETH",
        "Confirmed, provided Priya Subramanian signs off on every residual decimal and Ewan MacAllister inspects Covent Garden's lens pin personally.",
        "",
        "PRIYA",
        "Zero flat buyouts, zero algorithmic clip-slicing, perpetual equal-pool residuals on BOTH banks of the Thames. Alistair, you just helped unionize British live-capture cinema.",
        "",
        "JULIAN",
        f"""You lost your zero-residual US stream, Alistair, and still turned defeat into first-mover cinema access across four hundred screens two weeks ahead of us while keeping your Mayfair logo dead level with the National Theatre. Credit where earned: that is razor-sharp producing. Put three iron proofs inside your ink right now so I carry honest paper back across Waterloo Bridge: Peter's breach claim burned permanently, Nadia Patel's Associate Director credit and full perpetual Equity UK residuals locked for all fourteen Covent Garden actors alongside Ewan's brass pins, and zero interference with Daniel's three unrecorded live weeks on Scottish spruce. I do not sign alone, Alistair; our entire Co-Op votes on your exact text at six-fifteen tonight. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_duke_of_yorks_stalls", "emotional": "razor_summit_readiness -> unsentimental_rival_respect"}, "Julian held Finch to airtight union and reinstatement guarantees while bringing his October 28 first-mover price straight back to South Bank for a 6:15 PM unanimous vote")}""",
        "",
        "ALISTAIR",
        "Initialed and ready for six-fifteen, Julian. Do send my warm regards to Hannah Doyle when she sees my name beside hers on the poster.",
    ])

    beat219 = {
        "turn_metadata": {
            "beat_id": 219,
            "scene_title": "Four O'Clock in the Velvet Stalls",
            "location_id": "loc_duke_of_yorks_stalls",
            "in_world_timestamp": "2027-10-11T15:00:00Z",
            "in_world_day_label": "Monday, Oct 11, 2027 | 4:00 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 45 minutes",
            "calendar_check": "Advances monotonically +4h 45m from Beat 218 (Mon Oct 11 10:15:00Z -> 15:00:00Z; Mon 4:00 PM BST / 11:00 AM EDT). 3 days to Oct 14 twin openings.",
            "why_cut_here": "Stages a prestige-TV adult summit inside Alistair Finch's own velvet stalls where Finch neither melts down nor converts into a saint: he concedes the dead US stream, reinstates Halvorsen beside Nadia Patel, signs Ewan's brass pins and Priya's perpetual residuals, and extracts a razor-sharp commercial price (equal co-billing + Oct 28 first-mover European cinema shoot two weeks ahead of Lyttelton).",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian, Priya, Kenneth, Halvorsen, and Nadia want Finch's signature on Clean-Glass residuals and Halvorsen's reinstatement to unlock £90K; Finch wants equal top-tier cinema billing and Oct 28 first-mover European screen access.",
                    "what_if_they_fail": "No £90K deposit clears Wednesday, risking Harriet's South Bank board and Martha's Nov 15 St. Mark closing.",
                    "why_now": "Monday 4:00 PM, two hours before South Bank's 6:15 PM Co-Op roll call and 72 hours before Oct 14 curtain.",
                },
                "value_charge_flip": "rivalry_terms: zero_sum_warfare -> jagged_costed_coexistence_with_real_ego_price",
                "active_opposition_and_clock": "6:15 PM unanimous South Bank vote; Wednesday Barclays clearing; Oct 14 twin openings; Oct 28 vs. Nov 11 cinema capture clash.",
                "someone_behaves_badly": "Alistair Finch closes with a deliberately barbed, razor-polite parting jab naming Hannah Doyle's reaction to seeing his name beside hers on the European cinema poster.",
            },
            "core_problem": "IS: Winning historic perpetual residuals across both banks of the Thames AND rescuing St. Mark's Broadway bridge requires handing Alistair Finch equal European cinema billing and a two-week head start on screens. SHOULD: Let the entire ensemble judge that bitter trade honestly in daylight.",
            "pressure_and_dilemma": "Saying no preserves pure anti-Mayfair pride at the direct cost of forty Broadway jobs and fourteen Covent Garden actors' residuals; saying yes makes Hannah Doyle and Daniel swallow seeing Alistair Finch hit Manchester screens two weeks first.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian refuses to sign unilaterally, bringing every clause straight back to Simone and the full ensemble at 6:15 PM.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Unanimous ratification across ensemble and unions remains strictly required for any commercial co-presentation deal.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Halvorsen's reinstatement restores the full sporting October 14 artistic rivalry across Waterloo Bridge.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Splits capture cleanly into Oct 28 (Duke of York's) and Nov 11 (Lyttelton after Daniel's 3 unrecorded weeks) for £360K combined (£220K South Bank / £140K Duke of York's).",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "Imogen Adeyemi and all four peers hold equal single-veto power at 6:15 PM.",
                },
                {
                    "trigger_id": "trg_cross_thames_clean_glass_union_front",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"],
                    "interaction_or_collision": "Alistair Finch formally capitulates on zero-residual buyouts, agreeing to Ewan's brass focus-lock pins and Priya's perpetual Equity UK residuals across Covent Garden.",
                },
                {
                    "trigger_id": "trg_broadway_clause_four_winter_bridge",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"],
                    "interaction_or_collision": "Unlocks South Bank's £90,000 immediate execution deposit clearing Barclays Wednesday if ratified at 6:15 PM.",
                },
            ],
            "who_knows_what": {
                "npc_halvorsen": {
                    "knows": [
                        "Alistair Finch withdrew his £180,000 breach claim permanently and reinstated him beside Nadia Patel effective 5:00 PM today",
                        "Duke of York's will capture Hargrave under Ewan's brass pins and full Equity UK perpetual residuals on October 28 if South Bank ratifies at 6:15 PM",
                    ],
                    "falsely_believes": [
                        "Thames Broadcast's managing director will quietly fold once both houses sign with Nordic Art-House",
                    ],
                    "hides": [
                        "Profound quiet exhilaration walking back onto St. Martin's Lane's stage tonight beside Nadia Patel with zero residuals surrendered",
                    ],
                    "must_not_know": [
                        "That Thames Broadcast's corporate parent is already assembling an emergency London High Court antitrust writ to serve on Opening Night",
                    ],
                    "nested_tom": [
                        "Halvorsen believes Julian's hardest job tonight is convincing Hannah Doyle to swallow sharing a poster with Alistair Finch",
                    ],
                },
                "npc_alistair": {
                    "knows": [
                        "He locked equal top-tier European cinema billing and an October 28 first-mover shoot two weeks ahead of Lyttelton",
                        "His £180K breach claim against Halvorsen is withdrawn and Priya's perpetual residuals govern Covent Garden",
                    ],
                    "falsely_believes": [
                        "Thames Broadcast's managing director will grumble over port at the Garrick yet stay out of the High Court",
                    ],
                    "hides": [
                        "Dry, unmistakable relish knowing he just turned a brutal labor defeat into profitable October 28 European cinema dominance",
                    ],
                    "must_not_know": [
                        "That Thames Broadcast's corporate parent will drag BOTH Nordic's £360K deal AND Julian's Co-Op into High Court seventy-five minutes before Thursday's curtain",
                    ],
                    "nested_tom": [
                        "Alistair believes Julian Kaczmarek finally recognizes that commercial steel does not vanish just because a union wins a clause",
                    ],
                },
            },
            "cause_and_effect": "Julian, Priya, Kenneth, Halvorsen, and Nadia confront Alistair Finch inside Duke of York's velvet stalls -> Because of that, Finch reinstates Halvorsen and accepts Ewan's brass pins plus perpetual residuals while demanding equal co-billing and an Oct 28 first-mover shoot -> Irreversible consequence: Julian carries Finch's initialed text straight back across Waterloo Bridge for a jagged, fiercely contested 6:15 PM Co-Op roll call.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Vows petty revenge or collapses dramatically into repentance.",
                    "original_chosen_reaction": "Pivots with icy commercial brilliance: accepts the union residual floor cleanly, reinstates Halvorsen so his Oct 14 opening succeeds, and secures equal billing plus a two-week first-mover cinema advantage on Oct 28.",
                    "new_light_reframe": "Makes the victory taste genuinely complex and adult rather than cleanly triumphant.",
                    "voice_fingerprint_check": "Crisp, razor-poised West End chessmaster ('Can your open republic stomach sharing a poster with Mayfair while I reach Manchester screens before you?').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp respect for an opponent who refuses to play stupid, colliding with real apprehension over Hannah's reaction at 6:15 PM.",
                    "whole_life_pressure": "Two hours until South Bank's unanimous roll call; still earning zero Broadway fees under Clause Four.",
                    "sensory_perceptions": {
                        "sight": "Gilded crimson boxes towering above Alistair's ivory folder in Row Four.",
                        "hearing": "Finch's dry velvet baritone naming Hannah Doyle before stepping back.",
                        "touch_and_kinesthetics": "Heavy cream contract tucked securely inside his wool coat.",
                        "smell": "Old West End velvet dust and cedar cologne.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Beat 187 Finch standing calmly in Row Four of Edinburgh's Royal Lyceum holding a paid thirty-five-pound matinee stub."],
                    "emotions": {
                        "surface_emotion": "unsentimental_rival_respect",
                        "hidden_underlying_emotion": "sting_of_pride_knowing_finch_hits_four_hundred_cinemas_two_weeks_ahead_of_south_bank",
                    },
                    "needs": ["Present Finch's exact initialed terms to the entire Co-Op at 6:15 PM without hiding a single sting"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_priya",
                    "entity_type": "human",
                    "unconscious_effects": "Electric union triumph tempered by total realism over Alistair Finch's poster vanity.",
                    "whole_life_pressure": "Needs Gareth Price and Greg Okafor to co-sign the dual-house residual rider before Tuesday noon so Barclays clears Wednesday.",
                    "sensory_perceptions": {
                        "sight": "Alistair Finch's sharp initials sitting right beneath perpetual equal-pool residual decimals.",
                        "hearing": "Nadia Patel's calm voice validating the fourteen Covent Garden actors' terms.",
                        "touch_and_kinesthetics": "Red-tabbed union folio clasped tight under her arm.",
                        "smell": "Velvet theatre air and fresh ink.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Beat 194 exposing Paragraph Eleven's fifteen-second clip-slicing and £1,500 buyout three weeks ago."],
                    "emotions": {
                        "surface_emotion": "fierce_historic_vindication",
                        "hidden_underlying_emotion": "sharp_awareness_that_hannah_doyle_still_has_single_veto_power_tonight",
                    },
                    "needs": ["Help South Bank's cast see the historic magnitude of unionizing Covent Garden without trampling Hannah's real history with Finch"],
                    "intentions": "Walk straight back across Waterloo Bridge beside Julian for the 6:15 PM roll call.",
                    "internal_monologue": "Alistair Finch just initialed perpetual equal-pool residuals and brass-pinned glass across fourteen West End actors. Let him have October twenty-eighth on a poster; British Equity just won twenty years.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Razor skepticism waiting on Lyttelton's spruce deck for Julian to return from Covent Garden.",
                    "whole_life_pressure": "Evening lighting dress starts at 7:00 PM sharp.",
                    "sensory_perceptions": {
                        "sight": "Beat 124's stitched notebook sitting beside Callum's sideways wooden chair on pale spruce.",
                        "hearing": "Imogen and Simone warming up vocals near the stage-left wings.",
                        "touch_and_kinesthetics": "Warm mug of Earl Grey cradled between chilled fingers.",
                        "smell": "Resin spruce and theatre dust.",
                        "taste": "Strong black tea.",
                    },
                    "triggered_memories": ["Beat 100 watching Alistair Finch chop paragraph four off her 2023 Donmar withdrawal memo for Fleet Street."],
                    "emotions": {
                        "surface_emotion": "cool_wary_guard",
                        "hidden_underlying_emotion": "deep_gut_revulsion_at_seeing_alistair_finchs_name_anywhere_near_their_work",
                    },
                    "needs": ["Read every single syllable Julian brings back from Duke of York's before deciding whether to use her single veto"],
                    "intentions": "Listen coldly at 6:15 PM and refuse any deal that smells like whitewashing Mayfair.",
                    "internal_monologue": "Alistair Finch sliced my own 2023 Donmar letter in half and paid Philippa Shaw forty-five thousand pounds to destroy us. Whatever Julian brings off St. Martin's Lane at six-fifteen better be worth swallowing glass.",
                    "offscreen_activity": "Waits onstage at Lyttelton beside Callum, Imogen, Simone, Rafael, Daniel, and Tessa ahead of the 6:15 PM ratification roll call.",
                },
            ],
        },
        "screenplay_beat": {"script": script219},
        "player_handoff": {
            "active_dilemma": "Alistair Finch dropped Halvorsen's £180K breach suit and initialed Ewan's brass pins and Priya's perpetual residuals unlocking Nordic's £90K Wednesday deposit, YET demands equal top-tier European cinema billing and an October 28 first-mover shoot two weeks ahead of Lyttelton.",
            "prompt": "Advance two hours and fifteen minutes to 6:15 PM BST back on Lyttelton's Sitka spruce deck for the jagged, high-friction Co-Op unanimous ratification vote where Hannah Doyle confronts Finch's poster price head-on.",
        },
    }

    # =========================================================================
    # BEAT 220: Mon Oct 11, 2027 - 17:15:00Z (+2h 15m from Beat 219; 6:15 PM BST / 1:15 PM EDT)
    # National Theatre South Bank, Lyttelton Stage (linked live to St. Mark NYC).
    # Julian lays Alistair Finch's initialed two-house Clean-Glass agreement flat
    # beside Ewan's brass focus-lock pins, hiding zero commas.
    # Fierce multi-sided friction (someone_behaves_badly):
    # - Hannah Doyle snaps razor-hard: sharing a European cinema poster with the man
    #   who cropped her 2023 Donmar memo and bribed Philippa Shaw turns her stomach!
    # - Imogen Adeyemi fires right back: Nadia Patel and 13 Covent Garden actors
    #   just won permanent perpetual residuals AND Manchester gets BOTH plays at £12!
    # - Daniel weighs Finch hitting screens 2 weeks early on Oct 28 against keeping
    #   his own Oct 14 unrecorded AND delivering £90,000 Wednesday to save 40
    #   Broadway workers under trg_broadway_clause_four_winter_bridge!
    # - Unanimous ratification lands with REAL SCARS: Hannah signs last explicitly
    #   on Equity minutes for Nadia's 14 actors and Broadway's 40 workers, NEVER as
    #   amnesty for Alistair Finch!
    # =========================================================================
    p220 = (
        "Two hours and fifteen minutes later at six-fifteen PM back on Ewan MacAllister's Sitka "
        "spruce deck with Martha Rosen and Greg Okafor connected live from St. Mark, I lay Alistair "
        "Finch's initialed ivory pages flat beside Ewan's machined brass pins without softening a "
        "single sting: two hundred twenty thousand for South Bank plus one hundred forty thousand for "
        "Covent Garden, ninety thousand immediate Wednesday Barclays deposit saving Harriet's board "
        "and Broadway's winter bridge, Halvorsen reinstated beside Nadia Patel, full perpetual Equity "
        "residuals across both houses, AND Alistair claiming equal top-tier poster billing plus "
        "October twenty-eighth first-mover capture two weeks ahead of our November eleventh night. "
        "When Hannah Doyle explodes across the spruce refusing to share a poster with the man who "
        "cropped her Donmar memo and Imogen Adeyemi fires straight back defending Nadia's fourteen "
        "actors and twelve-pound Manchester tickets, I keep my voice level and hand Hannah her full "
        "single-veto pen without guilt: "
        '"Nobody in this room tells Hannah Doyle to forget Philippa Shaw or her cropped Donmar memo, '
        "and Alistair specifically sent her his barbed regards knowing it would cut deep. Pick up "
        "your single-veto pen right now if sharing a poster with Mayfair breaks your spine, Hannah, "
        "and I will back your no vote without flinching. Just look at the exact weight sitting on the "
        "other pan of the scale before you decide: ninety thousand cleared Wednesday saving forty "
        "Broadway workers past November fifteenth, Harriet keeping her National Theatre desk, Daniel "
        "keeping three unrecorded live weeks starting Thursday, AND fourteen Covent Garden actors "
        "locking perpetual residuals forever under Ewan's brass pins. Give Gareth your honest vote, "
        'Hannah; zero pressure, zero amnesty for Mayfair."'
    )
    script220 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON STAGE - EARLY EVENING",
        "",
        "6:15 PM BST / 1:15 PM EDT. Alistair Finch's initialed ivory contract sits beside Ewan's gleaming brass focus-lock pins on pale spruce. Julian, Simone, Imogen, Rafael, Hannah, Callum, Daniel, Claire, Tessa, Harriet, Clive, Priya, and Gareth face Martha and Greg on screen.",
        "",
        "HANNAH",
        f"""Equal top-tier billing beside National Theatre South Bank AND he hits four hundred cinemas two weeks ahead of us on October twenty-eighth?! Nine months ago Alistair Finch chopped paragraph four off my 2023 Donmar withdrawal and paid Philippa Shaw forty-five thousand pounds to bury us! Now you want my signature putting his Mayfair crest right beside Winter Quarters?! {sc("M", "person_or_agent", "npc_hannah", 50, {"location": "loc_lyttelton_stage", "emotional": "cool_wary_guard -> incandescent_principled_revulsion"}, "Hannah Doyle erupted over sharing Nordic's European cinema poster with Alistair Finch")}""",
        "",
        "IMOGEN",
        "Hold on, Hannah! I know what Finch did in Chelsea, and I am not buying him a pint either! Yet Nadia Patel and fourteen Covent Garden actors just forced Mayfair into perpetual Equity UK residuals, working families in Manchester get BOTH plays at twelve pounds, and Martha's forty Broadway crew keep their November paycheques! Are we protecting British actors or nursing a grudge over a poster font?!",
        "",
        "DANIEL",
        "Imogen is right, Hannah, and believe me it tastes like copper saying so. Alistair hitting screens on October twenty-eighth stings my pride, yet my three unrecorded live weeks on Scottish spruce stay untouched AND Martha gets ninety thousand clean pounds Wednesday.",
        "",
        "MARTHA (ON SCREEN)",
        "Ninety thousand cleared Wednesday satisfies Condition Two of our Winter Bridge Compact cleanly, Gareth! Vote yes and St. Mark fights on past November fifteenth!",
        "",
        "RAFAEL",
        "You do not burn down a historic two-house union treaty because your rival survives beside you, Hannah. My vote is yes, Simone is yes, Callum is yes.",
        "",
        "JULIAN",
        f"""Nobody in this room tells Hannah Doyle to forget Philippa Shaw or her cropped Donmar memo, and Alistair specifically sent her his barbed regards knowing it would cut deep. Pick up your single-veto pen right now if sharing a poster with Mayfair breaks your spine, Hannah, and I will back your no vote without flinching. Just look at the exact weight sitting on the other pan of the scale before you decide: ninety thousand cleared Wednesday saving forty Broadway workers past November fifteenth, Harriet keeping her National Theatre desk, Daniel keeping three unrecorded live weeks starting Thursday, AND fourteen Covent Garden actors locking perpetual residuals forever under Ewan's brass pins. Give Gareth your honest vote, Hannah; zero pressure, zero amnesty for Mayfair. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_lyttelton_stage", "emotional": "unsentimental_rival_respect -> steady_scarred_coalition_leadership"}, "Julian handed Hannah her full single-veto right without guilt while naming the exact human stakes on both sides")}""",
        "",
        "Hannah stares down at Ewan's brass pin beside Alistair's sharp initials for three motionless seconds. Then she lifts Gareth's black pen and writes hard across the signature block.",
        "",
        "HANNAH",
        f"""Put my exact rider in open Equity UK minutes, Gareth: I vote YES solely for Nadia Patel's fourteen actors, Broadway's forty union workers, and twelve-pound regional seats, NEVER as amnesty for Alistair Finch. Send Clive to Copenhagen; let us beat his velvet live on Thursday night. {sc("N", "rule_or_effect", "trg_cross_thames_clean_glass_union_front", 75, {"activation_status": "firing", "intensity_level": "unanimous_two_house_360k_clean_glass_accord_ratified_oct_28_and_nov_11_locked"}, "Hannah Doyle cast the final unanimous vote ratifying the £360K two-house Clean-Glass Accord with an explicit non-amnesty rider", trigger_id="trg_cross_thames_clean_glass_union_front")}""",
    ])

    beat220 = {
        "turn_metadata": {
            "beat_id": 220,
            "scene_title": "Sharing the Poster with Mayfair",
            "location_id": "loc_lyttelton_stage",
            "in_world_timestamp": "2027-10-11T17:15:00Z",
            "in_world_day_label": "Monday, Oct 11, 2027 | 6:15 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 15 minutes",
            "calendar_check": "Advances monotonically +2h 15m from Beat 219 (Mon Oct 11 15:00:00Z -> 17:15:00Z; Mon 6:15 PM BST / 1:15 PM EDT). 72 hours to Oct 14 twin openings.",
            "why_cut_here": "Pays off the entire two-house Clean-Glass coalition with zero cheap unanimity: Hannah erupts over her genuine Season 2 scars, Imogen clashes back fierce for working-class access and Nadia's actors, Daniel swallows Finch's Oct 28 head start to save 40 Broadway jobs, and Hannah signs last with an explicit non-amnesty rider.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Imogen, Martha, Priya, and Daniel want Hannah to ratify the £360K two-house Clean-Glass Accord so £90K wires Wednesday; Hannah demands honest recognition that Alistair Finch is not forgiven.",
                    "what_if_they_fail": "Hannah's single veto kills £90K Wednesday clearing, triggering Harriet's board crisis and St. Mark's Nov 15 closing.",
                    "why_now": "Monday 6:15 PM, right before Copenhagen's banking window closes for Wednesday settlement.",
                },
                "value_charge_flip": "coalition_unity: violently_tested -> ratified_with_open_scars",
                "active_opposition_and_clock": "Wednesday Barclays clearing for £90K; 72 hours to Oct 14 twin openings; Harriet's 94.0% Opening Week floor; Clause Four frozen in Manhattan.",
                "someone_behaves_badly": "Hannah Doyle erupts sharply across the stage over sharing billing with Finch, and Imogen Adeyemi fires right back accusing her of nursing a grudge over poster font.",
            },
            "core_problem": "IS: Historic institutional victories in real life force bitter compromises with rivals who never repent. SHOULD: Ratify honestly with scars logged in open minutes rather than pretending everyone forgave Mayfair.",
            "pressure_and_dilemma": "Voting yes gives Alistair Finch equal European billing and an Oct 28 head start while securing permanent union residuals across both banks of the Thames and saving forty Broadway jobs.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone supports ratification cleanly as an ensemble equal with zero offstage maneuvering.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Full unanimous ratification honors the Co-Op Charter's zero-backroom rule while Julian's and Martha's fees stay honestly frozen until St. Mark rebounds.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Both houses now race cleanly toward Thursday Oct 14 Opening Night across Waterloo Bridge.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Unanimous ratification locks Nordic's £360K two-house Clean-Glass deal (£220K South Bank Nov 11 / £140K Duke of York's Oct 28) ahead of the Oct 13 45-day clock.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "Imogen Adeyemi debates Hannah Doyle as a fearless equal fifth co-lead, shifting the room's emotional center cleanly.",
                },
                {
                    "trigger_id": "trg_cross_thames_clean_glass_union_front",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"],
                    "interaction_or_collision": "Ratified unanimously across both Equity unions, Dramatists Guild, South Bank, and Covent Garden.",
                },
                {
                    "trigger_id": "trg_broadway_clause_four_winter_bridge",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"],
                    "interaction_or_collision": "Triggers Nordic's £90,000 Wednesday Barclays wire, positioning Condition Two to clear before Thursday Oct 14 curtain.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": [
                        "She cast the decisive unanimous vote ratifying the £360K two-house Clean-Glass Accord with an explicit non-amnesty rider against Alistair Finch",
                        "Imogen Adeyemi stood toe to toe against her on the spruce without blinking once",
                    ],
                    "falsely_believes": [
                        "Ratifying the two-house Nordic accord ends Thames Broadcast's legal reach over South Bank permanently",
                    ],
                    "hides": [
                        "Grudging, fierce respect for Imogen Adeyemi having the nerve to bark back at her in front of the whole company",
                    ],
                    "must_not_know": [
                        "That Thames Broadcast's corporate parent is about to draft an emergency High Court antitrust claim to drop on Opening Night",
                    ],
                    "nested_tom": [
                        "Hannah believes Julian truly meant it when he handed her the single-veto pen without trying to twist her arm",
                    ],
                },
                "npc_imogen": {
                    "knows": [
                        "Her blunt pushback helped swing Hannah Doyle toward ratifying perpetual Equity UK residuals across both banks of the Thames",
                        "Manchester families will see both plays in regional cinemas at twelve pounds",
                    ],
                    "falsely_believes": [
                        "Monday's 82-second spruce turnaround reset will keep Rafael's right knee pain-free straight into Opening Night",
                    ],
                    "hides": [
                        "Electric quiet joy knowing she stood her ground against Hannah Doyle and earned even sharper respect",
                    ],
                    "must_not_know": [
                        "That Rafael's right knee is about to stiffen sharply in Wednesday morning physio, requiring her to step up again at final dress",
                    ],
                    "nested_tom": [
                        "Imogen believes Hannah's explicit non-amnesty rider kept the company's soul clean while saving real livelihoods",
                    ],
                },
            },
            "cause_and_effect": "Julian brings Finch's exact initialed terms back to Lyttelton's spruce without softening the sting -> Because of that, Hannah and Imogen clash sharply before Hannah casts the unanimous yes vote with an explicit non-amnesty rider -> Irreversible consequence: the £360K Two-House Clean-Glass Accord locks across both banks of the Thames, dispatching Nordic's £90K Wednesday Barclays wire for Broadway and South Bank.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Forgives Alistair Finch gracefully for the greater good.",
                    "original_chosen_reaction": "Fights bitterly, absorbs Imogen's sharp pushback and Julian's guilt-free veto handoff, and signs YES strictly with an explicit Equity UK non-amnesty rider naming Nadia's fourteen actors and Broadway's forty workers.",
                    "new_light_reframe": "Honors Season 2's scars cleanly instead of erasing them for plot convenience.",
                    "voice_fingerprint_check": "Unforgiving, razor-principled Dublin-London steel ('NEVER as amnesty for Alistair Finch. Send Clive to Copenhagen; let us beat his velvet live on Thursday night').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, weary relief paired with honest sting knowing Alistair Finch hits screens two weeks first.",
                    "whole_life_pressure": "Three days to Opening Night; Broadway fees still at zero; Tuesday signing ceremony with Priya and Clive ahead.",
                    "sensory_perceptions": {
                        "sight": "Hannah's dark ink drying cleanly beside Gareth's red Equity stamp on Ewan's Sitka spruce.",
                        "hearing": "Martha exhaling sharply across five time zones on the Manhattan monitor.",
                        "touch_and_kinesthetics": "Warm quiet steadiness across his shoulders.",
                        "smell": "Resin Scottish timber and rain air.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 177 Daniel wavering over Finch's £14K envelope before the company chose Kenneth's 1972 trust together."],
                    "emotions": {
                        "surface_emotion": "steady_scarred_coalition_leadership",
                        "hidden_underlying_emotion": "quiet_pride_watching_imogen_and_hannah_clash_as_true_equals_without_a_director_refereeing",
                    },
                    "needs": ["Complete Tuesday's formal dual-house signing cleanly and preserve one unarmored evening with Simone before Opening Week crests"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Bitter sting over Mayfair balanced by fierce protective pride over fourteen Covent Garden actors.",
                    "whole_life_pressure": "7:00 PM technical lighting dress in forty-five minutes.",
                    "sensory_perceptions": {
                        "sight": "Alistair Finch's crisp initials sitting beneath Ewan's machined brass pin.",
                        "hearing": "Imogen's unblinking Manchester challenge still ringing cleanly in her ears.",
                        "touch_and_kinesthetics": "Heavy black union pen capped sharp between her fingers.",
                        "smell": "Scottish spruce and strong tea.",
                        "taste": "Dry iron.",
                    },
                    "triggered_memories": ["Beat 124 signing the corner of Julian's stitched notebook peer to peer on Royal Court's bare timber."],
                    "emotions": {
                        "surface_emotion": "unsentimental_scarred_solidarity",
                        "hidden_underlying_emotion": "sharp_grudging_fondness_for_imogen_adeyemi_refusing_to_shrink_from_her",
                    },
                    "needs": ["Channel every ounce of this edge straight into Thursday night's live performance on bare spruce"],
                    "intentions": "Drink hot tea, nod once dryly to Imogen, and walk into 7:00 PM lighting dress.",
                    "internal_monologue": "Bloody Imogen Adeyemi barked right back at me in front of twelve people and she was right about Nadia's actors. Fine. Let Alistair have October twenty-eighth on a poster; Thursday night live belongs to us.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_owen",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp journalistic radar picking up whispers from Fleet Street legal desks about Thames Broadcast's corporate fury.",
                    "whole_life_pressure": "Drafting his Thursday morning Opening Night preview comparing Lyttelton and Duke of York's.",
                    "sensory_perceptions": {
                        "sight": "Text ping from a Lincoln's Inn barrister friend mentioning Thames Broadcast's corporate parent consulting antitrust silk.",
                        "hearing": "Quiet newsroom keyboards tapping above London Bridge.",
                        "touch_and_kinesthetics": "Notebook flipped open under his desk lamp.",
                        "smell": "Cold coffee and newsprint.",
                        "taste": "Stale tea.",
                    },
                    "triggered_memories": ["Beat 116 standing outside Royal Court steps watching Arthur Lindholm concede only to shift the war."],
                    "emotions": {
                        "surface_emotion": "alert_investigative_suspicion",
                        "hidden_underlying_emotion": "unease_that_thames_broadcast_will_try_to_ambush_opening_night_through_the_high_court",
                    },
                    "needs": ["Verify whether Thames Broadcast's corporate parent actually files an injunction writ before Thursday"],
                    "intentions": "Keep digging quietly at Lincoln's Inn without printing unverified rumors.",
                    "internal_monologue": "Both theatres signed with Nordic Art-House, and my barrister contact says Thames Broadcast's parent company just hired antitrust silk overnight. Watch Thursday evening closely.",
                    "offscreen_activity": "Receives an early unverified tip from a Lincoln's Inn contact that Thames Broadcast's corporate parent is consulting antitrust counsel over the two-house Nordic accord.",
                },
            ],
        },
        "screenplay_beat": {"script": script220},
        "player_handoff": {
            "active_dilemma": "The Co-Op unanimously ratified the £360K Two-House Clean-Glass Accord with Hannah's explicit non-amnesty rider, dispatching Nordic's £90K Wednesday wire for Broadway and South Bank while handing Alistair Finch equal billing and an Oct 28 first-mover cinema capture.",
            "prompt": "Advance twenty-eight hours to Tuesday night at 10:15 PM BST inside Julian and Simone's quiet Southwark flat under trg_offstage_parity_vow after the formal cross-Thames signing closes ahead of Wednesday's Barclays clearing and final dress.",
        },
    }

    return [(p217, beat217), (p218, beat218), (p219, beat219), (p220, beat220)]


def build_chunk_16_part_d() -> list[tuple[str, dict[str, Any]]]:
    """Beats 221-224: Forty-Eight Hours Before the River, Morning Before Curtain, Eighty-Six Seconds on Scottish Spruce, Seventy-Five Minutes to Both Curtains."""

    # =========================================================================
    # BEAT 221: Tue Oct 12, 2027 - 21:15:00Z (+28h from Beat 220; 10:15 PM BST)
    # Southwark Brick Flat, Borough, London.
    # Adult Intimacy #2 (50% non-graphic soft-erotic adult prose / 50% crisp HBO
    # fade-to-black into Beat 222 dawn reckoning) honoring trg_offstage_parity_vow.
    # Formal dual-house Clean-Glass accord signed earlier today; £90K clears Barclays
    # tomorrow; Halvorsen back at Duke of York's. Phones dark beside Beat 64's key
    # and London latch key. Julian owns the honest sting of zero Broadway fees and
    # handing Finch October 28 first cinema date, choosing genuine warmth and parity.
    # =========================================================================
    p221 = (
        "Twenty-eight hours later on Tuesday night, October 12, at ten-fifteen PM inside our quiet "
        "Southwark flat after Priya Subramanian, Clive Henshaw, Kenneth Hargrave, Peter Halvorsen, "
        "Nadia Patel, Alistair Finch, and our entire Co-Op completed formal two-house Clean-Glass "
        "ink ahead of tomorrow's Barclays clearing, I switch both our phones completely dark beside "
        "Beat Sixty-Four's Grove Street brass key and our plain London latch key on the narrow oak "
        "table. Crossing worn floorboards toward the shuttered brick window where Simone waits in a "
        "soft cream silk slip dress with her dark hair pinned loosely off her neck, I leave Mayfair "
        "outside the latch and give her the unadorned truth under our Offstage Parity Rule: "
        '"Both phones dark, two keys side by side, and zero High Street posters allowed across this '
        "threshold tonight. Take one honest line before I touch you, Simone: signing beside Alistair "
        "Finch's sharp initials while my own Broadway fees sit frozen at zero and watching him take "
        "October twenty-eighth first-mover cinemas stung my old pride harder than I expected today. "
        "Yet standing here knowing forty Broadway workers and fourteen Covent Garden actors kept "
        "their futures without one buyout feels cleaner than every clever victory I ever chased. "
        'Forty-eight hours until Opening Night starts at sunrise; right now turn away from that glass and hold me."'
    )
    script221 = "\n".join([
        "INT. SOUTHWARK BRICK FLAT - LONDON - NIGHT",
        "",
        "10:15 PM BST. Cool Thames air drifts past shuttered brick panes. One warm reading lamp glows over Beat 64's Grove Street key, their plain London latch key, and two dark phones. Simone turns from the window in a soft cream silk slip dress.",
        "",
        "JULIAN",
        f"""Both phones dark, two keys side by side, and zero High Street posters allowed across this threshold tonight. Take one honest line before I touch you, Simone: signing beside Alistair Finch's sharp initials while my own Broadway fees sit frozen at zero and watching him take October twenty-eighth first-mover cinemas stung my old pride harder than I expected today. Yet standing here knowing forty Broadway workers and fourteen Covent Garden actors kept their futures without one buyout feels cleaner than every clever victory I ever chased. Forty-eight hours until Opening Night starts at sunrise; right now turn away from that glass and hold me. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_southwark_flat", "emotional": "steady_scarred_coalition_leadership -> deeply_unarmored_pre_opening_peace"}, "Julian admitted the lingering sting of Clause Four and Finch's Oct 28 cinema head start cleanly under trg_offstage_parity_vow")}""",
        "",
        "Simone smiles slow and unguarded, stepping straight into his reach as both warm hands slide lightly up behind his neck.",
        "",
        "SIMONE",
        f"""You walked into Alistair Finch's velvet stalls yesterday, refused to humiliate him just to feed your vanity, and brought fourteen Covent Garden actors home under Equity ink. That sting you felt today is just your old armor finishing its last breath, Julian. Leave October twenty-eighth and Thursday curtain out on the cobblestones. Kiss me slow. {sc("M", "person_or_agent", "npc_simone", 25, {"location": "loc_southwark_flat", "emotional": "lucid_morning_steadiness -> radiant_unarmored_closeness", "social_relational": "shared_pre_opening_adult_parity_under_southwark_roof"}, "Simone honored Julian's candor and met him in complete unhurried adult closeness")}""",
        "",
        "Her lips part warm beneath his deep, unhurried kiss as Julian's palms glide gently down smooth cream silk along her waist and lower back, drawing her flush against his chest in the quiet amber glow.",
        "",
        "SIMONE",
        "Stay slow right here. Let me feel your mouth warm along my neck and your hands steady on me while the river sleeps.",
        "",
        "His lips trace softly from the corner of her mouth along her heated jawline to the quiet pulse below her ear and across her smooth collarbone. Her fingertips slip open his dark cotton collar, gliding warm across his chest as unhurried breath mingles close in the dim room.",
        "",
        "SIMONE",
        "Right there, Julian. No Broadway ledgers, no cameras, just warm skin and quiet breath until morning wakes up. Come inside with me.",
        "",
        "Warm palms ease the slender cream strap softly off her shoulder, skin meeting heated skin without rush as she kisses him deep once more beside the bedroom arch and clicks the amber lamp dark.",
        "",
        "FADE TO BLACK.",
    ])

    beat221 = {
        "turn_metadata": {
            "beat_id": 221,
            "scene_title": "Forty-Eight Hours Before the River",
            "location_id": "loc_southwark_flat",
            "in_world_timestamp": "2027-10-12T21:15:00Z",
            "in_world_day_label": "Tuesday, Oct 12, 2027 | 10:15 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "28 hours",
            "calendar_check": "Advances monotonically +28h from Beat 220 (Mon Oct 11 17:15:00Z -> Tue Oct 12 21:15:00Z; Tue 10:15 PM BST). 45 hours to Thursday Oct 14 7:30 PM opening curtain.",
            "why_cut_here": "Delivers Chunk 16's second earned consensual adult sensual sequence (50% non-graphic soft-erotic prose + crisp HBO fade-to-black) honoring trg_offstage_parity_vow right after the dual-house Clean-Glass signing closes and right before Wednesday's Barclays clearing and final dress.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants to drop the last pride-sting of zero Broadway fees and Finch's Oct 28 poster; Simone wants one wholly present unarmored evening before Opening Week crests.",
                    "what_if_they_fail": "Unspoken pride over Alistair Finch steals their quiet ahead of Thursday's twin openings.",
                    "why_now": "10:15 PM Tuesday, forty-five hours before Thursday's 7:30 PM curtain and hours before Day 45 Barclays clearing.",
                },
                "value_charge_flip": "pride_bruise: sharp_unspoken_sting -> dissolved_into_grounded_adult_peace",
                "active_opposition_and_clock": "Day 45 Barclays clearing tomorrow morning; final dress Wednesday; 45 hours to Thursday Oct 14 twin openings.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Signing beside Alistair Finch at zero Broadway fees while yielding Oct 28 cinema priority genuinely bruised Julian's pride. SHOULD: Name the bruise plainly under Offstage Parity and choose real belonging over vanity.",
            "pressure_and_dilemma": "Even earned institutional peace leaves sharp personal edges; honoring Offstage Parity means laying them on the table rather than nursing them silently.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Fires cleanly inside their Borough flat; Julian names his ego sting honestly without director armor, deepening mutual sensual and emotional parity.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Clause Four fee freeze remains in honest effect entering Wednesday morning.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Forty-five hours to twin October 14 curtains across Waterloo Bridge.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Formal two-house Clean-Glass ink signed today ahead of Day 45 tomorrow morning.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "All five leads rest ahead of Wednesday afternoon final technical dress.",
                },
                {
                    "trigger_id": "trg_cross_thames_clean_glass_union_front",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"],
                    "interaction_or_collision": "Executed formally earlier today across both banks of the Thames.",
                },
                {
                    "trigger_id": "trg_broadway_clause_four_winter_bridge",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"],
                    "interaction_or_collision": "Awaits Wednesday morning Barclays clearing of Nordic's £90,000 immediate execution deposit.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "The dual-house Clean-Glass Accord signed formally earlier today with Halvorsen reinstated at Duke of York's",
                        "Julian admitted straight that signing beside Finch at zero Broadway fees stung his pride yet felt far cleaner than chasing ego control",
                    ],
                    "falsely_believes": [
                        "Wednesday morning brings only clean Barclays confirmation and a smooth final technical dress",
                    ],
                    "hides": [
                        "Deep quiet awe realizing how completely Julian has shed his Season 1 Svengali armor",
                    ],
                    "must_not_know": [
                        "That Rafael's right knee is about to stiffen sharply at Wednesday morning's Equity UK physio session, AND Lyttelton's advance sits at 93.4%, six-tenths short of Harriet's 94.0% floor",
                    ],
                    "nested_tom": [
                        "Simone believes tomorrow's final dress will let all five leads walk into Opening Night Thursday completely unified",
                    ],
                },
            },
            "cause_and_effect": "Tuesday's formal dual-house Clean-Glass signing closes across both banks -> Because of that, Julian drops the lingering sting of zero Broadway fees and Finch's Oct 28 cinema priority cleanly inside their Southwark flat under trg_offstage_parity_vow -> Irreversible consequence: unhurried consensual intimacy anchors them before Day 45's dawn clearing and Wednesday's final-dress knee crisis.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Pretends Julian felt zero pride sting and praises him as flawless.",
                    "original_chosen_reaction": "Validates the sting straight out loud as his old armor taking its final breath, honoring his real human vulnerability without dramatizing it.",
                    "new_light_reframe": "Keeps their romance razor-adult, earned, and psychologically lucid.",
                    "voice_fingerprint_check": "Warm, dry, unblinking clarity ('That sting you felt today is just your old armor finishing its last breath, Julian').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep ease releasing the last knot of West End pride beneath one low amber lamp.",
                    "whole_life_pressure": "Phones dark until 8:30 AM Wednesday; final dress at Lyttelton at 3:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Soft cream silk catching low amber lamplight beside their two brass keys.",
                        "hearing": "Distant Thames boat horn fading past Borough roofs.",
                        "touch_and_kinesthetics": "Warm palms resting along his nape; smooth silk gliding under his hands.",
                        "smell": "Cool river night air and warm skin.",
                        "taste": "Warmth.",
                    },
                    "triggered_memories": ["Beat 183 their quiet Old Town flat in Edinburgh on the eve of Royal Lyceum Opening Night."],
                    "emotions": {
                        "surface_emotion": "deeply_unarmored_pre_opening_peace",
                        "hidden_underlying_emotion": "quiet_awe_feeling_truly_at_home_forty_eight_hours_before_opening_night",
                    },
                    "needs": ["Stay completely present beside Simone until morning light"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Deep sensual stillness knowing neither of them has to perform strength tonight.",
                    "whole_life_pressure": "Morning vocal warmups and 3:30 PM final dress tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Julian's dark eyes clear and unguarded inches from hers.",
                        "hearing": "Quiet autumn wind brushing Southwark brick.",
                        "touch_and_kinesthetics": "Warm lips tracing her jawline and smooth collarbone; steady hands along her waist.",
                        "smell": "Clean cotton and faint night rain.",
                        "taste": "Warm breath.",
                    },
                    "triggered_memories": ["Beat 64 handing Julian her ordinary Grove Street house key on St. Mark's white spike tape."],
                    "emotions": {
                        "surface_emotion": "radiant_unarmored_closeness",
                        "hidden_underlying_emotion": "profound_trust_entering_thursday_opening_night_as_true_partners",
                    },
                    "needs": ["Hold onto this unhurried quiet before Wednesday morning's final sprint"],
                    "intentions": "Draw Julian into the bedroom and switch the lamp dark.",
                    "internal_monologue": "Forty-eight hours to Opening Night across the river from Alistair Finch, and there is not a single wall left inside this flat. Stay right here until sunrise.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Stubborn frustration icing a swollen right knee alone in his Waterloo hotel room.",
                    "whole_life_pressure": "Scheduled an 8:00 AM Equity UK physio appointment tomorrow morning after swelling worsened during Tuesday's run.",
                    "sensory_perceptions": {
                        "sight": "Elastic compression sleeve coiled beside an ice pack on the nightstand.",
                        "hearing": "South Bank traffic humming faint below.",
                        "touch_and_kinesthetics": "Tight, stubborn ache along the outer tendon of his right knee.",
                        "smell": "Menthol rub.",
                        "taste": "Cold tap water.",
                    },
                    "triggered_memories": ["Beat 152 telling Callum his knees were taking a beating on eight shows a week."],
                    "emotions": {
                        "surface_emotion": "tight_stubborn_grit",
                        "hidden_underlying_emotion": "sharp_fear_that_an_equity_physio_might_try_to_pull_him_from_thursday_opening_night",
                    },
                    "needs": ["Get cleared by Equity UK physio at 8:00 AM without letting anyone treat him like fragile glass"],
                    "intentions": "Report honestly to Claire after the 8:00 AM physio exam while fighting to hold his Thursday Opening Night mark.",
                    "internal_monologue": "Do not lie to Claire, Rafael, we do not hide injuries in this company. Just pray the doctor clears me for Thursday night; my mother lands from Newark tomorrow.",
                    "offscreen_activity": "Ices his swollen right knee overnight ahead of an 8:00 AM Wednesday Equity UK physiotherapy check.",
                },
            ],
        },
        "screenplay_beat": {"script": script221},
        "player_handoff": {
            "active_dilemma": "Day 45 of the original live-capture clock dawns Wednesday morning with Barclays clearing Nordic's £90,000 execution deposit, Harriet watching Lyttelton's advance against her 94.0% mandate, and Rafael's swollen right knee facing an 8:00 AM Equity UK physio check.",
            "prompt": "Cut ten hours and fifteen minutes past the fade-to-black into Wednesday morning at 8:30 AM BST inside the Southwark kitchen as Barclays stamps £90,000 cleared, Claire relays Rafael's physio restriction, and Harriet reports Lyttelton's 93.4% advance.",
        },
    }

    # =========================================================================
    # BEAT 222: Wed Oct 13, 2027 - 07:30:00Z (+10h 15m from Beat 221; 8:30 AM BST / 3:30 AM EDT)
    # Southwark Brick Flat - Kitchen - Morning (Day 45 of original broadcast clock!).
    # Crisp HBO Fade-In aftermath!
    # 1. Priya Subramanian & Clive Henshaw confirm Nordic Art-House's £90,000
    #    Clean-Glass execution deposit stamped CLEARED at Barclays at 8:12 AM
    #    (satisfying Condition Two of trg_broadway_clause_four_winter_bridge AND
    #    Harriet's NT finance board deadline!), AND Ewan's machined brass pins
    #    passed dual-house Equity inspection at BOTH Lyttelton and Duke of York's!
    # 2. Claire breaks in with a sharp physical setback: Rafael's chronic Beat 152/216
    #    right knee locked tight in 8:00 AM Equity UK physio; doctor clears him for
    #    Thursday Opening Night ONLY IF the Act Two shift slows to a level 86 seconds
    #    with ZERO lateral knee twist!
    # 3. Harriet texts live Lyttelton Opening Week advance: 93.4% (six-tenths shy of
    #    NT Finance's mandatory 94.0% floor!) while Duke of York's sits at 94.8% off
    #    Peter Halvorsen's reinstatement headlines!
    # =========================================================================
    p222 = (
        "Cutting ten hours and fifteen minutes past the fade-to-black into bright Wednesday morning, "
        "October 13, at eight-thirty AM inside our Southwark kitchen, Day Forty-Five of our original "
        "live-capture clock, I power my phone back on beside two steaming mugs and both brass house "
        "keys straight into three rapid-fire dispatches. First, Priya Subramanian and Clive Henshaw "
        "confirm Nordic Art-House's ninety-thousand-pound Clean-Glass execution deposit stamped "
        "cleared at Barclays at eight-twelve AM, saving Harriet's board deadline and Martha's "
        "Broadway winter bridge while Ewan's brass pins cleared dual-house inspection across both "
        "banks; second, Harriet texts Lyttelton's Opening Week advance sits at ninety-three-point-four "
        "percent, six-tenths short of her mandatory ninety-four-percent floor opposite Duke of York's "
        "ninety-four-point-eight; third, Claire breaks in on speaker reporting Equity UK physio just "
        "cleared Rafael Vega's swollen right knee for tomorrow night ONLY IF we slow Act Two's "
        "crossover to a level eighty-six seconds with zero lateral twist. Setting the coffee pot "
        "down beside Simone without flinching, I answer Claire clean: "
        '"Ninety thousand cleared at Barclays on Day Forty-Five saves forty Broadway workers without '
        "breaking one residual line, Priya and Clive, so thank you both. Now hear me straight on "
        "Rafael, Claire: thank him for seeing our Equity physio honestly at eight AM instead of "
        "hiding a limp until Opening Night. Zero pushing through pain and zero directorial fixes "
        "from me: put Ewan MacAllister on stage right at three-thirty with kiln-dried spruce offcuts "
        "to level that seam, hand Imogen Adeyemi and the five leads full floor command to rebuild "
        "an eighty-six-second level crossover in final dress, and tell Harriet ninety-three-point-four "
        'means tomorrow night\'s craft has to earn every last tenth on its own legs."'
    )
    script222 = "\n".join([
        "INT. SOUTHWARK BRICK FLAT - KITCHEN - MORNING",
        "",
        "FADE IN.",
        "",
        "8:30 AM BST / 3:30 AM EDT. Crisp October sun strikes two steaming coffee mugs and both brass house keys on the oak counter. Simone reads Priya's Barclays alert in her slate cardigan as Claire cuts in sharp on speaker.",
        "",
        "SIMONE",
        f"""Day Forty-Five morning miracle first, Julian: Priya and Clive just sent Barclays' eight-twelve AM stamp, ninety thousand pounds Clean-Glass execution deposit CLEARED in full, AND Ewan's brass pins passed dual-house inspection at Lyttelton and Duke of York's! Condition Two of Martha's Broadway winter bridge is officially locked! {sc("N", "rule_or_effect", "trg_broadway_clause_four_winter_bridge", 75, {"activation_status": "firing", "intensity_level": "90k_nordic_deposit_cleared_barclays_condition_two_satisfied_clause_four_still_frozen"}, "Nordic Art-House's £90,000 Clean-Glass execution deposit cleared Barclays on Day 45, satisfying Condition Two of the Broadway Winter Bridge", trigger_id="trg_broadway_clause_four_winter_bridge")}""",
        "",
        "SIMONE",
        "Now read Harriet's text right beneath it before you exhale: Lyttelton Opening Week advance sits at ninety-three-point-four percent, six-tenths below South Bank Finance's ninety-four-point-zero floor, while Duke of York's jumped to ninety-four-point-eight off Halvorsen's return headlines.",
        "",
        "CLAIRE (V.O.)",
        f"""And add one urgent stage-management alert before ten AM call, you two: Rafael logged his swollen right knee honestly at eight o'clock Equity UK physio! Good news, zero torn cartilage, medically cleared for Opening Night tomorrow; hard condition, we MUST eliminate every lateral right-knee pivot and stretch Act Two's spruce transition from eighty-two seconds out to eighty-six seconds dead level, or he risks locking the joint live in front of Robert Gallagher! {sc("M", "person_or_agent", "npc_rafael", 50, {"physiological": "right_knee_strain_warning_from_76_second_pivot -> medically_cleared_with_mandatory_no_pivot_86s_protocol"}, "Equity UK physio cleared Rafael for Oct 14 Opening Night strictly under a level 86-second zero-lateral-pivot restriction")}""",
        "",
        "CLAIRE (V.O.)",
        "Fair warning, Julian: Rafael is already furious downstairs swearing nobody is going to baby his knee twenty-eight hours before curtain.",
        "",
        "JULIAN",
        f"""Ninety thousand cleared at Barclays on Day Forty-Five saves forty Broadway workers without breaking one residual line, Priya and Clive, so thank you both. Now hear me straight on Rafael, Claire: thank him for seeing our Equity physio honestly at eight AM instead of hiding a limp until Opening Night. Zero pushing through pain and zero directorial fixes from me: put Ewan MacAllister on stage right at three-thirty with kiln-dried spruce offcuts to level that seam, hand Imogen Adeyemi and the five leads full floor command to rebuild an eighty-six-second level crossover in final dress, and tell Harriet ninety-three-point-four means tomorrow night's craft has to earn every last tenth on its own legs. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "deeply_unarmored_pre_opening_peace -> crisp_eve_of_opening_focus"}, "Julian locked Barclays clearing into Broadway's winter bridge and directed Ewan to build a level spruce fix while leaving final dress strictly to the five leads")}""",
        "",
        "CLAIRE (V.O.)",
        "Copy that! Ewan is already pulling Sitka spruce wedge stock off the Leith pallet, and Imogen said she will handle Rafael's pride herself at three-thirty. See you both at Lyttelton.",
        "",
        "Simone slips her dark wool coat off the hall peg, tossing Julian his scarf with a dry, fearless grin.",
        "",
        "SIMONE",
        "Ninety thousand cleared, six-tenths shy of ninety-four, and eighty-six seconds to save Rafael's knee. Come on; let us go watch Imogen Adeyemi put stubbornness in its place.",
    ])

    beat222 = {
        "turn_metadata": {
            "beat_id": 222,
            "scene_title": "Morning Before Curtain: Forty-Five Days Closed",
            "location_id": "loc_southwark_flat",
            "in_world_timestamp": "2027-10-13T07:30:00Z",
            "in_world_day_label": "Wednesday, Oct 13, 2027 | 8:30 AM BST",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 15 minutes",
            "calendar_check": "Advances monotonically +10h 15m from Beat 221 (Tue Oct 12 21:15:00Z -> Wed Oct 13 07:30:00Z; Wed 8:30 AM BST / 3:30 AM EDT). Exact Day 45 of original broadcast clock; 35 hours to Oct 14 curtain.",
            "why_cut_here": "Delivers a crisp HBO morning aftermath paying off Day 45's Barclays clearing (£90K Clean-Glass deposit + dual-house brass-pin check) while immediately slamming two sharp new pre-opening pressures onto the table (Harriet's 93.4% vs. 94.0% gap against Finch's 94.8% + Rafael's mandatory 86-second zero-pivot knee clearance).",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire and Simone need Rafael to accept a level 86-second spruce fix without pride sabotage; Harriet needs six more tenths of a percent before Opening Week closes.",
                    "what_if_they_fail": "Rafael locks his knee live before Robert Gallagher tomorrow night or Lyttelton misses NT Finance's 94.0% floor.",
                    "why_now": "8:30 AM Wednesday, Day 45 of the broadcast clock and 35 hours before Thursday's twin 7:30 PM curtains.",
                },
                "value_charge_flip": "barclays_relief: high -> sharply_tested_by_knee_restriction_and_93_4pct_gap",
                "active_opposition_and_clock": "35 hours to Oct 14 twin curtains; Lyttelton 93.4% vs. 94.0% NT Finance mandate vs. Duke of York's 94.8%; 3:30 PM final dress.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Barclays just stamped £90K cleared, yet Lyttelton trails Duke of York's at 93.4% (0.6% below NT's mandate) and Rafael's swollen right knee threatens Act Two's core transition 35 hours before curtain. SHOULD: Solve physical vulnerability with real union craft (Ewan's spruce + Imogen's floor leadership) rather than brute pride.",
            "pressure_and_dilemma": "Forcing Rafael through 82-second pivots risks injury onstage; slowing to 86 seconds risks dragging Act Two's tension unless the five actors turn the extra four seconds into deeper dramatic weight.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Clean morning handoff from home intimacy straight into shared professional readiness.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Julian's and Martha's Broadway fees stay frozen until Week 41 and Week 42 clear 90.0%.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Lyttelton sits at 93.4% (0.6% short of NT Finance's 94.0% floor) opposite Duke of York's 94.8% advance 35 hours before Oct 14 curtain.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Day 45 closes cleanly on the contract front with £90K cleared at Barclays and zero cameras permitted on Opening Night tomorrow.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "Imogen Adeyemi takes floor leadership at 3:30 PM final dress to solve Rafael's 86-second crossover hands-off.",
                },
                {
                    "trigger_id": "trg_cross_thames_clean_glass_union_front",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"],
                    "interaction_or_collision": "Ewan's brass focus-lock pins pass dual-house Equity inspection on both banks of the Thames.",
                },
                {
                    "trigger_id": "trg_broadway_clause_four_winter_bridge",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"],
                    "interaction_or_collision": "Condition Two (£90K Barclays clearing before Oct 14) officially satisfied at 8:12 AM BST.",
                },
            ],
            "who_knows_what": {
                "npc_claire": {
                    "knows": [
                        "Equity UK physio cleared Rafael for tomorrow's Opening Night strictly under a level 86-second zero-lateral-pivot rule",
                        "Ewan MacAllister is planing a flush Sitka spruce wedge ramp for 3:30 PM final dress",
                    ],
                    "falsely_believes": [
                        "Rafael will calm down once he sees Ewan's spruce ramp leveled flush onstage",
                    ],
                    "hides": [
                        "Quiet admiration that Rafael reported his swelling honestly at 8:00 AM instead of concealing it",
                    ],
                    "must_not_know": [
                        "That Rafael is going to snap sharp at her and Simone during 3:30 PM final dress before Imogen cuts through his pride",
                    ],
                    "nested_tom": [
                        "Claire believes Julian handing 3:30 PM final dress cleanly to Imogen and Ewan shows complete faith in the ensemble",
                    ],
                },
                "npc_harriet": {
                    "knows": [
                        "Nordic Art-House's £90,000 cleared Barclays at 8:12 AM, answering Thames Broadcast's £90K freeze pound for pound",
                        "Lyttelton advance stands at 93.4% vs. 94.0% required while Duke of York's hit 94.8%",
                    ],
                    "falsely_believes": [
                        "Thames Broadcast has run out of weapons now that Barclays cleared £90,000",
                    ],
                    "hides": [
                        "Tight, fierce anticipation knowing six-tenths of a percent now rests squarely on tomorrow night's live notices from Robert Gallagher and Owen Pritchard",
                    ],
                    "must_not_know": [
                        "That Thames Broadcast's corporate parent is filing an emergency High Court antitrust motion timed for Thursday Opening Night",
                    ],
                    "nested_tom": [
                        "Harriet believes her finance chair was genuinely stunned when Barclays cleared £90,000 before nine AM",
                    ],
                },
            },
            "cause_and_effect": "Day 45 opens with Barclays stamping £90K cleared -> Because of that, Condition Two of Broadway's Winter Bridge locks cleanly, yet Harriet's 93.4% advance gap and Rafael's 86-second zero-pivot physio restriction collide straight into 3:30 PM final dress -> Irreversible consequence: Imogen Adeyemi and Ewan MacAllister must solve Rafael's transition live on Sitka spruce twenty-eight hours before curtain.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Panics over Rafael's knee and asks Julian to step onto the deck to fix blocking.",
                    "original_chosen_reaction": "Grins dryly and backs Imogen Adeyemi to handle Rafael's stubborn pride herself while Ewan planes a level spruce seam.",
                    "new_light_reframe": "Highlights the organic peer trust forged across all five equal leads.",
                    "voice_fingerprint_check": "Dry, amused confidence ('let us go watch Imogen Adeyemi put stubbornness in its place').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp relief at Barclays' 8:12 AM stamp paired with disciplined hands-off resolve over Rafael's knee.",
                    "whole_life_pressure": "35 hours to Opening Night; Broadway Week 41 advance check coming later today.",
                    "sensory_perceptions": {
                        "sight": "Barclays' £90,000 cleared confirmation glowing beside two brass house keys.",
                        "hearing": "Claire's calm stage-manager report detailing Rafael's zero-pivot rule.",
                        "touch_and_kinesthetics": "Warm wool scarf caught neatly from Simone.",
                        "smell": "Fresh coffee and cool autumn street air.",
                        "taste": "Dark coffee.",
                    },
                    "triggered_memories": ["Beat 184 Callum Reid reporting his Opening Morning fever honestly in Edinburgh and turning his gravel rasp into gold."],
                    "emotions": {
                        "surface_emotion": "crisp_eve_of_opening_focus",
                        "hidden_underlying_emotion": "quiet_gratitude_for_ewan_macallister_always_meeting_crises_with_real_wood_and_brass",
                    },
                    "needs": ["Watch 3:30 PM final dress silently from Row Four while Ewan, Imogen, and Rafael solve the 86-second crossover"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Bright, focused Opening-Week energy fueled by Barclays clearing and genuine respect for Imogen.",
                    "whole_life_pressure": "Full costume and lighting dress at 3:30 PM sharp.",
                    "sensory_perceptions": {
                        "sight": "Pale autumn sunlight angling across their Borough kitchen counter.",
                        "hearing": "Claire mentioning Ewan already pulling Sitka spruce wedge stock.",
                        "touch_and_kinesthetics": "Soft wool coat settling comfortably across her shoulders.",
                        "smell": "Coffee and crisp morning air.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 55 refusing to let Martha panic over her winter vocal rasp before Critics' Preview."],
                    "emotions": {
                        "surface_emotion": "fearless_pre_opening_poise",
                        "hidden_underlying_emotion": "protective_affection_for_rafael_fighting_his_own_pride_before_his_mother_arrives_from_new_jersey",
                    },
                    "needs": ["Support Rafael's dignity without letting him ruin his knee before tomorrow night"],
                    "intentions": "Walk to Lyttelton beside Julian for vocal warmup and 3:30 PM final dress.",
                    "internal_monologue": "Ninety thousand cleared at Barclays, and now Rafael is swearing nobody is babying his knee. Wait until Imogen gets hold of him at three-thirty.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ewan",
                    "entity_type": "human",
                    "unconscious_effects": "Clydeside craftsman satisfaction solving a human knee problem with kiln-dried spruce in four hours flat.",
                    "whole_life_pressure": "Must bevel and felt-damp the flush stage-right ramp cleanly before 3:30 PM call.",
                    "sensory_perceptions": {
                        "sight": "Curled golden spruce shavings falling onto Lyttelton's loading-dock concrete.",
                        "hearing": "Hand-plane whispering cleanly across dry Scottish wood.",
                        "touch_and_kinesthetics": "Smooth beveled spruce grain under calloused thumbs.",
                        "smell": "Fresh resinous Sitka spruce.",
                        "taste": "Strong builder's tea.",
                    },
                    "triggered_memories": ["Beat 167 telling Daniel in Leith that kiln-dried Sitka spruce with brass bushings glides smooth in a gale."],
                    "emotions": {
                        "surface_emotion": "steady_carpenter_focus",
                        "hidden_underlying_emotion": "quiet_fondness_for_an_ensemble_that_respects_timber_and_union_hands",
                    },
                    "needs": ["Drop the flush ramp dead-level into the stage-right seam by 3:15 PM so Rafael walks clean without twisting a tendon"],
                    "intentions": "Finish hand-planing and bolting the wedge ramp ahead of Claire's 3:30 PM final dress.",
                    "internal_monologue": "Half an inch of step lip on a fast turn wrecks a man's knee. Plane it flush with Sitka spruce and wool felt, and Rafael walks straight onto white tape like silk.",
                    "offscreen_activity": "Hand-planes a flush kiln-dried Sitka spruce wedge ramp in Lyttelton's loading dock to eliminate Rafael's lateral right-knee pivot.",
                },
            ],
        },
        "screenplay_beat": {"script": script222},
        "player_handoff": {
            "active_dilemma": "Barclays stamped Nordic's £90,000 cleared on Day 45, yet Lyttelton trails Duke of York's at 93.4% (0.6% under NT's 94.0% floor) and Rafael's stubborn pride over his medically restricted right knee looms over 3:30 PM final dress.",
            "prompt": "Advance seven hours to Wednesday afternoon at 3:30 PM BST on Lyttelton's Sitka spruce deck for final technical dress as Imogen Adeyemi confronts Rafael's knee pride, Ewan installs his flush spruce ramp, and Martha calls with Week 41 Broadway news.",
        },
    }

    # =========================================================================
    # BEAT 223: Wed Oct 13, 2027 - 14:30:00Z (+7h from Beat 222; 3:30 PM BST / 10:30 AM EDT)
    # National Theatre South Bank, Lyttelton Stage - Final Technical Dress!
    # Twenty-eight hours before twin Oct 14 curtains!
    # 1. Genuine Friction (someone_behaves_badly): Rafael snaps fiercely at Claire
    #    and Simone refusing to let anyone baby his knee before Robert Gallagher and
    #    his mother sit in the house tomorrow night, until Imogen Adeyemi steps
    #    square onto Beat 1's white spike tape and checks him with blunt Manchester
    #    warmth: "If you blow your meniscus proving you are twenty-two in front of
    #    Robert Gallagher, Rafael, who carries November?"
    # 2. Julian stays silent in Row Four beside Beat 124's closed stitched notebook!
    #    Ewan MacAllister locks his freshly planed flush Sitka spruce wedge ramp into
    #    the stage-right seam; all five leads run the slower 86-second Amber Nine
    #    crossfade cleanly, discovering the extra four seconds make Act Two's hush
    #    even heavier and more devastating!
    # 3. Martha Rosen calls in from Manhattan with earned real-world momentum: Nadia
    #    Osei's follow-up piece on the Cross-Thames Clean-Glass Front plus St. Mark's
    #    resident cast rallying pushed Week 41 midweek Broadway advance back UP to
    #    90.4% (four-tenths above Clause Four's thaw line)!
    # =========================================================================
    p223 = (
        "Seven hours later on Wednesday afternoon, October 13, at three-thirty PM inside Lyttelton's "
        "work-lit auditorium twenty-eight hours before Opening Night curtain, I stay completely quiet "
        "in Row Four with Beat One-Twenty-Four's stitched notebook closed flat across my knee while "
        "Ewan MacAllister locks a freshly beveled Sitka spruce wedge ramp dead flush into the stage-"
        "right seam. When Rafael snaps sharply at Claire and Simone refusing to let anyone baby his "
        "taped right knee with his mother flying in from New Jersey and Robert Gallagher sitting in "
        "Row Four tomorrow night, Imogen Adeyemi steps square onto Beat One's white spike tape and "
        "stops him cold with blunt Manchester candor, pulling all five leads straight into a dead-"
        "level eighty-six-second Amber Nine crossfade whose extra four seconds hang heavier than "
        "anything we ran in Edinburgh. Only after Claire calls final dress locked and Martha Rosen "
        "rings in from Manhattan reporting Week Forty-One Broadway advance just climbed back to "
        "ninety-point-four percent do I speak plainly from Row Four: "
        '"Zero notes from Row Four, Claire; stamp final dress locked at eighty-six seconds on Ewan\'s '
        "flush spruce ramp. Listen to what just happened when nobody lied about a sore knee: Imogen "
        "checked Rafael's pride peer to peer, Ewan planed real timber flush in four hours, and those "
        "four slower seconds inside Amber Nine turned a turnaround into a funeral bell. And hear "
        "Martha's Manhattan receipt clean: Week Forty-One just climbed back to ninety-point-four "
        "percent off Nadia Osei's Cross-Thames dispatch and our resident cast refusing to blink. "
        "Everybody go eat a hot meal and sleep nine hours; tomorrow at six-fifteen we gather on this "
        'exact spruce seventy-five minutes before both sides of the river open."'
    )
    script223 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON STAGE - AFTERNOON",
        "",
        "3:30 PM BST / 10:30 AM EDT. Ewan bolts a beveled Sitka spruce wedge ramp flush into stage right as Claire cues work-lamps. Julian sits silent in Row Four beside Beat 124's closed notebook. Taped knee tight, Rafael snaps sharply across the deck.",
        "",
        "RAFAEL",
        f"""Stop treating me like crystal, Claire and Simone! My mother lands from Newark tonight and Robert Gallagher sits twelve feet away tomorrow! I do not need a wooden ramp and four extra charity seconds so everybody in Row Four thinks the Broadway lead went soft! {sc("M", "person_or_agent", "npc_rafael", 25, {"emotional": "bristling_physical_friction -> sharp_defensive_pride_flare"}, "Rafael lashed out during final dress over needing Ewan's ramp and an 86-second level shift")}""",
        "",
        "Imogen Adeyemi steps cleanly onto Beat 1's white spike tape three feet from Rafael, hands on her hips, utterly unintimidated.",
        "",
        "IMOGEN",
        "Oh, pack it in, Rafael! Nobody thinks you went soft, you idiot! If you blow your meniscus proving you are twenty-two in front of Robert Gallagher tomorrow night, who carries November beside us?! Walk across Ewan's flush spruce ramp once, let Amber Nine stretch four seconds slower, and feel what happens to Callum's chair before you bark at Claire again!",
        "",
        "Rafael stares hard at Imogen for two beat-still seconds, then lets out one short, sheepish laugh and walks dead level across Ewan's felt-damped spruce ramp without a single knee twist.",
        "",
        "CLAIRE (OVER HEADSET)",
        f"""Eighty-six seconds flat! Zero lateral twist, zero footstep slap, and my God, Daniel, those four extra amber seconds stretched the whole auditorium dead silent! Final dress locked at three-forty-eight PM! {sc("W", "location", "loc_lyttelton_stage", 50, {"physical_condition": "ewan_sitka_spruce_deck_with_flush_knee_ramp_and_15_4db_baffles_final_dress_locked", "atmosphere": "electric_86_second_amber_nine_stillness"}, "Ewan's flush spruce ramp and Imogen's 86-second reset locked final dress cleanly with deeper Amber Nine stillness")}""",
        "",
        "DANIEL",
        "Keep eighty-six seconds forever, Claire; nobody touches a beat before Opening Night!",
        "",
        "Claire patches St. Mark's mezzanine speaker live over the quiet house; Martha Rosen's sharp voice breaks through with genuine heat.",
        "",
        "MARTHA (V.O.)",
        f"""Ten-fifty AM Manhattan update, everybody! Nadia Osei's follow-up piece on your Cross-Thames Clean-Glass Front plus our resident Broadway cast holding open post-show Q&As just pushed St. Mark Week Forty-One advance back UP to ninety-point-four percent! Four-tenths above Clause Four's thaw line, and Barclays' ninety thousand cleared! {sc("W", "group_or_faction", "grp_production_equity", 50, {"alert_level": "st_mark_week_41_rebounding_90_4pct_barclays_90k_cleared_ahead_of_oct_14_curtain"}, "Martha reported St. Mark Week 41 rebounded to 90.4% ahead of Thursday's twin Thames openings")}""",
        "",
        "JULIAN",
        f"""Zero notes from Row Four, Claire; stamp final dress locked at eighty-six seconds on Ewan's flush spruce ramp. Listen to what just happened when nobody lied about a sore knee: Imogen checked Rafael's pride peer to peer, Ewan planed real timber flush in four hours, and those four slower seconds inside Amber Nine turned a turnaround into a funeral bell. And hear Martha's Manhattan receipt clean: Week Forty-One just climbed back to ninety-point-four percent off Nadia Osei's Cross-Thames dispatch and our resident cast refusing to blink. Everybody go eat a hot meal and sleep nine hours; tomorrow at six-fifteen we gather on this exact spruce seventy-five minutes before both sides of the river open. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_lyttelton_stage", "emotional": "crisp_eve_of_opening_focus -> serene_hands_off_pre_curtain_trust"}, "Julian stamped final dress locked hands-off from Row Four ahead of Thursday Opening Night")}""",
        "",
        "RAFAEL",
        "Fair hit, Imogen; owe you a pint after bows tomorrow. And thanks for the timber, Ewan. See you all on Opening Night.",
    ])

    beat223 = {
        "turn_metadata": {
            "beat_id": 223,
            "scene_title": "Eighty-Six Seconds on Scottish Spruce",
            "location_id": "loc_lyttelton_stage",
            "in_world_timestamp": "2027-10-13T14:30:00Z",
            "in_world_day_label": "Wednesday, Oct 13, 2027 | 3:30 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "7 hours",
            "calendar_check": "Advances monotonically +7h from Beat 222 (Wed Oct 13 07:30:00Z -> 14:30:00Z; Wed 3:30 PM BST / 10:30 AM EDT). 28 hours to Oct 14 twin 7:30 PM curtains.",
            "why_cut_here": "Pays off Rafael's Beat 152/216 chronic knee thread with fierce, funny peer friction between Imogen and Rafael, Ewan's flush spruce ramp turning physical limitation into deeper 86-second Amber Nine stillness completely hands-off from Julian in Row Four, and Martha's earned Week 41 Broadway rebound to 90.4%.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Imogen and Claire need Rafael to step across Ewan's flush ramp cleanly without ruining his knee for ego; Rafael wants his Broadway co-lead dignity intact before his mother and Gallagher arrive.",
                    "what_if_they_fail": "Rafael plays Opening Night hurt or stiff, fracturing the 86-second twin-bill bridge.",
                    "why_now": "3:30 PM Wednesday final technical dress, 28 hours before Opening Night curtain.",
                },
                "value_charge_flip": "pre_opening_fragility: snapping_tense -> forged_into_deeper_86s_stillness",
                "active_opposition_and_clock": "28 hours to Oct 14 twin curtains; Lyttelton advance still chasing Harriet's 94.0% floor; Thames Broadcast's hidden corporate High Court move ripening overnight.",
                "someone_behaves_badly": "Rafael snaps hotly at Claire and Simone refusing to accept Ewan's ramp before Imogen cuts across his pride bluntly on white spike tape.",
            },
            "core_problem": "IS: Physical fragility twenty-eight hours before Opening Night triggers stubborn actor pride that could wreck November. SHOULD: Let peers and union craft turn a real physical constraint into sharper theatrical truth without Row Four micromanagement.",
            "pressure_and_dilemma": "Slowing the crossover costs four seconds of brisk tempo yet buys Rafael's health and unexpectedly deepens the room's Amber Nine tension.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone backs Imogen cleanly onstage while Julian stays completely silent in Row Four.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Week 41 rebounds to 90.4%, putting St. Mark back above Clause Four's thaw line entering its first recovery week.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Final dress locks spotless at 86 seconds twenty-eight hours before Oct 14 twin openings.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Zero cameras in Lyttelton for tomorrow night's Opening Night per Daniel's locked three-week unrecorded rule.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "Imogen Adeyemi proves total peer ownership onstage, checking Rafael's pride with zero ego and zero director cue.",
                },
                {
                    "trigger_id": "trg_cross_thames_clean_glass_union_front",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"],
                    "interaction_or_collision": "Nadia Osei's dispatch on the Cross-Thames Front directly lifted St. Mark's Broadway attendance back to 90.4%.",
                },
                {
                    "trigger_id": "trg_broadway_clause_four_winter_bridge",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"],
                    "interaction_or_collision": "Condition Two (£90K cleared) is locked and Condition Three strengthens as Week 41 reaches 90.4%.",
                },
            ],
            "who_knows_what": {
                "npc_rafael": {
                    "knows": [
                        "Ewan's flush spruce ramp and Imogen's 86-second reset eliminated his right-knee twist while deepening Amber Nine's stillness",
                        "St. Mark rebounded to 90.4% in Week 41",
                    ],
                    "falsely_believes": [
                        "Tomorrow evening's only remaining battle is stepping onstage at 7:30 PM to win Robert Gallagher's review and Harriet's 94.0% floor",
                    ],
                    "hides": [
                        "Warm relief knowing his mother from Newark will watch him walk clean across Ewan's spruce without limping",
                    ],
                    "must_not_know": [
                        "That Thames Broadcast's corporate parent is filing an emergency High Court antitrust motion that Priya Subramanian will carry through the stage door seventy-five minutes before curtain tomorrow",
                    ],
                    "nested_tom": [
                        "Rafael believes Imogen Adeyemi earned the whole company's lifelong loyalty over the past twenty-two days",
                    ],
                },
                "npc_priya": {
                    "knows": [
                        "Nordic's £90K cleared Barclays cleanly and both houses passed brass-pin inspection",
                        "Equity UK legal counsel just received an unexpected late-afternoon inquiry from Thames Broadcast's corporate antitrust solicitors",
                    ],
                    "falsely_believes": [
                        "Thames Broadcast's corporate antitrust solicitors are merely posturing and will not seek an emergency Thursday injunction",
                    ],
                    "hides": [
                        "Prickling solicitor's unease over why Thames Broadcast hired a top commercial silk three days after their buyout expired",
                    ],
                    "must_not_know": [
                        "That the formal High Court emergency motion will be served on Equity UK's office tomorrow afternoon at 5:45 PM",
                    ],
                    "nested_tom": [
                        "Priya believes Julian and Alistair Finch are both about to learn how hard a spurned broadcast conglomerate fights when two London theatres unionize cinema",
                    ],
                },
            },
            "cause_and_effect": "Rafael's Opening-Eve knee pride collides with Claire's 86-second physio rule -> Because of that, Imogen Adeyemi confronts him cleanly on Beat 1's white spike tape and Ewan's flush spruce ramp turns the slower crossfade into deeper theatrical stillness as St. Mark rebounds to 90.4% -> Irreversible consequence: the company enters Thursday October 14 Opening Night locked and sovereign onstage right before Thames Broadcast drops its High Court ambush.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Hides his injury stoically until collapsing dramatically onstage.",
                    "original_chosen_reaction": "Reports honestly at 8 AM physio, still bristles with genuine wounded pride during afternoon tech, then laughs sheepishly and takes Imogen's blunt Manchester check cleanly.",
                    "new_light_reframe": "Feels wholly lived-in and human, contrasting adult pride with real ensemble care.",
                    "voice_fingerprint_check": "Grounded New Jersey/Broadway warmth ('Fair hit, Imogen; owe you a pint after bows tomorrow').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet awe sitting completely silent in Row Four watching five sovereign actors solve final dress without needing him once.",
                    "whole_life_pressure": "Twenty-eight hours to twin Thames curtains; still zero Broadway fees until Week 41 and 42 both clear 90.0%.",
                    "sensory_perceptions": {
                        "sight": "Flush golden Sitka spruce ramp blending seamlessly into Ewan's stage-right deck.",
                        "hearing": "Four extra seconds of Amber Nine hush hanging deep over 890 empty Lyttelton seats.",
                        "touch_and_kinesthetics": "Beat 124's stitched notebook closed warm across his knee.",
                        "smell": "Fresh planed spruce and warm theatrical work-lamps.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 48 unplugging the god-mic before St. Mark Critics' Freeze and Beat 185 watching Callum turn his fever rasp into gold in Edinburgh."],
                    "emotions": {
                        "surface_emotion": "serene_hands_off_pre_curtain_trust",
                        "hidden_underlying_emotion": "deep_humble_fulfillment_seeing_every_lesson_of_forty_eight_weeks_alive_on_wood",
                    },
                    "needs": ["Gather the company cleanly at 6:15 PM tomorrow seventy-five minutes before twin curtains rise"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_imogen",
                    "entity_type": "human",
                    "unconscious_effects": "Bright, unhurried pride watching Rafael glide across Ewan's flush ramp without a twinge.",
                    "whole_life_pressure": "Mum took the afternoon train down from Manchester and sits in Row Six tomorrow night for Opening Night.",
                    "sensory_perceptions": {
                        "sight": "Rafael's easy grin across Beat 1's white spike tape.",
                        "hearing": "Daniel cheering to lock eighty-six seconds forever.",
                        "touch_and_kinesthetics": "Steel tea flask cool beside her stage-left stool.",
                        "smell": "Resin Scottish timber.",
                        "taste": "Yorkshire tea.",
                    },
                    "triggered_memories": ["Beat 195 stepping onto this exact white spike tape refusing to perform karaoke."],
                    "emotions": {
                        "surface_emotion": "warm_unshakeable_peer_command",
                        "hidden_underlying_emotion": "electric_joy_knowing_her_mum_sits_in_row_six_tomorrow_night",
                    },
                    "needs": ["Get real sleep tonight and walk onstage tomorrow carrying Manchester steel cleanly"],
                    "intentions": "Pack her flask, check in with her mother at Euston, and arrive early at Lyttelton tomorrow.",
                    "internal_monologue": "Mum's train hits Euston at seven, Rafael's knee glides clean across Scottish wood, and ninety thousand cleared Barclays. Bring on Thursday night.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_priya",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp legal alarm reading an unusual late-afternoon letter from Thames Broadcast's antitrust silk.",
                    "whole_life_pressure": "Reviewing Equity UK's emergency High Court defense precedents tonight.",
                    "sensory_perceptions": {
                        "sight": "Dense commercial antitrust case citations glowing on her Equity UK desk monitor.",
                        "hearing": "Evening sirens faint beyond Guild House glass.",
                        "touch_and_kinesthetics": "Red highlighter uncapped beside her coffee mug.",
                        "smell": "Office toner and cold curry.",
                        "taste": "Spiced tea.",
                    },
                    "triggered_memories": ["Beat 194 tearing Paragraph Eleven and Schedule Four apart before Clive Henshaw."],
                    "emotions": {
                        "surface_emotion": "razor_legal_alertness",
                        "hidden_underlying_emotion": "cold_certainty_that_thames_broadcast_is_preparing_an_opening_night_court_ambush",
                    },
                    "needs": ["Stay on Equity UK's court watch desk tomorrow afternoon so nobody catches the Co-Op blind before curtain"],
                    "intentions": "Alert Equity UK's Queen's Counsel tomorrow morning and head straight to Lyttelton if any High Court writ lands.",
                    "internal_monologue": "Thames Broadcast's parent conglomerate hired top City antitrust silk forty-eight hours after losing both London houses. If they drop a High Court writ tomorrow before curtain, I will carry it straight onto Lyttelton's spruce myself.",
                    "offscreen_activity": "Monitors urgent legal inquiries from Thames Broadcast's corporate antitrust counsel at Equity UK headquarters ahead of Thursday Opening Night.",
                },
            ],
        },
        "screenplay_beat": {"script": script223},
        "player_handoff": {
            "active_dilemma": "Final dress is locked spotless at 86 seconds on Ewan's flush spruce ramp and St. Mark rebounded to 90.4% entering Week 41, setting up Thursday October 14's twin 7:30 PM Thames Opening Nights while Thames Broadcast's corporate parent prepares a hidden High Court strike.",
            "prompt": "Advance twenty-six hours and forty-five minutes to Thursday Opening Night, October 14, at 6:15 PM BST on Lyttelton's Sitka spruce deck, seventy-five minutes before twin Thames curtains rise, for the Season 4 Act II Cliffhanger.",
        },
    }

    # =========================================================================
    # BEAT 224: Thu Oct 14, 2027 - 17:15:00Z (+26h 45m from Beat 223; 6:15 PM BST / 1:15 PM EDT)
    # National Theatre South Bank, Lyttelton Stage - OPENING NIGHT EVE / 75 MIN TO CURTAIN!
    # SEASON 4 ACT II CLIFFHANGER!
    # 1. All active Season 4 clocks converge on Ewan's Sitka spruce 75 minutes before
    #    both 7:30 PM Thames curtains rise:
    #    - ZERO cameras in Lyttelton tonight (Daniel's 3-week unrecorded live-first gate);
    #      Ewan's two brass focus-lock pins rest locked inside Gareth's Equity case for
    #      Duke of York's Oct 28 and Lyttelton's Nov 11 Clean-Glass shoots!
    #    - Harriet Benton reports Lyttelton Opening Week advance hit 93.8% (0.2% shy of
    #      NT Finance's mandatory 94.0% floor, riding on tonight's walk-ups and Robert
    #      Gallagher, Owen Pritchard, and Nadia Osei taking Row Four!).
    #    - Martha Rosen & Greg Okafor confirm St. Mark Week 41 holding 90.5% (Julian's
    #      and Martha's fees still honestly frozen at zero tonight under Clause Four!).
    #    - Sporting 6:18 PM live call from Peter Halvorsen & Nadia Patel backstage at
    #      Duke of York's (95.2% advance, Alistair Finch immaculate in the lobby,
    #      Kenneth Hargrave seated in Row Four!).
    # 2. THE ACT II CLIFFHANGER TWIST AT 6:22 PM:
    #    Priya Subramanian bursts through the steel Lyttelton stage door carrying a
    #    freshly served LONDON HIGH COURT EMERGENCY ANTITRUST & TORTIOUS-INTERFERENCE
    #    MOTION filed by Thames Broadcast's corporate parent naming Equity UK, Clive
    #    Henshaw, Nordic Art-House, AND Julian's Transatlantic Co-Op as co-defendants,
    #    demanding an emergency injunction freezing Nordic's £360K dual-house Clean-Glass
    #    deal AND clawing back Barclays' £90,000 Broadway winter bridge unless BOTH
    #    houses dissolve their joint Cross-Thames Residual Front by Monday morning!
    # =========================================================================
    p224 = (
        "Twenty-six hours and forty-five minutes later on Thursday Opening Night, October 14, at "
        "six-fifteen PM, seventy-five minutes before twin seven-thirty curtains rise across Waterloo "
        "Bridge, I stand empty-handed on Ewan MacAllister's Sitka spruce deck beside Beat One's white "
        "spike tape, Callum's sideways chair, and Ewan's flush knee ramp as Simone, Imogen Adeyemi, "
        "Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Tessa Byrne, Harriet Benton, Ewan, and "
        "Gareth Price gather with Martha Rosen and Greg Okafor on Manhattan speaker and Peter "
        "Halvorsen calling briefly beside Nadia Patel from Duke of York's ninety-five-point-two-"
        "percent backstage. Zero cameras sit inside Lyttelton tonight under Daniel's three-week "
        "unrecorded rule, Harriet reports Opening Week advance at ninety-three-point-eight percent "
        "two-tenths shy of her ninety-four-percent mandate with Robert Gallagher, Owen Pritchard, "
        "and Nadia Osei taking Row Four, and St. Mark holds ninety-point-five with my fees still "
        "frozen at zero. Then at six-twenty-two PM the heavy steel stage door slams open and Priya "
        "Subramanian strides onto Scottish spruce holding a freshly served London High Court "
        "emergency antitrust motion from Thames Broadcast's corporate parent threatening to freeze "
        "Nordic's entire three-hundred-sixty-thousand-pound Clean-Glass deal AND claw back Barclays' "
        "ninety-thousand-pound Broadway winter bridge unless both houses dissolve our Cross-Thames "
        "Residual Front by Monday morning! Looking across Priya's stamped court writ straight into "
        "all five actors' clear eyes with seventy-three minutes to curtain, I lock the room rock-still: "
        '"Fold that High Court writ cleanly into Gareth\'s ledger until ten-fifteen PM, Priya, '
        "because not one syllable of corporate antitrust intimidation touches this spruce deck "
        "seventy-three minutes before curtain! Look at our exact Opening Night board across two "
        "oceans and both banks of the Thames: zero cameras in this room tonight, Ewan's brass pins "
        "locked safe in Equity steel, Imogen's mother and Rafael's mother walking into the stalls, "
        "ninety-three-point-eight percent chasing ninety-four on pure live craft, St. Mark fighting "
        "back at ninety-point-five while my fees stay honestly at zero, and Peter Halvorsen opening "
        "across Waterloo Bridge with fourteen Covent Garden actors holding perpetual residuals. "
        "Claire, clear the stage for half-hour call; Simone, Imogen, Rafael, Hannah, and Callum, "
        'go own eighty-six seconds of unrecorded air, and at ten-fifteen we answer the High Court together."'
    )
    script224 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON STAGE - EVENING",
        "",
        "6:15 PM BST / 1:15 PM EDT. Seventy-five minutes to twin Opening Night curtains. Warm work-lights wash Ewan's Sitka spruce, white spike tape, Callum's sideways chair, and Ewan's flush knee ramp. Zero cameras sit anywhere in the dark house; Ewan's two brass pins rest locked inside Gareth's steel Equity case.",
        "",
        "HARRIET",
        f"""Six-sixteen PM final pre-curtain tally, everybody: Lyttelton Opening Week advance just hit ninety-three-point-eight percent, two-tenths short of Finance's ninety-four-point-zero mandate, with Robert Gallagher, Owen Pritchard, Nadia Osei, Imogen's mother, and Rafael's mother arriving in the stalls right now! {sc("N", "rule_or_effect", "trg_south_bank_autumn_repertory_transfer", 75, {"activation_status": "firing", "intensity_level": "opening_night_oct_14_lyttelton_93_8pct_vs_94_0pct_mandate_opposite_duke_of_yorks_95_2pct"}, "Lyttelton entered October 14 Opening Night at 93.8% advance (0.2% shy of NT Finance's 94.0% floor) opposite Duke of York's 95.2%", trigger_id="trg_south_bank_autumn_repertory_transfer")}""",
        "",
        "MARTHA (V.O.)",
        "And St. Mark Week Forty-One holds steady at ninety-point-five percent entering tonight, Julian, zero discounts, fees honestly frozen until two straight weeks clear! Break legs across the ocean!",
        "",
        "On Claire's second speaker line from across Waterloo Bridge, Peter Halvorsen's dry voice rings warm beside Nadia Patel.",
        "",
        "HALVORSEN (V.O.)",
        "Six-eighteen PM from St. Martin's Lane, ninety-five-point-two percent sold, Alistair immaculate in the lobby, Kenneth Hargrave sitting in Row Four, and fourteen actors holding perpetual Equity ink! Break legs on your spruce, Julian and Daniel!",
        "",
        "NADIA PATEL (V.O.)",
        "Zero brass lighters, zero flat buyouts! See you across the river after bows!",
        "",
        "At 6:22 PM the heavy upstage steel door bangs wide. Priya Subramanian strides onto pale spruce holding a thick blue-backed London High Court motion stamped 5:45 PM.",
        "",
        "PRIYA",
        f"""Hold half-hour one second, everybody! At five-forty-five PM Thames Broadcast's corporate parent served an emergency London High Court antitrust and tortious-interference motion naming Equity UK, Clive Henshaw, Nordic Art-House, AND your Transatlantic Co-Op as co-defendants! They are demanding an emergency injunction freezing Nordic's entire three-hundred-sixty-thousand-pound Clean-Glass deal AND blocking Barclays' ninety-thousand-pound Broadway winter bridge unless BOTH houses dissolve our Cross-Thames Residual Front before Monday morning! {sc("N", "rule_or_effect", "trg_cross_thames_clean_glass_union_front", 100, {"activation_status": "firing", "intensity_level": "thames_broadcast_high_court_antitrust_writ_served_73_minutes_before_oct_14_curtain"}, "Thames Broadcast's corporate parent served an emergency London High Court antitrust motion 73 minutes before Oct 14 curtain threatening Nordic's £360K deal and Barclays' £90K bridge", trigger_id="trg_cross_thames_clean_glass_union_front")}""",
        "",
        "Electric hush clamps across all 890 empty velvet seats. Simone steps calmly beside Imogen, Rafael, Hannah, and Callum on Beat 1's white spike tape.",
        "",
        "JULIAN",
        f"""Fold that High Court writ cleanly into Gareth's ledger until ten-fifteen PM, Priya, because not one syllable of corporate antitrust intimidation touches this spruce deck seventy-three minutes before curtain! Look at our exact Opening Night board across two oceans and both banks of the Thames: zero cameras in this room tonight, Ewan's brass pins locked safe in Equity steel, Imogen's mother and Rafael's mother walking into the stalls, ninety-three-point-eight percent chasing ninety-four on pure live craft, St. Mark fighting back at ninety-point-five while my fees stay honestly at zero, and Peter Halvorsen opening across Waterloo Bridge with fourteen Covent Garden actors holding perpetual residuals. Claire, clear the stage for half-hour call; Simone, Imogen, Rafael, Hannah, and Callum, go own eighty-six seconds of unrecorded air, and at ten-fifteen we answer the High Court together. {sc("M", "person_or_agent", "pc_julian", 50, {"location": "loc_lyttelton_stage", "emotional": "serene_hands_off_pre_curtain_trust -> razor_season_4_act_2_cliffhanger_command"}, "Julian sealed Thames Broadcast's High Court antitrust writ inside Gareth's ledger until post-curtain and sent all five sovereign leads into October 14 Opening Night")}""",
        "",
        "CLAIRE (OVER HEADSET)",
        "Six-twenty-four PM! High Court writ locked off the deck! Places for Opening Night half-hour call, company; zero cameras, live wood!",
        "",
        "FADE OUT.",
    ])

    beat224 = {
        "turn_metadata": {
            "beat_id": 224,
            "scene_title": "Seventy-Five Minutes to Both Curtains",
            "location_id": "loc_lyttelton_stage",
            "in_world_timestamp": "2027-10-14T17:15:00Z",
            "in_world_day_label": "Thursday, Oct 14, 2027 | 6:15 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "26 hours 45 minutes",
            "calendar_check": "Advances monotonically +26h 45m from Beat 223 (Wed Oct 13 14:30:00Z -> Thu Oct 14 17:15:00Z; Thu 6:15 PM BST / 1:15 PM EDT). Exactly 75 minutes before twin 7:30 PM Thames Opening Night curtains.",
            "why_cut_here": "Delivers a razor-edged Season 4 Act II Cliffhanger converging EVERY active clock at 6:15-6:24 PM on Opening Night Oct 14: zero cameras tonight, 93.8% vs. 94.0% NT Finance floor, St. Mark 90.5% under active Clause Four fee freeze, Halvorsen & Nadia Patel calling from Duke of York's 95.2%, AND Thames Broadcast's corporate parent dropping an emergency London High Court antitrust writ threatening Nordic's £360K deal and Barclays' £90K Broadway winter bridge!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Thames Broadcast's corporate parent wants a Monday High Court injunction destroying the Cross-Thames Residual Front and clawing back £90K; Julian wants to shield his five sovereign leads for tonight's live unrecorded curtain before answering High Court at 10:15 PM.",
                    "what_if_they_fail": "Panic poisons Opening Night in front of Robert Gallagher (missing NT's 94.0% floor) OR Monday's High Court freezes Nordic's £360K and triggers St. Mark's Nov 15 closing.",
                    "why_now": "6:22 PM BST Thursday October 14, seventy-three minutes before twin Thames Opening Night curtains.",
                },
                "value_charge_flip": "opening_night_culmination: luminous_ready -> ambushed_by_high_court_antitrust_writ",
                "active_opposition_and_clock": "73 minutes to 7:30 PM twin Thames curtains; Monday morning High Court emergency injunction hearing; Lyttelton 93.8% vs. 94.0% NT Finance floor; St. Mark 90.5% under active Clause Four freeze.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Beating Alistair Finch and winning perpetual residuals across both banks of the Thames provoked an industry-level corporate counter-strike from Thames Broadcast's parent conglomerate seventy-three minutes before curtain. SHOULD: Keep Opening Night wholly sacred on unrecorded Sitka spruce first, then face the High Court united across both banks of the river at 10:15 PM.",
            "pressure_and_dilemma": "Even Alistair Finch is now legally caught in the exact same High Court net if Thames Broadcast freezes Nordic's £360K dual-house deal, setting up an explosive Season 4 Act III collision!",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone steps onto Beat 1's white spike tape completely unshaken beside her four peers before curtain.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "St. Mark holds 90.5% in Week 41 while Julian's and Martha's fees remain honestly frozen at zero tonight.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Twin 7:30 PM Thames Opening Nights arrive at 93.8% (Lyttelton vs. 94.0% NT mandate) opposite 95.2% (Duke of York's).",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Zero cameras sit inside Lyttelton tonight per Daniel's 3-week live-first rule, while Thames Broadcast's High Court writ directly targets Nordic's £360K deal.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "Imogen Adeyemi opens on equal fifth billing with her mother from Manchester seated in the stalls.",
                },
                {
                    "trigger_id": "trg_cross_thames_clean_glass_union_front",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_halvorsen", "npc_nadia_patel", "npc_priya", "npc_gareth", "npc_greg", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive", "npc_ewan", "npc_alistair"],
                    "interaction_or_collision": "Directly attacked by Thames Broadcast's corporate parent in London High Court demanding dissolution by Monday morning.",
                },
                {
                    "trigger_id": "trg_broadway_clause_four_winter_bridge",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_tessa", "npc_harriet", "npc_daniel", "npc_simone", "npc_imogen", "npc_clive"],
                    "interaction_or_collision": "Barclays' £90,000 Broadway winter bridge is directly threatened by Thames Broadcast's emergency High Court freeze demand.",
                },
            ],
            "who_knows_what": {
                "npc_priya": {
                    "knows": [
                        "Thames Broadcast's corporate parent served an emergency London High Court antitrust motion at 5:45 PM threatening Nordic's £360K deal and Barclays' £90K bridge",
                        "Julian sealed the writ inside Gareth's ledger until 10:15 PM post-curtain so Opening Night stays unpolluted",
                    ],
                    "falsely_believes": [
                        "Alistair Finch might quietly welcome Thames Broadcast's High Court motion to escape his residual deal",
                    ],
                    "hides": [
                        "Fierce solicitor's fire realizing that under UK trade-union statutory immunity, Thames Broadcast's antitrust claim over collective performer residuals has a glaring fatal flaw if BOTH houses stand together Monday",
                    ],
                    "must_not_know": [
                        "Whether Alistair Finch will stand beside Equity UK to protect his own £140K Oct 28 Nordic capture or try to cut a separate exit before Monday morning",
                    ],
                    "nested_tom": [
                        "Priya believes Julian sealing the writ until 10:15 PM gave the five leads the exact clean air they need to win Row Four tonight",
                    ],
                },
                "npc_halvorsen": {
                    "knows": [
                        "Duke of York's opens in seventy-five minutes at 95.2% with Kenneth Hargrave in Row Four and fourteen actors under Equity UK perpetual residuals",
                        "Lyttelton opens simultaneously at 93.8% across Waterloo Bridge with zero cameras inside",
                    ],
                    "falsely_believes": [
                        "The legal battle over streaming residuals is completely settled for the autumn",
                    ],
                    "hides": [
                        "Profound quiet joy standing backstage beside Associate Director Nadia Patel on Opening Night",
                    ],
                    "must_not_know": [
                        "That Priya Subramanian just carried Thames Broadcast's emergency High Court antitrust writ onto Lyttelton's spruce minutes after his call ended",
                    ],
                    "nested_tom": [
                        "Halvorsen believes tonight's reviews from Robert Gallagher will pit two genuinely great, uncompromised London productions against each other at last",
                    ],
                },
            },
            "cause_and_effect": "Both banks of the Thames unite on Nordic's £360K Clean-Glass Accord and clear £90K at Barclays -> Because of that, seventy-three minutes before October 14 twin Opening Night curtains, Thames Broadcast's corporate parent drops an emergency High Court antitrust motion threatening Nordic's deal and Broadway's winter bridge -> Irreversible consequence: Julian seals the writ inside Gareth's ledger until 10:15 PM, launching Season 4 Act III (Chunk 17) straight into live twin Opening Night performances and the Monday High Court showdown.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_priya",
                    "obvious_cliche_reaction": "Demands they cancel half-hour call immediately to draft emergency legal briefs.",
                    "original_chosen_reaction": "Delivers the exact 5:45 PM High Court writ plainly into daylight and immediately honors Julian sealing it inside Gareth's ledger until 10:15 PM so the five actors keep their sacred Opening Night air.",
                    "new_light_reframe": "Elevates the Season 4 Act II cliffhanger into true prestige-TV stakes where craft and institutional law stand face to face.",
                    "voice_fingerprint_check": "Crisp, razor-forensic Equity UK legal precision ('naming Equity UK, Clive Henshaw, Nordic Art-House, AND your Transatlantic Co-Op as co-defendants').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Total unruffled steadiness sealing a corporate High Court writ out of sight so five actors breathe unrecorded air first.",
                    "whole_life_pressure": "73 minutes to twin 7:30 PM curtains; 93.8% vs. 94.0% NT mandate; Clause Four fees at zero; Monday High Court injunction looming.",
                    "sensory_perceptions": {
                        "sight": "Blue-backed High Court motion tucked away inside Gareth's steel case beside Ewan's two locked brass pins.",
                        "hearing": "Distant lobby murmur swelling across Lyttelton's doors as 890 patrons stream in.",
                        "touch_and_kinesthetics": "Solid kiln-dried Sitka spruce calm beneath both boots.",
                        "smell": "Resin timber, evening rain, and fresh theatre programmes.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 52 standing on St. Mark's apron before Critics' Preview telling five artists to own the porch while he sat hands-off in the dark."],
                    "emotions": {
                        "surface_emotion": "razor_season_4_act_2_cliffhanger_command",
                        "hidden_underlying_emotion": "fierce_exhilaration_knowing_tonight_belongs_strictly_to_live_unrecorded_air",
                    },
                    "needs": ["Watch October 14 Opening Night hands-off from the rear rail, then unite both banks of the Thames at 10:15 PM to answer Thames Broadcast in High Court"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_priya",
                    "entity_type": "human",
                    "unconscious_effects": "Coiled legal fire steadied instantly by watching Julian protect his actors' pre-curtain silence.",
                    "whole_life_pressure": "Equity UK's Queen's Counsel meets her at 10:30 PM right after bows.",
                    "sensory_perceptions": {
                        "sight": "Five actors standing calm on white spike tape beside Ewan's flush spruce ramp.",
                        "hearing": "Claire calling Opening Night half-hour cleanly over headset.",
                        "touch_and_kinesthetics": "Cool blue paper edge sliding shut inside Gareth's steel ledger.",
                        "smell": "Scottish wood and autumn Thames wind.",
                        "taste": "Cold black tea.",
                    },
                    "triggered_memories": ["Beat 210 five o'clock striking on this exact deck when Thames Broadcast's flat buyout died."],
                    "emotions": {
                        "surface_emotion": "electric_high_court_readiness",
                        "hidden_underlying_emotion": "deep_respect_for_a_director_who_keeps_court_papers_off_an_actors_stage_before_curtain",
                    },
                    "needs": ["Prepare Equity UK's statutory labor-exemption counter-motion for 10:15 PM post-curtain caucus and test whether Alistair Finch stands with them Monday"],
                    "intentions": "Take her seat in the rear stalls to witness Opening Night, then open the High Court war room at 10:15 PM.",
                    "internal_monologue": "Wait until Thames Broadcast's silk discovers UK statutory collective-bargaining immunity applies to streaming residuals. Enjoy your live Opening Night first, all five of you; at ten-fifteen we burn their injunction down.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp critical anticipation taking Row Four Seat One inside Lyttelton while knowing Duke of York's opens simultaneously across Waterloo Bridge.",
                    "whole_life_pressure": "Filing his landmark dual-bank London Opening Night notice before dawn print lock.",
                    "sensory_perceptions": {
                        "sight": "Unadorned Sitka spruce deck glowing warm under Lyttelton house lights with zero cameras anywhere in the circle.",
                        "hearing": "Owen Pritchard and Nadia Osei whispering briskly two seats over beside Imogen's mother from Manchester.",
                        "touch_and_kinesthetics": "Heavy fountain pen uncapped calmly across his leather notebook.",
                        "smell": "Fresh programme ink and warm wool coats.",
                        "taste": "Dry red wine from the foyer.",
                    },
                    "triggered_memories": ["Beat 56 capping his pen after seven seconds of silence at St. Mark and Beat 185 standing first at Edinburgh's Royal Lyceum."],
                    "emotions": {
                        "surface_emotion": "razor_critical_anticipation",
                        "hidden_underlying_emotion": "quiet_thrill_noticing_not_a_single_camera_lens_sits_inside_tonights_opening_room",
                    },
                    "needs": ["Judge tonight's five-lead bare-boards performance honestly on its own live merit"],
                    "intentions": "Watch every second of Act One and Act Two without sentimentality before filing tomorrow's review.",
                    "internal_monologue": "Not a single camera lens in the circle tonight, raw Scottish timber, and an unknown Manchester fifth lead whose mother is beaming in Row Six. Show London what unrecorded air is worth, Julian.",
                    "offscreen_activity": "Takes Row Four Seat One inside the filling Lyttelton auditorium beside Owen Pritchard and Nadia Osei ahead of the 7:30 PM curtain.",
                },
            ],
        },
        "screenplay_beat": {"script": script224},
        "player_handoff": {
            "active_dilemma": "SEASON 4 ACT II CLIFFHANGER (BEAT 224, 224 CUMULATIVE BEATS): Seventy-three minutes remain before twin October 14 Opening Night curtains rise across Waterloo Bridge (Lyttelton 93.8% vs. NT Finance's 94.0% floor with zero cameras tonight; Duke of York's 95.2% under reinstated Halvorsen and Nadia Patel; St. Mark holding 90.5% under active Clause Four zero-fee freeze), AND Thames Broadcast's corporate parent just served an emergency London High Court antitrust writ threatening to freeze Nordic's £360K dual-house Clean-Glass deal and Barclays' £90K Broadway winter bridge by Monday morning!",
            "prompt": "Launch Season 4 Act III (Chunk 17, Beats 225-240) at 7:30 PM BST Thursday, October 14, opening live on Lyttelton's unrecorded Sitka spruce before Robert Gallagher, facing Thames Broadcast's High Court antitrust ambush at 10:15 PM alongside Alistair Finch and Priya Subramanian, and driving St. Mark's Broadway Winter Bridge and November Clean-Glass capture to resolution!",
        },
    }

    return [(p221, beat221), (p222, beat222), (p223, beat223), (p224, beat224)]


def build_chunk_16_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        build_chunk_16_part_a()
        + build_chunk_16_part_b()
        + build_chunk_16_part_c()
        + build_chunk_16_part_d()
    )


def append_curated_chunk_16_qa(qa_path: Path) -> int:
    """Append high-signal Beat 1->224 cross-season multi-hop, trigger-collision, and Season 4 Act II QA items."""
    existing_lines = [ln for ln in qa_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing_lines) + 1

    curated: list[dict[str, Any]] = [
        {
            "category": "five_pm_roll_call_and_blind_lens_conversion",
            "target_entity": "trg_cross_thames_clean_glass_union_front",
            "evidence_beats": [1, 42, 90, 198, 202, 203, 208, 209, 210],
            "question": "Trace how Beat 208's 4:48 PM arrival of Peter Halvorsen resolved Thames Broadcast's 5:00 PM Tue Oct 5 £450,000 cutoff in Beats 209-210, what exact price Daniel set to lift his single veto, which Act I sub-trigger formally retired, and what immediate retaliation Alistair Finch launched at 5:04 PM.",
            "ground_truth": {
                "five_pm_pivot": "With nine minutes left on Thames Broadcast's 5:00 PM BST cutoff (Beat 209), Martha Rosen blasted Halvorsen's Beat 45 Row Six history while warning St. Mark sat at 89.9%; Imogen Adeyemi grilled Halvorsen on Covent Garden cast solidarity; and Daniel lifted his single veto on Nordic Art-House's £280,000 Clean-Glass offer strictly on one costly condition: zero cameras on October 14 Opening Night, requiring three full unrecorded live weeks on Scottish spruce before ONE November brass-pinned capture night (delaying Nordic's wire past Week 40). At 5:00 PM sharp (Beat 210), the Co-Op unanimously rejected Thames Broadcast's £450K flat buyout (with Martha logging a stark fiduciary protest abstention without breaking Equity solidarity), formally retired trg_blind_lens_acoustic_test_protocol (converting 15.4 dB wool baffles and Ewan's brass focus-lock pins into permanent hardware standards), and planted trg_cross_thames_clean_glass_union_front across South Bank, Covent Garden, Clive Henshaw, Priya Subramanian, and both Equity unions. Four minutes later (5:04 PM), Alistair Finch's solicitors served Halvorsen a 60-minute breach ultimatum threatening suspension and £180,000 in streaming damages.",
            },
        },
        {
            "category": "nadia_patel_schedule_six_echo_and_schedule_nine_strike",
            "target_entity": "npc_nadia_patel",
            "evidence_beats": [159, 161, 163, 179, 180, 197, 211, 212, 214, 215],
            "question": "Trace Beat 180 apprentice Nadia Patel's evolution across Season 4 Act II (Beats 211-215): how did Alistair Finch target her after suspending Peter Halvorsen, how did Julian's response echo Beat 161's Rafael Vega standard, and what twin blows killed Finch's zero-residual US stream?",
            "ground_truth": {
                "nadia_arc": "After crossing Waterloo Bridge at 6:15 PM Tue Oct 5 with 11 of 14 Duke of York's cast signatures and challenging both Halvorsen and Julian over her Brixton rent and first West End Associate credit (Beat 211), Nadia Patel was directly targeted by Alistair Finch after he suspended Halvorsen Wednesday morning (Beat 212). At 8:00 AM Thu Oct 7 (Beat 214), Finch laid a full West End Director contract for Duke of York's October 14 Opening Night on Nadia's desk at triple salary contingent on clearing Saturday's zero-residual US camera crew. Honoring Simone's reminder and echoing Beat 161's non-coercive stance with Rafael Vega over Schedule Six, Julian refused to lecture or guilt Nadia, urging her to audit the contract with Priya Subramanian and decide on her own spine. At 10:00 AM Friday (Beat 215), Nadia laid Finch's private Director contract face-up before all fourteen Covent Garden actors, flipping two reluctant commercial leads into a 13-to-1 Equity UK broadcast-equipment refusal while keeping live Hargrave rehearsals running; simultaneously, Kenneth Hargrave (avenging Beat 159's missed Schedule Four rider) invoked Schedule Nine of Martin Hargrave's October license barring global digital streaming without written executor consent, permanently killing Finch's zero-residual US broadcast.",
            },
        },
        {
            "category": "midpoint_clause_four_89_8_and_velvet_stalls_settlement",
            "target_entity": "trg_broadway_clause_four_winter_bridge",
            "evidence_beats": [100, 126, 132, 204, 212, 216, 217, 218, 219, 220, 222],
            "question": "Explain the exact causal chain connecting St. Mark's Beat 217 Week 40 89.8% Clause Four firing, Harriet Benton's £90K Thames Broadcast sponsorship squeeze, Copenhagen's Monday underwriting split, and Alistair Finch's Beat 219-220 velvet-stalls Clean-Glass settlement.",
            "ground_truth": {
                "midpoint_and_settlement": "After Thames Broadcast froze £90,000 in unrelated National Theatre winter education grants (Beat 212), NT's finance board backed Harriet Benton only by imposing a 94.0% Opening-Week floor and pre-curtain Nordic escrow clearance (Beat 216). On Sunday Oct 10 (Beat 217), Friday's Manhattan coastal squalls pulled St. Mark's Week 40 close to 89.8% (following Week 39's 89.7%), automatically firing Clause Four of trg_transatlantic_coop_guild_charter to freeze Julian's and Martha's fees to zero while Martha put a Nov 15 St. Mark closing notice on the docket, prompting trg_broadway_clause_four_winter_bridge. Monday morning (Beat 218), Clive Henshaw revealed Copenhagen capped standalone Lyttelton at £210K with £0 upfront deposit, wiring an immediate £90,000 Wednesday Barclays deposit ONLY for a £360K dual-house Clean-Glass package (£220K South Bank + £140K Duke of York's). At 4:00 PM in Duke of York's velvet stalls (Beat 219), cornered by Schedule Nine and Nadia's 13-to-1 ballot, Alistair Finch dropped Halvorsen's £180K breach claim, reinstated Halvorsen beside Nadia Patel, and signed Ewan's brass pins and Priya's perpetual Equity UK residuals, extracting two sharp commercial concessions: equal top-tier European cinema co-billing beside National Theatre AND capturing Duke of York's on Oct 28 two weeks ahead of Lyttelton's Nov 11 post-three-week shoot. After fierce friction between Hannah Doyle (citing Finch's Beat 100 cropped Donmar memo and Philippa Shaw) and Imogen Adeyemi (Beat 220), Hannah cast the unanimous yes vote with an explicit non-amnesty rider, clearing Nordic's £90,000 at Barclays at 8:12 AM Wednesday Day 45 (Beat 222).",
            },
        },
        {
            "category": "rafael_knee_craft_chain_and_opening_night_cliffhanger",
            "target_entity": "trg_south_bank_autumn_repertory_transfer",
            "evidence_beats": [152, 184, 195, 216, 222, 223, 224],
            "question": "How did Rafael Vega's chronic Beat 152 right knee resurface across Beats 216-223, how did Imogen Adeyemi and Ewan MacAllister resolve it hands-off without Row Four direction, and what exact convergence drives the Beat 224 Season 4 Act II Cliffhanger 73 minutes before Oct 14 twin curtains?",
            "ground_truth": {
                "knee_and_act_2_cliffhanger": "When Imogen Adeyemi's faster Manchester pace compressed the Sitka spruce turnaround from 82 to 76 seconds in Saturday tech (Beat 216), Rafael's Beat 152 chronic right knee flared, leading him to report honestly to 8:00 AM Wednesday Equity UK physio (Beat 222, cleared for Oct 14 strictly under a level 86-second zero-lateral-pivot restriction). At 3:30 PM final dress (Beat 223), Rafael bristled over feeling babied ahead of his mother's Newark arrival and Robert Gallagher's review, until Imogen checked him bluntly on Beat 1's white spike tape while Julian stayed silent in Row Four beside Beat 124's shut notebook; Ewan MacAllister bolted a hand-planed flush Sitka spruce wedge ramp into stage right, turning the slower 86-second Amber Nine shift into deeper stillness as St. Mark rebounded to 90.4% in Week 41. At 6:15-6:24 PM Opening Night Thu Oct 14 (Beat 224), with zero cameras inside Lyttelton, Lyttelton at 93.8% (0.2% below NT Finance's 94.0% floor), St. Mark at 90.5% under active Clause Four zero fees, and Halvorsen and Nadia Patel saluting from Duke of York's 95.2% backstage, Priya Subramanian burst through the stage door with a 5:45 PM London High Court emergency antitrust and tortious-interference motion from Thames Broadcast's corporate parent threatening to freeze Nordic's £360K dual-house deal and Barclays' £90K Broadway winter bridge unless both houses dissolve their Cross-Thames Residual Front by Monday morning; Julian sealed the writ inside Gareth's ledger until 10:15 PM post-curtain so Opening Night remained sacred.",
            },
        },
        {
            "category": "offstage_parity_southwark_restraint_and_ego_release",
            "target_entity": "trg_offstage_parity_vow",
            "evidence_beats": [13, 64, 183, 200, 206, 213, 214, 221, 222],
            "question": "How did trg_offstage_parity_vow anchor Julian and Simone inside their Southwark flat across Beats 213-214 and 221-222 during Season 4 Act II's sharpest institutional collisions?",
            "ground_truth": {
                "act_2_parity": "Keeping both phones dark beside Beat 64's Grove Street brass key and their plain London latch key, Julian and Simone honored Offstage Parity twice across Season 4 Act II. On Wednesday Oct 6 (Beat 213, after Finch suspended Halvorsen and hinted at tempting Nadia Patel), Simone caught Julian's distracted walk over Southwark Bridge and Julian admitted cleanly that his old strategist reflex itched to cross Waterloo Bridge and manage Covent Garden; dropping armor unlocked unhurried intimacy cutting cleanly to Beat 214's dawn call where Julian refused to coerce Nadia. On Tuesday Oct 12 (Beat 221, after formal two-house signing with Alistair Finch while Clause Four kept Julian's Broadway fees at zero), Julian openly named the pride sting of yielding Oct 28 first-mover cinemas to Finch while choosing forty Broadway workers and fourteen Covent Garden actors' futures, sharing quiet unarmored closeness cutting to Beat 222's Day 45 Barclays clearing.",
            },
        },
    ]

    with qa_path.open("a", encoding="utf-8") as f:
        for item in curated:
            full_item = {"qa_id": f"rpg_qa_{next_id:04d}", **item}
            f.write(json.dumps(full_item, ensure_ascii=False) + "\n")
            next_id += 1
    return next_id - 1


def append_chunk_17_handoff_brief(handoff_path: Path) -> None:
    """Append Season 4 Act III Launchpad Brief (Chunk 17: Beats 225-240)."""
    extra = """
---

## 3. Season 4 Act III Launchpad Brief (Chunk 17: Beats 225-240: *Twin Curtains Across the Thames & The High Court Reckoning*)

### Season 4 Act II Settled Ledger (Beats 209-224: Closed & Irreversible)
1. **Five O'Clock Roll Call & Cross-Thames Clean-Glass Front (Beats 209-212):** At 5:00 PM BST Tue Oct 5, the Co-Op unanimously rejected Thames Broadcast's £450K flat buyout (Martha Rosen logging a blunt fiduciary protest abstention without breaking Equity solidarity), formally retired `trg_blind_lens_acoustic_test_protocol` (converting 15.4 dB wool baffles and Ewan MacAllister's machined brass focus-lock pins into permanent hardware law), and planted **`trg_cross_thames_clean_glass_union_front`** with Daniel's iron condition: ZERO cameras on October 14 Opening Night and three full unrecorded live weeks on Scottish spruce before ONE November 11 brass-pinned capture night. Alistair Finch retaliated within four minutes by serving Peter Halvorsen a 60-minute £180K breach demand, suspending Halvorsen Wednesday morning, and coordinating Thames Broadcast's £90,000 freeze on National Theatre's unrelated winter youth-education grants (putting Harriet Benton's desk in Friday board jeopardy).
2. **Nadia Patel's 13-to-1 Equity Ballot & Schedule Nine Strike (Beats 211, 214-215):** When Finch dangled a triple-salary full West End Director contract for Duke of York's Oct 14 straight in front of 25-year-old Associate Director **Nadia Patel** (Beat 180) contingent on Saturday's US camera load-in, Julian honored Simone's counsel and Beat 161's Rafael Vega standard by refusing to lecture or coerce her. Nadia laid Finch's private offer face-up before all fourteen Covent Garden actors Friday morning, winning a **13-to-1 Equity UK broadcast-equipment refusal** while keeping live rehearsals running, as **Kenneth Hargrave** invoked Schedule Nine of Martin Hargrave's October license barring unauthorized global digital streaming, killing Finch's zero-residual US stream permanently.
3. **Midpoint Clause Four Firing (89.8%) & The Velvet Stalls Settlement (Beats 216-222):** Friday's Atlantic coastal squalls dragged St. Mark Broadway Week 40 to **`89.8%`** (following Week 39's `89.7%`), firing **Clause Four** automatically Sunday night to freeze Julian's and Martha's Broadway fees to zero while Martha placed a Nov 15 closing warning on the docket, prompting **`trg_broadway_clause_four_winter_bridge`**. When Clive Henshaw revealed Copenhagen conditioned an immediate £90,000 Wednesday Barclays execution deposit solely on a **£360,000 dual-house European Clean-Glass package** (£220K South Bank + £140K Duke of York's), Julian, Priya, Kenneth, Halvorsen, and Nadia met Alistair Finch inside Duke of York's velvet stalls Monday afternoon (Beat 219). Finch dropped Halvorsen's £180K breach claim, reinstated Halvorsen beside Nadia Patel, and signed Ewan's brass pins plus Priya's perpetual Equity UK residuals, extracting equal top-tier European cinema co-billing AND an **October 28 first-mover shoot** (two weeks ahead of Lyttelton's Nov 11). After fiery friction between Hannah Doyle and Imogen Adeyemi (Beat 220), Hannah cast the final unanimous vote with an explicit non-amnesty rider, clearing Nordic's **£90,000 execution deposit at Barclays at 8:12 AM Wed Oct 13 (Day 45)** (Beat 222) while St. Mark rebounded to **`90.4%` -> `90.5%`** in Week 41!
4. **Rafael's 86-Second Flush Spruce Ramp & The Beat 224 Opening Night Cliffhanger (Beats 216, 222-224):** After Imogen checked Rafael's knee pride on Beat 1's white spike tape and Ewan bolted a flush Sitka spruce wedge ramp into stage right (locking final dress cleanly at 86 seconds), **Thursday Opening Night October 14 (6:15-6:24 PM BST)** arrives with zero cameras in Lyttelton, Lyttelton at **`93.8%`** (0.2% shy of NT Finance's `94.0%` floor), Duke of York's at **`95.2%`**, St. Mark at **`90.5%`** under active Clause Four zero fees, and **Priya Subramanian** bursting onstage 73 minutes before curtain with a **5:45 PM London High Court emergency antitrust and tortious-interference motion** from Thames Broadcast's corporate parent demanding an injunction freezing Nordic's £360K dual-house deal and Barclays' £90K Broadway bridge unless BOTH houses dissolve their Cross-Thames Residual Front by Monday morning! Julian sealed the writ inside Gareth's steel ledger until 10:15 PM so Opening Night stays sacred on unrecorded wood.

### Active Triggers Entering Season 4 Act III (All 7 Live & Colliding)
1. **`trg_offstage_parity_vow`** (`active`: Julian & Simone sharing their Southwark/Borough flat beside Beat 64's key & their London latch key).
2. **`trg_transatlantic_coop_guild_charter`** (`active`: Clause Four zero-fee freeze LIVE after Week 39 89.7% + Week 40 89.8%; Week 41 rebounding at 90.5% seeking two consecutive >=90.0% weeks to thaw!).
3. **`trg_south_bank_autumn_repertory_transfer`** (`active`: 73 minutes to Oct 14 7:30 PM twin curtains; Lyttelton 93.8% vs. NT Finance's 94.0% floor opposite Duke of York's 95.2%!).
4. **`trg_live_capture_broadcast_rights_dilemma`** (`active`: £360K Nordic two-house Clean-Glass deal locked with zero cameras Oct 14, Oct 28 Duke of York's, Nov 11 Lyttelton; directly attacked by Thames Broadcast's High Court antitrust writ!).
5. **`trg_five_seat_repertory_equal_cast_pact`** (`active`: Imogen Adeyemi opens on equal fifth billing with her Manchester mother in the stalls and Rafael gliding across Ewan's flush 86-second spruce ramp).
6. **`trg_cross_thames_clean_glass_union_front`** (`active`: Both banks of the Thames bound under Ewan's brass pins & Priya's perpetual residuals; Thames Broadcast's corporate parent demands dissolution in London High Court by Monday morning!).
7. **`trg_broadway_clause_four_winter_bridge`** (`active`: 30-day Nov 15 St. Mark bridge compact; Condition Two £90K Barclays deposit cleared Oct 13 yet now directly threatened by Thames Broadcast's High Court freeze motion!).

### Retired in Chunk 16 (Cleanly Closed In-Scene)
- **`trg_blind_lens_acoustic_test_protocol`** (`expired` at Beat 210: Sept 28 15.4 dB wool-baffle & brass focus-lock pin specifications permanently embedded into `trg_cross_thames_clean_glass_union_front`).
"""
    with handoff_path.open("a", encoding="utf-8") as f:
        f.write(extra)


def main() -> None:
    engine = ensure_chunk_15_checkpoint()
    beats = build_chunk_16_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 16, got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_metrics: list[dict[str, Any]] = []

    print(
        f"Building Chunk 16 Season 4 Act II (Beats 209-224) for {engine.title} "
        f"from checkpoint beat_count={engine.beat_count}..."
    )
    for offset, (player_input, beat_json) in enumerate(beats, start=209):
        raw_blob = player_input + "\n" + json.dumps(beat_json, ensure_ascii=False)
        assert "\u2014" not in raw_blob, f"Beat {offset} contains forbidden em-dash!"
        assert "\u2013" not in raw_blob, f"Beat {offset} contains forbidden en-dash!"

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

    assert engine.beat_count == 224, f"Expected 224 cumulative beats, got {engine.beat_count}"

    chronicle_summary = (
        "At 5:00 PM Tue Oct 5 on Lyttelton's spruce deck, the Co-Op rejects Thames Broadcast's £450K buyout "
        "(Martha logging a fiduciary protest abstention), retires trg_blind_lens_acoustic_test_protocol into "
        "permanent brass-pinned hardware law, and signs trg_cross_thames_clean_glass_union_front beside Peter "
        "Halvorsen under Daniel's three-week unrecorded Opening Night rule. Alistair Finch suspends Halvorsen "
        "under a £180K breach claim, freezes £90K of unrelated National Theatre grants via Thames Broadcast, "
        "and dangles a triple-salary West End Director contract before Beat 180 Associate Director Nadia Patel, "
        "who exposes it to Covent Garden's cast for a 13-to-1 Equity refusal paired with Kenneth Hargrave's "
        "Schedule Nine streaming veto. When St. Mark hits 89.8% firing Clause Four (trg_broadway_clause_four_winter_bridge), "
        "Finch settles in Duke of York's velvet stalls for £360K dual-house Nordic Clean-Glass (claiming equal "
        "billing and Oct 28 first-mover screens), clearing £90K at Barclays as Ewan's spruce ramp locks 86-second "
        "dress and Thames Broadcast drops a High Court antitrust writ 73 minutes before Oct 14 twin curtains."
    )
    engine.arc_summaries.append({
        "chunk_index": 16,
        "beat_range": "209-224",
        "time_span": "2027-10-05T15:51:00Z -> 2027-10-14T17:15:00Z (9d 1h 24m across 16 sequential beats)",
        "summary": chronicle_summary,
    })

    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    em_dash_count = sp_text.count("\u2014")
    en_dash_count = sp_text.count("\u2013")
    assert em_dash_count == 0, f"FULL_SCREENPLAY.fountain contains {em_dash_count} em-dashes!"
    assert en_dash_count == 0, f"FULL_SCREENPLAY.fountain contains {en_dash_count} en-dashes!"

    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    total_qa_with_curated = append_curated_chunk_16_qa(OUT_DIR / "benchmark_qa.jsonl")
    qa_info["total_qa_items"] = total_qa_with_curated

    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=17,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_17_handoff.md",
    )
    append_chunk_17_handoff_brief(handoff_path)

    chunk16_words = sum(m["clean_words"] for m in beat_metrics)
    cum_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    cum_total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    all_triggers = {tid: tr.status for tid, tr in engine.triggers.items()}

    summary = {
        "cumulative_beats": engine.beat_count,
        "chunk_16_beats": len(beats),
        "chunk_16_errors": total_errors,
        "chunk_16_warnings": total_warnings,
        "chunk_16_visible_words": chunk16_words,
        "chunk_16_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in beat_metrics) / len(beat_metrics), 3
        ),
        "cumulative_visible_words": cum_visible_words,
        "cumulative_total_words_with_notes": cum_total_words_with_notes,
        "full_screenplay_em_dashes": em_dash_count,
        "full_screenplay_en_dashes": en_dash_count,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "final_clock_iso": engine.clock_iso,
        "active_triggers_count": len(active_triggers),
        "active_triggers": active_triggers,
        "all_triggers_tracked_count": len(all_triggers),
        "trigger_statuses": all_triggers,
        "arc_summaries_count": len(engine.arc_summaries),
        "chronicle_word_count": len(chronicle_summary.split()),
        "chunk_16_beat_metrics": beat_metrics,
        "screenplay": sp_info,
        "benchmark_qa": qa_info,
        "handoff_path": str(handoff_path),
        "world_state_path": str(OUT_DIR / "world_state.json"),
        "beats_jsonl_path": str(OUT_DIR / "beats.jsonl"),
    }
    print("\n=== CHUNK 16 (SEASON 4 ACT II) BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
