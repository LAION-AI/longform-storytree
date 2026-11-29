#!/usr/bin/env python3
"""Build Chunk 15 (Beats 193-208, Season 4 Act I: South Bank Repertory & The Live-Capture Camera)
for Scenario 02: The Fourth Wall Rehearsal.

Resumes reproducibly from the verified Chunk 14 checkpoint (beat_count == 192,
running build_chunk_14.py first if needed), advances 16 sequential HBO-grade beats
(Beats 193-208) with monotonic ISO timestamps (2027-09-20T13:00:00Z ->
2027-10-05T15:45:00Z), validates every beat via validate_beat() asserting 0 errors,
0 warnings, 350-500 visible words, and >=80% dialogue discipline, folds all inline
W/M/N state changes, honors Naomi Delgado's permanent Chicago directing residency,
loads Ewan MacAllister's Sitka spruce deck onto National Theatre South Bank's
Lyttelton stage opposite Alistair Finch & Peter Halvorsen's October Duke of York's
Hargrave opening, introduces three grounded adult figures (live-capture director
Clive Henshaw, Equity UK broadcast negotiator Priya Subramanian, and Manchester/RSC
repertory actress Imogen Adeyemi), plants 2 intricate conditional triggers
(trg_five_seat_repertory_equal_cast_pact & trg_blind_lens_acoustic_test_protocol)
colliding live with Season 4's active triggers and St. Mark's 89.7% Clause Four
strike, weaves concrete callbacks spanning Seasons 1, 2, and 3, delivers two earned
consensual adult sensual sequences (50% non-graphic soft-erotic prose / 50% crisp
HBO fade-to-black into morning reckoning), closes on a taut Season 4 Act I cliffhanger
(Beat 208), appends a ~140-word Chunk 15 chronicle summary to engine.arc_summaries,
and exports:
  - world_state.json (208 cumulative beats)
  - beats.jsonl (208 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 208 beats, zero em-dashes)
  - benchmark_qa.jsonl (cross-season Beat 1->208 multi-hop & trigger QA)
  - chunk_16_handoff.md (Season 4 Act II handoff brief for Beats 209-224)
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
CHUNK14_SCRIPT = OUT_DIR / "build_chunk_14.py"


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


def ensure_chunk_14_checkpoint() -> RPGStateEngine:
    """Ensure OUT_DIR holds the exact Beat-192 Chunk 14 checkpoint before loading."""
    ws_path = OUT_DIR / "world_state.json"
    needs_rebuild = True
    if ws_path.exists():
        try:
            data = json.loads(ws_path.read_text(encoding="utf-8"))
            if int(data.get("beat_count", -1)) == 192:
                needs_rebuild = False
        except Exception:
            needs_rebuild = True

    if needs_rebuild:
        print("Rebuilding verified Chunk 14 checkpoint (Beats 1-192) first...")
        subprocess.run([sys.executable, str(CHUNK14_SCRIPT)], check=True)

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 192, f"Expected Chunk 14 checkpoint at beat_count==192, got {engine.beat_count}"
    return engine


def build_chunk_15_part_a() -> list[tuple[str, dict[str, Any]]]:
    """Beats 193-196: Spruce on the South Bank, Two Locked Lenses Zero Cranes, White Spike Tape New Blade, The Fifth Seat on Equal Terms."""

    # =========================================================================
    # BEAT 193: Mon Sep 20, 2027 - 13:00:00Z (+21d 16h 45m from Beat 192; 2:00 PM BST / 9:00 AM EDT)
    # National Theatre South Bank, Lyttelton Mainstage (linked live to St. Mark NYC).
    # Three weeks after Edinburgh closing. Ewan MacAllister's kiln-dried Sitka
    # spruce deck rolls onto South Bank; Claire lays Beat 1's white spike tape.
    # Naomi Delgado's Chicago storefront opened Sept 1 to glowing notices (she stays
    # permanently in Chicago). Alistair Finch's Duke of York's Hargrave sits at 87%
    # advance opening Oct 14 directly across Waterloo Bridge. Martha Rosen drops
    # hard Broadway reality: without Simone or Naomi on Forty-Fourth Street, St. Mark's
    # autumn advance softened to 91.1%, putting Clause Four back in sight as Clive
    # Henshaw waits upstairs with the £450,000 live-capture clock (23 days left).
    # =========================================================================
    p193 = (
        "Three weeks after closing Edinburgh, on Monday afternoon September 20 at 2:00 PM BST inside "
        "National Theatre South Bank's wide concrete Lyttelton stage, I watch Ewan MacAllister lock the "
        "final kiln-dried Sitka spruce panel down onto machined brass bushings while Claire presses fresh "
        "white spike tape onto Scottish wood right beside Callum Reid's sideways chair. With Simone, "
        "Rafael, Hannah Doyle, Callum, Daniel, Tessa Byrne, Harriet Benton, and Gareth Price standing "
        "around the open deck as Martha Rosen and Greg Okafor connect live from St. Mark in Manhattan, "
        "Harriet confirms our October fourteenth Lyttelton opening collides head-on across Waterloo Bridge "
        "with Alistair Finch's eighty-seven-percent Duke of York's advance, and Martha cuts sharply across "
        "Ewan's timber pride to warn that St. Mark's autumn advance just slipped to ninety-one-point-one "
        "percent with Simone and Rafael in London and Naomi Delgado thriving permanently in Chicago. "
        "Keeping my hands empty beside Beat One-Twenty-Four's stitched notebook without flinching at "
        "Martha's blunt numbers, I answer both rooms straight: "
        '"Thank you for putting ninety-one-point-one percent on the board before coffee cools, Martha, '
        "because nobody here pretends Scottish spruce pays Manhattan rent by itself. Naomi Delgado earned "
        "every word of her Chicago notices and stays west where she belongs; tomorrow morning at eleven "
        "our quartet auditions her peer successor right on that white spike tape with zero celebrity "
        "shortcuts. And before anyone tears Daniel or Martha apart over four hundred fifty thousand pounds, "
        "we walk upstairs at four-fifteen and let Clive Henshaw and Equity broadcast counsel Priya "
        'Subramanian show us every camera clause in broad daylight. Twenty-three days on the clock."'
    )
    script193 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON STAGE - AFTERNOON",
        "",
        "2:00 PM BST / 9:00 AM EDT. Wide concrete walls frame Ewan MacAllister's Scottish Sitka spruce deck and Claire's fresh white spike tape beside Callum's sideways chair. Julian, Simone, Rafael, Hannah, Callum, Daniel, Tessa, Harriet, and Gareth face Martha Rosen and Greg Okafor live on screen.",
        "",
        "EWAN",
        f"""Sixteen Scottish spruce panels locked flush onto National Theatre deck steel, zero millimeter play in the brass bushings, and every Scottish BECTU rail cleared! Let Mayfair put velvet across the bridge; this floor rings true! {sc("W", "location", "loc_lyttelton_stage", 75, {"physical_condition": "ewan_sitka_spruce_modular_deck_installed_with_white_spike_tape", "atmosphere": "electric_season_4_south_bank_load_in_tension"}, "Ewan MacAllister installed the Edinburgh Sitka spruce modular deck cleanly onto National Theatre South Bank's Lyttelton mainstage")}""",
        "",
        "HARRIET",
        f"""October fourteenth Lyttelton twin-bill opening is officially locked on South Bank's press sheet, Julian: the exact Thursday Alistair Finch and Peter Halvorsen open Hargrave across Waterloo Bridge at Duke of York's, now climbing to eighty-seven percent advance with riverfront posters already up. Twenty-three days remain on Thames Broadcast's four-hundred-fifty-thousand-pound live-capture clock, and their director Clive Henshaw arrives upstairs at four-fifteen alongside Equity broadcast negotiator Priya Subramanian. {sc("N", "rule_or_effect", "trg_south_bank_autumn_repertory_transfer", 50, {"activation_status": "firing", "intensity_level": "october_14_twin_opening_locked_opposite_duke_of_yorks_87pct_advance"}, "Harriet Benton locked October 14 Lyttelton opening opposite Finch's 87% Duke of York's advance", trigger_id="trg_south_bank_autumn_repertory_transfer")}""",
        "",
        "Martha Rosen cuts sharply across Ewan's applause on the wide Manhattan monitor, tapping her weekly St. Mark sheet.",
        "",
        "MARTHA (ON SCREEN)",
        f"""Lovely timber, Ewan, truly, now hear Manhattan arithmetic before Daniel starts preaching against cameras! Naomi Delgado's Chicago storefront premiere just drew raves so she is booked solid west of Lake Michigan, our new resident Broadway leads are working their hearts out, and St. Mark's autumn advance just drifted to ninety-one-point-one percent! One rainy week below ninety fires Clause Four again! Four hundred fifty thousand pounds endows this Co-Op Guild for five years! {sc("W", "group_or_faction", "grp_production_equity", 50, {"alert_level": "st_mark_autumn_advance_91_1pct_near_clause_four_cliff_23_days_to_broadcast_cutoff", "resources": "edinburgh_43200_reserve_intact_broadway_91_1pct_softening_without_original_leads"}, "Martha reported St. Mark Broadway autumn advance softened to 91.1% without Simone, Rafael, or Naomi")}""",
        "",
        "DANIEL",
        "Hold on, Martha! You barely gave us twenty minutes on dry wood before waving Clause Four to bully five actors into putting cinema cranes inside our pauses!",
        "",
        "JULIAN",
        f"""Thank you for putting ninety-one-point-one percent on the board before coffee cools, Martha, because nobody here pretends Scottish spruce pays Manhattan rent by itself. Naomi Delgado earned every word of her Chicago notices and stays west where she belongs; tomorrow morning at eleven our quartet auditions her peer successor right on that white spike tape with zero celebrity shortcuts. And before anyone tears Daniel or Martha apart over four hundred fifty thousand pounds, we walk upstairs at four-fifteen and let Clive Henshaw and Equity broadcast counsel Priya Subramanian show us every camera clause in broad daylight. Twenty-three days on the clock. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_lyttelton_stage", "emotional": "luminous_season_3_closing_grace -> razor_alert_season_4_command"}, "Julian opened Season 4 load-in at Lyttelton facing Broadway softening, Finch's 87% advance, and the 23-day camera clock")}""",
        "",
        "SIMONE",
        "Four-fifteen upstairs, Daniel, and bring your red pencil instead of your temper. I want to hear what Clive Henshaw actually intends to put behind our backs before I say yes or no.",
        "",
        "RAFAEL",
        "And tomorrow at eleven we find somebody brave enough to walk onto Beat One's white spike tape without imitating Naomi Delgado. Let us go meet the camera man.",
    ])

    beat193 = {
        "turn_metadata": {
            "beat_id": 193,
            "scene_title": "Spruce on the South Bank",
            "location_id": "loc_lyttelton_stage",
            "in_world_timestamp": "2027-09-20T13:00:00Z",
            "in_world_day_label": "Monday, Sep 20, 2027 | 2:00 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "21 days 16 hours 45 minutes",
            "calendar_check": "Advances monotonically +21d 16h 45m from Beat 192 (Sun Aug 29 20:15:00Z -> Mon Sep 20 13:00:00Z; Monday 2:00 PM BST London / 9:00 AM EDT NYC). 23 days remain on the 45-day broadcast clock expiring Oct 13.",
            "why_cut_here": "Launches Season 4 Act I cleanly on Ewan's installed Sitka spruce deck at National Theatre South Bank, colliding Finch's 87% Duke of York's Oct 14 advance, St. Mark's 91.1% autumn softening without Naomi/Simone/Rafael, and the imminent 4:15 PM meeting with Clive Henshaw and Priya Subramanian.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Martha wants Daniel and the ensemble to treat the £450K broadcast bid as urgent survival; Julian wants both sides to inspect real clauses in daylight before digging trenches.",
                    "what_if_they_fail": "Blind ideological warfare splits the Co-Op before tomorrow's peer auditions and lets Clause Four ambush Broadway.",
                    "why_now": "Monday Sept 20 load-in, 24 days before Oct 14 twin Thames openings and 23 days before Oct 13 broadcast cutoff.",
                },
                "value_charge_flip": "post_edinburgh_afterglow: buoyant -> sharply_tested_by_broadway_math_and_thames_rivalry",
                "active_opposition_and_clock": "23 days to Oct 13 £450K cutoff; 24 days to Oct 14 Lyttelton vs. Duke of York's (87% advance); St. Mark softening at 91.1% above Clause Four's 90.0% cliff.",
                "someone_behaves_badly": "Martha Rosen cuts bluntly across Ewan MacAllister's Scottish timber triumph to wave St. Mark's 91.1% sheet directly in Daniel's face.",
            },
            "core_problem": "IS: Winning Edinburgh bought £43,200 reserve and returned Julian's and Daniel's £75K, yet St. Mark without its original marquee leads is already softening toward 91.1% while Finch climbs to 87% across Waterloo Bridge. SHOULD: Keep open-ledger solidarity intact across two fresh crucibles without letting panic dictate artistic votes.",
            "pressure_and_dilemma": "Rejecting £450K preserves pure unrecorded live craft yet leaves St. Mark exposed to winter Clause Four freezes; grabbing £450K blindly risks surrendering live intimacy and actor residuals.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Julian and Simone now share an autumn Borough/Southwark flat on equal terms; rehearsal-room work remains strictly transparent.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "St. Mark's 91.1% autumn advance puts Clause Four's 90.0% two-week freeze threshold back in live play, intensifying Martha's push for £450K endowment solvency.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "October 14 Lyttelton opening locked directly opposite Finch's 87% Duke of York's advance; peer auditions for Naomi's vacated seat set for Tuesday 11 AM.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "23 days remain on the 45-day unanimous ratification clock; Clive Henshaw and Equity negotiator Priya Subramanian arrive upstairs at 4:15 PM.",
                },
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": [
                        "St. Mark autumn advance drifted to 91.1% with Simone and Rafael in London and Naomi Delgado permanently running her hit Chicago storefront",
                        "Clive Henshaw and Equity UK broadcast counsel Priya Subramanian meet the Co-Op upstairs at 4:15 PM over the £450,000 offer",
                    ],
                    "falsely_believes": [
                        "Once Daniel hears £450,000 keeps St. Mark safe from Clause Four for five years, he will stop treating broadcast cameras as mortal enemies",
                    ],
                    "hides": [
                        "Sharp midnight dread that St. Mark's new resident Broadway leads cannot hold 90.0% through October rain without institutional endowment backing",
                    ],
                    "must_not_know": [
                        "That Priya Subramanian already uncovered an algorithmic clip-slicing and £1,500 flat residual buyout buried inside Paragraph 11 of Thames Broadcast's term sheet",
                    ],
                    "nested_tom": [
                        "Martha believes Daniel assumes she only cares about money rather than keeping forty union livelihoods solvent on Forty-Fourth Street",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Martha already used St. Mark's 91.1% advance on day one of South Bank load-in to press for the £450,000 broadcast deal",
                        "Clive Henshaw and Priya Subramanian are arriving at 4:15 PM",
                    ],
                    "falsely_believes": [
                        "Clive Henshaw will walk in pitching standard commercial multi-camera cranes and glossy close-ups easy to shoot down on craft grounds",
                    ],
                    "hides": [
                        "Uneasy guilt knowing his £40,000 came back clean from Edinburgh while Martha is staring down a softening Broadway fall",
                    ],
                    "must_not_know": [
                        "That Clive Henshaw genuinely hates camera cranes and is about to pitch an austere two-locked-lens acoustic capture that unsettles Daniel's own assumptions",
                    ],
                    "nested_tom": [
                        "Daniel believes Simone is staying deliberately quiet until she hears Clive's actual technical setup upstairs",
                    ],
                },
            },
            "cause_and_effect": "Three weeks after Edinburgh's Beat 192 ghost light, Ewan installs the Sitka spruce deck at Lyttelton -> Because of that, Harriet locks the Oct 14 clash with Finch's 87% Duke of York's run while Martha reveals St. Mark's 91.1% autumn softening -> Irreversible consequence: the Co-Op walks into the 4:15 PM Clive Henshaw and Priya Subramanian meeting with real Manhattan financial pressure already colliding against Daniel's live-room purism.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Smiles warmly at the reunion and waits politely for a formal finance meeting to mention Broadway numbers.",
                    "original_chosen_reaction": "Cuts bluntly across Ewan's spruce applause on screen with St. Mark's 91.1% advance, refusing sentimental festival euphoria.",
                    "new_light_reframe": "Grounds Martha's £450K urgency in authentic fiduciary survival rather than cartoon greed.",
                    "voice_fingerprint_check": "Crisp, unsentimental Manhattan producer punch ('Lovely timber, Ewan, truly, now hear Manhattan arithmetic').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet exhilaration standing on Ewan's Scottish spruce inside the National Theatre balanced by sharp alertness to Martha's 91.1% warning.",
                    "whole_life_pressure": "Unpacked two boxes at their Borough flat last night; still needs to pick up coffee filters before rain hits Waterloo.",
                    "sensory_perceptions": {
                        "sight": "Fresh white spike tape cutting crisp across pale kiln-dried Sitka spruce beneath concrete Lyttelton fly towers.",
                        "hearing": "Ewan's brass bushings clicking home; Martha's crisp New York voice ringing off concrete walls.",
                        "touch_and_kinesthetics": "Beat 124's full stitched notebook resting calm in his jacket beside a fresh blank autumn notebook.",
                        "smell": "Resinous Sitka spruce and damp Thames air drifting from the loading dock.",
                        "taste": "Black espresso.",
                    },
                    "triggered_memories": ["Beat 1's white spike tape in Hell's Kitchen and Beat 192's ghost light on this exact Scottish deck."],
                    "emotions": {
                        "surface_emotion": "razor_alert_season_4_command",
                        "hidden_underlying_emotion": "fierce_determination_to_protect_both_broadway_livelihoods_and_live_craft",
                    },
                    "needs": ["Hear Clive Henshaw's technical pitch and Priya Subramanian's contract audit together at 4:15 PM"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Protective calm watching Daniel flare up while remembering her own Beat 12 rejection of the Vermont streaming pilot.",
                    "whole_life_pressure": "Three hours of vocal warmup before tomorrow's 11 AM peer auditions on white spike tape.",
                    "sensory_perceptions": {
                        "sight": "Callum's plain Chelsea wooden chair sitting steady beside fresh white tape on Scottish wood.",
                        "hearing": "Martha's sharp Manhattan cadence colliding with Daniel's dry snap.",
                        "touch_and_kinesthetics": "Warm wool collar pulled up against cool South Bank draft.",
                        "smell": "Fresh timber and theater dust.",
                        "taste": "Peppermint tea.",
                    },
                    "triggered_memories": ["Beat 12 turning down the Vermont streaming pilot on St. Mark's fire stairs."],
                    "emotions": {
                        "surface_emotion": "composed_investigative_poise",
                        "hidden_underlying_emotion": "genuine_curiosity_mixed_with_wary_guard_against_cameras",
                    },
                    "needs": ["Hear Clive Henshaw's exact physical lens setup and Priya's residual terms before taking a side"],
                    "intentions": "Keep Daniel grounded until 4:15 PM so they test Clive's real craft rather than fighting shadows.",
                    "internal_monologue": "Ninety-one-point-one in Manhattan is real, and Daniel is already swinging before we even see the lens. Let Clive Henshaw lay his hardware on the table at four-fifteen.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_clive",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet craftsman's pride wanting to prove live-capture cinema can serve bare timber instead of cannibalizing it.",
                    "whole_life_pressure": "Thames Broadcast's managing director texted twice demanding a fast sign-off before Alistair Finch's dining club steals the autumn cinema slot.",
                    "sensory_perceptions": {
                        "sight": "Grey Thames barges sliding past the National Theatre river terrace.",
                        "hearing": "Rain tapping concrete outside the River Room glass.",
                        "touch_and_kinesthetics": "Heavy brushed-aluminum acoustic baffle prototype resting beside his leather satchel.",
                        "smell": "Wet Thames wind and black filter coffee.",
                        "taste": "Bitter canteen espresso.",
                    },
                    "triggered_memories": ["Shooting his first unedited single-lens Donmar archival film in 2018 when an actor forgot the glass existed."],
                    "emotions": {
                        "surface_emotion": "dry_unsentimental_readiness",
                        "hidden_underlying_emotion": "unease_over_thames_broadcasts_fine_print_in_paragraph_eleven",
                    },
                    "needs": ["Win Daniel's and Simone's honest attention on craft before the commercial lawyers poison the room"],
                    "intentions": "Lay his acoustic baffle directly onto the River Room table at 4:15 PM and dismantle every multi-camera stereotype in three minutes.",
                    "internal_monologue": "I already know the playwright hates cranes and close-ups; so do I. If Priya Subramanian tears Paragraph Eleven to shreds upstairs, honestly, good, somebody needs to force Thames Broadcast to pay honest residuals.",
                    "offscreen_activity": "Waits in the National Theatre River Room unpacking an acoustic lens baffle beside Equity UK broadcast negotiator Priya Subramanian ahead of the 4:15 PM meeting.",
                },
            ],
        },
        "screenplay_beat": {"script": script193},
        "player_handoff": {
            "active_dilemma": "St. Mark has drifted to 91.1% without its original marquee leads while Alistair Finch climbs to 87% across Waterloo Bridge; Clive Henshaw and Equity broadcast negotiator Priya Subramanian wait upstairs with the £450,000 term sheet.",
            "prompt": "Advance two hours and fifteen minutes to 4:15 PM BST in National Theatre's River Boardroom to confront Clive Henshaw's live-capture pitch and Priya Subramanian's forensic audit of the £450,000 contract.",
        },
    }

    # =========================================================================
    # BEAT 194: Mon Sep 20, 2027 - 15:15:00Z (+2h 15m from Beat 193; 4:15 PM BST)
    # National Theatre South Bank, River Boardroom (Thames visible through glass).
    # Introduces CLIVE HENSHAW (46, acclaimed British live-broadcast film director)
    # and PRIYA SUBRAMANIAN (38, Equity UK Broadcast & Residuals Negotiator).
    # Reversal of expectations: Clive hates multi-camera cranes too and pitches
    # two fixed acoustic-baffled lenses at the rear dress circle (zero cranes,
    # zero stalls blocked, zero retakes). Then Priya drops the forensic trap:
    # Paragraph 11's "algorithmic promo-clip sub-licensing" and Schedule Four's
    # £1,500 flat global streaming residual buyout!
    # =========================================================================
    p194 = (
        "Two hours and fifteen minutes later at 4:15 PM BST inside National Theatre's glass-walled River "
        "Boardroom overlooking grey Thames rain and Waterloo Bridge, sitting beside Simone, Daniel, Tessa "
        "Byrne, Harriet Benton, and Gareth Price with Martha Rosen and Greg Okafor live on screen, I watch "
        "forty-six-year-old British live-broadcast director Clive Henshaw disarm Daniel's caricature "
        "immediately by setting a matte acoustic lens housing on the oak and pitching zero cranes, zero "
        "blocked stalls, zero retakes, and two fixed rear-circle lenses capturing raw room air. Yet before "
        "Martha can reach for a pen, thirty-eight-year-old Equity UK broadcast negotiator Priya "
        "Subramanian slices straight past Clive's artistry to Paragraph Eleven and Schedule Four of Thames "
        "Broadcast's four-hundred-fifty-thousand-pound term sheet, exposing an algorithmic fifteen-second "
        "clip-slicing license AND a one-thousand-five-hundred-pound flat perpetual streaming residual "
        "buyout. Watching Clive bristle at Daniel's suspicion while refusing to defend his own consortium's "
        "fine print, I pin both the glass and the ink squarely on the table: "
        '"Credit where earned, Clive: bringing an acoustic baffle instead of cranes shows you actually '
        "heard how this company works. Now hear Priya Subramanian clearly: last month six artists "
        "including our stage manager split a forty-percent equal Edinburgh pool in daylight. Nobody signs "
        "a fifteen-hundred-pound residual buyout OR hands algorithms Daniel's eight-second silence for "
        "fifteen-second phone ads. Carry Priya's redline back to Thames Broadcast tonight, Clive; return "
        'Thursday with clean perpetual residuals."'
    )
    script194 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - RIVER BOARDROOM - LATE AFTERNOON",
        "",
        "4:15 PM BST. Thames barges slide past rain-streaked glass. CLIVE HENSHAW (46, rumpled tweed, acoustic lens baffle on oak) and PRIYA SUBRAMANIAN (38, dark blazer, red-tabbed contract) face Julian, Simone, Daniel, Tessa, Harriet, and Gareth with Martha and Greg on screen.",
        "",
        "CLIVE",
        f"""Put your pitchforks away, Daniel; I despise six-camera cranes as much as you do. My pitch uses zero floor tracks, zero blocked stalls, zero retakes, and two rear-circle acoustic-baffled lenses capturing raw room air. Your eight-second silence stays eight seconds, never cut away! {sc("M", "person_or_agent", "npc_clive", 50, {"age": 46, "role": "live_broadcast_film_director", "location": "loc_nt_river_room", "emotional": "dry_unsentimental_readiness -> bristling_craft_conviction"}, "Clive Henshaw pitched an austere two-locked-lens acoustic live capture disarming Daniel's crane caricature")}""",
        "",
        "DANIEL",
        "Spare me the monastic film-school sales talk, Clive. Every commercial broadcaster who pays four hundred fifty thousand pounds buys a replay button over living breath!",
        "",
        "Clive leans forward sharply, real irritation flashing across his weathered face.",
        "",
        "CLIVE",
        "Do not lump me with press junkets, Daniel! Half of Yorkshire and Scotland cannot drop ninety quid on London trains! Calling small West End exclusivity sacred is awfully comfortable from a Brooklyn brownstone!",
        "",
        "Priya Subramanian taps her red-tabbed contract flat onto oak, cutting cleanly through both men's heat.",
        "",
        "PRIYA",
        f"""Save the philosophy until everybody reads Paragraph Eleven and Schedule Four of Thames Broadcast's term sheet! Paragraph Eleven grants perpetual 'algorithmic promotional clip sub-licensing,' slicing your play into fifteen-second vertical teasers without author approval. Schedule Four caps every actor and Claire's stage management at a flat fifteen-hundred-pound global buyout with zero perpetual residuals! {sc("M", "person_or_agent", "npc_priya", 50, {"age": 38, "role": "equity_uk_broadcast_negotiator", "location": "loc_nt_river_room", "emotional": "razor_forensic_command", "knowledge_gained": "Exposed Paragraph 11 algorithmic clip-slicing and Schedule Four £1,500 flat residual buyout live before the Co-Op"}, "Priya Subramanian exposed the hidden commercial residual and clip-slicing traps inside Thames Broadcast's £450K term sheet")}""",
        "",
        "MARTHA (ON SCREEN)",
        "Fifteen hundred flat is insulting, Priya, negotiate that up, yet do not blow up four hundred fifty thousand pounds when Broadway sits at ninety-one-point-one!",
        "",
        "JULIAN",
        f"""Credit where earned, Clive: bringing an acoustic baffle instead of cranes shows you actually heard how this company works. Now hear Priya Subramanian clearly: last month six artists including our stage manager split a forty-percent equal Edinburgh pool in daylight. Nobody signs a fifteen-hundred-pound residual buyout OR hands algorithms Daniel's eight-second silence for fifteen-second phone ads. Carry Priya's redline back to Thames Broadcast tonight, Clive; return Thursday with clean perpetual residuals. {sc("M", "person_or_agent", "npc_daniel", 25, {"emotional": "fierce_protective_revolt_against_cameras -> unsettled_alert_respect_for_priya_and_clive"}, "Daniel registered Clive's genuine regional-access argument alongside Priya's forensic exposure of Paragraph 11")}""",
        "",
        "Clive glances once at Priya's margin, exhaling a dry grunt.",
        "",
        "CLIVE",
        "Fair hit, Priya. Thames Broadcast's lawyers slipped Schedule Four past Nordic Art-House too. Give me until Thursday at three; I will fight my own financiers over residuals if you listen to my glass.",
        "",
        "SIMONE",
        "Thursday at three, Clive. Tomorrow belongs to white spike tape and our fifth lead.",
    ])

    beat194 = {
        "turn_metadata": {
            "beat_id": 194,
            "scene_title": "Two Locked Lenses, Zero Cranes",
            "location_id": "loc_nt_river_room",
            "in_world_timestamp": "2027-09-20T15:15:00Z",
            "in_world_day_label": "Monday, Sep 20, 2027 | 4:15 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 15 minutes",
            "calendar_check": "Advances monotonically +2h 15m from Beat 193 (Mon Sep 20 13:00:00Z -> Mon Sep 20 15:15:00Z; Monday 4:15 PM BST).",
            "why_cut_here": "Introduces Clive Henshaw (46) as a genuinely sharp artistic counter-voice (regional access + two fixed acoustic lenses) rather than a cartoon TV hack, then flips the room via Priya Subramanian (38) exposing Paragraph 11's algorithmic clip-slicing and Schedule Four's £1,500 flat buyout, setting Thursday 3 PM as the next live deadline.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clive wants the company to judge his fixed-lens craft honestly; Priya wants the Co-Op to refuse residual buyouts; Martha wants the £450K alive.",
                    "what_if_they_fail": "Accepting Schedule Four betrays Beat 190's equal-ownership ethos; chasing Clive out blindly loses regional audiences and five-year guild solvency.",
                    "why_now": "23 days left on the 45-day broadcast clock; Clive faces Thames Broadcast's lawyers tonight.",
                },
                "value_charge_flip": "camera_dilemma: simple_art_vs_money -> complex_regional_access_vs_residual_extraction",
                "active_opposition_and_clock": "Thames Broadcast's commercial lawyers holding Paragraph 11 & Schedule Four; Thursday 3 PM redline deadline; 23 days on the 45-day clock.",
                "someone_behaves_badly": "Clive Henshaw snaps pointedly at Daniel for defending small-room exclusivity from a comfortable Brooklyn brownstone while working-class audiences in Yorkshire and Scotland get priced out.",
            },
            "core_problem": "IS: Clive Henshaw's artistic craft and regional-access argument genuinely challenge Daniel's purism, yet Thames Broadcast's legal fine print extracts perpetual streaming value for £1,500 flat. SHOULD: Separate genuine craft from commercial exploitation and force clean union terms before testing a single lens.",
            "pressure_and_dilemma": "Even if Priya forces fair perpetual residuals by Thursday, Daniel and Simone must still confront whether ANY lens inside bare timber changes how five actors breathe.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone keeps her own vote unpledged until both legal redlines and physical craft are tested in daylight.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Martha cites St. Mark's 91.1% Clause Four pressure while Priya enforces the Charter's open-ledger profit-sharing ethos against Schedule Four buyouts.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Tomorrow 11 AM peer auditions will also determine who holds the fifth actor vote on any South Bank broadcast.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Paragraph 11 clip-slicing and Schedule Four £1,500 flat buyout violate the trigger's hard invariants (zero cut-control, equal global residuals); redline sent back for Thursday 3 PM.",
                },
            ],
            "who_knows_what": {
                "npc_clive": {
                    "knows": [
                        "Julian, Priya Subramanian, and Daniel unanimously rejected Schedule Four's £1,500 buyout and Paragraph 11's 15-second clip license",
                        "He has until Thursday 3 PM to push Thames Broadcast's commercial lawyers toward honest perpetual residuals",
                    ],
                    "falsely_believes": [
                        "Thames Broadcast's managing director will yield quickly on residuals once he hears National Theatre wants the twin-bill filmed",
                    ],
                    "hides": [
                        "Quiet respect for Priya Subramanian calling out a predatory streaming clause he himself hated",
                    ],
                    "must_not_know": [
                        "That Thames Broadcast's managing director is already dining with Alistair Finch at the Garrick Club eyeing Duke of York's Hargrave as backup",
                    ],
                    "nested_tom": [
                        "Clive believes Daniel felt the sting of his Yorkshire ticket-price remark far more deeply than Daniel let show",
                    ],
                },
                "npc_priya": {
                    "knows": [
                        "Julian backed her Equity UK/US residual redline immediately without bowing to Martha's Broadway panic",
                        "Clive Henshaw appears genuinely estranged from Thames Broadcast's flat-fee lawyers",
                    ],
                    "falsely_believes": [
                        "All four current actors lean skeptical of cameras just like Daniel",
                    ],
                    "hides": [
                        "Sharp professional relief working with a director who cites Beat 190's 40% equal stage-management split without needing prompting",
                    ],
                    "must_not_know": [
                        "That tomorrow's incoming fifth co-lead Imogen Adeyemi will argue passionately FOR regional cinema broadcasts once residuals are fixed",
                    ],
                    "nested_tom": [
                        "Priya believes Martha Rosen will still try to compromise on residuals if St. Mark slips below 90.0%",
                    ],
                },
            },
            "cause_and_effect": "Clive pitches austere fixed-lens regional cinema capture while Priya exposes Paragraph 11 clip-slicing and Schedule Four's £1,500 residual buyout -> Because of that, Julian binds Clive to Priya's Equity residual redline referencing Beat 190's 40% equal pool -> Irreversible consequence: the £450K deal cannot advance until Thursday 3 PM clean ink, shifting immediate focus to Tuesday's open peer auditions on white spike tape.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clive",
                    "obvious_cliche_reaction": "Smirks like a corporate media shark defending studio rights and threatening to walk.",
                    "original_chosen_reaction": "Genuinely loses his patience at Daniel's Brooklyn exclusivity while candidly admitting Thames Broadcast slipped Schedule Four past Nordic Art-House.",
                    "new_light_reframe": "Turns Clive into a layered artistic counterweight whose regional-access conviction complicates the entire season.",
                    "voice_fingerprint_check": "Blunt, northern-inflected British documentary craftsman cadence ('Half of Yorkshire and Scotland cannot drop ninety quid on London trains').",
                },
                {
                    "character_id": "npc_priya",
                    "obvious_cliche_reaction": "Delivers a vague lecture about protecting artists' rights.",
                    "original_chosen_reaction": "Cuts cleanly across both men with exact clause citations: Paragraph 11 algorithmic 15-second vertical teasers and Schedule Four's £1,500 buyout including Claire.",
                    "new_light_reframe": "Establishes Priya as an indispensable institutional blade grounded in real 2027 streaming labor fights.",
                    "voice_fingerprint_check": "Crisp, forensic London union-counsel precision ('Save the cultural philosophy until everybody reads Paragraph Eleven').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Unexpected intellectual jolt realizing Clive Henshaw is NOT an easy commercial villain, his regional-access argument hits a real moral nerve.",
                    "whole_life_pressure": "Tomorrow's 11 AM peer auditions on Lyttelton's spruce require total hands-off restraint.",
                    "sensory_perceptions": {
                        "sight": "Red-ink margin brackets across Priya's open binder beside Clive's matte black acoustic baffle.",
                        "hearing": "Rain drumming steady against River Boardroom glass.",
                        "touch_and_kinesthetics": "Cool oak table edge under his steady forearms.",
                        "smell": "Rain-damp wool and fresh laser-printed legal paper.",
                        "taste": "Cold water.",
                    },
                    "triggered_memories": ["Beat 190 handing Claire and five actors equal £4,800 Edinburgh vouchers in daylight."],
                    "emotions": {
                        "surface_emotion": "steady_forensic_balance",
                        "hidden_underlying_emotion": "keen_fascination_with_clives_genuine_craft_challenge",
                    },
                    "needs": ["Hold Priya's residual wall firm until Thursday while letting the quartet choose Naomi's successor cleanly tomorrow"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_priya",
                    "entity_type": "human",
                    "unconscious_effects": "Focused lawyer's satisfaction catching Martha Rosen off-balance with Schedule Four's exact numbers.",
                    "whole_life_pressure": "Another Equity UK streaming arbitration brief due at her Bloomsbury desk by 7 PM.",
                    "sensory_perceptions": {
                        "sight": "Clive Henshaw actually looking chagrined over Schedule Four instead of stonewalling.",
                        "hearing": "Martha sighing sharply across the Manhattan speaker.",
                        "touch_and_kinesthetics": "Crisp plastic tabs beneath her thumb.",
                        "smell": "Strong office coffee and wet river air.",
                        "taste": "Dry ginger tea.",
                    },
                    "triggered_memories": ["Two West End ensembles last year who signed away perpetual digital residuals for £1,200 flat fees."],
                    "emotions": {
                        "surface_emotion": "razor_forensic_command",
                        "hidden_underlying_emotion": "guarded_respect_for_a_company_that_backs_union_ink_immediately",
                    },
                    "needs": ["Draft airtight perpetual global residual and zero-clip clauses for Clive to carry back tonight"],
                    "intentions": "Email the redline to Gareth Price, Greg Okafor, and Clive Henshaw before 6 PM.",
                    "internal_monologue": "First director in London who remembered stage management belongs in the residual pool without me reminding him. Let us see whether Thames Broadcast actually blinks by Thursday.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_imogen",
                    "entity_type": "human",
                    "unconscious_effects": "Restless, competitive calm pacing her Kilburn flat with Daniel's yellow audition pages marked in sharp blue ink.",
                    "whole_life_pressure": "Her sister in Manchester just texted asking if she is finally taking a proper London telly job or chasing bare timber again.",
                    "sensory_perceptions": {
                        "sight": "Three underlined beats on page sixty-four of The Glass Porch beside Winter Quarters Scene Two.",
                        "hearing": "North London rain hitting double-glazed windows.",
                        "touch_and_kinesthetics": "Worn ceramic mug warm between her palms.",
                        "smell": "Yorkshire tea and toast.",
                        "taste": "Strong tea with milk.",
                    },
                    "triggered_memories": ["Watching Simone and Naomi at Royal Lyceum in August from the upper circle and thinking she would never copy either woman's tempo."],
                    "emotions": {
                        "surface_emotion": "unsentimental_focused_fire",
                        "hidden_underlying_emotion": "quiet_hunger_to_test_herself_against_four_sovereign_peers",
                    },
                    "needs": ["Walk onto South Bank's white spike tape tomorrow at 11 AM completely on her own rhythmic feet"],
                    "intentions": "Break Rafael's ingrained porch cadence cleanly without asking permission.",
                    "internal_monologue": "Everyone auditioning tomorrow is going to walk in imitating Naomi Delgado's Chicago diagonal. Not me. Either they want a fifth voice on that spruce or they want a photocopy.",
                    "offscreen_activity": "Prepares her own razor-fast rhythmic breakdown of both plays ahead of Tuesday's 11 AM open peer auditions on the Lyttelton stage.",
                },
            ],
        },
        "screenplay_beat": {"script": script194},
        "player_handoff": {
            "active_dilemma": "Clive Henshaw has until Thursday 3 PM to fight his own financiers over Priya Subramanian's residual and zero-clip redlines; Tuesday morning brings the open peer auditions on Beat 1's white spike tape to fill Naomi Delgado's vacated fifth co-lead seat.",
            "prompt": "Advance eighteen hours and forty-five minutes to Tuesday morning, September 21, at 11:00 AM BST on the Lyttelton stage as Imogen Adeyemi steps onto Beat 1's white spike tape opposite Rafael, Hannah, Simone, and Callum.",
        },
    }

    # =========================================================================
    # BEAT 195: Tue Sep 21, 2027 - 10:00:00Z (+18h 45m from Beat 194; 11:00 AM BST)
    # National Theatre South Bank, Lyttelton Stage.
    # Open peer auditions for Naomi Delgado's vacated fifth co-lead seat.
    # Echoes Beat 66 (Naomi refusing to imitate Simone): IMOGEN ADEYEMI (33,
    # RSC / Manchester Royal Exchange veteran) steps onto Beat 1's white spike
    # tape on Ewan's Sitka spruce, refuses Naomi's Chicago tempo outright,
    # slices inside Rafael's porch breath and Hannah's probate turn, triggering
    # sharp territorial friction from Callum Reid! Julian stays quiet in Row Four.
    # =========================================================================
    p195 = (
        "Eighteen hours and forty-five minutes later on Tuesday morning, September 21, at 11:00 AM BST on "
        "the bright work-lit Sitka spruce of the Lyttelton stage, I sit silent in Row Four beside Daniel, "
        "Tessa Byrne, Harriet Benton, and Beat One-Twenty-Four's closed stitched notebook as Simone, "
        "Rafael, Hannah Doyle, Callum Reid, Claire, and Gareth Price run open Equity peer callbacks for "
        "Naomi Delgado's vacated fifth seat. After two polished West End actresses mimic Naomi's Chicago "
        "diagonal politely and leave the room flat, thirty-three-year-old Manchester and RSC veteran "
        "Imogen Adeyemi sets her steel tea flask down off Beat One's white spike tape, ignores Naomi's "
        "porch rhythm completely, cuts half a beat early straight across Rafael's shoulder, and pivots "
        "hard inside Hannah's probate line until Callum Reid snaps sharp from his sideways chair accusing "
        "her of trampling eight months of ensemble timing. Keeping my hands flat on the Row Four armrest "
        "without rescuing Callum or coaching Imogen, I answer only when Simone glances down toward the "
        "stalls: "
        '"My hands stay off the wood, Simone, and my stitched notebook stays shut on my knee. Ten months '
        "ago on Forty-Fourth Street, Naomi Delgado refused comp tickets and broke Rafael's rhythm on Beat "
        "Sixty-Six's white spike tape because she would not play anybody's copycat. Callum has every right "
        "to fight for the timing he built on bare boards, and Imogen has every right to refuse a wax "
        "replica. Keep the work-lights full, Claire; run page sixty-four back once more between Imogen, "
        'Rafael, and Callum with zero direction from Row Four and let the four of you judge what stays alive."'
    )
    script195 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON STAGE - MORNING",
        "",
        "11:00 AM BST. Full work-lights blaze over Ewan's Sitka spruce and white spike tape. IMOGEN ADEYEMI (33, dark utility jacket, steel tea flask set offstage) steps dead onto center tape opposite Rafael, Hannah, Callum, and Simone while Julian sits silent in Row Four beside Daniel, Tessa, Harriet, and Beat 124's closed notebook.",
        "",
        "IMOGEN",
        f"""Keep your coat on. Stay out of the hallway. You knew I would. {sc("M", "person_or_agent", "npc_imogen", 50, {"age": 33, "role": "repertory_actress_candidate", "location": "loc_lyttelton_stage", "emotional": "unsentimental_focused_fire -> sharp_sovereign_command"}, "Imogen Adeyemi took center white spike tape with a drier, faster Manchester rhythmic attack breaking Naomi's Chicago cadence")}""",
        "",
        "Imogen cuts half a beat ahead of Rafael's entrance step, pivoting crisp toward Callum's sideways chair before the echo clears. Callum drops his script onto his knee, bristling.",
        "",
        "CALLUM",
        f"""Hold up! Claire, pause the clock! Look, Imogen, you are razor-sharp, truly, yet you just sliced clean through a three-count seam five of us bled eight months in Chelsea and Edinburgh to lock down! You cannot stroll onto Scottish spruce and rewrite the entire house pulse on page one! {sc("M", "person_or_agent", "npc_callum", 25, {"emotional": "bristling_territorial_pride -> defensive_ensemble_friction"}, "Callum Reid snapped territorially when Imogen disrupted the quartet's ingrained Edinburgh rhythm")}""",
        "",
        "Imogen does not apologize or retreat an inch off the white spike tape, dry Manchester wit flashing clear.",
        "",
        "IMOGEN",
        "Bloody hell, Callum, did the audition notice ask for a wax replica of Naomi Delgado in a Chicago accent? I watched you lot from Edinburgh's upper circle in August and loved every second, which is why copying Naomi's diagonal would turn your play into karaoke by week two! If you want a fifth peer on this floor, fight me onstage, not on polite memory!",
        "",
        "Rafael lets out a startled, bright laugh, glancing down toward Julian in Row Four.",
        "",
        "RAFAEL",
        "Oh God, Simone, she just did Beat Sixty-Six straight to my face all over again! My knees actually woke up!",
        "",
        "SIMONE",
        "Callum is not wrong about the seam, and Imogen is dead right about karaoke. Julian, keeping quiet down there, or do you want to weigh in?",
        "",
        "JULIAN",
        "My hands stay off the wood, Simone, and my stitched notebook stays shut on my knee. Ten months ago on Forty-Fourth Street, Naomi Delgado refused comp tickets and broke Rafael's rhythm on Beat Sixty-Six's white spike tape because she would not play anybody's copycat. Callum has every right to fight for the timing he built on bare boards, and Imogen has every right to refuse a wax replica. Keep the work-lights full, Claire; run page sixty-four back once more between Imogen, Rafael, and Callum with zero direction from Row Four and let the four of you judge what stays alive.",
        "",
        "Hannah Doyle rises slowly off her wing chair, dry amusement warming her sharp blue eyes as she nods once to Imogen.",
        "",
        "HANNAH",
        "Run it again straight into my Winter Quarters cross, Imogen. Let us see whether Callum's sideways chair holds up against Manchester steel.",
        "",
        "CLAIRE",
        "Eleven-fourteen AM, zero director cues logged. Places on Scottish spruce; run it live.",
    ])

    beat195 = {
        "turn_metadata": {
            "beat_id": 195,
            "scene_title": "White Spike Tape, New Blade",
            "location_id": "loc_lyttelton_stage",
            "in_world_timestamp": "2027-09-21T10:00:00Z",
            "in_world_day_label": "Tuesday, Sep 21, 2027 | 11:00 AM BST",
        },
        "author_simulation": {
            "time_step_duration": "18 hours 45 minutes",
            "calendar_check": "Advances monotonically +18h 45m from Beat 194 (Mon Sep 20 15:15:00Z -> Tue Sep 21 10:00:00Z; Tuesday 11:00 AM BST).",
            "why_cut_here": "Introduces Imogen Adeyemi (33) via a live rhythmic collision on Beat 1's white spike tape echoing Beat 66 while staying wholly original, triggers honest territorial friction from Callum Reid, and proves Julian keeps his hands off the timber while the quartet tests real heat.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Imogen wants the quartet to hire a real fifth peer instead of a Naomi imitation; Callum wants to defend the hard-won Edinburgh seam from an outsider.",
                    "what_if_they_fail": "Hiring a polite imitator turns South Bank into museum theater opposite Alistair Finch's 87% Duke of York's run.",
                    "why_now": "Tuesday 11 AM open callbacks, 23 days before October 14 opening.",
                },
                "value_charge_flip": "audition_room: polite_stagnation -> electric_territorial_collision",
                "active_opposition_and_clock": "23 days to Oct 14 opening; Harriet Benton's marketing desk quietly eyeing a BBC TV star name if the quartet stalls.",
                "someone_behaves_badly": "Callum Reid stops the audition cold and snaps defensively at Imogen for disrupting eight months of Chelsea and Edinburgh ensemble timing.",
            },
            "core_problem": "IS: The quartet loved Naomi Delgado's blade so deeply they risk confusing her specific timing with the only valid play. SHOULD: Welcome real friction from a wholly different adult artist without director interference.",
            "pressure_and_dilemma": "Integrating a fierce new rhythm takes precious rehearsal days right before Oct 14 while Duke of York's billboards already blanket Waterloo.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone checks Julian purely peer-to-peer onstage; Julian honors hands-off floor discipline cleanly.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Open Equity UK audition minutes logged verbatim by Claire and Gareth Price.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Quartet peer-audition mandate live on white spike tape; Imogen challenges the ensemble to choose living friction over safe imitation.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Whoever wins the fifth seat will immediately inherit an equal vote on the £450K broadcast dilemma.",
                },
            ],
            "who_knows_what": {
                "npc_imogen": {
                    "knows": [
                        "Callum Reid bristles fiercely at losing Naomi Delgado's established seam, while Rafael, Hannah, and Simone lit up at the real friction",
                        "Julian kept his notebook shut in Row Four without stepping onto the spruce",
                    ],
                    "falsely_believes": [
                        "Callum's irritation means she may have talked herself out of the shortlist",
                    ],
                    "hides": [
                        "Quiet thrill realizing Julian's famous open-ledger room actually operates without director micromanagement",
                    ],
                    "must_not_know": [
                        "That Harriet Benton is about to float a BBC television name in the green room at 2:30 PM as commercial insurance against Alistair Finch",
                    ],
                    "nested_tom": [
                        "Imogen believes Hannah Doyle recognized immediately that a fresh Manchester tempo will sharpen Winter Quarters too",
                    ],
                },
                "npc_callum": {
                    "knows": [
                        "Imogen Adeyemi refuses to copy Naomi Delgado and stands her ground without blinking",
                    ],
                    "falsely_believes": [
                        "Ten days of reworking the seam with a brand-new rhythm might weaken their Oct 14 opening against Duke of York's",
                    ],
                    "hides": [
                        "Grudging admiration watching Imogen push straight back at him without a trace of audition sycophancy",
                    ],
                    "must_not_know": [
                        "That Imogen's faster attack is about to unlock his sharpest Act Two beat since Chelsea",
                    ],
                    "nested_tom": [
                        "Callum believes Rafael is already secretly voting yes on Imogen after laughing onstage",
                    ],
                },
            },
            "cause_and_effect": "Two polite imitators fall flat -> Because of that, Imogen Adeyemi breaks Rafael's and Callum's ingrained rhythm on Beat 1's white spike tape and refuses to apologize -> Irreversible consequence: the quartet experiences authentic living heat for the first time since Naomi left for Chicago, setting up the 2:30 PM green-room ratification fight against commercial star casting.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_callum",
                    "obvious_cliche_reaction": "Immediately beams and praises the newcomer as a genius.",
                    "original_chosen_reaction": "Stops the clock and snaps territorially over eight months of shared Chelsea and Edinburgh seam work.",
                    "new_light_reframe": "Proves ensemble solidarity has a real shadow side (defending old muscle memory) that requires a bold peer to crack open.",
                    "voice_fingerprint_check": "Sharp Glaswegian-London candor ('You cannot stroll onto Scottish spruce and rewrite the entire house pulse on page one').",
                },
                {
                    "character_id": "npc_imogen",
                    "obvious_cliche_reaction": "Apologizes meekly and asks how Naomi played the beat.",
                    "original_chosen_reaction": "Calls imitation karaoke straight to Callum's face and dares the quartet to fight her onstage instead of hiding behind memory.",
                    "new_light_reframe": "Instantly earns her place as a genuine equal to Simone, Hannah, Rafael, and Callum rather than a junior substitute.",
                    "voice_fingerprint_check": "Crisp, witty, unsentimental Manchester/RSC stage cadence ('did the audition notice ask for a wax replica of Naomi Delgado?').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Pure, unmistakable craft thrill watching Imogen Adeyemi wake up the entire floor without him lifting a finger.",
                    "whole_life_pressure": "Harriet Benton already murmured about a 2:30 PM marketing check-in before anyone signs a casting sheet.",
                    "sensory_perceptions": {
                        "sight": "Imogen's dark utility jacket square on Beat 1's white spike tape opposite Callum's sideways chair.",
                        "hearing": "Rafael's genuine burst of laughter echoing off Lyttelton's concrete side walls.",
                        "touch_and_kinesthetics": "Closed linen cover of Beat 124's notebook flat against his knee.",
                        "smell": "Resinous Sitka spruce and warm stage lamps.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 66 watching Naomi Delgado jolt Rafael awake on this exact white spike tape ten months ago."],
                    "emotions": {
                        "surface_emotion": "quiet_watchful_exhilaration",
                        "hidden_underlying_emotion": "deep_satisfaction_seeing_ensemble_friction_stay_real",
                    },
                    "needs": ["Protect the quartet's peer ratification at 2:30 PM if South Bank's commercial desk pushes a TV star name"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_imogen",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline settling into crisp steadiness as Hannah Doyle steps onto the boards to test her head-on.",
                    "whole_life_pressure": "Rent on her Kilburn flat comes due October 1; turning down a safe BBC guest arc for repertory means she needs this run to count.",
                    "sensory_perceptions": {
                        "sight": "Hannah Doyle's cool, appraising gaze sizing her up across raw timber.",
                        "hearing": "Claire calling eleven-fourteen AM with zero director mic noise.",
                        "touch_and_kinesthetics": "Solid Scottish spruce resonant under her scuffed leather boots.",
                        "smell": "Fresh wood dust and hot tungsten.",
                        "taste": "Crisp trace of Yorkshire tea from her flask.",
                    },
                    "triggered_memories": ["Standing under Royal Exchange's in-the-round lights in Manchester the night she realized politeness kills tragedy."],
                    "emotions": {
                        "surface_emotion": "sharp_sovereign_command",
                        "hidden_underlying_emotion": "fierce_hope_that_this_room_actually_means_what_it_prints",
                    },
                    "needs": ["Hold her rhythmic ground cleanly across Hannah's Winter Quarters cross"],
                    "intentions": "Meet Callum's chair turn at full speed on the second run so he feels the new seam click.",
                    "internal_monologue": "Julian did not move a muscle in Row Four and Hannah just stepped onto the spruce herself. Good. Now let us show Callum what happens when the door slams half a beat faster.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp competitive satisfaction reviewing Duke of York's latest morning box-office printout.",
                    "whole_life_pressure": "Preparing a Garrick Club lunch table for Thames Broadcast's managing director tomorrow.",
                    "sensory_perceptions": {
                        "sight": "87.4% October advance printed clean on Mayfair cream stock.",
                        "hearing": "Peter Halvorsen rehearsing Act Three downstairs with Nadia Patel calling timing notes.",
                        "touch_and_kinesthetics": "Smooth silver cufflink against crisp cotton.",
                        "smell": "Fresh paint and old West End velvet at Duke of York's.",
                        "taste": "Earl Grey neat.",
                    },
                    "triggered_memories": ["Beat 187 warning Julian in Edinburgh that losing Naomi Delgado would test his open-ledger republic."],
                    "emotions": {
                        "surface_emotion": "cool_strategic_poise",
                        "hidden_underlying_emotion": "quiet_amusement_planning_his_garrick_lunch_with_thames_broadcast",
                    },
                    "needs": ["Confirm whether National Theatre cracks and hires a TV name OR stalls over live-capture cameras"],
                    "intentions": "Walk Waterloo Bridge with Peter Halvorsen tomorrow afternoon after lighting focus.",
                    "internal_monologue": "Eighty-seven percent sold three weeks out, and my Garrick lunch guest happens to chair Thames Broadcast's streaming board. Let us see how National Theatre's bare-boards committee handles real commercial oxygen.",
                    "offscreen_activity": "Confirms Duke of York's October advance climbing toward 89% and locks a Garrick Club lunch with Thames Broadcast's managing director.",
                },
            ],
        },
        "screenplay_beat": {"script": script195},
        "player_handoff": {
            "active_dilemma": "Imogen Adeyemi electrified the second run alongside Hannah, Simone, Rafael, and even a grudgingly won-over Callum, yet Harriet Benton has called a 2:30 PM green-room huddle with South Bank's commercial marketing sheet in hand.",
            "prompt": "Advance three hours and thirty minutes to 2:30 PM BST in the Lyttelton Green Room to ratify Naomi Delgado's successor under a binding equal-cast compact and confront Imogen's surprising stance on the £450,000 broadcast dilemma.",
        },
    }

    # =========================================================================
    # BEAT 196: Tue Sep 21, 2027 - 13:30:00Z (+3h 30m from Beat 195; 2:30 PM BST)
    # National Theatre South Bank, Lyttelton Green Room.
    # PLANTS NEW TRIGGER #1: trg_five_seat_repertory_equal_cast_pact!
    # Harriet floats South Bank marketing's BBC prestige star backup to counter
    # Finch's 87% billboards; the quartet unanimously rejects star hierarchy
    # (Callum conceding Imogen woke his Act Two up) and ratifies Imogen Adeyemi!
    # Julian brings Imogen in on FULL EQUAL FIFTH CO-LEAD TERMS (matching Beat
    # 190's 40% equal pool + 10-day peer integration + EQUAL FIFTH VOTE & SINGLE
    # VETO on the £450K camera deal). PLOT SHOCK: Imogen reads Folder Two and
    # argues fiercely FOR £12 regional cinema broadcasts once Priya fixes residuals,
    # splitting the actors from inside!
    # =========================================================================
    p196 = (
        "Three hours and thirty minutes later at 2:30 PM BST inside the Lyttelton Green Room after Imogen "
        "Adeyemi's second run locked Hannah Doyle and even a grinning Callum Reid into a sharper, faster "
        "seam, Harriet Benton quietly lays South Bank marketing's fallback folder on the table: a "
        "recognizable BBC prestige-drama lead willing to step in for October to counter Alistair Finch's "
        "eighty-seven-percent Duke of York's billboards. When Simone, Rafael, Hannah, and Callum reject "
        "celebrity hierarchy unanimously under our South Bank transfer compact and ratify Imogen Adeyemi "
        "cleanly on open Equity UK minutes, we invite Imogen back into the room. Refusing any junior "
        "probation tier, I plant our Five-Seat South Bank Equal-Cast Compact straight into Gareth Price's "
        "ledger, handing Imogen full forty-percent profit-share parity, a ten-day director-free peer "
        "integration window through October third, AND an immediate equal fifth actor vote on our "
        "four-hundred-fifty-thousand-pound broadcast dilemma, only to watch the room freeze when Imogen "
        "skims Folder Two and backs regional cinema capture straight to Daniel's face! Answering both "
        "her candor and Harriet's marketing clock without flinching, I seal the compact in daylight: "
        '"Close the BBC star folder cleanly, Harriet; our quartet just ratified Imogen Adeyemi four to '
        "zero on Beat One's white spike tape. Stamp our Five-Seat South Bank Equal-Cast Compact into "
        "Equity UK and US minutes right now, Gareth: Imogen steps in as full equal fifth co-lead matching "
        "Naomi Delgado's forty-percent equal pool parity with zero probation tier; I stay strictly off "
        "Ewan's Sitka spruce across a ten-day peer integration clock through October third so the five of "
        "you forge an original seam; AND Imogen holds an immediate equal fifth actor vote and single-veto "
        "right on the four-hundred-fifty-thousand-pound live-capture offer. Welcome to open ledgers, "
        'Daniel: let our brand-new fifth lead read Folder Two right here in broad daylight."'
    )
    script196 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON GREEN ROOM - AFTERNOON",
        "",
        "2:30 PM BST. Rain silvers South Bank concrete beyond tall windows. Harriet Benton slides a slim commercial marketing sheet aside as Simone, Rafael, Hannah, Callum, Daniel, Tessa, Claire, Gareth, and Julian invite Imogen Adeyemi back across the oak table.",
        "",
        "HARRIET",
        "Fair disclosure for Equity minutes: National Theatre's marketing desk offered a famous BBC drama lead for October to answer Alistair Finch's Duke of York's billboards. Your quartet just vetoed star-casting four to zero, Callum included, and ratified Imogen Adeyemi.",
        "",
        "CALLUM",
        f"""Do not sound so shocked, Harriet; she tore my Act Two comfort zone in half on take two and gave me back the best timing I have felt since Sloane Square. Welcome to Scottish spruce, Imogen. {sc("M", "person_or_agent", "npc_callum", 50, {"emotional": "defensive_ensemble_friction -> galvanized_unsentimental_peer_respect"}, "Callum Reid enthusiastically ratified Imogen Adeyemi after take two unlocked a sharper Act Two seam")}""",
        "",
        "JULIAN",
        f"""Close the BBC star folder cleanly, Harriet; our quartet just ratified Imogen Adeyemi four to zero on Beat One's white spike tape. Stamp our Five-Seat South Bank Equal-Cast Compact into Equity UK and US minutes right now, Gareth: Imogen steps in as full equal fifth co-lead matching Naomi Delgado's forty-percent equal pool parity with zero probation tier; I stay strictly off Ewan's Sitka spruce across a ten-day peer integration clock through October third so the five of you forge an original seam; AND Imogen holds an immediate equal fifth actor vote and single-veto right on the four-hundred-fifty-thousand-pound live-capture offer. Welcome to open ledgers, Daniel: let our brand-new fifth lead read Folder Two right here in broad daylight. {sc("N", "rule_or_effect", "trg_five_seat_repertory_equal_cast_pact", 100, {"name": "The Five-Seat South Bank Rotating Repertory & Peer-Ratification Compact", "activation_status": "active", "condition": "Ratifies Imogen Adeyemi as full equal fifth co-lead matching Beat 190's 40% equal profit-share parity with zero probation tier; enforces a 10-day director-free peer integration window (Sep 23 - Oct 3) on Ewan's Sitka spruce; and grants Imogen an immediate equal fifth actor vote and single-veto right on trg_live_capture_broadcast_rights_dilemma.", "exceptions": ["Certified Equity UK medical substitution", "Joint transatlantic emergency bridge if St. Mark dips below 90.5%"], "hard_invariants": ["Forbids treating Naomi's successor as a junior understudy, revoking her equal broadcast residual vote, or overriding peer casting with a celebrity TV name"], "intensity_driver": "ten_day_peer_integration_clock_and_new_fifth_vote_splitting_broadcast_consensus", "cooldown_or_timer_hours": 240.0}, "Planted trg_five_seat_repertory_equal_cast_pact ratifying Imogen Adeyemi on full equal terms with an immediate equal vote on the £450K camera offer", trigger_id="trg_five_seat_repertory_equal_cast_pact", targets=["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"])}""",
        "",
        "Imogen signs Gareth's red-stamped sheet cleanly, then flips open Folder Two's broadcast summary, her dark eyes sharpening straight toward Daniel.",
        "",
        "IMOGEN",
        f"""Equal profit-share, zero probation, ten days hands-off: signed in ink, Gareth! Now hold on one second, read me straight on Folder Two before I unpack my flask: Clive Henshaw is offering four hundred cinemas across Manchester, Leeds, Glasgow, and Belfast at twelve pounds a ticket, and some of you want to turn it down to keep the room pure?! My mum worked forty years as a Manchester hospital cleaner and has never set foot in SW1! If Priya Subramanian fixes the perpetual residuals and kills the fifteen-second phone ads, I am voting a loud, proud YES! {sc("M", "person_or_agent", "npc_imogen", 75, {"role": "fifth_equal_coop_lead", "social_relational": "ratified_unanimously_as_fifth_equal_coop_lead_replacing_naomi_delgado", "emotional": "sharp_sovereign_command -> fierce_working_class_conviction_for_cinema_access", "knowledge_gained": "Learned about Clive Henshaw's £450K global live-capture bid and claimed her equal fifth actor vote immediately"}, "Imogen Adeyemi signed equal fifth co-lead terms and broke the ensemble's anti-camera consensus by championing £12 regional cinema access")}""",
        "",
        "Dead quiet drops across the green room. Daniel blinks once slowly; Simone sets her water glass down with sudden, razor-clear gravity.",
        "",
        "SIMONE",
        "Well, Daniel. You wanted an honest fifth peer instead of an echo chamber. You just hired one.",
        "",
        "GARETH",
        "Five-Seat Equal-Cast Compact stamped at two-thirty-eight PM! Ten-day peer integration clock runs through October third, and Imogen Adeyemi is officially on the unanimous broadcast roll call.",
    ])

    beat196 = {
        "turn_metadata": {
            "beat_id": 196,
            "scene_title": "The Fifth Seat on Equal Terms",
            "location_id": "loc_nt_green_room",
            "in_world_timestamp": "2027-09-21T13:30:00Z",
            "in_world_day_label": "Tuesday, Sep 21, 2027 | 2:30 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 30 minutes",
            "calendar_check": "Advances monotonically +3h 30m from Beat 195 (Tue Sep 21 10:00:00Z -> Tue Sep 21 13:30:00Z; Tuesday 2:30 PM BST).",
            "why_cut_here": "Plants New Trigger #1 (trg_five_seat_repertory_equal_cast_pact) shutting down South Bank's BBC celebrity star fallback and ratifying Imogen Adeyemi on full equal terms, then immediately collides it with trg_live_capture_broadcast_rights_dilemma as Imogen champions £12 regional cinema access for working-class families outside London.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and the quartet want Imogen ratified on true equal terms without commercial star override; Imogen wants the company to face the class reality of £90 London theater tickets.",
                    "what_if_they_fail": "Treating Imogen as a junior standby breaks the Co-Op's founding parity; ignoring her cinema argument splits the ensemble from within.",
                    "why_now": "Tuesday 2:30 PM casting lock; 10-day peer integration window must launch immediately ahead of October 14.",
                },
                "value_charge_flip": "ensemble_alignment: united_against_cameras -> ideologically_divided_on_class_and_access",
                "active_opposition_and_clock": "10-day peer integration clock (through Oct 3); 22 days left on £450K broadcast clock; Alistair Finch's 87% Duke of York's run.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Giving Naomi's successor immediate equal power worked so cleanly that she instantly broke the comfortable anti-camera consensus from a genuine working-class perspective. SHOULD: Honor her equal vote and test Clive Henshaw's craft and Priya's residuals honestly.",
            "pressure_and_dilemma": "Daniel can no longer frame the £450,000 camera fight as artists versus greedy producers, one of his own five equal leads now fights passionately for regional cinema access.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone registers Imogen's Manchester argument with unmistakable personal gravity, setting up private honest reckoning off the clock.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Beat 190's 40% equal touring/broadcast profit-share principle extends cleanly to Imogen Adeyemi with zero probation tier.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Hard invariant honored cleanly: quartet rejected Harriet's BBC star fallback 4-0 and ratified Imogen Adeyemi in open Equity minutes.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Collides directly with newly planted trg_five_seat_repertory_equal_cast_pact: Imogen immediately uses her new equal vote to back £12 regional cinema access contingent on Priya's residuals.",
                },
            ],
            "who_knows_what": {
                "npc_imogen": {
                    "knows": [
                        "She is officially full equal fifth co-lead with 40% equal pool parity, zero probation, a 10-day director-free peer rehearsal window, and an equal single-veto vote on the £450K deal",
                        "Daniel and Simone looked genuinely shaken when she brought up her mother in Manchester and £12 regional cinema tickets",
                    ],
                    "falsely_believes": [
                        "Daniel's resistance to cameras is purely Metropolitan London elitism rather than a deep scar from Beat 3's covert rehearsal audio and live silence craft",
                    ],
                    "hides": [
                        "Fierce pride texting her sister in Manchester in ten minutes that she just landed full equal National Theatre billing without bowing once",
                    ],
                    "must_not_know": [
                        "That Alistair Finch is about to drop a hint tomorrow on Waterloo Bridge about taking Thames Broadcast's cinema slot for Duke of York's",
                    ],
                    "nested_tom": [
                        "Imogen believes Simone respects her argument far more deeply than Daniel is ready to admit today",
                    ],
                },
            },
            "cause_and_effect": "The quartet vetoes Harriet's BBC celebrity fallback and ratifies Imogen Adeyemi -> Because of that, Julian plants trg_five_seat_repertory_equal_cast_pact giving Imogen immediate full parity and an equal broadcast vote -> Irreversible consequence: Imogen instantly breaks the room's anti-camera consensus over £12 Manchester cinema access, raising the ideological stakes before Thursday's Clive Henshaw redline deadline.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_imogen",
                    "obvious_cliche_reaction": "Agrees politely with the veteran leads to avoid rocking the boat on her first day.",
                    "original_chosen_reaction": "Uses her brand-new equal seat within sixty seconds to defend £12 regional cinema access for working-class families in Manchester, Leeds, and Glasgow.",
                    "new_light_reframe": "Reframes the live-capture debate from simple 'commercial sellout vs. pure art' into a genuine HBO moral collision between ephemeral live craft and democratic access.",
                    "voice_fingerprint_check": "Direct, warm, razor-sharp Manchester moral grit ('My mum worked forty years as a Manchester hospital cleaner and has never set foot in SW1!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Startled, deeply alive respect watching his own equal-seat compact immediately create a real, unscripted moral collision.",
                    "whole_life_pressure": "Ten-day peer integration starts Thursday; tomorrow afternoon he needs a quiet walk with Hannah and Daniel before Clive returns.",
                    "sensory_perceptions": {
                        "sight": "Gareth's red union stamp drying beside Imogen's bold black signature.",
                        "hearing": "The sudden dead hush across the green room after Imogen's Manchester line.",
                        "touch_and_kinesthetics": "Warm ceramic mug cooling against his fingers.",
                        "smell": "Rain-damp river air and black tea.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Beat 190 sealing equal ownership in Edinburgh, realizing equal ownership means people disagree with you in daylight."],
                    "emotions": {
                        "surface_emotion": "dry_galvanized_respect",
                        "hidden_underlying_emotion": "fierce_gratitude_that_the_ensemble_never_stays_complacent",
                    },
                    "needs": ["Keep both Daniel and Imogen fighting honestly inside open craft rather than retreating into camps"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp inner jolt recognizing the undeniable truth inside Imogen's £12 regional-ticket challenge.",
                    "whole_life_pressure": "Needs to call her mother tonight and tell her about South Bank's Sitka spruce and their new fifth lead.",
                    "sensory_perceptions": {
                        "sight": "Daniel blinking slowly behind his glasses with zero snappy rebuttal ready.",
                        "hearing": "Gareth stamping the five-seat compact clean.",
                        "touch_and_kinesthetics": "Cool glass tumbler resting flat under her palm.",
                        "smell": "Fresh tea and damp South Bank concrete.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 7 telling Daniel she turned down a streaming deal that would have bought her mother a house in Vermont."],
                    "emotions": {
                        "surface_emotion": "razor_clear_gravity",
                        "hidden_underlying_emotion": "deep_unsettled_reexamination_of_her_own_assumptions_about_cameras",
                    },
                    "needs": ["Think honestly about live intimacy versus regional access before Thursday's Clive Henshaw redline meeting"],
                    "intentions": "Welcome Imogen warmly onto the floor tomorrow morning and walk home through Borough with Julian tonight.",
                    "internal_monologue": "Twelve quid in Manchester versus an unrecorded room in SW1. We hired a blade sharp enough to cut right through our favorite speeches, and thank God we did.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Dry, pleased focus watching Nadia Patel run Act Three blocking adjustments at Duke of York's.",
                    "whole_life_pressure": "Alistair Finch just asked him to walk across Waterloo Bridge tomorrow afternoon after lighting focus for 'river air.'",
                    "sensory_perceptions": {
                        "sight": "Nadia Patel's worn linen jacket and sharp hand cues on Covent Garden timber.",
                        "hearing": "West End riggers focusing overhead warm washes.",
                        "touch_and_kinesthetics": "Unclicked Beat 45 silver pen tucked safely in his breast pocket.",
                        "smell": "Warm tungsten dust and coffee.",
                        "taste": "Black espresso.",
                    },
                    "triggered_memories": ["Beat 180 watching Julian sit quiet in Row Four while twenty-five fellows dissected a broken seam."],
                    "emotions": {
                        "surface_emotion": "steady_craft_absorption",
                        "hidden_underlying_emotion": "mild_suspicion_about_why_alistair_suddenly_wants_a_south_bank_stroll",
                    },
                    "needs": ["Keep Duke of York's Act Three razor-sharp without letting Alistair's commercial games poison his cast"],
                    "intentions": "Finish lighting focus by 4:30 PM tomorrow and walk Waterloo Bridge with Alistair.",
                    "internal_monologue": "Nadia Patel earned every pound of her Associate Director chair. Still, whenever Alistair Finch suggests a casual afternoon walk near Waterloo Bridge, he is already eyeing somebody else's chessboard.",
                    "offscreen_activity": "Runs Act Three lighting focus at Duke of York's alongside newly hired Associate Director Nadia Patel before tomorrow's Waterloo Bridge walk with Alistair Finch.",
                },
            ],
        },
        "screenplay_beat": {"script": script196},
        "player_handoff": {
            "active_dilemma": "Imogen Adeyemi is ratified on full equal terms under trg_five_seat_repertory_equal_cast_pact and immediately fractured the company's anti-camera consensus over £12 regional cinema access; tomorrow afternoon brings an unexpected daylight encounter across Waterloo Bridge.",
            "prompt": "Advance twenty-six hours and thirty minutes to Wednesday afternoon, September 22, at 5:00 PM BST on the South Bank riverwalk below Waterloo Bridge as Alistair Finch and Peter Halvorsen step directly into Julian, Hannah, and Daniel's path.",
        },
    }

    return [(p193, beat193), (p194, beat194), (p195, beat195), (p196, beat196)]


def build_chunk_15_part_b() -> list[tuple[str, dict[str, Any]]]:
    """Beats 197-200: Across Waterloo Bridge, The Blind-Lens Protocol, Ninety Point Two and a Chicago Call, Borough Rain and Two Keys (Adult Intimacy #1)."""

    # =========================================================================
    # BEAT 197: Wed Sep 22, 2027 - 16:00:00Z (+26h 30m from Beat 196; 5:00 PM BST)
    # South Bank Riverwalk Espresso Kiosk below Waterloo Bridge.
    # Julian, Hannah Doyle, and Daniel cross paths in crisp autumn daylight with
    # Alistair Finch and Peter Halvorsen walking south after Duke of York's lighting
    # focus. Halvorsen shares dryly that Nadia Patel (Beat 180) is now his paid
    # Associate Director; Finch confirms Duke of York's just hit 89% advance and
    # drops a surgical provocation: Thames Broadcast's managing director sits at
    # his Garrick table, ready to put Hargrave in 400 cinemas worldwide if Daniel
    # vetoes South Bank's £450K camera offer!
    # =========================================================================
    p197 = (
        "Twenty-six hours and thirty minutes later on Wednesday afternoon, September 22, at 5:00 PM BST "
        "beside the open espresso kiosk under Waterloo Bridge along the South Bank riverwalk, walking ten "
        "minutes off the Lyttelton terrace with Hannah Doyle and Daniel to clear their heads ahead of "
        "tomorrow's three o'clock meeting with Clive Henshaw, I look up to see Alistair Finch and Peter "
        "Halvorsen stepping off the stone river steps after Covent Garden lighting focus. When Peter "
        "mentions warmly that twenty-five-year-old Nadia Patel from our June fifteenth workshop now holds "
        "his paid Associate Director desk at Duke of York's, Alistair smoothly congratulates us on "
        "hiring Imogen Adeyemi instead of chasing television glamour, notes that Duke of York's just "
        "crossed eighty-nine percent October advance, and casually drops a razor-sharp provocation: "
        "Thames Broadcast's managing director sits on Alistair's Garrick Club dining list, waiting to "
        "put Hargrave into four hundred cinemas worldwide the morning Daniel vetoes cameras on bare "
        "spruce. Catching Daniel's glare before it boils over in public, I answer both men levelly across "
        "our paper cups: "
        '"Congratulations on putting Nadia Patel on full Associate Director pay, Peter; Martin Hargrave '
        "would have bought you both a pint for that. As for your Garrick Club dinner list, Alistair, "
        "thank you for telling us in broad daylight instead of leaking a blind item to Fleet Street: "
        "eighty-nine percent advance is real gravity, and nobody here underestimates it. Still, ask your "
        "Garrick friend one plain question over port tonight: does Thames Broadcast plan to pay Peter's "
        "actors and stage manager perpetual global residuals, or are they trying to hand Duke of York's "
        "the exact fifteen-hundred-pound flat buyout our Equity counsel tore up Monday afternoon? See "
        'you both on October fourteenth."'
    )
    script197 = "\n".join([
        "EXT. SOUTH BANK RIVERWALK - WATERLOO BRIDGE KIOSK - LATE AFTERNOON",
        "",
        "5:00 PM BST. Pale autumn sun strikes grey Thames ripples beneath Waterloo Bridge arches. Julian, Hannah Doyle, and Daniel stand with paper espresso cups as Alistair Finch and Peter Halvorsen step cleanly off the stone stairs.",
        "",
        "HALVORSEN",
        f"""Small river, Julian and Hannah. Just finished Act Three warm focus at Duke of York's; thought you would appreciate hearing Nadia Patel just signed as my paid Associate Director off your June fifteenth workshop. Wait until you see what she did to my second curtain. {sc("M", "person_or_agent", "npc_halvorsen", 25, {"location": "loc_waterloo_bridge_walk", "emotional": "candid_equal_craftsman_peace -> sharp_sporting_pride", "knowledge_gained": "Confirmed Nadia Patel from Beat 180 is now his paid Associate Director at Duke of York's"}, "Peter Halvorsen updated Julian and Hannah on hiring Nadia Patel as Associate Director at Duke of York's")}""",
        "",
        "Alistair Finch lifts his wool scarf neat against the Thames breeze, offering Daniel one razor-polite Mayfair nod.",
        "",
        "ALISTAIR",
        f"""And genuine compliments on ratifying Imogen Adeyemi instead of panicking into a television name, Julian; I watched her at Manchester Royal Exchange twice. Still, fair daylight notice across the bridge: Duke of York's just crossed eighty-nine percent October advance. Also, I dined at the Garrick today beside Thames Broadcast's managing director. Should Daniel's famous purism veto your four-hundred-fifty-thousand-pound cinema slot, Peter's Hargrave would look rather magnificent across four hundred global screens. {sc("M", "person_or_agent", "npc_alistair", 50, {"location": "loc_waterloo_bridge_walk", "emotional": "cool_grudging_respect_with_undimmed_ambition -> razor_surgical_competitive_pressure", "knowledge_gained": "Informed Julian, Hannah, and Daniel directly that Duke of York's reached 89% advance and Thames Broadcast's MD is eyeing Hargrave"}, "Alistair Finch revealed Duke of York's 89% advance and his Garrick Club link to Thames Broadcast's managing director")}""",
        "",
        "Daniel steps half an inch forward, snapping his paper cup lid shut hard.",
        "",
        "DANIEL",
        "You really cannot walk past a theater without trying to buy the projection booth out from under somebody, can you, Alistair? Tell your Garrick friend my silence is not for sale on a tray!",
        "",
        "Peter Halvorsen glances sideways at Alistair with sudden, unmistakable cool alertness, resting two fingers lightly near his unclicked silver pen pocket.",
        "",
        "HALVORSEN",
        "Hold on, Alistair: first I am hearing of any Garrick cinema lunch. My directing contract at Duke of York's says zero broadcast lenses inside my rehearsal room without my ink.",
        "",
        "JULIAN",
        "Congratulations on putting Nadia Patel on full Associate Director pay, Peter; Martin Hargrave would have bought you both a pint for that. As for your Garrick Club dinner list, Alistair, thank you for telling us in broad daylight instead of leaking a blind item to Fleet Street: eighty-nine percent advance is real gravity, and nobody here underestimates it. Still, ask your Garrick friend one plain question over port tonight: does Thames Broadcast plan to pay Peter's actors and stage manager perpetual global residuals, or are they trying to hand Duke of York's the exact fifteen-hundred-pound flat buyout our Equity counsel tore up Monday afternoon? See you both on October fourteenth.",
        "",
        "HANNAH",
        "Look at Peter's face, Alistair: you forgot to brief your own director before flexing across Waterloo Bridge. Enjoy your evening walk, gentlemen.",
        "",
        "Alistair inclines his head one icy inch, wholly unruffled, turning back toward Covent Garden beside a noticeably silent Peter Halvorsen.",
    ])

    beat197 = {
        "turn_metadata": {
            "beat_id": 197,
            "scene_title": "Across Waterloo Bridge",
            "location_id": "loc_waterloo_bridge_walk",
            "in_world_timestamp": "2027-09-22T16:00:00Z",
            "in_world_day_label": "Wednesday, Sep 22, 2027 | 5:00 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "26 hours 30 minutes",
            "calendar_check": "Advances monotonically +26h 30m from Beat 196 (Tue Sep 21 13:30:00Z -> Wed Sep 22 16:00:00Z; Wednesday 5:00 PM BST).",
            "why_cut_here": "Pays off Beat 180 via Nadia Patel becoming Halvorsen's paid Associate Director, escalates competitive pressure (Duke of York's at 89% + Finch's Garrick link to Thames Broadcast's MD), AND plants a lethal hairline crack between Alistair Finch and Peter Halvorsen over unauthorized broadcast talks that will detonate in Beat 208!",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Finch wants to rattle Daniel and force either a rushed bad broadcast deal or a South Bank walkaway leaving Thames Broadcast open for Duke of York's; Julian wants to expose Finch's residual blind spot right in front of Halvorsen.",
                    "what_if_they_fail": "Daniel explodes blindly and hands Finch commercial control of the entire autumn broadcast narrative.",
                    "why_now": "19 hours before Clive Henshaw returns Thursday at 3 PM with Thames Broadcast's redline answer.",
                },
                "value_charge_flip": "external_threat: abstract_thames_rivalry -> live_broadcast_poaching_and_finch_halvorsen_fault_line",
                "active_opposition_and_clock": "Duke of York's at 89% advance; Thames Broadcast's MD dining with Finch at the Garrick; 21 days left on 45-day broadcast clock.",
                "someone_behaves_badly": "Daniel snaps bitterly at Alistair Finch on the public riverwalk, while Alistair casually blindsides his own director Peter Halvorsen over unauthorized cinema talks.",
            },
            "core_problem": "IS: Alistair Finch just weaponized Thames Broadcast's Garrick ties to squeeze South Bank while concealing those talks from Peter Halvorsen. SHOULD: Keep cool, name the £1,500 buyout aloud in front of Halvorsen, and walk into Thursday's redline meeting with clear eyes.",
            "pressure_and_dilemma": "Saying NO to Thames Broadcast no longer leaves the field empty, it potentially hands Alistair Finch 400 global cinemas AND crushes Martha's St. Mark cushion.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone is running early vocal warmups with Imogen back at South Bank; Julian shares the full riverwalk encounter cleanly tonight.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Julian invokes Equity's perpetual residual wall directly against Finch's commercial buyout model.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Duke of York's climbs to 89% advance directly across Waterloo Bridge while Finch praises Imogen Adeyemi's hiring without losing a shred of commercial edge.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Finch's Garrick link proves Thames Broadcast has a commercial fallback across the river if the Co-Op refuses or stalls.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "10-day director-free peer integration window begins formally tomorrow morning on Ewan's Sitka spruce.",
                },
            ],
            "who_knows_what": {
                "npc_halvorsen": {
                    "knows": [
                        "Alistair Finch dined with Thames Broadcast's managing director at the Garrick Club discussing filming Duke of York's Hargrave without consulting Halvorsen first",
                        "Equity UK already rejected Thames Broadcast's £1,500 flat residual buyout Monday",
                    ],
                    "falsely_believes": [
                        "Alistair Finch will back down quickly once Halvorsen cites his directing contract back in Covent Garden",
                    ],
                    "hides": [
                        "Sharp cold anger realizing Alistair is still cutting backstage commercial deals over his head",
                    ],
                    "must_not_know": [
                        "That Alistair is already exploring a separate US streaming platform willing to bypass Equity residuals entirely for October 14",
                    ],
                    "nested_tom": [
                        "Halvorsen believes Julian dropped that £1,500 residual question deliberately so Halvorsen would hear it before signing anything",
                    ],
                },
            },
            "cause_and_effect": "Alistair Finch flexes Duke of York's 89% advance and his Garrick lunch with Thames Broadcast's MD on the riverwalk -> Because of that, Julian names the £1,500 flat residual buyout straight in front of Peter Halvorsen -> Irreversible consequence: Halvorsen catches Alistair negotiating camera rights behind his back, planting the exact institutional fracture that erupts at the Act I climax.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Sneers villainously and vows to crush Julian's pathetic theater.",
                    "original_chosen_reaction": "Compliments Imogen Adeyemi's Manchester Royal Exchange craft sincerely before slipping in his Garrick Club leverage with effortless Mayfair poise.",
                    "new_light_reframe": "Keeps Alistair dangerous, classy, and realistic, while revealing his real blind spot: assuming directors like Halvorsen will accept commercial broadcast deals quietly.",
                    "voice_fingerprint_check": "Immaculate Mayfair dry precision ('Peter's Hargrave would look rather magnificent across four hundred global screens').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp chess-player clarity spotting the instant cool tension across Peter Halvorsen's shoulders when Alistair mentioned the Garrick.",
                    "whole_life_pressure": "Tomorrow morning starts Day One of Imogen's 10-day peer integration AND 3 PM brings Clive's redline return.",
                    "sensory_perceptions": {
                        "sight": "Peter Halvorsen's fingers resting still near his breast pocket as Alistair turns back toward Covent Garden.",
                        "hearing": "Thames riverboat horns echoing under Waterloo Bridge concrete.",
                        "touch_and_kinesthetics": "Warm cardboard sleeve of his finished espresso cup.",
                        "smell": "River damp, roasted coffee, and crisp autumn wind.",
                        "taste": "Dark roast finish.",
                    },
                    "triggered_memories": ["Beat 180 watching Halvorsen defy Alistair's 7:30 AM NDA memo to protect his six apprentices."],
                    "emotions": {
                        "surface_emotion": "cool_level_poise",
                        "hidden_underlying_emotion": "keen_strategic_awareness_that_alistair_just_overplayed_his_hand_with_halvorsen",
                    },
                    "needs": ["Design a strict physical and contractual test tomorrow at 3 PM so nobody votes blind on Clive's cameras"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Dry theatrical amusement watching Peter Halvorsen's polite mask cool two degrees in real time.",
                    "whole_life_pressure": "Running two hours of Winter Quarters probate cross with Imogen first thing Thursday morning.",
                    "sensory_perceptions": {
                        "sight": "Daniel still scowling at Alistair's disappearing cashmere coat up the bridge stairs.",
                        "hearing": "Evening commuters crossing Waterloo Bridge overhead.",
                        "touch_and_kinesthetics": "Chilled river wind brushing her wool trench collar.",
                        "smell": "Thames air and espresso.",
                        "taste": "Clean roast.",
                    },
                    "triggered_memories": ["Beat 186 laughing with Halvorsen on Lothian Road about Nadia Patel shredding his Act Three."],
                    "emotions": {
                        "surface_emotion": "sharp_amused_vigilance",
                        "hidden_underlying_emotion": "genuine_sympathy_for_halvorsen_being_paired_with_finch",
                    },
                    "needs": ["Keep Daniel from letting Finch's provocation cloud tomorrow's 3 PM negotiations with Clive and Priya"],
                    "intentions": "Walk Daniel back to South Bank and make sure he hears Clive's revised offer with a cool head.",
                    "internal_monologue": "Alistair really cannot help himself, bragging about a Garrick lunch right beside the director he forgot to tell. That crack across Waterloo Bridge is going to widen fast.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Tight, restless Manhattan anxiety refreshing St. Mark's Wednesday evening box-office screen.",
                    "whole_life_pressure": "Week 38 midweek advance just slid from 91.1% down to 90.4% after a torrential New York afternoon.",
                    "sensory_perceptions": {
                        "sight": "90.4% glowing stark black on St. Mark's mezzanine ticketing ledger.",
                        "hearing": "Forty-Fourth Street rain drumming outside the brass doors.",
                        "touch_and_kinesthetics": "Fountain pen tapping crisp against her yellow legal pad.",
                        "smell": "Wet pavement and stale lobby coffee.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Beat 130 watching Clause Four freeze her fees in April when St. Mark slipped under ninety."],
                    "emotions": {
                        "surface_emotion": "braced_fiduciary_alarm",
                        "hidden_underlying_emotion": "fierce_fear_of_entering_october_without_the_450k_endowment",
                    },
                    "needs": ["Press the London room hard at tomorrow's 3 PM BST / 10 AM EDT link to keep the £450K bid alive"],
                    "intentions": "Call Greg Okafor at 9 AM EDT tomorrow to verify exact midweek tickets before joining London's boardroom.",
                    "internal_monologue": "Ninety-point-four percent on a Wednesday afternoon, and Daniel is probably picking a fight with Alistair Finch on a bridge. Thank God Clive Henshaw is bringing revised ink tomorrow.",
                    "offscreen_activity": "Audits St. Mark's Wednesday box-office sheet showing Week 38 midweek advance slipping to 90.4% ahead of Thursday's transatlantic broadcast meeting.",
                },
            ],
        },
        "screenplay_beat": {"script": script197},
        "player_handoff": {
            "active_dilemma": "Alistair Finch put South Bank on notice that Thames Broadcast's MD is eyeing Duke of York's (89% advance) if Daniel vetoes, while back in New York St. Mark has slipped to 90.4%; Clive Henshaw and Priya Subramanian return Thursday at 3 PM with Thames Broadcast's counter-offer.",
            "prompt": "Advance twenty-two hours to Thursday afternoon, September 23, at 3:00 PM BST inside National Theatre's River Boardroom to hear Thames Broadcast's counter-offer and plant a strict live Blind-Lens Acoustic Test Protocol.",
        },
    }

    # =========================================================================
    # BEAT 198: Thu Sep 23, 2027 - 14:00:00Z (+22h 00m from Beat 197; 3:00 PM BST / 10:00 AM EDT)
    # National Theatre South Bank, River Boardroom.
    # PLANTS NEW TRIGGER #2: trg_blind_lens_acoustic_test_protocol!
    # 20 days left on the 45-day broadcast clock. Martha reports St. Mark slipped
    # to 90.4% midweek; Priya announces Thames Broadcast dropped the £1,500 flat
    # buyout to negotiate perpetual Equity UK/US residuals ONLY IF the company
    # proves live capture works AND accepts a strict 90-second festival trailer
    # window instead of zero clips. Simone invokes Beat 12 (Vermont pilot) AND
    # Beat 90 (Entry 02-B: "Hold your blink across that comma") asking if a 50mm
    # lens turns an actor's natural blink into a directorial cue! Julian plants
    # trg_blind_lens_acoustic_test_protocol: ONE unedited 25-minute technical
    # test next Tuesday Sept 28 (<=18 dB, zero cranes, zero stalls blocked, zero
    # retakes, zero tally-light deception), any actor breath slip or lens glance
    # or cut-control intrusion terminates £450K irreversibly!
    # =========================================================================
    p198 = (
        "Twenty-two hours later on Thursday afternoon, September 23, at 3:00 PM BST inside National "
        "Theatre's River Boardroom with twenty days remaining on our broadcast clock, I sit beside "
        "Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Tessa Byrne, Harriet "
        "Benton, Gareth Price, Priya Subramanian, and Clive Henshaw while Martha Rosen and Greg Okafor "
        "join live from St. Mark where midweek Broadway advance just edged down to ninety-point-four "
        "percent. Listening closely as Priya reports that Thames Broadcast blinked halfway, agreeing to "
        "scrap Schedule Four's fifteen-hundred-pound flat buyout and negotiate perpetual Equity UK and US "
        "residuals ONLY IF we prove Clive's fixed glass works live AND accept a single ninety-second "
        "approved festival trailer, I hear Simone invoke both her Beat Twelve Vermont streaming refusal "
        "and Beat Ninety's Entry Zero-Two-B blink rule, asking straight whether a fifty-millimeter close "
        "lens turns an actor's unguarded blink into a new brass lighter. Refusing to let anyone vote "
        "blind on promises or fear, I plant our Blind-Lens Single-Night Acoustic Test Protocol straight "
        "into Equity's open minutes: "
        '"Nobody votes yes or no on forty-page speculation today, Martha and Daniel. Log our Blind-Lens '
        "Single-Night Acoustic Test Protocol across Equity UK, Equity US, and Dramatists Guild right now, "
        "Priya and Gareth. Next Tuesday afternoon, September twenty-eighth, Clive Henshaw gets ONE "
        "unedited twenty-five-minute live test on Ewan's Sitka spruce using two rear-circle acoustic-"
        "baffled lenses: strictly eighteen decibels maximum in the silent room, zero floor cranes, zero "
        "stalls sightlines blocked, zero retakes, zero hidden tally lights, and zero audio compression, "
        "watched live in the dark rear booth by Daniel, Priya, and both unions. If ANY actor onstage "
        "changes one breath count or glances toward glass, if Clive's fans break eighteen decibels, OR "
        "if Thames Broadcast touches a single editorial cut, the four-hundred-fifty-thousand-pound bid "
        "terminates permanently with zero producer appeal. Fair test in daylight, Clive, Daniel, and "
        'Imogen?"'
    )
    script198 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - RIVER BOARDROOM - AFTERNOON",
        "",
        "3:00 PM BST / 10:00 AM EDT. Grey river light crosses Priya Subramanian's redlined contract beside Clive Henshaw's matte lens baffle. All five leads, Daniel, Claire, Tessa, Harriet, and Gareth face Martha Rosen and Greg Okafor on screen.",
        "",
        "MARTHA (ON SCREEN)",
        "Ten AM Manhattan update first: Week Thirty-Eight midweek advance at St. Mark slipped to ninety-point-four percent after yesterday's storm. Four-tenths above Clause Four, twenty days on our broadcast clock, and Alistair Finch is dining Thames Broadcast's chairman at the Garrick. Tell me Priya got us movement!",
        "",
        "PRIYA",
        "Halfway movement, Martha, read cleanly: Thames Broadcast agreed this morning to drop Schedule Four's fifteen-hundred-pound buyout and open formal perpetual Equity UK and US residual talks, contingent on two demands: one live proof-of-concept test proving Clive's fixed lenses hold cinema grade, AND one ninety-second festival trailer approved by Daniel instead of zero clips.",
        "",
        "IMOGEN",
        "Perpetual residuals back on the table including Claire's stage management, zero fifteen-second phone ads, and four hundred regional cinemas at twelve quid! Give Clive one honest test on Tuesday before anyone kills it!",
        "",
        "Simone leans forward slowly beside Daniel, dark eyes razor-focused straight onto Clive Henshaw's black lens barrel.",
        "",
        "SIMONE",
        f"""Hold on, Imogen; I respect your mum in Manchester more than you know. Yet eleven months ago I turned down a Vermont streaming pilot on St. Mark's fire stairs because I needed an unrecorded room, and in January Hannah logged Entry Zero-Two-B when Julian told her to hold a blink across a comma. Tell me straight, Clive: when a fifty-millimeter lens locks onto my face during an eight-second pause, does the glass become a new brass lighter? {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "razor_clear_gravity -> piercing_artistic_interrogation", "knowledge_gained": "Heard Thames Broadcast's halfway residual concession and framed the lens directly against Beat 12 and Beat 90's Entry 02-B"}, "Simone challenged Clive Henshaw directly by comparing a 50mm close lens to Beat 90's Entry 02-B blink cue and Beat 1's brass lighter")}""",
        "",
        "JULIAN",
        f"""Nobody votes yes or no on forty-page speculation today, Martha and Daniel. Log our Blind-Lens Single-Night Acoustic Test Protocol across Equity UK, Equity US, and Dramatists Guild right now, Priya and Gareth. Next Tuesday afternoon, September twenty-eighth, Clive Henshaw gets ONE unedited twenty-five-minute live test on Ewan's Sitka spruce using two rear-circle acoustic-baffled lenses: strictly eighteen decibels maximum in the silent room, zero floor cranes, zero stalls sightlines blocked, zero retakes, zero hidden tally lights, and zero audio compression, watched live in the dark rear booth by Daniel, Priya, and both unions. If ANY actor onstage changes one breath count or glances toward glass, if Clive's fans break eighteen decibels, OR if Thames Broadcast touches a single editorial cut, the four-hundred-fifty-thousand-pound bid terminates permanently with zero producer appeal. Fair test in daylight, Clive, Daniel, and Imogen? {sc("N", "rule_or_effect", "trg_blind_lens_acoustic_test_protocol", 100, {"name": "The Blind-Lens Single-Night Acoustic Test Protocol", "activation_status": "active", "condition": "Grants Clive Henshaw ONE unedited 25-minute live technical test on Tue Sep 28 using two rear-circle acoustic-baffled lenses (<=18.0 dB noise floor, zero cranes, zero blocked stalls, zero retakes, zero audio compression, zero hidden tally lights) audited live in the dark rear booth by Daniel, Priya Subramanian, and both Equity unions; if any actor alters a breath count or glances at glass, if hardware breaks 18.0 dB, or if Thames Broadcast inserts any editorial cut or unauthorized optical manipulation, £450,000 terminates irreversibly with zero producer appeal.", "exceptions": ["Unanimous open-minutes written amendment by Daniel, all five leads, Claire, and both Equity unions", "Certified theatre power failure unrelated to camera intrusion"], "hard_invariants": ["Forbids shadow filming or hiding tally lights without cast consent, and places Daniel's Dramatists Guild silence copyright above endowment funding urgency"], "intensity_driver": "tuesday_sept_28_18db_unedited_test_deciding_450k_fate", "cooldown_or_timer_hours": 120.0}, "Planted trg_blind_lens_acoustic_test_protocol binding Clive Henshaw and Thames Broadcast to a strict 18 dB unedited Sept 28 live test with automatic irreversible termination teeth", trigger_id="trg_blind_lens_acoustic_test_protocol", targets=["pc_julian", "npc_clive", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_priya", "npc_martha", "npc_gareth", "npc_greg"])}""",
        "",
        "CLIVE",
        "Eighteen decibels, zero cranes, zero retakes, Daniel sitting right beside my elbow in the dark booth: done! Tuesday afternoon I let the raw image answer Simone's question itself.",
        "",
        "DANIEL",
        "Signed for Tuesday only, Gareth, with my single-veto pen still loaded in my pocket. One mechanical hum or one stolen blink, Clive, and your lenses go straight back in the van.",
    ])

    beat198 = {
        "turn_metadata": {
            "beat_id": 198,
            "scene_title": "The Blind-Lens Protocol",
            "location_id": "loc_nt_river_room",
            "in_world_timestamp": "2027-09-23T14:00:00Z",
            "in_world_day_label": "Thursday, Sep 23, 2027 | 3:00 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "22 hours 0 minutes",
            "calendar_check": "Advances monotonically +22h 00m from Beat 197 (Wed Sep 22 16:00:00Z -> Thu Sep 23 14:00:00Z; Thursday 3:00 PM BST / 10:00 AM EDT). 20 days remain on 45-day broadcast clock.",
            "why_cut_here": "Weaves deep Season 1 (Beat 12 Vermont pilot, Beat 1 brass lighter) and Season 2 (Beat 90 Entry 02-B blink cue) thematic callbacks into Simone's devastating question, then plants New Trigger #2 (trg_blind_lens_acoustic_test_protocol) setting up Tuesday Sept 28's 18 dB live test as Season 4 Act I's centerpiece crucible.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants empirical live proof under ironclad union teeth instead of ideological trench warfare; Clive wants one fair shot to prove fixed lenses serve bare wood; Martha wants Broadway saved from 90.4%.",
                    "what_if_they_fail": "Any decibel breach, cut intrusion, or distracted breath on Tuesday kills £450K forever with St. Mark wobbling at 90.4%.",
                    "why_now": "20 days on the broadcast clock; Tuesday Sept 28 is Day 6 of Imogen's 10-day peer integration.",
                },
                "value_charge_flip": "broadcast_deadlock: abstract_argument -> binding_18db_tuesday_crucible",
                "active_opposition_and_clock": "120-hour clock to Tue Sep 28 test; 20 days to Oct 13 broadcast cutoff; St. Mark wobbling at 90.4% above Clause Four.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Thames Broadcast yielded halfway on residuals, yet Simone's Entry 02-B question exposes the core fear that a close lens replaces Julian's retired brass lighter as a silent instrument of control. SHOULD: Test the glass empirically under strict 18 dB, zero-cut, zero-retake rules with Daniel watching every millimeter in the booth.",
            "pressure_and_dilemma": "Tuesday's test collides directly with Day 6 of Imogen Adeyemi's 10-day peer integration, meaning Julian MUST stay off the timber while the five leads test a raw unfinished seam under live lenses!",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone voices her deepest Beat 12 & Beat 90 fear cleanly in public without expecting Julian to decide for her.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "St. Mark's 90.4% midweek advance intensifies Clause Four tension directly beneath the broadcast negotiations.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Tuesday's live test runs directly inside South Bank's compressed pre-Oct 14 rehearsal schedule.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Now gated directly by newly planted trg_blind_lens_acoustic_test_protocol: fail Tuesday's 18 dB / zero-intrusion test and £450K dies automatically.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "Imogen uses her equal fifth seat to back Tuesday's test, and Day 6 of her 10-day director-free integration window will collide directly with Clive's rear-circle lenses.",
                },
            ],
            "who_knows_what": {
                "npc_clive": {
                    "knows": [
                        "He has one unedited 25-minute live test Tuesday Sept 28 strictly under 18.0 dB, zero cranes, zero retakes, with Daniel seated at his elbow",
                        "Simone equated a 50mm lens directly with Beat 90's Entry 02-B blink cue and Beat 1's vaulted brass lighter",
                    ],
                    "falsely_believes": [
                        "National Theatre's Lyttelton rear dress circle already runs quiet enough to clear 18.0 dB with his standard matte baffles",
                    ],
                    "hides": [
                        "Quiet unease knowing his own natural documentary instinct is to subtly adjust focus when an actor's eyes catch fire",
                    ],
                    "must_not_know": [
                        "That Lyttelton's rear balcony HVAC fans hum at 21.0 dB, forcing an overnight timber baffle emergency with Ewan MacAllister Monday night",
                    ],
                    "nested_tom": [
                        "Clive believes Simone will forgive a wide single-frame lens if it genuinely respects the silence, even if Daniel stays skeptical",
                    ],
                },
            },
            "cause_and_effect": "Thames Broadcast drops its £1,500 buyout to open residual talks contingent on live proof while Simone equates close-up glass with Beat 90's blink cue -> Because of that, Julian plants trg_blind_lens_acoustic_test_protocol binding Clive to an 18 dB unedited Sept 28 test with automatic termination teeth -> Irreversible consequence: Tuesday's live test now collides head-on with Day 6 of Imogen's 10-day peer integration and St. Mark's tightening Broadway countdown.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Simply repeats Daniel's objection that cameras ruin the magic of live theater.",
                    "original_chosen_reaction": "Links Beat 12's Vermont pilot and Beat 90's Entry 02-B ('hold a blink across a comma') straight to Clive's 50mm barrel, asking whether the lens itself becomes a new brass lighter.",
                    "new_light_reframe": "Unifies all four seasons' central thematic tension (ephemeral sovereign presence vs. subtle mechanical control) in two razor-sharp sentences.",
                    "voice_fingerprint_check": "Pure Simone Baptiste clarity ('does the glass become a new brass lighter?').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet awe hearing Simone articulate the exact link between his old brass lighter and a 50mm lens without needing him to say it.",
                    "whole_life_pressure": "Three days until Sunday's Week 38 Broadway close determines whether St. Mark holds above 90.0%.",
                    "sensory_perceptions": {
                        "sight": "Daniel uncapping and recapping his red pen beside Clive's black acoustic housing.",
                        "hearing": "Priya reading the exact 18-decibel statutory clause aloud into Gareth's union sheet.",
                        "touch_and_kinesthetics": "Cool oak edge beneath his steady fingertips.",
                        "smell": "River rain and sharp black ink.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 42 sealing the tarnished brass lighter inside Actors' Equity File 44-B forever."],
                    "emotions": {
                        "surface_emotion": "composed_analytical_resolve",
                        "hidden_underlying_emotion": "quiet_thrill_watching_a_clean_empirical_test_replace_ideological_noise",
                    },
                    "needs": ["Hold hands off the timber while Imogen and the quartet rehearse toward Sunday's Broadway tally and Tuesday's test"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Grim protective vigilance mixed with reluctant respect for Julian writing an automatic termination trigger straight into the test.",
                    "whole_life_pressure": "Rewriting half a transition note for Imogen's faster tempo without breaking his own Dramatists Guild timing.",
                    "sensory_perceptions": {
                        "sight": "Imogen nodding crisply at Clive across the oak table.",
                        "hearing": "Martha exhaling sharply on the New York monitor as 90.4% flashes beside her shoulder.",
                        "touch_and_kinesthetics": "Worn ridge of his red pen pressed between thumb and forefinger.",
                        "smell": "Coffee and wet London wool.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Beat 90 watching Julian countersign Entry 02-B without flinching."],
                    "emotions": {
                        "surface_emotion": "skeptical_steel_watchfulness",
                        "hidden_underlying_emotion": "grudging_respect_for_simone_and_imogen_forcing_honest_proof",
                    },
                    "needs": ["Watch every second of Tuesday's dark-booth monitor like a hawk"],
                    "intentions": "Sit two feet from Clive Henshaw's elbow Tuesday afternoon and catch even a single breath stolen by glass.",
                    "internal_monologue": "Eighteen decibels, zero retakes, and my single-veto pen right in my pocket. Fine, Clive Henshaw, let us see if your precious 50-millimeter glass can stay honest for twenty-five minutes.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Vibrant, exhausted Chicago joy after extending her storefront directing premiere by three sold-out weeks.",
                    "whole_life_pressure": "Three hours before Thursday night's Illinois curtain; planning to dial into London's Sunday night audit from her lobby.",
                    "sensory_perceptions": {
                        "sight": "Stacked Chicago Tribune reviews taped beside her framed £4,800 Edinburgh Co-Op voucher on her cramped office wall.",
                        "hearing": "Lake Michigan wind rattling her storefront transom.",
                        "touch_and_kinesthetics": "Chalk dust from taping her own white floor marks in Chicago.",
                        "smell": "Fresh black paint and hot popcorn from the cinema next door.",
                        "taste": "Strong drip coffee.",
                    },
                    "triggered_memories": ["Beat 188 Julian calling her 'Director Delgado' on Edinburgh's Sitka spruce."],
                    "emotions": {
                        "surface_emotion": "fierce_earned_chicago_pride",
                        "hidden_underlying_emotion": "warm_affection_checking_how_her_old_ensemble_handles_imogen_and_london",
                    },
                    "needs": ["Dial into London Sunday evening after Broadway's tally to salute Imogen Adeyemi cleanly from Illinois"],
                    "intentions": "Keep her Chicago house sharp through the weekend and call Julian and Simone Sunday night.",
                    "internal_monologue": "Three-week extension in Chicago, white spike tape fresh on my own wooden floor, and word from Claire that Manchester's Imogen Adeyemi just shook Callum Reid awake in London. Calling them Sunday after matinee bows.",
                    "offscreen_activity": "Locks a three-week sold-out extension for her Chicago directing residency and schedules a brief Sunday evening video check-in with the Co-Op.",
                },
            ],
        },
        "screenplay_beat": {"script": script198},
        "player_handoff": {
            "active_dilemma": "Clive Henshaw's 18 dB Blind-Lens Test is locked for Tuesday Sept 28 under irreversible termination teeth, while St. Mark sits just 0.4% above Clause Four heading into Sunday night's Week 38 close.",
            "prompt": "Advance three days and seven hours to Sunday night, September 26, at 10:15 PM BST (5:15 PM EDT) inside Julian and Simone's Borough flat for St. Mark's razor-thin Week 38 Broadway audit and a brief, grounded check-in from Director Naomi Delgado in Chicago.",
        },
    }

    # =========================================================================
    # BEAT 199: Sun Sep 26, 2027 - 21:15:00Z (+3d 7h 15m from Beat 198; 10:15 PM BST / 5:15 PM EDT)
    # Julian & Simone's rented autumn brick flat near Borough / Southwark, London.
    # Live video link to St. Mark (Martha, Greg Okafor) and Chicago (Naomi Delgado
    # checking in cleanly from her storefront lobby, permanently in Illinois!).
    # St. Mark closes Week 38 at 90.2%, two-tenths above Clause Four's 90.0% cliff!
    # Martha is white-knuckled; Naomi celebrates Imogen Adeyemi's hiring from Chicago
    # while reminding Julian sharply NOT to cross onto the Lyttelton timber before
    # Day 10 of trg_five_seat_repertory_equal_cast_pact finishes!
    # =========================================================================
    p199 = (
        "Three days and seven hours later on Sunday night, September 26, at 10:15 PM BST inside our "
        "narrow brick flat near Borough Market while late-September rain taps tall glass above the Thames, "
        "I sit beside Simone at the small oak table linked live on laptop to Martha Rosen and Greg Okafor "
        "in St. Mark's mezzanine, joined for ninety crisp seconds on split screen by Naomi Delgado "
        "calling straight from her bustling Chicago storefront lobby where her own directing premiere "
        "just extended three sold-out weeks. Watching Greg Okafor stamp St. Mark's Week Thirty-Eight "
        "close at ninety-point-two percent, two razor-thin tenths clear of Clause Four's freeze line, I "
        "hear Martha warn hoarsely that one ugly New York rainstorm next week trips Clause Four's two-"
        "week clock unless Tuesday's Blind-Lens Test keeps four hundred fifty thousand pounds alive, "
        "and laugh softly when Naomi cheers Imogen Adeyemi's Manchester fire from Illinois while warning "
        "me straight not to let Broadway panic pull my boots back onto Ewan's Sitka spruce before Day "
        "Ten completes. Answering all three screens plainly without blinking at ninety-point-two, I hold "
        "both ledgers steady: "
        '"Ninety-point-two percent without one flash discount code, Greg, logged clean in black ink: '
        "two-tenths above Clause Four means zero excuses and zero illusions for Week Thirty-Nine, Martha. "
        "Put Nadia Osei straight into St. Mark's mezzanine Tuesday to profile our new resident Broadway "
        "company honestly on their own craft instead of hiding behind ghosts. Director Delgado, seeing "
        "your Edinburgh profit-share voucher framed beside three sold-out Chicago weeks beats any West End "
        "billboard; thank you for keeping me honest from Lake Michigan, and my boots stay off Lyttelton's "
        "spruce through October third. Tuesday afternoon Clive Henshaw puts two lenses under eighteen "
        'decibels, and we let raw truth decide the rest. Goodnight, Manhattan and Chicago."'
    )
    script199 = "\n".join([
        "INT. SOUTHWARK BRICK FLAT - LONDON - NIGHT",
        "",
        "10:15 PM BST / 5:15 PM EDT / 4:15 PM CDT. Autumn rain streaks tall glass overlooking Borough rooftops. Julian and Simone sit beside two tea mugs facing a split laptop screen: Martha Rosen and Greg Okafor at St. Mark, plus Naomi Delgado beaming in her packed Chicago storefront office.",
        "",
        "GREG (ON SCREEN)",
        f"""Certified Week Thirty-Eight close at St. Mark, New York: ninety-point-two percent paid capacity with zero flash discounting. Two-tenths above Clause Four's ninety-point-zero floor; no freeze clock triggered tonight, yet zero cushion remains entering October. {sc("W", "group_or_faction", "grp_production_equity", 50, {"alert_level": "week_38_st_mark_90_2pct_razor_edge_above_clause_four_cliff", "resources": "st_mark_90_2pct_zero_margin_ahead_of_tuesday_blind_lens_test"}, "Greg Okafor certified St. Mark Week 38 at 90.2%, just 0.2% above Clause Four's freeze line")}""",
        "",
        "MARTHA (ON SCREEN)",
        f"""Two-tenths of one percent, Julian! Hear me clearly across five time zones: our new resident Broadway actors gave everything all weekend, yet without you, Simone, or Naomi on Forty-Fourth Street, one Tuesday subway strike drops us straight into a Clause Four freeze! Pray Clive Henshaw clears eighteen decibels Tuesday, because this Co-Op needs that four-hundred-fifty-thousand-pound endowment to breathe past Christmas! {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "braced_fiduciary_alarm -> white_knuckled_clause_four_dread", "knowledge_gained": "Saw St. Mark close Week 38 at 90.2% with zero margin left entering Week 39"}, "Martha Rosen pressed urgently for Tuesday's Blind-Lens Test to succeed as Broadway hovered 0.2% above Clause Four")}""",
        "",
        "In the third window, Naomi Delgado leans toward her Chicago webcam beside her framed Beat 190 £4,800 voucher, laughing warm and dry.",
        "",
        "NAOMI (ON SCREEN)",
        "Relax for ten seconds, Martha; we just extended three sold-out weeks here in Chicago using Claire's exact white spike tape! Simone, Rafael told me Imogen Adeyemi nearly blew Callum's chair off the spruce Tuesday morning; tell her welcome to the sharpest room in Britain. And Julian, do not let ninety-point-two spook you into crossing onto Ewan's timber before Day Ten ends October third. My five-minute call just flashed; break legs Tuesday!",
        "",
        "JULIAN",
        "Ninety-point-two percent without one flash discount code, Greg, logged clean in black ink: two-tenths above Clause Four means zero excuses and zero illusions for Week Thirty-Nine, Martha. Put Nadia Osei straight into St. Mark's mezzanine Tuesday to profile our new resident Broadway company honestly on their own craft instead of hiding behind ghosts. Director Delgado, seeing your Edinburgh profit-share voucher framed beside three sold-out Chicago weeks beats any West End billboard; thank you for keeping me honest from Lake Michigan, and my boots stay off Lyttelton's spruce through October third. Tuesday afternoon Clive Henshaw puts two lenses under eighteen decibels, and we let raw truth decide the rest. Goodnight, Manhattan and Chicago.",
        "",
        "SIMONE",
        "Kill your Sunday matinee, Naomi! Martha, tell Greg to sleep; we see you both live on Tuesday's booth monitor.",
        "",
        "The split video grid clicks cleanly dark, leaving only Borough rain against the windowpane and quiet yellow lamplight.",
    ])

    beat199 = {
        "turn_metadata": {
            "beat_id": 199,
            "scene_title": "Ninety Point Two and a Chicago Call",
            "location_id": "loc_southwark_flat",
            "in_world_timestamp": "2027-09-26T21:15:00Z",
            "in_world_day_label": "Sunday, Sep 26, 2027 | 10:15 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "3 days 7 hours 15 minutes",
            "calendar_check": "Advances monotonically +3d 7h 15m from Beat 198 (Thu Sep 23 14:00:00Z -> Sun Sep 26 21:15:00Z; Sunday 10:15 PM BST / 5:15 PM EDT / 4:15 PM CDT). 17 days remain on 45-day broadcast clock.",
            "why_cut_here": "Tightens the Clause Four vise to a terrifying 0.2% margin (St. Mark 90.2%), honors Naomi Delgado's permanent Chicago directing life with crisp warmth and zero teleportation, and leaves Julian and Simone alone inside their Borough flat right before Beat 200's Offstage Parity reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Martha wants Julian to feel the real Manhattan cliff (90.2%) so Tuesday's test does not get killed lightly; Naomi wants Julian to honor Day 10 peer sovereignty despite Broadway nerves.",
                    "what_if_they_fail": "One bad Broadway week triggers Clause Four again right as South Bank opens opposite Duke of York's.",
                    "why_now": "Sunday Sept 26 certified close; 41 hours until Tuesday's Blind-Lens Acoustic Test.",
                },
                "value_charge_flip": "broadway_cushion: thin_at_91_1pct -> razor_thin_at_90_2pct",
                "active_opposition_and_clock": "0.2% margin above Clause Four; 41 hours to Tue Sep 28 18 dB Blind-Lens Test; 17 days to Oct 13 broadcast cutoff.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: St. Mark held at 90.2% strictly on honest craft with zero margin left, putting enormous unspoken weight onto Tuesday's camera test and onto Simone and Julian's evening. SHOULD: Refuse Broadway panic shortcuts while facing the real personal cost honestly off the clock.",
            "pressure_and_dilemma": "Even when every union rule is honored cleanly, running an independent transatlantic Co-Op without billionaire cushions leaves razor margins where one October storm can freeze fees.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Laptop clicks shut at 10:25 PM, handing the quiet Borough flat squarely over to Offstage Parity in Beat 200.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "St. Mark's 90.2% close stands 0.2% above Clause Four's automatic freeze line, colliding directly with Tuesday's £450K endowment test.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "18 days to Oct 14 opening; Naomi celebrates Imogen's hiring cleanly from Chicago.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "17 days left on the 45-day clock; Martha's 90.2% alarm raises the stakes on Tuesday's test to fever pitch.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "Day 4 of 10 complete; Naomi explicitly holds Julian to staying off Ewan's Sitka spruce through October 3.",
                },
                {
                    "trigger_id": "trg_blind_lens_acoustic_test_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_clive", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_priya", "npc_martha", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "41 hours until Tuesday 3 PM BST 18 dB live test.",
                },
            ],
            "who_knows_what": {
                "npc_naomi": {
                    "knows": [
                        "Imogen Adeyemi won the fifth seat unanimously on full equal terms and already jolted Callum awake",
                        "St. Mark closed Week 38 at 90.2% with zero flash discounts ahead of Tuesday's Blind-Lens Test",
                    ],
                    "falsely_believes": [
                        "Clive Henshaw's Tuesday acoustic test will run smoothly on the technical side and come down purely to artistic taste",
                    ],
                    "hides": [
                        "Warm quiet nostalgia hearing Claire's white spike tape mentioned across an ocean while running her own sold-out Chicago house",
                    ],
                    "must_not_know": [
                        "That Lyttelton's balcony HVAC hums at 21 dB and Clive will accidentally rack-focus 2mm onto Simone's eyes during Tuesday's silence",
                    ],
                    "nested_tom": [
                        "Naomi believes Simone and Julian look far steadier sharing one flat in Borough than they ever did racing between Heathrow gates",
                    ],
                },
            },
            "cause_and_effect": "Week 38 closes at 90.2% just 0.2% above Clause Four while Naomi checks in happily from her extended Chicago residency -> Because of that, Martha's real institutional dread collides directly against Julian's promise to stay off the spruce and Tuesday's 18 dB lens test -> Irreversible consequence: the screen clicks dark leaving Julian and Simone alone inside their Borough flat to face the real emotional weight of permanence versus live presence under Offstage Parity.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_naomi",
                    "obvious_cliche_reaction": "Offers to fly back to New York for a weekend cameo to rescue St. Mark's numbers.",
                    "original_chosen_reaction": "Stays proudly rooted in her extended Chicago storefront premiere beside her framed £4,800 voucher, cheering Imogen Adeyemi and reminding Julian to keep his boots off Lyttelton's wood.",
                    "new_light_reframe": "Honors Season 3's permanent consequences cleanly and proves the Co-Op's alumni carry the ethos outward rather than orbiting Julian.",
                    "voice_fingerprint_check": "Crisp, witty, grounded Chicago-director warmth ('we just extended three sold-out weeks here in Chicago using Claire's exact white spike tape!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp lingering hum from Martha's 90.2% warning colliding with deep quiet gratitude seeing Naomi thriving in Chicago.",
                    "whole_life_pressure": "Fifteen minutes from closing the laptop and switching his phone off for the night beside Simone.",
                    "sensory_perceptions": {
                        "sight": "Darkened laptop screen reflecting amber lamp glow beside Beat 64's Grove Street key and their plain Borough flat key.",
                        "hearing": "September rain tapping soft against Southwark brick and glass.",
                        "touch_and_kinesthetics": "Warmth of Simone's shoulder resting easy half an inch from his sleeve.",
                        "smell": "Earl Grey tea and damp autumn night air.",
                        "taste": "Bergamot tea.",
                    },
                    "triggered_memories": ["Beat 189 promising Simone in Edinburgh they would build autumn together under one roof."],
                    "emotions": {
                        "surface_emotion": "steady_grounded_resolve",
                        "hidden_underlying_emotion": "deep_unmasked_need_for_simones_quiet_truth_off_the_clock",
                    },
                    "needs": ["Power off the phone, honor Offstage Parity cleanly, and listen to what Simone is genuinely wrestling with before Tuesday"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, honest inner tug between Imogen's £12 Manchester ticket truth and her own visceral dread of seeing an intimate stage pause frozen on a phone screen.",
                    "whole_life_pressure": "Day Five seam rehearsal with Imogen and Callum starts at 10 AM sharp tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Two brass house keys, Grove Street and Borough, resting side by side on the small oak table.",
                        "hearing": "Soft steady rain over Southwark roofs once the laptop shuts.",
                        "touch_and_kinesthetics": "Soft knit wool warm across her forearms.",
                        "smell": "Rain air and warm timber floorboards.",
                        "taste": "Warm tea.",
                    },
                    "triggered_memories": ["Beat 196 watching Daniel go speechless when Imogen spoke about her mother in Manchester."],
                    "emotions": {
                        "surface_emotion": "quiet_thoughtful_candor",
                        "hidden_underlying_emotion": "deep_tender_certainty_with_julian_paired_with_genuine_uncertainty_about_cameras",
                    },
                    "needs": ["Drop every rehearsal argument off the clock and speak to Julian without pretending she already knows how she will vote"],
                    "intentions": "Switch her phone dark beside his and meet him honestly in the quiet room.",
                    "internal_monologue": "Ninety-point-two in New York, Naomi flying high in Chicago, and for the first time in a year I honestly do not know how I am voting on Tuesday. Good thing I do not have to pretend in front of Julian.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp technical readiness checking Tuesday's rehearsal call sheet and Clive's equipment load-in manifest.",
                    "whole_life_pressure": "Early 8 AM acoustic walk-through at Lyttelton tomorrow with Clive Henshaw's sound engineer.",
                    "sensory_perceptions": {
                        "sight": "Yellow highlighter across Tuesday's 18.0 dB ceiling spec on her South Bank desk.",
                        "hearing": "Quiet Sunday night buses rumbling down Waterloo Road.",
                        "touch_and_kinesthetics": "Cool aluminum clip of her prompt-book stopwatch.",
                        "smell": "Paper and peppermint tea.",
                        "taste": "Clean mint.",
                    },
                    "triggered_memories": ["Beat 182 walking up to Royal Lyceum's upper gallery to test wool felt under Ewan's spruce."],
                    "emotions": {
                        "surface_emotion": "crisp_unsentimental_steadiness",
                        "hidden_underlying_emotion": "quiet_curiosity_whether_lytteltons_air_conditioning_can_actually_clear_18_decibels",
                    },
                    "needs": ["Measure Lyttelton's ambient rear-circle decibels tomorrow morning before Clive rigs a single lens"],
                    "intentions": "Meet Clive's acoustic technician at 8 AM sharp and ring Julian and Simone if the cooling fans break 18 dB.",
                    "internal_monologue": "Eighteen decibels in a concrete 1976 theatre is tight. First thing at eight tomorrow we put a real meter under those rear-circle cooling vents and find out what Ewan needs to build.",
                    "offscreen_activity": "Prepares her digital sound-level meter for Monday morning's 8 AM Lyttelton rear-circle acoustic test with Clive Henshaw's engineer.",
                },
            ],
        },
        "screenplay_beat": {"script": script199},
        "player_handoff": {
            "active_dilemma": "St. Mark closed Week 38 just 0.2% clear of Clause Four; the laptop is shut, Borough rain falls outside, and Simone is quietly wrestling with Imogen's regional-access challenge versus live intimacy.",
            "prompt": "Advance twenty-five minutes to 10:40 PM BST inside Julian and Simone's Borough flat under trg_offstage_parity_vow for an unguarded adult conversation and earned consensual closeness ahead of Monday morning.",
        },
    }

    # =========================================================================
    # BEAT 200: Sun Sep 26, 2027 - 22:40:00Z (+1h 25m from Beat 199? Wait: 21:15Z -> 21:40Z = +25m! Let's check exact UTC!)
    # Careful on UTC vs BST! Beat 199 was 2027-09-26T21:15:00Z = 10:15 PM BST.
    # +25 minutes = 2027-09-26T21:40:00Z = 10:40 PM BST!
    # Consensual Adult Intimacy Sequence #1: 50% non-graphic soft-erotic literary
    # prose (kissing, caressing, skin warmth, neck/collarbone/lips, breath,
    # unguarded emotional parity) + 50% crisp HBO fade-to-black into Beat 201!
    # ZERO `bare [body part]`, ZERO clichés, ZERO em-dashes.
    # =========================================================================
    p200 = (
        "Twenty-five minutes later at 10:40 PM BST inside our quiet Borough flat after closing the laptop "
        "on Manhattan and Chicago, I switch my phone completely dark and set Beat Sixty-Four's Grove Street "
        "brass key right beside our plain Southwark latch key on the narrow oak sill under one warm amber "
        "lamp while autumn rain drifts over Thames roofs. Stepping across worn floorboards toward Simone "
        "where she leans against the brick window arch in a soft dove-grey linen slip dress with her dark "
        "hair unpinned over one shoulder, I honor our Offstage Parity Rule cleanly and admit the honest "
        "split inside my own chest before reaching for her: "
        '"Phone dark, both keys side by side on the oak sill, and zero Broadway spreadsheets crossing this '
        "floor tonight. Take one unvarnished truth under our rule before I kiss you, Simone: part of my old "
        "pride still wants to freeze a perfect night onto film so it never disappears when the ghost light "
        "clicks off, and the quieter, truer part of me learned this year beside you that a room only "
        "stays alive because it can vanish at midnight. Whatever Tuesday's glass shows us, I am not "
        "managing your vote and I am not letting Martha's panic turn us back into strangers across two "
        'time zones. Leave Tuesday outside in the rain and come close to me."'
    )
    script200 = "\n".join([
        "INT. SOUTHWARK BRICK FLAT - LONDON - NIGHT",
        "",
        "10:40 PM BST. Soft amber lamplight warms brick walls beside Beat 64's brass Grove Street key and their plain London latch key. Julian switches his phone dark as Simone turns from the rain-washed casement in a soft dove-grey linen slip dress.",
        "",
        "JULIAN",
        f"""Phone dark, both keys side by side on the oak sill, and zero Broadway spreadsheets crossing this floor tonight. Take one unvarnished truth under our rule before I kiss you, Simone: part of my old pride still wants to freeze a perfect night onto film so it never disappears when the ghost light clicks off, and the quieter, truer part of me learned this year beside you that a room only stays alive because it can vanish at midnight. Whatever Tuesday's glass shows us, I am not managing your vote and I am not letting Martha's panic turn us back into strangers across two time zones. Leave Tuesday outside in the rain and come close to me. {sc("M", "person_or_agent", "pc_julian", 50, {"location": "loc_southwark_flat", "emotional": "steady_grounded_resolve -> deeply_unguarded_southwark_parity"}, "Julian admitted his honest inner tension between archival permanence and fleeting live presence under Offstage Parity")}""",
        "",
        "Simone crosses the warm floorboards unhurriedly straight into his chest, resting both warm palms gently along the sides of his face.",
        "",
        "SIMONE",
        f"""Listen to you, naming the exact thing I could not sleep over all week without dressing it up once. Imogen's mother in Manchester hit me straight in the ribs, Julian, and yet remembering why I walked away from that Vermont streaming pilot still makes me want to lock every lens outside the stage door. Thank God I do not have to perform certainty inside these four walls. Stop talking about glass and kiss me slow. {sc("M", "person_or_agent", "npc_simone", 50, {"location": "loc_southwark_flat", "emotional": "quiet_thoughtful_candor -> deeply_unarmored_sensual_parity", "social_relational": "shared_authentic_autumn_home_intimacy_under_offstage_parity"}, "Simone shared her unguarded conflict over regional access vs. live intimacy and met Julian in total adult parity")}""",
        "",
        "Her mouth rises warm and unhurried to meet his, lips parting softly beneath his deep, steady kiss as Julian's palms glide slowly down smooth linen along her waist and back.",
        "",
        "SIMONE",
        "Stay slow right here, Julian. Let me feel your hands warm against me and your breath steady along my skin while rain falls over the river.",
        "",
        "His lips trace gently from the corner of her mouth along her heated jawline to the quiet hollow beneath her ear and across her smooth collarbone. Her fingertips unfasten the buttons of his dark cotton shirt, gliding warm over his chest as unhurried breath mingles close in the amber hush.",
        "",
        "SIMONE",
        "Right there. No cameras, no clocks, nobody watching from Row Four until morning wakes up. Come to bed with me.",
        "",
        "Warm fingers ease the slender grey strap softly off her shoulder, skin meeting heated skin without rush as she kisses him deep once more beside the bedroom doorway and clicks the amber lamp dark.",
        "",
        "FADE TO BLACK.",
    ])

    beat200 = {
        "turn_metadata": {
            "beat_id": 200,
            "scene_title": "Borough Rain and Two Keys",
            "location_id": "loc_southwark_flat",
            "in_world_timestamp": "2027-09-26T21:40:00Z",
            "in_world_day_label": "Sunday, Sep 26, 2027 | 10:40 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "25 minutes",
            "calendar_check": "Advances monotonically +25m from Beat 199 (Sun Sep 26 21:15:00Z -> Sun Sep 26 21:40:00Z; Sunday 10:40 PM BST).",
            "why_cut_here": "Delivers Season 4 Act I's first earned consensual adult sensual sequence honoring Offstage Parity (50% non-graphic soft-erotic prose + 50% crisp HBO fade-to-black), weaving Beat 64's key and Beat 12's Vermont pilot organically into the thematic contrast between frozen archival immortality and fleeting human presence.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Simone want one unguarded, honest hour of true human presence off the clock before Tuesday's Blind-Lens Test and St. Mark's Broadway storm collide.",
                    "what_if_they_fail": "Letting institutional anxiety colonize their home flat breaks Offstage Parity and turns partnership back into crisis management.",
                    "why_now": "10:40 PM Sunday night, 10 hours before Monday morning's acoustic surprise at Lyttelton.",
                },
                "value_charge_flip": "domestic_tension: anxious_broadway_weight -> luminous_unguarded_adult_closeness",
                "active_opposition_and_clock": "Outside the closed door: 0.2% Broadway margin, 40 hours to Tuesday's 18 dB test, 17 days to broadcast cutoff.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Both Julian and Simone feel the real pull of permanence versus fleeting presence, and neither has an easy answer before Tuesday. SHOULD: Hold their private life wholly unrecorded and unarmored under Offstage Parity.",
            "pressure_and_dilemma": "Even their quietest night together underscores exactly what an unedited camera can never touch, and makes Tuesday's test cut even deeper.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Fires cleanly in full adult parity: phones dark, zero stage tricks, honest vulnerability matched equally by both partners.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "suppressed_by_context",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Explicitly held outside the Borough flat latch until Monday morning.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "suppressed_by_context",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Held outside offstage parity until Monday 10 AM call.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Echoes quietly in Simone's unguarded admission about Imogen's Manchester mother versus Beat 12's Vermont pilot before both set the dilemma aside for the night.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "suppressed_by_context",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "Day 5 resumes Monday at 10 AM.",
                },
                {
                    "trigger_id": "trg_blind_lens_acoustic_test_protocol",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_clive", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_priya", "npc_martha", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Awaits Monday morning's acoustic check ahead of Tuesday's 3 PM test.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian admitted honestly that part of him still feels the pull of preserving live craft permanently, while the truer part knows live theater breathes because it vanishes",
                        "Neither of them is managing the other's Tuesday broadcast vote",
                    ],
                    "falsely_believes": [
                        "Monday morning will start smoothly with normal Day 5 seam rehearsals before Tuesday's camera test",
                    ],
                    "hides": [
                        "Deep quiet joy building a real autumn home together off Borough High Street after a year of airports",
                    ],
                    "must_not_know": [
                        "That Claire's 8 AM sound meter tomorrow is about to catch Lyttelton's balcony cooling fans humming at 21.0 dB, three decibels above the 18.0 dB termination line",
                    ],
                    "nested_tom": [
                        "Simone believes Julian finally trusts fleeting human closeness more than any permanent trophy",
                    ],
                },
            },
            "cause_and_effect": "Manhattan and Chicago click off leaving both partners alone under Borough rain -> Because of that, Julian and Simone honor Offstage Parity completely, naming their real conflict over permanence vs. presence before sharing an unhurried, consensual night -> Irreversible consequence: their unarmored bond anchors both of them cleanly before Monday dawn's acoustic and rehearsal shocks strike.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Gives a romantic monologue promising everything will work out magically.",
                    "original_chosen_reaction": "Admits straight that Imogen's Manchester mother rattled her convictions AND refuses to perform false certainty inside her own home before pulling Julian into a slow kiss.",
                    "new_light_reframe": "Makes the consensual intimacy deeply earned, intelligent, and organically braided with Season 4's core theme.",
                    "voice_fingerprint_check": "Unmistakable Simone Baptiste candor and warmth ('Thank God I do not have to perform certainty inside these four walls').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Total easing of shoulder tension as phone stays dark and both house keys sit steady in warm lamplight.",
                    "whole_life_pressure": "None allowed past the latch until 8:30 AM tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Soft amber lamp light warming Simone's dove-grey linen and dark loose hair beside rain-speckled glass.",
                        "hearing": "Quiet Borough rain and Simone's low, steady breath inches from his mouth.",
                        "touch_and_kinesthetics": "Warmth of Simone's palms along his jaw and smooth linen gliding beneath his hands.",
                        "smell": "Clean cedar soap, autumn rain, and warm skin.",
                        "taste": "Soft warmth of her kiss.",
                    },
                    "triggered_memories": ["Beat 64 receiving her ordinary Grove Street brass key beside the warm ghost light."],
                    "emotions": {
                        "surface_emotion": "deeply_unguarded_southwark_parity",
                        "hidden_underlying_emotion": "profound_quiet_devotion_with_zero_desire_for_control",
                    },
                    "needs": ["Stay wholly present beside Simone until morning light"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Warm unguarded ease melting away a full week of London and Manhattan pressure.",
                    "whole_life_pressure": "10 AM call at Lyttelton tomorrow morning, cleanly set aside until sunrise.",
                    "sensory_perceptions": {
                        "sight": "Julian's steady, unarmored eyes close in the amber hush.",
                        "hearing": "Soft rain against Borough brick and his quiet breath along her neck.",
                        "touch_and_kinesthetics": "His warm palms along her waist and lips warm across her smooth collarbone.",
                        "smell": "Warm cotton, rain air, and faint bergamot.",
                        "taste": "Warm skin and quiet kiss.",
                    },
                    "triggered_memories": ["Beat 189 on Victoria Street promising to build autumn together on equal terms."],
                    "emotions": {
                        "surface_emotion": "deeply_unarmored_sensual_parity",
                        "hidden_underlying_emotion": "luminous_peace_choosing_this_man_freely_every_night",
                    },
                    "needs": ["Hold onto this unhurried quiet with Julian until sunrise"],
                    "intentions": "Draw Julian out of the amber lamplight and switch the bedside lamp dark.",
                    "internal_monologue": "No cameras, no clocks, and no five-hour ocean between us tonight. Just warm hands and Borough rain.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ewan",
                    "entity_type": "human",
                    "unconscious_effects": "Stout Clydeside pride resting in his Southwark lodgings beside his planed Sitka spruce offcuts.",
                    "whole_life_pressure": "Scheduled to inspect his brass deck bushings at Lyttelton at 8:30 AM Monday.",
                    "sensory_perceptions": {
                        "sight": "Stacked wool acoustic felt rolls left over from Edinburgh tucked neatly inside his van.",
                        "hearing": "Thames rain drumming on his lodgings window.",
                        "touch_and_kinesthetics": "Calloused palms warm around a late-night mug of cocoa.",
                        "smell": "Fresh Sitka spruce shavings on his wool jacket.",
                        "taste": "Dark cocoa.",
                    },
                    "triggered_memories": ["Beat 182 stuffing wool felt under Royal Lyceum joists to quiet the Victorian horseshoe."],
                    "emotions": {
                        "surface_emotion": "gruff_settled_contentment",
                        "hidden_underlying_emotion": "ready_scottish_resourcefulness_if_london_needs_real_wood_fixes",
                    },
                    "needs": ["Check his Sitka spruce joists at Lyttelton tomorrow morning"],
                    "intentions": "Walk down to South Bank at 8:30 AM with his tool chest.",
                    "internal_monologue": "Left four rolls of Scottish wool felt in the van just in case National Theatre concrete rings louder than Edinburgh stone. Always trust a Clydeside carpenter's spare kit.",
                    "offscreen_activity": "Rests in Southwark with four spare rolls of Scottish acoustic wool felt packed inside his carpentry van ahead of Monday morning's Lyttelton check.",
                },
            ],
        },
        "screenplay_beat": {"script": script200},
        "player_handoff": {
            "active_dilemma": "After an unguarded Borough night honoring Offstage Parity cleanly, Monday morning brings both Day 5 of Imogen Adeyemi's peer integration and Claire's 8 AM Lyttelton acoustic measurement ahead of Tuesday's 18 dB Blind-Lens Test.",
            "prompt": "Cut nine hours and fifty minutes past the fade-to-black into crisp Monday morning, September 27, at 8:30 AM BST inside Julian and Simone's Southwark kitchen as Claire rings straight from Lyttelton with two live shocks.",
        },
    }

    return [(p197, beat197), (p198, beat198), (p199, beat199), (p200, beat200)]


def build_chunk_15_part_c() -> list[tuple[str, dict[str, Any]]]:
    """Beats 201-204: Morning Coffee and the Seam Without a Net, Eighteen Decibels: The Blind-Lens Test, Two Millimeters on the Lens, Eighty-Nine Point Seven on Forty-Fourth Street."""

    # =========================================================================
    # BEAT 201: Mon Sep 27, 2027 - 07:30:00Z (+9h 50m from Beat 200; 8:30 AM BST)
    # Southwark Brick Flat Kitchen, London (FADE IN post-intimacy morning reckoning).
    # Crisp morning light hits two mugs of coffee and the two brass keys.
    # Claire rings live on speaker from Lyttelton with two grounded shocks:
    # (1) Lyttelton's rear dress-circle cooling fans hum at 21.0 dB, three dB
    # ABOVE trg_blind_lens_acoustic_test_protocol's 18.0 dB termination line
    # unless Ewan MacAllister builds wool-lined Sitka spruce acoustic baffles
    # overnight! (2) Imogen Adeyemi and Callum Reid still hit a 3-second timing
    # jam in Winter Quarters Act Two on Day 5, testing whether Julian keeps his
    # boots off the spruce through Day 10!
    # =========================================================================
    p201 = (
        "Cutting nine hours and fifty minutes past the fade-to-black into crisp Monday dawn, September 27, "
        "at 8:30 AM BST inside our sunlit Southwark kitchen beside two steaming coffee mugs and our two "
        "brass house keys on the oak counter, I power my phone back on straight into Claire's crisp "
        "stage-manager briefing from Lyttelton's rear dress circle. Listening beside Simone in her slate "
        "wool cardigan as Claire reports two live collisions ahead of tomorrow's Blind-Lens Test, first, "
        "that National Theatre's nineteen-seventies balcony cooling fans hum at twenty-one decibels, "
        "three full decibels above our eighteen-decibel termination line unless Ewan MacAllister lines "
        "custom Sitka spruce baffles with Scottish wool felt overnight, and second, that Imogen Adeyemi "
        "and Callum Reid are still colliding by three ugly seconds on Act Two's chair turn heading into "
        "Day Five, I refuse both shortcuts and directorial interference across the speaker: "
        '"Zero bending eighteen decibels down to twenty-one for convenience, Claire, or our Blind-Lens '
        "Protocol turns into rubber ink before Clive shoots frame one. Put Ewan MacAllister on speaker "
        "downstairs with his spare Scottish wool felt and Sitka spruce offcuts: if Clydeside carpentry "
        "brings Clive's rear-circle lenses cleanly below eighteen decibels by two PM tomorrow at full "
        "union scale, Tuesday's test runs fair; if it stays at twenty-one, we close the lid in daylight. "
        "And as for Imogen and Callum colliding by three seconds on Act Two, let them collide raw on Day "
        "Five and Day Six with zero notes from me. If Clive's glass sees a real rehearsal room instead of "
        'a polished brochure, that is the exact truth Daniel needs to witness."'
    )
    script201 = "\n".join([
        "INT. SOUTHWARK BRICK FLAT - KITCHEN - MORNING",
        "",
        "FADE IN.",
        "",
        "8:30 AM BST. Pale autumn sun strikes two steaming stoneware mugs and both brass house keys on the narrow oak counter. Simone leans steady in a slate wool cardigan beside Julian as Claire and Tessa Byrne crackle live on speaker from Lyttelton.",
        "",
        "CLAIRE (V.O.)",
        f"""Morning, you two; eight-thirty sound check at Lyttelton just handed us two honest headaches before ten o'clock call. First: Clive Henshaw's acoustic engineer put our sound meter beside the rear dress-circle rail, and National Theatre's cooling vents plus camera fans hum at twenty-one-point-zero decibels! Three full decibels over Tuesday's eighteen-decibel ceiling! {sc("W", "location", "loc_lyttelton_stage", 50, {"atmosphere": "acoustic_21db_warning_ahead_of_tuesday_18db_blind_lens_test"}, "Claire measured Lyttelton rear dress-circle ambient hardware noise at 21.0 dB, 3 dB above the 18.0 dB termination limit")}""",
        "",
        "TESSA (V.O.)",
        "And second, Julian: Ewan MacAllister is already standing down in the loading dock swearing four rolls of leftover Edinburgh wool felt and Sitka spruce offcuts can baffle both housings under sixteen decibels overnight, provided Martha authorizes twelve hundred pounds of union overnight carpentry. Meanwhile Imogen and Callum still jammed by three full seconds on Friday's Winter Quarters chair turn; Day Five starts in ninety minutes.",
        "",
        "Simone pours hot coffee neat into her travel flask, dry amusement warming her bright morning eyes.",
        "",
        "SIMONE",
        "Twelve hundred pounds for Ewan to quiet London concrete with Scottish wool felt? Worth every penny so nobody can accuse Daniel of rigging an impossible decibel trap. And Julian, remember Naomi's warning from Chicago last night: keep your boots off that timber while Callum and Imogen fight out those three seconds.",
        "",
        "JULIAN",
        "Zero bending eighteen decibels down to twenty-one for convenience, Claire, or our Blind-Lens Protocol turns into rubber ink before Clive shoots frame one. Put Ewan MacAllister on speaker downstairs with his spare Scottish wool felt and Sitka spruce offcuts: if Clydeside carpentry brings Clive's rear-circle lenses cleanly below eighteen decibels by two PM tomorrow at full union scale, Tuesday's test runs fair; if it stays at twenty-one, we close the lid in daylight. And as for Imogen and Callum colliding by three seconds on Act Two, let them collide raw on Day Five and Day Six with zero notes from me. If Clive's glass sees a real rehearsal room instead of a polished brochure, that is the exact truth Daniel needs to witness.",
        "",
        "CLAIRE (V.O.)",
        "Logged clean, Julian: Ewan starts cutting Sitka spruce acoustic boxes at nine AM sharp, Priya Subramanian brings an independent Equity sound meter at two-thirty tomorrow, and Imogen already walked through the stage door carrying two Yorkshire teabags and looking ready to fight Callum over page seventy-two. See you both at ten.",
        "",
        "Simone slips her dark coat off the peg and taps Julian's cheek once briskly.",
        "",
        "SIMONE",
        "Ten-minute walk over Southwark Bridge. Let us go watch five actors break a seam in front of an honest carpenter.",
    ])

    beat201 = {
        "turn_metadata": {
            "beat_id": 201,
            "scene_title": "Morning Coffee and the Seam Without a Net",
            "location_id": "loc_southwark_flat",
            "in_world_timestamp": "2027-09-27T07:30:00Z",
            "in_world_day_label": "Monday, Sep 27, 2027 | 8:30 AM BST",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 50 minutes",
            "calendar_check": "Advances monotonically +9h 50m from Beat 200 (Sun Sep 26 21:40:00Z -> Mon Sep 27 07:30:00Z; Monday 8:30 AM BST). 16 days remain on 45-day broadcast clock.",
            "why_cut_here": "Cuts crisply out of Beat 200's fade-to-black straight into two grounded, technical Monday complications (21.0 dB rear-circle cooling vents vs. 18.0 dB cutoff + Imogen/Callum's unresolved 3-second seam clash), tying Ewan MacAllister's Scottish wool felt directly into Tuesday's Midpoint collision.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire and Tessa need clear authority on whether to enforce 18.0 dB rigidly and fund Ewan's overnight timber baffles; Simone wants Julian to keep his hands off Imogen and Callum's 3-second clash.",
                    "what_if_they_fail": "Bending the 18 dB rule ruins trust with Daniel and Priya; intervening onstage breaks trg_five_seat_repertory_equal_cast_pact.",
                    "why_now": "Monday 8:30 AM, 30 hours before Tuesday's 3:00 PM Blind-Lens Acoustic Test.",
                },
                "value_charge_flip": "tuesday_test_viability: assumed_ready -> threatened_by_21db_concrete_acoustics_and_unresolved_seam",
                "active_opposition_and_clock": "30 hours to Tue Sep 28 3:00 PM test; Day 5 of 10 peer integration; 16 days to Oct 13 broadcast cutoff.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Real physical acoustics (21 dB fans) and real actor friction (Imogen/Callum's 3-second jam) refuse to bend for tidy schedules. SHOULD: Enforce 18.0 dB strictly via union carpentry AND let Clive film an unpolished, real rehearsal collision tomorrow.",
            "pressure_and_dilemma": "Putting Clive's live lenses on an unresolved Act Two seam risks exposing raw friction straight to Thames Broadcast, OR proving live theater's unscripted fire cannot be faked.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Clean morning handoff out of Offstage Parity back into daylight South Bank craft without leftover armor.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "£1,200 overnight union carpentry budget logged openly rather than hidden off-books.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "17 days to Oct 14 opening; Imogen and Callum's 3-second jam must break open organically.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "16 days left on the 45-day clock; Priya brings an independent Equity decibel meter Tuesday.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "Day 5 of 10: Julian honors zero-floor-intervention strictly even with Imogen and Callum 3 seconds out of sync.",
                },
                {
                    "trigger_id": "trg_blind_lens_acoustic_test_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_clive", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_priya", "npc_martha", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "21.0 dB ambient reading threatens automatic termination unless Ewan's wool-lined spruce baffles drop noise strictly under 18.0 dB before 3 PM Tuesday.",
                },
            ],
            "who_knows_what": {
                "npc_claire": {
                    "knows": [
                        "Julian refused to relax the 18.0 dB ceiling and authorized Ewan MacAllister's overnight wool-lined spruce baffles",
                        "Imogen Adeyemi arrived early ready to tackle her 3-second Act Two clash with Callum",
                    ],
                    "falsely_believes": [
                        "If Ewan brings hardware noise under 18.0 dB, Clive Henshaw will keep both lenses completely untouched during the 25-minute run",
                    ],
                    "hides": [
                        "Quiet satisfaction seeing Ewan's leftover Edinburgh wool felt save London's concrete acoustics",
                    ],
                    "must_not_know": [
                        "That Clive Henshaw's documentary reflex will slip 2 millimeters onto Lens Two's focus ring during Simone's silence tomorrow afternoon",
                    ],
                    "nested_tom": [
                        "Claire believes Priya Subramanian is going to inspect every single cable and tally light tomorrow like a forensic detective",
                    ],
                },
            },
            "cause_and_effect": "Claire's 8 AM sound check catches Lyttelton's 21.0 dB cooling vents colliding with the 18.0 dB ceiling while Imogen and Callum remain 3 seconds jammed -> Because of that, Julian holds 18.0 dB rigid via Ewan's wool-lined spruce baffles and refuses to intervene onstage -> Irreversible consequence: Tuesday's Midpoint Blind-Lens Test becomes a pure, high-wire collision between raw unfinished actor fire and Clive Henshaw's lenses.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Lingers dreamily in bed ignoring the phone call.",
                    "original_chosen_reaction": "Pours coffee cleanly into her travel flask in a slate wool cardigan, backs Ewan's £1,200 Scottish wool baffle immediately, and holds Julian cleanly to Naomi's Chicago hands-off warning.",
                    "new_light_reframe": "Exemplifies HBO's 50% fade-to-black contrast: deep unguarded intimacy at night snaps straight into sharp, adult, peer-level rigor at dawn.",
                    "voice_fingerprint_check": "Crisp morning Simone cadence ('Worth every penny so nobody can accuse Daniel of rigging an impossible decibel trap').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear, rested morning sharpness after an unguarded night, zero impulse to bend rules or step onto Ewan's spruce.",
                    "whole_life_pressure": "Ten-minute brisk walk across Southwark Bridge to Lyttelton before 10 AM call.",
                    "sensory_perceptions": {
                        "sight": "Pale autumn sunlight glinting off Beat 64's brass key beside their Borough key on the oak counter.",
                        "hearing": "Claire's clipped, crisp voice over speakerphone from South Bank.",
                        "touch_and_kinesthetics": "Warm stoneware mug in his palm and Simone's brisk touch along his cheek.",
                        "smell": "Fresh dark roast coffee and cool river breeze from the cracked window.",
                        "taste": "Strong black coffee.",
                    },
                    "triggered_memories": ["Beat 182 Ewan slipping wool felt under Edinburgh spruce joists to warm the horseshoe."],
                    "emotions": {
                        "surface_emotion": "rested_unsentimental_clarity",
                        "hidden_underlying_emotion": "quiet_excitement_to_watch_imogen_and_callum_crack_their_seam_raw",
                    },
                    "needs": ["Let Ewan solve 18 dB honestly and keep his own boots off the wood through Tuesday's test"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded warmth from last night powering brisk morning readiness for Day 5 on Scottish spruce.",
                    "whole_life_pressure": "Ninety minutes before facing Imogen Adeyemi and Callum Reid on page seventy-two.",
                    "sensory_perceptions": {
                        "sight": "Julian calm and fully rested across the narrow kitchen counter.",
                        "hearing": "Tessa praising Ewan MacAllister's Scottish wool felt on speaker.",
                        "touch_and_kinesthetics": "Soft warmth of her slate cardigan and cool metal of her travel flask.",
                        "smell": "Black coffee and fresh autumn rain clearing off Borough Market.",
                        "taste": "Rich coffee.",
                    },
                    "triggered_memories": ["Beat 62 dawn coffee on Grove Street laying cards cleanly on the counter."],
                    "emotions": {
                        "surface_emotion": "brisk_affectionate_focus",
                        "hidden_underlying_emotion": "deep_steadiness_carrying_last_nights_quiet_into_a_hard_week",
                    },
                    "needs": ["Get to Lyttelton by 9:45 AM and help Rafael, Hannah, Callum, and Imogen unlock Act Two before tomorrow's lenses switch on"],
                    "intentions": "Walk across Southwark Bridge beside Julian and step cleanly onto white spike tape at 10 AM.",
                    "internal_monologue": "Ewan baffling concrete with Scottish wool felt and Imogen already waiting with two teabags. Tomorrow afternoon we find out whether glass can actually stay invisible.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ewan",
                    "entity_type": "human",
                    "unconscious_effects": "Delighted Clydeside craftsman's glee beating 1970s London acoustics with Scottish spruce and sheep's wool.",
                    "whole_life_pressure": "Twenty-eight hours to mill, glue, and bolt two custom acoustic lens housings at the rear dress circle.",
                    "sensory_perceptions": {
                        "sight": "Thick grey Scottish wool felt stapled inside kiln-dried Sitka spruce baffle boxes.",
                        "hearing": "Band saw humming clean down in National Theatre's carpenter shop.",
                        "touch_and_kinesthetics": "Fine spruce dust coating his flannel cuffs.",
                        "smell": "Resinous wood, sheep's wool, and strong glue.",
                        "taste": "Builders' tea.",
                    },
                    "triggered_memories": ["Beat 167 lecturing Daniel on Sitka spruce and brass bushings in Leith."],
                    "emotions": {
                        "surface_emotion": "gruff_inventive_triumph",
                        "hidden_underlying_emotion": "quiet_pride_making_sure_london_plays_by_honest_decibels",
                    },
                    "needs": ["Drop Clive's twin lenses cleanly below 16 decibels before Priya Subramanian's meter check tomorrow at 2:30 PM"],
                    "intentions": "Work through the evening with two union carpenters until the Lyttelton dress circle runs whisper-quiet.",
                    "internal_monologue": "Twenty-one decibels? Give me four sheets of Scottish felt and two Sitka boxes and Priya's meter will read under sixteen before tea tomorrow.",
                    "offscreen_activity": "Builds custom wool-lined Sitka spruce acoustic camera baffles in National Theatre's carpentry shop to bring Lyttelton's rear dress circle under 18.0 dB.",
                },
            ],
        },
        "screenplay_beat": {"script": script201},
        "player_handoff": {
            "active_dilemma": "Ewan MacAllister races overnight to drop Lyttelton's rear dress circle under 18.0 dB while Imogen and Callum wrestle their 3-second seam clash heading straight into Tuesday's 3:00 PM Blind-Lens Test.",
            "prompt": "Advance thirty hours and thirty minutes to Tuesday afternoon, September 28, at 3:00 PM BST inside the darkened Lyttelton auditorium and rear dress-circle booth as trg_blind_lens_acoustic_test_protocol and trg_five_seat_repertory_equal_cast_pact collide live.",
        },
    }

    # =========================================================================
    # BEAT 202: Tue Sep 28, 2027 - 14:00:00Z (+30h 30m from Beat 201; 3:00 PM BST / 10:00 AM EDT)
    # National Theatre South Bank, Lyttelton Stage & Rear Dress-Circle Booth.
    # MIDPOINT SETPIECE & LIVE MULTI-TRIGGER COLLISION!
    # Ewan's wool-lined Sitka spruce baffles pass Priya's independent sound meter
    # at 15.4 dB! Both trg_five_seat_repertory_equal_cast_pact (Day 6, Julian
    # strictly silent in Row Four!) AND trg_blind_lens_acoustic_test_protocol
    # fire simultaneously! For 18 breathtaking minutes, Imogen Adeyemi and Callum
    # Reid smash their 3-second jam wide open into a ferocious, wholly original
    # seam, neither Simone nor Naomi! THEN at minute 18, during Daniel's
    # registered eight-second silence, Clive Henshaw's documentary reflex slips:
    # he nudges Lens Two's motorized slow-focus ring TWO MILLIMETERS tighter onto
    # Simone's eyes! Daniel catches the live shift on the dark booth monitor and
    # slams the booth intercom mute hard!
    # =========================================================================
    p202 = (
        "Thirty hours and thirty minutes later on Tuesday afternoon, September 28, at 3:00 PM BST inside "
        "the darkened Lyttelton auditorium where Priya Subramanian's independent Equity sound meter just "
        "certified Ewan MacAllister's wool-lined Sitka spruce camera baffles at fifteen-point-four "
        "decibels, two-point-six decibels clear of our eighteen-decibel wall, I sit completely silent "
        "in Row Four beside Beat One-Twenty-Four's closed stitched notebook as Claire calls places for "
        "our unedited twenty-five-minute Blind-Lens Acoustic Test. Up in the dark rear dress-circle booth "
        "beside Gareth Price, Priya, and Martha live from Manhattan on mute monitor, Daniel watches Clive "
        "Henshaw's twin locked lenses while downstairs on raw spruce Imogen Adeyemi and Callum Reid smash "
        "their three-second jam wide open into a fierce, razor-fast Manchester-Glasgow collision that "
        "pulls Simone, Rafael, and Hannah straight into eight seconds of scorching silence. Right at "
        "minute eighteen, as the auditorium holds dead still, a tiny amber focus indicator ticks on "
        "Clive's rear booth console, Clive's thumb subtly nudging Lens Two's slow optical focus two "
        "millimeters tighter onto Simone's eyes, and Daniel's palm slaps the booth rail hard, cutting "
        "straight over house talkback as work-lights snap full! Holding Row Four calm as all five actors "
        "freeze on Scottish spruce looking up toward the glass, I lock the unedited playback tape on "
        "Equity record before anyone erases a frame: "
        '"Hold every single frame on that hard drive right where it stopped, Claire and Gareth: nobody '
        "touches a rewind or delete key! Down here on Scottish spruce, Imogen and Callum just shattered "
        "their three-second seam wide open without one note from Row Four, and none of the five actors "
        "glanced at glass once. Up in that dark booth, Daniel just caught something on Lens Two at "
        "minute eighteen. Bring the unedited twenty-five-minute playback straight onto our stage screen "
        'in ten minutes, Clive and Priya; everybody in this company sees both lenses together in broad daylight."'
    )
    script202 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON STAGE & REAR BOOTH - AFTERNOON",
        "",
        "3:00 PM BST. House darkened. Ewan's wool-lined Sitka spruce boxes silence two matte rear-circle lenses. In Row Four, Julian sits silent beside Beat 124's closed notebook. Onstage, Imogen pivots half a beat sharp past Callum's sideways chair into Simone, Rafael, and Hannah's breathless eight-second silence.",
        "",
        "PRIYA (OVER BOOTH MIC)",
        f"""Three-oh-one PM Equity acoustic audit certified: fifteen-point-four decibels inside the empty stalls, clearing eighteen-point-zero cleanly thanks to Ewan MacAllister's wool baffles. Zero floor cranes, zero stalls blocked, unedited test rolling. {sc("N", "rule_or_effect", "trg_blind_lens_acoustic_test_protocol", 75, {"activation_status": "firing", "intensity_level": "15_4db_certified_live_unedited_25_minute_test_rolling"}, "Ewan's wool-lined spruce baffles certified 15.4 dB, firing trg_blind_lens_acoustic_test_protocol live alongside Day 6 peer integration", trigger_id="trg_blind_lens_acoustic_test_protocol")}""",
        "",
        "Eighteen minutes in, Imogen's razor-fast delivery locks seamlessly with Callum's turned chair, igniting an electric eight-second silence across raw spruce. Up inside the dark rear booth, Clive's thumb gently nudges Lens Two's slow focus dial two millimeters tighter onto Simone's face. Daniel lunges forward, slapping the booth talkback button sharp.",
        "",
        "DANIEL (OVER MIC)",
        f"""STOP! Work-lights full, Claire! Minute eighteen, second forty-two, log it verbatim, Gareth and Priya! Clive Henshaw just pushed Lens Two's focus ring two millimeters tighter into Simone's eyes straight across my registered eight-second pause! {sc("M", "person_or_agent", "npc_daniel", 75, {"emotional": "skeptical_steel_watchfulness -> incandescent_caught_red_handed_vindication", "knowledge_gained": "Caught Clive Henshaw subtly nudging Lens Two's focus ring 2mm tighter onto Simone's eyes during the 8-second silence"}, "Daniel caught Clive Henshaw nudging Lens Two's optical focus 2mm tighter onto Simone's eyes at minute 18:42")}""",
        "",
        "Overhead work-lamps flood pale spruce. Onstage, five actors halt in stunned quiet, staring up toward the rear circle.",
        "",
        "CLIVE (OVER MIC)",
        f"""Hold on, Daniel, stop shouting! I did not cut, I did not zoom a lens crane, I adjusted optical depth two millimeters so the back row could read Simone's breathing! That is framing, not vandalism! {sc("M", "person_or_agent", "npc_clive", 50, {"emotional": "bristling_craft_conviction -> defensive_caught_off_guard_pride"}, "Clive Henshaw defended his instinctive 2mm focus pull as framing rather than an editorial cut")}""",
        "",
        "IMOGEN",
        "Wait a bloody second, Daniel! Did you even watch what Callum and I just found down here before you hit that red switch?! Neither of us knew a camera existed for eighteen solid minutes!",
        "",
        "CALLUM",
        "She is right, Daniel: that seam just cracked clean open for the first time since August! What the hell actually happened up there?",
        "",
        "JULIAN",
        "Hold every single frame on that hard drive right where it stopped, Claire and Gareth: nobody touches a rewind or delete key! Down here on Scottish spruce, Imogen and Callum just shattered their three-second seam wide open without one note from Row Four, and none of the five actors glanced at glass once. Up in that dark booth, Daniel just caught something on Lens Two at minute eighteen. Bring the unedited twenty-five-minute playback straight onto our stage screen in ten minutes, Clive and Priya; everybody in this company sees both lenses together in broad daylight.",
        "",
        "SIMONE",
        "Put both lenses side by side on the wide screen, Clive. Nobody hides a single millimeter in the dark.",
    ])

    beat202 = {
        "turn_metadata": {
            "beat_id": 202,
            "scene_title": "Eighteen Decibels: The Blind-Lens Test",
            "location_id": "loc_lyttelton_stage",
            "in_world_timestamp": "2027-09-28T14:00:00Z",
            "in_world_day_label": "Tuesday, Sep 28, 2027 | 3:00 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "30 hours 30 minutes",
            "calendar_check": "Advances monotonically +30h 30m from Beat 201 (Mon Sep 27 07:30:00Z -> Tue Sep 28 14:00:00Z; Tuesday 3:00 PM BST). 15 days remain on 45-day broadcast clock.",
            "why_cut_here": "Delivers Season 4 Act I's explosive Midpoint collision: Ewan's wool baffles clear 15.4 dB cleanly and Imogen + Callum shatter their 3-second seam wide open without noticing cameras ONCE, YET Clive's instinctive 2mm optical focus pull onto Simone's eyes triggers Daniel's booth shutdown, forcing a side-by-side daylight playback in Beat 203!",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Daniel wants the 2mm focus pull recognized as an automatic protocol breach killing £450K; Imogen and Clive want the room to see that the live performance actually stayed untouched for 18 scorching minutes.",
                    "what_if_they_fail": "Hasty suppression of playback either hides a real lens boundary breach or destroys a genuine regional-cinema breakthrough without seeing the evidence.",
                    "why_now": "Minute 18:42 of the single binding Blind-Lens Test; 15 days left on the 45-day broadcast clock.",
                },
                "value_charge_flip": "blind_lens_test: breathtaking_15_4db_success -> ruptured_by_2mm_optical_breach",
                "active_opposition_and_clock": "15 days to Oct 13 broadcast cutoff; Thames Broadcast's commercial lawyers poised to send an ultimatum; Day 6 of 10 peer integration.",
                "someone_behaves_badly": "Clive Henshaw breaks the hands-off fixed-lens agreement instinctively by pulling Lens Two 2mm tighter onto Simone's eyes, then snaps defensively calling it framing rather than intrusion.",
            },
            "core_problem": "IS: Both halves of the room just got proven right in the exact same eighteen minutes, actors forgot the 15.4 dB lenses completely AND a film director's unconscious hand still reached for a 2mm close-up during Daniel's silence. SHOULD: Watch both unedited lenses side by side in daylight before deciding.",
            "pressure_and_dilemma": "Technically, Clive's 2mm pull activates trg_blind_lens_acoustic_test_protocol's termination trigger UNLESS the entire company unanimously amends it, and right now Imogen, Simone, and Daniel are looking at two completely different truths on the same hard drive.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone's face was the exact target of Clive's 2mm focus pull, making her daylight judgment in Beat 203 decisive.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Martha watches stunned from Manhattan as her £450K endowment lifeline nearly detonates at minute 18:42.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Imogen and Callum's Act Two breakthrough proves South Bank's five-lead ensemble can match Duke of York's head-on.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Collides live with trg_blind_lens_acoustic_test_protocol as Daniel cites Clive's 2mm pull for automatic termination.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "Day 6 of 10: Julian stayed silent in Row Four as Imogen and Callum cracked their 3-second seam wide open organically.",
                },
                {
                    "trigger_id": "trg_blind_lens_acoustic_test_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_clive", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_priya", "npc_martha", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "15.4 dB cleared cleanly, yet Clive's 2mm optical focus nudge onto Simone triggers Daniel's live stop and forces immediate daylight playback review.",
                },
            ],
            "who_knows_what": {
                "npc_clive": {
                    "knows": [
                        "Ewan's baffles dropped ambient noise to 15.4 dB and none of the five actors glanced at glass for 18 minutes",
                        "Daniel caught his 2mm focus pull on Lens Two instantly and halted the run",
                    ],
                    "falsely_believes": [
                        "Once everyone sees how breathtaking Lens Two looks on Simone's face, they will forgive a 2mm optical shift",
                    ],
                    "hides": [
                        "Sinking realization that his thumb moved almost automatically out of twenty years of film habit without asking permission",
                    ],
                    "must_not_know": [
                        "That Priya Subramanian's phone is about to buzz at 3:55 PM with Thames Broadcast's managing director slamming down a flat-fee 72-hour ultimatum",
                    ],
                    "nested_tom": [
                        "Clive believes Simone will recognize the sheer honesty of his wide Lens One frame even if she hates his 2mm nudge on Lens Two",
                    ],
                },
            },
            "cause_and_effect": "Ewan's baffles clear 15.4 dB and Imogen + Callum shatter their Act Two seam live -> Because of that, Clive's documentary reflex pulls Lens Two 2mm tighter onto Simone's silence and Daniel halts the test -> Irreversible consequence: the entire Co-Op must now watch both unedited lenses side by side in daylight, setting up Beat 203's razor-sharp reversal.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clive",
                    "obvious_cliche_reaction": "Maliciously sneaks a hidden camera onto the stage floor.",
                    "original_chosen_reaction": "Respects the 15.4 dB rail completely, yet unconsciously nudges Lens Two's focus ring 2mm tighter out of deeply ingrained film instinct, making the artistic collision hauntingly human.",
                    "new_light_reframe": "Mirrors Julian's own Beat 90 Entry 02-B blink slip cleanly, proving subtle control impulses live inside craft habits, not just villains.",
                    "voice_fingerprint_check": "Defensive, passionate filmmaker cadence ('I adjusted optical depth two millimeters so the back row could read Simone's breathing!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Electric flash of recognition, Clive's 2mm thumb reflex is the exact film equivalent of his own Beat 90 blink slip!",
                    "whole_life_pressure": "Ten minutes to load both unedited camera drives onto the Lyttelton screen before tempers harden.",
                    "sensory_perceptions": {
                        "sight": "Imogen and Callum flushed and stunned on pale Scottish spruce beneath snapping work-lamps.",
                        "hearing": "Daniel's sharp shout echoing off concrete rear walls.",
                        "touch_and_kinesthetics": "Beat 124's stitched notebook steady against his thigh.",
                        "smell": "Warm spruce and electrical ozone from sudden full lamps.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Beat 90 catching his own Donmar reflex slip out ('Hold your blink across that comma') before Hannah pulled the cord."],
                    "emotions": {
                        "surface_emotion": "razor_calm_evidentiary_command",
                        "hidden_underlying_emotion": "astonished_fascination_seeing_his_own_beat_90_ghost_inside_a_camera_lens",
                    },
                    "needs": ["Put both Lens One and Lens Two side by side on screen in ten minutes so truth beats rhetoric"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_imogen",
                    "entity_type": "human",
                    "unconscious_effects": "Exhilarated adrenaline colliding hard with irritation at Daniel cutting right as she and Callum hit pure gold.",
                    "whole_life_pressure": "Four days left on her 10-day peer integration clock before full dress runs.",
                    "sensory_perceptions": {
                        "sight": "Callum looking back at her with wide, unmistakable partner respect for the first time.",
                        "hearing": "Daniel and Clive arguing sharp through the overhead booth speaker.",
                        "touch_and_kinesthetics": "Warmth racing through her shoulders after cracking the Act Two tempo.",
                        "smell": "Sitka spruce and warm tungsten.",
                        "taste": "Clean sweat.",
                    },
                    "triggered_memories": ["Breaking open a stuck scene in Manchester five years ago and feeling the whole room inhale together."],
                    "emotions": {
                        "surface_emotion": "fired_up_protective_impatience",
                        "hidden_underlying_emotion": "thrilled_certainty_that_she_and_callum_just_found_their_real_play",
                    },
                    "needs": ["See both unedited lenses on screen in ten minutes and make sure nobody throws away regional cinema without looking honestly"],
                    "intentions": "Stand beside Simone and Callum when the playback lights up the spruce.",
                    "internal_monologue": "Eighteen solid minutes and I completely forgot there was glass in the back row! Let us see what Daniel actually caught on Lens Two before anybody torches four hundred cinemas.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Stomach dropping hard watching Daniel halt the broadcast test over Manhattan speaker while her Tuesday box-office tally sits flat.",
                    "whole_life_pressure": "A fierce late-September New York transit storm just stalled Tuesday walk-up tickets on Forty-Fourth Street.",
                    "sensory_perceptions": {
                        "sight": "Lyttelton's work-lights snapping bright on her mezzanine laptop screen.",
                        "hearing": "Rain hammering Forty-Fourth Street marquee steel outside.",
                        "touch_and_kinesthetics": "Cold brass edge of her fountain pen gripped tight.",
                        "smell": "Damp lobby carpet and stale office coffee.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Beat 166 reading Ronald Weiss's Cross-Default fax Monday morning."],
                    "emotions": {
                        "surface_emotion": "grim_white_knuckled_tension",
                        "hidden_underlying_emotion": "growing_dread_that_broadway_is_going_to_slip_under_90_percent_by_friday",
                    },
                    "needs": ["Pray Julian keeps the £450K bid alive after the 4:10 PM playback review"],
                    "intentions": "Stay locked on the London feed while watching St. Mark's Tuesday night drop count.",
                    "internal_monologue": "Two millimeters on a focus ring and Daniel hits the kill switch while a nor'easter dumps rain on Forty-Fourth Street. Please hold that room together, Julian.",
                    "offscreen_activity": "Monitors Lyttelton's playback break live from St. Mark's mezzanine as a Manhattan transit storm threatens Week 39 walk-up sales.",
                },
            ],
        },
        "screenplay_beat": {"script": script202},
        "player_handoff": {
            "active_dilemma": "Clive's wool-baffled lenses cleared 15.4 dB and Imogen + Callum broke open Act Two cleanly, yet Clive's instinctive 2mm focus pull onto Simone's silence triggered Daniel's stop; both lenses go onto the stage screen in ten minutes.",
            "prompt": "Advance one hour and ten minutes past playback review to 4:10 PM BST inside Lyttelton as both unedited frames split the room, Clive proposes Ewan's welded brass focus-lock pins, and Priya receives Thames Broadcast's sudden 72-hour ultimatum.",
        },
    }

    # =========================================================================
    # BEAT 203: Tue Sep 28, 2027 - 15:10:00Z (+1h 10m from Beat 202; 4:10 PM BST)
    # National Theatre South Bank, Lyttelton Stage & Stalls.
    # REVERSAL & BEAT 90 CALLBACK!
    # Unedited split-screen playback just finished before the entire Co-Op:
    # (1) Daniel nails Lens Two cold using Beat 90's Entry 02-B ("Tell an actor
    # to hold her blink, or push a 50mm lens two millimeters into her eyelashes,
    # Clive, same directorial thumb on the pulse!").
    # (2) Yet Simone goes dead quiet staring at WIDE LENS ONE (fixed 35mm, zero
    # close-up, whole Sitka spruce room visible): it captured Imogen and Callum's
    # breakthrough with devastating austere honesty!
    # (3) Clive owns his 2mm reflex cleanly like Julian owned Entry 02-B, proposing
    # Ewan MacAllister weld physical BRASS FOCUS-LOCK PINS onto ONE wide 35mm lens
    # so NO human hand can zoom or rack-focus a single millimeter live!
    # (4) PLOT BOMB: Priya Subramanian reads a 3:55 PM email from Thames Broadcast's
    # managing director REFUSING perpetual global streaming residuals, offering
    # £450,000 flat fee + 90-second trailer with a 72-hour ultimatum (Fri Oct 1 /
    # Tue Oct 5 hard close) OR they move the cinema slot across Waterloo Bridge to
    # Alistair Finch's Hargrave!
    # =========================================================================
    p203 = (
        "One hour and ten minutes later at 4:10 PM BST inside Lyttelton's quiet stalls after all of us "
        "watched both unedited lenses side by side on the wide stage screen, the room fractures into two "
        "unmistakable truths at once: Daniel nails Lens Two's two-millimeter pull straight to Beat "
        "Ninety's Entry Zero-Two-B, telling Clive that pushing fifty-millimeter glass into Simone's "
        "eyelashes is the exact same directorial thumb on the pulse as telling Hannah to hold a blink, "
        "YET Simone stands dead still pointing at Lens One's unmoved wide thirty-five-millimeter frame "
        "where Imogen Adeyemi and Callum Reid's whole Sitka spruce room breathed with stark, devastating "
        "honesty. Just as Clive Henshaw owns his two-millimeter reflex cleanly and asks Ewan MacAllister "
        "to machine physical brass lock pins immobilizing one wide lens forever so no hand can ever zoom "
        "a millimeter live, Priya Subramanian lifts her glowing screen with a brutal three-fifty-five PM "
        "email from Thames Broadcast's managing director: they just REJECTED perpetual global streaming "
        "residuals outright, slamming down a seventy-two-hour ultimatum to take four hundred fifty "
        "thousand flat plus a ninety-second commercial trailer or watch them cross Waterloo Bridge to "
        "Alistair Finch. Looking from Ewan's brass pin idea straight to Priya's flashing email, I hold "
        "the whole room sharp: "
        '"Thank you for owning those two millimeters cleanly, Clive; in January I signed Entry Zero-Two-B '
        "on union paper for the exact same control reflex. Lens Two died the second a thumb touched the "
        "ring, while wide Lens One shook Simone silent. Ewan, machine two physical brass focus-lock pins "
        "tonight so zero glass ever zooms live. Now hear Thames Broadcast's ambush clearly, Martha and "
        "Priya: they waited until fifteen-point-four decibels worked, then shoved a flat buyout at us "
        "using Alistair Finch as a timer. Seventy-two hours starts now, Priya; pause our test amendment "
        'until Friday, and Clive, find out if Nordic Art-House even signed off on this bluff."'
    )
    script203 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON AUDITORIUM - LATE AFTERNOON",
        "",
        "4:10 PM BST. Split-screen playback freezes on two stark images: Lens Two tight on Simone's eyes; Lens One wide across Ewan's Sitka spruce. Daniel, Simone, Imogen, Callum, Rafael, Hannah, Clive, Priya, Tessa, Harriet, Gareth, and Julian face the screen while Martha listens on speaker.",
        "",
        "DANIEL",
        "Look at Frame Two! In January Julian got logged on Entry Zero-Two-B for telling Hannah to hold a blink across a comma. Pushing a fifty-millimeter lens two millimeters into Simone's eyelashes during an eight-second pause is the exact same directorial thumb! Under our Blind-Lens Protocol, four hundred fifty grand dies today!",
        "",
        "Simone walks three quiet steps down the aisle, pointing toward wide Frame One beside it.",
        "",
        "SIMONE",
        f"""You are one hundred percent right about Lens Two, Daniel; kill close-ups forever. Now look at wide Lens One where Clive never touched the ring once. Look at Imogen and Callum breathing across twenty feet of Scottish spruce. God help me, that wide unmoved frame did not steal one breath; it held the whole room honest. {sc("M", "person_or_agent", "npc_simone", 75, {"emotional": "piercing_artistic_interrogation -> stunned_unarmed_artistic_recognition", "cognitive_beliefs": "Realized a physically locked wide 35mm single-perspective frame preserves whole-room honesty without stealing an actor's face"}, "Simone recognized that unmoved wide Lens One honored live stage presence while condemning Lens Two's close-up intrusion")}""",
        "",
        "Clive exhales slow, looking straight at Daniel and Simone with zero vanity.",
        "",
        "CLIVE",
        f"""Daniel is right; my thumb slipped out of twenty years of film habit, and I hated seeing it on playback. Throw Lens Two in the Thames. Have Ewan MacAllister drill physical brass lock pins through ONE fixed wide thirty-five-millimeter lens so zero cameramen on earth can zoom a millimeter live! {sc("M", "person_or_agent", "npc_clive", 50, {"emotional": "defensive_caught_off_guard_pride -> humbled_radical_craft_commitment"}, "Clive Henshaw owned his 2mm focus slip cleanly and proposed physically pinning one wide 35mm lens with brass lock pins")}""",
        "",
        "Priya Subramanian steps sharply up from Row Six holding her lit phone toward Gareth and Martha's speaker.",
        "",
        "PRIYA",
        f"""Hold the brass pins! Email at three-fifty-five PM from Thames Broadcast's managing director: hearing Clive cleared fifteen-point-four decibels, they just REJECTED perpetual Equity UK and US global residuals outright! Take four hundred fifty thousand flat plus a ninety-second trailer within seventy-two hours, or they move across Waterloo Bridge to Alistair Finch! {sc("W", "group_or_faction", "grp_production_equity", 75, {"alert_level": "thames_broadcast_72h_flat_fee_ultimatum_threatening_to_jump_to_alistair_finch"}, "Thames Broadcast rejected perpetual residuals outright and issued a 72-hour ultimatum threatening to move to Alistair Finch's Hargrave")}""",
        "",
        "JULIAN",
        "Thank you for owning those two millimeters cleanly, Clive; in January I signed Entry Zero-Two-B on union paper for the exact same control reflex. Lens Two died the second a thumb touched the ring, while wide Lens One shook Simone silent. Ewan, machine two physical brass focus-lock pins tonight so zero glass ever zooms live. Now hear Thames Broadcast's ambush clearly, Martha and Priya: they waited until fifteen-point-four decibels worked, then shoved a flat buyout at us using Alistair Finch as a timer. Seventy-two hours starts now, Priya; pause our test amendment until Friday, and Clive, find out if Nordic Art-House even signed off on this bluff.",
        "",
        "CLIVE",
        "Hell no they did not! Give me forty-eight hours to ring Copenhagen and Stockholm myself!",
    ])

    beat203 = {
        "turn_metadata": {
            "beat_id": 203,
            "scene_title": "Two Millimeters on the Lens",
            "location_id": "loc_lyttelton_stage",
            "in_world_timestamp": "2027-09-28T15:10:00Z",
            "in_world_day_label": "Tuesday, Sep 28, 2027 | 4:10 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 10 minutes",
            "calendar_check": "Advances monotonically +1h 10m from Beat 202 (Tue Sep 28 14:00:00Z -> Tue Sep 28 15:10:00Z; Tuesday 4:10 PM BST). 15 days remain on original broadcast clock, now compressed by Thames Broadcast's 72-hour ultimatum.",
            "why_cut_here": "Delivers a breathtaking triple reversal: (1) Daniel links Lens Two straight to Beat 90 Entry 02-B, (2) Simone discovers austere honesty inside wide Lens One while Clive proposes Ewan's physical brass focus-lock pins (haunting inversion of Beat 1's brass lighter!), and (3) Thames Broadcast ambushes them with a 72-hour flat-fee ultimatum driving Clive to break ranks and ring Nordic Art-House!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Thames Broadcast wants to force a flat-fee residual buyout in 72 hours using Alistair Finch as leverage; Julian wants Clive to break Nordic Art-House loose from Thames Broadcast's commercial lawyers.",
                    "what_if_they_fail": "Accepting flat-fee buyouts betrays Equity UK/US; rejecting leaves St. Mark exposed to Clause Four and potentially hands 400 cinemas to Finch.",
                    "why_now": "3:55 PM Tuesday email triggers a 72-hour cliff ending Friday Oct 1.",
                },
                "value_charge_flip": "artistic_breakthrough: wide_lens_revelation -> slammed_by_commercial_72h_residual_ultimatum",
                "active_opposition_and_clock": "72-hour Thames Broadcast flat-fee ultimatum (expires Fri Oct 1); Alistair Finch waiting across Waterloo Bridge; St. Mark running through a Manhattan transit storm.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Just when artists solved the craft dilemma honestly (physically brass-pinned single wide 35mm lens), commercial financiers weaponized Alistair Finch to strip perpetual actor and stage-manager residuals. SHOULD: Refuse residual surrender and split Nordic Art-House away from Thames Broadcast's buyout syndicate.",
            "pressure_and_dilemma": "Even if Clive splits Nordic Art-House loose, Nordic alone cannot match £450,000, and Friday brings St. Mark's storm-battered Week 39 box office!",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone reaches her own uncoerced artistic recognition on wide Lens One publicly in front of Daniel and Imogen.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Open-ledger union residual solidarity collides straight into Thames Broadcast's 72-hour flat-fee ambush.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Thames Broadcast threatens explicitly to move the autumn cinema slot across Waterloo Bridge to Alistair Finch's Hargrave.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Hard invariant (equal global residuals) directly attacked by Thames Broadcast's 72-hour flat-fee ultimatum.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "Imogen's wide-frame presence with Callum proved the five-seat cast works magnificently on Scottish spruce.",
                },
                {
                    "trigger_id": "trg_blind_lens_acoustic_test_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_clive", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_priya", "npc_martha", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Lens Two's 2mm breach triggers termination unless amended via Ewan's physical brass focus-lock pins on single wide Lens One; paused pending Friday's residual showdown.",
                },
            ],
            "who_knows_what": {
                "npc_priya": {
                    "knows": [
                        "Thames Broadcast's managing director rejected perpetual residuals and slammed down a 72-hour ultimatum threatening to jump to Alistair Finch",
                        "Clive Henshaw is breaking ranks to contact Nordic Art-House directly in Copenhagen and Stockholm",
                    ],
                    "falsely_believes": [
                        "Imogen Adeyemi might wobble on residuals because she championed £12 Manchester cinema tickets so fiercely last week",
                    ],
                    "hides": [
                        "Fierce respect watching Clive Henshaw turn against his own commercial paymasters over residual theft",
                    ],
                    "must_not_know": [
                        "That Imogen will shock Martha on Friday by backing Priya's Equity residual line even after St. Mark slips below 90.0%",
                    ],
                    "nested_tom": [
                        "Priya believes Martha Rosen is about to panic hard on Friday if St. Mark drops below Clause Four's floor",
                    ],
                },
            },
            "cause_and_effect": "Split-screen playback vindicates Daniel on Lens Two (Beat 90 callback) while astonishing Simone on unmoved wide Lens One -> Because of that, Clive proposes Ewan's physical brass focus-lock pins just as Thames Broadcast drops a 72-hour flat-fee ultimatum -> Irreversible consequence: Clive breaks ranks to call Nordic Art-House directly ahead of Friday's brutal Broadway box-office collision.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Stays stubbornly anti-camera to stay aligned with Daniel.",
                    "original_chosen_reaction": "Condemns Lens Two's 2mm close-up cleanly while admitting aloud that unmoved wide Lens One held Imogen and Callum's whole room completely honest.",
                    "new_light_reframe": "Shows genuine adult intellectual courage, changing her mind on empirical evidence without surrendering her boundary against intrusive close-ups.",
                    "voice_fingerprint_check": "Unmistakable Simone directness ('God help me, Daniel, that wide unmoved frame did not steal a single breath; it held the whole room honest').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, haunted irony appreciating Ewan machining brass lock pins to restrain a lens, the exact mirror image of Beat 1's brass lighter.",
                    "whole_life_pressure": "Seventy-two hours until Friday's ultimatum collides straight into Broadway's Week 39 tally.",
                    "sensory_perceptions": {
                        "sight": "Frozen wide Frame One glowing pale timber across Lyttelton's screen beside Priya's bright phone.",
                        "hearing": "Clive swearing hotly that Nordic Art-House never approved Thames Broadcast's ambush.",
                        "touch_and_kinesthetics": "Cool armrest of Row Four under his steady palm.",
                        "smell": "Warm projector heat and Sitka spruce.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 42 deeding tarnished brass to Actors' Equity forever, now brass locks glass instead of cueing breath."],
                    "emotions": {
                        "surface_emotion": "incisive_tactical_command",
                        "hidden_underlying_emotion": "fierce_admiration_watching_simone_and_clive_both_choose_honesty_over_pride",
                    },
                    "needs": ["Give Clive 48 hours with Nordic Art-House while holding Equity's residual line firm through Friday"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clive",
                    "entity_type": "human",
                    "unconscious_effects": "Burning anger at Thames Broadcast's lawyers using his honest acoustic test as bait for a flat-fee residual ambush.",
                    "whole_life_pressure": "Risking his own lucrative Thames Broadcast directing retainer by calling Nordic Art-House behind the managing director's back.",
                    "sensory_perceptions": {
                        "sight": "Wide Frame One still glowing quiet and stark across thirty feet of stage screen.",
                        "hearing": "Priya's clipped summary of the 3:55 PM ultimatum.",
                        "touch_and_kinesthetics": "Phone vibrating tight in his tweed coat pocket.",
                        "smell": "Dusty projection air and damp South Bank wool.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Katrin Lindstrom's producer telling him in August that this company refuses to bend for commercial syndicates."],
                    "emotions": {
                        "surface_emotion": "humbled_radical_craft_commitment",
                        "hidden_underlying_emotion": "fierce_determination_to_break_nordic_art_house_free_of_thames_broadcast",
                    },
                    "needs": ["Reach Nordic Art-House's Copenhagen board tonight before Thames Broadcast locks Alistair Finch"],
                    "intentions": "Step straight out onto the terrace and dial Copenhagen while Ewan drafts the brass focus-lock pin drawing.",
                    "internal_monologue": "They waited until my baffles hit fifteen-point-four decibels, then slammed down a flat-fee buyout using Alistair Finch as a gun. Fine, let us see how Thames Broadcast likes losing Nordic Art-House.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_greg",
                    "entity_type": "human",
                    "unconscious_effects": "Grave Manhattan steadiness watching New York's brutal Tuesday-through-Thursday transit storm hammer St. Mark's walk-up traffic.",
                    "whole_life_pressure": "Preparing a stark honest Week 39 advance projection for Friday afternoon's transatlantic boardroom link.",
                    "sensory_perceptions": {
                        "sight": "89.7% printed bold red on St. Mark's Friday mid-afternoon ticket tally.",
                        "hearing": "Subway disruption alerts chiming across West Forty-Fourth Street.",
                        "touch_and_kinesthetics": "Yellow Equity clipboard firm beneath his palm.",
                        "smell": "Wet Midtown wool and lobby espresso.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 166 stamping 89.6% Week 25 in black ink with zero fudge factors."],
                    "emotions": {
                        "surface_emotion": "unflinching_union_honesty",
                        "hidden_underlying_emotion": "deep_concern_for_martha_facing_clause_four_again_right_at_thames_ultimatum",
                    },
                    "needs": ["Deliver St. Mark's unvarnished 89.7% projection honestly Friday afternoon alongside Equity US's residual solidarity"],
                    "intentions": "Coordinate straight with Priya Subramanian so Equity US and Equity UK speak with one unbreakable voice Friday.",
                    "internal_monologue": "Eighty-nine-point-seven in a transit storm while Thames Broadcast waves four hundred fifty grand for a flat-fee buyout. Friday's room is going to test every spine in this Co-Op.",
                    "offscreen_activity": "Audits St. Mark's storm-battered Week 39 numbers (sliding to 89.7%) and aligns Equity US's residual position directly with Priya Subramanian ahead of Friday.",
                },
            ],
        },
        "screenplay_beat": {"script": script203},
        "player_handoff": {
            "active_dilemma": "Ewan MacAllister is machining physical brass focus-lock pins for one fixed wide 35mm lens and Clive is racing to split Nordic Art-House away from Thames Broadcast, right as Thames Broadcast's 72-hour ultimatum expires Friday and St. Mark's Week 39 storm numbers land from Manhattan.",
            "prompt": "Advance three days and two hours to Friday evening, October 1, at 6:30 PM BST (1:30 PM EDT) inside National Theatre's River Boardroom as St. Mark drops to 89.7% (Week 1 Clause Four Strike!) colliding directly with Thames Broadcast's flat-fee deadline.",
        },
    }

    # =========================================================================
    # BEAT 204: Fri Oct 1, 2027 - 17:30:00Z (+3d 2h 20m from Beat 203; 6:30 PM BST / 1:30 PM EDT)
    # National Theatre South Bank, River Boardroom (linked live to St. Mark NYC).
    # ALL-IS-LOST MULTI-TRIGGER COLLISION!
    # St. Mark Broadway drops to 89.7% projected Week 39 close after a brutal
    # New York transit storm, firing Clause Four Week One Strike (one more sub-90
    # week freezes Julian's and Martha's fees AND drains winter touring reserve)!
    # Martha Rosen explodes under genuine fiduciary terror demanding the company
    # sign Thames Broadcast's £450K flat-fee ultimatum before they hand 400 cinemas
    # to Alistair Finch. Priya holds Equity UK/US stone-cold. PLOT REVERSAL:
    # Imogen Adeyemi, who argued FOR £12 Manchester cinemas on Day One, shocks
    # Martha by siding fiercely WITH Priya against residual buyouts!
    # Meanwhile Clive sends a brief text from Copenhagen: Nordic Art-House's board
    # meets Monday morning, and Thames Broadcast reluctantly extends to Tuesday 5 PM
    # ONLY because Clive refused to deliver his baffles without Nordic sign-off!
    # =========================================================================
    p204 = (
        "Three days and two hours later on Friday evening, October 1, at 6:30 PM BST inside National "
        "Theatre's River Boardroom as dark Thames water reflects Waterloo lights, every active clock "
        "collides at once: on the wide Manhattan monitor, Greg Okafor certifies St. Mark's storm-battered "
        "Week Thirty-Nine projection at eighty-nine-point-seven percent, triggering Week One of Clause "
        "Four's automatic two-week fee freeze clock with zero cushion left if Week Forty misses ninety "
        "next Sunday. Instantly Martha Rosen snaps under real winter dread, slapping Thames Broadcast's "
        "four-hundred-fifty-thousand-pound flat-fee ultimatum against her screen and demanding we accept "
        "a reduced residual compromise right now before Monday hands four hundred cinemas to Alistair "
        "Finch, until Priya Subramanian holds both Equity unions stone-cold AND Imogen Adeyemi shocks "
        "the entire room by stepping straight beside Priya, declaring she will never sell out working "
        "actors' perpetual residuals just to put Manchester on screen. Reading Clive Henshaw's fresh "
        "Copenhagen text confirming Thames Broadcast grudgingly pushed its hard cutoff to Tuesday five "
        "PM because Clive refused to hand over his acoustic specs without Nordic Art-House's board vote, "
        "I lay our exact bare-knuckle truth across both cities: "
        '"Log Week Thirty-Nine at eighty-nine-point-seven percent cleanly, Greg: Week One below Clause '
        "Four stands in black ink, and nobody in this room mocks Martha Rosen's fear because she is "
        "staring down forty Broadway paycheques through a New York storm. Still, hear what Imogen "
        "Adeyemi just proved in daylight: the actress who fought hardest for twelve-pound Manchester "
        "tickets just refused a flat-fee buyout beside Priya Subramanian, Greg Okafor, and Gareth Price. "
        "We do NOT sell perpetual actor and stage-management residuals to save my director's fee from "
        "Clause Four, Martha, ever. We take Clive's ninety-six-hour extension through Tuesday five PM "
        "so Nordic Art-House votes Monday morning, Martha and Greg launch Nadia Osei's resident-cast "
        "profile plus full-price university guild blocks to lift St. Mark past ninety next Sunday, and "
        'Sunday afternoon our five leads finish Day Ten on Ewan\'s Sitka spruce ready for October fourteenth."'
    )
    script204 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - RIVER BOARDROOM - EVENING",
        "",
        "6:30 PM BST / 1:30 PM EDT. Dark Thames lamps shimmer past glass. Julian, Simone, Imogen, Rafael, Hannah, Callum, Daniel, Claire, Tessa, Harriet, Gareth, and Priya face Martha Rosen and Greg Okafor live from storm-lashed St. Mark.",
        "",
        "GREG (ON SCREEN)",
        f"""Audited Week Thirty-Nine projection at St. Mark after three days of New York transit strikes and rain: eighty-nine-point-seven percent. Three-tenths under Clause Four; Week One strike officially logged. Miss ninety-point-zero next Sunday October tenth, and Julian's and Martha's fees freeze automatically entering winter. {sc("N", "rule_or_effect", "trg_transatlantic_coop_guild_charter", 75, {"activation_status": "firing", "intensity_level": "week_39_89_7pct_clause_four_week_one_strike_logged"}, "St. Mark slipped to 89.7%, firing Clause Four Week One Strike live under trg_transatlantic_coop_guild_charter", trigger_id="trg_transatlantic_coop_guild_charter")}""",
        "",
        "Martha Rosen slams Thames Broadcast's printed ultimatum flat beside her Manhattan camera, voice raw and urgent.",
        "",
        "MARTHA (ON SCREEN)",
        f"""Eighty-nine-point-seven percent, everybody! Do not sit across an ocean preaching union purity while my Forty-Fourth Street reserve bleeds out! Take Thames Broadcast's four hundred fifty thousand pounds at a clean five-thousand-pound enhanced buyout per artist, lock five-year Co-Op endowment tonight, and stop Alistair Finch from stealing four hundred cinemas Monday morning! {sc("M", "person_or_agent", "npc_martha", 75, {"emotional": "white_knuckled_clause_four_dread -> desperate_fiduciary_collision_with_unions"}, "Martha Rosen demanded an enhanced flat-fee buyout to save Broadway from Clause Four")}""",
        "",
        "PRIYA",
        "Five thousand flat is still a perpetual streaming buyout, Martha! Sign that precedent under Equity UK and US ink, and every West End and Broadway syndicate uses your Co-Op to starve actors on global platforms for twenty years!",
        "",
        "Imogen Adeyemi rises cleanly from her chair, stepping straight beside Priya Subramanian toward the Manhattan monitor.",
        "",
        "IMOGEN",
        f"""Listen to me straight, Martha: ten days ago I fought Daniel tooth and nail for twelve-pound Manchester tickets! I still want my mum in that cinema seat, yet I will NEVER sell out Claire's stage-management residuals or five hundred Equity actors' livelihoods on a buyout! Vote no on flat fees! {sc("M", "person_or_agent", "npc_imogen", 75, {"emotional": "fierce_working_class_conviction_for_cinema_access -> unbreakable_labor_solidarity_with_priya", "social_relational": "cemented_deep_peer_respect_with_priya_daniel_and_ensemble_refusing_residual_buyout"}, "Imogen Adeyemi shocked Martha by siding fiercely with Priya Subramanian against flat-fee buyouts despite championing regional cinema")}""",
        "",
        "Tessa taps Julian's phone lighting up across the oak with a terse Copenhagen message from Clive Henshaw.",
        "",
        "TESSA",
        "Clive just texted from Copenhagen: he refused to release his acoustic specs without Nordic Art-House's board vote Monday morning, forcing Thames Broadcast to extend their hard cutoff to Tuesday October fifth at five PM sharp.",
        "",
        "JULIAN",
        "Log Week Thirty-Nine at eighty-nine-point-seven percent cleanly, Greg: Week One below Clause Four stands in black ink, and nobody in this room mocks Martha Rosen's fear because she is staring down forty Broadway paycheques through a New York storm. Still, hear what Imogen Adeyemi just proved in daylight: the actress who fought hardest for twelve-pound Manchester tickets just refused a flat-fee buyout beside Priya Subramanian, Greg Okafor, and Gareth Price. We do NOT sell perpetual actor and stage-management residuals to save my director's fee from Clause Four, Martha, ever. We take Clive's ninety-six-hour extension through Tuesday five PM so Nordic Art-House votes Monday morning, Martha and Greg launch Nadia Osei's resident-cast profile plus full-price university guild blocks to lift St. Mark past ninety next Sunday, and Sunday afternoon our five leads finish Day Ten on Ewan's Sitka spruce ready for October fourteenth.",
        "",
        "DANIEL",
        "First time in a week I wanted to hug our fifth lead. Fair play, Imogen; Tuesday at five we see what Copenhagen brings back.",
    ])

    beat204 = {
        "turn_metadata": {
            "beat_id": 204,
            "scene_title": "Eighty-Nine Point Seven on Forty-Fourth Street",
            "location_id": "loc_nt_river_room",
            "in_world_timestamp": "2027-10-01T17:30:00Z",
            "in_world_day_label": "Friday, Oct 1, 2027 | 6:30 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "3 days 2 hours 20 minutes",
            "calendar_check": "Advances monotonically +3d 2h 20m from Beat 203 (Tue Sep 28 15:10:00Z -> Fri Oct 1 17:30:00Z; Friday 6:30 PM BST / 1:30 PM EDT). Thames Broadcast cutoff extended 96h to Tue Oct 5 5:00 PM BST.",
            "why_cut_here": "Collides Clause Four Week One Strike (St. Mark 89.7%) head-on with Thames Broadcast's flat-fee buyout ultimatum, delivers Imogen Adeyemi's unforgettable character turn refusing residual surrender despite championing Manchester cinema access, and locks Tuesday Oct 5 5:00 PM BST as the razor-edge Act I climax deadline!",
            "dramaturgy_pulse": {
                "beat_function": "all_is_lost",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Martha wants an enhanced £5,000 flat buyout signed tonight to shield St. Mark's 89.7% slide; Priya and Imogen demand zero compromise on perpetual residuals; Julian needs Clive's Monday Copenhagen vote to save both labor parity and the Co-Op.",
                    "what_if_they_fail": "One more sub-90% week in NYC freezes fees under Clause Four while walking away from £450K strips the five-year endowment cushion.",
                    "why_now": "Friday Oct 1 6:30 PM BST, Week 39 Clause Four Strike logged live; 94.5 hours left to Tuesday 5 PM cutoff.",
                },
                "value_charge_flip": "financial_solvency: thin_margin -> week_one_clause_four_strike_with_unions_holding_iron_line",
                "active_opposition_and_clock": "St. Mark at 89.7% (Week 1 Clause Four Strike); 94.5 hours to Tue Oct 5 5:00 PM Thames Broadcast cutoff; 13 days to Oct 14 twin openings.",
                "someone_behaves_badly": "Martha Rosen snaps brutally across the transatlantic monitor accusing London of preaching union purity while Broadway's cash reserve bleeds out.",
            },
            "core_problem": "IS: Real institutional pain (89.7% Broadway strike) collides straight into real union principle (zero flat-fee residual buyouts) with Alistair Finch lurking across Waterloo Bridge. SHOULD: Hold solidarity across both oceans, cure St. Mark honestly via university guild blocks and Nadia Osei's profile, and wait for Clive's Copenhagen board vote Monday.",
            "pressure_and_dilemma": "Imogen just earned Daniel's deepest respect, yet neither labor solidarity nor great rehearsals magically replace £450,000 if Copenhagen says no, or if Alistair Finch strikes before Monday!",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone watches Julian absorb Martha's terror without flinching, knowing Sunday night off the clock will require total honesty.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Clause Four Week One Strike fires live at 89.7% in Manhattan, colliding directly with the £450K broadcast residual fight.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "St. Mark's 89.7% dip violates the transfer trigger's Broadway >=90% safeguard condition unless cured in Week 40!",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Hard cutoff compressed from Oct 13 to Tue Oct 5 5:00 PM BST; Imogen and Priya lock the residual wall tight.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "Imogen exercises her equal fifth vote with breathtaking integrity, defending Claire's and actors' perpetual residuals against Martha's panic; Day 10 completes Sunday.",
                },
                {
                    "trigger_id": "trg_blind_lens_acoustic_test_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_clive", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_priya", "npc_martha", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Clive leverages his acoustic specs to win 96 hours for Nordic Art-House's Monday Copenhagen vote while Ewan machines the brass focus-lock pins.",
                },
            ],
            "who_knows_what": {
                "npc_imogen": {
                    "knows": [
                        "St. Mark dropped to 89.7% triggering Week One of Clause Four",
                        "Her refusal to trade perpetual Equity residuals for a £5,000 flat buyout just won Daniel's and Priya's unshakeable respect",
                    ],
                    "falsely_believes": [
                        "Alistair Finch is waiting passively for Thames Broadcast's Tuesday 5 PM deadline to see if South Bank walks away",
                    ],
                    "hides": [
                        "Deep quiet pride realizing she belongs completely inside this five-lead room now",
                    ],
                    "must_not_know": [
                        "That Alistair Finch already bypassed Thames Broadcast and cut a rival zero-residual US streaming deal for Duke of York's October 14 Opening Night behind Peter Halvorsen's back",
                    ],
                    "nested_tom": [
                        "Imogen believes Daniel finally understands her regional-access passion was never about selling out actors",
                    ],
                },
            },
            "cause_and_effect": "St. Mark drops to 89.7% firing Clause Four Week One Strike -> Because of that, Martha pushes an enhanced £5,000 flat buyout before Priya and Imogen lock an unbreakable union solidarity wall and Clive buys 96 hours for Nordic Art-House -> Irreversible consequence: Tuesday 5:00 PM BST becomes the hard Act I collision point right as Sunday's Day 10 dress run and Alistair Finch's surprise strike converge.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_imogen",
                    "obvious_cliche_reaction": "Sides with Martha for £5,000 flat so her mother in Manchester gets cinema tickets.",
                    "original_chosen_reaction": "Stands squarely beside Priya Subramanian rejecting flat-fee buyouts to protect Claire's stage-management residuals and 500 working Equity actors, refusing to let working-class cinema access be used as leverage to break union solidarity.",
                    "new_light_reframe": "Elevates Imogen into an unforgettable HBO co-lead whose convictions are principled, multi-dimensional, and impossible to caricature.",
                    "voice_fingerprint_check": "Fierce, warm, unmistakable Manchester steel ('I still want my mum in that cinema seat, yet I will NEVER sell out Claire's stage-management residuals').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Cold jolt at 89.7% colliding with fierce quiet pride watching Imogen Adeyemi silence Martha's buyout pitch on pure solidarity.",
                    "whole_life_pressure": "Two days until Day 10 dress run on Scottish spruce and four days until Tuesday 5 PM.",
                    "sensory_perceptions": {
                        "sight": "Red Week One Strike stamp on Greg's sheet across the screen while Imogen stands tall beside Priya.",
                        "hearing": "Martha's sharp exhale over the Manhattan line as nobody blinks.",
                        "touch_and_kinesthetics": "Cool oak edge of the River Boardroom table.",
                        "smell": "Thames rain and sharp black ink.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Beat 166 facing 89.6% Week 25 without letting panic break a single union principle."],
                    "emotions": {
                        "surface_emotion": "unflinching_fiduciary_and_union_command",
                        "hidden_underlying_emotion": "profound_respect_for_imogen_and_real_concern_for_marthas_broadway_weight",
                    },
                    "needs": ["Complete Day 10 clean on Sunday, lift Broadway above 90% honestly, and hear Clive's Copenhagen verdict Monday"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_priya",
                    "entity_type": "human",
                    "unconscious_effects": "Rare, electric surge of union solidarity watching a brand-new cast member refuse £5,000 flat in front of a panicked producer.",
                    "whole_life_pressure": "Drafting an ironclad perpetual global residual template over the weekend in case Nordic Art-House splits free Monday.",
                    "sensory_perceptions": {
                        "sight": "Daniel looking at Imogen with sudden, unguarded respect.",
                        "hearing": "Greg Okafor murmuring quiet approval from Manhattan.",
                        "touch_and_kinesthetics": "Crisp edge of her red-tabbed residual brief.",
                        "smell": "Rain air and coffee.",
                        "taste": "Dry ginger tea.",
                    },
                    "triggered_memories": ["Six months ago losing a West End residual vote because one panicking producer split the cast."],
                    "emotions": {
                        "surface_emotion": "steely_vindicated_resolve",
                        "hidden_underlying_emotion": "genuine_admiration_for_this_entire_transatlantic_company",
                    },
                    "needs": ["Prepare the Clean-Glass Perpetual Residual Rider for Monday morning's Nordic Art-House verdict"],
                    "intentions": "Work with Gareth Price and Greg Okafor all weekend to have airtight dual-union text ready Monday.",
                    "internal_monologue": "Imogen Adeyemi just saved Equity's entire streaming line without blinking once. Give me a clean Nordic Art-House partner Monday and we write history on both sides of the Atlantic.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_owen",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp investigative electricity holding an embargoed Sunday Times / Monday trade press release from Alistair Finch's Mayfair publicist.",
                    "whole_life_pressure": "Sunday night press lock in 48 hours; needs Harriet Benton's and Peter Halvorsen's comments before printing.",
                    "sensory_perceptions": {
                        "sight": "'GLOBAL LIVE STREAMING DEAL SIGNED FOR DUKE OF YORK'S HARGRAVE, OCTOBER 14' glowing across his Fleet Street monitor.",
                        "hearing": "Newsroom keyboards clattering around London Bridge.",
                        "touch_and_kinesthetics": "Warm fountain pen circling a glaring omission: zero mention of Equity residuals or Peter Halvorsen's quote.",
                        "smell": "Newsprint ink and late espresso.",
                        "taste": "Strong dark coffee.",
                    },
                    "triggered_memories": ["Beat 116 printing Owen's Sunday Times front page against Arthur Lindholm's freeze."],
                    "emotions": {
                        "surface_emotion": "electrified_investigative_alertness",
                        "hidden_underlying_emotion": "dry_certainty_that_alistair_finch_signed_this_behind_halvorsens_back",
                    },
                    "needs": ["Alert Harriet Benton Sunday afternoon for comment and check whether Peter Halvorsen even knew"],
                    "intentions": "Call Peter Halvorsen's agent first, then text Harriet Benton right after South Bank's Sunday dress run.",
                    "internal_monologue": "Zero quote from Peter Halvorsen, zero mention of Equity UK residuals, and a US commercial streaming platform locked for October fourteenth. Alistair Finch just threw a grenade across Waterloo Bridge.",
                    "offscreen_activity": "Receives Alistair Finch's embargoed Monday press release announcing a rival zero-residual US commercial global stream of Duke of York's Hargrave on October 14 and notices Peter Halvorsen's glaring absence from the release.",
                },
            ],
        },
        "screenplay_beat": {"script": script204},
        "player_handoff": {
            "active_dilemma": "St. Mark sits on a Week One Clause Four Strike at 89.7%, Imogen and Priya locked the Equity residual wall against Thames Broadcast's flat-fee ultimatum (extended to Tuesday 5 PM pending Clive's Monday Copenhagen vote), and Sunday brings Day 10 of Imogen's peer integration dress run.",
            "prompt": "Advance nearly two days to Sunday afternoon, October 3, at 5:00 PM BST on Lyttelton's Sitka spruce deck as Day 10's full dress run triumphs, right before Owen Pritchard drops Alistair Finch's embargoed US commercial streaming bombshell.",
        },
    }

    return [(p201, beat201), (p202, beat202), (p203, beat203), (p204, beat204)]


def build_chunk_15_part_d() -> list[tuple[str, dict[str, Any]]]:
    """Beats 205-208: Day Ten on Scottish Spruce, Thames Mist and No Shortcuts (Adult Intimacy #2), Monday Front Page and the Residual Counter-Strike, Fifteen Minutes to Five Across the River (Act I Cliffhanger)."""

    # =========================================================================
    # BEAT 205: Sun Oct 3, 2027 - 16:00:00Z (+1d 22h 30m from Beat 204; 5:00 PM BST / 12:00 PM EDT)
    # National Theatre South Bank, Lyttelton Stage.
    # Day 10 of trg_five_seat_repertory_equal_cast_pact completes cleanly!
    # Imogen Adeyemi, Simone, Rafael, Hannah, and Callum deliver an incandescent
    # full twin-bill dress run on Ewan's Sitka spruce with Julian hands-off in
    # Row Four. Callum salutes Imogen's completely original third blade.
    # RIGHT AS TESSA AND HARRIET CHEER: (1) Greg certifies St. Mark's final
    # Week 39 close at 89.7% (Clause Four Week 1 Strike official), AND
    # (2) Owen Pritchard texts Harriet seeking comment on Alistair Finch's
    # embargoed Monday front-page bombshell: Finch bypassed Thames Broadcast to
    # sign a rival ZERO-RESIDUAL US commercial streaming deal for Duke of York's
    # Oct 14 Opening Night, with ZERO quote from Peter Halvorsen!
    # =========================================================================
    p205 = (
        "Nearly two days later on Sunday afternoon, October 3, at 5:00 PM BST inside Lyttelton's warm "
        "work-lit stalls right as Day Ten of our Five-Seat Equal-Cast Compact closes with Imogen Adeyemi, "
        "Simone, Rafael, Hannah Doyle, and Callum Reid nailing their first full twin-bill dress run on "
        "Ewan MacAllister's Sitka spruce while I sit completely silent in Row Four beside Beat One-Twenty-"
        "Four's closed stitched notebook, the applause barely dies before two sharp realities land at "
        "once. First, Claire relays Greg Okafor's certified Sunday Manhattan close confirming St. Mark "
        "ended Week Thirty-Nine at eighty-nine-point-seven percent, making Clause Four's Week One Strike "
        "official entering Week Forty; second, Harriet Benton's phone lights up with an urgent text from "
        "Sunday Times correspondent Owen Pritchard seeking comment before print lock on Alistair Finch's "
        "embargoed Monday announcement: Finch did not wait for Thames Broadcast's Tuesday clock, signing "
        "a rival zero-residual US commercial platform to stream Duke of York's Hargrave globally on "
        "October fourteenth with zero quote from Peter Halvorsen anywhere in the press release. Standing "
        "calm beside Row Four as Ewan holds up two gleaming newly machined brass lens lock pins in the "
        "wing doorway, I answer Harriet, Daniel, and the five leads straight: "
        '"Ten days hands-off on Scottish spruce, and not one imitation of Naomi Delgado in sight: Imogen '
        "Adeyemi, you just forged a wholly original third blade beside Callum, Hannah, Rafael, and Simone "
        "eleven days ahead of October fourteenth. Log the ten-day peer integration gate fulfilled in full "
        "while Imogen's equal profit-share and broadcast vote stand permanent, Gareth. Now hear Owen "
        "Pritchard's bombshell cleanly: Alistair Finch just signed a zero-residual commercial US stream "
        "for Opening Night without even quoting Peter Halvorsen on his own press release, right as St. "
        "Mark stamps eighty-nine-point-seven in New York. Tell Owen on the record that our Co-Op refuses "
        "every zero-residual buyout on either side of the river, tell Ewan to bring those machined brass "
        "focus-lock pins tomorrow at nine-fifteen, and let us hear what Clive Henshaw flies home with from "
        'Copenhagen in the morning."'
    )
    script205 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON STAGE - LATE AFTERNOON",
        "",
        "5:00 PM BST. Warm Amber Nine fades up to work-lamps over Ewan's Sitka spruce deck. Imogen Adeyemi, Simone, Rafael, Hannah, and Callum catch their breath from a scorching Day Ten dress run as Julian stands in Row Four beside Daniel, Tessa, Harriet, Claire, Gareth, and Ewan holding two small machined brass pins.",
        "",
        "CALLUM",
        f"""Day Ten complete, zero director notes from Row Four, and bloody hell, Imogen: neither Simone nor Naomi, pure Manchester steel straight down the center of Scottish spruce! Thank God we threw Harriet's BBC star folder in the bin! {sc("N", "rule_or_effect", "trg_five_seat_repertory_equal_cast_pact", 75, {"activation_status": "firing", "intensity_level": "day_10_peer_integration_completed_cleanly_equal_vote_active"}, "Day 10 director-free peer integration completed triumphantly on Sitka spruce while Imogen's equal profit-share and broadcast vote remain active", trigger_id="trg_five_seat_repertory_equal_cast_pact")}""",
        "",
        "CLAIRE",
        "Five-oh-two PM, open log: Day Ten integration certified spotless, zero director floor interventions! Quick Manhattan relay from Greg Okafor: St. Mark Week Thirty-Nine officially closed at eighty-nine-point-seven percent, confirming Clause Four Week One Strike entering Monday.",
        "",
        "Across the aisle, Harriet Benton freezes over her buzzing phone, lifting sharp eyes straight toward Julian and Daniel.",
        "",
        "HARRIET",
        f"""Stop everything and hear what Owen Pritchard just texted for Monday print comment: Alistair Finch did NOT wait for Thames Broadcast's Tuesday five o'clock clock! Finch just cut a rival zero-residual deal with an American commercial streaming platform to broadcast Duke of York's Hargrave worldwide on Opening Night October fourteenth! And Owen noticed one glaring hole in Mayfair's release: zero quote from Peter Halvorsen anywhere on the page! {sc("W", "group_or_faction", "grp_production_equity", 75, {"alert_level": "alistair_finch_signed_rival_zero_residual_us_stream_for_oct_14_without_halvorsen_quote"}, "Owen Pritchard broke news that Alistair Finch signed a rival zero-residual US commercial stream for Duke of York's Oct 14 without quoting Halvorsen")}""",
        "",
        "Ewan MacAllister steps out of the wing light holding up two bright machined brass focus-lock pins.",
        "",
        "EWAN",
        "Zero residuals in Mayfair while I just milled two physical brass lock pins that bolt Clive Henshaw's thirty-five-millimeter glass dead still! Funny what honest brass can lock instead of click, Julian.",
        "",
        "JULIAN",
        "Ten days hands-off on Scottish spruce, and not one imitation of Naomi Delgado in sight: Imogen Adeyemi, you just forged a wholly original third blade beside Callum, Hannah, Rafael, and Simone eleven days ahead of October fourteenth. Log the ten-day peer integration gate fulfilled in full while Imogen's equal profit-share and broadcast vote stand permanent, Gareth. Now hear Owen Pritchard's bombshell cleanly: Alistair Finch just signed a zero-residual commercial US stream for Opening Night without even quoting Peter Halvorsen on his own press release, right as St. Mark stamps eighty-nine-point-seven in New York. Tell Owen on the record that our Co-Op refuses every zero-residual buyout on either side of the river, tell Ewan to bring those machined brass focus-lock pins tomorrow at nine-fifteen, and let us hear what Clive Henshaw flies home with from Copenhagen in the morning.",
        "",
        "SIMONE",
        "Nine-fifteen upstairs tomorrow, everybody. Go home and wash the chalk off, Imogen; you just earned your seat ten times over.",
    ])

    beat205 = {
        "turn_metadata": {
            "beat_id": 205,
            "scene_title": "Day Ten on Scottish Spruce",
            "location_id": "loc_lyttelton_stage",
            "in_world_timestamp": "2027-10-03T16:00:00Z",
            "in_world_day_label": "Sunday, Oct 3, 2027 | 5:00 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "1 day 22 hours 30 minutes",
            "calendar_check": "Advances monotonically +1d 22h 30m from Beat 204 (Fri Oct 1 17:30:00Z -> Sun Oct 3 16:00:00Z; Sunday 5:00 PM BST). 48 hours to Thames Broadcast's Tue Oct 5 5:00 PM cutoff; 11 days to Oct 14 twin openings.",
            "why_cut_here": "Pays off Imogen Adeyemi's 10-day peer integration triumph AND Ewan MacAllister's gleaming brass focus-lock pins (echoing Beat 1's brass lighter cleanly!), then hits the room with Alistair Finch's zero-residual US commercial stream bombshell (sans Peter Halvorsen quote!) alongside St. Mark's certified 89.7% Clause Four Week One Strike.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The ensemble wants to claim their earned Day 10 artistic breakthrough; Alistair Finch just escalated the Thames war into global zero-residual streaming behind Peter Halvorsen's back.",
                    "what_if_they_fail": "If Finch's zero-residual US stream normalizes buyouts while St. Mark fails Week 40, independent open-ledger theater loses on both sides of the Atlantic.",
                    "why_now": "Sunday 5 PM BST, 16 hours before Monday's trade front page and Clive's Copenhagen return, 48 hours before Thames Broadcast's Tuesday 5 PM cutoff.",
                },
                "value_charge_flip": "day_10_artistic_triumph: incandescent -> blindsided_by_finch_us_stream_and_certified_89_7pct_strike",
                "active_opposition_and_clock": "48 hours to Tue Oct 5 5 PM Thames Broadcast cutoff; Alistair Finch's rival Oct 14 US zero-residual stream; St. Mark certified at 89.7% (Week 1 Clause Four Strike).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: The five-lead cast is artistically ready to conquer October 14, yet Finch just jumped straight to a zero-residual US streamer behind Halvorsen's back while St. Mark carries an official Week One Clause Four Strike. SHOULD: Hold firm against zero-residual streaming, give Owen Pritchard a clean on-the-record statement, and wait for Clive Henshaw's Copenhagen flight Monday morning.",
            "pressure_and_dilemma": "Ewan's brass focus-lock pins literally transform Beat 1's symbol of control into an instrument of restraint, yet Clive's Copenhagen board may not have enough cash to replace £450,000.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Both Julian and Simone feel the mounting 48-hour pressure entering Sunday night in Borough.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "St. Mark's 89.7% Week 39 close makes Clause Four Week One Strike official on Greg Okafor's books.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "October 14 clash across Waterloo Bridge escalates into a direct global broadcast vs. ethical residual confrontation.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "48 hours left to Tuesday 5 PM BST cutoff; Finch's rival US deal raises massive institutional stakes for Equity UK and US.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "10-day director-free peer integration phase fulfilled cleanly on Day 10; Imogen's equal fifth co-lead & broadcast vote remain live.",
                },
                {
                    "trigger_id": "trg_blind_lens_acoustic_test_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_clive", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_priya", "npc_martha", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Ewan MacAllister unveils the physical brass focus-lock pins machined to immobilize one fixed wide 35mm lens forever.",
                },
            ],
            "who_knows_what": {
                "npc_harriet": {
                    "knows": [
                        "Imogen Adeyemi's Day 10 dress run vindicated the quartet rejecting South Bank marketing's BBC star completely",
                        "Owen Pritchard confirmed Alistair Finch signed a zero-residual US commercial stream for Duke of York's Oct 14 without quoting Peter Halvorsen",
                    ],
                    "falsely_believes": [
                        "Peter Halvorsen will swallow his anger privately until October 14 rather than break openly with Alistair Finch",
                    ],
                    "hides": [
                        "Deep professional gratitude that Julian and the quartet refused her BBC television shortcut two weeks ago",
                    ],
                    "must_not_know": [
                        "That Peter Halvorsen is already drafting a formal breach notice against Finch's Covent Garden office and will walk straight into Lyttelton Tuesday afternoon",
                    ],
                    "nested_tom": [
                        "Harriet believes National Theatre's board will rally fiercely behind Clive if Nordic Art-House delivers a clean-glass counter-offer Monday",
                    ],
                },
            },
            "cause_and_effect": "Day 10 finishes triumphantly on Sitka spruce beside Ewan's machined brass focus-lock pins -> Because of that, Finch's zero-residual US stream bombshell and St. Mark's certified 89.7% strike land right on top of their artistic peak -> Irreversible consequence: the Co-Op enters the final 48 hours to Tuesday's 5 PM cutoff facing a watershed industry fight over live craft and union residuals.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ewan",
                    "obvious_cliche_reaction": "Stays silent in the background as a minor carpenter.",
                    "original_chosen_reaction": "Steps into the light holding two machined brass focus-lock pins and notes wryly 'Funny what honest brass can lock instead of click, Julian.'",
                    "new_light_reframe": "Turns a physical carpentry prop into a devastating four-season visual callback to Beat 1's tarnished brass lighter.",
                    "voice_fingerprint_check": "Dry, grounded Clydeside craftsman poetry ('Funny what honest brass can lock instead of click, Julian').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet shiver of awe seeing Ewan's brass focus-lock pins, paired with heavy unspoken fatigue carrying Martha's 89.7% Broadway weight.",
                    "whole_life_pressure": "Forty-eight hours to Tuesday 5 PM; walking home through Thames mist beside Simone tonight.",
                    "sensory_perceptions": {
                        "sight": "Two bright machined brass pins catching warm work-light in Ewan's calloused palm.",
                        "hearing": "Callum laughing warm beside Imogen before Harriet's phone cut the room sharp.",
                        "touch_and_kinesthetics": "Closed stitched notebook steady in his coat pocket.",
                        "smell": "Resinous Sitka spruce, sweat, and chalk dust.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Beat 1's single brass click on white spike tape, forty-seven weeks ago."],
                    "emotions": {
                        "surface_emotion": "composed_focused_resolve",
                        "hidden_underlying_emotion": "quiet_temptation_to_absorb_every_financial_and_moral_blow_alone",
                    },
                    "needs": ["Walk back to Borough with Simone and drop the heavy armor honestly tonight before Monday's 9:15 AM caucus"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp loving radar spotting the faint, familiar set of Julian's shoulders whenever he tries to shoulder a whole theater's math alone.",
                    "whole_life_pressure": "Tomorrow morning at 9:15 AM brings Clive's Copenhagen news and Owen's Monday front page.",
                    "sensory_perceptions": {
                        "sight": "Julian staring a fraction too long at Ewan's brass pins while Martha's 89.7% number hangs in the air.",
                        "hearing": "Imogen thanking Claire quietly on the spruce behind her.",
                        "touch_and_kinesthetics": "Tired warmth in her legs from two full back-to-back plays on timber.",
                        "smell": "Timber dust and autumn rain through the stage door.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 173 locking the Grove Street deadbolt eight days before June 15."],
                    "emotions": {
                        "surface_emotion": "warm_earned_pride",
                        "hidden_underlying_emotion": "tender_determination_not_to_let_julian_slip_back_into_lonely_martyrdom_tonight",
                    },
                    "needs": ["Get Julian home through Borough mist and invoke Offstage Parity straight before he spends midnight pacing over spreadsheets"],
                    "intentions": "Walk beside him past the river and call out his unspoken worry cleanly once the latch clicks shut.",
                    "internal_monologue": "Ten days done, Imogen flew, and Alistair just tried to buy the river behind Peter Halvorsen's back. Look at Julian's shoulders, tonight I am making him set eighty-nine-point-seven down on the kitchen floor.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_clive",
                    "entity_type": "human",
                    "unconscious_effects": "Weary, electrified urgency boarding the late-evening Copenhagen-to-London flight clutching Nordic Art-House's signed board resolution.",
                    "whole_life_pressure": "Nordic Art-House just voted to break free from Thames Broadcast and fund £280,000 cleanly on Priya's perpetual residuals, leaving a brutal £170,000 shortfall.",
                    "sensory_perceptions": {
                        "sight": "Signed Danish and Swedish board ink reading £280,000 Clean-Glass Commitment on his folding tray table.",
                        "hearing": "Jet cabin hum descending toward Heathrow rain.",
                        "touch_and_kinesthetics": "Crumpled collar of his tweed jacket after forty-eight hours of nonstop board meetings.",
                        "smell": "Airline coffee and cool cabin air.",
                        "taste": "Stale black tea.",
                    },
                    "triggered_memories": ["Simone staring silent at his wide 35mm Lens One frame across Lyttelton's stalls."],
                    "emotions": {
                        "surface_emotion": "dog_tired_defiant_resolve",
                        "hidden_underlying_emotion": "sharp_fear_that_a_170k_shortfall_might_still_force_martha_to_beg_for_thames_broadcast",
                    },
                    "needs": ["Put Nordic Art-House's £280,000 clean-glass offer onto the River Boardroom oak at 9:15 AM sharp tomorrow"],
                    "intentions": "Sleep four hours in London and bring Nordic's signed ink straight to Julian, Priya, and Daniel.",
                    "internal_monologue": "Two hundred eighty thousand pounds with full Equity residuals, zero clips, and Ewan's brass pins locking the glass still. It is one hundred seventy grand shy of Thames Broadcast, God help us all tomorrow morning.",
                    "offscreen_activity": "Flies back from Copenhagen to London carrying Nordic Art-House Consortium's signed £280,000 Clean-Glass counter-offer breaking free from Thames Broadcast.",
                },
            ],
        },
        "screenplay_beat": {"script": script205},
        "player_handoff": {
            "active_dilemma": "Day 10 triumphed on Scottish spruce, yet St. Mark's certified 89.7% Clause Four Strike and Alistair Finch's zero-residual US stream hang heavy over the final 48 hours; Simone sees Julian quietly carrying the whole room's weight home.",
            "prompt": "Advance five hours and twenty minutes to Sunday night, October 3, at 10:20 PM BST inside Julian and Simone's Borough flat for Beat 206's second earned consensual adult sensual sequence under trg_offstage_parity_vow before Monday's dawn reckoning.",
        },
    }

    # =========================================================================
    # BEAT 206: Sun Oct 3, 2027 - 21:20:00Z (+5h 20m from Beat 205; 10:20 PM BST)
    # Southwark Brick Flat, London.
    # Consensual Adult Intimacy Sequence #2 (50% non-graphic soft-erotic literary
    # prose + 50% crisp HBO fade-to-black into Beat 207 dawn!).
    # Strictly consenting adults (Julian & Simone), zero minors, zero disabled
    # characters, zero graphic pornography, zero `bare [body part]`, zero clichés.
    # Simone catches Julian watching river mist past Waterloo Bridge and calls out
    # his old quiet habit of carrying Martha's 89.7% stress alone; Julian drops
    # every shield cleanly, speaking plain about live presence vs. frozen glass,
    # leading into earned, unhurried sensual closeness -> FADE TO BLACK.
    # =========================================================================
    p206 = (
        "Five hours and twenty minutes later on Sunday night, October 3, at 10:20 PM BST inside our quiet "
        "Southwark flat with cool Thames mist drifting past tall brick casements toward Waterloo Bridge, "
        "I switch both our phones dark beside Beat Sixty-Four's brass Grove Street key and our London "
        "latch key on the table under one warm reading lamp. Catching myself lingering by the dark glass "
        "counting Martha's eighty-nine-point-seven percent shortfall and Tuesday's forty-eight-hour clock "
        "until Simone steps silently up behind me in a soft champagne silk slip dress and lays both warm "
        "palms flat across my shoulder blades to break the spell, I turn cleanly into her gaze under our "
        "Offstage Parity Rule without hiding behind stoic calm: "
        '"Caught red-handed staring across Waterloo Bridge, Simone. Take the unvarnished truth under our '
        "rule: hearing eighty-nine-point-seven stamped in New York right as Alistair Finch cut a zero-"
        "residual stream behind Halvorsen's back made my old reflex start building spreadsheets in the dark "
        "again, wondering how I carry Martha's ledger without breaking Daniel's silence. Then Ewan held up "
        "two machined brass pins to lock a camera still, and you stood in that hallway refusing to let me "
        "disappear into worry alone. Forty-seven weeks beside you taught me no recording on earth can hold "
        'what two real people breathe when the lights drop. Turn away from that window and stay close to me."'
    )
    script206 = "\n".join([
        "INT. SOUTHWARK BRICK FLAT - LONDON - NIGHT",
        "",
        "10:20 PM BST. Pale Thames mist curls past tall brick casements above Borough roofs. Both phones rest dark beside Beat 64's Grove Street key and their plain London latch key under one amber lamp. Simone steps close in a soft champagne silk slip dress, resting both warm hands gently along Julian's shoulders.",
        "",
        "SIMONE",
        "Look at you standing by dark glass counting eighty-nine-point-seven percent all by yourself, Julian. Remember our rule inside this flat: you do not get to carry Martha Rosen, Alistair Finch, and forty-eight hours of London like a solitary martyr while I am standing three feet away.",
        "",
        "JULIAN",
        f"""Caught red-handed staring across Waterloo Bridge, Simone. Take the unvarnished truth under our rule: hearing eighty-nine-point-seven stamped in New York right as Alistair Finch cut a zero-residual stream behind Halvorsen's back made my old reflex start building spreadsheets in the dark again, wondering how I carry Martha's ledger without breaking Daniel's silence. Then Ewan held up two machined brass pins to lock a camera still, and you stood in that hallway refusing to let me disappear into worry alone. Forty-seven weeks beside you taught me no recording on earth can hold what two real people breathe when the lights drop. Turn away from that window and stay close to me. {sc("M", "person_or_agent", "pc_julian", 50, {"location": "loc_southwark_flat", "emotional": "composed_focused_resolve -> deeply_unarmored_equal_belonging"}, "Julian dropped solitary crisis armor cleanly under Offstage Parity beside Simone")}""",
        "",
        "Simone smiles slow and unguarded, sliding her warm fingers gently along the back of his neck as she tilts her face up to his.",
        "",
        "SIMONE",
        f"""Good. Leave Waterloo Bridge out in the river mist where it belongs, Julian. Whatever Clive brings back from Copenhagen tomorrow morning, we face it side by side with five sovereign leads behind us. Right now let me feel you right here in this room. {sc("M", "person_or_agent", "npc_simone", 50, {"location": "loc_southwark_flat", "emotional": "warm_earned_pride -> deeply_grounded_sensual_closeness"}, "Simone met Julian in unhurried adult parity releasing Sunday's institutional weight")}""",
        "",
        "Her lips part warm and unhurried against his in a slow, deep kiss as Julian's palms glide gently over smooth champagne silk along her waist and back, drawing her flush against his chest.",
        "",
        "SIMONE",
        "Stay slow right here. Let me feel your mouth warm along my neck and your hands steady on me while the city sleeps.",
        "",
        "His lips trace softly from the corner of her mouth along her heated jawline to the quiet hollow beneath her ear and down across her smooth collarbone. Her fingertips ease open his dark cotton collar, gliding warm across his chest as unhurried breath mingles close in the amber quiet.",
        "",
        "SIMONE",
        "Right there, Julian. No glass, no clock, just warm skin and quiet breath until morning wakes up. Come inside with me.",
        "",
        "Warm palms slip the slender silk strap softly off her shoulder, skin meeting heated skin without rush as she kisses him deep once more beside the bedroom doorway and clicks the amber lamp dark.",
        "",
        "FADE TO BLACK.",
    ])

    beat206 = {
        "turn_metadata": {
            "beat_id": 206,
            "scene_title": "Thames Mist and No Shortcuts",
            "location_id": "loc_southwark_flat",
            "in_world_timestamp": "2027-10-03T21:20:00Z",
            "in_world_day_label": "Sunday, Oct 3, 2027 | 10:20 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 20 minutes",
            "calendar_check": "Advances monotonically +5h 20m from Beat 205 (Sun Oct 3 16:00:00Z -> Sun Oct 3 21:20:00Z; Sunday 10:20 PM BST).",
            "why_cut_here": "Delivers Season 4 Act I's second earned consensual adult sensual sequence under Offstage Parity (50% non-graphic soft-erotic prose + 50% crisp HBO fade-to-black into Monday dawn), contrasting genuine living human presence directly against Finch's commercial recording before the explosive two-beat Act I climax.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Simone wants Julian to stop slipping into solitary crisis martyrdom over 89.7% and meet her as an equal partner; Julian wants to honor genuine presence before Monday's decisive 36 hours.",
                    "what_if_they_fail": "Retreating into solitary spreadsheets breaks Offstage Parity right before the hardest collective vote of the year.",
                    "why_now": "10:20 PM Sunday night, 11 hours before Clive's Copenhagen verdict and Owen's Monday front page.",
                },
                "value_charge_flip": "solitary_weight: heavy_unspoken_martyrdom -> deeply_shared_unguarded_presence",
                "active_opposition_and_clock": "Outside the flat: 43 hours to Tuesday 5 PM Thames Broadcast cutoff; Owen Pritchard's Monday morning front page; Clive landing from Copenhagen.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Even after forty-seven weeks of honest parity, acute financial threat (89.7% Clause Four Strike) still triggers Julian's old reflex to shoulder the room alone. SHOULD: Let Simone catch the reflex cleanly in daylight/lamplight and meet her wholly present off the clock.",
            "pressure_and_dilemma": "Tomorrow at 9:15 AM forces a brutal institutional choice between £450K flat-fee survival and £280K clean-glass integrity.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Fires warmly as Simone checks Julian's solitary crisis habit with zero stage armor and full adult tenderness.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "suppressed_by_context",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "Held cleanly outside the flat latch until Monday 9:15 AM.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "suppressed_by_context",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Held cleanly outside until Monday morning.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "suppressed_by_context",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Explicitly left outside in the Thames mist until Clive Henshaw arrives at 9:15 AM.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "suppressed_by_context",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "Day 10 completed cleanly; five leads reconvene Monday morning.",
                },
                {
                    "trigger_id": "trg_blind_lens_acoustic_test_protocol",
                    "status": "suppressed_by_context",
                    "targets": ["pc_julian", "npc_clive", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_priya", "npc_martha", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Ewan's brass focus-lock pins await Monday 9:15 AM River Boardroom caucus.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian admitted straight that 89.7% triggered his old instinct to carry spreadsheets alone and let it go immediately when she called him on it",
                        "Tomorrow morning at 9:15 AM Clive Henshaw delivers Copenhagen's verdict",
                    ],
                    "falsely_believes": [
                        "If Nordic Art-House splits from Thames Broadcast, they might bring close to the full £450,000 needed to satisfy Martha",
                    ],
                    "hides": [
                        "Deep, unshakeable joy realizing how fast Julian drops armor now when she simply lays her hands on his shoulders",
                    ],
                    "must_not_know": [
                        "That Nordic Art-House's clean-glass bid sits at £280,000, leaving a brutal £170,000 gap while St. Mark hovers at 89.9%",
                    ],
                    "nested_tom": [
                        "Simone believes tomorrow's caucus will finally reveal whether Clive Henshaw is truly willing to burn his commercial bridges for honest residuals",
                    ],
                },
            },
            "cause_and_effect": "Sunday's twin shocks weigh silently on Julian by the Borough casement -> Because of that, Simone invokes Offstage Parity gently to pull him out of solitary worry into unhurried adult presence -> Irreversible consequence: both wake grounded and unified right before Monday morning's front-page storm and Clive's £280,000 Copenhagen reversal.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Offers anxious reassurance that Martha's Broadway numbers will magically bounce back.",
                    "original_chosen_reaction": "Teases Julian warmly for playing solitary martyr at dark glass, insists on facing Copenhagen side by side as equals, and draws him straight out of spreadsheets into unhurried closeness.",
                    "new_light_reframe": "Reinforces Offstage Parity as an active, protective two-way anchor rather than passive comfort.",
                    "voice_fingerprint_check": "Grounded, affectionate, razor-clear Simone music ('you do not get to carry Martha Rosen, Alistair Finch, and forty-eight hours of London like a solitary martyr').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, instant release across his chest as Simone's hands warm his shoulders and solitary tension dissolves.",
                    "whole_life_pressure": "All ledgers shut cleanly outside the bedroom doorway until 8:15 AM.",
                    "sensory_perceptions": {
                        "sight": "Soft champagne silk glowing warm in amber lamplight beside rain-misted Borough glass.",
                        "hearing": "Quiet Thames foghorn far off and Simone's low, warm voice inches from his mouth.",
                        "touch_and_kinesthetics": "Warmth of her hands at his nape and smooth silk gliding beneath his palms.",
                        "smell": "Clean lavender soap, autumn mist, and warm skin.",
                        "taste": "Soft warmth of her kiss.",
                    },
                    "triggered_memories": ["Beat 183 on Victoria Street standing stripped down to nerve the night before Edinburgh Opening."],
                    "emotions": {
                        "surface_emotion": "deeply_unarmored_equal_belonging",
                        "hidden_underlying_emotion": "profound_quiet_gratitude_never_having_to_carry_a_room_alone_again",
                    },
                    "needs": ["Hold Simone completely present without watching a single clock until dawn"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Tender, heated certainty drawing Julian completely back into the present room.",
                    "whole_life_pressure": "9:15 AM emergency River Boardroom caucus tomorrow, cleanly parked until sunrise.",
                    "sensory_perceptions": {
                        "sight": "Julian's dark eyes completely unguarded as he turns from the misted glass.",
                        "hearing": "Soft quiet breath mingling close beside her ear.",
                        "touch_and_kinesthetics": "Warm lips tracing her heated jawline and collarbone; warm palms steady at her waist.",
                        "smell": "Cotton shirt, rain mist, and warm cedar.",
                        "taste": "Unhurried kiss.",
                    },
                    "triggered_memories": ["Beat 200 setting both house keys side by side in amber lamplight."],
                    "emotions": {
                        "surface_emotion": "deeply_grounded_sensual_closeness",
                        "hidden_underlying_emotion": "fierce_serene_love_knowing_this_moment_belongs_to_no_camera_on_earth",
                    },
                    "needs": ["Keep this quiet, unrecorded closeness wholly theirs until morning wakes up"],
                    "intentions": "Switch the amber lamp dark beside the bedroom doorway.",
                    "internal_monologue": "No glass, no clock, and no solitary martyr left at the window. Tomorrow we fight London together; tonight belongs purely to us.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-cold fury reading Owen Pritchard's early digital Monday front page at his Covent Garden flat.",
                    "whole_life_pressure": "Alistair Finch signed a zero-residual US commercial broadcast deal for Duke of York's October 14 Opening Night without consulting him or obtaining his contract signature.",
                    "sensory_perceptions": {
                        "sight": "His own unsigned commercial broadcast addendum sitting flat beside Owen Pritchard's printed screen grab.",
                        "hearing": "Late-night Covent Garden rain tapping glass.",
                        "touch_and_kinesthetics": "Cold silver barrel of his unclicked Beat 45 pen lying motionless beside his solicitor's number.",
                        "smell": "Cold coffee and wet wool.",
                        "taste": "Bitter roast.",
                    },
                    "triggered_memories": ["Beat 197 hearing Julian ask Alistair on Waterloo Bridge whether Duke of York's actors were getting flat buyouts."],
                    "emotions": {
                        "surface_emotion": "razor_cold_betrayed_resolve",
                        "hidden_underlying_emotion": "fierce_refusal_to_let_alistair_finch_use_his_cast_to_break_equity_residuals",
                    },
                    "needs": ["Confront Alistair Finch Monday morning and verify whether South Bank's Clean-Glass Residual Standard can shield Covent Garden's actors too"],
                    "intentions": "Demand an immediate meeting with Alistair Monday morning, and if Finch refuses to pull the zero-residual clause, walk straight across Waterloo Bridge Tuesday afternoon.",
                    "internal_monologue": "Julian warned me on Waterloo Bridge, and Alistair went right ahead and signed a zero-residual American stream behind my back anyway. My signature is not on that addendum, Alistair, wait until Tuesday.",
                    "offscreen_activity": "Reads Owen Pritchard's early digital splash exposing Alistair Finch's zero-residual US stream for Duke of York's and pulls his unsigned commercial broadcast addendum from his directing file.",
                },
            ],
        },
        "screenplay_beat": {"script": script206},
        "player_handoff": {
            "active_dilemma": "Monday dawn brings Owen Pritchard's front-page splash exposing Alistair Finch's zero-residual US stream without Halvorsen's consent AND Clive Henshaw's return straight from Copenhagen with Nordic Art-House's verdict.",
            "prompt": "Cut ten hours and fifty-five minutes past the fade-to-black to Monday morning, October 4, at 9:15 AM BST inside National Theatre's River Boardroom as Owen's front page explodes and Clive Henshaw drops Nordic Art-House's £280,000 Clean-Glass counter-offer.",
        },
    }

    # =========================================================================
    # BEAT 207: Mon Oct 4, 2027 - 08:15:00Z (+10h 55m from Beat 206; 9:15 AM BST / 4:15 AM EDT, wait: let's make it 12:15 PM BST / 7:15 AM EDT so Martha & Greg are awake at 7:15 AM EDT! Let's check: 2027-10-04T11:15:00Z = 12:15 PM BST / 7:15 AM EDT! Much more realistic for NYC!)
    # Wait: let's check monotonic delta: Beat 206 = 2027-10-03T21:20:00Z (10:20 PM BST).
    # Beat 207 = 2027-10-04T11:15:00Z (+13h 55m; Mon Oct 4, 12:15 PM BST / 7:15 AM EDT)!
    # National Theatre South Bank, River Boardroom (linked live to St. Mark NYC).
    # FADE IN past Beat 206's fade-to-black!
    # Owen Pritchard's Monday front page confirms Finch's zero-residual US stream
    # AND reports Covent Garden insiders confirm Peter Halvorsen was never consulted!
    # Clive Henshaw steps straight off the morning Copenhagen flight with Nordic
    # Art-House Consortium's bombshell split: Nordic broke away from Thames Broadcast
    # and signed a £280,000 CLEAN-GLASS COUNTER-OFFER, Ewan's brass-pinned fixed
    # wide 35mm lens, zero algorithmic clips, FULL Priya Subramanian perpetual
    # Equity UK/US global residuals across all five leads + Claire, and £12 regional
    # UK/European cinema access, YET £170,000 SHORT of Thames Broadcast's £450K
    # right as Martha reports St. Mark Week 40 early advance hovering nervously at
    # 89.9% (0.1% under Clause Four!) ahead of Tuesday 5 PM's hard cutoff!
    # =========================================================================
    p207 = (
        "Cutting thirteen hours and fifty-five minutes past the fade-to-black into bright Monday midday, "
        "October 4, at 12:15 PM BST inside National Theatre's River Boardroom where Owen Pritchard's "
        "folded Monday front page sits beside Ewan MacAllister's two gleaming brass focus-lock pins, I "
        "sit with Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Tessa Byrne, "
        "Harriet Benton, Gareth Price, and Priya Subramanian facing Martha Rosen and Greg Okafor live at "
        "seven-fifteen AM in Manhattan. As Owen's headline confirms Alistair Finch signed a zero-residual "
        "American stream for Duke of York's October fourteenth without consulting Peter Halvorsen, "
        "sparking open fury inside Covent Garden, Clive Henshaw strides straight off his Heathrow train "
        "from Copenhagen and slaps Nordic Art-House Consortium's signed Clean-Glass Counter-Offer onto "
        "the oak: Nordic just broke cleanly free from Thames Broadcast's buyout syndicate to offer two "
        "hundred eighty thousand pounds with Ewan's brass-pinned single wide thirty-five-millimeter lens, "
        "zero algorithmic clips, full Priya Subramanian perpetual Equity UK and US global residuals "
        "including Claire, and twelve-pound regional UK and European cinemas! Instantly the brutal math "
        "bites hard when Martha snaps from Manhattan that two hundred eighty thousand leaves a one-"
        "hundred-seventy-thousand-pound endowment hole while Week Forty early advance sits at eighty-nine-"
        "point-nine percent, one-tenth below Clause Four, AND Daniel reminds everyone starkly that even "
        "brass-pinned wide glass still puts a permanent camera inside his live room. Refusing to blink "
        "with twenty-eight hours left until Tuesday five PM, I put every real cost in daylight: "
        '"Thank you for burning your own commercial retainer in Copenhagen to bring honest union ink back '
        "across the North Sea, Clive. Look straight at both brutal horns sitting beside Ewan's brass pins, "
        "everybody: Thames Broadcast offers four hundred fifty thousand by five o'clock tomorrow if we "
        "betray Priya's perpetual residuals and swallow a commercial trailer; Nordic Art-House offers two "
        "hundred eighty thousand with ironclad residuals, twelve-pound Manchester tickets, and zero zoom "
        "control, leaving a one-hundred-seventy-thousand-pound shortfall while St. Mark sits at eighty-"
        "nine-point-nine AND asking Daniel to drop his absolute zero-cameras line. Nobody votes rushed "
        "at noon: Martha and Greg push Nadia Osei's resident-cast story and university blocks hard in New "
        "York today, Priya audits Nordic's exact residual rider tonight, and tomorrow at four-forty-five "
        'on Ewan\'s Sitka spruce we call the unanimous roll call in broad daylight."'
    )
    script207 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - RIVER BOARDROOM - MIDDAY",
        "",
        "FADE IN.",
        "",
        "12:15 PM BST / 7:15 AM EDT. Crisp noon sun hits Owen Pritchard's Monday front page beside Ewan's two brass focus-lock pins. Travel-rumpled Clive Henshaw lays a thick Copenhagen folder onto the oak before Julian, Simone, Imogen, Rafael, Hannah, Callum, Daniel, Claire, Tessa, Harriet, Gareth, and Priya with Martha and Greg live on screen.",
        "",
        "CLIVE",
        f"""Just off the Heathrow train from Copenhagen, everybody, and yes, I saw Owen's front page exposing Alistair Finch signing a zero-residual American stream behind Peter Halvorsen's back! Now hear Nordic Art-House's answer: Katrin Lindstrom's European consortium just broke cleanly AWAY from Thames Broadcast! They signed a two-hundred-eighty-thousand-pound Clean-Glass Counter-Offer: Ewan's brass-pinned fixed wide thirty-five-millimeter lens only, zero close-ups, zero algorithmic clips, FULL Priya Subramanian perpetual Equity UK and US global residuals across all five leads AND Claire, plus twelve-pound cinemas across Manchester, Leeds, Glasgow, and Europe! {sc("N", "rule_or_effect", "trg_live_capture_broadcast_rights_dilemma", 75, {"activation_status": "firing", "intensity_level": "nordic_280k_clean_glass_vs_thames_450k_flat_buyout_28h_to_tue_5pm"}, "Clive Henshaw delivered Nordic Art-House's £280K Clean-Glass Counter-Offer splitting away from Thames Broadcast's £450K flat buyout", trigger_id="trg_live_capture_broadcast_rights_dilemma")}""",
        "",
        "PRIYA",
        "Reading Nordic's Clause Six right now: perpetual global streaming and theatrical residuals indexed directly to Beat One-Ninety's equal-pool standard! That is clean historic union paper, Clive!",
        "",
        "MARTHA (ON SCREEN)",
        f"""Hold your applause one second! Two hundred eighty thousand is one hundred seventy thousand pounds LESS than Thames Broadcast's four hundred fifty thousand! Seven-fifteen AM Broadway update: Week Forty early advance sits at eighty-nine-point-nine percent, one-tenth under Clause Four! Losing one hundred seventy grand wipes out three full years of Co-Op endowment cushion! {sc("W", "group_or_faction", "grp_production_equity", 50, {"alert_level": "st_mark_week_40_early_advance_89_9pct_colliding_with_170k_nordic_shortfall"}, "Martha reported St. Mark Week 40 hovering at 89.9% while Nordic's £280K left a £170K endowment gap below Thames Broadcast")}""",
        "",
        "Daniel picks up one of Ewan's cold machined brass pins, rolling it once between his fingertips with bleak, honest clarity.",
        "",
        "DANIEL",
        "And notice nobody asked the playwright the hardest half yet: even at two hundred eighty thousand with saintly residuals and brass pins locking the glass still, saying yes still puts a permanent recording device inside a room that was born to vanish at curtain. My single veto still sits live on this table.",
        "",
        "JULIAN",
        "Thank you for burning your own commercial retainer in Copenhagen to bring honest union ink back across the North Sea, Clive. Look straight at both brutal horns sitting beside Ewan's brass pins, everybody: Thames Broadcast offers four hundred fifty thousand by five o'clock tomorrow if we betray Priya's perpetual residuals and swallow a commercial trailer; Nordic Art-House offers two hundred eighty thousand with ironclad residuals, twelve-pound Manchester tickets, and zero zoom control, leaving a one-hundred-seventy-thousand-pound shortfall while St. Mark sits at eighty-nine-point-nine AND asking Daniel to drop his absolute zero-cameras line. Nobody votes rushed at noon: Martha and Greg push Nadia Osei's resident-cast story and university blocks hard in New York today, Priya audits Nordic's exact residual rider tonight, and tomorrow at four-forty-five on Ewan's Sitka spruce we call the unanimous roll call in broad daylight.",
        "",
        "IMOGEN",
        "Four-forty-five tomorrow on Scottish spruce, fifteen minutes before Thames Broadcast's clock dies. Sleep hard, Daniel; nobody here is rushing your pen.",
    ])

    beat207 = {
        "turn_metadata": {
            "beat_id": 207,
            "scene_title": "Monday Front Page and the Residual Counter-Strike",
            "location_id": "loc_nt_river_room",
            "in_world_timestamp": "2027-10-04T11:15:00Z",
            "in_world_day_label": "Monday, Oct 4, 2027 | 12:15 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 55 minutes",
            "calendar_check": "Advances monotonically +13h 55m from Beat 206 (Sun Oct 3 21:20:00Z -> Mon Oct 4 11:15:00Z; Monday 12:15 PM BST / 7:15 AM EDT). 28h 45m left to Tue Oct 5 5:00 PM BST cutoff.",
            "why_cut_here": "Snaps cleanly out of Beat 206's fade-to-black into the explosive twin crisis setting up Beat 208: Clive Henshaw splits Nordic Art-House free for a historic £280,000 Clean-Glass + full-residual offer, YET Martha's £170,000 gap / 89.9% Broadway cliff AND Daniel's unresolved single-veto purism forge a true HBO no-easy-answer crucible for Tuesday 4:45 PM.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clive and Priya want the Co-Op to ratify Nordic Art-House's £280K Clean-Glass residual breakthrough; Martha fears the £170K gap with St. Mark at 89.9%; Daniel wrestles with whether even brass-pinned glass betrays ephemeral live craft.",
                    "what_if_they_fail": "Any deadlock past Tuesday 5:00 PM kills Thames Broadcast AND potentially lets Nordic's Copenhagen window close while Finch's zero-residual US stream dominates Oct 14.",
                    "why_now": "28 hours 45 minutes until Tuesday 5:00 PM BST cutoff; 10 days until Oct 14 twin Thames openings.",
                },
                "value_charge_flip": "broadcast_options: predatory_monopoly -> brutal_two_horn_moral_and_financial_crucible",
                "active_opposition_and_clock": "28h 45m to Tue Oct 5 5 PM cutoff; St. Mark at 89.9% (0.1% below Clause Four); Alistair Finch's Monday front-page zero-residual stream live across the river.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: There is no magic third door anymore, £450K costs union residuals, £280K costs £170K of endowment cushion AND requires Daniel to surrender his absolute zero-camera stance, and walking away leaves Broadway exposed at 89.9% while Alistair Finch owns the global screen. SHOULD: Hold one final 28-hour daylight audit and call the unanimous roll call cleanly on Scottish spruce at 4:45 PM Tuesday.",
            "pressure_and_dilemma": "Every single faction in the room has a deeply valid point, Martha's solvency, Priya's union precedent, Imogen's £12 Manchester access, and Daniel's live-room sanctity.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone anchors Julian quietly beside the River Boardroom table as both weigh the two brutal horns.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "St. Mark at 89.9% sits 0.1% below Clause Four entering Week 40, amplifying the £170K shortfall between Thames Broadcast and Nordic Art-House.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Owen's front page confirms Finch's rival Oct 14 zero-residual stream while Covent Garden boils over Halvorsen's exclusion.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "28h 45m to Tuesday 5 PM cutoff; splits into Horn A (£450K Thames flat buyout) vs. Horn B (£280K Nordic Clean-Glass + full perpetual residuals) vs. Daniel's single veto.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "Imogen stands firmly with Nordic's Clean-Glass residual path while respecting Daniel's right to weigh his veto overnight.",
                },
                {
                    "trigger_id": "trg_blind_lens_acoustic_test_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_clive", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_priya", "npc_martha", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Nordic Art-House adopts Ewan's physical brass focus-lock pins and single wide 35mm lens as a binding contractual condition.",
                },
            ],
            "who_knows_what": {
                "npc_daniel": {
                    "knows": [
                        "Nordic Art-House offered £280,000 with brass-pinned wide 35mm glass, zero clips, and full perpetual Equity UK/US residuals",
                        "St. Mark sits at 89.9% and £170,000 separates Nordic from Thames Broadcast's predatory flat buyout",
                    ],
                    "falsely_believes": [
                        "Tomorrow's 4:45 PM roll call is purely an internal Co-Op showdown with zero outside catalyst walking through the stage door",
                    ],
                    "hides": [
                        "Deep quiet torment rolling Ewan's brass pin, realizing Simone's wide Lens One recognition and Imogen's labor solidarity have genuinely cracked his absolute certainty",
                    ],
                    "must_not_know": [
                        "That Peter Halvorsen just walked out of a furious Monday afternoon confrontation with Alistair Finch and is preparing to cross Waterloo Bridge to Lyttelton at 4:48 PM tomorrow",
                    ],
                    "nested_tom": [
                        "Daniel believes Julian will honor his single veto without guilt even if he kills £280,000 tomorrow afternoon",
                    ],
                },
            },
            "cause_and_effect": "Clive Henshaw breaks Nordic Art-House loose from Thames Broadcast for £280,000 on Priya's full perpetual residuals and Ewan's brass pins -> Because of that, the room locks onto two genuinely painful adult horns (£450K buyout vs. £280K clean glass with £170K gap and St. Mark at 89.9%) -> Irreversible consequence: Tuesday 4:45 PM on Scottish spruce becomes Season 4 Act I's razor-edge reckoning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Instantly cheers and abandons his lifelong conviction against cameras the second Nordic offers fair residuals.",
                    "original_chosen_reaction": "Rolls Ewan's cold brass pin quietly between his fingers and reminds the room that even saintly residuals still place a permanent camera inside a play born to vanish at curtain.",
                    "new_light_reframe": "Protects Daniel's philosophical dignity and ensures Beat 208's Act I cliffhanger carries genuine artistic and moral suspense.",
                    "voice_fingerprint_check": "Dry, piercing playwright restraint ('saying yes still puts a permanent recording device inside a room that was born to vanish at curtain').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear, unhurried steadiness holding four conflicting truths in view without tipping the scales behind anybody's back.",
                    "whole_life_pressure": "Twenty-eight hours to Tuesday's 4:45 PM roll call; nine days to October 14.",
                    "sensory_perceptions": {
                        "sight": "Daniel rolling Ewan's bright machined brass pin beside Owen Pritchard's Monday front page.",
                        "hearing": "Martha's sharp 7:15 AM New York voice citing 89.9% over the river room speaker.",
                        "touch_and_kinesthetics": "Warmth of Simone's quiet presence seated beside his elbow.",
                        "smell": "Fresh print newspaper, rain-damp tweed from Clive's coat, and strong coffee.",
                        "taste": "Black espresso.",
                    },
                    "triggered_memories": ["Beat 147 giving Daniel an uncoerced veto over coffee in Chelsea drizzle."],
                    "emotions": {
                        "surface_emotion": "grave_unflinching_balance",
                        "hidden_underlying_emotion": "deep_respect_for_every_person_fighting_honestly_around_this_table",
                    },
                    "needs": ["Let Priya audit Nordic's ink overnight, let Martha work New York's university blocks, and call Tuesday's 4:45 PM roll call clean on Scottish spruce"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Raw internal wrestling between honoring his playwright's vow of ephemeral live silence and seeing Clive burn his own career for honest union glass.",
                    "whole_life_pressure": "Twenty-eight hours until every eye on Ewan's Sitka spruce waits on his single-veto pen.",
                    "sensory_perceptions": {
                        "sight": "Clive Henshaw exhausted in rumpled tweed straight off the Copenhagen flight.",
                        "hearing": "Imogen telling him quietly nobody is rushing his pen.",
                        "touch_and_kinesthetics": "Cool smooth weight of Ewan's brass focus-lock pin against his thumb.",
                        "smell": "Coffee and ink.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Beat 185 hearing six hundred fifty strangers in Edinburgh hold eight seconds of living silence."],
                    "emotions": {
                        "surface_emotion": "quiet_haunted_stubbornness",
                        "hidden_underlying_emotion": "genuine_fear_of_making_the_wrong_call_either_way",
                    },
                    "needs": ["Walk along the Thames alone tonight and decide whether a brass-pinned wide 35mm lens betrays the room or saves it"],
                    "intentions": "Take Ewan's brass pin in his coat pocket and show up at 4:45 PM tomorrow ready to face the roll call honestly.",
                    "internal_monologue": "Brass used to click and trap an actor; now Ewan machined brass to lock a lens blind so it cannot steal Simone's eyes. Goddamn you, Clive Henshaw, why did you have to make this hard?",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp Mayfair irritation after Peter Halvorsen just slammed his unsigned broadcast addendum down on Alistair's Covent Garden desk.",
                    "whole_life_pressure": "Nine days before Duke of York's October 14 Opening Night; US commercial streaming partners expect cameras rigged next Monday.",
                    "sensory_perceptions": {
                        "sight": "Peter Halvorsen's cold back disappearing down the Duke of York's corridor with Nadia Patel right behind him.",
                        "hearing": "St. Martin's Lane traffic humming outside his velvet-curtained office.",
                        "touch_and_kinesthetics": "Crisp unsigned American streaming rider resting on mahogany.",
                        "smell": "Expensive leather and dry cologne.",
                        "taste": "Cold Earl Grey.",
                    },
                    "triggered_memories": ["Beat 179 watching Peter Halvorsen walk six apprentices past his 7:30 AM NDA memo into Sloane Square."],
                    "emotions": {
                        "surface_emotion": "icy_contained_annoyance",
                        "hidden_underlying_emotion": "sharp_alarm_that_halvorsen_might_actually_align_with_equity_uk_before_opening_night",
                    },
                    "needs": ["Contain Halvorsen before Tuesday evening and press Thames Broadcast to squeeze South Bank hard at 5 PM"],
                    "intentions": "Ring his West End solicitor immediately to inspect Halvorsen's broadcast-approval clause.",
                    "internal_monologue": "Twice now Peter Halvorsen has treated my commercial financing like an inconvenience. If he crosses Waterloo Bridge to talk union residuals with Julian Kaczmarek tomorrow, October fourteenth turns into a war across the entire West End.",
                    "offscreen_activity": "Clashes furiously with Peter Halvorsen in Covent Garden over the unauthorized zero-residual US stream and summons his solicitors to review Halvorsen's directing contract.",
                },
            ],
        },
        "screenplay_beat": {"script": script207},
        "player_handoff": {
            "active_dilemma": "Twenty-eight hours remain until Thames Broadcast's Tuesday 5:00 PM ultimatum: £450K flat buyout vs. Nordic Art-House's £280K Clean-Glass full-residual offer (£170K shorter with St. Mark hovering at 89.9% and Daniel holding his single veto).",
            "prompt": "Advance twenty-eight hours and thirty minutes to Tuesday afternoon, October 5, at 4:45 PM BST on Lyttelton's Sitka spruce deck for Beat 208's Season 4 Act I Cliffhanger as the roll call deadlocks and an unexpected ally steps through the stage door.",
        },
    }

    # =========================================================================
    # BEAT 208: Tue Oct 5, 2027 - 15:45:00Z (+1d 4h 30m from Beat 207; 4:45 PM BST / 11:45 AM EDT)
    # National Theatre South Bank, Lyttelton Stage (linked live to St. Mark NYC).
    # SEASON 4 ACT I CLIFFHANGER!
    # 15 minutes until Thames Broadcast's 5:00 PM BST cutoff; 9 days to Oct 14!
    # On Ewan MacAllister's Sitka spruce deck beside fresh white spike tape,
    # Callum's sideways chair, and Ewan's two bright machined BRASS FOCUS-LOCK PINS,
    # the entire Co-Op stands deadlocked across two brutal adult horns:
    #   - Horn A: Thames Broadcast £450K flat-fee buyout + 90s trailer (saves
    #     Martha's 5-year endowment while St. Mark sits at 89.9% midweek, 0.1%
    #     under Clause Four, yet destroys Equity perpetual residuals).
    #   - Horn B: Clive Henshaw & Nordic Art-House £280K Clean-Glass Counter-Offer
    #     (brass-pinned fixed wide 35mm lens, zero clips, full Priya Subramanian
    #     perpetual Equity UK/US residuals, £12 Manchester/regional cinemas, yet
    #     £170K shorter AND Daniel's single-veto pen still hangs motionless!).
    # AT 4:48 PM BST, THE ACT I CLIFFHANGER TWIST:
    # The Lyttelton stage door swings quietly open. PETER HALVORSEN walks alone
    # down the side aisle (no Finch, no press!) carrying his unsigned Duke of
    # York's US commercial broadcast addendum and his unclicked Beat 45 silver pen!
    # He announces in open Equity minutes that Alistair Finch's zero-residual
    # US stream just breached his Covent Garden directing contract, and asks
    # Julian, Priya, and Gareth flatly: IS YOUR CLEAN-GLASS PERPETUAL RESIDUAL
    # STANDARD OPEN TO BOTH HOUSES ACROSS THE THAMES BEFORE OCTOBER FOURTEENTH?!
    # 10 minutes on Thames Broadcast's clock, St. Mark at 89.9%, Daniel holding
    # his pen above Ewan's brass lock pin, and Peter Halvorsen waiting across
    # the spruce! FADE OUT.
    # =========================================================================
    p208 = (
        "Twenty-eight hours and thirty minutes later on Tuesday afternoon, October 5, at 4:45 PM BST, "
        "fifteen minutes before Thames Broadcast's immovable five o'clock cutoff and nine days ahead of "
        "October fourteenth's twin Thames openings, I stand on Ewan MacAllister's Sitka spruce deck "
        "beside Beat One's white spike tape, Callum's sideways chair, and Ewan's two bright brass "
        "focus-lock pins as the entire Co-Op reaches razor deadlock: Martha Rosen reports from St. Mark's "
        "screen that Week Forty still hovers at eighty-nine-point-nine percent, one-tenth under Clause "
        "Four, warning that rejecting four hundred fifty thousand leaves a one-hundred-seventy-thousand-"
        "pound endowment chasm; Priya Subramanian and Imogen Adeyemi hold Nordic Art-House's two-hundred-"
        "eighty-thousand-pound Clean-Glass residual rider ironclad beside Clive Henshaw; and Daniel stands "
        "silent with his single-veto pen hovering directly above Ewan's brass focus-lock pin. Then at "
        "four-forty-eight PM the heavy Lyttelton stage door swings quietly open, and Peter Halvorsen "
        "walks alone down the side aisle carrying his unsigned Duke of York's commercial streaming "
        "addendum beside his unclicked Beat Forty-Five silver pen, announcing straight into Gareth "
        "Price's open Equity minutes that Alistair Finch's zero-residual American broadcast just breached "
        "his Covent Garden directing contract, and asking plainly whether our Clean-Glass Perpetual "
        "Residual Standard is open to BOTH companies across the Thames before October fourteenth! "
        "Looking across Ewan's brass pins at Daniel's poised pen, Martha's flashing clock, Priya's red "
        "union ink, and Peter Halvorsen standing ten feet from our white spike tape with ten minutes left "
        "until five o'clock, I hold the entire river dead still: "
        '"Ten minutes to five o\'clock, everybody, and nobody moves a pen until we hear every word Peter '
        "Halvorsen just carried across Waterloo Bridge. Forty-seven weeks ago one tarnished brass lighter "
        "clicked on white spike tape to force a room to obey; today Ewan's machined brass pins sit right "
        "here to lock a camera blind so five actors and a playwright stay sovereign. Look at the whole "
        "board at four-fifty PM: St. Mark hovers at eighty-nine-point-nine percent, Thames Broadcast's "
        "flat buyout expires in six hundred seconds, Nordic Art-House's two-hundred-eighty-thousand-pound "
        "Clean-Glass ink waits on Daniel's single veto, and now Covent Garden's own director just walked "
        "into our open Equity minutes asking to stand beside Priya Subramanian against zero-residual "
        "streaming across BOTH sides of the Thames. Gareth and Greg, keep the ledger wide open; Daniel, "
        'Peter, Martha, and Simone, ten minutes left before five o\'clock changes London and Broadway forever."'
    )
    script208 = "\n".join([
        "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON STAGE - LATE AFTERNOON",
        "",
        "4:45 PM BST / 11:45 AM EDT. Autumn sunset slants dim through upper loading glass onto Ewan's Sitka spruce, white spike tape, Callum's sideways chair, and two gleaming brass focus-lock pins. Julian, Simone, Imogen, Rafael, Hannah, Callum, Daniel, Claire, Tessa, Harriet, Clive, Priya, and Gareth face Martha and Greg on screen.",
        "",
        "MARTHA (ON SCREEN)",
        "Fifteen minutes to five o'clock London time, everybody: St. Mark Week Forty midweek advance just hit eighty-nine-point-nine percent, one-tenth under Clause Four! Thames Broadcast's four hundred fifty thousand dies at five sharp; Nordic's two hundred eighty thousand leaves a one-hundred-seventy-thousand-pound chasm!",
        "",
        "PRIYA",
        "And Thames Broadcast's flat buyout still breaks Equity UK and US streaming residuals permanently! Nordic's Clean-Glass rider is certified spotless, Clive!",
        "",
        "Daniel holds his red pen suspended motionless one inch above Ewan's bright brass focus-lock pin.",
        "",
        "DANIEL",
        "Four-forty-eight PM. Say yes to brass-pinned glass and I surrender an unrecorded room forever; say no and Martha faces winter alone while Alistair Finch owns every screen on earth.",
        "",
        "A heavy steel latch clicks softly upstage. The Lyttelton stage door swings open. PETER HALVORSEN walks quietly down the side aisle wholly alone, holding an unsigned commercial broadcast addendum beside his unclicked Beat 45 silver pen.",
        "",
        "HALVORSEN",
        f"""Forgive the unannounced visit, Julian, Gareth, and Priya; Alistair does not know I crossed Waterloo Bridge. This morning Alistair's solicitors told me to sign this zero-residual American streaming rider for Duke of York's October fourteenth or face breach action. I left my unsigned paper right here in broad daylight. Plain question before your five o'clock clock strikes: is your Equity Clean-Glass Perpetual Residual Standard closed to South Bank alone, or can two rival houses across the Thames force both syndicates to pay honest union glass together before October fourteenth? {sc("M", "person_or_agent", "npc_halvorsen", 75, {"location": "loc_lyttelton_stage", "emotional": "razor_cold_betrayed_resolve -> fierce_historic_trans_thames_solidarity", "knowledge_gained": "Walked directly onto Lyttelton's stage at 4:48 PM with his unsigned Duke of York's broadcast addendum proposing a joint cross-Thames Clean-Glass residual front"}, "Peter Halvorsen crossed Waterloo Bridge alone at 4:48 PM with his unsigned streaming addendum proposing a joint cross-Thames Clean-Glass residual standard")}""",
        "",
        "Dead electric silence rings across pale Sitka spruce. Priya Subramanian blinks once sharply; Simone's dark eyes lock straight onto Julian.",
        "",
        "JULIAN",
        f"""Ten minutes to five o'clock, everybody, and nobody moves a pen until we hear every word Peter Halvorsen just carried across Waterloo Bridge. Forty-seven weeks ago one tarnished brass lighter clicked on white spike tape to force a room to obey; today Ewan's machined brass pins sit right here to lock a camera blind so five actors and a playwright stay sovereign. Look at the whole board at four-fifty PM: St. Mark hovers at eighty-nine-point-nine percent, Thames Broadcast's flat buyout expires in six hundred seconds, Nordic Art-House's two-hundred-eighty-thousand-pound Clean-Glass ink waits on Daniel's single veto, and now Covent Garden's own director just walked into our open Equity minutes asking to stand beside Priya Subramanian against zero-residual streaming across BOTH sides of the Thames. Gareth and Greg, keep the ledger wide open; Daniel, Peter, Martha, and Simone, ten minutes left before five o'clock changes London and Broadway forever. {sc("M", "person_or_agent", "pc_julian", 75, {"location": "loc_lyttelton_stage", "emotional": "grave_unflinching_balance -> razor_season_4_act_1_cliffhanger_command"}, "Julian stood squarely at Season 4 Act I's 4:50 PM cliffhanger with 10 minutes on Thames Broadcast's clock, St. Mark at 89.9%, Daniel poised over Ewan's brass pin, and Peter Halvorsen offering a joint cross-Thames residual alliance")}""",
        "",
        "FADE OUT.",
    ])

    beat208 = {
        "turn_metadata": {
            "beat_id": 208,
            "scene_title": "Fifteen Minutes to Five Across the River",
            "location_id": "loc_lyttelton_stage",
            "in_world_timestamp": "2027-10-05T15:45:00Z",
            "in_world_day_label": "Tuesday, Oct 5, 2027 | 4:45 PM BST",
        },
        "author_simulation": {
            "time_step_duration": "1 day 4 hours 30 minutes",
            "calendar_check": "Advances monotonically +1d 4h 30m from Beat 207 (Mon Oct 4 11:15:00Z -> Tue Oct 5 15:45:00Z; Tuesday 4:45 PM BST / 11:45 AM EDT). 10 minutes left to Thames Broadcast 5:00 PM BST cutoff; 9 days to Oct 14 twin Thames openings.",
            "why_cut_here": "Delivers a taut, grounded HBO Season 4 Act I Cliffhanger uniting every active Season 4 thread: 10 minutes on Thames Broadcast's £450K cutoff, St. Mark hovering 0.1% below Clause Four at 89.9%, Daniel's single-veto pen suspended above Ewan's brass focus-lock pin (inverting Beat 1's brass lighter), AND Peter Halvorsen walking alone onto Lyttelton's spruce with his unsigned Duke of York's streaming addendum asking to forge a cross-Thames Clean-Glass residual front!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Martha wants £450K endowment solvency before 5 PM; Priya and Imogen demand Nordic's Clean-Glass residuals; Daniel weighs his zero-camera veto; Peter Halvorsen wants a joint cross-Thames Equity Clean-Glass stand against Alistair Finch's zero-residual US stream.",
                    "what_if_they_fail": "Ten minutes decides whether the Co-Op fractures over money vs. residuals, loses Broadway to Clause Four, or transforms a two-house London rivalry into an industry-wide Clean-Glass coalition.",
                    "why_now": "4:50 PM BST Tuesday Oct 5: exactly 600 seconds to Thames Broadcast's 5:00 PM cutoff and 9 days before October 14.",
                },
                "value_charge_flip": "act_1_deadlock: agonizing_internal_stalemate -> seismic_cross_thames_alliance_cliffhanger",
                "active_opposition_and_clock": "10 minutes to 5:00 PM BST Thames Broadcast cutoff; St. Mark at 89.9% (0.1% below Clause Four); Alistair Finch's Covent Garden solicitors threatening Halvorsen; 9 days to Oct 14 twin openings.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: All six active triggers collide live on Scottish spruce with 600 seconds left, Broadway at 89.9%, £450K flat buyout vs. £280K Clean-Glass (£170K short), Daniel's single veto poised over Ewan's brass lock pin, and Peter Halvorsen risking breach action across Waterloo Bridge. SHOULD: Cut razor-sharp at 4:50 PM right as the irrevocable Season 4 Act II decision hangs in midair.",
            "pressure_and_dilemma": "Joining Halvorsen's cross-Thames Clean-Glass stand could blow Alistair Finch's zero-residual monopoly wide open, OR trigger a massive West End legal war right as St. Mark fights 89.9% in Manhattan!",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone's steady gaze locks straight onto Julian across Scottish spruce as both face the 10-minute cliffhanger as full equals.",
                },
                {
                    "trigger_id": "trg_transatlantic_coop_guild_charter",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"],
                    "interaction_or_collision": "St. Mark sits at 89.9% (0.1% below Clause Four) five days before Week 40 closes Sunday Oct 10.",
                },
                {
                    "trigger_id": "trg_south_bank_autumn_repertory_transfer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_tessa", "npc_martha", "npc_harriet", "npc_alistair", "npc_halvorsen"],
                    "interaction_or_collision": "Collides explosively as Duke of York's own director Peter Halvorsen crosses Waterloo Bridge into Lyttelton nine days before Oct 14.",
                },
                {
                    "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_claire", "npc_martha", "npc_tessa", "npc_harriet", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "600 seconds remain until Thames Broadcast's £450K cutoff while Nordic's £280K Clean-Glass ink awaits Daniel's single-veto pen.",
                },
                {
                    "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"],
                    "interaction_or_collision": "Imogen Adeyemi stands as equal fifth lead beside Simone, Rafael, Hannah, and Callum ready to cast her binding broadcast vote.",
                },
                {
                    "trigger_id": "trg_blind_lens_acoustic_test_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_clive", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_priya", "npc_martha", "npc_gareth", "npc_greg"],
                    "interaction_or_collision": "Ewan's physical brass focus-lock pins sit center stage as the tangible foundation of a potential cross-Thames Clean-Glass standard.",
                },
            ],
            "who_knows_what": {
                "npc_halvorsen": {
                    "knows": [
                        "Alistair Finch's solicitors threatened him with breach action over refusing to sign the zero-residual US streaming addendum for Duke of York's",
                        "South Bank's Co-Op has ten minutes left on Thames Broadcast's cutoff while Nordic Art-House's £280K Clean-Glass offer and Ewan's brass pins sit right on Lyttelton's stage",
                    ],
                    "falsely_believes": [
                        "Julian and Daniel have already reached an internal consensus to take Nordic's Clean-Glass deal if they can close the financial gap",
                    ],
                    "hides": [
                        "Rare, fiery conviction risking his own West End payday because Nadia Patel and his Covent Garden cast deserve perpetual residuals just as much as South Bank",
                    ],
                    "must_not_know": [
                        "How fiercely Daniel is still wrestling with his single veto even over brass-pinned wide glass, OR how Alistair Finch will retaliate within hours once Covent Garden learns Halvorsen crossed the bridge",
                    ],
                    "nested_tom": [
                        "Halvorsen believes Priya Subramanian and Gareth Price realized instantly that a two-house Clean-Glass coalition across both banks of the Thames changes British theater law overnight",
                    ],
                },
            },
            "cause_and_effect": "Ten minutes before Thames Broadcast's 5 PM cutoff with St. Mark at 89.9% and Daniel suspended above Ewan's brass lock pin -> Because of that, Peter Halvorsen walks alone across Waterloo Bridge carrying his unsigned zero-residual addendum to propose a joint cross-Thames Clean-Glass union front -> Irreversible consequence: Season 4 Act I cuts to black on an electrifying institutional and artistic cliffhanger launching Chunk 16 (Beats 209-224).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_halvorsen",
                    "obvious_cliche_reaction": "Quits Duke of York's dramatically to join Julian's company.",
                    "original_chosen_reaction": "Remains strictly loyal to his own Covent Garden cast and October 14 Hargrave opening, crossing Waterloo Bridge solely to propose a joint cross-Thames Clean-Glass union standard so BOTH rival houses force honest residuals.",
                    "new_light_reframe": "Preserves the sporting October 14 artistic rivalry while elevating the labor/craft fight into a prestige-TV watershed.",
                    "voice_fingerprint_check": "Unsentimental, crisp Chicago-West End craftsman steel ('can two rival houses across the Thames force both syndicates to pay honest union glass together before October fourteenth?').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Electric clarity seeing forty-seven weeks of craft, brass, and open ledgers converge into one ten-minute hinge.",
                    "whole_life_pressure": "600 seconds to 5:00 PM BST; St. Mark at 89.9%; nine days to October 14.",
                    "sensory_perceptions": {
                        "sight": "Peter Halvorsen standing ten feet from Beat 1's white spike tape beside Ewan's gleaming brass pins and Daniel's suspended red pen.",
                        "hearing": "Autumn silence holding across 890 empty Lyttelton seats while Manhattan hums on speaker.",
                        "touch_and_kinesthetics": "Calm steadiness of both boots planted square on Scottish spruce.",
                        "smell": "Resinous Sitka spruce and cool Thames evening air drifting through the open stage door.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 1 clicking tarnished brass on Hell's Kitchen spike tape, versus Ewan's machined brass pins locking a camera blind today."],
                    "emotions": {
                        "surface_emotion": "razor_season_4_act_1_cliffhanger_command",
                        "hidden_underlying_emotion": "exhilarated_humble_clarity_facing_the_biggest_ten_minutes_of_season_four",
                    },
                    "needs": ["Steer the final ten minutes before 5:00 PM BST across Daniel's veto, Martha's 89.9% Broadway cliff, Nordic's £280K, and Peter Halvorsen's cross-Thames offer"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Cold adrenaline steadied by pure craftsman certainty, he refuses to let Alistair Finch sell his actors' futures for zero residuals.",
                    "whole_life_pressure": "Alistair Finch's solicitors expect his signed streaming rider by 6:00 PM tonight or threaten formal breach proceedings.",
                    "sensory_perceptions": {
                        "sight": "Ewan's gleaming brass focus-lock pins beside Callum's plain sideways wooden chair on pale spruce.",
                        "hearing": "Julian naming the whole ten-minute board cleanly into Equity minutes.",
                        "touch_and_kinesthetics": "Crisp edge of his unsigned Covent Garden addendum and cool silver barrel of his unclicked Beat 45 pen.",
                        "smell": "Scottish timber and cool October river wind.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Beat 179 walking six adult apprentices past Finch's 7:30 AM memo into Sloane Square."],
                    "emotions": {
                        "surface_emotion": "fierce_historic_trans_thames_solidarity",
                        "hidden_underlying_emotion": "quiet_respect_knowing_julian_will_not_blink_in_the_next_ten_minutes",
                    },
                    "needs": ["Hear whether Julian, Daniel, Priya, and the five leads will forge a joint Clean-Glass standard before 5:00 PM strikes"],
                    "intentions": "Stand squarely on Lyttelton's side aisle through the final ten-minute vote.",
                    "internal_monologue": "Ten minutes to five o'clock, Ewan's brass pins gleaming on raw spruce, and Alistair still thinks he owns both sides of the river. Let us see what Daniel writes on that ledger.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_owen",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp journalistic instinct waiting by Waterloo Bridge with a fresh notebook after his Covent Garden source tipped him that Peter Halvorsen just walked south.",
                    "whole_life_pressure": "Tomorrow morning's arts edition locks in six hours.",
                    "sensory_perceptions": {
                        "sight": "Sunset copper reflecting off Waterloo Bridge concrete toward the National Theatre stage door.",
                        "hearing": "Evening riverboats and traffic roaring over the Thames.",
                        "touch_and_kinesthetics": "Notebook tucked tight inside his wool raincoat.",
                        "smell": "Thames air and diesel.",
                        "taste": "Cold black tea.",
                    },
                    "triggered_memories": ["Beat 116 standing outside Sloane Square steps at 6:10 PM print lock."],
                    "emotions": {
                        "surface_emotion": "electrified_watchful_patience",
                        "hidden_underlying_emotion": "certainty_that_the_biggest_british_theater_story_of_2027_is_happening_behind_that_steel_door",
                    },
                    "needs": ["Stay strictly outside the stage door until someone invites him in on the record after 5:00 PM"],
                    "intentions": "Wait respectfully at the public riverwalk cafe until 5:15 PM.",
                    "internal_monologue": "Peter Halvorsen crossed Waterloo Bridge alone carrying an unsigned legal folder twelve minutes before Thames Broadcast's cutoff. Stay patient on the terrace, Owen, five o'clock is about to shake Fleet Street.",
                    "offscreen_activity": "Waits respectfully outside on the South Bank terrace after learning Peter Halvorsen crossed Waterloo Bridge alone toward Lyttelton ahead of the 5:00 PM cutoff.",
                },
            ],
        },
        "screenplay_beat": {"script": script208},
        "player_handoff": {
            "active_dilemma": "SEASON 4 ACT I CLIFFHANGER (BEAT 208, 208 CUMULATIVE BEATS): Ten minutes remain until Thames Broadcast's 5:00 PM BST £450K cutoff, St. Mark sits at 89.9% (0.1% below Clause Four), Daniel's single-veto pen hovers above Ewan's machined brass focus-lock pin over Nordic Art-House's £280K Clean-Glass offer (£170K shorter), and Peter Halvorsen just crossed Waterloo Bridge alone with his unsigned Duke of York's streaming addendum asking to forge a joint cross-Thames Clean-Glass residual front before October 14!",
            "prompt": "Launch Season 4 Act II (Chunk 16, Beats 209-224) at 4:50 PM BST Tuesday, October 5, resolving the 10-minute Clean-Glass / cross-Thames residual vote, fighting Week 40's 89.9% Clause Four storm in Manhattan, and racing toward October 14's twin Thames Openings!",
        },
    }

    return [(p205, beat205), (p206, beat206), (p207, beat207), (p208, beat208)]


def build_chunk_15_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        build_chunk_15_part_a()
        + build_chunk_15_part_b()
        + build_chunk_15_part_c()
        + build_chunk_15_part_d()
    )


def append_curated_chunk_15_qa(qa_path: Path) -> int:
    """Append high-signal Beat 1->208 cross-season multi-hop, trigger-collision, and Season 4 Act I QA items."""
    existing_lines = [ln for ln in qa_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing_lines) + 1

    curated: list[dict[str, Any]] = [
        {
            "category": "season_4_fifth_seat_equal_cast_and_naomi_continuity",
            "target_entity": "trg_five_seat_repertory_equal_cast_pact",
            "evidence_beats": [66, 188, 190, 193, 195, 196, 199, 204, 205],
            "question": "How did the Co-Op replace Naomi Delgado for National Theatre South Bank without violating Season 3's permanent reality or celebrity star-hierarchy invariants, and how did her successor immediately reshape the £450,000 live-capture fight across Beats 195-205?",
            "ground_truth": {
                "imogen_arc": "Honoring Naomi Delgado's permanent Chicago directing residency (which extended three sold-out weeks in Beat 199, with Naomi checking in solely via split-screen from Illinois beside her framed £4,800 Beat 190 voucher), the quartet ran open peer auditions on Beat 1's white spike tape laid over Ewan MacAllister's Sitka spruce at Lyttelton (Beat 195). Echoing Naomi's Beat 66 refusal to imitate Simone, 33-year-old Manchester/RSC veteran Imogen Adeyemi refused to copy Naomi's Chicago tempo, sparking territorial friction with Callum Reid before winning unanimous 4-0 peer ratification and killing South Bank marketing's BBC television star fallback (Beat 196). Julian planted trg_five_seat_repertory_equal_cast_pact granting Imogen full equal fifth co-lead status, Beat 190's 40% equal pool parity, a 10-day director-free peer integration window (completed cleanly on Day 10 in Beat 205), AND an immediate equal fifth actor vote on the £450K camera offer. Imogen first broke the room's anti-camera consensus by championing £12 regional Manchester/Leeds cinema access for working-class families (Beat 196), then stunned Martha Rosen on Friday Oct 1 (Beat 204) by siding fiercely with Equity negotiator Priya Subramanian against Thames Broadcast's £5,000 flat-fee buyout to protect Claire's and actors' perpetual residuals.",
            },
        },
        {
            "category": "cross_season_brass_and_entry_02b_lens_inversion",
            "target_entity": "trg_blind_lens_acoustic_test_protocol",
            "evidence_beats": [1, 12, 42, 90, 194, 198, 201, 202, 203, 205, 208],
            "question": "Trace how Beat 1's brass lighter (File 44-B), Beat 12's Vermont streaming refusal, and Beat 90's Entry 02-B ('Hold your blink across that comma') collided with Clive Henshaw's 18 dB Blind-Lens Test across Beats 194-208, and what physical hardware Ewan MacAllister built in response.",
            "ground_truth": {
                "blind_lens_chain": "After Clive Henshaw (46) pitched two fixed rear-circle acoustic lenses and Priya Subramanian (38) exposed Paragraph 11's 15-second clip-slicing and Schedule Four's £1,500 buyout (Beat 194), Simone linked Beat 12's Vermont streaming pilot refusal and Beat 90's Entry 02-B blink cue straight to Clive's 50mm barrel, asking if glass becomes a new brass lighter (Beat 198). Julian planted trg_blind_lens_acoustic_test_protocol (one unedited 25-minute Sept 28 test strictly <=18.0 dB, zero cranes, zero retakes, automatic irreversible termination on breach). When Lyttelton's cooling vents measured 21.0 dB Monday (Beat 201), Ewan MacAllister lined Sitka spruce baffles with spare Scottish wool felt overnight to certify 15.4 dB Tuesday (Beat 202). Though all five actors forgot the lenses for 18 scorching minutes as Imogen and Callum broke open Act Two, Clive's documentary thumb instinctively pulled Lens Two 2mm tighter onto Simone's eyes during Daniel's 8-second silence, triggering Daniel's booth shutdown. During playback (Beat 203), Daniel tied the 2mm pull directly to Beat 90's Entry 02-B while Simone recognized austere whole-room honesty in unmoved wide Lens One; Clive owned his slip and asked Ewan MacAllister to machine two physical brass focus-lock pins (unveiled in Beat 205 and centered in Beat 208) immobilizing a single wide 35mm lens forever, visually inverting Beat 1's brass cue into brass restraint.",
            },
        },
        {
            "category": "clause_four_strike_vs_nordic_split_and_halvorsen_cliffhanger",
            "target_entity": "trg_live_capture_broadcast_rights_dilemma",
            "evidence_beats": [45, 180, 193, 197, 199, 203, 204, 205, 207, 208],
            "question": "Explain the multi-trigger collision driving the Beat 208 Season 4 Act I Cliffhanger (4:45-4:50 PM BST Tue Oct 5), including exact St. Mark Broadway percentages, Thames Broadcast vs. Nordic Art-House figures, and why Peter Halvorsen crossed Waterloo Bridge alone.",
            "ground_truth": {
                "act_1_cliffhanger": "Without Simone, Rafael, or Naomi on Forty-Fourth Street, St. Mark's Broadway advance slid from 91.1% (Beat 193) to 90.4% (Beat 198) to 90.2% Week 38 close (Beat 199) before a New York transit storm dropped Week 39 to 89.7% (Beats 204-205), firing Clause Four's Week One Strike under trg_transatlantic_coop_guild_charter while Week 40 hovered at 89.9% (Beats 207-208). Meanwhile Thames Broadcast rejected perpetual residuals with a 72-hour ultimatum extended to Tuesday Oct 5 5:00 PM BST (Beats 203-204), prompting Clive Henshaw to fly to Copenhagen and break Katrin Lindstrom's Nordic Art-House Consortium free for a £280,000 Clean-Glass Counter-Offer (brass-pinned wide 35mm lens, zero clips, full Priya Subramanian perpetual Equity UK/US residuals, £12 regional cinemas, leaving a £170,000 shortfall below Thames Broadcast's £450K while Daniel's single-veto pen still hung undecided in Beats 207-208). Across the Thames, after boasting on Waterloo Bridge about Duke of York's 89% advance (Beat 197, where Halvorsen first heard of unauthorized camera talks and noted Beat 180's Nadia Patel is now his paid Associate Director), Alistair Finch bypassed Thames Broadcast to sign a rival zero-residual US commercial stream for Duke of York's Oct 14 without consulting Halvorsen (Beats 205, 207). At 4:48 PM BST in Beat 208, 10 minutes before Thames Broadcast's 5:00 PM cutoff, Peter Halvorsen walked alone onto Lyttelton's spruce carrying his unsigned Covent Garden streaming addendum and unclicked Beat 45 silver pen, asking whether the Co-Op's Clean-Glass Perpetual Residual Standard is open to BOTH rival houses across the Thames before October 14.",
            },
        },
        {
            "category": "offstage_parity_southwark_home_evolution",
            "target_entity": "trg_offstage_parity_vow",
            "evidence_beats": [13, 64, 189, 200, 201, 206, 207],
            "question": "How did trg_offstage_parity_vow evolve across Beats 200-201 and 206-207 inside Julian and Simone's autumn Borough/Southwark flat?",
            "ground_truth": {
                "southwark_parity": "Honoring Beat 189's Edinburgh promise to build autumn together under one roof rather than living out of Heathrow gates, Julian and Simone kept Beat 64's Grove Street brass key right beside their plain Southwark latch key with phones dark off the clock. In Beat 200 (after St. Mark's 90.2% close), Julian admitted his honest pull between archival permanence and fleeting presence while Simone voiced her unguarded conflict over Imogen's Manchester mother versus Beat 12's Vermont pilot before sharing earned closeness cutting cleanly to Monday morning's 21.0 dB acoustic shock (Beat 201). In Beat 206 (after St. Mark's certified 89.7% Clause Four Strike and Finch's US stream bombshell), Simone caught Julian silently counting Broadway spreadsheets at dark glass and called out his solitary-martyr reflex under Offstage Parity, anchoring him cleanly before Monday's £280K Copenhagen counter-offer (Beat 207).",
            },
        },
    ]

    with qa_path.open("a", encoding="utf-8") as f:
        for item in curated:
            full_item = {"qa_id": f"rpg_qa_{next_id:04d}", **item}
            f.write(json.dumps(full_item, ensure_ascii=False) + "\n")
            next_id += 1
    return next_id - 1


def append_chunk_16_handoff_brief(handoff_path: Path) -> None:
    """Append Season 4 Act II Launchpad Brief (Chunk 16: Beats 209-224)."""
    extra = """
---

## 3. Season 4 Act II Launchpad Brief (Chunk 16: Beats 209-224: *The Cross-Thames Clean-Glass Front & October Fourteenth*)

### Season 4 Act I Settled Ledger (Beats 193-208: Closed & Irreversible)
1. **South Bank Load-In & Permanent Naomi Continuity (Beats 193, 195-196, 199, 205):** Three weeks after Edinburgh, Ewan MacAllister installed his Sitka spruce deck with machined brass bushings onto National Theatre South Bank's Lyttelton stage beside Beat 1's white spike tape (Beat 193). Naomi Delgado remains permanently in Chicago where her Sept 1 storefront directing premiere extended three sold-out weeks (brief grounded video check-in in Beat 199 beside her framed £4,800 Beat 190 voucher). On white spike tape (Beat 195), 33-year-old Manchester/RSC veteran **Imogen Adeyemi** refused to imitate Naomi's Chicago tempo, sparked sharp territorial friction with Callum Reid, won unanimous 4-0 quartet ratification killing South Bank marketing's BBC TV star fallback, and signed `trg_five_seat_repertory_equal_cast_pact` (Beat 196: full equal fifth co-lead status, 40% equal pool parity, 10-day director-free peer integration completed triumphantly on Day 10 in Beat 205, plus immediate equal fifth broadcast vote).
2. **Clive Henshaw, Priya Subramanian & The Blind-Lens Test (Beats 194, 198, 201-203, 205):** British live-capture director **Clive Henshaw (46)** disarmed Daniel's crane caricature with two fixed rear-circle lenses while Equity UK broadcast negotiator **Priya Subramanian (38)** exposed Thames Broadcast's Paragraph 11 15-second algorithmic clip-slicing and Schedule Four's £1,500 flat buyout (Beat 194). Linking Beat 12's Vermont pilot refusal and Beat 90's Entry 02-B blink cue straight to Clive's 50mm glass, Simone and Julian planted `trg_blind_lens_acoustic_test_protocol` (Beat 198: one unedited 25-minute test strictly <=18.0 dB). Ewan MacAllister's wool-lined Sitka spruce baffles dropped Lyttelton's 21.0 dB cooling vents to **15.4 dB** (Beats 201-202); for 18 scorching minutes all five leads forgot glass existed as Imogen and Callum broke Act Two wide open, yet Clive's instinctive 2mm focus pull on Lens Two onto Simone's silence triggered Daniel's stop. Playback (Beat 203) vindicated Daniel on Lens Two while astonishing Simone on unmoved wide Lens One, prompting Clive to ask Ewan to machine **two physical brass focus-lock pins** (unveiled in Beat 205) immobilizing one wide 35mm lens forever.
3. **Clause Four Strike, Nordic Split & The Beat 208 Cliffhanger (Beats 197, 203-205, 207-208):** Without its original marquee leads, St. Mark slipped from 91.1% -> 90.4% -> 90.2% Week 38 -> **89.7% certified Week 39** (firing Clause Four Week One Strike!) with Week 40 hovering at **89.9%** (0.1% below Clause Four!). After Imogen shocked Martha by siding fiercely with Priya against flat-fee buyouts (Beat 204), Clive flew to Copenhagen and broke Katrin Lindstrom's **Nordic Art-House Consortium** free from Thames Broadcast with a **£280,000 Clean-Glass Counter-Offer** (brass-pinned fixed wide 35mm lens, zero clips, full Priya perpetual Equity UK/US global residuals across all five leads + Claire, £12 Manchester/Leeds/European cinemas, leaving a **£170,000 shortfall** below Thames Broadcast's £450K flat buyout while Daniel's single-veto pen stays live!). Across Waterloo Bridge, after flexing Duke of York's 89% advance (Beat 197, where Beat 180's Nadia Patel is now Halvorsen's paid Associate Director), Alistair Finch signed a rival zero-residual US commercial stream for Duke of York's Oct 14 without consulting Peter Halvorsen (Beats 205, 207). At **4:48 PM BST Tuesday Oct 5 (Beat 208)**, 10 minutes before Thames Broadcast's 5:00 PM cutoff, **Peter Halvorsen** walked alone onto Lyttelton's Sitka spruce carrying his unsigned Covent Garden streaming addendum and unclicked Beat 45 silver pen, asking whether the Co-Op's Clean-Glass Perpetual Residual Standard is open to **both** rival houses across the Thames before October 14!

### Active Triggers Entering Season 4 Act II (All 6 Live & Colliding)
1. **`trg_offstage_parity_vow`** (`active`: Julian & Simone, sharing their Southwark/Borough flat beside Beat 64's key & their London key).
2. **`trg_transatlantic_coop_guild_charter`** (`active`: St. Mark on Week One Clause Four Strike at 89.7%; Week 40 hovering at 89.9% ahead of Sunday Oct 10 close!).
3. **`trg_south_bank_autumn_repertory_transfer`** (`active`: 9 days to October 14 twin Thames Openings, Lyttelton vs. Duke of York's!).
4. **`trg_live_capture_broadcast_rights_dilemma`** (`active`: 10 minutes left to 5:00 PM BST Thames Broadcast cutoff; £450K flat buyout vs. £280K Nordic Clean-Glass + £170K gap + Daniel's single veto!).
5. **`trg_five_seat_repertory_equal_cast_pact`** (`active`: Day 10 peer integration complete; Imogen Adeyemi holds permanent equal 5th co-lead billing, 40% equal pool parity, and equal broadcast vote).
6. **`trg_blind_lens_acoustic_test_protocol`** (`active`: Ewan's physical brass focus-lock pins + 15.4 dB wool-lined spruce baffles poised to anchor a cross-Thames Clean-Glass standard with Peter Halvorsen).
"""
    with handoff_path.open("a", encoding="utf-8") as f:
        f.write(extra)


def main() -> None:
    engine = ensure_chunk_14_checkpoint()
    beats = build_chunk_15_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 15, got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_metrics: list[dict[str, Any]] = []

    print(
        f"Building Chunk 15 Season 4 Act I (Beats 193-208) for {engine.title} "
        f"from checkpoint beat_count={engine.beat_count}..."
    )
    for offset, (player_input, beat_json) in enumerate(beats, start=193):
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

    assert engine.beat_count == 208, f"Expected 208 cumulative beats, got {engine.beat_count}"

    chronicle_summary = (
        "Three weeks after Edinburgh, Ewan MacAllister's Sitka spruce rolls onto National Theatre South Bank's "
        "Lyttelton stage for October 14's twin-bill clash across Waterloo Bridge with Alistair Finch and Peter "
        "Halvorsen's 89%-sold Duke of York's Hargrave while Naomi Delgado extends her Chicago storefront residency "
        "permanently. On Beat 1's white spike tape, Manchester/RSC veteran Imogen Adeyemi rejects Naomi imitation, "
        "kills a BBC star fallback, signs trg_five_seat_repertory_equal_cast_pact on equal terms, and backs £12 "
        "regional cinema access before siding fiercely with Equity negotiator Priya Subramanian against Thames "
        "Broadcast's flat residual buyouts. During Clive Henshaw's 15.4 dB wool-baffled Blind-Lens Test, Imogen "
        "and Callum unlock Act Two while Clive's 2mm Lens Two pull triggers Daniel's Beat 90 callback yet reveals "
        "wide Lens One honesty, inspiring Ewan's brass focus-lock pins. As St. Mark hits an 89.7% Clause Four Strike "
        "and Clive splits Nordic Art-House loose for £280,000 Clean-Glass, Halvorsen walks alone onto Lyttelton "
        "ten minutes before 5 PM carrying his unsigned Finch streaming rider."
    )
    engine.arc_summaries.append({
        "chunk_index": 15,
        "beat_range": "193-208",
        "time_span": "2027-09-20T13:00:00Z -> 2027-10-05T15:45:00Z (15d 2h 45m across 16 sequential beats)",
        "summary": chronicle_summary,
    })

    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    em_dash_count = sp_text.count("—")
    assert em_dash_count == 0, f"FULL_SCREENPLAY.fountain contains {em_dash_count} em-dashes!"

    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    total_qa_with_curated = append_curated_chunk_15_qa(OUT_DIR / "benchmark_qa.jsonl")
    qa_info["total_qa_items"] = total_qa_with_curated

    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=16,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_16_handoff.md",
    )
    append_chunk_16_handoff_brief(handoff_path)

    chunk15_words = sum(m["clean_words"] for m in beat_metrics)
    cum_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    cum_total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    all_triggers = {tid: tr.status for tid, tr in engine.triggers.items()}

    summary = {
        "cumulative_beats": engine.beat_count,
        "chunk_15_beats": len(beats),
        "chunk_15_errors": total_errors,
        "chunk_15_warnings": total_warnings,
        "chunk_15_visible_words": chunk15_words,
        "chunk_15_avg_dialogue_ratio": round(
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
        "chunk_15_beat_metrics": beat_metrics,
        "screenplay": sp_info,
        "benchmark_qa": qa_info,
        "handoff_path": str(handoff_path),
        "world_state_path": str(OUT_DIR / "world_state.json"),
        "beats_jsonl_path": str(OUT_DIR / "beats.jsonl"),
    }
    print("\n=== CHUNK 15 (SEASON 4 ACT I) BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
