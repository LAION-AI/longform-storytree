#!/usr/bin/env python3
"""Build Chunk 20 (Beats 273-288, Season 5 - THE FINAL SEASON - Act II:
Ten Days to March Twenty-Fourth, Shared-Floor Fire & The Shubert Alley Crack)
for Scenario 02: The Fourth Wall Rehearsal.

Resumes reproducibly from the verified Chunk 19 checkpoint (beat_count == 272,
running build_chunk_19.py first if needed), advances 16 sequential HBO-grade beats
(Beats 273-288) with monotonic ISO timestamps (2028-03-14T14:30:00Z ->
2028-04-08T21:15:00Z, strictly honoring 2028 leap-year day-of-week math, US EDT
from Mar 12, and UK BST spring-forward on Sun Mar 26!), validates every beat via
validate_beat() asserting 0 errors, 0 warnings, 350-500 visible words, >=80%
dialogue discipline, zero em-dashes, zero en-dashes, and zero rolling lexical
tics, folds all inline W/M/N state changes, executes:
  - Nadia Patel + Devon Brooks's Shared-Floor Co-Directing Compact stress-tested
    through real creative collision on pages 52-65 of The Open House while Julian
    honors his surrendered steel office key with zero covert steering, retiring
    trg_open_house_peer_director_trial_window cleanly to expired and planting
    trg_shared_floor_co_directing_compact;
  - St. Mark surviving a midweek 89.6% Clause Four scare to roar back at 93.4%
    -> 96.4% -> 96.8% on five equal names without a single discount or buyout;
  - Fri Mar 24 Midtown Tony Eligibility Committee showdown before Chair Helen
    Brennan (62) and Broadway League counsel Diane Kessler (56): winning
    unprecedented five-lead equal Leading eligibility on Claire's 42-second
    stopwatch audit at the steep, realistic cost of genuine 5-way Lead ballot
    splitting and Broadway League suspension of St. Mark's voter screenings,
    retiring trg_broadway_five_lead_tony_eligibility_gate cleanly to expired;
  - Alistair Finch's razor-sharp self-interested Mayfair break: tearing Diane
    Kessler's blank 32-theatre Lockout Pledge in half after St. Mark clears
    96.4% so he can film Hargrave under transatlantic Clean-Glass on West 45th
    Street with Clive Henshaw and Ewan's brass pins, provoking Diane Kessler and
    Victor Chen's April 10 FMCS Federal Mediation & 29-house Tony voter screen
    counter-strike (planting trg_shubert_alley_clean_glass_showdown);
  - Two earned consenting adult sensual sequences on Grove Street under
    trg_offstage_parity_vow (50% non-graphic soft-erotic / 50% crisp HBO
    fade-to-black) as Julian discovers genuine flow and freedom after handing
    over his director's office key.
Exports:
  - world_state.json (288 cumulative beats)
  - beats.jsonl (288 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 288 beats, zero em-dashes, zero en-dashes)
  - benchmark_qa.jsonl (cross-season Beat 1->288 multi-hop & Season 5 Act II QA)
  - chunk_21_handoff.md (Season 5 Act III brief for Beats 289-304)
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
CHUNK19_SCRIPT = OUT_DIR / "build_chunk_19.py"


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


def ensure_chunk_19_checkpoint() -> RPGStateEngine:
    """Ensure OUT_DIR holds the exact Beat-272 Chunk 19 checkpoint before loading."""
    ws_path = OUT_DIR / "world_state.json"
    needs_rebuild = True
    if ws_path.exists():
        try:
            data = json.loads(ws_path.read_text(encoding="utf-8"))
            if int(data.get("beat_count", -1)) == 272:
                needs_rebuild = False
        except Exception:
            needs_rebuild = True

    if needs_rebuild:
        print("Rebuilding verified Chunk 19 checkpoint (Beats 1-272) first...")
        subprocess.run([sys.executable, str(CHUNK19_SCRIPT)], check=True)

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 272, f"Expected Chunk 19 checkpoint at beat_count==272, got {engine.beat_count}"
    return engine


def build_chunk_20_part_a() -> list[tuple[str, dict[str, Any]]]:
    """Beats 273-276: Two Hands on the Key, The Forty-Eight-Hour Collision, Clause Four Warning & The Unreturned Key, Lighter Pocket Empty Hands."""

    # =========================================================================
    # BEAT 273: Tue Mar 14, 2028 - 14:30:00Z (10:30 AM EDT / 2:30 PM GMT)
    # St. Mark Repertory, Mainstage.
    # Morning after Julian laid his plain steel St. Mark director's office key
    # flat on Claire's open Equity ledger. Nadia Patel & Devon Brooks present
    # their Shared-Floor Co-Directing terms to the 6 voting artists. Hannah &
    # Daniel push back hard on "two generals on one floor." Ensemble orders a
    # brutal 48-hour live collision test on pages 52-65 before Friday vote.
    # =========================================================================
    p273 = (
        "Seventeen hours and fifteen minutes later on Tuesday morning, March 14, 2028 at ten-thirty AM EDT on St. Mark's Sitka spruce deck, "
        "I sit far back behind Row Four with Beat One-Twenty-Four's stitched notebook shut inside my coat while my plain steel director's office key "
        "remains untouched on Claire's open Equity ledger beside Beat One's worn white spike tape. Watching Nadia Patel on her cleared Hargrave morning "
        "window and Devon Brooks lay their Shared-Floor Co-Directing pitch before Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, "
        "Claire, and Equity US deputy Greg Okafor, I listen as Hannah cuts straight across the room warning that two strong directors sharing one stage "
        "breeds civil war by Act Two, Devon snaps back defensively, and Daniel refuses to ratify a slogan without seeing both of them survive pages "
        "fifty-two through sixty-five live under pressure. Speaking strictly once when Greg asks whether the founder claims any oversight over a "
        "forty-eight-hour live stress test, I keep my hands empty behind Row Four: "
        "\"Zero founder oversight, zero secret tie-breakers, and my steel key stays right on Claire's ledger until the six of you elect who earns it. "
        "Hannah and Daniel are right not to ratify polite Brooklyn coffee chemistry on paper, Devon and Nadia; if two wholly different directors want "
        "to share Ewan's spruce without tearing an ensemble in half, prove it live on Daniel's hardest fourteen pages tomorrow afternoon with Claire "
        "holding the stopwatch and me strictly muted in the back row. Earn a unanimous vote Friday morning or split the floor cleanly.\""
    )

    script273 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - MORNING",
        "",
        "10:30 AM EDT / 2:30 PM GMT. Bright work-lamps wash Ewan's spruce. Julian's plain steel office key rests untouched atop Claire's open Equity ledger beside Nadia Patel, Devon Brooks, all six voting artists, and Greg Okafor. Julian sits far behind Row Four.",
        "",
        "NADIA PATEL",
        f"""Zero polite truce here, everybody: Devon runs dialogue velocity, overlapping entrances, and vocal friction; I run room geometry, Callum's chair pivots, and the earned silences. One production, two sharp lenses, zero founder veto. {sc("M", "person_or_agent", "npc_nadia_patel", 25, {"emotional": "fearless_co_directing_alliance -> braced_candid_precision"}, "Nadia presented the Shared-Floor Co-Directing division cleanly before the skeptical ensemble")}""",
        "",
        "HANNAH",
        f"""Hold everything! Two strong-willed directors sharing one floor is an open invitation to an actors' civil war by Act Two! The second Devon accelerates a line straight through one of Nadia's pauses, which general do we obey?! {sc("M", "person_or_agent", "npc_hannah", 25, {"emotional": "razor_anti_mayfair_fury -> sharp_unsentimental_skepticism"}, "Hannah challenged the practical fault line of two co-directors sharing authority")}""",
        "",
        "DEVON",
        f"""Relax, Hannah, nobody asked you to play traffic cop! I did not walk out of Brooklyn to hold Nadia's coat, and she sure as hell is not holding my stopwatch! We already know we are going to clash; the clash IS what cracks Daniel's kitchen wide open! {sc("M", "person_or_agent", "npc_devon_brooks", 25, {"emotional": "blistering_kinetic_command -> bristling_defensive_fire"}, "Devon snapped back sharply at Hannah's skepticism")}""",
        "",
        "DANIEL",
        "Wait a second! You two are arguing over my kitchen before we even voted! I am not signing off on a slogan from Sunday coffee! Put both of you on pages fifty-two through sixty-five tomorrow afternoon, my ugliest unworked fourteen pages, and let us watch what happens when you actually disagree live!",
        "",
        "SIMONE",
        "Smartest note you have given all month, Daniel. Forty-eight-hour live collision test tomorrow at three PM, open ratification vote Friday morning at eleven. Greg, founder governance check?",
        "",
        "GREG",
        "Logged under open Equity US minutes: Julian Kaczmarek's office key sits in stage-management custody. Any founder claim over tomorrow's collision test, Julian?",
        "",
        "JULIAN",
        f"""Zero founder oversight, zero secret tie-breakers, and my steel key stays right on Claire's ledger until the six of you elect who earns it. Hannah and Daniel are right not to ratify polite Brooklyn coffee chemistry on paper, Devon and Nadia; if two wholly different directors want to share Ewan's spruce without tearing an ensemble in half, prove it live on Daniel's hardest fourteen pages tomorrow afternoon with Claire holding the stopwatch and me strictly muted in the back row. Earn a unanimous vote Friday morning or split the floor cleanly. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "incandescent_season_5_act_1_cliffhanger_resolve -> clear_detached_founder_poise"}, "Julian left his steel office key on Claire's ledger and backed the 48-hour live collision test hands-off")}""",
        "",
        "CLAIRE",
        "Pages fifty-two through sixty-five copied and clipped. Tomorrow at three PM sharp, directors; bring armor.",
    ])

    beat273 = {
        "turn_metadata": {
            "beat_id": 273,
            "scene_title": "Two Hands on the Key",
            "location_id": "loc_st_mark_stage",
            "in_world_timestamp": "2028-03-14T14:30:00Z",
            "in_world_day_label": "Tuesday, Mar 14, 2028 - 10:30 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "17 hours 15 minutes",
            "calendar_check": "Advances monotonically from Beat 272 (Mon Mar 13, 2028 21:15:00Z) to Tue Mar 14, 2028 14:30:00Z (10:30 AM EDT / 2:30 PM GMT; US DST active, UK still GMT).",
            "why_cut_here": "Cuts right as the ensemble rejects easy consensus and forces Nadia Patel and Devon Brooks into a live 48-hour collision test on Daniel's toughest Act One climax.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nadia Patel and Devon Brooks want immediate ratification of their Shared-Floor Co-Directing pitch from the six voting artists",
                    "what_if_they_fail": "The ensemble stays deadlocked 3-3 or forces one finalist off The Open House before April 10",
                    "why_now": "Morning after Beat 272's cliffhanger with Julian's plain steel office key sitting unclaimed on Claire's open Equity ledger",
                },
                "value_charge_flip": "co_directing_momentum: exciting_proposal -> skeptical_stress_test",
                "active_opposition_and_clock": "48-hour collision test Wed Mar 15 + Fri Mar 17 vote + 10 days to Helen Brennan's Mar 24 Tony ruling",
                "someone_behaves_badly": "Hannah cuts bluntly across the pitch predicting an actors' civil war, and Devon snaps back defensively instead of soothing the room.",
            },
            "core_problem": "Two bold directors sharing one rehearsal floor sounds electric over coffee yet threatens chaotic contradiction the instant creative instincts collide.",
            "pressure_and_dilemma": "Can six sovereign artists trust a shared directing compact without handing tie-break authority back to Julian in Row Four?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work-hour stage governance; offstage Grove Street parity remains intact."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Year Two open-ledger governance holds while Clause Four sits razor-thin at 90.2%."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five equal leads exercise peer voting authority over their next director."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Alistair's unsigned Lockout Pledge and St. Mark's 90.2% advance press from outside the stage door."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Julian's steel office key remains surrendered on Claire's ledger with zero founder steering."},
                {"trigger_id": "trg_broadway_five_lead_tony_eligibility_gate", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "npc_helen_brennan", "npc_diane_kessler"], "interaction_or_collision": "Nine days remain until Helen Brennan's March 24 ruling."},
                {"trigger_id": "trg_open_house_peer_director_trial_window", "status": "firing", "targets": ["pc_julian", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_devon_brooks", "npc_nadia_patel", "npc_claire", "npc_greg"], "interaction_or_collision": "Extended 72 hours to cover Wednesday's live collision test on pages 52-65 and Friday's permanent ratification ballot."},
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Nadia and Devon proposed splitting kinetic tempo and structural silence", "Julian left his steel director's office key flat on Claire's desk", "Wednesday at 3 PM tests pages 52-65 live"],
                    "falsely_believes": ["Devon Brooks will refuse to yield a single syllable to Nadia once live rehearsal starts"],
                    "hides": ["Genuine protective fear for Daniel's play if two ego-strong directors tear Act One apart"],
                    "must_not_know": ["That Martha's midweek preview pacing is already sliding toward 89.6% after Diane Kessler's 32-theatre memo"],
                    "nested_tom": ["Hannah believes Daniel secretly prefers a single clear voice over a two-director experiment"],
                },
                "npc_devon_brooks": {
                    "knows": ["The ensemble refused blind ratification and demanded a live collision test on pages 52-65 tomorrow", "Julian kept completely off the spruce behind Row Four"],
                    "falsely_believes": ["His and Nadia's Sunday Brooklyn chemistry will hold naturally under live stopwatch stress"],
                    "hides": ["Sharp competitive bristle hearing Hannah call two directors an actors' civil war"],
                    "must_not_know": ["That he and Nadia are going to detonate publicly in front of the cast within ten minutes tomorrow"],
                    "nested_tom": ["Devon believes Simone wants him to prove he will not turn timid sharing the room"],
                },
            },
            "cause_and_effect": "Beat 272 ended with Nadia and Devon proposing Shared-Floor Co-Directing over Julian's surrendered steel key -> Because Hannah and Daniel refuse to ratify untested coffee chemistry, the ensemble mandates a brutal live collision test on pages 52-65 -> Irreversible consequence: Nadia and Devon must survive real creative conflict before Friday's vote without a founder tie-breaker.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Applauds the progressive unity of two directors joining hands.",
                    "original_chosen_reaction": "Calls out the real danger of conflicting stage commands straight to both finalists' faces.",
                    "new_light_reframe": "Grounds co-direction in practical rehearsal craft rather than feel-good idealism.",
                    "voice_fingerprint_check": "Blunt, battle-tested stage realism belongs unmistakably to Hannah Doyle.",
                },
                {
                    "character_id": "npc_devon_brooks",
                    "obvious_cliche_reaction": "Politely reassures Hannah that they will always compromise smoothly.",
                    "original_chosen_reaction": "Bristles openly, insisting the friction between him and Nadia is the entire point.",
                    "new_light_reframe": "Foreshadows tomorrow's genuine collision while keeping Devon sharp and unvarnished.",
                    "voice_fingerprint_check": "Percussive Brooklyn indie directness belongs uniquely to Devon Brooks.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Unexpected lightness noticing how calm his hands stay without the plain steel office key weighing down his ring.",
                    "whole_life_pressure": "Midweek Broadway preview returns and Helen Brennan's March 24 audit loom outside the stage door.",
                    "sensory_perceptions": {
                        "sight": "His plain steel director's office key catching work-light atop Claire's ruled Equity pages.",
                        "hearing": "Devon's crisp Brooklyn cadence colliding with Hannah's blunt Chelsea skepticism.",
                        "touch_and_kinesthetics": "Hands resting loose along the crimson plush of Row Five.",
                        "smell": "Fresh Sitka spruce and bitter stage-door coffee.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Beat 272 sliding the steel key off his ring beside Beat 64's untouched brass Grove Street key."],
                    "emotions": {"surface_emotion": "clear_detached_founder_poise", "hidden_underlying_emotion": "quiet_thrill_watching_the_room_enforce_its_own_rigor"},
                    "needs": ["Keep total hands-off integrity through Wednesday's collision test and Friday's vote"],
                    "intentions": "Step out to handle St. Mark's Broadway League defense while leaving the floor wholly to Claire and the ensemble.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nadia_patel",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp awareness that Alistair Finch's assistant is clocking her exact return time back to Cortlandt Theatre at 11:45 AM.",
                    "whole_life_pressure": "Matinee cue notes for Peter Halvorsen on West 45th Street waiting in her coat pocket.",
                    "sensory_perceptions": {
                        "sight": "Daniel flipping rapidly to page 52 with his red pencil already uncapped.",
                        "hearing": "Devon's voice rising half a register beside her on Beat 1's white spike tape.",
                        "touch_and_kinesthetics": "Green-penciled script corners pressed flat against her wrist.",
                        "smell": "Sawdust and wool coats.",
                        "taste": "Cardamom tea.",
                    },
                    "triggered_memories": ["Beat 179 standing in Royal Court Row Five asking why young directors should surrender authority."],
                    "emotions": {"surface_emotion": "braced_candid_precision", "hidden_underlying_emotion": "private_worry_that_devon_reacts_too_hot_under_pressure"},
                    "needs": ["Prove tomorrow that two distinct visions can sharpen Daniel's Act One climax without splitting the cast"],
                    "intentions": "Prepare pages 52-65 tonight and work out real disagreement rules with Devon before 3 PM tomorrow.",
                    "internal_monologue": "Hannah is not wrong. If Devon barks over my geometry tomorrow the way he just barked back at her, Friday's vote dies in ten minutes.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Mounting dread watching Tuesday morning group-ticket broker cancellations hit her box-office dashboard.",
                    "whole_life_pressure": "Weekly Broadway payroll wires clear Thursday afternoon.",
                    "sensory_perceptions": {"sight": "Red cancellation flags blinking across St. Mark's ticketing terminal.", "hearing": "Two Midtown theatre-party brokers citing Diane Kessler's Lockout Pledge.", "touch_and_kinesthetics": "Cold desk edge pressing her forearms.", "smell": "Toner and stale coffee.", "taste": "Dry mint."},
                    "triggered_memories": ["Beat 217 countersigning Clause Four's automatic zero-fee freeze in October."],
                    "emotions": {"surface_emotion": "grim_box_office_alarm", "hidden_underlying_emotion": "anger_at_diane_kessler_weaponizing_group_brokers"},
                    "needs": ["Keep Preview Week Two above 90.0% before Sunday night's audit"],
                    "intentions": "Audit exact midweek pacing and summon Julian and Greg to the mezzanine Thursday morning.",
                    "internal_monologue": "Ninety point two was already a razor blade. Two brokers pulling out over Diane's lockout memo drops us straight below ninety.",
                    "offscreen_activity": "Calls three independent Manhattan subscription groups trying to backfill Wednesday and Thursday seats without offering illegal flash discounts.",
                },
            ],
        },
        "screenplay_beat": {"script": script273},
        "player_handoff": {
            "active_dilemma": "Wednesday afternoon brings Nadia Patel and Devon Brooks's live 48-hour collision test on Daniel's hardest fourteen pages (52-65) while your steel office key rests untouched on Claire's desk.",
            "prompt": "Step forward to Wednesday afternoon, March 15, at 3:00 PM EDT in St. Mark's rear auditorium to watch the live collision test under your Row Four Silence Bar.",
        },
    }

    # =========================================================================
    # BEAT 274: Wed Mar 15, 2028 - 19:00:00Z (3:00 PM EDT / 7:00 PM GMT)
    # St. Mark Repertory, Mainstage.
    # Live 48-hour collision test on pages 52-65 of The Open House!
    # Real, blistering creative crash: Devon cuts Callum's chair movement mid-line
    # to drive Simone & Rafael into rapid Brooklyn overlap; Nadia halts the floor
    # because he crushed Imogen's physical pivot before Daniel's silent turn!
    # Both directors clash sharp in front of the cast; Rafael & Hannah look straight
    # back to Julian to break the stalemate. Julian refuses to direct a syllable!
    # =========================================================================
    p274 = (
        "Twenty-eight hours and thirty minutes later on Wednesday afternoon, March 15, at three o'clock EDT inside St. Mark's bright work-lit auditorium, "
        "I sit completely mute behind Row Six with both palms flat on my knees as Devon Brooks and Nadia Patel take pages fifty-two through sixty-five of "
        "The Open House live with Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, and Claire. Twelve minutes in, the exact fault line "
        "Hannah predicted blows wide open: Devon snaps his fingers cutting Callum's chair pivot mid-syllable to drive Simone and Rafael into blistering "
        "overlap, Nadia calls hold sharp across the spruce because Devon just bulldozed Imogen's physical cross right before Daniel's silent turn, and "
        "both directors collide head-on in front of five frozen actors until Rafael and Hannah swing straight toward my seat demanding a tie-break. "
        "Only after Claire calls an official five-minute union floor pause do I answer from Row Six without crossing a single inch toward the wood: "
        "\"Zero ruling from Row Six, Rafael and Hannah, and nobody looks back here for a referee. Look at Claire's desk: my steel office key is still "
        "sitting right beside her stopwatch. If two co-directors cannot survive twelve minutes on page fifty-eight without asking the old director who "
        "owns the chair, then Hannah was right yesterday and this compact dies right here on Scottish spruce. You have four minutes left on Claire's "
        "clock, Devon and Nadia: either build a real live deadlock rule between the two of you that never uses my voice, or tell Daniel straight that "
        "one of you walks.\""
    )

    script274 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - AFTERNOON",
        "",
        "3:00 PM EDT / 7:00 PM GMT. Pages 52-65 run hot across Ewan's spruce. Simone and Rafael tear into rapid overlap while Callum angles his felt-padded chair toward Imogen. Devon steps sharp onto white spike tape, slicing one palm through the air.",
        "",
        "DEVON",
        f"""Cut the chair drag, Callum! Keep moving, Rafael, hit Simone's verb BEFORE she closes the fridge! Do not let page fifty-eight cool off into a museum exhibit! {sc("M", "person_or_agent", "npc_devon_brooks", 25, {"emotional": "bristling_defensive_fire -> raw_impatient_tempo_command"}, "Devon overrode Callum's physical pivot mid-scene to accelerate overlapping dialogue")}""",
        "",
        "NADIA PATEL",
        f"""Hold! Stop the floor, Claire! You just bulldozed Imogen's cross two beats before Daniel's turn, Devon! Without Callum's chair locking that sightline, Simone's line has nowhere to drop! {sc("M", "person_or_agent", "npc_nadia_patel", 25, {"emotional": "braced_candid_precision -> white_hot_territorial_clash"}, "Nadia halted the run sharply to defend the room's physical geometry against Devon's cut")}""",
        "",
        "DEVON",
        "Are you directing a family kitchen fight or conducting a cathedral funeral, Nadia?! Nobody in Brooklyn waits three seconds for a wooden chair while their sister walks out the door!",
        "",
        "NADIA PATEL",
        "And speed without stillness is just loud television noise, Devon! You told this room yesterday my geometry held the gut punch, and twelve minutes in you cut it without even glancing at me!",
        "",
        "Five actors halt motionless on Beat 1's tape. Daniel rubs both temples in Row Two. Rafael and Hannah pivot straight toward Julian's silent seat behind Row Six.",
        "",
        "RAFAEL",
        "Claire, stop the stopwatch! Julian, settle this before we burn an hour! Does Callum's chair move on page fifty-eight or stay put?!",
        "",
        "CLAIRE",
        "Three-fourteen PM: official five-minute Equity floor pause logged! Reminder, Rafael: Julian's key is on my ledger, not on his belt!",
        "",
        "JULIAN",
        f"""Zero ruling from Row Six, Rafael and Hannah, and nobody looks back here for a referee. Look at Claire's desk: my steel office key is still sitting right beside her stopwatch. If two co-directors cannot survive twelve minutes on page fifty-eight without asking the old director who owns the chair, then Hannah was right yesterday and this compact dies right here on Scottish spruce. You have four minutes left on Claire's clock, Devon and Nadia: either build a real live deadlock rule between the two of you that never uses my voice, or tell Daniel straight that one of you walks. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "clear_detached_founder_poise -> iron_non_interference_resolve"}, "Julian refused Rafael's plea to mediate and forced Devon and Nadia to face their own collision")}""",
        "",
        "Dead quiet hangs over the spruce. Nadia exhales once sharp, eyes locking straight onto Devon's.",
        "",
        "NADIA PATEL",
        "He is right, Devon. Four minutes in the green room with Daniel's script, right now. Either we write a real collision rule or one of us leaves Friday.",
    ])

    beat274 = {
        "turn_metadata": {
            "beat_id": 274,
            "scene_title": "The Forty-Eight-Hour Collision",
            "location_id": "loc_st_mark_stage",
            "in_world_timestamp": "2028-03-15T19:00:00Z",
            "in_world_day_label": "Wednesday, Mar 15, 2028 - 3:00 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "28 hours 30 minutes",
            "calendar_check": "Advances monotonically from Beat 273 (Tue Mar 14, 2028 14:30:00Z) to Wed Mar 15, 2028 19:00:00Z (3:00 PM EDT / 7:00 PM GMT).",
            "why_cut_here": "Cuts at the exact moment Devon and Nadia's co-directing alliance breaks open onstage and Julian refuses to rescue them, sending both directors into a raw 4-minute reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Devon and Nadia each fight to impose their opposing instincts on page 58 while Rafael tries to pull Julian back in as referee",
                    "what_if_they_fail": "The Shared-Floor Co-Directing Compact collapses in disgrace before Friday's vote",
                    "why_now": "Live 48-hour stress test under Claire's stopwatch on Daniel's toughest Act One climax",
                },
                "value_charge_flip": "co_directing_alliance: bold_experiment -> public_rupture",
                "active_opposition_and_clock": "Four minutes left on Claire's floor pause + Friday 11 AM permanent ratification ballot",
                "someone_behaves_badly": "Devon unilaterally kills Callum's pivot mid-run calling Nadia's pacing a cathedral funeral; Nadia snaps back calling his speed loud television noise.",
            },
            "core_problem": "Two authentic artistic wills cannot share one floor on vague goodwill; without a binding deadlock protocol, actors freeze and default back to the founder.",
            "pressure_and_dilemma": "Julian could fix page 58 in ten seconds and destroy the succession forever, or let the room bleed publicly until Devon and Nadia build their own rule.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work-hour rehearsal room; Simone watches Julian hold iron non-interference."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Open Equity minutes preserve the live trial transparently."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads feel firsthand the real cost of conflicting directors onstage."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "External Broadway pressure waits outside while St. Mark tests its future inside."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Peak temptation: Rafael directly begs Julian to settle page 58, and Julian refuses flatly."},
                {"trigger_id": "trg_broadway_five_lead_tony_eligibility_gate", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "npc_helen_brennan", "npc_diane_kessler"], "interaction_or_collision": "Nine days until Helen Brennan's Mar 24 ruling."},
                {"trigger_id": "trg_open_house_peer_director_trial_window", "status": "firing", "targets": ["pc_julian", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_devon_brooks", "npc_nadia_patel", "npc_claire", "npc_greg"], "interaction_or_collision": "Julian obeys total directing silence during the run and speaks strictly on governance during Claire's logged break."},
            ],
            "who_knows_what": {
                "npc_nadia_patel": {
                    "knows": ["Devon unilaterally cut Callum's pivot without checking with her", "Julian refused to referee from Row Six", "They have 4 minutes and 44 hours to invent a genuine deadlock protocol or dissolve the pact"],
                    "falsely_believes": ["Devon might decide co-directing is impossible and withdraw tonight"],
                    "hides": ["Stung pride paired with fierce respect that Julian did not jump in to rescue her"],
                    "must_not_know": ["That Devon is already sketching a two-take actor tie-breaker rule in his head as he walks toward the green room"],
                    "nested_tom": ["Nadia believes Daniel is ten seconds away from pulling his endorsement of co-directing"],
                },
                "npc_daniel": {
                    "knows": ["Devon and Nadia exploded onstage twelve minutes into page 58", "Julian refused Rafael's plea to step in"],
                    "falsely_believes": ["Co-directing is finished and Friday's vote will split 3-3 all over again"],
                    "hides": ["Sick playwright dread watching his Act One climax caught between two sharp blades"],
                    "must_not_know": ["That Friday's forged deadlock rule will unlock the strongest scene of his trilogy"],
                    "nested_tom": ["Daniel believes Hannah is quietly saying 'I told you so' from stage left"],
                },
            },
            "cause_and_effect": "Beat 273 set Wednesday's live stress test on pages 52-65 -> Because Devon overrode Callum's chair pivot mid-scene and Nadia halted the floor, their co-directing alliance detonates live while Julian refuses to referee -> Irreversible consequence: Devon and Nadia must forge an explicit, founder-free deadlock mechanism before Friday or abandon co-directing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Stands quietly waiting for the two directors to resolve their feelings.",
                    "original_chosen_reaction": "Instinctively pivots straight back to Julian demanding a quick tie-break so rehearsal stops bleeding time.",
                    "new_light_reframe": "Shows how deeply old founder reflexes linger in an ensemble even after a clean ballot.",
                    "voice_fingerprint_check": "Impatient, kinetic actor pragmatism belongs uniquely to Rafael Vega.",
                },
                {
                    "character_id": "npc_nadia_patel",
                    "obvious_cliche_reaction": "Apologizes to Devon for raising her voice in front of the cast.",
                    "original_chosen_reaction": "Holds her ground razor-sharp, agrees Julian was right not to referee, and marches Devon straight into the green room.",
                    "new_light_reframe": "Proves Nadia holds real mainstage steel equal to Devon's Brooklyn fire.",
                    "voice_fingerprint_check": "Crisp, unsentimental leadership under fire belongs uniquely to Nadia Patel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Old Beat 1 reflex flashed for half a second when Rafael called his name, instantly checked by the sight of his plain steel key on Claire's desk.",
                    "whole_life_pressure": "Martha just texted asking for an emergency 11:30 AM mezzanine box-office huddle tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Five frozen actors on Beat 1's tape while Devon and Nadia glare three feet apart.",
                        "hearing": "Claire's crisp stopwatch click snapping across the sudden silence.",
                        "touch_and_kinesthetics": "Palms pressed flat against wool trousers in Row Six.",
                        "smell": "Warm work-lamps and spruce shavings.",
                        "taste": "Cold water.",
                    },
                    "triggered_memories": ["Beat 153 stepping off Row Four in Sloane Square and earning a 72-hour floor suspension."],
                    "emotions": {"surface_emotion": "iron_non_interference_resolve", "hidden_underlying_emotion": "quiet_pride_not_flinching_when_rafael_handed_him_the_gavel"},
                    "needs": ["Keep his hands completely off The Open House while confronting Martha's Thursday box-office alarm"],
                    "intentions": "Leave the auditorium cleanly at 3:30 PM so Devon, Nadia, and the cast own the building.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_devon_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline spike realizing Nadia did not back down one millimeter when he raised his voice.",
                    "whole_life_pressure": "Brooklyn studio rent renewal due Friday afternoon.",
                    "sensory_perceptions": {
                        "sight": "Nadia's green-penciled pages held steady beside Callum's chair.",
                        "hearing": "Julian refusing Rafael's appeal from six rows back without a drop of ego.",
                        "touch_and_kinesthetics": "Heat buzzing across his shoulders as he steps off Beat 1's tape.",
                        "smell": "Pine wood and warm theatre dust.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Directing solo in cramped Bushwick basements where nobody ever stopped his clock."],
                    "emotions": {"surface_emotion": "raw_impatient_tempo_command", "hidden_underlying_emotion": "startled_respect_that_nadia_swung_back_hard_and_julian_stayed_out"},
                    "needs": ["Build a concrete live rule with Nadia so neither director sabotages the other in front of actors"],
                    "intentions": "Follow Nadia into the green room and hammer out an explicit division-and-tiebreak protocol.",
                    "internal_monologue": "Damn it, she did not blink once, and Kaczmarek actually stayed mute when Rafael threw him the whistle. Fine. If we share this deck, we write real rules before Friday.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helen_brennan",
                    "entity_type": "human",
                    "unconscious_effects": "Austere institutional determination to judge St. Mark's five-lead parity purely on empirical live stopwatches rather than press noise.",
                    "whole_life_pressure": "Twenty-eight competing spring Broadway shows requesting Tony Administration rulings before April.",
                    "sensory_perceptions": {"sight": "Sealed envelope assigning two anonymous Tony Eligibility auditors to St. Mark's Friday, Saturday, and Sunday performances.", "hearing": "Midtown traffic humming below her office window.", "touch_and_kinesthetics": "Smooth fountain pen rolling across her desk.", "smell": "Parchment and Earl Grey tea.", "taste": "Bergamot."},
                    "triggered_memories": ["Claire's forensic stage-time sheets laid cleanly across St. Mark's walnut table on March 1."],
                    "emotions": {"surface_emotion": "austere_procedural_focus", "hidden_underlying_emotion": "quiet_distaste_for_diane_kessler_mixing_labor_warfare_with_eligibility"},
                    "needs": ["Verify whether all five St. Mark actors truly hold equal live stage weight before March 24"],
                    "intentions": "Dispatch two anonymous stopwatch auditors to West 44th Street starting Friday evening.",
                    "internal_monologue": "Diane wants a commercial precedent; Julian wants a union republic. My committee counts live minutes onstage, nothing else.",
                    "offscreen_activity": "Confirms anonymous orchestra seat assignments for St. Mark's Friday night, Saturday matinee, and Sunday matinee performances.",
                },
            ],
        },
        "screenplay_beat": {"script": script274},
        "player_handoff": {
            "active_dilemma": "While Devon and Nadia fight through their 48-hour reckoning backstage, Martha Rosen summons an emergency Thursday morning mezzanine huddle over a sharp midweek Broadway box-office drop.",
            "prompt": "Step forward to Thursday morning, March 16, at 11:30 AM EDT in St. Mark's mezzanine lounge to face Martha's midweek Preview Week Two tally.",
        },
    }

    # =========================================================================
    # BEAT 275: Thu Mar 16, 2028 - 15:30:00Z (11:30 AM EDT / 3:30 PM GMT)
    # St. Mark Repertory, Mezzanine Lounge.
    # Clause Four Warning! Diane Kessler's 32-theatre Lockout Pledge scared off
    # two Midtown theatre-party brokers, pulling St. Mark Preview Week Two midweek
    # pacing down to 89.6% (0.4% BELOW Clause Four's 90.0% floor!) opposite Finch's
    # 95.8% across Shubert Alley, right as Helen Brennan notifies Claire that two
    # anonymous Tony stopwatch auditors will attend Fri-Sun performances!
    # Julian refuses flash codes & buyouts, puts his own director fee on the Clause
    # Four block openly, and invites Nadia Osei to print St. Mark's open 89.6%
    # ledger side-by-side with Diane Kessler's 32-theatre Lockout Pledge!
    # =========================================================================
    p275 = (
        "Twenty hours and thirty minutes later on Thursday morning, March 16, at eleven-thirty AM EDT around St. Mark's walnut mezzanine table, "
        "I sit beside Simone, Imogen Adeyemi, Daniel, Claire, and Equity US deputy Greg Okafor as Martha Rosen slams Thursday's audited box-office sheet "
        "face-up onto the wood: two Midtown theatre-party brokers pulled out overnight citing Diane Kessler's thirty-two-theatre Lockout Pledge, dropping "
        "Homecoming Preview Week Two pacing to eighty-nine-point-six percent, four-tenths below Clause Four's fee-freeze line opposite Alistair Finch's "
        "ninety-five-point-eight percent across Shubert Alley, right as Claire confirms Helen Brennan's anonymous Tony stopwatch auditors take orchestra "
        "seats Friday through Sunday. When Martha demands I pick up the phone to Alistair Finch or hear Victor Chen out before Sunday triggers a Clause "
        "Four strike, I keep both hands flat on the walnut without blinking at eighty-nine-point-six: "
        "\"Zero back-channel phone calls to Alistair Finch, Martha, zero flash discount codes, and zero sitting back down with Victor Chen's sunset trap. "
        "If Preview Week Two closes below ninety-point-zero Sunday night, I sign Clause Four's Week One strike in black ink just like I did last October, "
        "and my own fees sit first on the freeze block ahead of cast payroll. Hear how we answer Diane Kessler scaring off Midtown brokers in broad "
        "daylight: Greg serves Equity US's federal Sherman Act notice on the League this afternoon, Claire welcomes Helen Brennan's anonymous stopwatch "
        "auditors straight onto Beat One's spike tape tomorrow night, and Martha hands Nadia Osei our exact eighty-nine-point-six-percent open ledger "
        "side by side with Diane's thirty-two-theatre Lockout Pledge for Friday morning's Times. Let New York see who is strangling Broadway.\""
    )

    script275 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - MORNING",
        "",
        "11:30 AM EDT / 3:30 PM GMT. Cold March glare hits Martha Rosen's red-circled 89.6% preview sheet beside Cortlandt's 95.8% trade slip. Martha faces Julian, Simone, Imogen, Daniel, Claire, and Greg Okafor across walnut.",
        "",
        "MARTHA",
        f"""Eighty-nine-point-six percent, Julian! Four-tenths BELOW Clause Four's ninety-point-zero floor while Alistair sits at ninety-five-point-eight across the alley! Two Midtown group brokers cancelled four hundred seats this morning citing Diane Kessler's thirty-two-theatre Lockout Pledge! Call Alistair privately or return Victor Chen's message before Sunday slams a Clause Four strike onto our ledger! {sc("W", "group_or_faction", "grp_production_equity", 50, {"alert_level": "preview_week_two_midweek_89_6pct_clause_four_peril_and_tony_auditors_inbound"}, "Broker cancellations driven by Diane Kessler's Lockout Pledge pushed midweek pacing to 89.6%")}""",
        "",
        "CLAIRE",
        "Add Helen Brennan's eleven AM notice to the table, Martha: two anonymous Tony Administration stopwatch auditors are attending Friday evening, Saturday matinee, and Sunday matinee unannounced to verify exact live stage-time parity across all five leads.",
        "",
        "IMOGEN",
        "Let them bring ten stopwatches, Claire! Not one of us is shrinking a breath to chase Midtown brokers, and we sure as hell are not dialing Victor Chen!",
        "",
        "GREG",
        f"""Equity US general counsel served Diane Kessler a formal federal Sherman Act preservation letter at ten-fifteen this morning over broker interference and voter-screening threats. Still, legal briefs take weeks, Martha; eighty-nine-point-six sits due Sunday at five-thirty. {sc("M", "person_or_agent", "npc_greg", 25, {"knowledge_gained": "Served formal Sherman Act preservation notice on Broadway League counsel Diane Kessler"}, "Greg escalated Equity US's federal antitrust challenge against the 32-theatre Lockout Pledge")}""",
        "",
        "SIMONE",
        "Remember January twenty-twenty-seven, Martha: hiding a bad decimal behind flash codes nearly killed us, whereas putting ninety-two-point-three straight onto Nadia Osei's recorder buried Arthur Lindholm.",
        "",
        "JULIAN",
        f"""Zero back-channel phone calls to Alistair Finch, Martha, zero flash discount codes, and zero sitting back down with Victor Chen's sunset trap. If Preview Week Two closes below ninety-point-zero Sunday night, I sign Clause Four's Week One strike in black ink just like I did last October, and my own fees sit first on the freeze block ahead of cast payroll. Hear how we answer Diane Kessler scaring off Midtown brokers in broad daylight: Greg serves Equity US's federal Sherman Act notice on the League this afternoon, Claire welcomes Helen Brennan's anonymous stopwatch auditors straight onto Beat One's spike tape tomorrow night, and Martha hands Nadia Osei our exact eighty-nine-point-six-percent open ledger side by side with Diane's thirty-two-theatre Lockout Pledge for Friday morning's Times. Let New York see who is strangling Broadway. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "iron_non_interference_resolve -> razor_open_ledger_counterattack"}, "Julian refused back-channel deals and ordered full daylight disclosure of St. Mark's 89.6% ledger beside the Lockout Pledge")}""",
        "",
        "Martha stares two tight seconds at the red decimal, then grabs her desk phone sharply.",
        "",
        "MARTHA",
        "God help my blood pressure, Simone is right. Dialing Nadia Osei right now; if Diane Kessler wants a broker war, she gets her name in twenty-point print by Friday breakfast!",
    ])

    beat275 = {
        "turn_metadata": {
            "beat_id": 275,
            "scene_title": "Clause Four Warning & The Unreturned Key",
            "location_id": "loc_st_mark_mezzanine",
            "in_world_timestamp": "2028-03-16T15:30:00Z",
            "in_world_day_label": "Thursday, Mar 16, 2028 - 11:30 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "20 hours 30 minutes",
            "calendar_check": "Advances monotonically from Beat 274 (Wed Mar 15, 2028 19:00:00Z) to Thu Mar 16, 2028 15:30:00Z (11:30 AM EDT / 3:30 PM GMT).",
            "why_cut_here": "Cuts right as Martha flips from panic into counterattack, dialing Nadia Osei to expose Diane Kessler's broker squeeze alongside St. Mark's raw 89.6% ledger.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Martha wants Julian to make a pragmatic commercial call to Finch or Victor Chen before 89.6% triggers Clause Four Sunday",
                    "what_if_they_fail": "St. Mark logs a Clause Four Week One strike AND loses Alistair Finch's Shubert Alley wager ahead of March 24",
                    "why_now": "Broker cancellations hit 400 seats Thursday morning right before Helen Brennan's anonymous Fri-Sun stopwatch auditors arrive",
                },
                "value_charge_flip": "box_office_solvency: 90.2pct_razor_edge -> 89.6pct_clause_four_peril",
                "active_opposition_and_clock": "Sunday 5:30 PM Week Two close + Fri-Sun anonymous Tony stopwatch audits + Diane Kessler's 32-theatre Lockout Pledge",
                "someone_behaves_badly": "Martha pushes hard for a back-channel call to Finch or Victor Chen out of raw producer survival pressure.",
            },
            "core_problem": "Standing on open-ledger principles has a brutal, measurable Broadway cash cost when corporate League pressure spooks group ticket brokers.",
            "pressure_and_dilemma": "Either beg Mayfair/Hudson Stream quietly or expose an embarrassing 89.6% decimal straight onto Nadia Osei's Friday front page.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work-hour mezzanine crisis; Simone invokes Beat 76's daylight precedent cleanly."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Midweek 89.6% places Clause Four's automatic fee-freeze clock squarely in live jeopardy entering Sunday."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Imogen and Simone hold equal billing solid against broker pressure."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Diane Kessler's Lockout Pledge draws first real box-office blood; Equity US serves a Sherman Act preservation letter."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Julian focuses wholly on Broadway's union defense while Devon and Nadia work out their deadlock protocol independently."},
                {"trigger_id": "trg_broadway_five_lead_tony_eligibility_gate", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "npc_helen_brennan", "npc_diane_kessler"], "interaction_or_collision": "Helen Brennan dispatches two anonymous stopwatch auditors for Fri-Sun live performances."},
                {"trigger_id": "trg_open_house_peer_director_trial_window", "status": "active_latent", "targets": ["pc_julian", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_devon_brooks", "npc_nadia_patel", "npc_claire", "npc_greg"], "interaction_or_collision": "24 hours remain until Friday 11 AM's permanent co-directing ratification vote."},
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": ["Preview Week Two midweek pacing dropped to 89.6% after two Midtown brokers pulled 400 seats", "Cortlandt Theatre holds 95.8%", "Greg served a federal Sherman Act preservation letter this morning", "Nadia Osei is receiving St. Mark's exact open ledger today"],
                    "falsely_believes": ["Printing 89.6% in the New York Times could scare away ordinary weekend buyers instead of rallying them"],
                    "hides": ["Genuine terror that Clause Four freezes fees right as spring advertising bills hit"],
                    "must_not_know": ["That Nadia Osei's Friday column will ignite a massive weekend ticket surge straight to 93.4%"],
                    "nested_tom": ["Martha believes Julian looks calmer than he ever did in Season 3 despite facing 89.6%"],
                },
                "npc_greg": {
                    "knows": ["Equity US served Diane Kessler a Sherman Act preservation notice at 10:15 AM", "Helen Brennan's anonymous auditors start timing St. Mark Friday night"],
                    "falsely_believes": ["Diane Kessler still has fewer than half of Broadway's 32 theatres signed onto her Lockout Pledge"],
                    "hides": ["Urgency waiting for Priya Subramanian's London flight to land early next week for cross-border labor coordination"],
                    "must_not_know": ["That Diane Kessler is already racing past 25 of 32 Broadway theatre signatures by Sunday"],
                    "nested_tom": ["Greg believes exposing the broker pullback in Nadia Osei's column puts real sunlight on the League's monopoly tactics"],
                },
            },
            "cause_and_effect": "Beat 272's 32-theatre Lockout Pledge spooked Midtown brokers -> Because two brokers pulled 400 seats dropping St. Mark to 89.6% right before Helen Brennan's Fri-Sun stopwatch audits, Julian refuses back-channel deals and opens St. Mark's raw ledger to Nadia Osei -> Irreversible consequence: Broadway's Clean-Glass fight moves straight onto Friday's New York Times front page.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Stands proud declaring art matters more than ticket brokers.",
                    "original_chosen_reaction": "Slams the 89.6% sheet flat, demands Julian call Finch or Victor Chen, and only flips when Simone reminds her how Beat 76 daylight actually sold seats.",
                    "new_light_reframe": "Preserves Martha's real fiduciary terror while rewarding multi-season memory.",
                    "voice_fingerprint_check": "Sharp financial urgency tempered by gritty Manhattan pragmatism belongs uniquely to Martha Rosen.",
                },
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Panics about anonymous Tony judges sneaking into the house.",
                    "original_chosen_reaction": "Drops the auditor notice crisp and level like a standard lighting cue.",
                    "new_light_reframe": "Anchors St. Mark's procedural discipline under fire.",
                    "voice_fingerprint_check": "Unflappable timestamped stage-manager precision belongs solely to Claire.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed steadiness recognizing the exact Beat 76 playbook while feeling zero desire to pull covert strings.",
                    "whole_life_pressure": "Tonight is a quiet Grove Street evening with Simone before Friday's double crucible (11 AM co-directing vote + evening Tony audit).",
                    "sensory_perceptions": {
                        "sight": "Red ink circling 89.6% beside Cortlandt's 95.8% sheet on walnut.",
                        "hearing": "Martha dialing Nadia Osei with crisp, clipped urgency.",
                        "touch_and_kinesthetics": "Cool walnut edge under flat fingers.",
                        "smell": "Fresh newspaper ink and radiator heat.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Beat 76 laying 92.3% openly beside Nadia Osei's green digital recorder in December 2026."],
                    "emotions": {"surface_emotion": "razor_open_ledger_counterattack", "hidden_underlying_emotion": "deep_unforced_calm_knowing_he_owns_zero_secrets_to_hide"},
                    "needs": ["Keep St. Mark transparent, protect Equity US's antitrust posture, and honor Offstage Parity tonight"],
                    "intentions": "Sign off on Nadia Osei's audit sheet with Martha, then leave West 44th Street behind for Grove Street.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Bitter sting realizing Diane Kessler hit her exact vulnerability through corporate ticket brokers.",
                    "whole_life_pressure": "Lease insurance rider renewal due Tuesday.",
                    "sensory_perceptions": {
                        "sight": "Julian's empty hands resting cleanly beside the red decimal.",
                        "hearing": "Nadia Osei's desk line ringing three times.",
                        "touch_and_kinesthetics": "Plastic receiver pressed tight against her ear.",
                        "smell": "Paper toner and bitter tea.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Beat 94 tearing down the Winter Flash Forty blast when Julian staked his royalties."],
                    "emotions": {"surface_emotion": "grim_box_office_alarm", "hidden_underlying_emotion": "grudging_exhilaration_going_to_war_with_diane_kessler_in_print"},
                    "needs": ["Turn Friday's Times dispatch into real full-price weekend ticket buyers"],
                    "intentions": "Hand Nadia Osei the exact broker emails and audited 89.6% ledger before 1 PM print deadline.",
                    "internal_monologue": "Eighty-nine-point-six in print is going to give my accountant hives. And if it puts Diane Kessler's name on page one beside a Sherman Act notice, it is worth every grey hair.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nadia",
                    "entity_type": "human",
                    "unconscious_effects": "Razor journalistic thrill spotting a front-page antitrust story inside Broadway's spring season.",
                    "whole_life_pressure": "Friday Arts section print lock closes at 4:30 PM sharp.",
                    "sensory_perceptions": {"sight": "Green recording light beside Martha's forwarded broker cancellation thread.", "hearing": "Newsroom keyboards clacking across Eighth Avenue.", "touch_and_kinesthetics": "Pen clicking briskly over spiral paper.", "smell": "Cold bodega coffee.", "taste": "Dark roast."},
                    "triggered_memories": ["Beat 47 publishing 'The Lighter Leaves the Room' and watching advance sales jump $400,000 overnight."],
                    "emotions": {"surface_emotion": "electric_investigative_focus", "hidden_underlying_emotion": "admiration_that_st_mark_never_fudges_a_bad_number"},
                    "needs": ["Get Diane Kessler's on-the-record right-of-reply before 4 PM lock"],
                    "intentions": "File a scorching Friday morning Times column pairing St. Mark's 89.6% open books with the Broadway League's 32-theatre Lockout Pledge.",
                    "internal_monologue": "A producer volunteering 89.6% in broad daylight to expose a 32-theatre lockout? Diane Kessler is going to hate tomorrow's breakfast.",
                    "offscreen_activity": "Takes Martha's call, verifies both Midtown broker cancellation emails, and phones Broadway League headquarters for comment.",
                },
            ],
        },
        "screenplay_beat": {"script": script275},
        "player_handoff": {
            "active_dilemma": "With Nadia Osei's Friday column locked and tomorrow bringing both the 11 AM co-directing vote and Helen Brennan's first anonymous Tony stopwatch audit, tonight belongs strictly to Grove Street under Offstage Parity.",
            "prompt": "Step forward to Thursday night, March 16, at 10:20 PM EDT inside Simone's Grove Street walk-up under trg_offstage_parity_vow.",
        },
    }

    # =========================================================================
    # BEAT 276: Fri Mar 17, 2028 - 02:20:00Z (Thu Mar 16, 10:20 PM EDT / Fri 2:20 AM GMT)
    # Simone's Grove Street Walk-Up.
    # EARNED ADULT INTIMACY #1 (50% non-graphic soft-erotic / 50% crisp HBO
    # fade-to-black) under trg_offstage_parity_vow!
    # Julian drops Beat 64's Grove Street brass key into the stoneware dish -
    # noticeably lighter without the plain steel St. Mark director's office key!
    # Honors genuine creative freedom and unarmored adult parity after handing
    # over the director's chair. Zero rolling lexicon tics, zero stock cliches!
    # =========================================================================
    p276 = (
        "Ten hours and fifty minutes later on Thursday night, March 16, at ten-twenty PM EDT inside Simone's warm fourth-floor Grove Street walk-up, "
        "I switch both our phones completely dark and drop my noticeably lighter key ring beside Beat Sixty-Four's brass key into the hallway stoneware "
        "dish under one low amber reading lamp while spring mist drifts across West Village brick. Crossing worn oak floorboards toward the open casement "
        "where Simone waits in a soft pearl-grey silk slip dress with her dark hair unpinned over one shoulder, I honor our Offstage Parity Rule cleanly "
        "by naming the unexpected freedom sitting in my chest before reaching for her: "
        "\"Both phones dark, Beat Sixty-Four's key in the stoneware dish, and zero eighty-nine-point-six or Broadway League crossing that lock tonight. "
        "Take the strangest truth I felt all week before I kiss you, Simone: Monday night I thought sliding my steel director's office key onto Claire's "
        "ledger would leave a hole in my pocket. Instead, watching Rafael look back at Row Six yesterday and feeling zero urge to grab the wheel opened "
        "up a quiet inside my chest I have not felt since before London. For the first time in sixteen months I am not defending a throne or measuring "
        "the room. Step away from that cool glass and stay close to me all night.\""
    )

    script276 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - NIGHT",
        "",
        "10:20 PM EDT / 2:20 AM GMT (Fri Mar 17). March mist softens West Village streetlamps outside tall panes. One warm amber lamp lights two dark phones and Julian's lighter key ring beside Beat 64's brass key in the stoneware dish. Simone turns from the window in a soft pearl-grey silk slip dress.",
        "",
        "JULIAN",
        f"""Both phones dark, Beat Sixty-Four's key in the stoneware dish, and zero eighty-nine-point-six or Broadway League crossing that lock tonight. Take the strangest truth I felt all week before I kiss you, Simone: Monday night I thought sliding my steel director's office key onto Claire's ledger would leave a hole in my pocket. Instead, watching Rafael look back at Row Six yesterday and feeling zero urge to grab the wheel opened up a quiet inside my chest I have not felt since before London. For the first time in sixteen months I am not defending a throne or measuring the room. Step away from that cool glass and stay close to me all night. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_simone_apartment", "emotional": "razor_open_ledger_counterattack -> deeply_freed_grove_street_parity"}, "Julian admitted the genuine lightness and freedom of surrendering his steel office key under Offstage Parity")}""",
        "",
        "Simone smiles slow and luminous, lifting Julian's lighter key ring once on one fingertip before crossing worn oak straight into his reach.",
        "",
        "SIMONE",
        f"""Listen to that ring without heavy steel hanging off it, Julian. Yesterday when Rafael turned back toward Row Six and you sat completely still with empty hands, I felt something loosen in my own ribs too. You actually came all the way home without needing a single cue or office lock between us. Right now tomorrow's vote and Helen Brennan's stopwatches do not exist inside this door. Kiss me slow. {sc("M", "person_or_agent", "npc_simone", 25, {"location": "loc_simone_apartment", "emotional": "razor_honest_ensemble_independence -> radiant_unhurried_devotion"}, "Simone met Julian's genuine freedom with complete unarmored adult closeness")}""",
        "",
        "Her lips part warm beneath his deep, unhurried kiss as Julian's palms glide gently along smooth pearl silk down her waist and lower back, drawing her flush against his chest in the amber hush.",
        "",
        "SIMONE",
        "Stay slow right here, Julian. Let me feel your mouth warm along my neck and your hands steady against me while the street goes quiet outside. Zero hurry tonight.",
        "",
        "His lips trace softly from the corner of her mouth along her heated jawline to the quiet pulse below her ear and across the smooth curve of her collarbone. Her fingertips slip open the buttons of his dark linen shirt, gliding warm over his chest as unhurried breath mingles close beside the lamp.",
        "",
        "SIMONE",
        "Right there. Keep your mouth warm along my throat and stay inside this quiet with me until sunrise wakes up. Come inside with me now.",
        "",
        "Warm palms ease the slender silk strap softly off her shoulder, skin meeting heated skin without rush as she kisses him deep once more beside the bedroom arch and clicks the amber lamp dark.",
        "",
        "FADE TO BLACK.",
    ])

    beat276 = {
        "turn_metadata": {
            "beat_id": 276,
            "scene_title": "Lighter Pocket, Empty Hands",
            "location_id": "loc_simone_apartment",
            "in_world_timestamp": "2028-03-17T02:20:00Z",
            "in_world_day_label": "Thursday, Mar 16, 2028 - 10:20 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 50 minutes",
            "calendar_check": "Advances monotonically from Beat 275 (Thu Mar 16, 2028 15:30:00Z) to Fri Mar 17, 2028 02:20:00Z (Thu Mar 16, 10:20 PM EDT / Fri 2:20 AM GMT).",
            "why_cut_here": "Cuts cleanly via crisp HBO fade-to-black at the peak of unarmored adult parity after Julian discovers genuine freedom on the other side of surrendering his steel office key.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Simone want one wholly unguarded adult night free of Broadway ledgers and succession pressure",
                    "what_if_they_fail": "Old strategist armor creeps back inside Grove Street right before Friday's double crucible",
                    "why_now": "Eve of Friday's 11 AM permanent co-directing vote and Friday evening's first anonymous Tony stopwatch audit",
                },
                "value_charge_flip": "founder_identity: surrendered_loss -> unexpected_living_freedom",
                "active_opposition_and_clock": "Friday 11 AM co-directing vote + Nadia Osei's Friday morning print column + Fri-Sun Tony audits",
                "someone_behaves_badly": None,
            },
            "core_problem": "Stepping out of the center of the floor terrified Julian in Beat 268; tonight he tests whether true freedom actually feels alive once the key is gone.",
            "pressure_and_dilemma": "Stay genuinely present inside unarmored love even while 89.6% and Friday's vote sit twelve hours away.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "firing", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Honored completely: both phones dark, zero stage cues, unhurried mutual candor and consenting adult intimacy."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Left outside Grove Street's deadbolt until sunrise."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Off-duty personal hours."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Nadia Osei's Times dispatch goes to press overnight off-screen."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Julian's lighter key ring physically manifests his surrendered director's office key."},
                {"trigger_id": "trg_broadway_five_lead_tony_eligibility_gate", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "npc_helen_brennan", "npc_diane_kessler"], "interaction_or_collision": "Anonymous auditors arrive tomorrow night."},
                {"trigger_id": "trg_open_house_peer_director_trial_window", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_devon_brooks", "npc_nadia_patel", "npc_claire", "npc_greg"], "interaction_or_collision": "Final vote convenes Friday at 11 AM sharp."},
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": ["Julian's key ring sits noticeably lighter without St. Mark's steel office key", "Nadia Osei's Friday column prints St. Mark's raw 89.6% ledger beside Diane's Lockout Pledge", "Tomorrow at 11 AM the ensemble votes on Nadia and Devon's deadlock protocol"],
                    "falsely_believes": ["Devon and Nadia may still walk in tomorrow admitting co-direction cannot survive"],
                    "hides": ["Radiant quiet joy feeling Julian finally free of the Season 1 need to control every room"],
                    "must_not_know": ["That Devon and Nadia just finished drafting a razor-sharp two-take actor deadlock rule in Brooklyn tonight"],
                    "nested_tom": ["Simone believes Julian's lightness tonight is the truest thing he has felt since November 2026"],
                },
            },
            "cause_and_effect": "Beat 274's iron non-interference and Beat 275's daylight counterattack -> Because Julian surrendered his steel office key and refused covert control, he discovers genuine emotional lightness beside Simone on Grove Street -> Irreversible consequence: Julian enters Friday's permanent succession vote genuinely unburdened.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Gives a solemn lecture praising Julian's personal growth.",
                    "original_chosen_reaction": "Lifts his lighter key ring playfully on one fingertip before pulling him close without a speech.",
                    "new_light_reframe": "Grounds deep adult intimacy in one concrete physical detail bridging Beat 64 and Beat 272.",
                    "voice_fingerprint_check": "Warm, observant, teasingly grounded candor belongs solely to Simone Baptiste.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical exhale realizing letting go of the steel office key freed creative energy instead of hollowing him out.",
                    "whole_life_pressure": "Friday 11 AM vote and Friday evening Tony audit wait twelve hours ahead.",
                    "sensory_perceptions": {
                        "sight": "Amber lamplight gleaming along pearl-grey silk and Beat 64's brass key in the dish.",
                        "hearing": "Soft West Village street hush and Simone's quiet laugh.",
                        "touch_and_kinesthetics": "Warmth of Simone's palms along his jaw and smooth silk beneath his fingers.",
                        "smell": "Rain-damp brick and warm cedar soap.",
                        "taste": "Clean spring water and warm skin.",
                    },
                    "triggered_memories": ["Beat 268 confessing his fear of not being needed at the center of the floor."],
                    "emotions": {"surface_emotion": "deeply_freed_grove_street_parity", "hidden_underlying_emotion": "quiet_gratitude_for_earned_adult_peace"},
                    "needs": ["Be wholly present with Simone without a single hidden armor plate"],
                    "intentions": "Meet Simone in unhurried intimacy and wake steady for Friday morning.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Complete ease feeling zero hidden tension between Julian's words and his shoulders.",
                    "whole_life_pressure": "Eight-show preview week plus anonymous Tony stopwatch auditors starting tomorrow night.",
                    "sensory_perceptions": {
                        "sight": "Julian's lighter key ring beside Beat 64's brass key in the stoneware dish.",
                        "hearing": "Distant Ninth Avenue rain mist and unhurried breath.",
                        "touch_and_kinesthetics": "Heat of his mouth along her jawline and smooth collarbone.",
                        "smell": "Warm linen and cedar.",
                        "taste": "Red wine trace and warmth.",
                    },
                    "triggered_memories": ["Beat 64 pressing her spare Grove Street key into his palm on white spike tape."],
                    "emotions": {"surface_emotion": "radiant_unhurried_devotion", "hidden_underlying_emotion": "fierce_quiet_certainty_that_they_built_something_permanent"},
                    "needs": ["Hold onto this unhurried stillness before Friday morning wakes up"],
                    "intentions": "Draw Julian into the quiet bedroom with zero clocks ticking.",
                    "internal_monologue": "Listen to how light his key ring sounds now. He stopped defending a throne and finally walked all the way inside the room.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nadia_patel",
                    "entity_type": "human",
                    "unconscious_effects": "Electric creative focus finishing a razor-sharp written deadlock charter over late-night tea with Devon in Brooklyn.",
                    "whole_life_pressure": "Cortlandt Theatre 1 PM lighting note tomorrow right after St. Mark's 11 AM vote.",
                    "sensory_perceptions": {"sight": "Two marked copies of pages 52-65 taped side by side over a Brooklyn kitchen table.", "hearing": "Devon laughing dryly as they nail down the 5-minute two-take actor tie-breaker.", "touch_and_kinesthetics": "Green pencil scratching cleanly over yellow paper.", "smell": "Mint tea and radiator steam.", "taste": "Honey."},
                    "triggered_memories": ["Beat 274 refusing to blink when Devon raised his voice onstage."],
                    "emotions": {"surface_emotion": "sharp_battle_tested_clarity", "hidden_underlying_emotion": "thrilled_respect_for_devon_actually_listening"},
                    "needs": ["Walk onto Beat 1's spike tape at 11 AM tomorrow and prove the rule works live"],
                    "intentions": "Print two clean Equity copies of their Shared-Floor Co-Directing Protocol before morning.",
                    "internal_monologue": "Wednesday nearly broke us in twelve minutes, and thank God it did. If we run both takes and let the five actors choose whenever we lock horns, neither of us ever looks back at Row Four again.",
                    "offscreen_activity": "Finalizes the two-page Shared-Floor Co-Directing Protocol with Devon Brooks in Brooklyn ahead of Friday's 11 AM vote.",
                },
            ],
        },
        "screenplay_beat": {"script": script276},
        "player_handoff": {
            "active_dilemma": "Friday morning brings Nadia Osei's scorching New York Times column AND Nadia Patel and Devon Brooks's live make-or-break return to Beat 1's white spike tape for the permanent ratification vote.",
            "prompt": "Fade in Friday morning, March 17, at 11:00 AM EDT on St. Mark's Sitka spruce deck for the permanent Open House directing vote.",
        },
    }

    return [(p273, beat273), (p274, beat274), (p275, beat275), (p276, beat276)]


def build_chunk_20_part_b() -> list[tuple[str, dict[str, Any]]]:
    """Beats 277-280: The Compact Ratified, Ninety-Three Point Four Under Stopwatches, Shubert Alley: Twenty-Nine of Thirty-Two, Close of the Twenty-One-Day Gate."""

    # =========================================================================
    # BEAT 277: Fri Mar 17, 2028 - 15:00:00Z (11:00 AM EDT / 3:00 PM GMT)
    # St. Mark Repertory, Mainstage.
    # FADE IN past Beat 276. After Wednesday's brutal clash, Nadia Patel & Devon
    # Brooks unveil their battle-tested Shared-Floor Co-Directing Protocol (with
    # a 5-minute two-take actor tie-breaker rule that NEVER appeals to Julian!),
    # prove it live on pages 52-65, and win a 6-to-0 unanimous ratification!
    # RETIRES trg_open_house_peer_director_trial_window -> expired!
    # PLANTS trg_shared_floor_co_directing_compact -> active!
    # Claire hangs Julian's plain steel director's office key on a shared brass
    # callboard tag for Nadia and Devon!
    # =========================================================================
    p277 = (
        "Twelve hours and forty minutes later past the fade-to-black on Friday morning, March 17, at eleven o'clock EDT on St. Mark's Sitka spruce deck, "
        "I watch from the far rear aisle beside Greg Okafor while Nadia Osei's scorching front-page Times dispatch sits folded on Claire's lectern beside "
        "my plain steel director's office key. After Wednesday's public clash, Nadia Patel and Devon Brooks step back onto Beat One's white spike tape "
        "laying down a concrete two-page Shared-Floor Co-Directing Protocol with an explicit deadlock rule that never once touches Row Four: Devon owns "
        "dialogue overlap and vocal velocity, Nadia owns physical room geometry and earned silences, Daniel adjudicates text intent, Claire holds parity, "
        "and any five-minute stalemate runs both takes back-to-back so the five actors decide. Watching them ignite pages fifty-two through sixty-five "
        "into blistering noise collapsing cleanly into three cold seconds around Callum's felt chair, and hearing all six voting artists ratify the "
        "compact six to zero unanimous, I step up strictly to Greg's union ledger to close the trial window cleanly: "
        "\"Six to zero unanimous in daylight, Greg: stamp the Open House Blind-Floor Trial Window fulfilled in full and permanently expired, and plant "
        "their Shared-Floor Co-Directing Compact straight into Equity US ink starting April tenth. Claire, take my plain steel office key off your ledger "
        "and clip it onto the shared brass tag on your callboard hook for Nadia Patel and Devon Brooks; my directing authority over Daniel's trilogy "
        "capstone is officially retired forever. Tonight Helen Brennan's anonymous auditors sit in our orchestra, and Nadia Osei just put Diane Kessler's "
        "thirty-two-theatre lockout on page one; go own this house.\""
    )

    script277 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - MORNING",
        "",
        "FADE IN.",
        "",
        "11:00 AM EDT / 3:00 PM GMT. Folded beside Julian's steel office key on Claire's lectern sits Nadia Osei's Friday NYT front page. Nadia Patel and Devon Brooks finish a scorching fifteen-minute run of pages 52-65: Simone and Rafael's overlap breaks dead into Imogen, Hannah, and Callum's three-second felt-chair drop.",
        "",
        "DEVON",
        f"""Read Clause Four of our protocol, Hannah: Devon owns vocal overlap and velocity; Nadia owns room geometry, chair pivots, and earned silence. Zero appeals to Julian! If we lock horns for five minutes, Daniel checks text intent, Claire clocks parity, and we run BOTH takes back-to-back so the five actors pick what hits hardest! {sc("M", "person_or_agent", "npc_devon_brooks", 25, {"emotional": "raw_impatient_tempo_command -> forged_respectful_co_directing_grit"}, "Devon co-authored the founder-free two-take deadlock protocol with Nadia Patel")}""",
        "",
        "NADIA PATEL",
        f"""Wednesday nearly blew us off the wood in twelve minutes, and thank God it did. Two takes, five actors deciding, April tenth clean after my Hargrave notice closes. Call the ballot, Greg! {sc("M", "person_or_agent", "npc_nadia_patel", 25, {"emotional": "white_hot_territorial_clash -> triumphant_battle_tested_command"}, "Nadia proved the forged protocol live on pages 52-65")}""",
        "",
        "HANNAH",
        "Now THAT is a real rehearsal rule! Six lines of teeth instead of Brooklyn coffee poetry! My vote is yes!",
        "",
        "DANIEL",
        "Page fifty-eight nearly took my breath off. Yes from the playwright, unanimous across Simone, Imogen, Rafael, Callum, and Hannah: six to zero!",
        "",
        "GREG",
        f"""Six to zero unanimous! Logged at eleven-twenty-two AM in Equity US ink: the Open House Blind-Floor Trial Window is fulfilled in full and officially EXPIRED! {sc("N", "rule_or_effect", "trg_open_house_peer_director_trial_window", 75, {"activation_status": "active -> expired", "intensity_level": "fulfilled_by_6_to_0_shared_floor_ratification"}, "Ensemble ratified Shared-Floor Co-Directing 6-0 unanimously, retiring the trial window cleanly", trigger_id="trg_open_house_peer_director_trial_window")}""",
        "",
        "JULIAN",
        f"""Six to zero unanimous in daylight, Greg: stamp the Open House Blind-Floor Trial Window fulfilled in full and permanently expired, and plant their Shared-Floor Co-Directing Compact straight into Equity US ink starting April tenth. Claire, take my plain steel office key off your ledger and clip it onto the shared brass tag on your callboard hook for Nadia Patel and Devon Brooks; my directing authority over Daniel's trilogy capstone is officially retired forever. Tonight Helen Brennan's anonymous auditors sit in our orchestra, and Nadia Osei just put Diane Kessler's thirty-two-theatre lockout on page one; go own this house. {sc("N", "rule_or_effect", "trg_shared_floor_co_directing_compact", 75, {"name": "The Open House Shared-Floor Co-Directing Compact", "activation_status": "active", "condition": "Binds Nadia Patel (physical geometry, chair pivots, structural silences) and Devon Brooks (vocal velocity, domestic overlap) as permanent equal co-directors of Daniel's The Open House launching April 10 under Equity US minutes, governed by a strict 5-minute two-take actor tie-breaker rule with Julian's steel office key permanently transferred and zero founder override permitted.", "exceptions": ["Formal physical stage safety hold invoked by Production Stage Manager Claire"], "hard_invariants": ["Forbids appealing co-director stalemates back to founder Julian Kaczmarek or breaking the ensemble's 6-0 unanimous compact"], "intensity_driver": "unanimous_6_to_0_ratification_and_april_10_rehearsal_launch", "cooldown_or_timer_hours": 576.0}, "Planted permanent Shared-Floor Co-Directing Compact for Nadia Patel and Devon Brooks", trigger_id="trg_shared_floor_co_directing_compact", targets=["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"])}""",
        "",
        "Claire slides Julian's plain steel director's office key off her ledger and clips it neatly onto a brass callboard tag reading PATEL / BROOKS.",
        "",
        "CLAIRE",
        f"""Key transferred permanently onto the stage-management hook at eleven-twenty-five AM. Box office phones have been ringing off the wall since Nadia Osei's column hit at seven! {sc("W", "object", "obj_st_mark_office_key", 75, {"ownership_possession": "shared_patel_brooks_co_directors", "spatial_location": "st_mark_callboard_brass_hook", "physical_condition": "plain_steel_key_on_shared_brass_tag"}, "Claire permanently transferred Julian's surrendered steel office key onto the shared Patel/Brooks callboard tag")}""",
    ])

    beat277 = {
        "turn_metadata": {
            "beat_id": 277,
            "scene_title": "The Compact Ratified",
            "location_id": "loc_st_mark_stage",
            "in_world_timestamp": "2028-03-17T15:00:00Z",
            "in_world_day_label": "Friday, Mar 17, 2028 - 11:00 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 40 minutes",
            "calendar_check": "Advances monotonically past Beat 276's fade-to-black (Fri Mar 17, 2028 02:20:00Z) to Fri Mar 17, 2028 15:00:00Z (11:00 AM EDT / 3:00 PM GMT).",
            "why_cut_here": "Cuts right as the plain steel director's office key locks onto the PATEL / BROOKS brass hook and St. Mark's box-office phones explode off Nadia Osei's morning column.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nadia Patel and Devon Brooks want a 6-0 unanimous ratification of their battle-forged Shared-Floor Co-Directing Protocol",
                    "what_if_they_fail": "The Open House falls back into deadlock less than a month before April 10",
                    "why_now": "Friday 11 AM deadline after Wednesday's raw clash forced real deadlock teeth onto paper",
                },
                "value_charge_flip": "succession_governance: deadlocked_experiment -> ratified_permanent_compact",
                "active_opposition_and_clock": "Helen Brennan's anonymous Fri-Sun stopwatch auditors start tonight + Sunday 5:30 PM Clause Four Week Two close",
                "someone_behaves_badly": None,
            },
            "core_problem": "Could two opposing directors forge real institutional teeth without using Julian as a hidden tie-breaker?",
            "pressure_and_dilemma": "Once Claire hangs the plain steel key on PATEL / BROOKS, Julian's directorial era over Daniel's trilogy is irreversibly over.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work-hour milestone; Julian stands completely free of Row Four tension."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Box-office phones surge off Nadia Osei's Friday column exposing St. Mark's 89.6% open books."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "The five equal leads gain binding two-take adjudication authority whenever their co-directors clash."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Nadia Osei's Friday NYT front page drags Diane Kessler's 32-theatre Lockout Pledge straight into public Manhattan daylight."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Permanent transfer of St. Mark's steel director's office key to PATEL / BROOKS fulfills the core election test."},
                {"trigger_id": "trg_broadway_five_lead_tony_eligibility_gate", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "npc_helen_brennan", "npc_diane_kessler"], "interaction_or_collision": "Anonymous stopwatch auditors arrive tonight for Friday evening curtain."},
                {"trigger_id": "trg_open_house_peer_director_trial_window", "status": "expired_explicitly", "targets": ["pc_julian", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_devon_brooks", "npc_nadia_patel", "npc_claire", "npc_greg"], "interaction_or_collision": "Explicitly expired upon 6-0 unanimous ratification and superseded by trg_shared_floor_co_directing_compact."},
            ],
            "who_knows_what": {
                "npc_devon_brooks": {
                    "knows": ["All six voting artists ratified Shared-Floor Co-Directing 6-0 unanimously", "Julian's steel office key now hangs on the PATEL / BROOKS callboard tag", "Full rehearsals launch April 10 when Nadia's Hargrave contract ends"],
                    "falsely_believes": ["The hardest creative clash between him and Nadia is already behind them"],
                    "hides": ["Startled pride watching Hannah Doyle vote yes without hesitation"],
                    "must_not_know": ["That page 58's exit latch will force them to actually execute their two-take actor rule live on April 1"],
                    "nested_tom": ["Devon believes Julian looks ten years lighter after handing over that steel key"],
                },
                "npc_hannah": {
                    "knows": ["Nadia and Devon turned Wednesday's blowup into a concrete two-take actor deadlock rule", "Julian's office key is permanently retired from his belt"],
                    "falsely_believes": ["Nadia Osei's Friday column alone will force Diane Kessler to drop her Lockout Pledge"],
                    "hides": ["Deep, warm satisfaction seeing St. Mark truly outgrow one founder"],
                    "must_not_know": ["That Diane Kessler is already racing to 29 of 32 theatre signatures by Sunday evening"],
                    "nested_tom": ["Hannah believes Naomi Delgado in Chicago is going to cheer loud when she hears 6-0"],
                },
            },
            "cause_and_effect": "Beat 274's live rupture forced Devon and Nadia to write genuine deadlock teeth -> Because their 5-minute two-take actor tie-breaker solved pages 52-65 live without Julian, the ensemble votes 6-0 unanimous -> Irreversible consequence: trg_open_house_peer_director_trial_window retires to expired, trg_shared_floor_co_directing_compact activates, and Julian's steel office key transfers permanently.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Offers a tearful hug apologizing for doubting them Tuesday.",
                    "original_chosen_reaction": "Calls out the exact teeth of Clause Four with crisp Irish-London relish and casts her yes vote straight.",
                    "new_light_reframe": "Shows Hannah's respect is earned strictly by craft rigor, never sentimentality.",
                    "voice_fingerprint_check": "Dry, unsentimental, rule-sharp warmth belongs unmistakably to Hannah Doyle.",
                },
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Gives a sentimental speech about the end of an era.",
                    "original_chosen_reaction": "Clips the steel key onto a stamped PATEL / BROOKS brass tag and immediately reports the box-office phone surge.",
                    "new_light_reframe": "Grounds a historic series milestone in unsentimental Broadway stagecraft.",
                    "voice_fingerprint_check": "Crisp operational momentum belongs solely to Claire.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clean, grounded exhilaration watching the plain steel key settle onto PATEL / BROOKS without a shred of phantom possessiveness.",
                    "whole_life_pressure": "Three Tony-audited weekend performances begin tonight at 8 PM.",
                    "sensory_perceptions": {
                        "sight": "Plain steel key glinting on a fresh brass tag stamped PATEL / BROOKS beside Nadia Osei's newspaper.",
                        "hearing": "Box-office phones ringing faintly up the marble stairs from West 44th Street.",
                        "touch_and_kinesthetics": "Empty hands resting easy in open wool pockets.",
                        "smell": "Sitka spruce and fresh newsprint.",
                        "taste": "Crisp morning coffee.",
                    },
                    "triggered_memories": ["Beat 255 signing the Founder Succession Crucible beside Daniel's first twenty yellow pages on South Bank."],
                    "emotions": {"surface_emotion": "serene_unburdened_completion", "hidden_underlying_emotion": "fierce_quiet_joy_seeing_the_house_truly_sovereign"},
                    "needs": ["Support the company cleanly through Fri-Sun Tony audits and Sunday's Clause Four tally"],
                    "intentions": "Prepare Equity US's March 24 hearing dossier with Greg while staying strictly hands-off the weekend performances.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nadia_patel",
                    "entity_type": "human",
                    "unconscious_effects": "Electric pulse holding permanent co-directing authority on a Broadway trilogy capstone at twenty-six.",
                    "whole_life_pressure": "Cortlandt Theatre 1 PM lighting focus waiting across Shubert Alley in ninety minutes.",
                    "sensory_perceptions": {
                        "sight": "Her surname stamped cleanly beside Brooks on Claire's brass key tag.",
                        "hearing": "Daniel's stunned praise and six simultaneous votes.",
                        "touch_and_kinesthetics": "Devon bumping her forearm once with dry, equal respect.",
                        "smell": "Pine boards and hot tea.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Beat 214 refusing Alistair Finch's triple-salary trap at Covent Garden."],
                    "emotions": {"surface_emotion": "triumphant_battle_tested_command", "hidden_underlying_emotion": "deep_focus_already_mapping_april_tenth"},
                    "needs": ["Finish her Hargrave contract cleanly through April 10 without letting Finch rattle her"],
                    "intentions": "Cross Shubert Alley at 12:45 PM with her head high and her April 10 schedule locked.",
                    "internal_monologue": "Six to zero, and we did not get it by being polite. Now finish Hargrave cleanly through April tenth and let nobody touch our schedule.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_diane_kessler",
                    "entity_type": "human",
                    "unconscious_effects": "Cold professional fury reading Nadia Osei's Friday morning NYT column naming her 32-theatre Lockout Pledge.",
                    "whole_life_pressure": "Three nervous Broadway League producers ringing her direct line before 10 AM.",
                    "sensory_perceptions": {"sight": "NYT Arts front page open beside 24 signed theatre lockout sheets.", "hearing": "Victor Chen calling from Hudson Stream's Midtown glass tower.", "touch_and_kinesthetics": "Heavy red pen tapping polished mahogany.", "smell": "Black espresso and glossy newsprint.", "taste": "Bitter roast."},
                    "triggered_memories": ["Watching St. Mark turn open books into public leverage back in Beat 266."],
                    "emotions": {"surface_emotion": "glacial_tactical_escalation", "hidden_underlying_emotion": "sharp_urgency_to_lock_30_theatres_before_finch_defects"},
                    "needs": ["Lock 29 of 32 theatres by Sunday night and corner Alistair Finch at Cortlandt Theatre Tuesday"],
                    "intentions": "Accelerate League signatures across Shubert and Nederlander houses over the weekend.",
                    "internal_monologue": "Cute Times front page, Martha. Let us see how long your weekend bounce lasts when twenty-nine of thirty-two Broadway houses stand locked against Clean-Glass by Sunday night.",
                    "offscreen_activity": "Convenes emergency phone calls with commercial Broadway landlords to lock five more theatres onto the Commercial Streaming Lockout Pledge.",
                },
            ],
        },
        "screenplay_beat": {"script": script277},
        "player_handoff": {
            "active_dilemma": "With The Open House's succession permanently ratified 6-0, St. Mark faces three anonymous Tony stopwatch audits and Sunday evening's make-or-break Clause Four Week Two tally.",
            "prompt": "Step forward to Sunday evening, March 19, at 5:40 PM EDT in St. Mark's mezzanine lounge for Preview Week Two's audited box-office and Tony stopwatch wrap.",
        },
    }

    # =========================================================================
    # BEAT 278: Sun Mar 19, 2028 - 21:40:00Z (5:40 PM EDT / 9:40 PM GMT)
    # St. Mark Repertory, Mezzanine Lounge.
    # Post-Sunday matinee wrap! Nadia Osei's Friday column ignited a roaring
    # full-price weekend surge: Week Two closes at 93.4% (zero discounts,
    # Clause Four Week One Strike AVERTED!). Claire drops Helen Brennan's
    # 3-show audited stopwatch log: all 5 equal leads within 39 seconds of each
    # other (Simone 44m18s, Rafael 43m52s, Imogen 43m44s, Hannah 44m06s, Callum
    # 43m39s)! YET zero cheap sweep: Finch's Cortlandt hit 96.3% AND Diane
    # Kessler locked 29 of 32 Broadway theatres onto her Lockout Pledge!
    # =========================================================================
    p278 = (
        "Two days and six hours and forty minutes later on Sunday evening, March 19, at five-forty PM EDT around St. Mark's walnut mezzanine table "
        "minutes after our third Tony-audited weekend curtain, I sit beside Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, "
        "Martha Rosen, and Greg Okafor as Martha stamps Preview Week Two's audited close at ninety-three-point-four percent off Nadia Osei's front-page "
        "wave, burying Thursday's eighty-nine-point-six Clause Four scare without a single discount code, while Claire lays down the forensic stopwatch "
        "parity log showing all five leads clocked within thirty-nine seconds across three live shows under Helen Brennan's anonymous auditors. Yet "
        "before anyone celebrates, Martha drops two cold truths onto the walnut: Alistair Finch's Hargrave still topped us at ninety-six-point-three "
        "percent across Shubert Alley, AND Diane Kessler just locked twenty-nine of thirty-two Broadway theatres onto her Commercial Streaming Lockout "
        "Pledge, leaving Cortlandt Theatre the decisive domino. Reading Priya Subramanian's JFK landing text straight onto the table, I lock our eyes "
        "squarely on Tuesday noon: "
        "\"Ninety-three-point-four percent with zero discounts buries Clause Four cleanly, Martha, and thirty-nine seconds across five leads gives Helen "
        "Brennan arithmetic she cannot wave away Friday morning. Now swallow the ugly half without flinching: twenty-nine of thirty-two Broadway houses "
        "just signed Diane Kessler's lockout, and ninety-three-point-four still sits two-point-nine points behind Alistair Finch's ninety-six-point-three "
        "across Shubert Alley. Priya Subramanian lands from Heathrow tomorrow night to stand beside Greg for Friday's hearing. Tuesday at twelve noon we "
        "walk straight into Shubert Alley in broad daylight and find out whether Mayfair is holding out for honest math or waiting to become signature "
        "number thirty.\""
    )

    script278 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - EARLY EVENING",
        "",
        "5:40 PM EDT / 9:40 PM GMT. Dusk cools West 44th Street glass. Martha slaps a stamped 93.4% box-office ledger beside Claire's stopwatch sheet and a red-flagged Broadway League trade wire before Julian, all five leads, Daniel, and Greg.",
        "",
        "MARTHA",
        f"""Ninety-three-point-four percent audited Week Two close! Up three-point-eight points since Thursday's eighty-nine-point-six off Nadia Osei's column with ZERO flash discounts! Clause Four Week One strike officially AVERTED! Now stop cheering and read line two: Alistair Finch STILL hit ninety-six-point-three across Shubert Alley, and Diane Kessler just locked TWENTY-NINE of thirty-two Broadway theatres onto her Commercial Streaming Lockout Pledge! {sc("W", "group_or_faction", "grp_production_equity", 50, {"alert_level": "week_two_93_4pct_clause_four_averted_vs_29_of_32_league_lockout_and_finch_96_3pct"}, "St. Mark surged to 93.4% avoiding Clause Four while Diane Kessler locked 29 of 32 Broadway theatres")}""",
        "",
        "CLAIRE",
        f"""And here is our live stopwatch audit across Friday night, Saturday matinee, and Sunday matinee with Helen Brennan's anonymous auditors sitting in Row Eight: Simone forty-four minutes eighteen seconds, Hannah forty-four zero six, Rafael forty-three fifty-two, Imogen forty-three forty-four, Callum forty-three thirty-nine. All five equal leads within THIRTY-NINE SECONDS of each other! {sc("M", "person_or_agent", "npc_claire", 25, {"knowledge_gained": "Certified 39-second live stage-time parity across all five leads during Helen Brennan's anonymous Fri-Sun audits"}, "Claire logged empirical 39-second parity across three Tony-audited performances")}""",
        "",
        "CALLUM",
        "Thirty-nine seconds across two hours of live wood! Let Helen Brennan's committee call three of us Featured after staring at THAT math!",
        "",
        "RAFAEL",
        "Hold on, twenty-nine of thirty-two houses already signed Diane's lockout?! That leaves us, one downtown non-profit, and Alistair Finch's Cortlandt Theatre standing outside the wall!",
        "",
        "GREG",
        "Correct, Rafael. If Diane and Victor Chen flip Alistair into signature number thirty this week, the Broadway League marches into Friday claiming near-total commercial unanimity. Good news: Priya Subramanian cleared Heathrow security an hour ago and lands in New York tomorrow night.",
        "",
        "JULIAN",
        f"""Ninety-three-point-four percent with zero discounts buries Clause Four cleanly, Martha, and thirty-nine seconds across five leads gives Helen Brennan arithmetic she cannot wave away Friday morning. Now swallow the ugly half without flinching: twenty-nine of thirty-two Broadway houses just signed Diane Kessler's lockout, and ninety-three-point-four still sits two-point-nine points behind Alistair Finch's ninety-six-point-three across Shubert Alley. Priya Subramanian lands from Heathrow tomorrow night to stand beside Greg for Friday's hearing. Tuesday at twelve noon we walk straight into Shubert Alley in broad daylight and find out whether Mayfair is holding out for honest math or waiting to become signature number thirty. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "serene_unburdened_completion -> razor_shubert_alley_focus"}, "Julian locked onto Tuesday's Shubert Alley showdown as 29 of 32 theatres signed Diane's lockout")}""",
        "",
        "SIMONE",
        "Ninety-three-point-four from eighty-nine-point-six in seventy-two hours, and we have not even hit full stride yet. Tell Priya welcome to Manhattan, Greg; Tuesday noon belongs to Shubert Alley.",
    ])

    beat278 = {
        "turn_metadata": {
            "beat_id": 278,
            "scene_title": "Ninety-Three Point Four Under Stopwatches",
            "location_id": "loc_st_mark_mezzanine",
            "in_world_timestamp": "2028-03-19T21:40:00Z",
            "in_world_day_label": "Sunday, Mar 19, 2028 - 5:40 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 6 hours 40 minutes",
            "calendar_check": "Advances monotonically from Beat 277 (Fri Mar 17, 2028 15:00:00Z) to Sun Mar 19, 2028 21:40:00Z (5:40 PM EDT / 9:40 PM GMT).",
            "why_cut_here": "Cuts right as St. Mark's 93.4% relief and 39-second parity collide hard against Diane Kessler locking 29 of 32 Broadway theatres and Finch still leading at 96.3%.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "The Co-Op wants to turn 93.4% and 39-second stopwatch proof into decisive leverage before Friday's Tony ruling",
                    "what_if_they_fail": "Diane Kessler flips Alistair Finch into signature #30 and isolates St. Mark as a solitary holdout",
                    "why_now": "Sunday Week Two audit closes with five days left until Helen Brennan's March 24 ruling",
                },
                "value_charge_flip": "broadway_momentum: 93_4pct_relief -> 29_of_32_lockout_encirclement",
                "active_opposition_and_clock": "29 of 32 theatres locked by Diane Kessler + Cortlandt at 96.3% + 5 days to Mar 24 Tony ruling",
                "someone_behaves_badly": None,
            },
            "core_problem": "Winning the weekend press surge saved St. Mark from Clause Four yet provoked the Broadway League into locking down 29 of 32 houses overnight.",
            "pressure_and_dilemma": "St. Mark cannot beat Diane Kessler's lockout alone; breaking the wall runs straight through Alistair Finch's wholly self-interested math on West 45th Street.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work-hour Sunday post-matinee debrief; clear mutual partnership."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Week Two closes 93.4% with zero discounts, cleanly averting Clause Four Week One strike."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Live Fri-Sun performances verify 39-second stage-time spread across all five leads."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Diane Kessler locks 29 of 32 Broadway houses, isolating Alistair Finch's Cortlandt Theatre as the swing house."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Succession stands cleanly on Claire's callboard hook while Julian leads the Broadway League fight."},
                {"trigger_id": "trg_broadway_five_lead_tony_eligibility_gate", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "npc_helen_brennan", "npc_diane_kessler"], "interaction_or_collision": "39-second empirical audit gives St. Mark ironclad evidence entering Wed Mar 22 gate close and Fri Mar 24 ruling."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Nadia and Devon prepare their finalized April 10 Act One rehearsal calendar offstage."},
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": ["St. Mark Week Two closed 93.4% averting Clause Four cleanly", "Cortlandt Theatre hit 96.3%", "Diane Kessler locked 29 of 32 Broadway theatres onto her Lockout Pledge", "Priya Subramanian lands tomorrow night"],
                    "falsely_believes": ["Alistair Finch will fold to Shubert and Nederlander landlord pressure by Tuesday"],
                    "hides": ["Fierce relief at 93.4% undercut by real dread at the 29-of-32 wall"],
                    "must_not_know": ["That Victor Chen is about to offer Finch a private British Heritage exemption Tuesday morning"],
                    "nested_tom": ["Martha believes Julian and Priya confronting Finch in Shubert Alley is their only shot to stop signature #30"],
                },
                "npc_claire": {
                    "knows": ["All five equal leads clocked within 39 seconds across Helen Brennan's three audited weekend shows"],
                    "falsely_believes": ["39-second parity guarantees a painless, cost-free Tony ruling Friday"],
                    "hides": ["Quiet professional pride over the forensic cleanliness of her stopwatch sheets"],
                    "must_not_know": ["That Helen Brennan's Friday victory will still trigger a brutal Broadway League voter-screening suspension"],
                    "nested_tom": ["Claire believes Helen Brennan's anonymous auditors left Row Eight genuinely stunned Sunday afternoon"],
                },
            },
            "cause_and_effect": "Beat 275's open-ledger NYT column sparked a weekend rush -> Because St. Mark surged to 93.4% and verified 39-second parity while Diane Kessler panicked and locked 29 of 32 theatres, Alistair Finch becomes Broadway's decisive swing house -> Irreversible consequence: Julian, Greg, and arriving UK counsel Priya Subramanian head straight into Shubert Alley Tuesday noon.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Pops champagne celebrating 93.4%.",
                    "original_chosen_reaction": "Cuts off her own celebration in ten seconds flat to slap 29-of-32 and Finch's 96.3% onto the table.",
                    "new_light_reframe": "Keeps Act II tension escalating relentlessly with zero cheap victory lap.",
                    "voice_fingerprint_check": "Blunt, breathless Broadway survival accounting belongs uniquely to Martha Rosen.",
                },
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Boasts that nothing can stop them now.",
                    "original_chosen_reaction": "Immediately does the theatre math and sees only three houses left outside Diane's wall.",
                    "new_light_reframe": "Shows Rafael thinking like a genuine Co-Op stakeholder rather than an individual star.",
                    "voice_fingerprint_check": "Quick, street-sharp arithmetic belongs uniquely to Rafael Vega.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp strategic focus measuring Alistair Finch's greed rather than hoping for Mayfair virtue.",
                    "whole_life_pressure": "Priya Subramanian needs a briefing packet ready by Tuesday breakfast.",
                    "sensory_perceptions": {
                        "sight": "93.4% stamped green right beside Diane's 29-of-32 red trade wire on walnut.",
                        "hearing": "Callum laughing dryly over Claire's 39-second spread.",
                        "touch_and_kinesthetics": "Warm wool cuff resting along Claire's bound stopwatch clipboard.",
                        "smell": "Evening rain and stale theatre coffee.",
                        "taste": "Plain mineral water.",
                    },
                    "triggered_memories": ["Beat 227 watching Alistair Finch tear up Thames Broadcast's £160K memo purely for European cinema math."],
                    "emotions": {"surface_emotion": "razor_shubert_alley_focus", "hidden_underlying_emotion": "unsentimental_certainty_that_finch_respects_only_real_numbers"},
                    "needs": ["Meet Finch in Shubert Alley Tuesday with Priya and Greg before Diane Kessler closes signature #30"],
                    "intentions": "Prepare the transatlantic Clean-Glass revenue comparison with Priya Monday night.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_callum",
                    "entity_type": "human",
                    "unconscious_effects": "Gritty Glaswegian pride seeing his felt-padded chair role clock within 39 seconds of Simone's.",
                    "whole_life_pressure": "Lower back still requires 15 minutes of physio stretching every evening after matinees.",
                    "sensory_perceptions": {
                        "sight": "Claire's neat column listing 43:39 beside 44:18.",
                        "hearing": "Rafael counting out the three holdout houses on Broadway.",
                        "touch_and_kinesthetics": "Mild warmth along his lower lumbar leaning against the wooden chair back.",
                        "smell": "Wool and hot tea.",
                        "taste": "Ginger tea.",
                    },
                    "triggered_memories": ["Beat 250 gliding his felt chair across Lyttelton's spruce before 450 cinemas."],
                    "emotions": {"surface_emotion": "dry_glaswegian_vindication", "hidden_underlying_emotion": "wary_curiosity_whether_five_leads_will_split_the_ballot"},
                    "needs": ["Keep his back loose and deliver two spotless final audit shows before Wednesday"],
                    "intentions": "Rest tonight and stand squarely beside all four peers in Midtown Friday.",
                    "internal_monologue": "Thirty-nine seconds across five of us. Try telling Manchester and Glasgow three of us are Featured now, Helen Brennan.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Keen sporting amusement reading both Nadia Osei's column and Diane Kessler's increasingly frantic texts.",
                    "whole_life_pressure": "Cortlandt Theatre landlords calling Monday morning asking why he has not signed Lockout Pledge #30.",
                    "sensory_perceptions": {"sight": "Cortlandt's 96.3% wrap beside St. Mark's 93.4% rebound.", "hearing": "Diane Kessler leaving a clipped voicemail requesting a Tuesday 11:30 AM lobby meeting with Victor Chen.", "touch_and_kinesthetics": "Heavy silver whiskey tumbler resting cool on Mayfair linen.", "smell": "Peat scotch and Manhattan rain.", "taste": "Single malt."},
                    "triggered_memories": ["Beat 252 watching Lady Justice Ashworth's 3-0 judgment double his European cinema grosses overnight."],
                    "emotions": {"surface_emotion": "urbane_predatory_amusement", "hidden_underlying_emotion": "calculating_appetite_for_a_lucrative_broadway_clean_glass_capture"},
                    "needs": ["Extract maximum commercial leverage from both Diane Kessler and Julian Kaczmarek before committing"],
                    "intentions": "Hear Victor Chen's private pitch Tuesday at 11:30 AM, then walk straight out into Shubert Alley at noon.",
                    "internal_monologue": "Eighty-nine-point-six to ninety-three-point-four in three days without a discount code. Impressive, Julian. Still two-point-nine points behind me, however; let us hear what Victor Chen begs with at eleven-thirty.",
                    "offscreen_activity": "Reviews Cortlandt's 96.3% wrap and confirms Diane Kessler and Victor Chen's 11:30 AM Tuesday meeting in his lobby.",
                },
            ],
        },
        "screenplay_beat": {"script": script278},
        "player_handoff": {
            "active_dilemma": "Diane Kessler holds 29 of 32 Broadway theatres and meets Alistair Finch with Victor Chen inside Cortlandt Theatre Tuesday morning before noon.",
            "prompt": "Step forward to Tuesday noon, March 21, 2028 in Shubert Alley beside Greg Okafor and freshly arrived UK counsel Priya Subramanian to confront Alistair Finch, Diane Kessler, and Victor Chen in daylight.",
        },
    }

    # =========================================================================
    # BEAT 279: Tue Mar 21, 2028 - 16:00:00Z (12:00 PM EDT / 4:00 PM GMT)
    # Ext. Shubert Alley (between St. Mark & Cortlandt Theatre).
    # Priya Subramanian lands from London to join Julian & Greg Okafor right as
    # Alistair Finch & Peter Halvorsen step out of Cortlandt's lobby with Diane
    # Kessler & Victor Chen pressing Finch to become Lockout Signature #30!
    # Victor floats a sneaky "British Heritage" exemption for Hargrave if Finch
    # signs against St. Mark; Diane threatens Shubert/Nederlander fallout!
    # Finch stays 100% unreformed shark: mocks Victor's carve-out (Oct 28 proved
    # Clean-Glass prints real cash!) & tells Julian straight: win Friday's 5-lead
    # Tony ruling AND beat 96.1% to prove Broadway buys Clean-Glass, and Mayfair
    # flies Clive Henshaw in to film Hargrave on West 45th Street, cracking the
    # 32-theatre lockout from inside!
    # =========================================================================
    p279 = (
        "Forty-two hours and twenty minutes later on Tuesday noon, March 21, at twelve o'clock EDT inside crisp sun-lit Shubert Alley between West "
        "Forty-Fourth and West Forty-Fifth Street, I walk out beside Greg Okafor and freshly arrived Equity UK counsel Priya Subramanian straight into "
        "Alistair Finch and Peter Halvorsen exiting Cortlandt Theatre's lobby right ahead of Broadway League counsel Diane Kessler and Hudson Stream's "
        "Victor Chen. Overhearing Victor pitch Finch a private British Heritage streaming exemption for Hargrave IF Alistair signs Diane's Lockout "
        "Pledge as theatre number thirty to isolate St. Mark, while Diane reminds Finch frostily how commercial Midtown landlords treat lone dissenters, "
        "I watch Alistair laugh dryly at Victor's carve-out before turning cool Mayfair eyes straight onto our ninety-three-point-four-percent tally. "
        "Refusing to flatter Finch or beg for an alliance in front of Diane Kessler, I lay pure transatlantic profit math straight across the red brick: "
        "\"Welcome to New York, Priya, and listen closely to Victor Chen offering Mayfair a special British Heritage side door while twenty-nine American "
        "houses get locked into flat buyouts, Diane. You already know why Alistair has not uncapped his fountain pen, Victor: his October twenty-eighth "
        "Hargrave Clean-Glass print cleared triple your flat cheque across four hundred European cinemas without losing a penny to union residuals. Keep "
        "your blank line blank until Sunday, Alistair: Friday morning five equal leads answer Helen Brennan with a thirty-nine-second live audit, and by "
        "Sunday night St. Mark clears ninety-six-point-one in broad daylight. Then decide whether Mayfair wants Clive Henshaw filming Hargrave on West "
        "Forty-Fifth Street or wants Diane Kessler capping your ceiling.\""
    )

    script279 = "\n".join([
        "EXT. SHUBERT ALLEY - BETWEEN WEST 44TH & WEST 45TH STREET - NOON",
        "",
        "12:00 PM EDT / 4:00 PM GMT. Crisp noon sun slants across red Broadway brick. Julian, Greg Okafor, and PRIYA SUBRAMANIAN (38, sharp trench coat, Lincoln's Inn brief) meet Alistair Finch and Peter Halvorsen stepping from Cortlandt Theatre right ahead of Diane Kessler and Victor Chen.",
        "",
        "VICTOR",
        f"""Be realistic, Alistair: sign Diane's pledge as house number thirty before two o'clock, keep the Broadway League unified against perpetual US templates, and Hudson Stream grants Hargrave a quiet British Heritage licensing carve-out clearing your European print clean! {sc("M", "person_or_agent", "npc_victor_chen", 25, {"emotional": "sleek_sunset_compromise -> urgent_divide_and_conquer_pitch"}, "Victor offered Alistair a private British Heritage carve-out to isolate St. Mark as house #30")}""",
        "",
        "DIANE",
        f"""Twenty-nine of thirty-two Broadway theatres stand signed, Alistair. Commercial landlords on Forty-Fifth Street have long memories when a visiting London producer breaks multi-employer ranks for an ideological crusade. {sc("M", "person_or_agent", "npc_diane_kessler", 25, {"emotional": "razor_statutory_warning -> icy_landlord_coercion"}, "Diane warned Alistair of Midtown commercial landlord retaliation if he refused Lockout signature #30")}""",
        "",
        "PRIYA",
        f"""Careful, Miss Kessler: threatening commercial landlord retaliation over an independent producer's union bargaining rights reads remarkably nicely inside Greg Okafor's Sherman Act brief! {sc("M", "person_or_agent", "npc_priya", 25, {"location": "loc_shubert_alley", "emotional": "historic_appellate_triumph -> razor_transatlantic_combat_clarity"}, "Priya challenged Diane Kessler's landlord threat straight in Shubert Alley")}""",
        "",
        "ALISTAIR",
        f"""Good heavens, Victor, a 'British Heritage carve-out'? Do I look like a man who begs Hudson Stream for pocket change when my October twenty-eighth Clean-Glass print already tripled your opening bid across Europe? Still, do not mistake Mayfair for a union saint, Julian: your ninety-three-point-four still trails my ninety-six-point-three by two-point-nine points! {sc("M", "person_or_agent", "npc_alistair", 25, {"location": "loc_shubert_alley", "emotional": "razor_shubert_alley_wager -> cool_shark_leverage_command"}, "Alistair mocked Victor's carve-out while holding St. Mark strictly to his 96.1% wager")}""",
        "",
        "JULIAN",
        f"""Welcome to New York, Priya, and listen closely to Victor Chen offering Mayfair a special British Heritage side door while twenty-nine American houses get locked into flat buyouts, Diane. You already know why Alistair has not uncapped his fountain pen, Victor: his October twenty-eighth Hargrave Clean-Glass print cleared triple your flat cheque across four hundred European cinemas without losing a penny to union residuals. Keep your blank line blank until Sunday, Alistair: Friday morning five equal leads answer Helen Brennan with a thirty-nine-second live audit, and by Sunday night St. Mark clears ninety-six-point-one in broad daylight. Then decide whether Mayfair wants Clive Henshaw filming Hargrave on West Forty-Fifth Street or wants Diane Kessler capping your ceiling. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_shubert_alley", "emotional": "razor_shubert_alley_focus -> unsentimental_equal_wager_command"}, "Julian framed Alistair's choice strictly on transatlantic Clean-Glass profit math right before Diane and Victor")}""",
        "",
        "HALVORSEN",
        "Clive Henshaw's brass-pinned fixed glass on West Forty-Fifth Street with fourteen Equity actors earning perpetual US residuals? Admit it, Alistair, your pulse just sped up.",
        "",
        "ALISTAIR",
        "Beat ninety-six-point-one by Sunday AND hold five equal Leading names past Helen Brennan Friday morning, Julian. Do both, and I tear Diane's lockout open from the inside strictly because Broadway Clean-Glass prints money. Good afternoon, Miss Kessler.",
    ])

    beat279 = {
        "turn_metadata": {
            "beat_id": 279,
            "scene_title": "Shubert Alley: Twenty-Nine of Thirty-Two",
            "location_id": "loc_shubert_alley",
            "in_world_timestamp": "2028-03-21T16:00:00Z",
            "in_world_day_label": "Tuesday, Mar 21, 2028 - 12:00 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 18 hours 20 minutes",
            "calendar_check": "Advances monotonically from Beat 278 (Sun Mar 19, 2028 21:40:00Z) to Tue Mar 21, 2028 16:00:00Z (12:00 PM EDT / 4:00 PM GMT).",
            "why_cut_here": "Cuts right as Alistair Finch spurns Victor Chen's carve-out in front of Diane Kessler and locks a razor-clear two-part wager: win Friday's five-lead ruling AND beat 96.1% by Sunday.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Diane Kessler and Victor Chen want Alistair Finch to sign Lockout Pledge #30 while Julian and Priya want Finch to keep the wall cracked open",
                    "what_if_they_fail": "Diane locks 30 of 32 theatres and crushes US Clean-Glass before Friday's hearing",
                    "why_now": "Three days before Fri Mar 24's Midtown Tony Eligibility ruling with Priya Subramanian freshly landed from London",
                },
                "value_charge_flip": "league_unity: 29_of_32_chokehold -> public_mayfair_defiance_on_profit_math",
                "active_opposition_and_clock": "Fri Mar 24 Tony ruling + Sun Mar 26 96.1% wager + Diane's 29 locked theatres",
                "someone_behaves_badly": "Victor Chen dangles a back-door British Heritage carve-out to buy off Finch while Diane Kessler threatens Midtown commercial landlord retaliation.",
            },
            "core_problem": "Alistair Finch is never going to become a union crusader; he will only break Diane Kessler's 32-theatre wall if Clean-Glass beats commercial orthodoxy on cold Broadway numbers.",
            "pressure_and_dilemma": "Win an unprecedented five-lead Tony ruling Friday AND climb past 96.1% by Sunday without a single discount, or watch Mayfair sign Diane's lockout Monday.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work-hour Shubert Alley confrontation; zero interference with personal parity."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Zero-discount open ledger holds steady chasing 96.1%."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Five equal leads stand squarely on the line for Friday's ruling."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Finch rejects Victor's Heritage carve-out on profit math and stakes breaking the 32-theatre lockout on Friday's ruling + Sunday's 96.1%."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Nadia and Devon prep April 10 independently while Julian handles Shubert Alley."},
                {"trigger_id": "trg_broadway_five_lead_tony_eligibility_gate", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "npc_helen_brennan", "npc_diane_kessler"], "interaction_or_collision": "Finch ties his Clean-Glass Broadway move directly to St. Mark surviving Helen Brennan Friday morning."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "April 10 countdown holds steady across the alley."},
            ],
            "who_knows_what": {
                "npc_alistair": {
                    "knows": ["Victor offered a private British Heritage carve-out if he signs #30", "Diane Kessler threatened Midtown landlord blowback", "St. Mark hit 93.4% with a 39-second 5-lead audit", "Priya Subramanian is in Manhattan beside Greg Okafor"],
                    "falsely_believes": ["St. Mark probably tops out around 95% rather than actually clearing 96.1% by Sunday"],
                    "hides": ["Genuine commercial appetite to beat Diane Kessler and capture Hargrave on Broadway under Clean-Glass"],
                    "must_not_know": ["That Friday's historic 5-lead Tony ruling + Diane's retaliatory voter-screening suspension will vault St. Mark straight to 96.4% Sunday"],
                    "nested_tom": ["Alistair believes Diane Kessler just made a tactical blunder threatening landlords in front of Priya Subramanian"],
                },
                "npc_diane_kessler": {
                    "knows": ["Alistair Finch mocked Victor's carve-out and kept his Lockout Pledge blank in front of Priya Subramanian and Greg Okafor"],
                    "falsely_believes": ["Helen Brennan will still split St. Mark 2-Lead/3-Featured Friday morning, collapsing Alistair's wager"],
                    "hides": ["Sharp alarm realizing Alistair Finch is actively eyeing a West 45th Street Clean-Glass capture with Clive Henshaw"],
                    "must_not_know": ["That she will have to pull the nuclear FMCS Multi-Employer Impasse lever in early April"],
                    "nested_tom": ["Diane believes if she suspends St. Mark from League voter screenings Friday, commercial investors will panic"],
                },
            },
            "cause_and_effect": "Beat 278's 29-of-32 encirclement put Cortlandt Theatre on the knife edge -> Because Julian and Priya meet Finch in daylight right as Victor offers a sham carve-out, Finch spurns #30 and sets a crystal-clear Friday+Sunday wager -> Irreversible consequence: Fri Mar 24's Midtown Tony Eligibility hearing now decides BOTH five-lead parity AND whether Mayfair cracks the Broadway League lockout.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Declares he has seen the light and joins St. Mark's union crusade.",
                    "original_chosen_reaction": "Ridicules Victor's carve-out strictly on European profit math while coolly holding St. Mark to beating 96.1%.",
                    "new_light_reframe": "Keeps Alistair Finch razor-sharp, unsentimental, and 100% true to five seasons of Mayfair characterization.",
                    "voice_fingerprint_check": "Dry, amused, ruthlessly commercial aristocratic cadence belongs solely to Alistair Finch.",
                },
                {
                    "character_id": "npc_priya",
                    "obvious_cliche_reaction": "Stands quietly as a foreign observer deferring to US counsel.",
                    "original_chosen_reaction": "Immediately skewers Diane Kessler's commercial landlord threat straight onto Greg's federal antitrust record.",
                    "new_light_reframe": "Brings Season 4's Strand champion seamlessly into Broadway combat.",
                    "voice_fingerprint_check": "Surgical statutory bite belongs unmistakably to Priya Subramanian.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Dry relish playing chess with Alistair Finch in daylight without a single manipulative trick or hidden card.",
                    "whole_life_pressure": "Tomorrow closes the 21-day audited preview gate before Friday's Midtown hearing.",
                    "sensory_perceptions": {
                        "sight": "Red Shubert Alley brick framing Cortlandt's glowing gold Hargrave marquee opposite St. Mark's side doors.",
                        "hearing": "Priya's crisp London legal bite cutting straight across Diane Kessler's chill.",
                        "touch_and_kinesthetics": "March breeze brushing cold across bare hands in open coat pockets.",
                        "smell": "Roasted alley chestnuts and diesel off Eighth Avenue.",
                        "taste": "Sharp cold air.",
                    },
                    "triggered_memories": ["Beat 259 meeting Alistair and Nadia Patel on this exact Shubert Alley pavement on Leap Day."],
                    "emotions": {"surface_emotion": "unsentimental_equal_wager_command", "hidden_underlying_emotion": "fierce_exhilaration_hearing_finch_say_broadway_clean_glass_prints_money"},
                    "needs": ["Seal the 21-day forensic audit cleanly tomorrow and stand behind all five leads Friday"],
                    "intentions": "Walk back into St. Mark with Priya and Greg to review Claire's final 21-day binder.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_priya",
                    "entity_type": "human",
                    "unconscious_effects": "Jet-lagged focus sharpened instantly by recognizing the exact Cavendish corporate arrogance in American tailoring.",
                    "whole_life_pressure": "Equity UK remote check-in with Gareth Price at 3 PM EDT.",
                    "sensory_perceptions": {
                        "sight": "Diane Kessler's navy wool shoulder stiffening at the words Sherman Act.",
                        "hearing": "Peter Halvorsen teasing Alistair about Clive Henshaw's brass pins.",
                        "touch_and_kinesthetics": "Heavy Lincoln's Inn casebook tucked snug under her arm.",
                        "smell": "Manhattan street steam and wool.",
                        "taste": "Strong black tea.",
                    },
                    "triggered_memories": ["Beat 252 winning 3-0 in Courtroom 71 on the Strand."],
                    "emotions": {"surface_emotion": "razor_transatlantic_combat_clarity", "hidden_underlying_emotion": "delight_at_working_side_by_side_with_greg_okafor_in_manhattan"},
                    "needs": ["Anchor Friday's Midtown testimony on clean empirical labor and stage-time facts"],
                    "intentions": "Prep Claire's 21-day forensic binder with Greg Okafor this afternoon.",
                    "internal_monologue": "Same syndicate script, brighter billboards. And Alistair Finch still loves a profitable rebellion more than he loves Diane Kessler.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Steady grounded calm walking through final vocal warmups ahead of tomorrow's 21-day gate close.",
                    "whole_life_pressure": "Preparing her two-minute Friday testimony before Helen Brennan without sounding rehearsed.",
                    "sensory_perceptions": {"sight": "Beat 1's worn white spike tape glowing under St. Mark's house lamps.", "hearing": "Imogen and Callum running a quiet cue-to-cue near the felt chair.", "touch_and_kinesthetics": "Warm herbal tea cup cradling her palms.", "smell": "Sitka spruce and chamomile.", "taste": "Warm honey."},
                    "triggered_memories": ["Beat 261 standing flat beside Imogen, Hannah, and Callum against Featured demotion."],
                    "emotions": {"surface_emotion": "grounded_pre_hearing_clarity", "hidden_underlying_emotion": "quiet_resolve_for_friday_midtown_testimony"},
                    "needs": ["Keep all five leads completely honest about Friday's real ballot-splitting cost"],
                    "intentions": "Meet the full ensemble onstage tomorrow at 4:15 PM to seal the 21-day gate.",
                    "internal_monologue": "Let Julian and Priya deal with Alistair in the alley. Friday morning belongs to the five of us walking into Helen Brennan's room as equals.",
                    "offscreen_activity": "Runs quiet vocal warmups onstage with Imogen, Hannah, Callum, and Rafael ahead of evening preview.",
                },
            ],
        },
        "screenplay_beat": {"script": script279},
        "player_handoff": {
            "active_dilemma": "Wednesday afternoon closes St. Mark's 21-day audited preview gate (Mar 1 - Mar 22) ahead of Friday's decisive Midtown Tony Eligibility Hearing.",
            "prompt": "Step forward to Wednesday afternoon, March 22, at 4:15 PM EDT on St. Mark's Sitka spruce deck to seal the 21-day forensic binder and confront the real ballot-splitting risk with all five leads.",
        },
    }

    # =========================================================================
    # BEAT 280: Wed Mar 22, 2028 - 20:15:00Z (4:15 PM EDT / 8:15 PM GMT)
    # St. Mark Repertory, Mainstage.
    # Exact close of the 21-day audited preview gate (Mar 1 - Mar 22)!
    # Claire, Greg, and Priya seal the 16-performance forensic binder: all five
    # equal leads clocked within 42 seconds of mean live stage time!
    # Real ensemble honesty (no Disney fairy tale): Rafael names straight that
    # winning 5 Leading slots Friday means five names splitting votes on one
    # crowded Tony ballot with genuine risk of zero nominations! All five lock
    # ranks anyway, while Nadia Patel & Devon Brooks hand Daniel their clean
    # April 10 Act One rehearsal calendar completely independent of Julian!
    # =========================================================================
    p280 = (
        "Twenty-eight hours and fifteen minutes later on Wednesday afternoon, March 22, at four-fifteen PM EDT on St. Mark's Sitka spruce deck, "
        "exact close of our twenty-one-day audited preview gate, I stand beside Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, "
        "Claire, Martha Rosen, Greg Okafor, and Priya Subramanian while Nadia Patel and Devon Brooks hand Daniel their finalized April tenth Act One "
        "rehearsal schedule off the shared brass key hook. Watching Claire seal sixteen audited performances into our Midtown hearing binder showing "
        "all five leads within forty-two seconds of equal live stage weight with zero discounts and zero waivers, I listen quietly as Rafael voices the "
        "one real risk nobody should sugarcoat before Friday: if Helen Brennan actually grants five equal Leading slots, five names from one show can "
        "split Tony voters straight down to zero nominations. Refusing to sell them a painless fairytale or step in front of their voices Friday, I hold "
        "the room dead honest on Beat One's white spike tape: "
        "\"Sixteen audited performances sealed inside forty-two seconds, Claire and Priya: zero star padding, zero waivers, twenty-one-day gate closed "
        "spotless ahead of Friday eleven AM. And thank you for naming the real price out loud before anyone walks into Midtown, Rafael: winning five "
        "equal Leading slots Friday carries a brutal, honest risk that Tony ballots split across five names and cost every one of you a trophy. Nobody "
        "at this table lies about that cost. Friday morning I sit silent in the back row of Helen Brennan's boardroom while Claire lays down her "
        "stopwatches and the five of you speak in your own voices. If anybody wants to walk away from that ballot risk right now, say so in daylight.\""
    )

    script280 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - LATE AFTERNOON",
        "",
        "4:15 PM EDT / 8:15 PM GMT. Close of the 21-day audit gate (Mar 1 - Mar 22). Claire seals a thick blue binder over Ewan's spruce beside Greg and Priya as Nadia Patel and Devon Brooks hand Daniel their printed April 10 schedule.",
        "",
        "CLAIRE",
        f"""Four-sixteen PM: twenty-one-day audited preview gate closed spotless! Sixteen performances logged, zero billing waivers, zero buyouts, and all five leads clocked within FORTY-TWO SECONDS of mean live stage time! Midtown hearing binder sealed and witnessed! {sc("W", "group_or_faction", "grp_production_equity", 25, {"cohesion": "21_day_forensic_42_second_parity_binder_sealed_for_march_24_hearing"}, "Claire sealed the complete 21-day 42-second stage-time audit binder for Friday's Tony hearing")}""",
        "",
        "NADIA PATEL",
        "And Daniel, here is our clean April tenth Act One calendar for The Open House: Devon and I scheduled zero overlap with St. Mark's evening run, zero notes requested from Julian.",
        "",
        "DEVON",
        "Take Friday's room apart, everybody; April tenth belongs to us.",
        "",
        "Rafael exhales once, resting one palm against Callum's felt-padded chair back, eyes level and candid across his four peers.",
        "",
        "RAFAEL",
        f"""Hold up one honest second before we sign Claire's binder. I am NOT flinching off five equal leads, Callum, relax. Still, hear the truth straight: if Helen Brennan actually rules all five of us Leading Friday, five names competing on the exact same Broadway Lead ballot could split Tony voters down to ZERO nominations for any of us. Let us walk into Midtown with our eyes wide open! {sc("M", "person_or_agent", "npc_rafael", 25, {"emotional": "sharp_defensive_pride_flare -> sober_eyes_open_solidarity"}, "Rafael openly named the real 5-way Tony ballot-splitting cost ahead of Friday's hearing")}""",
        "",
        "JULIAN",
        f"""Sixteen audited performances sealed inside forty-two seconds, Claire and Priya: zero star padding, zero waivers, twenty-one-day gate closed spotless ahead of Friday eleven AM. And thank you for naming the real price out loud before anyone walks into Midtown, Rafael: winning five equal Leading slots Friday carries a brutal, honest risk that Tony ballots split across five names and cost every one of you a trophy. Nobody at this table lies about that cost. Friday morning I sit silent in the back row of Helen Brennan's boardroom while Claire lays down her stopwatches and the five of you speak in your own voices. If anybody wants to walk away from that ballot risk right now, say so in daylight. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "unsentimental_equal_wager_command -> calm_pre_hearing_candor"}, "Julian refused to sugarcoat ballot splitting and handed Friday's testimony completely to Claire and the five leads")}""",
        "",
        "IMOGEN",
        "Zero trophies as five sovereign equals beats a shiny statue bought by shoving three of your mates below the line! Sign my name first, Claire!",
        "",
        "SIMONE",
        "Five equal names, eyes wide open, zero director speeches Friday morning. Eleven AM sharp in Midtown, everyone.",
    ])

    beat280 = {
        "turn_metadata": {
            "beat_id": 280,
            "scene_title": "Close of the Twenty-One-Day Gate",
            "location_id": "loc_st_mark_stage",
            "in_world_timestamp": "2028-03-22T20:15:00Z",
            "in_world_day_label": "Wednesday, Mar 22, 2028 - 4:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 4 hours 15 minutes",
            "calendar_check": "Advances monotonically from Beat 279 (Tue Mar 21, 2028 16:00:00Z) to Wed Mar 22, 2028 20:15:00Z (4:15 PM EDT / 8:15 PM GMT; exact close of Beat 261's 21-day gate Mar 1 - Mar 22).",
            "why_cut_here": "Cuts right as all five leads stare straight at the real cost of 5-way Lead Tony ballot splitting and sign Claire's sealed 42-second binder anyway.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "The five equal leads must decide whether fighting for equal Leading eligibility is still worth risking zero individual Tony nominations",
                    "what_if_they_fail": "Any crack in unanimity hands Diane Kessler and Helen Brennan an immediate 2/3 split Friday morning",
                    "why_now": "Exact close of the 21-day audit gate 43 hours before Friday 11 AM's Midtown hearing",
                },
                "value_charge_flip": "pre_hearing_solidarity: untested_ideal -> eyes_open_costed_unity",
                "active_opposition_and_clock": "43 hours to Fri Mar 24 11 AM Tony Eligibility Committee Hearing + Alistair's Sunday 96.1% wager",
                "someone_behaves_badly": None,
            },
            "core_problem": "Winning on principle in Broadway awards politics carries an unglamorous, real mathematical penalty that nobody can wish away.",
            "pressure_and_dilemma": "Accept a real risk of splitting ballots down to zero nominations, or blink at the 11th hour and let commercial billing hierarchy win.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work-hour stage assembly; Simone leads calmly beside her peers."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Open ledger holds clean chasing Sunday's 96.1% mark."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads sign behind Claire's 42-second audit binder with full awareness of Lead ballot splitting."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Friday's ruling unlocks or kills Alistair Finch's Shubert Alley wager."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Nadia and Devon deliver their clean April 10 rehearsal schedule with zero notes asked from Julian."},
                {"trigger_id": "trg_broadway_five_lead_tony_eligibility_gate", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "npc_helen_brennan", "npc_diane_kessler"], "interaction_or_collision": "21-day audit gate (Mar 1 - Mar 22) closes spotless at 42-second parity entering Fri Mar 24's decisive ruling."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "firing", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Nadia and Devon lock their April 10 rehearsal calendar cleanly beside Daniel."},
            ],
            "who_knows_what": {
                "npc_rafael": {
                    "knows": ["Claire's 21-day audit proves all five leads sit within 42 seconds of mean live stage time", "Julian is sitting silent Friday while the five leads speak for themselves", "Winning five Leading slots genuinely risks 5-way vote splitting"],
                    "falsely_believes": ["Helen Brennan will probably still try to force at least two of them into Featured"],
                    "hides": ["Quiet pride realizing he voiced the real fear without fracturing the ensemble"],
                    "must_not_know": ["That all five will win equal Leading eligibility Friday AND get hit immediately with Diane's League voter-screening suspension"],
                    "nested_tom": ["Rafael believes Callum and Imogen respected him twice as much for naming the ballot math straight"],
                },
                "npc_imogen": {
                    "knows": ["All five equal leads are signed onto Claire's 42-second Midtown binder", "Nadia and Devon's April 10 schedule is already printed and clean"],
                    "falsely_believes": ["Winning Helen Brennan's vote Friday ends Diane Kessler's leverage over Tony voters"],
                    "hides": ["Fierce Manchester joy getting to walk into a Midtown Broadway boardroom as an equal lead"],
                    "must_not_know": ["That Diane Kessler's Executive Board already drafted a League Voter-Screening Suspension ready for Friday afternoon"],
                    "nested_tom": ["Imogen believes Julian stepping back from Friday's podium shows total trust in all five of them"],
                },
            },
            "cause_and_effect": "Beat 279 locked Alistair's wager onto Friday's Tony hearing -> Because the 21-day audit gate closes at 42-second parity and Rafael names the ballot-splitting risk openly without anyone blinking, all five leads sign Claire's binder united -> Irreversible consequence: St. Mark enters Friday's Midtown Tony Eligibility Committee Hearing armed with airtight empirical proof and zero founder spin.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Gives a rousing speech promising they will sweep every award.",
                    "original_chosen_reaction": "Names the brutal math of 5-way ballot splitting flat out loud so nobody walks into Midtown under illusions.",
                    "new_light_reframe": "Pays off Rafael's Beat 261 ambition arc with real adult maturity.",
                    "voice_fingerprint_check": "Blunt, unvarnished New York candor belongs uniquely to Rafael Vega.",
                },
                {
                    "character_id": "npc_imogen",
                    "obvious_cliche_reaction": "Says awards do not matter at all.",
                    "original_chosen_reaction": "Contrasts zero trophies as five equals straight against a statue bought by shoving three peers below the line.",
                    "new_light_reframe": "Anchors working-class solidarity in sharp, concrete terms.",
                    "voice_fingerprint_check": "Fierce Salford warmth and clarity belong solely to Imogen Adeyemi.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, grounded poise watching Nadia and Devon hand Daniel a finished April 10 calendar without once glancing at him.",
                    "whole_life_pressure": "Friday 11 AM Midtown hearing determines half of Alistair's wager.",
                    "sensory_perceptions": {
                        "sight": "Claire's blue forensic binder sitting cleanly over Beat 1's white spike tape.",
                        "hearing": "Imogen's sharp Salford laugh cutting straight through pre-hearing tension.",
                        "touch_and_kinesthetics": "Hands relaxed against the wooden apron edge.",
                        "smell": "Sitka spruce and black marker ink.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 261 watching Rafael voice his Lead Tony fear honestly in the mezzanine three weeks ago."],
                    "emotions": {"surface_emotion": "calm_pre_hearing_candor", "hidden_underlying_emotion": "quiet_awe_at_how_wholly_adult_this_company_has_become"},
                    "needs": ["Hold silent backing Friday morning while Claire and the five leads make Broadway history"],
                    "intentions": "Check final brief citations with Priya and Greg tonight before getting full sleep.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Unexpected peace holding Nadia and Devon's crisp April 10 rehearsal schedule in one hand while Claire seals St. Mark's 21-day binder.",
                    "whole_life_pressure": "Finalizing Act Two scene outline for The Open House before April 10.",
                    "sensory_perceptions": {
                        "sight": "Clean typed April 10 dates clipped right beside his yellow pages.",
                        "hearing": "Five actors signing Claire's sheet one after another.",
                        "touch_and_kinesthetics": "Red pen capped peacefully in his breast pocket.",
                        "smell": "Fresh printer paper and spruce.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 274 rubbing his temples in Row Two thinking co-direction was dead."],
                    "emotions": {"surface_emotion": "quiet_playwright_steadiness", "hidden_underlying_emotion": "deep_gratitude_that_both_directors_and_all_five_actors_held"},
                    "needs": ["Stand beside his cast in Midtown Friday morning"],
                    "intentions": "Walk out into Friday's hearing carrying zero fear.",
                    "internal_monologue": "Forty-two seconds across five leads, and an April tenth schedule built without one director's tantrum. Whatever Helen Brennan rules Friday, this room already won.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helen_brennan",
                    "entity_type": "human",
                    "unconscious_effects": "Austere fascination reading her two anonymous auditors' independent stopwatch sheets matching Claire's numbers down to the second.",
                    "whole_life_pressure": "Three commercial League governors already emailing her demanding strict enforcement of the March 13 Provisional Split Notice.",
                    "sensory_perceptions": {"sight": "Two anonymous orange-tabbed stopwatch sheets sitting side by side beside Diane Kessler's legal brief.", "hearing": "Evening rain pattering on Midtown glass.", "touch_and_kinesthetics": "Silver reading glasses resting lightly against her fingertips.", "smell": "Old mahogany and lemon tea.", "taste": "Warm lemon."},
                    "triggered_memories": ["Sixty years of Tony Administration billing precedent she swore to uphold fairly."],
                    "emotions": {"surface_emotion": "impartial_judicial_gravity", "hidden_underlying_emotion": "quiet_determination_not_to_bend_empirical_fact_for_diane_kessler"},
                    "needs": ["Deliver a ruling Friday that honors real empirical stage-time truth without creating a fake ballot shield"],
                    "intentions": "Test all five actors face to face at 11 AM Friday before polling her committee.",
                    "internal_monologue": "Forty-two seconds across sixteen shows, verified by my own anonymous auditors. Diane Kessler is going to detest my afternoon, and St. Mark's cast is going to learn how unforgiving a five-way Lead ballot truly is.",
                    "offscreen_activity": "Cross-checks her two anonymous auditors' Fri-Sun stopwatch logs ahead of Friday's 11 AM committee hearing.",
                },
            ],
        },
        "screenplay_beat": {"script": script280},
        "player_handoff": {
            "active_dilemma": "Friday morning, March 24, 2028 arrives: Helen Brennan's Tony Eligibility Committee Hearing in Midtown Manhattan decides whether five equal leads survive above the title or get forcibly split 2/3.",
            "prompt": "Step forward to Friday morning, March 24, at 11:00 AM EDT inside the Midtown Tony Administration Boardroom for the decisive eligibility hearing.",
        },
    }

    return [(p277, beat277), (p278, beat278), (p279, beat279), (p280, beat280)]


def build_chunk_20_part_c() -> list[tuple[str, dict[str, Any]]]:
    """Beats 281-284: Midtown Hearing: Five Equal Chairs, The Precedent and the Price, Grove Street After Midtown, Sunday Grosses and the Shubert Crack."""

    # =========================================================================
    # BEAT 281: Fri Mar 24, 2028 - 15:00:00Z (11:00 AM EDT / 3:00 PM GMT)
    # Midtown Tony Administration Committee Hearing Room.
    # The Fri Mar 24 Eligibility Showdown! Chair Helen Brennan (62) presides
    # beside Diane Kessler; opposite sit Claire (21-day 42-second audit binder),
    # all five equal leads, Greg Okafor, Priya Subramanian, Martha, Daniel, and
    # Julian seated quietly in the rear row. Diane argues St. Mark is hijacking
    # Tony rules for foreign labor politics; Julian declines to speak for the
    # cast and hands the floor completely to Claire and all five leads in their
    # own razor-distinct voices. Helen calls a 90-minute closed vote!
    # =========================================================================
    p281 = (
        "One day and eighteen hours and forty-five minutes later on Friday morning, March 24, at eleven o'clock EDT inside the wood-paneled Midtown "
        "Tony Administration Hearing Room, I sit quietly in the rear observer row beside Daniel and Martha Rosen while Chair Helen Brennan presides "
        "opposite Broadway League counsel Diane Kessler, Equity US deputy Greg Okafor, UK counsel Priya Subramanian, Claire, and all five equal leads. "
        "Listening evenly as Diane Kessler delivers a razor-sharp brief accusing St. Mark of abusing awards eligibility to import British collective "
        "bargaining into commercial Broadway contracts and demanding immediate enforcement of the March thirteenth Provisional Split Notice, I stay seated "
        "when Helen Brennan glances toward the rear row inviting a director's opening summary, handing the entire hearing directly to Claire's empirical "
        "stopwatch binder and all five actors' own voices: "
        "\"Zero director's speech from the back row today, Helen, because five sovereign leads do not need a founder translating their work. Claire's "
        "twenty-one-day binder on your mahogany table logs sixteen consecutive live performances within forty-two seconds of equal stage weight, matching "
        "whatever your own anonymous auditors timed in Row Eight last weekend. Diane Kessler calls five equal names foreign labor politics; put your "
        "questions straight to Simone, Imogen, Rafael, Hannah, and Callum face to face and let empirical Broadway stage time decide March twenty-fourth.\""
    )

    script281 = "\n".join([
        "INT. TONY ADMINISTRATION COMMITTEE BOARDROOM - MIDTOWN - MORNING",
        "",
        "11:00 AM EDT / 3:00 PM GMT. Tall oak paneling frames a long mahogany table. HELEN BRENNAN sits beside committee governors and Diane Kessler facing Claire's sealed blue binder, all five St. Mark leads, Greg Okafor, and Priya. Julian sits in the rear observer row beside Daniel and Martha.",
        "",
        "DIANE",
        f"""Let us call this what it is, Helen: St. Mark is weaponizing Tony Administration eligibility to import foreign UK collective-bargaining politics onto Broadway! Sixty years of commercial billing precedent separate two above-the-title leads from three featured roles. Enforce your March thirteenth Provisional Split Notice today before ideological billing wrecks spring investor confidence! {sc("M", "person_or_agent", "npc_diane_kessler", 25, {"location": "loc_midtown_tony_boardroom", "emotional": "icy_landlord_coercion -> surgical_committee_advocacy"}, "Diane pressed Helen Brennan to enforce the March 13 Provisional Split Notice")}""",
        "",
        "HELEN",
        f"""Noted, Diane. Before I hear the performers, Mr. Kaczmarek, as director of record on both plays, do you wish to open from the podium? {sc("M", "person_or_agent", "npc_helen_brennan", 25, {"location": "loc_midtown_tony_boardroom", "emotional": "stark_march_24_ultimatum -> austere_empirical_command"}, "Helen opened the decisive March 24 Tony Eligibility Committee Hearing")}""",
        "",
        "JULIAN",
        f"""Zero director's speech from the back row today, Helen, because five sovereign leads do not need a founder translating their work. Claire's twenty-one-day binder on your mahogany table logs sixteen consecutive live performances within forty-two seconds of equal stage weight, matching whatever your own anonymous auditors timed in Row Eight last weekend. Diane Kessler calls five equal names foreign labor politics; put your questions straight to Simone, Imogen, Rafael, Hannah, and Callum face to face and let empirical Broadway stage time decide March twenty-fourth. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_midtown_tony_boardroom", "emotional": "calm_pre_hearing_candor -> steady_back_row_trust"}, "Julian declined the podium and handed the Midtown hearing completely to Claire and the five equal leads")}""",
        "",
        "CLAIRE",
        "Tab One through Sixteen, Chair Brennan: forty-four minutes eighteen seconds high to forty-three thirty-nine low, zero cuts, verified under Equity US seal.",
        "",
        "IMOGEN",
        "No offense to your rulebook, Chair Brennan, yet nobody sits on Sitka spruce forty-four minutes a night carrying half a twin-bill just to be told she is 'Featured' to soothe Wall Street!",
        "",
        "CALLUM",
        "Thirty-nine seconds on your own auditors' watches, ma'am. Call three of us supporting and you might as well throw the stopwatches in the East River.",
        "",
        "RAFAEL",
        "I know five Leading names on one ballot could split every vote we earn down to zero nominations, Helen. I am still not letting this committee carve my name above theirs.",
        "",
        "SIMONE",
        "We share every breath on that wood equally, Helen. Judge the stage you audited, not Diane's trade war.",
        "",
        "Helen Brennan closes Claire's binder beside two orange-tabbed auditor folders and taps her gavel once.",
        "",
        "HELEN",
        "Unusually blunt testimony. This committee enters closed executive deliberation now. Return at one-fifteen sharp for our binding ruling.",
    ])

    beat281 = {
        "turn_metadata": {
            "beat_id": 281,
            "scene_title": "Midtown Hearing: Five Equal Chairs",
            "location_id": "loc_midtown_tony_boardroom",
            "in_world_timestamp": "2028-03-24T15:00:00Z",
            "in_world_day_label": "Friday, Mar 24, 2028 - 11:00 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 18 hours 45 minutes",
            "calendar_check": "Advances monotonically from Beat 280 (Wed Mar 22, 2028 20:15:00Z) to Fri Mar 24, 2028 15:00:00Z (11:00 AM EDT / 3:00 PM GMT).",
            "why_cut_here": "Cuts on Helen Brennan's gavel calling closed deliberation right after all five leads testify face to face over Claire's 42-second audit.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "All five leads want Helen Brennan's committee to vacate the March 13 Split Notice while Diane Kessler pushes hard to enforce 2 Leading / 3 Featured",
                    "what_if_they_fail": "Forced billing hierarchy fractures St. Mark's five-seat compact AND kills Alistair Finch's Shubert Alley wager",
                    "why_now": "Fri Mar 24 11 AM statutory eligibility deadline",
                },
                "value_charge_flip": "committee_momentum: procedural_hostility -> empirical_reckoning",
                "active_opposition_and_clock": "90-minute closed committee vote returning at 1:15 PM EDT + Diane Kessler holding League retaliation ready",
                "someone_behaves_badly": None,
            },
            "core_problem": "Sixty years of star-hierarchy Broadway billing norms collide directly against empirically verified 42-second five-lead parity.",
            "pressure_and_dilemma": "Even if Helen Brennan respects the stopwatch math, commercial Broadway League governors sit inside that closed deliberation room.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Formal institutional hearing; Simone speaks with total independent poise."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Open-ledger ethics stand publicly audited in Midtown."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads testify side by side defending equal Leading status with full candor."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Diane Kessler explicitly links Tony billing to St. Mark's Clean-Glass labor war."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Julian declines the podium completely, letting the actors represent themselves."},
                {"trigger_id": "trg_broadway_five_lead_tony_eligibility_gate", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "npc_helen_brennan", "npc_diane_kessler"], "interaction_or_collision": "Culminating committee hearing; binding ruling lands in Beat 282 at 1:15 PM."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Nadia and Devon monitor Midtown from Shubert Alley while preparing April 10."},
            ],
            "who_knows_what": {
                "npc_helen_brennan": {
                    "knows": ["Her two anonymous auditors' stopwatches corroborated Claire's 42-second parity spread", "All five leads explicitly accept the real ballot-splitting risk", "Julian refused to dominate the room from the podium"],
                    "falsely_believes": ["Diane Kessler will accept an empirical committee vote with professional restraint"],
                    "hides": ["Quiet, startled respect for Rafael Vega admitting the split-ballot cost straight to her face"],
                    "must_not_know": ["That Diane Kessler already carries a signed Broadway League Executive Board Voter-Screening Suspension inside her navy briefcase"],
                    "nested_tom": ["Helen believes Diane overplayed her hand by calling empirical stage-time data 'foreign labor politics'"],
                },
                "npc_diane_kessler": {
                    "knows": ["Helen Brennan's orange-tabbed anonymous auditor folders corroborate Claire's numbers", "All five actors stayed completely unbroken under pressure"],
                    "falsely_believes": ["Suspending St. Mark from the League's Shared Commercial Voter-Screening Pool will panic Martha and break Alistair Finch's curiosity"],
                    "hides": ["A freshly signed League Executive Board suspension notice tucked inside her red folder"],
                    "must_not_know": ["That suspending voter screenings will spark a massive public backlash driving St. Mark to 96.4% Sunday"],
                    "nested_tom": ["Diane believes Helen is about to vacate the split notice, forcing the League onto its secondary weapon immediately"],
                },
            },
            "cause_and_effect": "Beat 280 sealed the 42-second binder -> Because Julian steps back and Claire plus all five equal leads dismantle Diane's argument on raw empirical facts, Helen Brennan takes her own corroborating stopwatch logs into closed deliberation -> Irreversible consequence: the March 24 ruling returns at 1:15 PM sharp.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_diane_kessler",
                    "obvious_cliche_reaction": "Sneers cartoon villainy about hating artists.",
                    "original_chosen_reaction": "Frames her case in sharp, plausible Broadway institutional terms around 60 years of investor billing stability.",
                    "new_light_reframe": "Makes the ideological clash genuinely formidable rather than straw-man theatre.",
                    "voice_fingerprint_check": "Cool, razor-articulate corporate labor counsel diction belongs uniquely to Diane Kessler.",
                },
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Gives a passionate speech about brotherhood.",
                    "original_chosen_reaction": "Concedes the split-ballot risk bluntly to Helen Brennan's face and refuses division anyway.",
                    "new_light_reframe": "Neutralizes Helen's chief paternalistic objection in two sentences flat.",
                    "voice_fingerprint_check": "Unsentimental, proud New York grit belongs solely to Rafael Vega.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, grounded calm watching five artists command a Midtown boardroom better than any speech he ever could have written.",
                    "whole_life_pressure": "Ninety minutes until the committee returns; Sunday's 96.1% wager hangs on the result.",
                    "sensory_perceptions": {
                        "sight": "Helen Brennan's two orange auditor folders lying directly atop Claire's blue binder.",
                        "hearing": "Imogen, Callum, Rafael, and Simone each landing clean, distinct blows across oak.",
                        "touch_and_kinesthetics": "Hands resting relaxed on the chair arms in the rear row.",
                        "smell": "Beeswax mahogany polish and cool Midtown rain.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 251 listening to Priya dismantle Cavendish inside Courtroom 71 on the Strand."],
                    "emotions": {"surface_emotion": "steady_back_row_trust", "hidden_underlying_emotion": "fierce_quiet_pride_watching_all_five_leads_own_midtown"},
                    "needs": ["Hold steady through the 90-minute deliberation and brace for Diane Kessler's inevitable countermove"],
                    "intentions": "Watch Diane Kessler's red briefcase closely when the doors reopen at 1:15 PM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helen_brennan",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp judicial integrity bristling at Diane Kessler trying to tell her committee how to read stopwatches.",
                    "whole_life_pressure": "Three League governors inside the deliberation room will demand strict ballot parity with zero special shields.",
                    "sensory_perceptions": {
                        "sight": "Five actors sitting completely level beside each other with zero star choreography.",
                        "hearing": "Rafael conceding zero nominations without a trace of theatre.",
                        "touch_and_kinesthetics": "Cool wooden gavel resting beneath her thumb.",
                        "smell": "Old leather bindings and black tea.",
                        "taste": "Dry Earl Grey.",
                    },
                    "triggered_memories": ["Twenty years ago watching a brilliant repertory ensemble get carved into supporting slots for commercial posters."],
                    "emotions": {"surface_emotion": "austere_empirical_command", "hidden_underlying_emotion": "reluctant_admiration_for_st_mark_honesty"},
                    "needs": ["Forge a defensible ruling inside executive session honoring empirical stage time without bending Tony ballot math"],
                    "intentions": "Lead the committee to vacate the split notice while making the real 5-way ballot cost crystal clear.",
                    "internal_monologue": "My own auditors clocked thirty-nine seconds. We vacate the split notice on raw fact, refuse any special ensemble shield so ballot math stays ruthless, and let the chips fall where they may.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Razor alertness waiting for his West 45th Street assistant to relay the Midtown committee verdict at 1:15 PM.",
                    "whole_life_pressure": "Clive Henshaw's London assistant emailed provisional April Broadway camera rigging dates this morning.",
                    "sensory_perceptions": {"sight": "Blank 32-theatre Lockout Pledge lying flat beside a Cortlandt House profit projection.", "hearing": "Midday West 45th Street sound checks drifting up to his office.", "touch_and_kinesthetics": "Unopened gold fountain pen rolling lazily between fingers.", "smell": "Earl Grey and cedarwood.", "taste": "Warm tea."},
                    "triggered_memories": ["Beat 279 watching Julian lay transatlantic Clean-Glass profit math right across Shubert Alley."],
                    "emotions": {"surface_emotion": "watchful_mayfair_anticipation", "hidden_underlying_emotion": "secret_hope_julian_survives_midtown_so_he_can_outplay_diane_kessler"},
                    "needs": ["Know by 1:30 PM whether St. Mark's five-lead republic survived Helen Brennan"],
                    "intentions": "Keep his Lockout Pledge blank until Sunday's final Week Three gross sheet lands.",
                    "internal_monologue": "Hold five Leading slots past Helen Brennan, Julian. Give me an excuse to fly Clive Henshaw into West Forty-Fifth Street and watch Diane Kessler's face turn stone.",
                    "offscreen_activity": "Checks provisional April broadband cinema clearance dates with Nordic Art-House in Copenhagen while awaiting Midtown's 1:15 PM verdict.",
                },
            ],
        },
        "screenplay_beat": {"script": script281},
        "player_handoff": {
            "active_dilemma": "Ninety minutes of closed committee deliberation conclude at 1:15 PM EDT: Helen Brennan returns with the binding March 24 ruling, and Diane Kessler sits poised with her red briefcase.",
            "prompt": "Step forward two hours and fifteen minutes to Friday, March 24, at 1:15 PM EDT in the Midtown boardroom to receive Helen Brennan's ruling and confront Diane Kessler's backlash.",
        },
    }

    # =========================================================================
    # BEAT 282: Fri Mar 24, 2028 - 17:15:00Z (1:15 PM EDT / 5:15 PM GMT)
    # Midtown Tony Administration Committee Hearing Room.
    # HISTORIC, GENUINELY COSTED RULING (ZERO CHEAP MAGIC SWEEP!):
    # 1. Helen Brennan VACATES the March 13 Provisional Split Notice and certifies
    #    ALL FIVE ACTORS equally eligible in Leading categories on Claire's
    #    corroborated 42-second empirical audit -> RETIRES
    #    trg_broadway_five_lead_tony_eligibility_gate cleanly to EXPIRED!
    # 2. STEEP REAL COST: Zero "Special Ensemble Shield" - all five leads face
    #    ruthless 5-way Lead Tony ballot splitting! AND Diane Kessler immediately
    #    serves a Broadway League Executive Board Notice SUSPENDING St. Mark
    #    from the League's Shared Commercial Voter-Screening Pool pending an
    #    April 10 Multi-Employer Assembly & Labor Reckoning!
    # =========================================================================
    p282 = (
        "Two hours and fifteen minutes later at one-fifteen PM EDT inside the quiet Midtown boardroom as Chair Helen Brennan reopens session and reads "
        "her committee's binding March twenty-fourth ruling aloud, both halves of Broadway reality land at the exact same second. First, corroborated by "
        "her own anonymous auditors matching Claire's forty-two-second stage-time spread, the Committee vacates the March thirteenth Provisional Split "
        "Notice and certifies Simone, Imogen Adeyemi, Rafael, Hannah Doyle, and Callum Reid ALL equally eligible in Leading categories, retiring our "
        "twenty-one-day Eligibility Gate fulfilled in full. Second, Helen refuses any padded Ensemble Shield, leaving all five leads staring straight "
        "down ruthless five-way ballot splitting, AND before her gavel settles, Diane Kessler slaps a red-stamped Broadway League Executive Board Notice "
        "onto Greg Okafor's desk suspending St. Mark immediately from the League's Shared Commercial Voter-Screening Pool pending an April tenth "
        "Multi-Employer Labor Assembly! Rising calmly from the rear row beside Priya Subramanian and Greg, I take both the precedent and the scar straight "
        "in daylight: "
        "\"Thank you for honoring empirical stopwatches over commercial pressure, Helen, and we accept your exact warning on five-way Lead ballot math "
        "with zero complaint. Stamp our Broadway Five-Lead Eligibility Gate fulfilled in full and permanently expired on Equity US minutes, Greg. And "
        "read Diane Kessler's retaliatory suspension right into the open Midtown record, Priya: five minutes after an independent committee certifies "
        "five equal Broadway leads, the Broadway League locks St. Mark out of commercial voter screenings ahead of April tenth to punish perpetual "
        "Clean-Glass residuals! Nadia Osei and Owen Pritchard are waiting downstairs on the sidewalk, Diane; let both oceans read your suspension notice "
        "before five o'clock, and watch Sunday's box office answer you across Shubert Alley.\""
    )

    script282 = "\n".join([
        "INT. TONY ADMINISTRATION COMMITTEE BOARDROOM - MIDTOWN - AFTERNOON",
        "",
        "1:15 PM EDT / 5:15 PM GMT. Silence holds the mahogany room as Helen Brennan adjusts her spectacles beside two orange auditor folders. Diane Kessler rests one cold hand atop her red briefcase.",
        "",
        "HELEN",
        f"""By committee vote of nine to three, our March thirteenth Provisional Split Notice is VACATED! Corroborated by two independent anonymous stopwatch audits matching stage management's forty-two-second spread, Simone Baptiste, Imogen Adeyemi, Rafael Vega, Hannah Doyle, and Callum Reid are hereby certified equally eligible in Leading performance categories! {sc("N", "rule_or_effect", "trg_broadway_five_lead_tony_eligibility_gate", 100, {"activation_status": "active -> expired", "intensity_level": "vacated_split_notice_five_equal_leads_certified_with_real_ballot_cost"}, "Helen Brennan vacated the March 13 Provisional Split Notice and certified all five leads equally eligible in Leading categories", trigger_id="trg_broadway_five_lead_tony_eligibility_gate")}""",
        "",
        "Imogen grips Callum's sleeve once sharp; Helen lifts one austere hand cutting off celebration cold.",
        "",
        "HELEN",
        "Hold applause and hear the real price: we grant ZERO Special Ensemble Shield and zero ballot insulation. Five Leading names from one twin-bill compete head-to-head on finite Tony ballots with severe vote-splitting risk. You demanded equal standing; you inherit equal gravity.",
        "",
        "Diane Kessler rises instantly without raising her voice, slapping a red-stamped Broadway League Executive Board order flat onto Greg Okafor's pad.",
        "",
        "DIANE",
        f"""Enjoy your historic five-way split, Julian. Effective one-twenty PM, citing St. Mark's unilateral repudiation of Multi-Employer streaming norms, the Broadway League Executive Board SUSPENDS St. Mark from the Shared Commercial Tony Voter-Screening Pool pending an April tenth League Assembly! Eight hundred out-of-town Tony voters will not see one subsidized frame from West Forty-Fourth Street! {sc("W", "group_or_faction", "grp_production_equity", 75, {"alert_level": "five_lead_tony_eligibility_won_but_broadway_league_suspended_voter_screenings_ahead_of_april_10"}, "Broadway League retaliated immediately by suspending St. Mark from the Shared Commercial Voter-Screening Pool")}""",
        "",
        "MARTHA",
        "You just locked eight hundred out-of-town Tony voters out of our house five minutes after Helen ruled?! That is blatant commercial retaliation!",
        "",
        "PRIYA",
        "And Exhibit One for our federal antitrust filing, Diane! Thank you for handing Greg Okafor signed proof of concerted commercial boycott right in front of twelve Tony governors!",
        "",
        "JULIAN",
        f"""Thank you for honoring empirical stopwatches over commercial pressure, Helen, and we accept your exact warning on five-way Lead ballot math with zero complaint. Stamp our Broadway Five-Lead Eligibility Gate fulfilled in full and permanently expired on Equity US minutes, Greg. And read Diane Kessler's retaliatory suspension right into the open Midtown record, Priya: five minutes after an independent committee certifies five equal Broadway leads, the Broadway League locks St. Mark out of commercial voter screenings ahead of April tenth to punish perpetual Clean-Glass residuals! Nadia Osei and Owen Pritchard are waiting downstairs on the sidewalk, Diane; let both oceans read your suspension notice before five o'clock, and watch Sunday's box office answer you across Shubert Alley. {sc("M", "person_or_agent", "pc_julian", 50, {"emotional": "steady_back_row_trust -> incandescent_scarred_triumph"}, "Julian accepted five-lead victory with its real ballot cost and immediately exposed Diane's retaliatory screening suspension to the press")}""",
        "",
        "GREG",
        "Five-Lead Eligibility Gate logged fulfilled and EXPIRED at one-twenty-four PM! Let us take Diane's boycott notice straight downstairs to Nadia Osei.",
    ])

    beat282 = {
        "turn_metadata": {
            "beat_id": 282,
            "scene_title": "The Precedent and the Price",
            "location_id": "loc_midtown_tony_boardroom",
            "in_world_timestamp": "2028-03-24T17:15:00Z",
            "in_world_day_label": "Friday, Mar 24, 2028 - 1:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 15 minutes",
            "calendar_check": "Advances monotonically from Beat 281 (Fri Mar 24, 2028 15:00:00Z) to Fri Mar 24, 2028 17:15:00Z (1:15 PM EDT / 5:15 PM GMT).",
            "why_cut_here": "Cuts on the razor juxtaposition of an unprecedented 9-3 five-lead victory colliding instantly with harsh 5-way ballot reality and Diane Kessler's voter-screening suspension.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "St. Mark wins five equal Leading slots from Helen Brennan's committee while Diane Kessler immediately moves to starve them of 800 Tony voters",
                    "what_if_they_fail": "Winning equal eligibility becomes a hollow victory if 800 out-of-town voters cannot screen the plays and Sunday misses 96.1%",
                    "why_now": "Fri Mar 24 1:15 PM binding ruling triggers immediate Broadway League retaliation",
                },
                "value_charge_flip": "broadway_standing: unprecedented_9_3_precedent -> immediate_league_screening_suspension",
                "active_opposition_and_clock": "800 Tony voters blocked from League screenings + April 10 League Assembly + Sunday 96.1% wager with Alistair Finch",
                "someone_behaves_badly": "Diane Kessler immediately retaliates five minutes after losing the committee vote by suspending St. Mark from the Shared Commercial Voter-Screening Pool.",
            },
            "core_problem": "Institutional victories on Broadway never come free: breaking a 60-year billing hierarchy immediately triggers coordinated commercial retaliation.",
            "pressure_and_dilemma": "Turn Diane's heavy-handed boycott into a Sunday 96.4% box-office roar that breaks Alistair Finch loose before April 10.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work-hour Midtown climax; Grove Street awaits tonight after evening curtain."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Year Two open-book resilience now faces direct League retaliation."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads win unprecedented Broadway equal Leading certification while accepting real 5-way ballot splitting."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Diane's voter-screening boycott sets up an explosive April 10 League-Equity collision and hands Priya concrete Sherman Act evidence."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "April 10 now aligns both Nadia Patel's rehearsal launch and the League's emergency Assembly."},
                {"trigger_id": "trg_broadway_five_lead_tony_eligibility_gate", "status": "expired_explicitly", "targets": ["pc_julian", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "npc_helen_brennan", "npc_diane_kessler"], "interaction_or_collision": "Explicitly expired in Equity US ink upon Helen Brennan's 9-3 ruling vacating the Provisional Split Notice."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "April 10 rehearsal launch stands unaffected by Diane's commercial screening suspension."},
            ],
            "who_knows_what": {
                "npc_helen_brennan": {
                    "knows": ["Her committee voted 9-3 vacating the March 13 Split Notice with zero special ballot shield", "Diane Kessler immediately suspended St. Mark from the League's Shared Commercial Voter-Screening Pool"],
                    "falsely_believes": ["Her own job is now safely insulated from Diane Kessler's labor war"],
                    "hides": ["Cold disapproval watching Diane Kessler turn an independent awards ruling into a commercial boycott five minutes after the gavel"],
                    "must_not_know": ["That Victor Chen is about to buy exclusive Tony Voter Digital Screening rights across 29 League houses in early April"],
                    "nested_tom": ["Helen believes Diane's heavy-handed retaliation just turned St. Mark into Manhattan's biggest ticket by Sunday"],
                },
                "npc_diane_kessler": {
                    "knows": ["St. Mark won 9-3 equal Leading eligibility", "She suspended St. Mark from League voter screenings ahead of April 10", "Nadia Osei and Owen Pritchard are waiting downstairs on the sidewalk"],
                    "falsely_believes": ["Cutting off 800 out-of-town Tony voters will frighten Alistair Finch back into League discipline"],
                    "hides": ["Stinging annoyance at Priya Subramanian immediately flagging concerted antitrust boycott in front of twelve Tony governors"],
                    "must_not_know": ["That Alistair Finch is going to tear her blank Lockout Pledge straight in half on St. Mark's walnut table Sunday"],
                    "nested_tom": ["Diane believes Victor Chen's digital screening monopoly will close any gap St. Mark tries to build"],
                },
            },
            "cause_and_effect": "Beat 281's empirical 42-second audit and five-lead testimony -> Because Helen Brennan vacates the split notice 9-3 without a ballot shield, trg_broadway_five_lead_tony_eligibility_gate retires cleanly while Diane Kessler immediately retaliates by suspending League voter screenings -> Irreversible consequence: transatlantic press explodes onto West 44th Street entering Preview Week Three's Sunday reckoning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helen_brennan",
                    "obvious_cliche_reaction": "Smiles warmly welcoming St. Mark's revolutionary spirit.",
                    "original_chosen_reaction": "Cuts off Imogen's celebration cold to deliver the unforgiving truth about zero ballot shields and 5-way vote splitting.",
                    "new_light_reframe": "Preserves real institutional gravity and realistic Broadway stakes.",
                    "voice_fingerprint_check": "Austere, unsentimental, rule-bound precision belongs uniquely to Helen Brennan.",
                },
                {
                    "character_id": "npc_diane_kessler",
                    "obvious_cliche_reaction": "Storms out shouting threats after losing the vote.",
                    "original_chosen_reaction": "Rises ice-calm and immediately executes a pre-signed League Executive Board screening suspension on exact commercial terms.",
                    "new_light_reframe": "Shows Diane Kessler plays three moves ahead as a truly dangerous Broadway antagonist.",
                    "voice_fingerprint_check": "Glacial, devastating institutional precision belongs solely to Diane Kessler.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Electric surge of pride for all five actors instantaneously tempered by sharp recognition of how real Diane's 800-voter blow is.",
                    "whole_life_pressure": "Half of Alistair's wager is now won; 96.1% by Sunday noon is the second half.",
                    "sensory_perceptions": {
                        "sight": "Red Broadway League stamp glaring against Greg's yellow union pad.",
                        "hearing": "Helen Brennan's crisp 9-3 vote still echoing across oak.",
                        "touch_and_kinesthetics": "Warmth of Daniel's brief hand clapping his shoulder from the rear row.",
                        "smell": "Mahogany and March air from the corridor.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Beat 252 winning 3-0 on the Strand while Lady Justice Ashworth left Thames Broadcast's £90K youth grant permanently cancelled."],
                    "emotions": {"surface_emotion": "incandescent_scarred_triumph", "hidden_underlying_emotion": "sharp_awareness_that_the_hardest_labor_fight_still_lies_ahead_on_april_10"},
                    "needs": ["Put Diane's screening boycott into daylight with Nadia Osei and Owen Pritchard before 5 PM"],
                    "intentions": "Walk downstairs beside Greg and Priya to hand both journalists the exact suspension text.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_priya",
                    "entity_type": "human",
                    "unconscious_effects": "Razor litigator's delight catching Diane Kessler committing textbook concerted boycott on open record.",
                    "whole_life_pressure": "Drafting an urgent UK-US transatlantic antitrust memo with Greg before Sunday evening.",
                    "sensory_perceptions": {
                        "sight": "Twelve Tony governors staring stunned at Diane's red-stamped suspension sheet.",
                        "hearing": "Martha snapping back at Diane across mahogany.",
                        "touch_and_kinesthetics": "Pen uncapped ready to photograph Diane's notice for Equity's docket.",
                        "smell": "Paper and damp wool.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Beat 231 watching Thames Broadcast freeze £90K in school grants out of spite."],
                    "emotions": {"surface_emotion": "electric_litigator_vindication", "hidden_underlying_emotion": "fierce_admiration_for_helen_brennan_refusing_to_bend_empirical_fact"},
                    "needs": ["Preserve every witness name in this room for Equity US's antitrust record"],
                    "intentions": "Brief Nadia Osei and Owen Pritchard verbatim downstairs.",
                    "internal_monologue": "Never interrupt an opponent handing you concerted commercial boycott in front of twelve witnesses. Diane Kessler just lit a bonfire under West Forty-Fourth Street.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_owen",
                    "entity_type": "human",
                    "unconscious_effects": "Thrilled Fleet Street instinct sensing a transatlantic weekend front page waiting right behind Midtown's brass elevators.",
                    "whole_life_pressure": "London Sunday Times early international web edition locks at 6 PM EDT.",
                    "sensory_perceptions": {"sight": "Nadia Osei standing beside him under Midtown awnings checking her phone.", "hearing": "Brass elevator bell chiming on the lobby marble.", "touch_and_kinesthetics": "Thumb poised over his digital recorder button.", "smell": "Wet Manhattan pavement and roasted coffee.", "taste": "Mint."},
                    "triggered_memories": ["Beat 252 standing on the rain-washed Strand steps recording Priya's 3-0 quote."],
                    "emotions": {"surface_emotion": "razor_front_page_anticipation", "hidden_underlying_emotion": "dry_amusement_watching_new_york_repeat_london_mistakes"},
                    "needs": ["Get both the exact 9-3 vote and whatever Diane Kessler pulled upstairs"],
                    "intentions": "File a scorching transatlantic dispatch alongside Nadia Osei before 5 PM.",
                    "internal_monologue": "Nine to three AND a retaliatory boycott? Between Nadia's Times column and my London front page, St. Mark's box office is going to melt by tomorrow morning.",
                    "offscreen_activity": "Waits beside Nadia Osei outside the Midtown elevator lobby ready to record Greg, Priya, and Julian's statement.",
                },
            ],
        },
        "screenplay_beat": {"script": script282},
        "player_handoff": {
            "active_dilemma": "After winning 9-3 five-lead parity and walking straight into Diane Kessler's retaliatory voter-screening suspension, tonight closes Friday's blazing curtain back on Grove Street under Offstage Parity.",
            "prompt": "Step forward nine hours to Friday night, March 24, at 10:15 PM EDT inside Simone's Grove Street walk-up under trg_offstage_parity_vow.",
        },
    }

    # =========================================================================
    # BEAT 283: Sat Mar 25, 2028 - 02:15:00Z (Fri Mar 24, 10:15 PM EDT / Sat 2:15 AM GMT)
    # Simone's Grove Street Walk-Up.
    # EARNED ADULT INTIMACY #2 (50% non-graphic soft-erotic / 50% crisp HBO
    # fade-to-black) under trg_offstage_parity_vow!
    # Post-Midtown quiet: Julian admits the surreal genuine flow of watching
    # five actors win history while his hands stay off the directing wheel;
    # Simone owns her real human nerves over 5-way Lead ballot splitting and
    # Diane Kessler's 800-voter blackout before dropping Midtown outside the
    # deadbolt -> crisp, unhurried HBO fade-to-black cutting straight to Sun
    # Mar 26 morning aftermath!
    # =========================================================================
    p283 = (
        "Nine hours later on Friday night, March 24, at ten-fifteen PM EDT inside Simone's quiet fourth-floor Grove Street walk-up after Friday's "
        "sold-out evening curtain roared straight off Nadia Osei and Owen Pritchard's five o'clock dispatches, I set both powered-off phones cleanly "
        "beside Beat Sixty-Four's brass key in the stoneware dish under one low amber lamp while rain clears across West Village roofs. Stepping toward "
        "the shuttered window where Simone leans easy in a deep slate silk blouse over dark trousers, I drop every trace of Midtown's battleground under "
        "our Offstage Parity Rule and tell her straight what today actually left inside me: "
        "\"Both phones dark beside Beat Sixty-Four's key, zero Broadway League notices past that latch tonight, and ninety-three-point-four already feels "
        "like a year ago. Take the plainest truth I felt sitting in Helen Brennan's back row today before I touch you, Simone: listening to all five of "
        "you win nine to three without me speaking one line for you felt better than any opening-night rave I ever chased. And for the first time since "
        "I handed Claire that steel office key, my head is already humming with something new to write from scratch instead of clutching an old chair. "
        "Now tell me what is actually sitting behind your eyes tonight, and then let Midtown wait until Sunday.\""
    )

    script283 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - NIGHT",
        "",
        "10:15 PM EDT / 2:15 AM GMT (Sat Mar 25). Rain clears to silver stars over West Village brick. One amber lamp warms Beat 64's brass key and two dark phones in the stoneware dish. Simone turns from the window in a soft slate silk blouse.",
        "",
        "JULIAN",
        f"""Both phones dark beside Beat Sixty-Four's key, zero Broadway League notices past that latch tonight, and ninety-three-point-four already feels like a year ago. Take the plainest truth I felt sitting in Helen Brennan's back row today before I touch you, Simone: listening to all five of you win nine to three without me speaking one line for you felt better than any opening-night rave I ever chased. And for the first time since I handed Claire that steel office key, my head is already humming with something new to write from scratch instead of clutching an old chair. Now tell me what is actually sitting behind your eyes tonight, and then let Midtown wait until Sunday. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_simone_apartment", "emotional": "incandescent_scarred_triumph -> open_creative_grove_street_peace"}, "Julian shared his new creative flow and unarmored calm after Midtown under Offstage Parity")}""",
        "",
        "Simone exhales one quiet, wry laugh, crossing warm oak boards to rest both palms gently against his linen shirt over his ribs.",
        "",
        "SIMONE",
        f"""Something new to write from scratch? Look what happens the week you stop gripping an office key, Julian Kaczmarek. And since our rule forbids brave theatre masks inside this door: I am thrilled we won nine to three, AND part of me is genuinely rattled knowing five of us might split Tony ballots down to zero while Diane Kessler slams eight hundred voter screens shut. There. Said it out loud, zero armor. Now stop talking about committees and come here. {sc("M", "person_or_agent", "npc_simone", 25, {"location": "loc_simone_apartment", "emotional": "radiant_unhurried_devotion -> unguarded_post_midtown_closeness"}, "Simone admitted her real nerves over ballot splitting and voter blackouts honestly under Offstage Parity")}""",
        "",
        "Her mouth rises softly to meet his in an unhurried, warm kiss as Julian's hands settle steady along her waist, drawing her close against the quiet lamp glow.",
        "",
        "SIMONE",
        "Stay right here with me, Julian. Let me feel your mouth warm along my neck and your breath quiet against my skin while the whole city sleeps.",
        "",
        "His lips trace slowly along her jaw to the warm pulse below her ear and across her collarbone as her fingertips slide gently into his hair, low breath steadying between them in the amber hush.",
        "",
        "SIMONE",
        "Right there. Zero committees, zero stopwatches, just us until morning wakes up.",
        "",
        "She takes his hand without hurry, leading him softly past the amber reading lamp into the dark bedroom as the wooden door eases silently shut behind them.",
        "",
        "FADE TO BLACK.",
    ])

    beat283 = {
        "turn_metadata": {
            "beat_id": 283,
            "scene_title": "Grove Street After Midtown",
            "location_id": "loc_simone_apartment",
            "in_world_timestamp": "2028-03-25T02:15:00Z",
            "in_world_day_label": "Friday, Mar 24, 2028 - 10:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 0 minutes",
            "calendar_check": "Advances monotonically from Beat 282 (Fri Mar 24, 2028 17:15:00Z) to Sat Mar 25, 2028 02:15:00Z (Fri Mar 24, 10:15 PM EDT / Sat 2:15 AM GMT).",
            "why_cut_here": "Cuts via crisp HBO fade-to-black straight from unarmored mutual candor and quiet adult closeness toward Sunday's decisive box-office reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Simone want raw emotional truth about today's costly victory without turning their apartment into a war room",
                    "what_if_they_fail": "They hide real anxiety behind triumphant slogans and slip out of Offstage Parity",
                    "why_now": "Night after the historic 9-3 Midtown ruling and Diane Kessler's retaliatory screening suspension",
                },
                "value_charge_flip": "post_ruling_tension: wired_adrenaline -> grounded_shared_intimacy",
                "active_opposition_and_clock": "Sunday Week Three box-office close chasing 96.1% + UK BST clock change overnight Sunday + April 10 showdown",
                "someone_behaves_badly": None,
            },
            "core_problem": "Real victory still carries real human nerves; Simone refuses to fake stoic invincibility while Julian discovers genuine creative flow after stepping off the director's chair.",
            "pressure_and_dilemma": "Hold genuine adult parity between two creative equals right in the eye of Broadway's biggest storm.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "firing", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Honored completely: both admit unvarnished inner truths before unhurried intimacy and crisp HBO fade-to-black."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Left cleanly outside Grove Street's deadbolt."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Off-duty personal hours after Friday's curtain."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Nadia Osei and Owen Pritchard's dispatches ignite weekend Broadway ticket demand off-screen."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Letting go of the steel office key sparks Julian's first genuine impulse to create something wholly new."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "suppressed_by_context", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Off-duty hours ahead of April 1's table read and April 10's launch."},
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": ["Julian felt genuine new creative flow after releasing St. Mark's steel office key", "All five leads won 9-3 Leading eligibility while facing real ballot-splitting risk and Diane's screening blackout"],
                    "falsely_believes": ["Sunday's Week Three tally will probably land around 95% rather than actually clearing Finch's 96.1%"],
                    "hides": ["Quiet, thrilled delight hearing Julian say his head is humming with something new to write from scratch"],
                    "must_not_know": ["That St. Mark's box office is already surging past 96.4% off tonight's press wave"],
                    "nested_tom": ["Simone believes Julian is finally creating out of pure aliveness instead of fear of losing control"],
                },
            },
            "cause_and_effect": "Beat 282 delivered a historic yet costly 9-3 ruling -> Because Julian and Simone honor Offstage Parity completely instead of hiding their nerves behind slogans, both step into Sunday's climax rested and wholly aligned -> Irreversible consequence: Julian discovers creative life beyond holding the director's chair.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Insists she is completely fearless and never worries about awards.",
                    "original_chosen_reaction": "Admits straight out loud that 5-way ballot splitting and 800 locked-out voters genuinely rattle her, then lets it go cleanly.",
                    "new_light_reframe": "Keeps Simone deeply human, honest, and adult under real Broadway pressure.",
                    "voice_fingerprint_check": "Self-aware, grounded, luminous candor belongs uniquely to Simone Baptiste.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine creative energy stirring naturally now that his hands are no longer wrapped around someone else's rehearsal clock.",
                    "whole_life_pressure": "Sunday noon mezzanine wrap tests whether St. Mark beat Alistair's 96.1%.",
                    "sensory_perceptions": {
                        "sight": "Amber reading lamp touching slate silk and Beat 64's brass key in the dish.",
                        "hearing": "Soft West Village night wind and Simone's low warm laugh.",
                        "touch_and_kinesthetics": "Warmth of her palms against his linen shirt and smooth skin beneath his lips.",
                        "smell": "Rain-cleared March air and cedar.",
                        "taste": "Warm skin and trace of red wine.",
                    },
                    "triggered_memories": ["Beat 253 standing by Southwark's hearth wishing for ordinary quiet mornings without a siege."],
                    "emotions": {"surface_emotion": "open_creative_grove_street_peace", "hidden_underlying_emotion": "quiet_exhilaration_at_feeling_alive_without_directing_the_room"},
                    "needs": ["Hold Simone close and wake clear-headed for Sunday's reckoning"],
                    "intentions": "Step quietly through the bedroom doorway leaving Midtown outside.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Deep comfort feeling zero pressure to perform toughness inside her own home.",
                    "whole_life_pressure": "Two Saturday shows and Sunday matinee remaining in Preview Week Three.",
                    "sensory_perceptions": {
                        "sight": "Soft amber lamp light across Julian's unguarded face.",
                        "hearing": "Quiet breath mingling beside the shuttered casement.",
                        "touch_and_kinesthetics": "Steady warmth of his hands along her waist and lips at her throat.",
                        "smell": "Clean linen and rain.",
                        "taste": "Warmth.",
                    },
                    "triggered_memories": ["Beat 14 standing by Hell's Kitchen factory glass telling him she liked the man who did not try to win the room."],
                    "emotions": {"surface_emotion": "unguarded_post_midtown_closeness", "hidden_underlying_emotion": "deep_thrill_hearing_julian_want_to_write_again"},
                    "needs": ["Leave Diane Kessler outside the deadbolt until morning"],
                    "intentions": "Draw Julian into the bedroom and close the door softly on Broadway.",
                    "internal_monologue": "Something new to write from scratch. God, he really did step all the way out of the cage, and he brought himself right back to me.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Shocked, breathless exhilaration watching online full-price ticket orders hammer St. Mark's server after Nadia Osei and Owen Pritchard's evening dispatches.",
                    "whole_life_pressure": "Server bandwidth alert flashing on her home tablet at 10:15 PM.",
                    "sensory_perceptions": {"sight": "Green sold-out markers lighting up Saturday matinee, Saturday evening, and Sunday matinee rows in real time.", "hearing": "Box-office manager texting '96%+ LIVE!' from West 44th Street.", "touch_and_kinesthetics": "Cold glass of seltzer trembling lightly in her grip.", "smell": "Fresh tea and Manhattan night air.", "taste": "Lemon seltzer."},
                    "triggered_memories": ["Beat 47 watching advance sales jump $400,000 the morning 'The Lighter Leaves the Room' printed."],
                    "emotions": {"surface_emotion": "stunned_producer_jubilation", "hidden_underlying_emotion": "fierce_glee_imagining_diane_kessler_checking_broadway_grosses_sunday"},
                    "needs": ["Verify every single full-price ticket clean ahead of Sunday 11:30 AM mezzanine check"],
                    "intentions": "Lock Week Three's audited sheet and link London on Sunday morning once UK BST springs forward.",
                    "internal_monologue": "Diane Kessler suspended our voter screenings to strangle us, and New York just bought every full-price seat in the building! Wait till Alistair Finch reads Sunday's decimal.",
                    "offscreen_activity": "Monitors St. Mark's overnight full-price ticket surge pushing Preview Week Three straight past 96.1%.",
                },
            ],
        },
        "screenplay_beat": {"script": script283},
        "player_handoff": {
            "active_dilemma": "Overnight UK clocks spring forward to BST on Sunday, March 26, and St. Mark's Preview Week Three surge hits Martha's audited terminal right as Alistair Finch's Shubert Alley wager comes due.",
            "prompt": "Fade in Sunday morning, March 26, 2028 at 11:30 AM EDT (4:30 PM BST in London!) inside St. Mark's mezzanine lounge for Preview Week Three's audited reckoning.",
        },
    }

    # =========================================================================
    # BEAT 284: Sun Mar 26, 2028 - 15:30:00Z (11:30 AM EDT / 4:30 PM BST!)
    # St. Mark Repertory, Mezzanine Lounge.
    # CALENDAR CHECK: UK BST BEGAN AT 01:00 UTC TODAY (LAST SUNDAY OF MARCH)!
    # London (Tessa, Gareth, Sir Malcolm on monitor) is now 5 hours ahead (BST)!
    # FADE IN past Beat 283. Following Friday's 9-3 victory + Nadia Osei & Owen
    # Pritchard's front-page coverage of Diane Kessler's screening boycott,
    # Martha stamps Preview Week Three at 96.4% paid capacity (zero discounts!),
    # beating Finch's 96.1% wager AND edging Cortlandt Theatre's 96.2%!
    # Then the mezzanine door swings open without a knock: ALISTAIR FINCH walks
    # straight in carrying Diane Kessler's 32-Theatre Lockout Pledge, calmly
    # TEARS THE BLANK SIGNATURE PAGE IN HALF, and drops both halves onto St.
    # Mark's walnut table!
    # =========================================================================
    p284 = (
        "One day and thirteen hours and fifteen minutes later past the fade-to-black on bright Sunday morning, March 26, 2028 at eleven-thirty AM EDT, "
        "four-thirty PM London BST right after Britain's clocks sprang forward overnight, I stand around St. Mark's sunlit walnut mezzanine table beside "
        "Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Martha Rosen, Greg Okafor, and Priya Subramanian facing Tessa Byrne, "
        "Gareth Price, and Sir Malcolm Aldridge live from Royal Court. Barely thirty seconds after Martha stamps Preview Week Three audited at "
        "ninety-six-point-four percent with zero discounts off Friday's nine-to-three press wave, smashing Alistair Finch's ninety-six-point-one wager "
        "and edging Cortlandt Theatre's ninety-six-point-two across the alley, the mezzanine door swings calmly open without a knock and Alistair Finch "
        "walks straight to the walnut table, lifts Diane Kessler's blank thirty-two-theatre Commercial Streaming Lockout Pledge high in daylight, tears "
        "it cleanly down the center crease, and drops both halves beside Martha's sheet. Meeting Finch's unreformed Mayfair gaze squarely without "
        "cheering or trusting him an inch past arithmetic, I answer him flat across the torn cream paper: "
        "\"Ninety-six-point-four percent audited clean with zero flash codes, Sir Malcolm and Tessa, and thank you for the theatrical flair, Alistair. "
        "Nobody in this room mistakes tearing Diane Kessler's Lockout Pledge in half for sudden Mayfair charity: you walked across Shubert Alley today "
        "because nine-to-three plus ninety-six-point-four just proved Broadway buys honest Clean-Glass theatre, and you want Clive Henshaw filming "
        "Hargrave on West Forty-Fifth Street under perpetual Equity US residuals before Diane locks your ceiling. Put Peter Halvorsen, Nadia Patel, and "
        "Clive in Cortlandt's stalls Tuesday at two PM sharp: zero side exemptions, full Equity US Clean-Glass ink, and zero touching Nadia's April "
        "tenth handover.\""
    )

    script284 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - MORNING",
        "",
        "FADE IN.",
        "",
        "11:30 AM EDT / 4:30 PM BST (UK clocks sprang forward overnight). Bright Sunday sun crosses walnut. Martha stamps St. Mark's 96.4% Week Three sheet beside Cortlandt's 96.2% trade line before Julian, all five leads, Daniel, Claire, Greg, and Priya, with Tessa, Gareth, and Sir Malcolm live from London.",
        "",
        "MARTHA",
        f"""Ninety-six-point-four percent audited Week Three capacity with ZERO discounts! Off Friday's nine-to-three ruling and Nadia Osei's boycott story, ordinary New Yorkers packed every row, beating Alistair's ninety-six-point-one wager AND edging Cortlandt's ninety-six-point-two! {sc("W", "group_or_faction", "grp_production_equity", 50, {"resources": "week_three_96_4pct_paid_capacity_beating_finch_96_1pct_wager_and_cortlandt_96_2pct"}, "St. Mark surged to 96.4% paid capacity with zero discounts, beating Finch's 96.1% Shubert Alley wager")}""",
        "",
        "SIR MALCOLM (ON SCREEN)",
        "Four-thirty PM British Summer Time from Sloane Square: Year Two Schedule B sits rock-solid on our side too, Martha. Extraordinary Broadway rebound!",
        "",
        "The mezzanine door swings open without a knock. ALISTAIR FINCH strolls smoothly to the walnut table, lifts Diane Kessler's unsigned 32-Theatre Lockout Pledge in crisp sunlight, tears it cleanly down the middle crease, and drops both halves beside Martha's 96.4% ledger.",
        "",
        "ALISTAIR",
        f"""A Mayfair gentleman honors a wager on the exact decimal, Julian: ninety-six-point-four beats ninety-six-point-one, five equal leads survived Helen Brennan nine to three, and Diane Kessler's heavy-handed boycott just handed you the hottest house on Broadway. Consider her thirty-two-theatre wall officially broken! Now let us talk adult commerce: I am flying Clive Henshaw in to film Hargrave live at the Cortlandt in late April under your Clean-Glass perpetual residual terms. Tuesday two PM in my stalls! {sc("M", "person_or_agent", "npc_alistair", 75, {"location": "loc_st_mark_mezzanine", "emotional": "cool_shark_leverage_command -> razor_transatlantic_gambit_action", "social_relational": "publicly_tore_diane_kessler_32_theatre_lockout_pledge_in_half_to_pursue_broadway_clean_glass_for_hargrave"}, "Alistair Finch tore Diane Kessler's blank Lockout Pledge in half to launch his own Broadway Clean-Glass capture of Hargrave")}""",
        "",
        "HANNAH",
        "Bloody hell, Alistair actually tore Diane's ink in half strictly so he can beat Hudson Stream to West Forty-Fifth Street!",
        "",
        "PRIYA",
        "Hold the champagne, everybody: tearing up Diane Kessler's lockout pledge just guaranteed the Broadway League strikes back ten times harder before April tenth!",
        "",
        "JULIAN",
        f"""Ninety-six-point-four percent audited clean with zero flash codes, Sir Malcolm and Tessa, and thank you for the theatrical flair, Alistair. Nobody in this room mistakes tearing Diane Kessler's Lockout Pledge in half for sudden Mayfair charity: you walked across Shubert Alley today because nine-to-three plus ninety-six-point-four just proved Broadway buys honest Clean-Glass theatre, and you want Clive Henshaw filming Hargrave on West Forty-Fifth Street under perpetual Equity US residuals before Diane locks your ceiling. Put Peter Halvorsen, Nadia Patel, and Clive in Cortlandt's stalls Tuesday at two PM sharp: zero side exemptions, full Equity US Clean-Glass ink, and zero touching Nadia's April tenth handover. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_st_mark_mezzanine", "emotional": "open_creative_grove_street_peace -> sharp_shubert_alley_checkmate_focus"}, "Julian accepted Alistair's Tuesday Cortlandt summit strictly on full Clean-Glass Equity ink and zero interference with Nadia's April 10 handover")}""",
        "",
        "ALISTAIR",
        "Tuesday at two sharp, Julian and Miss Subramanian. Bring Equity US's sharpest pen, Mr. Okafor; Diane Kessler is about to lose her mind.",
    ])

    beat284 = {
        "turn_metadata": {
            "beat_id": 284,
            "scene_title": "Sunday Grosses and the Shubert Crack",
            "location_id": "loc_st_mark_mezzanine",
            "in_world_timestamp": "2028-03-26T15:30:00Z",
            "in_world_day_label": "Sunday, Mar 26, 2028 - 11:30 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 13 hours 15 minutes",
            "calendar_check": "Advances monotonically from Beat 283 (Sat Mar 25, 2028 02:15:00Z) to Sun Mar 26, 2028 15:30:00Z (11:30 AM EDT / 4:30 PM BST; UK BST spring-forward verified at 01:00 UTC on last Sunday of March 2028!).",
            "why_cut_here": "Cuts right as Alistair Finch's torn Lockout Pledge lies across walnut, shattering Diane Kessler's 32-theatre wall and triggering an inevitable League escalation.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Alistair Finch wants to ride Clean-Glass profit math into a West 45th Street Broadway capture of Hargrave with Clive Henshaw",
                    "what_if_they_fail": "Diane Kessler and Victor Chen crush both holdout houses under a League-wide labor freeze",
                    "why_now": "St. Mark just smashed 96.4% beating Finch's 96.1% wager right after winning 9-3 in Midtown",
                },
                "value_charge_flip": "broadway_lockout: 29_of_32_chokehold -> shubert_alley_defection_war",
                "active_opposition_and_clock": "Tuesday 2 PM Cortlandt summit + Diane Kessler's inevitable League Executive Board counter-strike before April 10",
                "someone_behaves_badly": None,
            },
            "core_problem": "Breaking Diane Kessler's 32-theatre wall by partnering with an unreformed commercial shark guarantees a massive federal labor escalation from the Broadway League.",
            "pressure_and_dilemma": "Align commercially with Finch's Cortlandt capture without letting Mayfair poach Nadia Patel's April 10 schedule or dilute Equity US residuals.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work-hour Sunday mezzanine summit; rested, unarmored alignment."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "96.4% Week Three close cements St. Mark far above Clause Four's 90.0% floor alongside Sir Malcolm's spotless Schedule B."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Five equal leads just drove Broadway's highest capacity of the season at 96.4%."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Alistair Finch tears up Diane Kessler's Lockout Pledge publicly to bring Clean-Glass to West 45th Street."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Julian explicitly warns Finch not to touch Nadia Patel's April 10 handover."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "April 10 launch sits squarely in Finch's crosshairs for Tuesday's Cortlandt meeting."},
            ],
            "who_knows_what": {
                "npc_alistair": {
                    "knows": ["St. Mark hit 96.4% beating his 96.1% wager and Cortlandt's 96.2%", "He tore up Diane Kessler's Lockout Pledge in front of both Equity unions", "Julian already warned him not to touch Nadia Patel's April 10 handover"],
                    "falsely_believes": ["He can still charm or pay Nadia Patel into delaying The Open House by three weeks on Tuesday to focus Hargrave's cameras"],
                    "hides": ["Genuine, delighted Mayfair mischief at detonating Diane Kessler's 32-theatre lockout"],
                    "must_not_know": ["That Nadia Patel and Peter Halvorsen will shut down his three-week delay rider flat in front of Clive Henshaw Tuesday"],
                    "nested_tom": ["Alistair believes Diane Kessler will go nuclear once word reaches Broadway League headquarters tonight"],
                },
                "npc_priya": {
                    "knows": ["Alistair Finch broke the 32-theatre lockout publicly to film Hargrave under Clean-Glass", "Clive Henshaw is flying to Manhattan for Tuesday's Cortlandt meeting"],
                    "falsely_believes": ["Diane Kessler's main countermove will be limited to commercial press and landlord calls"],
                    "hides": ["Sharp legal dread predicting the Broadway League's Executive Board will invoke federal Multi-Employer Impasse before April 10"],
                    "must_not_know": ["That Victor Chen is already finalizing an exclusive 29-house Tony Voter Digital Screening deal with the League"],
                    "nested_tom": ["Priya believes Alistair's self-interest is the single sharpest wedge available to crack American commercial orthodoxy"],
                },
            },
            "cause_and_effect": "Beat 282's 9-3 victory and press wave drove St. Mark to 96.4% -> Because St. Mark beat Alistair's 96.1% wager and edged Cortlandt's 96.2%, Alistair tears up Diane Kessler's Lockout Pledge to pursue his own West 45th Street Clean-Glass capture -> Irreversible consequence: Tuesday 2 PM at Cortlandt Theatre aligns West 44th and West 45th Street, triggering an explosive League counter-strike.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Apologizes for doubting St. Mark and asks to join the Co-Op.",
                    "original_chosen_reaction": "Strides in uninvited, tears the blank Lockout Pledge down the crease with immaculate timing, and immediately pitches flying Clive Henshaw in for Hargrave's own Broadway profit stream.",
                    "new_light_reframe": "Turns Finch's entrance into peak HBO prestige drama while preserving 100% of his sharp self-interest.",
                    "voice_fingerprint_check": "Theatrical, calculating Mayfair grandee swagger belongs solely to Alistair Finch.",
                },
                {
                    "character_id": "npc_priya",
                    "obvious_cliche_reaction": "Celebrates that the war with Diane Kessler is over.",
                    "original_chosen_reaction": "Instantly cuts across the room warning that tearing up Diane's paper guarantees a ten-times-harder League retaliation.",
                    "new_light_reframe": "Keeps institutional realism razor-sharp entering the final four beats of Act II.",
                    "voice_fingerprint_check": "Unsentimental courtroom foresight belongs unmistakably to Priya Subramanian.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp strategic clarity refusing to let Finch's dazzling gesture blind him to Mayfair's hidden rider.",
                    "whole_life_pressure": "April 10 is now fifteen days away on both fronts.",
                    "sensory_perceptions": {
                        "sight": "Two clean cream halves of Diane Kessler's Lockout Pledge resting beside Martha's 96.4% ledger.",
                        "hearing": "Sir Malcolm noting 4:30 PM British Summer Time crisp across the Atlantic monitor.",
                        "touch_and_kinesthetics": "Sunlight warming his wool sleeve by the walnut edge.",
                        "smell": "Fresh coffee and cool spring draft off the stairs.",
                        "taste": "Black espresso.",
                    },
                    "triggered_memories": ["Beat 227 watching Alistair Finch tear up Thames Broadcast's £160K memo into a Covent Garden brass ashtray."],
                    "emotions": {"surface_emotion": "sharp_shubert_alley_checkmate_focus", "hidden_underlying_emotion": "watchful_readiness_for_diane_kessler_counterstrike"},
                    "needs": ["Hold Finch to airtight Equity US Clean-Glass ink Tuesday without letting him touch Nadia's April 10 handover"],
                    "intentions": "Prepare Equity US's Clean-Glass Broadway Rider with Greg and Priya ahead of Tuesday 2 PM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Wild, dry disbelief watching 89.6% turn into 96.4% in ten days without a single discount code.",
                    "whole_life_pressure": "Spring cash reserves now show their healthiest margin since opening year.",
                    "sensory_perceptions": {
                        "sight": "96.4% glowing green right beside Cortlandt's 96.2%.",
                        "hearing": "Alistair's cream paper ripping sharp down the crease.",
                        "touch_and_kinesthetics": "Fountain pen tapping lightly against her leather folio.",
                        "smell": "Paper and hot tea.",
                        "taste": "Lemon tea.",
                    },
                    "triggered_memories": ["Beat 275 begging Julian ten days ago to call Finch or Victor Chen."],
                    "emotions": {"surface_emotion": "exhilarated_producer_vindication", "hidden_underlying_emotion": "wary_respect_for_priya_warning_about_diane_retaliation"},
                    "needs": ["Protect St. Mark's 96.4% surge while preparing for whatever Diane Kessler throws next"],
                    "intentions": "Attend Tuesday's Cortlandt meeting and keep St. Mark's open books spotless.",
                    "internal_monologue": "Ninety-six-point-four without a single discount, and Alistair Finch just ripped Diane Kessler's pledge in half on my table. God help us all when Diane hears about this before dinner.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_clive",
                    "entity_type": "human",
                    "unconscious_effects": "Dry, amused eagerness packing Ewan MacAllister's machined brass pins into his carry-on for New York.",
                    "whole_life_pressure": "Boarding Monday morning Heathrow-to-JFK flight with his fixed 35mm lens case.",
                    "sensory_perceptions": {"sight": "Two gleaming machined brass focus-lock pins resting inside foam padding beside his 15.8 dB wool baffle schematics.", "hearing": "Alistair Finch's assistant confirming Tuesday 2 PM at Cortlandt Theatre.", "touch_and_kinesthetics": "Cool machined brass nestled cleanly in his palm.", "smell": "Camera oil and London rain.", "taste": "Builder's tea."},
                    "triggered_memories": ["Beat 250 watching 450 cinemas hold ten unbroken seconds inside one unmoving wide lens."],
                    "emotions": {"surface_emotion": "crisp_craftsman_anticipation", "hidden_underlying_emotion": "quiet_pride_bringing_ewan_brass_pins_to_broadway"},
                    "needs": ["Verify Cortlandt Theatre's acoustic floor sits cleanly below 16 dB before signing onto Finch's capture"],
                    "intentions": "Land at JFK Monday and stand beside Priya, Greg, and Ewan's hardware Tuesday at 2 PM.",
                    "internal_monologue": "Ewan's Scottish brass pins heading straight onto West Forty-Fifth Street under Alistair Finch's own roof. Wait till Ewan hears this over a pint in Glasgow.",
                    "offscreen_activity": "Packs his fixed 35mm wide lens and Ewan's spare brass focus-lock pins in London ahead of Monday's flight to Manhattan.",
                },
            ],
        },
        "screenplay_beat": {"script": script284},
        "player_handoff": {
            "active_dilemma": "Tuesday at 2:00 PM EDT inside Alistair Finch's plush Cortlandt Theatre on West 45th Street, Clive Henshaw arrives from London as Finch tries to negotiate his Broadway Clean-Glass capture with one classic Mayfair string attached.",
            "prompt": "Step forward to Tuesday afternoon, March 28, at 2:00 PM EDT inside Cortlandt Theatre's crimson stalls to hold Alistair Finch to full Clean-Glass ink without letting him poach Nadia Patel's April 10 calendar.",
        },
    }

    return [(p281, beat281), (p282, beat282), (p283, beat283), (p284, beat284)]


def build_chunk_20_part_d() -> list[tuple[str, dict[str, Any]]]:
    """Beats 285-288: Mayfair Breaks the Lock, Table Read Without a Founder, The League's Counter-Strike, Season 5 Act II Cliffhanger: Forty-Eight Hours to April Tenth."""

    # =========================================================================
    # BEAT 285: Tue Mar 28, 2028 - 18:00:00Z (2:00 PM EDT / 7:00 PM BST)
    # Cortlandt Theatre, West 45th Street, Stalls.
    # Alistair Finch's velvet Broadway house! Clive Henshaw arrives from London
    # carrying Ewan's machined brass focus-lock pins. Finch signs full Equity US
    # Clean-Glass perpetual residuals for Hargrave strictly on profit math, YET
    # slips in one classic Mayfair rider: asking Nadia Patel to delay launching
    # The Open House by 3 weeks to oversee Hargrave's camera focus! Nadia &
    # Halvorsen shut Finch down cold; Julian refuses to bargain Nadia's calendar.
    # Finch laughs dryly and signs anyway!
    # =========================================================================
    p285 = (
        "Two days and two hours and thirty minutes later on Tuesday afternoon, March 28, at two o'clock EDT inside the crimson velvet stalls of "
        "Alistair Finch's Cortlandt Theatre on West Forty-Fifth Street, I sit calmly beside Greg Okafor, Priya Subramanian, and newly landed broadcast "
        "director Clive Henshaw holding Ewan MacAllister's machined brass pins opposite Alistair Finch, Peter Halvorsen, and Nadia Patel. Watching "
        "Alistair scan Greg's full Equity US Clean-Glass perpetual residual rider cleanly and nod strictly on European profit arithmetic before sliding "
        "one classic Mayfair hook across the velvet armrest, offering to sign today IF Nadia Patel delays launching The Open House by three weeks until "
        "May first to supervise Hargrave's camera focus, I listen as Nadia shuts Finch down flat on her own authority and Halvorsen backs her without "
        "blinking. Refusing to trade one hour of Nadia's April tenth launch for Mayfair's signature, I answer Alistair straight across the stalls: "
        "\"You heard Nadia Patel and Peter Halvorsen, Alistair: April tenth stands in ink, and nobody in this building gets to bargain away another "
        "director's launch calendar as a closing sweetener. Clive Henshaw brought Ewan MacAllister's brass focus-lock pins straight across the Atlantic "
        "to hold one unmoving wide lens clean under sixteen decibels, and Peter already ran October twenty-eighth beside him without blinking. Sign "
        "Greg Okafor's full Equity US Clean-Glass rider right here strictly because West Forty-Fifth Street wants real perpetual cinema cash before "
        "Diane Kessler answers your torn pledge, or walk away and let Hudson Stream price your ceiling.\""
    )

    script285 = "\n".join([
        "INT. CORTLANDT THEATRE, WEST 45TH STREET - STALLS - AFTERNOON",
        "",
        "2:00 PM EDT / 7:00 PM BST. Crimson velvet and gilt brass frame Hargrave's proscenium. Clive Henshaw sets Ewan's two gleaming brass focus pins atop Greg Okafor's Equity US Clean-Glass contract before Alistair Finch, Peter Halvorsen, Nadia Patel, Priya, and Julian.",
        "",
        "CLIVE",
        f"""Cortlandt's rear balcony clocked fifteen-point-six decibels on my meter this morning, Alistair, and Ewan's Scottish brass pins lock my single wide thirty-five-millimeter frame dead still! Exact London Clean-Glass hardware, zero close-ups! {sc("M", "person_or_agent", "npc_clive", 25, {"location": "loc_cortlandt_stalls", "emotional": "humble_solidarity_with_daniel -> crisp_broadway_craft_focus"}, "Clive verified Cortlandt Theatre at 15.6 dB with Ewan's brass lock pins")}""",
        "",
        "ALISTAIR",
        f"""Splendid, Clive, and Miss Subramanian's Equity US perpetual residual pool matches our lucrative October twenty-eighth European math cleanly. One modest practical condition before I sign, however: Miss Patel delays launching The Open House three weeks until May first so she oversees Hargrave's late-April camera focus. Fair commercial courtesy, surely? {sc("M", "person_or_agent", "npc_alistair", 25, {"location": "loc_cortlandt_stalls", "emotional": "razor_transatlantic_gambit_action -> slick_mayfair_rider_probe"}, "Alistair tried to attach a three-week delay on Nadia Patel's April 10 handover as his closing rider")}""",
        "",
        "NADIA PATEL",
        f"""Not one day past April tenth, Mr. Finch! My Hargrave Associate contract closes clean on April tenth, Devon Brooks and six St. Mark artists ratified our calendar six to zero, and Peter and Clive can focus brass pins without borrowing my spring! {sc("M", "person_or_agent", "npc_nadia_patel", 25, {"location": "loc_cortlandt_stalls", "emotional": "triumphant_battle_tested_command -> unshakeable_peer_director_steel"}, "Nadia rejected Alistair's three-week delay rider outright in Cortlandt's stalls")}""",
        "",
        "HALVORSEN",
        "She is dead right, Alistair. Stop trying to clip her wings on the way out the door; Clive and I can handle two brass pins without stealing Nadia's opening week.",
        "",
        "JULIAN",
        f"""You heard Nadia Patel and Peter Halvorsen, Alistair: April tenth stands in ink, and nobody in this building gets to bargain away another director's launch calendar as a closing sweetener. Clive Henshaw brought Ewan MacAllister's brass focus-lock pins straight across the Atlantic to hold one unmoving wide lens clean under sixteen decibels, and Peter already ran October twenty-eighth beside him without blinking. Sign Greg Okafor's full Equity US Clean-Glass rider right here strictly because West Forty-Fifth Street wants real perpetual cinema cash before Diane Kessler answers your torn pledge, or walk away and let Hudson Stream price your ceiling. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_cortlandt_stalls", "emotional": "sharp_shubert_alley_checkmate_focus -> steady_no_concession_clarity"}, "Julian refused to trade Nadia's April 10 launch and held Alistair strictly to Clean-Glass profit math")}""",
        "",
        "Alistair studies Nadia's cool chin for two amused beats, then uncorks his gold pen and signs Greg's Equity US Clean-Glass rider with one crisp stroke.",
        "",
        "ALISTAIR",
        f"""Really, Miss Patel, you are positively terrifying at twenty-six. Signed, Mr. Okafor: full Equity US Clean-Glass perpetual residuals on West Forty-Fifth Street! Now brace yourselves, everybody; Diane Kessler just called an emergency Broadway League board vote at five o'clock! {sc("W", "group_or_faction", "grp_production_equity", 50, {"external_stance": "dual_broadway_clean_glass_front_st_mark_44th_and_cortlandt_45th_signed_in_equity_us_ink"}, "Alistair Finch signed Equity US Clean-Glass perpetual residuals for Hargrave on West 45th Street, creating a two-house Broadway front")}""",
    ])

    beat285 = {
        "turn_metadata": {
            "beat_id": 285,
            "scene_title": "Mayfair Breaks the Lock",
            "location_id": "loc_cortlandt_stalls",
            "in_world_timestamp": "2028-03-28T18:00:00Z",
            "in_world_day_label": "Tuesday, Mar 28, 2028 - 2:00 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 2 hours 30 minutes",
            "calendar_check": "Advances monotonically from Beat 284 (Sun Mar 26, 2028 15:30:00Z) to Tue Mar 28, 2028 18:00:00Z (2:00 PM EDT / 7:00 PM BST).",
            "why_cut_here": "Cuts right as Alistair signs Equity US Clean-Glass for West 45th Street without touching Nadia's April 10 calendar, triggering Diane Kessler's 5 PM emergency Broadway League board vote.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Alistair Finch wants Clean-Glass Broadway profits AND three extra weeks of Nadia Patel's focus; Nadia and Julian hold April 10 unyielding",
                    "what_if_they_fail": "Delaying April 10 weakens The Open House's newly ratified co-directing compact before rehearsal day one",
                    "why_now": "Clive Henshaw verified 15.6 dB at Cortlandt while Diane Kessler convenes an emergency 5 PM League board vote",
                },
                "value_charge_flip": "shubert_alley_front: solo_st_mark_holdout -> two_house_broadway_clean_glass_coalition",
                "active_opposition_and_clock": "Diane Kessler's 5 PM emergency Broadway League Executive Board vote + April 10 dual countdown",
                "someone_behaves_badly": "Alistair Finch slips in a possessive three-week delay rider trying to hold Nadia Patel back from The Open House as his closing price.",
            },
            "core_problem": "Even when Alistair Finch aligns commercially with St. Mark, his Mayfair instinct still reaches for proprietary control over Nadia Patel's calendar.",
            "pressure_and_dilemma": "Secure West 45th Street's Clean-Glass signature to break Diane's lockout without sacrificing Nadia Patel's clean April 10 handover.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work-hour West 45th Street negotiation."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Open-ledger union residuals expand across Shubert Alley onto a commercial West 45th Street house."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "St. Mark's five leads gain 14 Cortlandt Equity allies across the alley."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Alistair signs Equity US Clean-Glass ink for Hargrave on West 45th Street, provoking Diane's 5 PM League board vote."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Nadia Patel defends her own April 10 handover face to face without needing Julian to fight for her."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "firing", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "April 10 launch survives Finch's three-week delay probe wholly unscathed."},
            ],
            "who_knows_what": {
                "npc_nadia_patel": {
                    "knows": ["Alistair signed full Equity US Clean-Glass ink for Hargrave while conceding her April 10 exit", "Clive Henshaw verified 15.6 dB at Cortlandt", "Diane Kessler called a 5 PM League board vote"],
                    "falsely_believes": ["Her remaining twelve days at Cortlandt will run smoothly now that Alistair signed"],
                    "hides": ["Fierce satisfaction shutting down Finch's three-week delay rider right in front of Peter Halvorsen"],
                    "must_not_know": ["That Devon and she will hit a live page 58 latch deadlock during Saturday's April 1 table read"],
                    "nested_tom": ["Nadia believes Alistair genuinely respected her more for refusing to budge off April 10"],
                },
                "npc_alistair": {
                    "knows": ["Cortlandt is now legally bound to Equity US Clean-Glass perpetual residuals and Clive's 15.6 dB brass-pinned wide lens", "Nadia Patel leaves cleanly April 10", "Diane Kessler called an emergency 5 PM League Executive Board vote"],
                    "falsely_believes": ["Diane Kessler lacks a federal mechanism to freeze his standalone Cortlandt capture before late April"],
                    "hides": ["Genuine sporting delight watching Nadia Patel stand up to him without blinking"],
                    "must_not_know": ["That Diane Kessler is about to file a federal FMCS Multi-Employer Impasse petition freezing BOTH houses ahead of April 10"],
                    "nested_tom": ["Alistair believes his Broadway League peers will scream loudly tonight and then quietly copy his math by autumn"],
                },
            },
            "cause_and_effect": "Beat 284's torn Lockout Pledge brought Clive Henshaw to West 45th Street -> Because Nadia Patel and Julian shut down Alistair's three-week delay rider and Finch signs Equity US Clean-Glass ink anyway, two major Broadway houses stand united against Diane's 29-house wall -> Irreversible consequence: Diane Kessler triggers an emergency 5 PM Broadway League board vote setting up a federal labor counter-strike.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Signs enthusiastically with zero conditions as Julian's new ally.",
                    "original_chosen_reaction": "Casually tries to pocket three extra weeks of Nadia Patel's calendar right before signing, then laughs warmly when she refuses.",
                    "new_light_reframe": "Preserves Finch's unvarnished shark instincts while highlighting Nadia Patel's full artistic adulthood.",
                    "voice_fingerprint_check": "Velvet Mayfair opportunism paired with dry sporting grace belongs solely to Alistair Finch.",
                },
                {
                    "character_id": "npc_halvorsen",
                    "obvious_cliche_reaction": "Stays silent while his producer negotiates.",
                    "original_chosen_reaction": "Tells Alistair bluntly to stop clipping Nadia's wings on the way out the door.",
                    "new_light_reframe": "Pays off Halvorsen's Season 3-5 mentorship arc cleanly.",
                    "voice_fingerprint_check": "Dry veteran candor belongs uniquely to Peter Halvorsen.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet pride seeing Nadia Patel cut Alistair off cold without glancing once toward him for permission.",
                    "whole_life_pressure": "Saturday April 1 brings the first full 65-page Act One table read of The Open House downstairs while Julian stays upstairs.",
                    "sensory_perceptions": {
                        "sight": "Two gleaming Scottish brass pins resting over Greg Okafor's crisp white Equity US contract in crimson velvet stalls.",
                        "hearing": "Alistair's gold pen scratching smoothly across the signature line.",
                        "touch_and_kinesthetics": "Plush crimson velvet cool beneath his fingertips.",
                        "smell": "Old Broadway gilt polish and wool coats.",
                        "taste": "Plain mineral water.",
                    },
                    "triggered_memories": ["Beat 219 facing Alistair in Duke of York's velvet stalls five months ago."],
                    "emotions": {"surface_emotion": "steady_no_concession_clarity", "hidden_underlying_emotion": "braced_alertness_for_what_diane_kessler_votes_at_five_pm"},
                    "needs": ["Prepare Equity US's antitrust and labor defense with Greg and Priya ahead of Diane's emergency board vote"],
                    "intentions": "Walk back across Shubert Alley with Greg, Priya, and Clive to brief Martha and Daniel.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clive",
                    "entity_type": "human",
                    "unconscious_effects": "Grinning craftsman pride bringing Scottish Sitka spruce and brass pins onto commercial West 45th Street.",
                    "whole_life_pressure": "Needs to confirm transatlantic freight clearance for his second baffled 35mm camera housing by Friday.",
                    "sensory_perceptions": {
                        "sight": "Alistair signing Clean-Glass ink right beside Ewan's twin brass pins.",
                        "hearing": "Peter Halvorsen ribbing Alistair cleanly.",
                        "touch_and_kinesthetics": "Cool brass pins slipping safely back into his padded case.",
                        "smell": "Velvet dust and lens oil.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 249 watching 450 cinema uplinks lock green at 15.8 dB."],
                    "emotions": {"surface_emotion": "crisp_broadway_craft_focus", "hidden_underlying_emotion": "deep_satisfaction_that_wide_honest_glass_crossed_the_atlantic"},
                    "needs": ["Keep acoustic standards identical across both St. Mark and Cortlandt"],
                    "intentions": "Check St. Mark's balcony meter with Claire this afternoon.",
                    "internal_monologue": "Fifteen-point-six on West Forty-Fifth Street, brass pins locked, and Alistair Finch actually signed Equity US ink. Ewan MacAllister is never buying his own pint again.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_diane_kessler",
                    "entity_type": "human",
                    "unconscious_effects": "Glacial fury receiving confirmation at 2:35 PM that Alistair Finch signed Equity US Clean-Glass ink on West 45th Street.",
                    "whole_life_pressure": "Emergency 5:00 PM Broadway League Executive Board quorum already dialing in from 29 houses.",
                    "sensory_perceptions": {"sight": "Draft FMCS Multi-Employer Bargaining Impasse petition beside Victor Chen's exclusive 29-house digital voter screening contract.", "hearing": "Victor Chen confirming Hudson Stream's board approved the screening buyout.", "touch_and_kinesthetics": "Crisp legal tabs snapping flat under her palm.", "smell": "Espresso and fresh laser ink.", "taste": "Bitter coffee."},
                    "triggered_memories": ["Twenty years keeping Broadway commercial capitalization unified across multi-employer bargaining cycles."],
                    "emotions": {"surface_emotion": "ice_cold_institutional_escalation", "hidden_underlying_emotion": "iron_resolve_to_freeze_both_holdout_houses_by_april_10"},
                    "needs": ["Secure unanimous 29-house Executive Board authorization at 5 PM for a federal FMCS freeze petition"],
                    "intentions": "Serve the FMCS Multi-Employer Impasse notice and unveil Victor Chen's 29-house voter-screen monopoly inside St. Mark's mezzanine next Tuesday.",
                    "internal_monologue": "Fine, Alistair. Break ranks in broad daylight and pull both theatres straight into a federal FMCS Multi-Employer standstill on April tenth.",
                    "offscreen_activity": "Finalizes the FMCS Multi-Employer Impasse petition and Victor Chen's 29-house Tony Voter Digital Screening agreement ahead of her 5 PM League board vote.",
                },
            ],
        },
        "screenplay_beat": {"script": script285},
        "player_handoff": {
            "active_dilemma": "Four days later on Saturday, April 1, Devon Brooks and Nadia Patel run the first full 65-page Act One read of The Open House downstairs completely without Julian while Equity braces for the Broadway League's counter-strike.",
            "prompt": "Step forward to Saturday morning, April 1, 2028 at 11:30 AM EDT in St. Mark's mezzanine lounge working on Equity's labor brief while Devon and Nadia run The Open House downstairs.",
        },
    }

    # =========================================================================
    # BEAT 286: Sat Apr 1, 2028 - 15:30:00Z (11:30 AM EDT / 4:30 PM BST)
    # St. Mark Repertory, Mezzanine Lounge.
    # Julian stays completely OFF the rehearsal floor downstairs (honoring his
    # surrendered steel key & trg_shared_floor_co_directing_compact 100%!) while
    # working upstairs with Greg Okafor & Priya Subramanian on Equity US's labor
    # brief, with Naomi Delgado checking in briefly from Chicago on speaker!
    # At 12:30 PM lunch break, Devon, Nadia, Daniel, Claire, and all five leads
    # walk upstairs buzzing: they hit a REAL deadlock on page 58 (Callum's exit
    # door slam vs. silent close), invoked Clause Four (5-min two-take actor rule)
    # with ZERO glance upstairs, and discovered a THIRD choice - a half-open latch!
    # Pure unforced Season 5 joy - cut sharp by Greg Okafor's vibrating phone:
    # Diane Kessler & Victor Chen just pulled the League's nuclear FMCS lever!
    # =========================================================================
    p286 = (
        "Three days and twenty-one hours and thirty minutes later on Saturday morning, April 1, at eleven-thirty AM EDT upstairs in St. Mark's "
        "mezzanine lounge, staying wholly off the mainstage floor below while Devon Brooks and Nadia Patel run the complete sixty-five-page Act One "
        "read of The Open House under their ratified Shared-Floor Co-Directing Compact, I review Equity US's federal labor brief beside Greg Okafor and "
        "Priya Subramanian as Naomi Delgado cheers six-to-zero briefly over speaker before her Chicago matinee. When the stairwell doors burst open at "
        "twelve-thirty lunch break and Devon, Nadia, Daniel, Claire, Simone, Imogen, Rafael, Hannah, and Callum troop upstairs electric with news that "
        "they hit a real live deadlock on page fifty-eight between a slammed exit and a silent close, executed their five-minute two-take actor rule "
        "without glancing once toward the stairs, and uncovered a haunting half-open latch neither director had pictured alone, I feel genuine, "
        "unforced pride right as Greg Okafor's phone buzzes sharp with an urgent Broadway League filing demanding a Tuesday three PM mezzanine summit. "
        "Saluting the room's sovereign craft first before meeting Greg's grim look, I answer both generations cleanly: "
        "\"A half-open latch on page fifty-eight solved in five minutes without one glance upstairs, Daniel, Devon, and Nadia: that right there is the "
        "sound of a theatre that outlived its founder completely. Give Chicago my love before curtain, Naomi, and keep that steel office key hanging "
        "proud on PATEL slash BROOKS, Claire. Now read the red fax that just hit Greg's screen without blinking, Priya: Diane Kessler did not sit quiet "
        "after Alistair signed Clean-Glass ink Tuesday. Put Diane Kessler, Victor Chen, Alistair, Martha, and London on speaker right around this walnut "
        "table Tuesday at three PM sharp so we see the League's whole weapon in daylight.\""
    )

    script286 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - MIDDAY",
        "",
        "11:30 AM EDT / 4:30 PM BST / 10:30 AM CDT. Upstairs over walnut, Julian, Greg Okafor, and Priya review Equity US briefs as Naomi Delgado laughs warm on Chicago speaker before her matinee. Minutes past noon, the stairwell doors swing wide: Nadia Patel, Devon Brooks, Daniel, Claire, and all five leads climb upstairs buzzing.",
        "",
        "NAOMI (V.O.)",
        "Six to zero unanimous AND Julian actually sitting upstairs doing paperwork while two brand-new directors run Beat One's spike tape?! Lakeview salutes you, everybody; my half-hour call just flashed!",
        "",
        "The Chicago line clicks off. Daniel grins wide, waving a fresh pencil note on page 58 beside Claire's open minutes.",
        "",
        "DANIEL",
        "Wait till you hear what happened downstairs at twelve-oh-eight, Julian! Devon wanted Callum slamming the back door on page fifty-eight; Nadia wanted dead silence! Neither blinked, nobody even looked toward the stairs!",
        "",
        "DEVON",
        f"""Clause Four fired live! Five minutes, zero founder rescue: we ran BOTH takes back-to-back and let all five leads call it! {sc("M", "person_or_agent", "npc_devon_brooks", 25, {"emotional": "forged_respectful_co_directing_grit -> electric_ensemble_discovery"}, "Devon and Nadia executed Clause Four's two-take actor deadlock rule live without appealing to Julian")}""",
        "",
        "NADIA PATEL",
        f"""And between my silence and Devon's slam, Imogen and Callum found a THIRD thing neither of us planned: leaving the door latch half-clicked so a cold draft swings it open two inches after Callum walks out! Chills straight up the aisle! {sc("M", "person_or_agent", "npc_nadia_patel", 25, {"emotional": "unshakeable_peer_director_steel -> luminous_collaborative_flow"}, "Shared-Floor Co-Directing produced an emergent breakthrough on page 58 wholly independent of Julian")}""",
        "",
        "Greg Okafor's phone chimes sharply twice. His warm smile drops instantly into grave union alertness as he turns the glowing PDF toward Priya and Julian.",
        "",
        "GREG",
        f"""Hold the lunch break one second, everybody. Diane Kessler's emergency League board just struck back HARD: formal Federal Mediation and Conciliation Service petition docketed for MONDAY APRIL TENTH at ten AM seeking a federal standstill freezing BOTH St. Mark AND Cortlandt Clean-Glass captures! Plus Diane and Victor Chen requested a formal Tuesday three PM mezzanine notice right here! {sc("W", "group_or_faction", "grp_production_equity", 50, {"alert_level": "fmcs_april_10_federal_standstill_petition_filed_by_29_house_broadway_league"}, "Diane Kessler's 29-house Broadway League filed an FMCS Multi-Employer Impasse petition targeting April 10")}""",
        "",
        "JULIAN",
        f"""A half-open latch on page fifty-eight solved in five minutes without one glance upstairs, Daniel, Devon, and Nadia: that right there is the sound of a theatre that outlived its founder completely. Give Chicago my love before curtain, Naomi, and keep that steel office key hanging proud on PATEL slash BROOKS, Claire. Now read the red fax that just hit Greg's screen without blinking, Priya: Diane Kessler did not sit quiet after Alistair signed Clean-Glass ink Tuesday. Put Diane Kessler, Victor Chen, Alistair, Martha, and London on speaker right around this walnut table Tuesday at three PM sharp so we see the League's whole weapon in daylight. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_st_mark_mezzanine", "emotional": "steady_no_concession_clarity -> unforced_joy_meeting_federal_reckoning"}, "Julian celebrated the founder-free page 58 breakthrough cleanly and summoned Tuesday's daylight confrontation over the FMCS petition")}""",
        "",
        "PRIYA",
        "An April tenth Federal Mediation ambush landing on the exact morning Nadia Patel opens The Open House? Diane Kessler reads calendars very carefully indeed.",
    ])

    beat286 = {
        "turn_metadata": {
            "beat_id": 286,
            "scene_title": "Table Read Without a Founder",
            "location_id": "loc_st_mark_mezzanine",
            "in_world_timestamp": "2028-04-01T15:30:00Z",
            "in_world_day_label": "Saturday, Apr 1, 2028 - 11:30 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "3 days 21 hours 30 minutes",
            "calendar_check": "Advances monotonically from Beat 285 (Tue Mar 28, 2028 18:00:00Z) to Sat Apr 1, 2028 15:30:00Z (11:30 AM EDT / 4:30 PM BST / 10:30 AM CDT).",
            "why_cut_here": "Cuts right as pure unforced joy over the founder-free page 58 breakthrough collides violently with Diane Kessler's April 10 FMCS federal standstill petition.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Devon, Nadia, and the cast prove Shared-Floor Co-Directing works live without Julian, right as Diane Kessler files an April 10 federal freeze against St. Mark and Cortlandt",
                    "what_if_they_fail": "An FMCS federal standstill freezes both Broadway Clean-Glass captures indefinitely until autumn",
                    "why_now": "Nine days before April 10's dual collision of FMCS mediation and The Open House's launch",
                },
                "value_charge_flip": "company_horizon: radiant_founder_free_craft -> federal_labor_ambush",
                "active_opposition_and_clock": "Tue Apr 4 3 PM League notice + Mon Apr 10 10 AM FMCS Federal Mediation Hearing",
                "someone_behaves_badly": None,
            },
            "core_problem": "Just as Julian's succession proves completely self-sustaining on page 58, the 29-house Broadway League escalates the Clean-Glass war to federal mediation.",
            "pressure_and_dilemma": "Protect Nadia and Devon's April 10 creative launch from getting swallowed by Diane Kessler's April 10 federal labor ambush.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work-hour mezzanine check; Simone beams upstairs after the page 58 breakthrough."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Open-ledger union precedent faces its sternest US federal test yet."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads adjudicated Clause Four live downstairs and discovered the half-open latch themselves."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "29-house Broadway League invokes FMCS Multi-Employer Impasse targeting April 10."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Complete proof of founder independence: Julian stayed upstairs while the room solved a live deadlock cleanly."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "firing", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Clause Four's 5-minute two-take actor rule passed its first live rehearsal test brilliantly."},
            ],
            "who_knows_what": {
                "npc_naomi": {
                    "knows": ["Nadia Patel and Devon Brooks won 6-0 unanimous ratification and Julian is staying strictly upstairs off the floor"],
                    "falsely_believes": ["Broadway's spring fight is winding down calmly now that St. Mark won Helen Brennan's vote"],
                    "hides": ["Fierce Chicago delight knowing St. Mark grew all the way up"],
                    "must_not_know": ["That Diane Kessler just filed an April 10 FMCS federal standstill AND Victor Chen bought 29-house Tony voter digital screening rights"],
                    "nested_tom": ["Naomi believes Julian finally sounds completely free on the phone"],
                },
                "npc_greg": {
                    "knows": ["The 29-house Broadway League filed an FMCS Multi-Employer Impasse petition docketed for Mon Apr 10 at 10 AM", "Diane Kessler and Victor Chen requested a Tue Apr 4 3 PM mezzanine session"],
                    "falsely_believes": ["Tuesday's mezzanine session will strictly concern FMCS mediation procedure"],
                    "hides": ["Tight union concern over Victor Chen coming upstairs beside Diane Kessler Tuesday"],
                    "must_not_know": ["That Victor Chen just purchased exclusive North American Tony Voter Digital Screening distribution rights across all 29 League theatres"],
                    "nested_tom": ["Greg believes Priya Subramanian and Alistair Finch's joint presence Tuesday will be critical"],
                },
            },
            "cause_and_effect": "Beat 285's two-house Clean-Glass alliance provoked Diane's 5 PM board vote -> Because Devon and Nadia prove their founder-free compact downstairs on page 58 right as the 29-house League serves an April 10 FMCS standstill petition, Tuesday 3 PM becomes the decisive Act II confrontation -> Irreversible consequence: April 10 locks both creative rebirth and federal labor war onto the exact same morning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nadia_patel",
                    "obvious_cliche_reaction": "Gives a speech thanking Julian for his inspiring example.",
                    "original_chosen_reaction": "Enthuses purely over the physical craft discovery of Imogen and Callum's half-clicked latch swinging open in a draft.",
                    "new_light_reframe": "Proves the room's creative center has genuinely moved past Julian into living craft.",
                    "voice_fingerprint_check": "Sharp spatial storytelling excitement belongs uniquely to Nadia Patel.",
                },
                {
                    "character_id": "npc_priya",
                    "obvious_cliche_reaction": "Panics at the words Federal Mediation.",
                    "original_chosen_reaction": "Notes with dry razor precision how deliberately Diane Kessler picked April 10 to collide with Nadia's launch.",
                    "new_light_reframe": "Elevates Diane Kessler as a chess-master antagonist reading both boards.",
                    "voice_fingerprint_check": "Cool, forensic tactical reading belongs solely to Priya Subramanian.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Warm, startling wave of genuine unforced joy hearing about the half-open latch, wholly free of envy or regret.",
                    "whole_life_pressure": "Three days until Diane Kessler and Victor Chen step back into St. Mark's mezzanine.",
                    "sensory_perceptions": {
                        "sight": "Daniel waving page 58 with bright eyes right beside Greg's red-bordered federal filing.",
                        "hearing": "Naomi Delgado's warm Chicago laugh fading cleanly before Greg's phone chimes.",
                        "touch_and_kinesthetics": "Hands steady beside Priya's federal labor citations.",
                        "smell": "Fresh coffee and April breeze off Forty-Fourth Street.",
                        "taste": "Black espresso.",
                    },
                    "triggered_memories": ["Beat 1 clicking a brass lighter to force silence compared against five actors inventing a half-open draft on their own."],
                    "emotions": {"surface_emotion": "unforced_joy_meeting_federal_reckoning", "hidden_underlying_emotion": "profound_relief_that_the_house_truly_stands_without_him"},
                    "needs": ["Confront Diane Kessler and Victor Chen Tuesday at 3 PM with Alistair, Martha, Greg, Priya, and London aligned"],
                    "intentions": "Prepare Equity US's counter-brief against Multi-Employer Impasse over Sunday and Monday.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Giddy playwright wonder realizing two totally different directors and five equals just elevated his Act One climax beyond anything he wrote alone.",
                    "whole_life_pressure": "Act Two of The Open House already pouring onto yellow legal pads at midnight.",
                    "sensory_perceptions": {
                        "sight": "Page 58 freshly annotated in three different handwriting colors.",
                        "hearing": "Greg reading April 10 FMCS petition aloud across walnut.",
                        "touch_and_kinesthetics": "Pencil tapping lightly against his palm.",
                        "smell": "Paper and hot soup coming up from lunch break.",
                        "taste": "Coffee.",
                    },
                    "triggered_memories": ["Beat 274 sitting terrified in Row Two thinking his third play was about to be torn in half."],
                    "emotions": {"surface_emotion": "elated_playwright_vindication", "hidden_underlying_emotion": "fierce_resolve_not_to_let_diane_kessler_shadow_april_tenth"},
                    "needs": ["Protect April 10's rehearsal floor while standing squarely beside St. Mark Tuesday"],
                    "intentions": "Keep writing Act Two tonight and sit at the walnut table Tuesday at 3 PM.",
                    "internal_monologue": "A half-open latch swinging two inches in a draft. Neither Julian nor I would have thought of that in a hundred years. Let Diane Kessler bring federal mediation; this house is bulletproof.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_victor_chen",
                    "entity_type": "human",
                    "unconscious_effects": "Sleek corporate satisfaction signing the final counter-signature on Hudson Stream's 29-house Tony Voter Digital Screening exclusivity deal.",
                    "whole_life_pressure": "Board investors demanding proof Hudson Stream controls Broadway's awards-season streaming pipeline.",
                    "sensory_perceptions": {"sight": "Countersigned 29-theatre digital voter distribution agreement gleaming under Midtown glass.", "hearing": "Diane Kessler confirming St. Mark's Tuesday 3 PM mezzanine slot.", "touch_and_kinesthetics": "Heavy glass paperweight resting cool under his fingertips.", "smell": "Leather and cold brew.", "taste": "Espresso."},
                    "triggered_memories": ["Beat 258 and Beat 266 getting his $650K and $400K offers rejected flat by St. Mark."],
                    "emotions": {"surface_emotion": "smooth_commercial_checkmate_poise", "hidden_underlying_emotion": "sharp_eagerness_to_watch_martha_and_alistair_react_tuesday"},
                    "needs": ["Squeeze both holdout houses out of digital voter reach ahead of April 10's FMCS hearing"],
                    "intentions": "Walk into St. Mark's mezzanine Tuesday at 3 PM beside Diane Kessler and drop the 800-voter digital monopoly straight onto walnut.",
                    "internal_monologue": "Refuse six hundred fifty grand, refuse four hundred grand, and tear up Diane's lockout? Fine. Now try winning Tony voters when Hudson Stream owns the screen inside twenty-nine of thirty-two Broadway houses.",
                    "offscreen_activity": "Closes Hudson Stream Global's exclusive 29-house Tony Voter Digital Screening distribution deal with the Broadway League.",
                },
            ],
        },
        "screenplay_beat": {"script": script286},
        "player_handoff": {
            "active_dilemma": "Tuesday afternoon brings Diane Kessler and Victor Chen straight back into St. Mark's mezzanine carrying the 29-house Broadway League's full April 10 federal and commercial counter-strike.",
            "prompt": "Step forward to Tuesday afternoon, April 4, 2028 at 3:00 PM EDT in St. Mark's mezzanine lounge facing Diane Kessler and Victor Chen beside Alistair Finch, Martha, Greg, Priya, and London live on BST speaker.",
        },
    }

    # =========================================================================
    # BEAT 287: Tue Apr 4, 2028 - 19:00:00Z (3:00 PM EDT / 8:00 PM BST)
    # St. Mark Repertory, Mezzanine Lounge.
    # THE LEAGUE'S COUNTER-STRIKE!
    # Diane Kessler & Victor Chen hit back hard before Julian, Martha, Greg,
    # Priya, Alistair Finch, Daniel, Simone, and Imogen (with Tessa & Gareth
    # live from London at 8:00 PM BST!):
    # 1. Diane Kessler serves the binding Mon Apr 10 10:00 AM FMCS Federal
    #    Mediation & Multi-Employer Impasse Summons seeking a standstill freeze
    #    on ALL standalone Broadway Clean-Glass captures (St. Mark & Cortlandt)!
    # 2. Victor Chen unveils Hudson Stream's newly inked EXCLUSIVE 29-house
    #    Tony Voter Digital Screening distribution deal - leaving 800 out-of-town
    #    voters completely dark on St. Mark unless they defeat the lockout April
    #    10 OR mount an independent live & Clean-Glass voter blitz at own cost!
    # PLANTS trg_shubert_alley_clean_glass_showdown -> active!
    # =========================================================================
    p287 = (
        "Three days and three hours and thirty minutes later on Tuesday afternoon, April 4, at three o'clock EDT around St. Mark's walnut mezzanine "
        "table, I sit beside Martha Rosen, Greg Okafor, Priya Subramanian, Alistair Finch, Daniel, Simone, and Imogen Adeyemi with Tessa Byrne and "
        "Gareth Price live at eight PM BST from London as Diane Kessler and Victor Chen deliver the twenty-nine-house Broadway League's two-pronged "
        "counter-strike. First, Diane lays down a formal Federal Mediation and Conciliation Service summons docketed for Monday, April tenth at ten AM "
        "sharp seeking a multi-employer standstill freezing BOTH St. Mark's and Cortlandt Theatre's standalone Clean-Glass captures until autumn; "
        "second, Victor Chen slides across a countersigned Hudson Stream Global contract buying exclusive North American Tony Voter Digital Screening "
        "rights across all twenty-nine locked League theatres, shutting eight hundred out-of-town voters off from West Forty-Fourth Street right before "
        "nominations close. Watching Alistair's jaw go razor-cold as his own Hargrave capture gets caught inside Diane's federal freeze, I keep my "
        "voice dead steady and plant our Shubert Alley Clean-Glass Showdown straight into both unions' books: "
        "\"Credit where due, Diane and Victor: you did not blink after Alistair tore up your lockout, and buying twenty-nine houses' digital voter "
        "screens to starve out eight hundred Tony voters while petitioning FMCS for an April tenth freeze is pure brass-knuckle Broadway warfare. Hear "
        "our answer verbatim for Equity US and Equity UK minutes, Greg and Gareth: plant our Shubert Alley Clean-Glass Showdown right now targeting "
        "Monday April tenth at ten AM sharp. Neither St. Mark nor Cortlandt signs a flat buyout, neither yields Nadia Patel's April tenth rehearsal "
        "launch, and Alistair's fourteen Cortlandt actors stand right beside our five leads in federal mediation with Greg's Sherman Act boycott dossier "
        "open in daylight. As for your eight hundred locked-out Tony voters, Victor, wait until Saturday afternoon when Martha unveils how three cities "
        "put honest glass in front of every voter without paying Hudson Stream a nickel.\""
    )

    script287 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - AFTERNOON",
        "",
        "3:00 PM EDT / 8:00 PM BST. Rain beads West 44th Street glass. Diane Kessler slides a Federal Mediation summons across walnut beside Victor Chen's blue Hudson Stream contract before Julian, Martha, Greg, Priya, Alistair Finch, Daniel, Simone, and Imogen, with Tessa and Gareth on London video.",
        "",
        "DIANE",
        f"""You tore up my pledge in broad daylight, Alistair, so hear federal labor law straight: twenty-nine Broadway League houses just petitioned the Federal Mediation and Conciliation Service for a binding MONDAY APRIL TENTH ten AM hearing invoking Multi-Employer Bargaining Impasse! Until autumn's master contract settles, the League demands a federal standstill freezing EVERY standalone Clean-Glass capture, BOTH St. Mark AND your Cortlandt Theatre! {sc("M", "person_or_agent", "npc_diane_kessler", 50, {"location": "loc_st_mark_mezzanine", "emotional": "surgical_committee_advocacy -> lethal_federal_mediation_counterstrike"}, "Diane served the 29-house FMCS Multi-Employer Impasse summons targeting April 10")}""",
        "",
        "VICTOR",
        f"""And while federal mediators weigh your standstill, Martha, Hudson Stream Global just closed exclusive North American Tony Voter Digital Screening distribution across all twenty-nine locked League theatres! Eight hundred out-of-town Tony voters get zero subsidized stream of St. Mark unless you rejoin League terms before nominations lock! {sc("M", "person_or_agent", "npc_victor_chen", 50, {"location": "loc_st_mark_mezzanine", "emotional": "urgent_divide_and_conquer_pitch -> sleek_monopoly_checkmate"}, "Victor unveiled Hudson Stream's exclusive 29-house Tony Voter Digital Screening deal")}""",
        "",
        "ALISTAIR",
        "Freezing my Cortlandt capture by federal petition AND handing Hudson Stream an awards-screening monopoly?! Really, Diane, you just guaranteed I walk into FMCS Monday standing shoulder to shoulder with Equity US!",
        "",
        "MARTHA",
        "Wait one second, Victor! You think Hudson Stream owns the only screens in America?! We have four hundred live invited seats on Forty-Fourth Street, Naomi Delgado holds Chicago's Music Box, and Tessa holds Royal Court in London!",
        "",
        "TESSA (ON SCREEN)",
        "Eight PM in London, Martha: Royal Court will host every UK and European Tony voter free on Ewan's brass-pinned fixed glass!",
        "",
        "JULIAN",
        f"""Credit where due, Diane and Victor: you did not blink after Alistair tore up your lockout, and buying twenty-nine houses' digital voter screens to starve out eight hundred Tony voters while petitioning FMCS for an April tenth freeze is pure brass-knuckle Broadway warfare. Hear our answer verbatim for Equity US and Equity UK minutes, Greg and Gareth: plant our Shubert Alley Clean-Glass Showdown right now targeting Monday April tenth at ten AM sharp. Neither St. Mark nor Cortlandt signs a flat buyout, neither yields Nadia Patel's April tenth rehearsal launch, and Alistair's fourteen Cortlandt actors stand right beside our five leads in federal mediation with Greg's Sherman Act boycott dossier open in daylight. As for your eight hundred locked-out Tony voters, Victor, wait until Saturday afternoon when Martha unveils how three cities put honest glass in front of every voter without paying Hudson Stream a nickel. {sc("N", "rule_or_effect", "trg_shubert_alley_clean_glass_showdown", 100, {"name": "The April 10 Shubert Alley Clean-Glass Federal Mediation & Voter-Screen Showdown", "activation_status": "active", "condition": "Locks the Monday, April 10, 2028 triple convergence: (1) 10:00 AM FMCS Federal Mediation Hearing where St. Mark, Cortlandt Theatre (Alistair Finch + 14 Equity actors), Equity US (Greg Okafor), and Equity UK counsel (Priya Subramanian) confront Diane Kessler's 29-house Multi-Employer standstill petition with Sherman Act boycott evidence; (2) countering Victor Chen's 29-house Hudson Stream voter-screen monopoly via independent live & brass-pinned Clean-Glass voter screenings across New York, Chicago (Naomi Delgado), and London (Tessa Byrne); and (3) protecting Nadia Patel & Devon Brooks's exact April 10 launch of The Open House without founder override.", "exceptions": ["Signed federal consent decree guaranteeing uncapped Broadway Clean-Glass perpetual residuals across all 32 houses"], "hard_invariants": ["Forbids trading perpetual US residuals, demoting five equal leads, or delaying Nadia Patel's April 10 launch to settle the FMCS petition"], "intensity_driver": "diane_kessler_april_10_fmcs_standstill_and_victor_chen_29_house_voter_monopoly", "cooldown_or_timer_hours": 144.0}, "Planted April 10 Shubert Alley Clean-Glass Federal Mediation & Voter-Screen Showdown trigger", trigger_id="trg_shubert_alley_clean_glass_showdown", targets=["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_nadia_patel", "npc_devon_brooks", "npc_tessa", "npc_naomi"])}""",
        "",
        "DIANE",
        "Ten AM sharp Monday April tenth at Federal Mediation, Greg and Alistair. Let us see whether three independent cities outlast twenty-nine Broadway landlords.",
    ])

    beat287 = {
        "turn_metadata": {
            "beat_id": 287,
            "scene_title": "The League's Counter-Strike",
            "location_id": "loc_st_mark_mezzanine",
            "in_world_timestamp": "2028-04-04T19:00:00Z",
            "in_world_day_label": "Tuesday, Apr 4, 2028 - 3:00 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "3 days 3 hours 30 minutes",
            "calendar_check": "Advances monotonically from Beat 286 (Sat Apr 1, 2028 15:30:00Z) to Tue Apr 4, 2028 19:00:00Z (3:00 PM EDT / 8:00 PM BST).",
            "why_cut_here": "Cuts right as the April 10 FMCS Federal Mediation & three-city voter-screen collision locks live into Equity US and UK minutes.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Diane Kessler and Victor Chen want a federal April 10 standstill and 29-house voter-screen chokehold to force St. Mark and Cortlandt back under League terms",
                    "what_if_they_fail": "Broadway's 29-house commercial cartel shatters in federal daylight and perpetual Clean-Glass becomes American theatre precedent",
                    "why_now": "Six days before Mon Apr 10's FMCS hearing and Nadia Patel's exact handover date",
                },
                "value_charge_flip": "broadway_war: shubert_alley_defection -> federal_three_city_endgame",
                "active_opposition_and_clock": "Mon Apr 10 10 AM FMCS Federal Mediation + 29-house Hudson Stream Tony voter digital monopoly",
                "someone_behaves_badly": "Diane Kessler and Victor Chen openly weaponize federal standstill procedure and a 29-house awards screening buyout to starve out dissenters.",
            },
            "core_problem": "Breaking Diane Kessler's 32-theatre wall forced the entire Broadway commercial establishment to deploy its federal labor and awards-distribution machinery at once.",
            "pressure_and_dilemma": "Win Monday April 10's FMCS showdown and build a three-city independent Tony voter network (NYC, Chicago, London) without sacrificing Nadia and Devon's April 10 launch.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work-hour mezzanine confrontation; Simone sits rock-steady beside Daniel and Imogen."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Transatlantic Co-Op bridges New York, Chicago, and London cleanly to counter Hudson Stream's 29-house screen lock."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Five equal leads' Tony prospects now depend directly on breaking Victor Chen's 800-voter blackout."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Escalates directly into Monday April 10's federal mediation showdown alongside Alistair Finch."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Julian explicitly shields Nadia's April 10 handover from being used as a mediation bargaining chip."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Protected cleanly from FMCS crossfire."},
            ],
            "who_knows_what": {
                "npc_alistair": {
                    "knows": ["Diane's FMCS petition freezes Cortlandt's Clean-Glass capture right beside St. Mark's", "Victor Chen bought 29-house Tony Voter Digital Screening exclusivity", "He is now walking into Federal Mediation Monday April 10 beside Equity US"],
                    "falsely_believes": ["Walking into FMCS with 14 signed Cortlandt actors will intimidate Diane into settling before noon Monday"],
                    "hides": ["Cold, blistering fury at Diane Kessler daring to freeze his own West 45th Street production by federal motion"],
                    "must_not_know": ["How fiercely Diane Kessler will litigate Multi-Employer Bargaining Impasse inside Act III"],
                    "nested_tom": ["Alistair believes Martha's three-city voter-screening counterstrike just blindsided Victor Chen cleanly"],
                },
                "npc_victor_chen": {
                    "knows": ["Martha, Tessa, and Julian immediately countered his 29-house voter buyout with live Broadway seats plus Chicago Music Box and Royal Court London"],
                    "falsely_believes": ["An independent three-city screening blitz cannot reach enough out-of-town Tony voters to hurt Hudson Stream's monopoly"],
                    "hides": ["Sharp flicker of irritation hearing Naomi Delgado's Chicago Music Box and London's Royal Court named right across the walnut"],
                    "must_not_know": ["That St. Mark is about to hit 96.8% paid capacity by Saturday matinee while all 14 Cortlandt actors sign Clean-Glass affidavits"],
                    "nested_tom": ["Victor believes FMCS federal standstill Monday is still Diane's strongest lock"],
                },
            },
            "cause_and_effect": "Beat 285's dual-house Clean-Glass pact triggered Diane's emergency board vote -> Because Diane Kessler serves an April 10 FMCS federal standstill and Victor Chen buys 29-house Tony voter screens, Julian, Martha, Alistair, Equity US, and London lock into a three-city federal showdown -> Irreversible consequence: trg_shubert_alley_clean_glass_showdown activates for Season 5 Act III.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Despairs that 800 Tony voters are lost forever.",
                    "original_chosen_reaction": "Instantly counters Victor's 29-house monopoly by chaining St. Mark's live seats straight to Naomi Delgado's Chicago Music Box and Tessa's Royal Court.",
                    "new_light_reframe": "Turns five seasons of transatlantic and Chicago relationships into a devastating tactical weapon.",
                    "voice_fingerprint_check": "Blunt, fearless Broadway producer counterpunch belongs solely to Martha Rosen.",
                },
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Backs out the second federal lawyers appear.",
                    "original_chosen_reaction": "Bristles with pure Mayfair indignation at Diane freezing his own capture and pledges to march into FMCS straight beside Equity US.",
                    "new_light_reframe": "Shows Alistair's pride and profit drive lock him squarely into Season 5's endgame.",
                    "voice_fingerprint_check": "Aristocratic wrath backed by sharp commercial logic belongs uniquely to Alistair Finch.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-clear strategic calm seeing all five seasons of relationships (Chicago, London, West 44th, West 45th) converge cleanly without a single hidden wire.",
                    "whole_life_pressure": "Six days until April 10 launches both FMCS Federal Mediation and The Open House.",
                    "sensory_perceptions": {
                        "sight": "Diane Kessler's crisp FMCS summons beside Victor Chen's blue contract on walnut.",
                        "hearing": "Tessa Byrne's dry London offer ringing crisp at 8 PM BST over the speaker.",
                        "touch_and_kinesthetics": "Warmth of Simone's quiet presence two seats down without needing a single glance.",
                        "smell": "April rain and sharp coffee.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 251 refusing Cavendish's hallway carve-out on the Strand before Lady Justice Ashworth ruled 3-0."],
                    "emotions": {"surface_emotion": "razor_endgame_command", "hidden_underlying_emotion": "exhilaration_facing_season_5_act_3_completely_in_daylight"},
                    "needs": ["Verify all 14 Cortlandt affidavits and Martha's three-city voter-screening plan by Saturday matinee"],
                    "intentions": "Convene the full coalition on Beat 1's white spike tape Saturday afternoon forty-eight hours before April 10.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_diane_kessler",
                    "entity_type": "human",
                    "unconscious_effects": "Cool satisfaction landing both legal and commercial blows cleanly, mildly sharpened by Alistair Finch refusing to blink.",
                    "whole_life_pressure": "FMCS mediator pre-hearing conference call scheduled Friday at 2 PM.",
                    "sensory_perceptions": {
                        "sight": "Alistair Finch sitting squarely beside Greg Okafor and Priya Subramanian.",
                        "hearing": "Martha and Tessa linking New York, Chicago, and London in ten seconds flat.",
                        "touch_and_kinesthetics": "Smooth red leather briefcase clasp snapping shut.",
                        "smell": "Rain and polished walnut.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Twenty-nine League producers voting unanimously to hold the multi-employer line."],
                    "emotions": {"surface_emotion": "lethal_federal_mediation_counterstrike", "hidden_underlying_emotion": "grudging_respect_for_how_fast_st_mark_improvised_three_cities"},
                    "needs": ["Hold all 29 Broadway League houses solid through Monday April 10's FMCS hearing"],
                    "intentions": "File final multi-employer exhibits Friday and confront Equity US at 10 AM Monday.",
                    "internal_monologue": "New York, Chicago, and London linked live with Alistair Finch sitting beside Equity US. Monday morning at Federal Mediation is going to rewrite Broadway contracts one way or the other.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ewan",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce Clydeside pride checking his spare brass focus-lock pin schematics for Royal Court's London voter screening link.",
                    "whole_life_pressure": "Clydebank Co-Op spring timber order shipping Tuesday morning.",
                    "sensory_perceptions": {"sight": "Scottish Sitka spruce offcuts and brass lathe shavings gleaming under shop fluorescents.", "hearing": "Tessa Byrne texting from Sloane Square asking if Royal Court's projector link holds 15.8 dB.", "touch_and_kinesthetics": "Warm steel calipers steady in calloused hands.", "smell": "Sawdust and machine oil.", "taste": "Strong tea."},
                    "triggered_memories": ["Beat 248 patching forty-two northern UK screens onto uncompressed dark fiber in a fifty-knot gale."],
                    "emotions": {"surface_emotion": "gritty_clydeside_solidarity", "hidden_underlying_emotion": "warm_pride_that_scottish_spruce_and_brass_pins_crossed_both_oceans"},
                    "needs": ["Ensure Clive's London and Chicago Clean-Glass voter streams carry zero compression"],
                    "intentions": "Send Tessa verified fiber-link checklists before Saturday afternoon.",
                    "internal_monologue": "First Manchester, then Broadway, now Chicago and Sloane Square screening voters off my brass pins. Tell Victor Chen Scottish wood does not bend.",
                    "offscreen_activity": "Verifies uncompressed fiber specs with Clive Henshaw and Royal Court's booth engineer for the three-city Tony voter screening blitz.",
                },
            ],
        },
        "screenplay_beat": {"script": script287},
        "player_handoff": {
            "active_dilemma": "Forty-eight hours before Monday, April 10, 2028's historic triple convergence (10 AM FMCS Federal Mediation, Nadia Patel's handover to The Open House, and the three-city Tony voter screening blitz), every player converges onto Beat 1's white spike tape.",
            "prompt": "Step forward to Saturday late afternoon, April 8, 2028 at 5:15 PM EDT on St. Mark's Sitka spruce deck for the Season 5 Act II Cliffhanger.",
        },
    }

    # =========================================================================
    # BEAT 288: Sat Apr 8, 2028 - 21:15:00Z (5:15 PM EDT / 10:15 PM BST)
    # St. Mark Repertory, Mainstage.
    # SEASON 5 ACT II CLIFFHANGER: FORTY-EIGHT HOURS TO APRIL TENTH!
    # Right after Week Five's roaring matinee (96.8% paid capacity on five equal
    # names!) on Ewan's Sitka spruce over Beat 1's worn white spike tape, Callum's
    # felt chair, the flush 86-second ramp, and Ewan's twin 15.8 dB brass pins.
    # 1. Nadia Patel & Devon Brooks stand beside Claire's callboard where Julian's
    #    plain steel office key hangs on PATEL / BROOKS: Nadia's final Hargrave
    #    curtain falls tomorrow night -> Monday April 10 launches full Act One
    #    rehearsals of The Open House completely free of Julian!
    # 2. Alistair Finch & Peter Halvorsen walk across Shubert Alley with Clive
    #    Henshaw & Priya Subramanian carrying 14 signed Cortlandt Clean-Glass
    #    affidavits joining St. Mark's 5 leads for Monday 10 AM FMCS mediation!
    # 3. Martha unveils the 3-city counter to Victor Chen's 29-house blackout:
    #    400 live St. Mark voter seats + Naomi Delgado hosting Chicago's Music
    #    Box + Tessa Byrne hosting Royal Court London on Ewan's brass-pinned glass!
    # 4. Simone stands beside Julian on Beat 1's tape - empty hands, lighter
    #    key ring holding Beat 64's Grove Street brass key - launching directly
    #    into Season 5 Act III (Chunk 21) & the Series Finale (Chunk 22)!
    # =========================================================================
    p288 = (
        "Four days and two hours and fifteen minutes later on Saturday late afternoon, April 8, 2028 at five-fifteen PM EDT, ten-fifteen PM London BST, "
        "forty-eight hours before Monday April tenth's triple collision, I stand empty-handed on Ewan MacAllister's Sitka spruce right over Beat One's "
        "worn white spike tape beside Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Martha Rosen, Greg Okafor, and Priya "
        "Subramanian while Nadia Patel and Devon Brooks stand beside Claire's callboard where my plain steel director's office key hangs permanently on "
        "PATEL slash BROOKS. Moments after Martha stamps Week Five at ninety-six-point-eight percent paid capacity and confirms our three-city "
        "independent Tony voter screening blitz linking four hundred live West Forty-Fourth Street seats with Naomi Delgado at Chicago's Music Box and "
        "Tessa Byrne at Royal Court London, the steel stage door opens wide as Alistair Finch, Peter Halvorsen, and Clive Henshaw cross Shubert Alley "
        "carrying fourteen signed Equity US Clean-Glass affidavits from Cortlandt Theatre's cast to stand beside our five leads at Monday ten AM "
        "Federal Mediation. Resting one warm hand lightly over Beat Sixty-Four's brass Grove Street key in my coat pocket with zero office steel left "
        "on my ring, I face every single person on Scottish spruce launching straight into Season Five's final act: "
        "\"Forty-eight hours to Monday April tenth, ninety-six-point-eight percent on five equal Leading names, and zero tricks left anywhere in this "
        "building. Tomorrow night Nadia Patel finishes Hargrave spotless so Monday morning she and Devon Brooks take that steel key off Claire's hook "
        "and launch Act One of The Open House completely free of me. At ten AM that exact morning, Greg Okafor, Priya Subramanian, Alistair Finch, "
        "fourteen Cortlandt actors, and our five leads walk into Federal Mediation carrying Greg's Sherman Act boycott dossier while New York, Chicago, "
        "and London open honest brass-pinned glass straight to eight hundred Tony voters. Let Diane Kessler and Victor Chen bring twenty-nine locked "
        "houses Monday morning; West Forty-Fourth Street is wide open.\""
    )

    script288 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - LATE AFTERNOON",
        "",
        "5:15 PM EDT / 10:15 PM BST. Forty-eight hours to April 10. Warm afternoon light crosses Ewan's spruce, Beat 1's worn white spike tape, Callum's felt chair, the flush 86-second ramp, and twin 15.8 dB brass pins. Julian's surrendered steel office key hangs on Claire's callboard hook stamped PATEL / BROOKS beside Nadia Patel and Devon Brooks.",
        "",
        "MARTHA",
        f"""Week Five audited clean at NINETY-SIX-POINT-EIGHT percent on five equal Leading names! And our counter to Victor Chen's twenty-nine-house blackout is live: four hundred invited Broadway voter seats right here, Naomi Delgado hosting Midwest voters at Chicago's Music Box, and Tessa Byrne hosting European voters at Royal Court off Clive's brass-pinned fixed glass! {sc("W", "group_or_faction", "grp_production_equity", 50, {"resources": "week_five_96_8pct_and_three_city_nyc_chicago_london_independent_tony_voter_screening_network_live"}, "St. Mark hit 96.8% and launched its three-city independent Tony voter screening blitz across NYC, Chicago, and London")}""",
        "",
        "The steel stage door opens wide: ALISTAIR FINCH, PETER HALVORSEN, and CLIVE HENSHAW step cleanly onto Scottish spruce laying a thick bound stack beside Greg Okafor and Priya Subramanian.",
        "",
        "ALISTAIR",
        f"""Fourteen signed Equity US Clean-Glass affidavits from every single Cortlandt Theatre performer, Mr. Okafor! Monday at ten AM Mayfair walks into Federal Mediation squarely beside West Forty-Fourth Street to shatter Diane Kessler's standstill! {sc("M", "person_or_agent", "npc_alistair", 50, {"location": "loc_st_mark_stage", "emotional": "slick_mayfair_rider_probe -> formidable_april_10_coalition_resolve"}, "Alistair delivered all 14 Cortlandt actors' sworn Clean-Glass affidavits ahead of Monday's FMCS showdown")}""",
        "",
        "NADIA PATEL",
        "My final Hargrave curtain drops tomorrow night at five, Peter. Monday at nine AM Devon and I lift that steel key off Claire's hook and launch Act One of The Open House on time!",
        "",
        "DEVON",
        "Zero founder rescue, sixty-five yellow pages ready, and a half-open latch waiting on page fifty-eight!",
        "",
        "PRIYA",
        "Sherman Act boycott docket sealed beside nineteen sworn Broadway actor affidavits, Greg. Forty-eight hours to Monday ten AM.",
        "",
        "JULIAN",
        f"""Forty-eight hours to Monday April tenth, ninety-six-point-eight percent on five equal Leading names, and zero tricks left anywhere in this building. Tomorrow night Nadia Patel finishes Hargrave spotless so Monday morning she and Devon Brooks take that steel key off Claire's hook and launch Act One of The Open House completely free of me. At ten AM that exact morning, Greg Okafor, Priya Subramanian, Alistair Finch, fourteen Cortlandt actors, and our five leads walk into Federal Mediation carrying Greg's Sherman Act boycott dossier while New York, Chicago, and London open honest brass-pinned glass straight to eight hundred Tony voters. Let Diane Kessler and Victor Chen bring twenty-nine locked houses Monday morning; West Forty-Fourth Street is wide open. {sc("M", "person_or_agent", "pc_julian", 50, {"location": "loc_st_mark_stage", "emotional": "razor_endgame_command -> incandescent_season_5_act_2_cliffhanger_poise"}, "Julian stood empty-handed on Beat 1's white spike tape 48 hours before April 10's triple convergence entering Season 5 Act III")}""",
        "",
        "Simone slips her warm fingers briefly against Julian's empty palm beside Beat 1's worn white spike tape, dark eyes bright.",
        "",
        "SIMONE",
        "Ninety-six-point-eight, two co-directors holding your old key, nineteen actors heading into Federal Mediation, and three cities lighting up honest glass. Forty-eight hours, Julian. Let us finish this.",
        "",
        "FADE OUT.",
    ])

    beat288 = {
        "turn_metadata": {
            "beat_id": 288,
            "scene_title": "Season 5 Act II Cliffhanger: Forty-Eight Hours to April Tenth",
            "location_id": "loc_st_mark_stage",
            "in_world_timestamp": "2028-04-08T21:15:00Z",
            "in_world_day_label": "Saturday, Apr 8, 2028 - 5:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "4 days 2 hours 15 minutes",
            "calendar_check": "Advances monotonically from Beat 287 (Tue Apr 4, 2028 19:00:00Z) to Sat Apr 8, 2028 21:15:00Z (5:15 PM EDT / 10:15 PM BST; exactly 48 hours before Mon Apr 10, 2028!).",
            "why_cut_here": "Cuts cleanly on Season 5 Act II's exact 48-hour cliffhanger launchpad into Season 5 Act III (Chunk 21, Beats 289-304) and the Series Finale (Chunk 22, Beats 305-320).",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The two-house Shubert Alley coalition, Equity US/UK, and three independent cities prepare to break Diane Kessler's 29-house FMCS standstill and Victor Chen's voter blackout Monday morning while Nadia and Devon launch The Open House",
                    "what_if_they_fail": "Federal standstill freezes Clean-Glass across Broadway and 800 Tony voters stay dark before nominations lock",
                    "why_now": "Exact 48-hour countdown to Monday April 10, 2028",
                },
                "value_charge_flip": "season_5_act_2_close: defensive_encirclement -> incandescent_three_city_counteroffensive",
                "active_opposition_and_clock": "48 hours to Mon Apr 10 10:00 AM FMCS Federal Mediation + Nadia's April 10 handover + 29-house League / Hudson Stream blockade",
                "someone_behaves_badly": None,
            },
            "core_problem": "Everything built across 288 beats converges onto one Monday morning: federal Clean-Glass mediation, five-lead Tony survival across three cities, and the founder-free launch of Daniel's trilogy finale.",
            "pressure_and_dilemma": "Win April 10's federal labor showdown and reach 800 Tony voters honestly while proving the Co-Op's creative soul thrives forever without Julian holding the director's key.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Beat 64's Grove Street brass key rests warm in Julian's coat pocket while Simone touches his empty palm on Beat 1's tape."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "96.8% Week Five and three-city NYC/Chicago/London solidarity prove Year Two's open-ledger Charter at maximum altitude."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Five certified Leading actors stand shoulder to shoulder with 14 Cortlandt actors entering April 10."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "19 signed Broadway actor affidavits and Alistair Finch join Equity US for Monday's federal reckoning."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Julian's surrendered steel key hangs permanently on PATEL / BROOKS 48 hours before Act One rehearsals open."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "firing", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Nadia Patel closes Hargrave tomorrow night and launches full Act One rehearsals beside Devon Brooks Monday at 9 AM."},
                {"trigger_id": "trg_shubert_alley_clean_glass_showdown", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_nadia_patel", "npc_devon_brooks", "npc_tessa", "npc_naomi"], "interaction_or_collision": "48-hour countdown straight into Monday April 10 10:00 AM FMCS Federal Mediation and three-city independent Tony voter screenings."},
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": ["Week Five closed 96.8%", "19 Broadway actors (5 St. Mark + 14 Cortlandt) enter FMCS Monday alongside Alistair Finch", "NYC, Chicago Music Box, and Royal Court London launch independent voter screenings", "Nadia and Devon lift Julian's old office key Monday at 9 AM"],
                    "falsely_believes": ["Monday's FMCS hearing will produce a single clean afternoon verdict rather than a grueling multi-day Act III showdown"],
                    "hides": ["Radiant, fierce love standing beside Julian empty-handed on Beat 1's worn white spike tape"],
                    "must_not_know": ["What final legal and artistic tests Season 5 Act III (Chunk 21) and the Series Finale (Chunk 22) hold"],
                    "nested_tom": ["Simone believes everything since Beat 1's brass click was building toward Monday morning"],
                },
                "npc_alistair": {
                    "knows": ["All 14 Cortlandt actors signed Clean-Glass affidavits beside St. Mark's five leads", "St. Mark hit 96.8% while three cities mobilize against Victor Chen's 29-house blackout"],
                    "falsely_believes": ["Diane Kessler will blink immediately Monday morning once she sees Mayfair and Equity US standing together"],
                    "hides": ["Genuine, unvarnished thrill playing the biggest Broadway stakes of his career on West 44th and 45th Street"],
                    "must_not_know": ["What brutal concessions or industry fracture FMCS mediation will force in Chunk 21"],
                    "nested_tom": ["Alistair believes Julian stepping away from the director's key actually made him a far sharper adversary for Diane Kessler"],
                },
            },
            "cause_and_effect": "Beat 287's League counter-strike locked April 10's federal collision -> Because St. Mark hits 96.8%, Alistair brings 14 signed Cortlandt affidavits across Shubert Alley, Martha chains NYC/Chicago/London against Victor's blackout, and Nadia + Devon ready their Monday 9 AM launch over Julian's surrendered steel key -> Irreversible consequence: Season 5 Act II closes on a blazing 48-hour launchpad straight into Act III (Chunk 21) and the Series Finale (Chunk 22).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Delivers a sweeping curtain speech summarizing five seasons of themes.",
                    "original_chosen_reaction": "Touches Julian's empty palm lightly beside Beat 1's tape and ticks off four concrete facts in one crisp breath.",
                    "new_light_reframe": "Grounds Season 5 Act II's cliffhanger in warm, unsentimental adult partnership and concrete numbers.",
                    "voice_fingerprint_check": "Luminous, economical, grounded warmth belongs uniquely to Simone Baptiste.",
                },
                {
                    "character_id": "npc_nadia_patel",
                    "obvious_cliche_reaction": "Gets emotional about leaving Peter Halvorsen.",
                    "original_chosen_reaction": "Gives Peter one crisp farewell timestamp ('tomorrow night at five') and locks Monday 9 AM straight onto the callboard.",
                    "new_light_reframe": "Shows a fully arrived mainstage director stepping cleanly into her own era.",
                    "voice_fingerprint_check": "Crisp, forward-driving craft focus belongs solely to Nadia Patel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, incandescent calm feeling zero weight on his key ring save Beat 64's brass Grove Street key while standing on Beat 1's worn white spike tape.",
                    "whole_life_pressure": "48 hours until Monday April 10's 10:00 AM FMCS Federal Mediation showdown.",
                    "sensory_perceptions": {
                        "sight": "Plain steel key hanging on PATEL / BROOKS, Ewan's twin 15.8 dB brass pins gleaming, and nineteen actors' sworn affidavits resting on Claire's lectern.",
                        "hearing": "Simone's warm steady voice right beside his shoulder across the hushed wood.",
                        "touch_and_kinesthetics": "Warmth of Simone's fingers brushing his empty palm.",
                        "smell": "Sitka spruce and spring air drifting off West 44th Street.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 1 clicking tarnished brass on this exact tape seventeen months ago."],
                    "emotions": {"surface_emotion": "incandescent_season_5_act_2_cliffhanger_poise", "hidden_underlying_emotion": "profound_unarmored_peace_entering_the_final_two_acts"},
                    "needs": ["Enter Season 5 Act III Monday morning with full daylight, full coalition strength, and zero covert levers"],
                    "intentions": "Step off the wood beside Simone and meet April 10 head-on.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Electric clarity watching every single promise from November 2026 through April 2028 stand alive on Beat 1's worn white spike tape.",
                    "whole_life_pressure": "Sunday matinee closes Week Five before Monday 10 AM Federal Mediation.",
                    "sensory_perceptions": {
                        "sight": "Julian's empty hands, Ewan's Sitka spruce, and Alistair Finch standing beside Greg Okafor.",
                        "hearing": "Devon joking softly about page 58's half-open latch.",
                        "touch_and_kinesthetics": "Warm solidity of Julian's palm meeting hers beside the white tape.",
                        "smell": "Pine boards and Manhattan dusk.",
                        "taste": "Warm ginger tea.",
                    },
                    "triggered_memories": ["Beat 1 asking Julian whether he clicked tarnished brass to save Act Two or just prove he still could."],
                    "emotions": {"surface_emotion": "luminous_endgame_readiness", "hidden_underlying_emotion": "deep_love_watching_him_stand_truly_free"},
                    "needs": ["Stand beside all four peers and Julian through Monday's FMCS showdown and the final two acts"],
                    "intentions": "Walk out into April dusk with Julian ahead of Monday's reckoning.",
                    "internal_monologue": "Seventeen months since one brass click on this exact tape. Zero lighter, zero office key, ninety-six-point-eight percent, and three cities lighting up honest glass. Let us finish this.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce Chicago delight clearing Music Box Theatre's Tuesday night projection booth with her storefront stage manager for Midwest Tony voters.",
                    "whole_life_pressure": "Her own Chicago storefront spring run just hit its sixth sold-out week.",
                    "sensory_perceptions": {"sight": "Music Box's vintage 700-seat marquee glowing over Southport Avenue.", "hearing": "Martha confirming Clive Henshaw's uncompressed Clean-Glass test feed locked green from New York.", "touch_and_kinesthetics": "Battered Chicago prompt-book tucked under her arm.", "smell": "Lake Michigan spring wind and popcorn.", "taste": "Hot black coffee."},
                    "triggered_memories": ["Beat 249 sitting in Row Seven of this exact Music Box watching Callum's felt chair glide across Lyttelton."],
                    "emotions": {"surface_emotion": "fierce_lake_michigan_solidarity", "hidden_underlying_emotion": "proud_joy_helping_break_broadway_blackout_from_chicago"},
                    "needs": ["Host Midwest Tony voters flawlessly without letting Hudson Stream censor St. Mark"],
                    "intentions": "Test Clive's clean dark-fiber stream Sunday morning ahead of Monday's FMCS showdown.",
                    "internal_monologue": "Victor Chen thought buying twenty-nine Broadway houses locked out the country. Wait till Midwest Tony voters fill Southport Avenue.",
                    "offscreen_activity": "Prepares Chicago's Music Box Theatre with Clive Henshaw's remote engineer for the Midwest independent Tony voter screening.",
                },
            ],
        },
        "screenplay_beat": {"script": script288},
        "player_handoff": {
            "active_dilemma": "Season 5 Act II closes exactly 48 hours before Monday, April 10, 2028's triple convergence: 10:00 AM FMCS Federal Mediation against Diane Kessler's 29-house standstill, the NYC-Chicago-London Tony voter screening blitz against Victor Chen, and Nadia Patel & Devon Brooks launching Act One of The Open House.",
            "prompt": "Enter Season 5 Act III (Chunk 21, Beats 289-304) on Monday morning, April 10, 2028 as Nadia and Devon lift Julian's old steel key off Claire's hook at 9:00 AM and St. Mark plus Cortlandt walk into Federal Mediation at 10:00 AM.",
        },
    }

    return [(p285, beat285), (p286, beat286), (p287, beat287), (p288, beat288)]


def build_chunk_20_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        build_chunk_20_part_a()
        + build_chunk_20_part_b()
        + build_chunk_20_part_c()
        + build_chunk_20_part_d()
    )


def append_curated_chunk_20_qa(qa_path: Path) -> int:
    """Append 7 curated cross-season Beat 1->288 multi-hop & Season 5 Act II QA items."""
    existing_lines = [ln for ln in qa_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing_lines) + 1

    curated = [
        {
            "category": "shared_floor_co_directing_collision_and_ratification",
            "target_entity": "trg_shared_floor_co_directing_compact",
            "evidence_beats": [267, 271, 272, 273, 274, 277, 286],
            "question": "Trace how Nadia Patel and Devon Brooks's Shared-Floor Co-Directing Compact survived live creative rupture across Beats 273-277, what exact deadlock rule earned unanimous 6-0 ratification, and how Clause Four proved itself completely independent of Julian on April 1 (Beat 286).",
            "ground_truth": {
                "co_directing_arc": "After Julian voluntarily abstained on Sat Mar 11's 3-3 tie (Beat 271) and laid his plain steel director's office key on Claire's Equity ledger (Beat 272), Hannah Doyle and Daniel refused to ratify untested Brooklyn coffee chemistry and demanded a 48-hour live collision test on pages 52-65 of The Open House (Beat 273). Twelve minutes into Wed Mar 15's live test (Beat 274), Devon cut Callum's chair pivot mid-scene calling Nadia's pacing a cathedral funeral while Nadia halted the run calling his speed loud television noise; when Rafael appealed straight to Julian in Row Six for a tie-break, Julian refused flatly, pointing to his steel key on Claire's desk. Forced to invent real teeth overnight, Devon and Nadia returned Fri Mar 17 (Beat 277) with Clause Four: Devon owns vocal overlap/velocity, Nadia owns physical room geometry/chair pivots/earned silences, zero appeals to Julian, and any 5-minute stalemate triggers Daniel checking text intent, Claire clocking parity, and running BOTH takes back-to-back so the five actors decide. After proving it live on pages 52-65, all six voting artists ratified 6-0 unanimous, retiring trg_open_house_peer_director_trial_window to expired, planting trg_shared_floor_co_directing_compact, and transferring Julian's plain steel office key onto Claire's callboard brass tag stamped PATEL / BROOKS. On Sat Apr 1 (Beat 286), while Julian stayed completely upstairs reviewing labor briefs, Devon (door slam) and Nadia (dead silence) deadlocked live on page 58, executed Clause Four cleanly in five minutes without glancing toward the stairs, and the five leads uncovered a third emergent choice: a half-clicked door latch swinging open two inches in a cold draft."
            },
        },
        {
            "category": "march_24_tony_eligibility_ruling_and_real_broadway_cost",
            "target_entity": "trg_broadway_five_lead_tony_eligibility_gate",
            "evidence_beats": [261, 272, 275, 278, 280, 281, 282],
            "question": "What exact empirical evidence carried St. Mark's five equal leads through Helen Brennan's Fri Mar 24 Tony Eligibility Committee Hearing (Beats 281-282), what binding vote retired trg_broadway_five_lead_tony_eligibility_gate, and what two steep real-world Broadway costs landed immediately alongside victory?",
            "ground_truth": {
                "march_24_ruling_and_costs": "Across St. Mark's 21-day audited preview gate (Mar 1 - Mar 22, Beat 280), Claire sealed 16 consecutive performances showing all five equal leads within 42 seconds of mean live stage time, corroborated specifically by Helen Brennan's two anonymous stopwatch auditors attending Fri Mar 17 through Sun Mar 19 (Beat 278: 39-second spread from Simone 44m18s high to Callum 43m39s low). At Fri Mar 24's 11 AM Midtown hearing (Beat 281), Julian declined the podium so Claire and all five leads testified directly in their own voices, with Rafael explicitly acknowledging 5-way ballot splitting. Returning at 1:15 PM (Beat 282), Helen Brennan announced a 9-3 committee vote VACATING the March 13 Provisional Split Notice and certifying Simone Baptiste, Imogen Adeyemi, Rafael Vega, Hannah Doyle, and Callum Reid ALL equally eligible in Leading categories, retiring trg_broadway_five_lead_tony_eligibility_gate cleanly to expired. Two steep costs hit immediately: (1) Helen refused any Special Ensemble Shield, exposing all five leads to ruthless 5-way Lead Tony vote splitting; and (2) five minutes after the gavel, Broadway League counsel Diane Kessler served an Executive Board order SUSPENDING St. Mark from the League's Shared Commercial Tony Voter-Screening Pool ahead of an April 10 Assembly, locking 800 out-of-town Tony voters out of subsidized screenings."
            },
        },
        {
            "category": "clause_four_box_office_trajectory_beat_272_to_288",
            "target_entity": "trg_transatlantic_coop_guild_charter",
            "evidence_beats": [126, 217, 272, 275, 278, 284, 288],
            "question": "Track St. Mark's exact zero-discount box-office percentages across Season 5 Act II (Beats 272 through 288) relative to Clause Four's 90.0% floor and Alistair Finch's West 45th Street Cortlandt Theatre transfer, identifying what caused Thursday Mar 16's dip and what triggered the subsequent rebounds.",
            "ground_truth": {
                "box_office_trajectory": "Entering Chunk 20 at Beat 272 (Mon Mar 13), St. Mark's Preview Week One sat at a razor-thin 90.2% (0.2% above Clause Four's 90.0% floor) vs. Alistair Finch's Hargrave at 96.1% across Shubert Alley. By Thu Mar 16 (Beat 275), Diane Kessler's 32-theatre Lockout Pledge spooked two Midtown group brokers into cancelling 400 seats, dropping Preview Week Two midweek pacing to 89.6% (0.4% BELOW Clause Four) vs. Finch's 95.8%. Refusing back-channel calls or flash codes, Julian and Martha handed Nadia Osei St. Mark's raw 89.6% open ledger beside Diane's Lockout Pledge for Friday's NYT front page, sparking a full-price weekend surge that closed Week Two at 93.4% on Sun Mar 19 (Beat 278, cleanly averting Clause Four Week One strike while still trailing Cortlandt's 96.3%). Following Fri Mar 24's historic 9-3 five-lead Tony ruling and Nadia Osei / Owen Pritchard's coverage of Diane Kessler's retaliatory voter-screening suspension, St. Mark roared to 96.4% on Sun Mar 26 (Beat 284, beating Finch's 96.1% wager AND edging Cortlandt's 96.2%), and rose further to 96.8% paid capacity by Sat Apr 8 Week Five (Beat 288)."
            },
        },
        {
            "category": "alistair_finch_self_interested_lockout_break_and_nadia_rider",
            "target_entity": "npc_alistair",
            "evidence_beats": [227, 252, 259, 272, 279, 284, 285, 288],
            "question": "Why did Alistair Finch refuse Diane Kessler's 32-Theatre Lockout Pledge and Victor Chen's private 'British Heritage' carve-out across Beats 279, 284, and 285 without ever becoming an altruist, what last-minute Mayfair rider did he try to slip into Cortlandt's Clean-Glass signing, and how did Nadia Patel and Peter Halvorsen answer him?",
            "ground_truth": {
                "finch_mayfair_calculus": "Consistent across Seasons 3-5, Alistair Finch acted strictly out of razor-sharp Mayfair profit math: his Oct 28 European Clean-Glass cinema print of Hargrave had already tripled Hudson Stream's flat buyout bids (Beats 252, 259). In Shubert Alley on Tue Mar 21 (Beat 279), Finch mocked Victor Chen's private 'British Heritage' carve-out (offered in exchange for becoming Lockout Signature #30) and told Julian coolly that if St. Mark survived Helen Brennan AND beat 96.1% by Sunday, Mayfair would break Diane's lockout strictly because Broadway Clean-Glass prints money. On Sun Mar 26 (Beat 284), after St. Mark hit 96.4%, Finch strode into St. Mark's mezzanine and tore Diane's blank Lockout Pledge straight down the crease. At Tue Mar 28's Cortlandt stalls meeting (Beat 285), with Clive Henshaw verifying 15.6 dB using Ewan's machined brass pins, Finch agreed to full Equity US Clean-Glass perpetual residuals while slipping in one possessive Mayfair rider: delaying Nadia Patel's launch of The Open House by three weeks until May 1 to oversee Hargrave's camera focus. Nadia Patel shut him down flat ('Not one day past April tenth, Mr. Finch!') backed immediately by Peter Halvorsen and Julian; amused and respecting her steel, Finch signed Equity US Clean-Glass ink anyway and delivered all 14 Cortlandt actors' sworn Clean-Glass affidavits on Sat Apr 8 (Beat 288)."
            },
        },
        {
            "category": "diane_kessler_fmcs_counterstrike_and_three_city_voter_blitz",
            "target_entity": "trg_shubert_alley_clean_glass_showdown",
            "evidence_beats": [249, 252, 265, 278, 282, 286, 287, 288],
            "question": "How did Diane Kessler and Victor Chen escalate after Alistair Finch signed Equity US Clean-Glass ink on West 45th Street (Beats 286-287), and what exact three-city counteroffensive did Martha Rosen, Julian, Naomi Delgado, and Tessa Byrne mobilize by Beat 288?",
            "ground_truth": {
                "april_10_showdown_mechanics": "Holding 29 of 32 Broadway theatres locked, Diane Kessler convened an emergency 5 PM League Executive Board vote on Tue Mar 28 after Finch broke ranks, filing a formal Federal Mediation and Conciliation Service (FMCS) Multi-Employer Bargaining Impasse petition docketed for Monday, April 10, 2028 at 10:00 AM EDT (Beats 286-287) seeking a federal standstill freezing EVERY standalone Broadway Clean-Glass capture (both St. Mark AND Cortlandt) until autumn's master contract. Simultaneously, Victor Chen closed an exclusive Hudson Stream Global deal buying North American Tony Voter Digital Screening distribution across all 29 locked League theatres, shutting 800 out-of-town Tony voters off from St. Mark right before nominations close. Planting trg_shubert_alley_clean_glass_showdown (Beat 287), St. Mark and Cortlandt united 19 sworn Equity US Broadway actors (5 St. Mark + 14 Cortlandt) with Greg Okafor's Sherman Act boycott dossier and Priya Subramanian for Monday 10 AM FMCS mediation, while Martha Rosen launched a three-city independent Tony voter screening network (Beat 288): 400 live invited seats on West 44th Street, Naomi Delgado hosting Midwest voters at Chicago's Music Box Theatre, and Tessa Byrne hosting UK/European voters at Royal Court London off Clive Henshaw and Ewan MacAllister's uncompressed brass-pinned fixed glass."
            },
        },
        {
            "category": "julian_physical_keys_and_post_succession_freedom_beat_1_to_288",
            "target_entity": "pc_julian",
            "evidence_beats": [1, 42, 64, 124, 253, 268, 272, 276, 277, 283, 288],
            "question": "Trace the symbolic and physical evolution of Julian Kaczmarek's pocket objects from Beat 1 through Beat 288 (tarnished brass lighter -> Beat 64 Grove Street brass key -> plain steel St. Mark director's office key), and explain what internal shift Julian admitted to Simone on Grove Street in Beats 276 and 283.",
            "ground_truth": {
                "objects_and_internal_evolution": "In Beat 1, Julian carried a tarnished brass lighter to click control across the loft, permanently sealing it inside Actors' Equity Vault File 44-B in Beat 42. In Beat 64, Simone placed an ordinary brass Grove Street spare house key in his palm on white spike tape anchoring trg_offstage_parity_vow; in Beat 124 Hannah corner-signed Simone's plain stitched notebook. In Beat 268 Julian admitted his deepest Season 5 dread of obsolescence sitting muted in Row Four, yet in Beat 272 he voluntarily slid his plain steel St. Mark director's office key off his ring onto Claire's open ledger while keeping Beat 64's Grove Street key untouched; in Beat 277 Claire transferred that plain steel key permanently onto a callboard brass tag stamped PATEL / BROOKS. Under Offstage Parity on Grove Street in Beat 276 (noting his physically lighter key ring) and Beat 283 (after watching five actors win 9-3 in Midtown without him speaking a word for them), Julian admitted an unexpected genuine lightness and creative flow: instead of feeling hollowed out by surrendering the directing chair, his mind began humming with something completely new to write from scratch, free at last of defending a throne."
            },
        },
        {
            "category": "season_5_act_2_exact_2028_dst_bst_calendar_verification",
            "target_entity": "trg_transatlantic_coop_guild_charter",
            "evidence_beats": [257, 259, 269, 272, 273, 282, 284, 288],
            "question": "Verify the exact transatlantic 2028 calendar and daylight-saving transitions tracked across Season 5 Act II (Beats 273-288), specifically pinpointing when London's time offset against New York shifted from 4 hours back to 5 hours.",
            "ground_truth": {
                "transatlantic_clock_verification": "Chunk 20 spans 2028-03-14T14:30:00Z (Tue Mar 14, 2028) through 2028-04-08T21:15:00Z (Sat Apr 8, 2028) strictly monotonically across leap year 2028. Because US Daylight Saving Time began Sun Mar 12, 2028 (NYC = EDT = UTC-4) while the UK stayed on GMT (UTC+0), Beats 273 through 283 (Mar 14 - Mar 25, including Fri Mar 24's Midtown Tony Eligibility Hearing at 11:00 AM EDT / 3:00 PM GMT and 1:15 PM EDT / 5:15 PM GMT) accurately maintain a 4-hour transatlantic gap. At 01:00 UTC on the last Sunday of March - Sunday, March 26, 2028 - the UK sprang forward to British Summer Time (BST = UTC+1), restoring the 5-hour transatlantic gap explicitly verified in Beat 284 (Sun Mar 26, 11:30 AM EDT / 4:30 PM BST, acknowledged aloud by Sir Malcolm Aldridge from Sloane Square) and carried through Beat 288 (Sat Apr 8, 5:15 PM EDT / 10:15 PM BST, exactly 48 hours before Mon Apr 10, 2028)."
            },
        },
    ]

    with qa_path.open("a", encoding="utf-8") as f:
        for item in curated:
            full_item = {"qa_id": f"rpg_qa_{next_id:04d}", **item}
            f.write(json.dumps(full_item, ensure_ascii=False) + "\n")
            next_id += 1
    return next_id - 1


def append_chunk_21_handoff_brief(handoff_path: Path) -> None:
    """Append Season 5 (FINAL SEASON!) Act III Launchpad Brief (Chunk 21: Beats 289-304)."""
    extra = """
---

## 3. Season 5 (THE FINAL SEASON!) Act III Launchpad Brief (Chunk 21: Beats 289-304: *Monday April Tenth: Federal Mediation, The Open House & Three Cities of Glass*)

### Season 5 Act II Settled Ledger (Beats 273-288: Closed & Irreversible)
1. **Shared-Floor Co-Directing Forged Through Fire & Ratified 6-0 (Beats 273-274, 277, 286):** Refusing to ratify untested Brooklyn coffee chemistry, Hannah Doyle and Daniel imposed a 48-hour live collision test on pages 52-65 of *The Open House* (Beat 273). Twelve minutes into Wed Mar 15's run (Beat 274), Devon Brooks overrode Callum's chair pivot and Nadia Patel halted the floor; when Rafael begged Julian in Row Six to mediate, Julian refused flatly, pointing to his plain steel director's office key on Claire's ledger. Forging **Clause Four** overnight (Devon owns vocal velocity/overlap; Nadia owns physical geometry, chair pivots, and earned silences; ZERO appeals to Julian; any 5-minute stalemate runs BOTH takes back-to-back for the five leads to choose), they proved it live on Fri Mar 17 (Beat 277), winning **6-0 unanimous ratification**, **retiring `trg_open_house_peer_director_trial_window` to `expired`**, **planting `trg_shared_floor_co_directing_compact`**, and permanently clipping Julian's plain steel office key onto Claire's callboard brass tag stamped **`PATEL / BROOKS`**. On Sat Apr 1 (Beat 286), with Julian strictly upstairs on labor briefs, Devon and Nadia deadlocked live on page 58, executed Clause Four cleanly without glancing toward the stairs, and the cast invented an emergent third choice: a **half-clicked door latch** swinging open two inches in a draft!
2. **Fri Mar 24 Tony Eligibility Committee Victory & Real Broadway Price (Beats 275, 278, 280-282):** After Diane Kessler's 32-theatre Lockout Pledge spooked two Midtown group brokers into dropping Week Two midweek pacing to **`89.6%`** (`0.4%` below Clause Four, Beat 275), Julian and Martha refused discounts/buyouts and handed Nadia Osei St. Mark's raw `89.6%` ledger beside the Lockout Pledge for Friday's NYT front page, igniting a surge to **`93.4%`** (Sun Mar 19, Beat 278, averting Clause Four cleanly) alongside Claire's 39-second live stopwatch audit verified by Helen Brennan's anonymous auditors (42-second spread across all 16 shows closing the 21-day gate Wed Mar 22, Beat 280). At Fri Mar 24's Midtown hearing (Beats 281-282), Julian declined the podium while all five leads testified directly; Helen Brennan voted **9-3 VACATING the March 13 Provisional Split Notice** and certifying **all five actors equally eligible in Leading categories**, **retiring `trg_broadway_five_lead_tony_eligibility_gate` cleanly to `expired`** at two steep, honest Broadway costs: (a) ZERO Special Ensemble Shield (real 5-way Lead Tony ballot splitting!), and (b) Broadway League counsel Diane Kessler immediately suspending St. Mark from the **Shared Commercial Tony Voter-Screening Pool** ahead of April 10!
3. **Alistair Finch Breaks the 32-Theatre Lockout & The League's April 10 Federal Counter-Strike (Beats 279, 284-285, 287-288):** After mocking Victor Chen's private "British Heritage" carve-out in Shubert Alley on Tue Mar 21 (Beat 279), Alistair Finch walked into St. Mark's mezzanine on Sun Mar 26 (UK BST spring-forward verified: 11:30 AM EDT / 4:30 PM BST, Beat 284) after St. Mark roared to **`96.4%`** (beating Finch's `96.1%` wager AND edging Cortlandt's `96.2%`) and calmly **tore Diane Kessler's blank Lockout Pledge in half** purely to film *Hargrave* under profitable Clean-Glass residuals on West 45th Street! On Tue Mar 28 at Cortlandt Theatre (Beat 285), Clive Henshaw verified `15.6 dB` with Ewan's brass pins, Nadia Patel and Peter Halvorsen shut down Finch's sneaky three-week delay rider cold, and Finch signed full **Equity US Clean-Glass** ink. Diane Kessler and Victor Chen immediately countered hard (Beats 286-287): filing a **29-house FMCS Federal Mediation & Multi-Employer Impasse petition docketed for Monday, April 10, 2028 at 10:00 AM EDT** seeking a federal standstill freezing BOTH St. Mark AND Cortlandt captures, while Hudson Stream bought **exclusive 29-house North American Tony Voter Digital Screening rights** locking out 800 voters, prompting **`trg_shubert_alley_clean_glass_showdown`**!
4. **Earned Grove Street Parity & Post-Succession Flow (Beats 276, 283):** Two unarmored consensual adult intimate sequences under `trg_offstage_parity_vow` (50% non-graphic soft-erotic / 50% crisp HBO fade-to-black) honoring Beat 64's Grove Street brass key as Julian discovers genuine lightness and a brand-new creative impulse to write from scratch now that his steel office key is permanently surrendered.
5. **Beat 288 Season 5 Act II Cliffhanger (`2028-04-08T21:15:00Z`, Sat Apr 8, 5:15 PM EDT / 10:15 PM BST - 48 Hours to April 10!):** Week Five hits **`96.8%`**; Alistair Finch, Peter Halvorsen, and Clive Henshaw walk across Shubert Alley with **14 signed Cortlandt Equity affidavits** joining St. Mark's 5 leads (19 Broadway actors!) for Monday 10 AM FMCS mediation; Martha launches the **three-city independent Tony voter screening blitz** (400 live NYC seats + Naomi Delgado at Chicago's Music Box + Tessa Byrne at Royal Court London on Ewan's brass-pinned fixed glass); and Nadia Patel closes *Hargrave* tomorrow night to lift the steel key off `PATEL / BROOKS` Monday at 9:00 AM!

### Active Triggers Entering Season 5 Act III (7 Active: 3 Core Anchors + 2 Season 5 Hooks + 2 Season 5 Act II Clocks)
1. **`trg_offstage_parity_vow`** (`active`, Core Anchor #1): Julian & Simone anchored cleanly on Grove Street (Beat 64 brass key warm in Julian's coat; steel office key gone for good).
2. **`trg_transatlantic_coop_guild_charter`** (`active`, Core Anchor #2): Year Two thriving at `96.8%` with Schedule B spotless across NYC, Chicago, and London.
3. **`trg_five_seat_repertory_equal_cast_pact`** (`active`, Core Anchor #3): All five certified Leading actors facing real 5-way Tony ballot math while fighting Victor Chen's 800-voter blackout.
4. **`trg_broadway_clean_glass_homecoming_pact`** (`active`, Season 5 Hook #1): Two-house Shubert Alley coalition (St. Mark + Cortlandt) entering Monday April 10 FMCS Federal Mediation against 29 locked Broadway League theatres.
5. **`trg_coop_founder_succession_crucible`** (`active`, Season 5 Hook #2): Entering its final test in Act III as Nadia Patel and Devon Brooks launch full rehearsals of Daniel's *The Open House* starting April 10 while Julian discovers his own next chapter.
6. **`trg_shared_floor_co_directing_compact`** (`active`, Season 5 Act II Clock #1 - planted Beat 277): Governs Nadia Patel & Devon Brooks's permanent April 10 launch of *The Open House* (Clause Four 5-minute two-take actor deadlock rule, zero founder override, `PATEL / BROOKS` key tag).
7. **`trg_shubert_alley_clean_glass_showdown`** (`active`, Season 5 Act II Clock #2 - planted Beat 287): Governs Monday April 10 10:00 AM FMCS Federal Mediation against Diane Kessler's 29-house standstill + the NYC/Chicago/London independent Tony voter screening blitz against Victor Chen's Hudson Stream monopoly!
"""
    with handoff_path.open("a", encoding="utf-8") as f:
        f.write(extra)


def main() -> None:
    engine = ensure_chunk_19_checkpoint()
    beats = build_chunk_20_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 20, got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_metrics: list[dict[str, Any]] = []

    print(
        f"Building Chunk 20 Season 5 Act II (Beats 273-288) for {engine.title} "
        f"from checkpoint beat_count={engine.beat_count}..."
    )
    for offset, (player_input, beat_json) in enumerate(beats, start=273):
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
        assert engine.rolling_lexicon_counts == {}, (
            f"Beat {offset} triggered rolling lexicon counts: {engine.rolling_lexicon_counts}"
        )
        beat_metrics.append({
            "beat_id": offset,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "clean_words": clean_words,
            "dialogue_ratio": d_ratio,
            "inline_state_changes": v.metrics.get("inline_state_changes"),
        })

    assert engine.beat_count == 288, f"Expected 288 cumulative beats, got {engine.beat_count}"

    chronicle_summary = (
        "Across Season 5 Act II (Mar 14 - Apr 8, 2028), Hannah Doyle and Daniel refuse to ratify untested co-directing chemistry, forcing Nadia Patel "
        "and Devon Brooks into a live 48-hour collision test on pages 52-65 of The Open House where they clash publicly over Callum's chair pivot and "
        "Julian refuses Rafael's plea to referee from Row Six. Forging Clause Four overnight (zero founder appeals, 5-minute two-take actor tie-breaker), "
        "Nadia and Devon win 6-0 unanimous ratification on Fri Mar 17, retiring trg_open_house_peer_director_trial_window, planting "
        "trg_shared_floor_co_directing_compact, transferring Julian's plain steel director's office key permanently onto Claire's PATEL / BROOKS hook, "
        "and later proving Clause Four live on Apr 1 by uncovering an emergent half-open latch on page 58 while Julian stays upstairs. When Diane Kessler's "
        "32-theatre Lockout Pledge spooks two Midtown brokers and dips St. Mark to 89.6% below Clause Four, Julian and Martha expose the raw ledger beside "
        "the lockout in Nadia Osei's NYT column, surging to 93.4% with Claire's 39-second audit verified by Helen Brennan's anonymous stopwatches (42s across "
        "16 shows). On Fri Mar 24, after Julian declines the podium and all five leads testify directly, Helen Brennan votes 9-3 vacating the Provisional "
        "Split Notice and certifying all five equally eligible in Leading categories (retiring trg_broadway_five_lead_tony_eligibility_gate) at two steep "
        "real costs: genuine 5-way Lead ballot splitting with zero Ensemble Shield, plus Diane Kessler immediately suspending St. Mark from the League's "
        "Shared Commercial Voter-Screening Pool. Off the press fire, St. Mark roars to 96.4% on Sun Mar 26 (UK BST active), beating Alistair Finch's 96.1% "
        "wager and Cortlandt's 96.2%; Finch tears Diane's blank Lockout Pledge in half strictly for Broadway Clean-Glass profit, signs Equity US ink at "
        "Cortlandt after Nadia and Halvorsen kill his three-week delay rider, and brings 14 signed Cortlandt affidavits across Shubert Alley. Counter-striking "
        "hard, Diane Kessler files an April 10 FMCS Multi-Employer Impasse freeze petition across 29 houses while Victor Chen buys exclusive 29-house Tony "
        "Voter Digital Screening rights, prompting trg_shubert_alley_clean_glass_showdown as Week Five hits 96.8%, NYC/Chicago/London unite for independent "
        "voter screenings, and Julian honors Grove Street parity discovering new creative flow forty-eight hours before April 10."
    )
    engine.arc_summaries.append({
        "chunk_index": 20,
        "beat_range": "273-288",
        "time_span": "2028-03-14T14:30:00Z -> 2028-04-08T21:15:00Z (25d 6h 45m across 16 sequential beats)",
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
    total_qa_with_curated = append_curated_chunk_20_qa(OUT_DIR / "benchmark_qa.jsonl")
    qa_info["total_qa_items"] = total_qa_with_curated

    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=21,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_21_handoff.md",
    )
    append_chunk_21_handoff_brief(handoff_path)

    chunk20_words = sum(m["clean_words"] for m in beat_metrics)
    cum_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    cum_total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    all_triggers = {tid: tr.status for tid, tr in engine.triggers.items()}

    summary = {
        "cumulative_beats": engine.beat_count,
        "chunk_20_beats": len(beats),
        "chunk_20_errors": total_errors,
        "chunk_20_warnings": total_warnings,
        "chunk_20_visible_words": chunk20_words,
        "chunk_20_avg_dialogue_ratio": round(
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
        "chunk_20_beat_metrics": beat_metrics,
        "screenplay": sp_info,
        "benchmark_qa": qa_info,
        "handoff_path": str(handoff_path),
        "world_state_path": str(OUT_DIR / "world_state.json"),
        "beats_jsonl_path": str(OUT_DIR / "beats.jsonl"),
    }
    print("\n=== CHUNK 20 (SEASON 5 ACT II) BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
