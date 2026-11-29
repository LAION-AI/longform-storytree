#!/usr/bin/env python3
"""Build Chunk 21 (Beats 289-304, Season 5 - THE FINAL SEASON - Act III:
Federal Plaza Showdown, Shared-Floor Fire & Two Houses in Glass)
for Scenario 02: The Fourth Wall Rehearsal.

Resumes reproducibly from the verified Chunk 20 checkpoint (beat_count == 288,
running build_chunk_20.py first if needed), advances 16 sequential HBO-grade beats
(Beats 289-304) with monotonic ISO timestamps (2028-04-10T12:55:00Z ->
2028-04-30T21:15:00Z, strictly honoring 2028 leap-year day-of-week math, US EDT
UTC-4, Chicago CDT UTC-5, and UK BST UTC+1!), validates every beat via
validate_beat() asserting 0 errors, 0 warnings, 350-500 visible words, >=80%
dialogue discipline, zero em-dashes, zero en-dashes, and zero rolling lexical
tics, folds all inline W/M/N state changes, executes:
  - Mon Apr 10 9:00 AM clean transfer: Nadia Patel closes Hargrave spotless and
    lifts Julian's plain steel director's office key off Claire's PATEL / BROOKS
    hook beside Devon Brooks as Daniel delivers the complete 118-page script of
    The Open House; Julian honors his surrendered key 100% across all 16 beats
    while quietly writing his own first 34 fresh handwritten pages at Grove Street;
  - Mon Apr 10 - Thu Apr 13 Foley Square FMCS Federal Mediation Showdown before
    sharp, unsentimental Federal Commissioner Raymond Morales (58): Diane Kessler's
    29-house Multi-Employer standstill & Victor Chen's 800-voter digital blackout
    collide against St. Mark (96.8% -> 97.6%), Cortlandt (Alistair Finch + 14
    sworn actors), Priya Subramanian, Greg Okafor's Sherman Act boycott exhibit,
    Martha/Naomi/Tessa's three-city independent voter screenings, and independent
    2-house League owner Evelyn Cho (52, Astor & Mansfield Theatres) peeling 7 of
    Diane's 29 houses loose (cracking the wall 22 vs. 10), retiring
    trg_shubert_alley_clean_glass_showdown cleanly to expired while planting
    trg_broadway_clean_glass_master_ratification_window for May's 32-house vote;
  - Nadia Patel & Devon Brooks surviving genuine tech-week fire on Act Two's
    half-clicked door latch and Equity rest-hour pressure without founder rescue,
    planting trg_open_house_tech_and_premiere_crucible for May's World Premiere;
  - Dual historic Broadway Clean-Glass live captures (St. Mark Apr 22 at 15.7 dB
    and Cortlandt Apr 25 at 15.6 dB) certified under Ewan MacAllister's twin
    brass pins and Clive Henshaw's unmoving wide lens as Victor Chen retaliates
    against Evelyn Cho ($2.4M advance revocation) and Nordic/Co-Op steps in;
  - Two earned consenting adult sensual sequences on Grove Street under
    trg_offstage_parity_vow (50% non-graphic soft-erotic / 50% crisp HBO
    fade-to-black) as Julian shares his first raw handwritten pages with Simone.
Exports:
  - world_state.json (304 cumulative beats)
  - beats.jsonl (304 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 304 beats, zero em-dashes, zero en-dashes)
  - benchmark_qa.jsonl (cross-season Beat 1->304 multi-hop & Season 5 Act III QA)
  - chunk_22_handoff.md (GRAND SERIES FINALE launchpad for Beats 305-320)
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
CHUNK20_SCRIPT = OUT_DIR / "build_chunk_20.py"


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


def ensure_chunk_20_checkpoint() -> RPGStateEngine:
    """Ensure OUT_DIR holds the exact Beat-288 Chunk 20 checkpoint before loading."""
    ws_path = OUT_DIR / "world_state.json"
    needs_rebuild = True
    if ws_path.exists():
        try:
            data = json.loads(ws_path.read_text(encoding="utf-8"))
            if int(data.get("beat_count", -1)) == 288:
                needs_rebuild = False
        except Exception:
            needs_rebuild = True

    if needs_rebuild:
        print("Rebuilding verified Chunk 20 checkpoint (Beats 1-288) first...")
        subprocess.run([sys.executable, str(CHUNK20_SCRIPT)], check=True)

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 288, f"Expected Chunk 20 checkpoint at beat_count==288, got {engine.beat_count}"
    return engine


def build_chunk_21_part_a() -> list[tuple[str, dict[str, Any]]]:
    """Beats 289-292: The Key Off the Hook, Federal Plaza Twenty-Nine Against Two, The Counter-Strike in the Corridor, Blank Legal Pad on Grove Street."""

    # =========================================================================
    # BEAT 289: Mon Apr 10, 2028 - 12:55:00Z (8:55 AM EDT / 1:55 PM BST)
    # St. Mark Repertory, Mainstage.
    # 65 minutes before FMCS Federal Mediation. Nadia Patel arrives clean off
    # her final Hargrave curtain and lifts Julian's plain steel office key off
    # Claire's PATEL / BROOKS hook beside Devon Brooks. Daniel brings 53 new
    # Act Two yellow pages (complete 118-page draft!) and reflexively hands a
    # copy to Julian first; Devon intercepts crisply. Julian backs Devon clean.
    # =========================================================================
    p289 = (
        "Thirty-nine hours and forty minutes later on Monday morning, April 10, 2028 at eight-fifty-five AM EDT inside St. Mark Repertory, "
        "sixty-five minutes before Federal Mediation opens downtown, I stand in my wool coat by the lobby exit beside Martha Rosen, Greg Okafor, "
        "and Priya Subramanian with Beat Sixty-Four's brass Grove Street key sitting alone on my key ring. Watching Nadia Patel step cleanly off "
        "her finished Hargrave contract to unclip my plain steel director's office key from Claire's brass PATEL slash BROOKS hook beside Devon Brooks, "
        "and smiling dryly when Daniel walks in carrying fifty-three fresh Act Two yellow pages completing the hundred-eighteen-page draft of The Open House "
        "and instinctively extends the top copy toward me before Devon smoothly intercepts it, I keep my hands in my coat pockets and honor our compact without blinking: "
        "\"Good catch, Devon; the complete hundred-eighteen-page draft belongs strictly to the two people holding that steel key, not the guy waiting for a downtown cab. "
        "Congratulations on closing Hargrave cleanly yesterday, Nadia, and welcome to Day One of The Open House with zero founder tether anywhere in this building. "
        "Claire logs your rehearsal hours, Daniel keeps his red pen sharp for both of you, and our five leads join Greg, Priya, Alistair, and me at Foley Square at ten sharp. "
        "Lock the upstairs office door behind you when you start.\""
    )

    script289 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - MORNING",
        "",
        "8:55 AM EDT / 1:55 PM BST. Morning sun hits Ewan's spruce and Beat 1's worn white spike tape. Nadia Patel lifts Julian's plain steel director's office key off Claire's PATEL / BROOKS callboard hook beside Devon Brooks as Daniel enters carrying 118 yellow pages.",
        "",
        "NADIA PATEL",
        f"""Hargrave's final Sunday matinee closed clean at five o'clock, Alistair shook my hand like a proper rival, and at eight-fifty-five sharp this steel key officially opens Day One of The Open House. {sc("W", "object", "obj_st_mark_office_key", 50, {"ownership_possession": "actively_held_by_co_directors_nadia_patel_and_devon_brooks", "spatial_location": "lifted_off_patel_brooks_callboard_hook_for_day_one"}, "Nadia Patel lifted the surrendered plain steel office key off Claire's PATEL / BROOKS hook on April 10")}""",
        "",
        "DANIEL",
        f"""Fifty-three brand-new Act Two yellow pages clipped right behind Act One, hundred and eighteen pages complete! Here is the top reading copy, Julian, wait, sorry, old muscle memory! {sc("M", "person_or_agent", "npc_daniel", 25, {"knowledge_gained": "Delivered complete 118-page Act One and Act Two draft of The Open House on April 10 launch morning"}, "Daniel arrived with the finished Act Two pages and reflexively reached toward Julian first")}""",
        "",
        "Devon steps smoothly between Daniel and Julian, catching the yellow manuscript cleanly off Daniel's palms with a dry Brooklyn smirk.",
        "",
        "DEVON",
        f"""Nice try, Daniel, wrong department! That top copy goes to the two people holding steel, not the former management standing by the exit! Let us see what happens after Callum's half-clicked latch in Act Two! {sc("M", "person_or_agent", "npc_devon_brooks", 25, {"emotional": "startled_ratification_pride -> crisp_protective_co_director_command"}, "Devon smoothly intercepted Daniel's habitual handoff to Julian to protect the co-directed floor")}""",
        "",
        "CLAIRE",
        f"""Eight-fifty-seven AM logged in open Equity US minutes: steel office key checked out to Patel and Brooks, complete hundred-eighteen-page draft delivered, zero founder floor contact. Cabs for Federal Plaza are idling outside on Forty-Fourth Street, Martha. {sc("N", "rule_or_effect", "trg_shared_floor_co_directing_compact", 50, {"activation_status": "firing", "intensity_level": "april_10_day_one_launch_steel_key_in_co_directors_hands"}, "Shared-Floor Co-Directing Compact launched cleanly on exact April 10 schedule", trigger_id="trg_shared_floor_co_directing_compact")}""",
        "",
        "SIMONE",
        "All five of us are riding downtown to Foley Square to swear beside Cortlandt's fourteen actors, Nadia, and we are back on this spruce at one-thirty sharp for Act Two table work. Do not let Devon cut Daniel's comedy before lunch.",
        "",
        "PRIYA",
        "Alistair Finch just texted from Shubert Alley: he, Peter Halvorsen, and two Cortlandt deputies are already clearing security at Federal Plaza with all fourteen affidavits. Time to face Diane Kessler.",
        "",
        "JULIAN",
        f"""Good catch, Devon; the complete hundred-eighteen-page draft belongs strictly to the two people holding that steel key, not the guy waiting for a downtown cab. Congratulations on closing Hargrave cleanly yesterday, Nadia, and welcome to Day One of The Open House with zero founder tether anywhere in this building. Claire logs your rehearsal hours, Daniel keeps his red pen sharp for both of you, and our five leads join Greg, Priya, Alistair, and me at Foley Square at ten sharp. Lock the upstairs office door behind you when you start. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "incandescent_season_5_act_2_cliffhanger_poise -> serene_unburdened_april_10_focus"}, "Julian backed Devon's clean boundary without flinching and headed downtown for FMCS")}""",
        "",
        "NADIA PATEL",
        "Door locks behind us at nine sharp, Julian. Go crack Diane Kessler's standstill downtown.",
    ])

    beat289 = {
        "turn_metadata": {
            "beat_id": 289,
            "scene_title": "The Key Off the Hook",
            "location_id": "loc_st_mark_stage",
            "in_world_timestamp": "2028-04-10T12:55:00Z",
            "in_world_day_label": "Monday, Apr 10, 2028 - 8:55 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "39 hours 40 minutes",
            "calendar_check": "Advances monotonically from Beat 288 (Sat Apr 8, 2028 21:15:00Z) to Mon Apr 10, 2028 12:55:00Z (8:55 AM EDT / 1:55 PM BST; 5-hour transatlantic gap verified).",
            "why_cut_here": "Cuts right as Nadia and Devon take active possession of Julian's steel office key and Daniel's complete 118-page draft while the Broadway coalition departs for 10:00 AM FMCS mediation.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Devon Brooks and Nadia Patel want undisputed Day One ownership of Daniel's finished 118-page script from the ensemble and playwright without founder gravity",
                    "what_if_they_fail": "Habitual deference back to Julian undermines their co-directing authority before rehearsal hour one",
                    "why_now": "Exact 9:00 AM April 10 launch hour converging 65 minutes ahead of Diane Kessler's 10:00 AM FMCS Federal Mediation hearing",
                },
                "value_charge_flip": "succession_reality: paper_compact -> physical_command",
                "active_opposition_and_clock": "65 minutes to Mon Apr 10 10:00 AM FMCS Multi-Employer Impasse hearing at 26 Federal Plaza",
                "someone_behaves_badly": "Daniel reflexively hands his finished Act Two script to Julian first out of 17-month habit, forcing Devon to intercept it briskly in front of the room.",
            },
            "core_problem": "Old creative reflexes outlive signed compacts unless the new leadership enforces boundaries on minute one.",
            "pressure_and_dilemma": "Can Julian walk cleanly out of St. Mark as Nadia and Devon unlock his old office while stepping straight into a 29-house federal ambush downtown?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Beat 64's Grove Street brass key sits alone on Julian's ring as work hours open."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "St. Mark enters April 10 strong at 96.8% paid capacity."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads ride downtown together to testify before FMCS then return for 1:30 PM Act Two work."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Dual-house coalition (St. Mark + Cortlandt) mobilizes for Foley Square."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Julian backs Devon's interception cleanly and leaves the building without peeking at Act Two."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "firing", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Launches cleanly on exact April 10 schedule with steel key lifted off PATEL / BROOKS hook."},
                {"trigger_id": "trg_shubert_alley_clean_glass_showdown", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_nadia_patel", "npc_devon_brooks", "npc_tessa", "npc_naomi"], "interaction_or_collision": "Triple April 10 convergence goes live: 9 AM Open House launch + 10 AM FMCS showdown + 3-city voter screenings."},
            ],
            "who_knows_what": {
                "npc_devon_brooks": {
                    "knows": ["Nadia finished Hargrave clean yesterday", "Daniel completed all 118 pages of The Open House", "Julian left without touching a single Act Two page"],
                    "falsely_believes": ["Act Two's staging requirements will fit smoothly onto St. Mark's existing Homecoming deck"],
                    "hides": ["Sharp flicker of territorial pride catching Daniel's script mid-air"],
                    "must_not_know": ["That Act Two's climax requires opening two spruce deck panels mid-scene creating a major turnaround clash by Wednesday"],
                    "nested_tom": ["Devon believes Daniel felt relieved rather than offended when he intercepted the script"],
                },
                "npc_nadia_patel": {
                    "knows": ["She now holds active custody of St. Mark's director's office key beside Devon", "Alistair Finch is already at Federal Plaza with 14 Cortlandt affidavits"],
                    "falsely_believes": ["FMCS mediation will clear Diane Kessler's standstill in a single morning session"],
                    "hides": ["Quiet awe lifting a Broadway director's key off a callboard hook at twenty-six"],
                    "must_not_know": ["That Federal Commissioner Raymond Morales is going to test both sides brutally and freeze captures for 48 hours"],
                    "nested_tom": ["Nadia believes Julian genuinely wanted her to lock the office door behind them"],
                },
            },
            "cause_and_effect": "Beat 288 poised April 10's triple convergence 48 hours out -> Because Nadia finished Hargrave cleanly and Julian surrendered his office key without strings, Nadia and Devon take active Day One command of Daniel's finished 118-page script -> Irreversible consequence: The Open House enters active rehearsal completely outside Julian's floor authority as the Broadway coalition heads to Federal Plaza.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_devon_brooks",
                    "obvious_cliche_reaction": "Gives a solemn speech thanking Julian for his legacy.",
                    "original_chosen_reaction": "Snatches Daniel's Act Two script mid-handoff with dry Brooklyn humor before Julian can even touch it.",
                    "new_light_reframe": "Turns an awkward residual loyalty reflex into crisp, unforced proof of new command.",
                    "voice_fingerprint_check": "Quick, unsentimental Brooklyn banter belongs uniquely to Devon Brooks.",
                },
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Formally presents the script to Nadia and Devon in a ceremonial speech.",
                    "original_chosen_reaction": "Reflexively reaches for Julian out of seventeen months of muscle memory and catches himself sheepishly.",
                    "new_light_reframe": "Makes succession feel earned and human rather than magically instant.",
                    "voice_fingerprint_check": "Self-catching dry candor belongs unmistakably to Daniel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet curiosity noticing his own yellow legal pad at Grove Street already has four penciled lines waiting while he feels zero sting watching Devon take Daniel's Act Two pages.",
                    "whole_life_pressure": "Morning cabs idling outside on West 44th Street ahead of Federal Plaza security lines.",
                    "sensory_perceptions": {
                        "sight": "The empty brass hook stamped PATEL / BROOKS catching morning light beside Claire's callboard.",
                        "hearing": "Devon's brisk laugh catching Daniel's yellow manuscript mid-air.",
                        "touch_and_kinesthetics": "Beat 64's lone brass Grove Street key warm against his thumb inside his coat pocket.",
                        "smell": "Fresh Sitka spruce and cold April rain off Eighth Avenue.",
                        "taste": "Black diner coffee.",
                    },
                    "triggered_memories": ["Beat 272 sliding the plain steel office key off his ring onto Claire's open ledger."],
                    "emotions": {"surface_emotion": "serene_unburdened_april_10_focus", "hidden_underlying_emotion": "quiet_thrill_feeling_completely_free_of_the_chair"},
                    "needs": ["Leave St. Mark cleanly to Nadia and Devon and confront Diane Kessler at 10 AM FMCS"],
                    "intentions": "Step into the waiting cab with Simone, Greg, Priya, and Martha for Foley Square.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nadia_patel",
                    "entity_type": "human",
                    "unconscious_effects": "Residual Cortlandt matinee fatigue balanced by razor-sharp adrenaline launching her first Broadway mainstage production.",
                    "whole_life_pressure": "Her Leicester parents texted asking for a photo of St. Mark's stage door before lunch.",
                    "sensory_perceptions": {
                        "sight": "Plain cold steel key resting cleanly across her palm.",
                        "hearing": "Devon already flipping straight to page sixty-six of Daniel's Act Two.",
                        "touch_and_kinesthetics": "Weight of the office key warming quickly against her fingers.",
                        "smell": "Pine wood and damp wool coats.",
                        "taste": "Hot masala chai from a thermos.",
                    },
                    "triggered_memories": ["Beat 179 asking Julian from Royal Court Row Five why young directors should surrender authority."],
                    "emotions": {"surface_emotion": "composed_day_one_steel", "hidden_underlying_emotion": "electric_gratitude_standing_on_equal_spruce"},
                    "needs": ["Read Daniel's new Act Two pages with Devon before the five leads return at 1:30 PM"],
                    "intentions": "Unlock the upstairs office and map Act Two's physical geometry with Devon before lunch.",
                    "internal_monologue": "Hargrave is closed cleanly, the steel key is in my hand, and nobody in this building is steering from Row Four. Time to see what Daniel wrote in Act Two.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_diane_kessler",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-cold strategic satisfaction escorting independent theatre owner Evelyn Cho into Hearing Room 14B beside Victor Chen.",
                    "whole_life_pressure": "Three major commercial Broadway landlords rang her cell before eight AM demanding she hold the 29-house wall.",
                    "sensory_perceptions": {"sight": "Federal Plaza fluorescent tiles and her red-tabbed FMCS impasse binder.", "hearing": "Victor Chen reviewing his automated 800-voter Hudson Stream portal launch.", "touch_and_kinesthetics": "Heavy briefcase handle pressing her gloved palm.", "smell": "Floor wax and stale federal building air.", "taste": "Dry mineral water."},
                    "triggered_memories": ["Beat 284 hearing Alistair Finch tore her blank Lockout Pledge down the middle crease."],
                    "emotions": {"surface_emotion": "chilled_litigator_control", "hidden_underlying_emotion": "sharp_awareness_that_greg_okafor_sherman_act_brief_is_dangerous"},
                    "needs": ["Win an immediate federal standstill freezing both St. Mark and Cortlandt captures before April 22"],
                    "intentions": "Frame St. Mark and Cortlandt as reckless union wreckers endangering mid-sized commercial houses like Evelyn Cho's.",
                    "internal_monologue": "Bringing Evelyn Cho into Room 14B puts a real independent owner's face on our 29-house petition. Let Julian try calling her a billionaire syndicate.",
                    "offscreen_activity": "Checks in with Commissioner Raymond Morales's clerk in Hearing Room 14B alongside Victor Chen and Evelyn Cho.",
                },
            ],
        },
        "screenplay_beat": {"script": script289},
        "player_handoff": {
            "active_dilemma": "Nadia Patel and Devon Brooks now hold your steel key and Daniel's complete 118-page script; sixty-five minutes remain before Diane Kessler opens her 29-house FMCS standstill petition at 26 Federal Plaza.",
            "prompt": "Step forward to 10:00 AM EDT inside FMCS Hearing Room 14B at 26 Federal Plaza to face Commissioner Raymond Morales, Diane Kessler, Victor Chen, and independent League owner Evelyn Cho.",
        },
    }

    # =========================================================================
    # BEAT 290: Mon Apr 10, 2028 - 14:00:00Z (10:00 AM EDT / 3:00 PM BST)
    # 26 Federal Plaza, FMCS Hearing Room 14B.
    # Senior Federal Mediator Raymond Morales (58, Bronx-born labor-law vet)
    # opens the hearing sharply, slicing through both London rhetoric and League
    # bluster. Diane Kessler brings Evelyn Cho (52, Astor & Mansfield Theatres)
    # as the real pragmatic face of the 29 houses. Julian backs Greg's Sherman
    # Act boycott exhibit + 19 sworn actors + 96.8%/96.2% honest math.
    # =========================================================================
    p290 = (
        "Sixty-five minutes later at ten o'clock EDT inside the stark fluorescent glare of FMCS Hearing Room 14B at 26 Federal Plaza, "
        "I sit squarely across the battered federal oak table beside Greg Okafor, Priya Subramanian, Martha Rosen, Alistair Finch, and all five St. Mark leads "
        "opposite Diane Kessler, Hudson Stream executive Victor Chen, and fifty-two-year-old independent Broadway owner Evelyn Cho of the Astor and Mansfield Theatres. "
        "Listening evenly as Senior Federal Commissioner Raymond Morales cuts off Priya's British appellate citation dryly, presses Alistair hard on breaking League ranks, "
        "and lets Evelyn Cho lay out genuine mid-sized commercial Broadway fears over perpetual streaming accounting before turning his flinty stare on me, "
        "I keep both hands flat beside Greg's Sherman Act dossier and nineteen sworn Broadway actor affidavits and answer straight without theatre speeches: "
        "\"Fair warning taken, Commissioner Morales: British judges do not sit in Foley Square, and nobody at this table is asking federal mediation to ignore Miss Cho's weekly payroll on her two houses. "
        "Look at the two exhibits sitting flat in front of you instead of speeches. Exhibit One is nineteen sworn Equity US Broadway performers, five from St. Mark at ninety-six-point-eight percent and fourteen from Cortlandt at ninety-six-point-two percent, proving audiences pay full price for Clean-Glass theatre without one flat buyout. "
        "Exhibit Two is Diane Kessler's March twenty-fourth Executive Board order locking St. Mark out of commercial Tony voter screenings five minutes after an independent eligibility ruling, paired with Victor Chen's twenty-nine-house digital blackout of eight hundred voters. "
        "If twenty-nine owners truly believe perpetual residuals fail on Broadway math, let two consenting houses test it on April twenty-second and twenty-fifth instead of using a federal standstill to enforce a boycott.\""
    )

    script290 = "\n".join([
        "INT. 26 FEDERAL PLAZA - FMCS HEARING ROOM 14B - MORNING",
        "",
        "10:00 AM EDT / 3:00 PM BST. Fluorescent tubes hum over oak. Senior Federal Mediator RAYMOND MORALES (58, rolled sleeves, Bronx gravel) shuts Priya's UK binder before Julian, Greg, Priya, Martha, Alistair, and St. Mark's five leads facing Diane, Victor, and EVELYN CHO (52, charcoal suit).",
        "",
        "MORALES",
        f"""Save the Queen's Bench footnotes, Miss Subramanian; British judges do not sit in Foley Square, and I spent twenty years mediating subway strikes, not theatre reviews. Miss Kessler, state why twenty-nine houses need a federal standstill today. {sc("M", "person_or_agent", "npc_raymond_morales", 50, {"age": 58, "role": "fmcs_senior_federal_mediator", "location": "loc_fmcs_federal_plaza", "emotional": "flinty_unsentimental_federal_command"}, "Commissioner Raymond Morales opened FMCS Hearing Room 14B slicing straight past rhetoric on both sides")}""",
        "",
        "DIANE",
        "Multi-employer bargaining collapses if a visiting London producer breaks League discipline to sign uncapped perpetual streaming tails! Ask Evelyn Cho, who actually owns two mid-sized Broadway houses instead of lecturing from London grants!",
        "",
        "EVELYN CHO",
        f"""I dislike heavy lockouts, Commissioner. Still, my Astor and Mansfield Theatres carry a one-point-four-million weekly operating nut with zero charity endowment. If perpetual tails scare off co-producers before autumn, mid-sized straight plays vanish. {sc("M", "person_or_agent", "npc_evelyn_cho", 50, {"age": 52, "role": "independent_broadway_theatre_owner", "location": "loc_fmcs_federal_plaza", "emotional": "guarded_pragmatic_commercial_realism"}, "Independent 2-house League owner Evelyn Cho laid out genuine mid-sized Broadway cost pressures")}""",
        "",
        "MORALES",
        "Sharp point, Miss Cho. Mr. Finch, you signed League terms in January, then tore Miss Kessler's pledge in March. Why treat that as clean labor math instead of opportunism?",
        "",
        "ALISTAIR",
        f"""Because it IS commercial opportunism, Commissioner! My October twenty-eighth Clean-Glass print tripled Victor Chen's buyout across Europe while paying perpetual residuals. Diane is freezing Forty-Fifth Street to protect Hudson Stream's monopoly! {sc("M", "person_or_agent", "npc_alistair", 25, {"emotional": "formidable_april_10_coalition_resolve -> sharp_combative_mayfair_candor"}, "Alistair answered Morales with blunt commercial honesty over his European cinema math")}""",
        "",
        "GREG",
        "Plus federal antitrust exposure, Commissioner: Tab Four holds Diane's March twenty-fourth order suspending St. Mark's Tony voter screenings five minutes after Helen Brennan's ruling, alongside Victor's twenty-nine-house blackout!",
        "",
        "JULIAN",
        f"""Fair warning taken, Commissioner Morales: British judges do not sit in Foley Square, and nobody at this table is asking federal mediation to ignore Miss Cho's weekly payroll on her two houses. Look at the two exhibits sitting flat in front of you instead of speeches. Exhibit One is nineteen sworn Equity US Broadway performers, five from St. Mark at ninety-six-point-eight percent and fourteen from Cortlandt at ninety-six-point-two percent, proving audiences pay full price for Clean-Glass theatre without one flat buyout. Exhibit Two is Diane Kessler's March twenty-fourth Executive Board order locking St. Mark out of commercial Tony voter screenings five minutes after an independent eligibility ruling, paired with Victor Chen's twenty-nine-house digital blackout of eight hundred voters. If twenty-nine owners truly believe perpetual residuals fail on Broadway math, let two consenting houses test it on April twenty-second and twenty-fifth instead of using a federal standstill to enforce a boycott. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_fmcs_federal_plaza", "emotional": "serene_unburdened_april_10_focus -> razor_foley_square_precision"}, "Julian framed the FMCS hearing cleanly around 19 sworn actors, market proof, and Diane's Mar 24 boycott order")}""",
        "",
        "Morales taps Greg's Tab Four once with a chewed yellow pencil, eyes sliding coolly from Diane Kessler straight onto Victor Chen.",
        "",
        "MORALES",
        f"""Nobody captures a frame for forty-eight hours while I audit both books, AND Miss Kessler hands me every League email between March twenty-fourth and April fourth by Wednesday noon. Two-hour caucus recess; back at two-thirty. {sc("W", "group_or_faction", "grp_production_equity", 25, {"alert_level": "fmcs_48_hour_evidentiary_hold_and_league_email_audit_ordered"}, "Commissioner Morales imposed a 48-hour evidentiary hold and ordered disclosure of League emails from Mar 24 to Apr 4")}""",
    ])

    beat290 = {
        "turn_metadata": {
            "beat_id": 290,
            "scene_title": "Federal Plaza: Twenty-Nine Against Two",
            "location_id": "loc_fmcs_federal_plaza",
            "in_world_timestamp": "2028-04-10T14:00:00Z",
            "in_world_day_label": "Monday, Apr 10, 2028 - 10:00 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "65 minutes",
            "calendar_check": "Advances monotonically from Beat 289 (Mon Apr 10, 2028 12:55:00Z) to Mon Apr 10, 2028 14:00:00Z (10:00 AM EDT / 3:00 PM BST).",
            "why_cut_here": "Cuts right as Commissioner Morales refuses instant victory to either side, ordering a 48-hour capture hold and demanding Diane Kessler's Mar 24 - Apr 4 League emails.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Diane Kessler and Evelyn Cho want an immediate federal standstill from Commissioner Morales while Julian, Greg, Priya, and Alistair want clearance to capture on Apr 22 and Apr 25",
                    "what_if_they_fail": "An immediate federal freeze kills both Broadway Clean-Glass captures through autumn while Victor Chen's 29-house voter blackout locks out Tony voters",
                    "why_now": "Mon Apr 10 10:00 AM FMCS Multi-Employer Impasse hearing docketed by 29 Broadway League houses",
                },
                "value_charge_flip": "legal_momentum: polarized_standoff -> forced_federal_discovery",
                "active_opposition_and_clock": "48-hour federal evidentiary hold + Wed noon email audit + 800 Tony voters facing Victor Chen's portal launch",
                "someone_behaves_badly": "Morales slices curtly through Priya's British citations and grills Alistair as a commercial opportunist, refusing any polite deference.",
            },
            "core_problem": "Genuine mid-sized Broadway commercial vulnerability (Evelyn Cho's $1.4M weekly nut) sits tangled inside Diane Kessler's retaliatory voter boycott.",
            "pressure_and_dilemma": "Can St. Mark prove Clean-Glass survives real commercial Broadway accounting without charity grants while exposing Diane's Sherman Act boycott?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work-hour federal hearing; Simone sits steady beside her four peers."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "St. Mark's 96.8% open ledger stands as live empirical proof before Morales."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five equal leads sit sworn in Room 14B beside Cortlandt's 14 affidavits."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Two-house Shubert Alley front defends Broadway perpetual residuals live before FMCS."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Nadia Patel and Devon Brooks run The Open House independently uptown while Julian fights downtown."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Uptown Act Two prep proceeds on schedule with zero founder contact."},
                {"trigger_id": "trg_shubert_alley_clean_glass_showdown", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_nadia_patel", "npc_devon_brooks", "npc_tessa", "npc_naomi"], "interaction_or_collision": "FMCS opening session triggers a 48-hour evidentiary freeze and League email disclosure order."},
            ],
            "who_knows_what": {
                "npc_raymond_morales": {
                    "knows": ["St. Mark sits at 96.8% and Cortlandt at 96.2%", "19 sworn Broadway actors back Clean-Glass", "Diane Kessler suspended St. Mark from Tony voter screenings five minutes after Helen Brennan's 9-3 ruling", "Evelyn Cho carries real $1.4M weekly payroll exposure"],
                    "falsely_believes": ["Diane Kessler's Mar 24 - Apr 4 emails will show cautious legal language rather than direct coordination with Victor Chen"],
                    "hides": ["Sharp annoyance smelling a concerted commercial boycott dressed up as multi-employer labor law"],
                    "must_not_know": ["That Victor Chen is launching an automated 800-voter home-streaming portal blast during lunch recess"],
                    "nested_tom": ["Morales believes Evelyn Cho is already uneasy about standing beside Diane Kessler's boycott"],
                },
                "npc_evelyn_cho": {
                    "knows": ["Greg Okafor has a live Sherman Act boycott exhibit tied to Mar 24", "Morales just ordered League emails disclosed by Wednesday noon", "Alistair Finch claims European Clean-Glass tripled flat buyouts"],
                    "falsely_believes": ["St. Mark only survives because Royal Court or London charity grants cushion its books"],
                    "hides": ["Real dread that Diane Kessler never briefed independent owners on Sherman Act treble-damages exposure"],
                    "must_not_know": ["That Sir Malcolm's Schedule B charity wall already proved zero UK subsidy crosses into St. Mark"],
                    "nested_tom": ["Evelyn believes Julian and Martha might actually show her raw Broadway accounting if she asks privately"],
                },
            },
            "cause_and_effect": "Beat 289 launched the Broadway coalition downtown to Foley Square -> Because Diane brought pragmatic independent owner Evelyn Cho while Julian paired 19 sworn actors with Greg's Mar 24 boycott exhibit, Morales refuses a rubber-stamp freeze and orders a 48-hour hold plus League email disclosure -> Irreversible consequence: Both commercial math and Diane's boycott emails enter federal scrutiny, opening a narrow wedge with Evelyn Cho.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_raymond_morales",
                    "obvious_cliche_reaction": "Applauds the noble independent artists and immediately strikes down the evil corporate League.",
                    "original_chosen_reaction": "Cuts off British citations coldly, grills Alistair as an opportunist, respects Evelyn Cho's $1.4M payroll math, and orders a hard 48-hour freeze plus document audit.",
                    "new_light_reframe": "Turns federal mediation into a genuine institutional crucible with teeth on both sides.",
                    "voice_fingerprint_check": "Dry, blue-collar Bronx federal mediator cadence belongs solely to Raymond Morales.",
                },
                {
                    "character_id": "npc_evelyn_cho",
                    "obvious_cliche_reaction": "Parrots Diane Kessler's talking points like a cartoon billionaire.",
                    "original_chosen_reaction": "Admits aloud she dislikes heavy-handed lockouts while laying out the honest $1.4M weekly math keeping her awake.",
                    "new_light_reframe": "Creates a credible swing constituency inside Diane Kessler's 29-house wall.",
                    "voice_fingerprint_check": "Crisp, practical mid-sized Broadway operator tone belongs uniquely to Evelyn Cho.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Instant recognition spotting the tiny hairline crack between Evelyn Cho's practical payroll fear and Diane Kessler's ideological wall.",
                    "whole_life_pressure": "Five leads must be back uptown on West 44th Street by 1:30 PM so Act Two table work stays on schedule.",
                    "sensory_perceptions": {
                        "sight": "Evelyn Cho's pen pausing when Greg read the Sherman Act boycott date aloud.",
                        "hearing": "Commissioner Morales tapping his yellow pencil twice against Tab Four.",
                        "touch_and_kinesthetics": "Cool scratched oak beneath his flat palms.",
                        "smell": "Federal floor polish and raincoats.",
                        "taste": "Dry tap water from a paper cone.",
                    },
                    "triggered_memories": ["Beat 232 spotting the single legal seam in Mr. Justice Henderson's Rolls Building courtroom."],
                    "emotions": {"surface_emotion": "razor_foley_square_precision", "hidden_underlying_emotion": "alert_respect_for_morales_refusing_theater_from_either_side"},
                    "needs": ["Keep Alistair steady during recess and test whether Evelyn Cho will inspect St. Mark's real Broadway math"],
                    "intentions": "Step into the caucus corridor during recess and watch how Diane and Victor react to Morales's email order.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_evelyn_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Growing stomach knot realizing Diane Kessler's March 24 voter-screening order could expose her two family-owned theatres to federal antitrust liability.",
                    "whole_life_pressure": "Her Astor Theatre's spring musical just entered preview tech with an eight-million-dollar nut.",
                    "sensory_perceptions": {
                        "sight": "Diane Kessler's mouth tightening a fraction when Morales demanded Mar 24 emails.",
                        "hearing": "Alistair Finch laughing dryly about tripling flat buyouts in Europe.",
                        "touch_and_kinesthetics": "Cold leather folder gripped tight across her lap.",
                        "smell": "Stale corridor coffee.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Two League owners whispering in the elevator that Diane pushed too hard on March 24."],
                    "emotions": {"surface_emotion": "guarded_pragmatic_commercial_realism", "hidden_underlying_emotion": "rising_alarm_over_diane_antitrust_exposure"},
                    "needs": ["Verify whether Broadway Clean-Glass residuals can actually run on unsubsidized commercial books"],
                    "intentions": "Catch Julian or Priya quietly near the elevators during recess before Diane steers the next session.",
                    "internal_monologue": "Diane told our board March twenty-fourth was routine League governance. If Morales sees emails tying voter screenings to Victor Chen's deal, my two houses bleed treble damages.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp Lake Michigan focus double-checking Music Box Theatre's Tuesday night projection test for Midwest Tony voters.",
                    "whole_life_pressure": "Her Chicago storefront box office just added two Sunday matinees for May.",
                    "sensory_perceptions": {"sight": "Clive Henshaw's uncompressed test bars locking green on Music Box's screen.", "hearing": "Midwest Tony voters emailing RSVP confirmations by the dozen.", "touch_and_kinesthetics": "Chalk dust on her fingers from morning call.", "smell": "Popcorn oil and April lake breeze.", "taste": "Hot black tea."},
                    "triggered_memories": ["Beat 249 watching Callum's chair glide from Row Seven of this exact Music Box."],
                    "emotions": {"surface_emotion": "crisp_chicago_readiness", "hidden_underlying_emotion": "fierce_loyalty_backing_st_mark_from_lake_michigan"},
                    "needs": ["Pack Music Box tomorrow cleanly for Midwest Tony voters"],
                    "intentions": "Confirm final Midwest voter RSVP tally to Martha before St. Mark's afternoon caucus wraps.",
                    "internal_monologue": "One hundred forty-eight Midwest voters already confirmed for tomorrow night. Let Victor Chen try locking out Illinois.",
                    "offscreen_activity": "Completes final uncompressed dark-fiber projection check at Chicago's Music Box Theatre with Clive's engineer.",
                },
            ],
        },
        "screenplay_beat": {"script": script290},
        "player_handoff": {
            "active_dilemma": "Commissioner Morales imposed a 48-hour capture hold and demanded Diane Kessler's March 24 League emails; recess opens with Victor Chen preparing a brutal counter-strike and Evelyn Cho wavering in the hall.",
            "prompt": "Step forward to 2:30 PM EDT in the 26 Federal Plaza corridor and caucus room as Victor Chen unveils Hudson Stream's 800-voter home-portal blast, Alistair snaps under pressure, and Evelyn Cho corners you by the elevators.",
        },
    }

    # =========================================================================
    # BEAT 291: Mon Apr 10, 2028 - 18:30:00Z (2:30 PM EDT / 7:30 PM BST)
    # 26 Federal Plaza Corridor & Caucus Room.
    # Counter-strike! Victor Chen blasts all 800 Tony voters with free HD home
    # streaming access for all 29 League shows starting tomorrow - mocking
    # St. Mark's 3-city live/cinema blitz because LA/SF/Boston/Texas voters
    # cannot drive to Chicago! Alistair Finch snaps ice-cold at Martha & Julian
    # over Hargrave's Tony exposure. Evelyn Cho privately corners Julian & Priya
    # by the elevators asking if Clean-Glass survives real Broadway accounting.
    # =========================================================================
    p291 = (
        "Four and a half hours later at two-thirty PM EDT in the stark marble corridor outside Hearing Room 14B right before afternoon caucus reconvenes, "
        "after our five leads headed back uptown for Nadia and Devon's Act Two table read, Victor Chen strolls past Martha, Alistair Finch, Greg Okafor, Priya Subramanian, "
        "and me tapping a glowing tablet showing Hudson Stream's newly launched free home-streaming portal hitting all eight hundred Tony voters for every one of Diane's twenty-nine League shows. "
        "When Alistair snaps ice-cold at Martha and me inside our caucus alcove that Cortlandt's Hargrave cannot afford losing West Coast Tony voters while Morales drags a forty-eight-hour freeze across our calendar, "
        "and minutes later independent two-house owner Evelyn Cho steps quietly beside Priya and me by the brass elevators admitting six League owners are rattled by Sherman Act exposure yet demanding honest proof that perpetual residuals survive Broadway's weekly nut, "
        "I answer Alistair's heat first and Evelyn's sharp arithmetic second without sugarcoating either one: "
        "\"Save the panic for Wednesday, Alistair; you knew Victor owned digital distribution the day you tore Diane's pledge in half, and our three cities already locked over six hundred Tony voters by tomorrow night while Clive tests LA and San Francisco arthouse screens for the rest. "
        "Now hear me straight, Miss Cho: nobody asks you to bet the Astor and Mansfield Theatres on London speeches. Come to St. Mark's mezzanine Wednesday at eleven-fifteen with your own theatrical accountant, inspect our unsubsidized Broadway books beside Ewan MacAllister and Clive Henshaw, and tell Greg Okafor what recoupment-indexed residual floor keeps mid-sized houses alive without flat buyouts. "
        "If our numbers bleed, walk back into Diane's column cleanly.\""
    )

    script291 = "\n".join([
        "INT. 26 FEDERAL PLAZA - CORRIDOR & CAUCUS ALCOVE - AFTERNOON",
        "",
        "2:30 PM EDT / 7:30 PM BST. Rain streaks high downtown glass. Victor Chen pauses smugly before Julian, Martha, Alistair, Greg, and Priya holding a glowing tablet displaying Hudson Stream's live 29-house Tony Voter Home Portal.",
        "",
        "VICTOR",
        f"""Thought you should see what hit eight hundred Tony voter inboxes at one-fifteen, Martha: instant free 4K home streaming for all twenty-nine League shows starting tomorrow morning! Charming effort flying Naomi Delgado's flag in Chicago, yet voters in Los Angeles, Boston, and Seattle watch on their living-room sofas instead of driving through April rain to Southport Avenue! {sc("W", "group_or_faction", "grp_production_equity", 25, {"external_stance": "victor_chen_launched_29_house_4k_home_tony_voter_portal_targeting_800_voters"}, "Victor Chen launched Hudson Stream's free 4K home portal for all 29 League shows to starve St. Mark's 3-city screenings")}""",
        "",
        "Victor glides back toward Diane Kessler's room. Inside the narrow caucus alcove, Alistair Finch spins sharply onto Martha and Julian, Mayfair charm dropping straight to frost.",
        "",
        "ALISTAIR",
        f"""Splendid news, Martha! While Morales locks us in forty-eight hours of federal molasses, Victor Chen just parked twenty-nine rival shows on every California voter's couch! I did NOT break twenty-nine Broadway landlords so Hargrave could miss Tony nominations because West Coast voters could not catch a Chicago matinee! Fix your West Coast reach or Mayfair reconsiders how long this alliance runs! {sc("M", "person_or_agent", "npc_alistair", 25, {"emotional": "sharp_combative_mayfair_candor -> frosty_impatient_coalition_friction"}, "Alistair snapped sharply at Martha and Julian over losing West Coast Tony voters to Victor's home portal")}""",
        "",
        "MARTHA",
        "Lower your voice in a federal hallway, Alistair! NYC, Chicago, and London already hit six hundred fifty-two confirmed RSVPs for tomorrow, and Clive is ringing LA and San Francisco independent cinemas right now!",
        "",
        "Down by the brass elevator bank ten paces away, Evelyn Cho pauses quietly beside Priya Subramanian, glancing back once toward Diane Kessler's closed door.",
        "",
        "EVELYN CHO",
        f"""Two minutes off the record, Miss Subramanian and Mr. Kaczmarek. Six mid-sized owners inside Diane's room went pale when Morales ordered March twenty-fourth emails disclosed; nobody wants Sherman Act treble damages on their mortgage. Yet hear me plain: I still will not sign blank perpetual residuals that bankrupt a one-point-four-million Broadway week. Can your open ledger actually survive unsubsidized commercial math? {sc("M", "person_or_agent", "npc_evelyn_cho", 25, {"emotional": "guarded_pragmatic_commercial_realism -> razor_probing_breakaway_interest", "knowledge_gained": "Confirmed six mid-sized League owners fear Sherman Act treble damages from Diane's Mar 24 emails"}, "Evelyn Cho privately tested whether Clean-Glass residuals survive commercial Broadway books")}""",
        "",
        "PRIYA",
        "Zero London charity pennies cross into St. Mark under Schedule B, Miss Cho; bring your own accountant and verify every Broadway dollar line by line.",
        "",
        "JULIAN",
        f"""Save the panic for Wednesday, Alistair; you knew Victor owned digital distribution the day you tore Diane's pledge in half, and our three cities already locked over six hundred Tony voters by tomorrow night while Clive tests LA and San Francisco arthouse screens for the rest. Now hear me straight, Miss Cho: nobody asks you to bet the Astor and Mansfield Theatres on London speeches. Come to St. Mark's mezzanine Wednesday at eleven-fifteen with your own theatrical accountant, inspect our unsubsidized Broadway books beside Ewan MacAllister and Clive Henshaw, and tell Greg Okafor what recoupment-indexed residual floor keeps mid-sized houses alive without flat buyouts. If our numbers bleed, walk back into Diane's column cleanly. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "razor_foley_square_precision -> disciplined_coalition_stewardship"}, "Julian checked Alistair's heat cleanly and invited Evelyn Cho's accountant onto St. Mark's open Broadway ledger")}""",
        "",
        "EVELYN CHO",
        "Eleven-fifteen Wednesday at St. Mark with my own CPA, zero press in the lobby. If the numbers actually hold, Diane Kessler loses more than Cortlandt before Thursday.",
    ])

    beat291 = {
        "turn_metadata": {
            "beat_id": 291,
            "scene_title": "The Counter-Strike in the Corridor",
            "location_id": "loc_fmcs_federal_plaza",
            "in_world_timestamp": "2028-04-10T18:30:00Z",
            "in_world_day_label": "Monday, Apr 10, 2028 - 2:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 30 minutes",
            "calendar_check": "Advances monotonically from Beat 290 (Mon Apr 10, 2028 14:00:00Z) to Mon Apr 10, 2028 18:30:00Z (2:30 PM EDT / 7:30 PM BST).",
            "why_cut_here": "Cuts right as Evelyn Cho agrees to bring her own CPA to St. Mark Wednesday morning while Victor Chen's 4K home portal puts real pressure on West Coast Tony voters and strains Alistair's patience.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Victor Chen wants to starve St. Mark and Cortlandt of out-of-town Tony voters via couch convenience while Julian wants Evelyn Cho to verify Clean-Glass math independently",
                    "what_if_they_fail": "Alistair cracks under Tony exposure and Diane holds all 29 League houses tight through Wednesday",
                    "why_now": "Victor launched the 4K portal at 1:15 PM right during FMCS recess while Morales's 48-hour email clock ticks",
                },
                "value_charge_flip": "coalition_cohesion: united_front -> strained_ally_plus_new_wedge",
                "active_opposition_and_clock": "Victor's 4K home voter portal live tomorrow morning + Alistair's frayed patience + Wed 11:15 AM CPA audit",
                "someone_behaves_badly": "Victor gloats openly over couch convenience in the corridor, and Alistair snaps frostily at Martha and Julian threatening to reconsider their alliance.",
            },
            "core_problem": "Winning on pure live craft still collides with modern home-streaming convenience across 800 nationwide Tony voters.",
            "pressure_and_dilemma": "Can St. Mark satisfy a skeptical commercial CPA like Evelyn Cho's without conceding Victor Chen's 36-month sunset buyout?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Simone is back uptown in Day One Act Two table work under Nadia and Devon."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Open-ledger transparency becomes the exact wedge inviting Evelyn Cho's CPA inside St. Mark."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Five leads face Victor's 4K home portal competing for 148 West Coast/Sun Belt Tony voters."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Alistair's self-interested impatience tests coalition durability under real Tony-season pressure."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Julian remains downtown fighting League politics while Nadia and Devon lead Act Two completely unassisted."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Afternoon Act Two table work runs uptown without founder contact."},
                {"trigger_id": "trg_shubert_alley_clean_glass_showdown", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_nadia_patel", "npc_devon_brooks", "npc_tessa", "npc_naomi"], "interaction_or_collision": "Victor Chen escalates the voter war with 4K home streaming while Evelyn Cho opens a potential crack in Diane's 29-house wall."},
            ],
            "who_knows_what": {
                "npc_alistair": {
                    "knows": ["Victor launched a 29-house 4K home Tony voter portal at 1:15 PM", "St. Mark's 3 cities hold 652 confirmed RSVPs for tomorrow", "Evelyn Cho is coming to St. Mark Wednesday at 11:15 AM with her CPA"],
                    "falsely_believes": ["Evelyn Cho is merely fishing for commercial intelligence to hand back to Diane Kessler"],
                    "hides": ["Genuine sting realizing his own Hargrave Tony campaign depends partly on Martha's independent screening reach"],
                    "must_not_know": ["That six mid-sized League owners are already ready to break from Diane if St. Mark's Broadway CPA numbers hold"],
                    "nested_tom": ["Alistair believes Julian stayed cool solely because he knows Cortlandt has nowhere else to go"],
                },
                "npc_victor_chen": {
                    "knows": ["His 4K home portal hit 800 voter inboxes at 1:15 PM", "St. Mark has zero home-streaming partner to match LA and Seattle couches"],
                    "falsely_believes": ["Evelyn Cho stayed strictly loyal inside Diane's caucus room during recess"],
                    "hides": ["Quiet satisfaction watching Alistair Finch's color tighten when he mentioned California sofas"],
                    "must_not_know": ["That Evelyn Cho just booked an 11:15 AM Wednesday CPA audit at St. Mark behind Diane's back"],
                    "nested_tom": ["Victor believes Martha's three-city blitz will look quaint once Tony hospitality complaints hit Helen Brennan tomorrow"],
                },
            },
            "cause_and_effect": "Beat 290's email disclosure order put Diane's caucus on edge -> Because Victor Chen retaliated with a 29-house 4K home voter portal that rattled Alistair while six League owners panicked over Sherman Act liability, Evelyn Cho privately agrees to bring her CPA to St. Mark Wednesday -> Irreversible consequence: Wednesday's open-ledger audit can crack Diane's 29-house wall from inside, provided St. Mark's commercial numbers survive real scrutiny.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Stands nobly shoulder-to-shoulder with Julian proclaiming art triumphs over streaming.",
                    "original_chosen_reaction": "Snaps ice-cold at Martha and Julian the instant Hargrave's West Coast Tony voters face couch competition.",
                    "new_light_reframe": "Keeps Alistair sharply true to his Mayfair self-interest rather than turning him into a loyal sidekick.",
                    "voice_fingerprint_check": "Acidic, bottom-line West End commercial pressure belongs strictly to Alistair Finch.",
                },
                {
                    "character_id": "npc_victor_chen",
                    "obvious_cliche_reaction": "Threatens illegal retaliation in a loud corridor confrontation.",
                    "original_chosen_reaction": "Casually flashes a completely legal 4K convenience weapon that hits the actual weak spot of St. Mark's three-city strategy.",
                    "new_light_reframe": "Elevates opposition from mustache-twirling villainy to genuine modern distribution asymmetry.",
                    "voice_fingerprint_check": "Sleek tech-platform pragmatism belongs uniquely to Victor Chen.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet steadiness realizing he no longer tries to flatter allies or bully rivals; plain math does the cutting.",
                    "whole_life_pressure": "Afternoon FMCS procedural wrap runs until five, leaving him four hours before Grove Street.",
                    "sensory_perceptions": {
                        "sight": "Evelyn Cho glancing once toward Diane's closed oak door before naming eleven-fifteen.",
                        "hearing": "Alistair's brisk heel taps cooling off down the marble hall.",
                        "touch_and_kinesthetics": "Warm brass of Beat 64's key resting alone in his pocket.",
                        "smell": "Wet wool and federal radiator dust.",
                        "taste": "Stale corridor coffee.",
                    },
                    "triggered_memories": ["Beat 146 sitting across Royal Court's oak letting Graham Whitaker verify charity math without adjectives."],
                    "emotions": {"surface_emotion": "disciplined_coalition_stewardship", "hidden_underlying_emotion": "sharp_quiet_hope_seeing_six_owners_wobble"},
                    "needs": ["Keep St. Mark's books spotless for Wednesday's CPA audit and leave Federal Plaza outside Grove Street tonight"],
                    "intentions": "Finish afternoon procedural filings with Greg and Priya, then head home to Simone.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline racing from Victor's 4K portal straight into fierce producer focus preparing Wednesday's CPA binders.",
                    "whole_life_pressure": "St. Mark's Tuesday live Tony voter screening needs 400 clean seats verified without a single hospitality violation.",
                    "sensory_perceptions": {
                        "sight": "Clive Henshaw's incoming text listing two independent arthouse contacts in Los Angeles and San Francisco.",
                        "hearing": "Evelyn Cho saying zero press in the lobby.",
                        "touch_and_kinesthetics": "Thumb hovering over her box-office accounting app.",
                        "smell": "Rainwater drying on marble.",
                        "taste": "Peppermint lozenge.",
                    },
                    "triggered_memories": ["Beat 275 handing Nadia Osei raw 89.6% numbers instead of hiding behind spin."],
                    "emotions": {"surface_emotion": "combative_producer_grit", "hidden_underlying_emotion": "genuine_thrill_getting_a_shot_at_splitting_diane_wall"},
                    "needs": ["Assemble unvarnished Broadway P&L sheets for Evelyn Cho's CPA by Wednesday morning"],
                    "intentions": "Call St. Mark's general manager immediately after recess to pull audited Week 1-5 Broadway spreadsheets.",
                    "internal_monologue": "If Evelyn Cho brings six owners across the aisle, Diane Kessler's 29-house wall cracks before Morales even signs his order.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Creative electric fatigue coming off Nadia and Devon's blistering first Act Two read of The Open House.",
                    "whole_life_pressure": "Monday dark night gives her the entire evening free off Forty-Fourth Street ahead of Tuesday's 400-voter live Homecoming show.",
                    "sensory_perceptions": {"sight": "Daniel's yellow Act Two pages spread across St. Mark's table beside Callum's chair.", "hearing": "Nadia and Devon debating Act Two's brick-wall door reveal without once mentioning Julian.", "touch_and_kinesthetics": "Pencil callous warming against her middle finger.", "smell": "Fresh pine and ginger tea.", "taste": "Warm honey lemon."},
                    "triggered_memories": ["Beat 283 Julian telling her his head was humming with something brand-new to write from scratch."],
                    "emotions": {"surface_emotion": "energized_ensemble_flow", "hidden_underlying_emotion": "quiet_anticipation_for_monday_dark_night_on_grove_street"},
                    "needs": ["Unwind after Day One table work and meet Julian unarmored tonight"],
                    "intentions": "Walk down to Grove Street ahead of Julian and put fresh kettle water on before dark.",
                    "internal_monologue": "Nadia and Devon ran three hours of Act Two without a single backward glance, and Monday night is dark on Forty-Fourth Street. Finally an evening with zero curtain clock.",
                    "offscreen_activity": "Wraps Day One Act Two table work of The Open House cleanly at 4:30 PM under Nadia Patel and Devon Brooks and walks home to Grove Street.",
                },
            ],
        },
        "screenplay_beat": {"script": script291},
        "player_handoff": {
            "active_dilemma": "FMCS afternoon caucus closes under a 48-hour hold, Victor Chen's 4K home portal targets West Coast Tony voters, and Evelyn Cho arrives Wednesday with her CPA; Monday dark night awaits on Grove Street.",
            "prompt": "Step forward to 10:20 PM EDT inside Simone's Grove Street walk-up under trg_offstage_parity_vow, where four handwritten pages wait on a plain yellow legal pad beside Beat 64's brass key.",
        },
    }

    # =========================================================================
    # BEAT 292: Tue Apr 11, 2028 - 02:20:00Z (Mon Apr 10, 10:20 PM EDT)
    # Simone's 4th-Floor Grove Street Walk-Up, West Village.
    # EARNED GROVE STREET PARITY - INTIMACY SEQUENCE #1
    # (50% non-graphic soft-erotic adult prose / 50% crisp HBO fade-to-black!)
    # Both phones dark beside Beat 64's lone brass key in stoneware dish.
    # Simone spots Julian's plain yellow legal pad holding his first 4 raw
    # handwritten pages started at dawn. Under trg_offstage_parity_vow Julian
    # drops all cool armor and admits writing blank pages scares him more than
    # Diane Kessler because nobody asked for them and they might be terrible.
    # =========================================================================
    p292 = (
        "Seven hours and fifty minutes later on Monday dark night, April 10, at ten-twenty PM EDT inside Simone's fourth-floor Grove Street walk-up, "
        "I switch both our phones completely dark beside Beat Sixty-Four's lone brass key in the stoneware dish under one low amber lamp while spring rain clears off West Village brick. "
        "Seeing Simone glance calmly from the quiet oak table, where a plain yellow legal pad holds the first four penciled pages I started writing at six this morning, straight into my eyes under our Offstage Parity Rule, "
        "I do not brush the pad aside or reach for cool federal talk and tell her the rawest truth left in my chest: "
        "\"Both phones dark beside Beat Sixty-Four's key, zero Federal Plaza or Victor Chen crossing that latch tonight. "
        "Since our rule catches every polite dodge before it leaves my mouth, take the honest truth about those four penciled pages on your table, Simone: walking out of St. Mark this morning while Devon caught Daniel's script and Nadia locked my old office door felt cleaner than I ever dreamed. "
        "Then I sat down with a blank legal pad at dawn and realized starting from zero with nobody asking me for a single word scares me twice as hard as Diane Kessler ever did, because those four pages might turn out flat and terrible. "
        "Now leave the yellow pad on the table and come close to me.\""
    )

    script292 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - NIGHT",
        "",
        "10:20 PM EDT / 3:20 AM BST (Tue Apr 11). Rain fades to silver mist over West Village rooftops. One warm reading lamp glows over Beat 64's lone brass key in the stoneware dish, two dark phones, and a plain yellow legal pad with four penciled pages. Simone turns from the table in a soft moss-green silk slip dress.",
        "",
        "SIMONE",
        f"""Four penciled pages before eight AM on the morning Nadia lifted your old steel key off Claire's hook, Julian. Do not slide your sleeve over that yellow pad like a shy undergrad; remember our rule inside this door. {sc("M", "person_or_agent", "npc_simone", 25, {"location": "loc_simone_apartment", "emotional": "unguarded_post_midtown_closeness -> warm_perceptive_grove_street_tenderness"}, "Simone noticed Julian's first four handwritten pages and invoked Offstage Parity gently")}""",
        "",
        "JULIAN",
        f"""Both phones dark beside Beat Sixty-Four's key, zero Federal Plaza or Victor Chen crossing that latch tonight. Since our rule catches every polite dodge before it leaves my mouth, take the honest truth about those four penciled pages on your table, Simone: walking out of St. Mark this morning while Devon caught Daniel's script and Nadia locked my old office door felt cleaner than I ever dreamed. Then I sat down with a blank legal pad at dawn and realized starting from zero with nobody asking me for a single word scares me twice as hard as Diane Kessler ever did, because those four pages might turn out flat and terrible. Now leave the yellow pad on the table and come close to me. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_simone_apartment", "emotional": "disciplined_coalition_stewardship -> unarmored_beginner_vulnerability"}, "Julian admitted his honest fear of writing blank pages from scratch under Offstage Parity")} {sc("N", "rule_or_effect", "trg_offstage_parity_vow", 25, {"activation_status": "firing", "intensity_level": "grove_street_blank_legal_pad_unarmored_intimacy"}, "Offstage Parity Rule fired cleanly on Grove Street dark night", trigger_id="trg_offstage_parity_vow")}""",
        "",
        "Simone exhales one quiet, luminous laugh, crossing worn oak boards straight into his warmth as both palms lift gently along his chilled jawline.",
        "",
        "SIMONE",
        "Let them be terrible on page four, Julian. You spent ten years terrified of looking clumsy in public, and look what happened the morning you finally let yourself be a beginner again: you stood taller than any man in that courtroom. Leave those four pages sleeping by the lamp and kiss me slow.",
        "",
        "Her lips part warm beneath his deep, unhurried kiss as Julian's palms glide gently down smooth moss silk along her waist and lower back, drawing her flush against his chest in the quiet amber glow.",
        "",
        "SIMONE",
        "Stay slow right here, Julian. Let me feel your mouth warm along my neck and your hands steady against me while West Village goes quiet outside. Zero hurry tonight.",
        "",
        "His lips trace softly from the corner of her mouth along her heated jaw to the quiet pulse below her ear and across her smooth collarbone. Her fingertips slip open the buttons of his dark linen shirt, gliding warm over his chest as unhurried breath mingles close beside the lamp.",
        "",
        "SIMONE",
        f"""Right there. No federal clerks, no yellow pads, just your warmth against mine until sunrise wakes up. Come inside with me now. {sc("M", "person_or_agent", "npc_simone", 25, {"emotional": "warm_perceptive_grove_street_tenderness -> deeply_grounded_intimate_devotion"}, "Simone met Julian in complete unhurried adult parity on Grove Street")}""",
        "",
        "Warm palms ease the slender silk strap softly off her shoulder, skin meeting heated skin without rush as she kisses him deep once more beside the bedroom arch and clicks the amber lamp dark.",
        "",
        "FADE TO BLACK.",
    ])

    beat292 = {
        "turn_metadata": {
            "beat_id": 292,
            "scene_title": "Blank Legal Pad on Grove Street",
            "location_id": "loc_simone_apartment",
            "in_world_timestamp": "2028-04-11T02:20:00Z",
            "in_world_day_label": "Monday, Apr 10, 2028 - 10:20 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 50 minutes",
            "calendar_check": "Advances monotonically from Beat 291 (Mon Apr 10, 2028 18:30:00Z) to Tue Apr 11, 2028 02:20:00Z (Mon Apr 10, 10:20 PM EDT / Tue 3:20 AM BST).",
            "why_cut_here": "Cuts cleanly on crisp HBO fade-to-black after unarmored emotional parity and warm consensual adult intimacy ahead of Tuesday's three-city voter screenings.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Simone wants Julian to admit what writing four raw pages on a blank legal pad actually stirs inside him without cool armor",
                    "what_if_they_fail": "Julian retreats back into polished strategist composure, breaching trg_offstage_parity_vow",
                    "why_now": "Night of April 10 after surrendering his office key to active use and confronting Diane Kessler at Foley Square",
                },
                "value_charge_flip": "identity_post_succession: hidden_beginner_fear -> unarmored_shared_freedom",
                "active_opposition_and_clock": "Tomorrow's three-city independent Tony voter screenings and Wednesday's FMCS email audit wait past sunrise",
                "someone_behaves_badly": None,
            },
            "core_problem": "Giving up a director's throne frees creative hunger yet exposes the raw terror of starting from zero without guaranteed mastery.",
            "pressure_and_dilemma": "Can Julian stand unguarded as a beginner in front of the woman who once saw him hide behind brass?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "firing", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Fires cleanly with both phones dark beside Beat 64's lone brass key and full adult parity honored."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Left strictly outside Grove Street's deadbolt until morning."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Monday dark night; stage parity rests off-duty."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Foley Square pauses until Tuesday screening launch."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Julian's blank legal pad quietly confirms his life and craft are expanding beyond the old directing chair."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "suppressed_by_context", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Day One closed cleanly offstage without founder interference."},
                {"trigger_id": "trg_shubert_alley_clean_glass_showdown", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_nadia_patel", "npc_devon_brooks", "npc_tessa", "npc_naomi"], "interaction_or_collision": "Held outside Grove Street until Tuesday's three-city voter blitz."},
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": ["Julian began writing four fresh penciled pages from scratch on a yellow legal pad at dawn", "He feels genuinely scared of looking clumsy as a beginner yet completely free of his surrendered steel key"],
                    "falsely_believes": ["Tuesday's three-city voter screenings will run without any procedural interference from Victor Chen"],
                    "hides": ["Quiet, radiant tenderness watching Julian outgrow every old shell he carried in November 2026"],
                    "must_not_know": ["That Victor Chen's PR team is already preparing a Tony hospitality-rule complaint against St. Mark's live voter screenings for tomorrow afternoon"],
                    "nested_tom": ["Simone believes Julian is finally ready to build a future that is not powered by crisis"],
                },
            },
            "cause_and_effect": "Beat 289 freed Julian's steel key and Beat 291 ended a bruising Foley Square day -> Because Simone spots his four penciled pages and invokes Offstage Parity gently, Julian drops his last mastery armor and shares genuine unhurried intimacy -> Irreversible consequence: Julian's new writing identity takes real root beside Simone without competing with Nadia and Devon's floor.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Immediately demands to read his four pages and declares him a genius writer.",
                    "original_chosen_reaction": "Tells him to let page four be terrible and leaves the yellow pad untouched by the lamp so he stays free to be a beginner.",
                    "new_light_reframe": "Protects genuine adult parity and creative space rather than turning writing into another performance test.",
                    "voice_fingerprint_check": "Dry, warm, psychologically clear West Village voice belongs unmistakably to Simone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical exhale letting both Foley Square and beginner self-consciousness melt away inside unhurried adult closeness.",
                    "whole_life_pressure": "Three-city Tony voter screenings launch tomorrow afternoon across London, Chicago, and West 44th Street.",
                    "sensory_perceptions": {
                        "sight": "Amber reading light catching Simone's dark eyes and moss-green silk beside Beat 64's brass key.",
                        "hearing": "Soft West Village street hush outside the glass.",
                        "touch_and_kinesthetics": "Warmth of Simone's palms along his jaw and smooth silk beneath his hands.",
                        "smell": "Rain-cooled brick and warm cedar.",
                        "taste": "Warm lips and quiet breath.",
                    },
                    "triggered_memories": ["Beat 64 Simone placing the ordinary Grove Street spare key in his palm on white spike tape."],
                    "emotions": {"surface_emotion": "unarmored_beginner_vulnerability", "hidden_underlying_emotion": "profound_settled_belonging"},
                    "needs": ["Stay fully present inside unhurried parity without a single clock in the room"],
                    "intentions": "Step away from the yellow pad and follow Simone into the quiet bedroom.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Deep contentment feeling Julian's shoulders loosen completely without an office key or brass lighter anywhere in his coat.",
                    "whole_life_pressure": "Day Two of The Open House plus Tuesday evening's 400-voter live Homecoming show start tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Julian's dark eyes completely unmasked in low amber light.",
                        "hearing": "His steady breathing beside her throat.",
                        "touch_and_kinesthetics": "Warmth of his mouth along her jaw and collarbone.",
                        "smell": "Clean cotton and night air.",
                        "taste": "Soft warmth on her lips.",
                    },
                    "triggered_memories": ["Beat 22 telling him men who only feel alive pulling strings never drop their coat at the door."],
                    "emotions": {"surface_emotion": "deeply_grounded_intimate_devotion", "hidden_underlying_emotion": "quiet_awe_watching_him_start_over_bravely"},
                    "needs": ["Keep this night wholly unhurried and off the Broadway clock"],
                    "intentions": "Draw Julian into the shadowed bedroom and click the amber lamp dark.",
                    "internal_monologue": "Four penciled pages, zero office key, and he actually let me see him scared of being clumsy. That is the man I want beside me when all these curtains close.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_victor_chen",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp satisfaction drafting an anonymous Tony Administration compliance tip accusing St. Mark's live screenings of violating voter hospitality limits.",
                    "whole_life_pressure": "Hudson Stream's Q2 board review expects 29-house Tony portal dominance.",
                    "sensory_perceptions": {"sight": "Early login metrics climbing on his Midtown office dashboard.", "hearing": "His PR strategist reading back the hospitality-rule language.", "touch_and_kinesthetics": "Cold glass desk beneath his wrist.", "smell": "Chilled office air.", "taste": "Sparkling water."},
                    "triggered_memories": ["Beat 287 Martha promising three independent cities would beat Hudson Stream without paying a nickel."],
                    "emotions": {"surface_emotion": "cool_executive_calculation", "hidden_underlying_emotion": "irritation_at_chicago_and_london_rsvp_numbers"},
                    "needs": ["Disrupt St. Mark's three-city voter blitz before Wednesday's FMCS reconvening"],
                    "intentions": "Deliver the hospitality compliance query to Helen Brennan's office first thing Tuesday morning.",
                    "internal_monologue": "Six hundred fifty RSVPs is too loud. Let Helen Brennan's compliance officer tie Martha up in paperwork before Wednesday noon.",
                    "offscreen_activity": "Coordinates a formal Tony hospitality-rule inquiry targeting St. Mark's three-city voter screenings to hit Helen Brennan's desk Tuesday.",
                },
            ],
        },
        "screenplay_beat": {"script": script292},
        "player_handoff": {
            "active_dilemma": "Dawn brings Tuesday's three-city independent Tony voter screening blitz across London, Chicago, and West 44th Street right as Victor Chen's 4K portal and compliance ambush go live.",
            "prompt": "Fade in Tuesday late afternoon, April 11, at 4:30 PM EDT inside St. Mark's rear booth linked live to Tessa Byrne in London and Naomi Delgado at Chicago's Music Box as 652 Tony voters check in and Helen Brennan's hospitality query lands.",
        },
    }

    return [(p289, beat289), (p290, beat290), (p291, beat291), (p292, beat292)]


def build_chunk_21_part_b() -> list[tuple[str, dict[str, Any]]]:
    """Beats 293-296: Three Cities Against the Blackout, Auditing the Five-Minute Rule, Foley Square The Fracture in the Twenty-Nine, Morales's Order The May Crucible."""

    # =========================================================================
    # BEAT 293: Tue Apr 11, 2028 - 20:30:00Z (4:30 PM EDT / 9:30 PM BST / 3:30 PM CDT)
    # St. Mark Repertory, Mainstage & Rear Booth.
    # FADE IN past Grove Street into Tuesday's 3-city Tony voter blitz!
    # Royal Court London (9:30 PM BST) just wrapped 112 UK/European voters;
    # Chicago Music Box (3:30 PM CDT) with Naomi Delgado checks in 148 Midwest
    # voters; 392 NYC voters confirmed tonight on West 44th = 652 total!
    # Counter-blow: 148 West Coast/Sun Belt voters remain inside Victor Chen's
    # 4K home moat, AND Helen Brennan's office demands zero-hospitality proof
    # by Wednesday noon after Victor's compliance complaint!
    # =========================================================================
    p293 = (
        "Eighteen hours and ten minutes later past the fade-to-black on Tuesday late afternoon, April 11, at four-thirty PM EDT inside St. Mark's rear booth "
        "overlooking Ewan MacAllister's Sitka spruce while three cities link live across Claire's split monitor, I listen beside Martha Rosen, Greg Okafor, "
        "Priya Subramanian, and Clive Henshaw as Tessa Byrne reports one hundred twelve UK and European Tony voters just cleared Royal Court's nine-thirty PM London Clean-Glass screening, "
        "Naomi Delgado checks in one hundred forty-eight Midwest voters filing into Chicago's Music Box on Southport Avenue, and Claire locks three hundred ninety-two New York voters for tonight's live curtain. "
        "Yet when Martha flags the exact hundred-forty-eight West Coast and Sun Belt voters still sitting on couches inside Victor Chen's 4K portal AND Greg lays down a three-fifty PM compliance query from Helen Brennan's office triggered by an anonymous tip accusing our three-city screenings of violating Tony hospitality rules, "
        "I answer all three time zones cleanly without blinking at Victor's paperwork ambush: "
        "\"Six hundred fifty-two Tony voters reached across London, Chicago, and West Forty-Fourth Street in twenty-four hours without paying Hudson Stream a dime: thank you, Tessa and Director Delgado. "
        "Now kill Victor Chen's compliance smear before supper, Claire and Greg: send Helen Brennan's office every signed zero-catering receipt from Royal Court, Music Box, and St. Mark before six o'clock tonight, zero free champagne, zero gift bags, pure seats and tap water, so Helen hands Morales a clean clearance letter tomorrow afternoon. "
        "And Clive, keep dialing those two independent arthouse owners in Los Angeles and San Francisco with Evelyn Cho's name in mind tomorrow morning; one hundred forty-eight West Coast voters deserve honest glass too.\""
    )

    script293 = "\n".join([
        "INT. ST. MARK REPERTORY - REAR BOOTH & MAINSTAGE - LATE AFTERNOON",
        "",
        "FADE IN.",
        "",
        "4:30 PM EDT / 9:30 PM BST / 3:30 PM CDT. Split monitors show Tessa Byrne outside Royal Court London and Naomi Delgado inside Chicago's Music Box lobby. Julian, Martha, Greg, Priya, Clive, and Claire track live voter tallies.",
        "",
        "TESSA (ON SCREEN)",
        "Nine-thirty PM London wrap, Martha: one hundred twelve UK and European Tony voters just walked out of Royal Court dead silent off Clive's November eleventh brass-pinned print! Zero catering, zero speeches, plain tap water in the foyer!",
        "",
        "NAOMI (ON SCREEN)",
        f"""Three-thirty Chicago time, Julian: one hundred forty-eight Midwest voters already scanned into Music Box on Southport Avenue! One critic from Minneapolis told me he drove four hours specifically to skip Victor Chen's sofa portal! {sc("M", "person_or_agent", "npc_naomi", 25, {"location": "loc_chicago_music_box", "emotional": "crisp_chicago_readiness -> fierce_midwest_voter_triumph"}, "Naomi Delgado checked in 148 Midwest Tony voters cleanly at Chicago's Music Box Theatre")}""",
        "",
        "CLAIRE",
        "Plus three hundred ninety-two verified Tri-State voters queuing outside Forty-Fourth Street for tonight's live Homecoming curtain: six hundred fifty-two of eight hundred Tony voters reached clean!",
        "",
        "MARTHA",
        f"""Six hundred fifty-two is miraculous, Claire, now stare at the ugly red number left over: one hundred forty-eight West Coast and Sun Belt voters in Los Angeles, San Francisco, Texas, and Florida are STILL locked inside Victor Chen's free 4K home portal! {sc("W", "group_or_faction", "grp_production_equity", 25, {"resources": "652_of_800_tony_voters_reached_across_nyc_chicago_london_148_west_coast_remaining"}, "Three-city independent voter screenings hit 652 of 800 Tony voters leaving 148 West Coast voters in Victor's moat")}""",
        "",
        "Greg Okafor steps beside the console holding a freshly printed three-fifty PM compliance fax from Midtown.",
        "",
        "GREG",
        f"""Worse timing impossible: Helen Brennan's compliance officer just served a noon Wednesday verification notice! An unnamed League source accused St. Mark's three-city voter screenings of disguising unauthorized hospitality perks outside League supervision! If Helen stalls clearance past Wednesday four PM, Diane Kessler waves that query straight under Commissioner Morales's nose! {sc("M", "person_or_agent", "npc_greg", 25, {"knowledge_gained": "Received Tony Administration hospitality-rule verification notice triggered by an anonymous League tip"}, "Greg logged Helen Brennan's hospitality compliance query threatening Wednesday FMCS")}""",
        "",
        "CLIVE",
        "Pure Victor Chen paperwork smoke! Two independent cinema owners in Silver Lake and San Francisco already rang me back asking for uncompressed dark-fiber specs if Morales lifts the standstill Thursday!",
        "",
        "JULIAN",
        f"""Six hundred fifty-two Tony voters reached across London, Chicago, and West Forty-Fourth Street in twenty-four hours without paying Hudson Stream a dime: thank you, Tessa and Director Delgado. Now kill Victor Chen's compliance smear before supper, Claire and Greg: send Helen Brennan's office every signed zero-catering receipt from Royal Court, Music Box, and St. Mark before six o'clock tonight, zero free champagne, zero gift bags, pure seats and tap water, so Helen hands Morales a clean clearance letter tomorrow afternoon. And Clive, keep dialing those two independent arthouse owners in Los Angeles and San Francisco with Evelyn Cho's name in mind tomorrow morning; one hundred forty-eight West Coast voters deserve honest glass too. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_st_mark_stage", "emotional": "unarmored_beginner_vulnerability -> sharp_three_city_tactical_calm"}, "Julian countered Victor's hospitality query with immediate zero-catering receipts across all three cities")}""",
        "",
        "NAOMI (ON SCREEN)",
        "Uploading Music Box's zero-catering log straight to Claire's desk right now! Break legs tonight on Forty-Fourth Street; Chicago has your back!",
    ])

    beat293 = {
        "turn_metadata": {
            "beat_id": 293,
            "scene_title": "Three Cities Against the Blackout",
            "location_id": "loc_st_mark_stage",
            "in_world_timestamp": "2028-04-11T20:30:00Z",
            "in_world_day_label": "Tuesday, Apr 11, 2028 - 4:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "18 hours 10 minutes",
            "calendar_check": "Advances monotonically from Beat 292 (Tue Apr 11, 2028 02:20:00Z) to Tue Apr 11, 2028 20:30:00Z (4:30 PM EDT / 9:30 PM BST / 3:30 PM CDT; exact 5h London and 1h Chicago offsets verified).",
            "why_cut_here": "Cuts right as 652 voters clear across NYC, Chicago, and London while Victor Chen's hospitality compliance query and 148 missing West Coast voters squeeze Wednesday's FMCS deadline.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Martha, Naomi, Tessa, and Julian want airtight zero-hospitality clearance from Helen Brennan before Wednesday's FMCS session while closing the 148-voter West Coast gap",
                    "what_if_they_fail": "Diane Kessler uses an unresolved Tony compliance query to taint St. Mark before Commissioner Morales tomorrow at 4 PM",
                    "why_now": "Tuesday screening blitz just reached 652 voters and Victor's anonymous hospitality tip landed at 3:50 PM",
                },
                "value_charge_flip": "voter_blitz: triumphant_652_turnout -> compliance_ambush_and_west_coast_gap",
                "active_opposition_and_clock": "Wed noon Helen Brennan compliance cutoff + 148 West Coast voters in Victor's 4K portal + Wed 11:15 AM Evelyn Cho CPA audit",
                "someone_behaves_badly": "Victor Chen's unnamed proxy files a cynical hospitality-rule smear against bare tap-water independent screenings.",
            },
            "core_problem": "Even an extraordinary three-city mobilization leaves 148 West Coast voters exposed to couch-streaming convenience and procedural harassment.",
            "pressure_and_dilemma": "Can St. Mark clear Helen Brennan's audit cleanly overnight while preparing unvarnished Broadway books for Evelyn Cho's skeptical CPA at 11:15 AM?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Off-duty parity held clean last night; Simone preps downstairs for tonight's 392-voter live performance."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Royal Court London and St. Mark execute transatlantic voter solidarity cleanly with zero cross-subsidy."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "392 NYC Tony voters watch all five equal leads live on Ewan's spruce tonight."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Independent brass-pinned screenings directly counter Victor Chen's 29-house blackout."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Nadia Patel and Devon Brooks wrapped Day Two Open House rehearsal earlier cleanly off Julian's floor."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Rehearsal wrapped on time before evening voter house prep."},
                {"trigger_id": "trg_shubert_alley_clean_glass_showdown", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_nadia_patel", "npc_devon_brooks", "npc_tessa", "npc_naomi"], "interaction_or_collision": "Three-city voter blitz hits 652 voters while Victor strikes back with a Tony hospitality compliance query."},
            ],
            "who_knows_what": {
                "npc_naomi": {
                    "knows": ["148 Midwest Tony voters filled Chicago's Music Box cleanly", "112 UK/European voters cleared Royal Court London", "392 NYC voters attend St. Mark tonight", "Victor Chen triggered a Tony hospitality query"],
                    "falsely_believes": ["Clearing Helen Brennan's hospitality query alone finishes Victor Chen's leverage"],
                    "hides": ["Fierce Chicago pride hearing a Minneapolis voter drove four hours to avoid Hudson Stream"],
                    "must_not_know": ["That Evelyn Cho is quietly bringing her CPA to St. Mark tomorrow at 11:15 AM to consider breaking Diane's 29-house wall"],
                    "nested_tom": ["Naomi believes Helen Brennan will despise Victor using compliance paperwork as a weapon"],
                },
                "npc_clive": {
                    "knows": ["Silver Lake LA and San Francisco independent cinemas are ready to take uncompressed Clean-Glass dark fiber if Morales lifts the standstill", "Ewan MacAllister lands from Glasgow tonight"],
                    "falsely_believes": ["St. Mark's mezzanine acoustic check will be identical to Lyttelton's concrete hall"],
                    "hides": ["Quiet excitement preparing Broadway's first brass-pinned live capture"],
                    "must_not_know": ["That Nadia and Devon's Act Two deck reveal is about to collide with Ewan's Sitka spruce turnaround tomorrow morning"],
                    "nested_tom": ["Clive believes Alistair will calm down the moment LA and SF screens lock in"],
                },
            },
            "cause_and_effect": "Beat 291 saw Victor Chen launch his 29-house 4K voter portal -> Because NYC, Chicago, and London mobilized 652 Tony voters anyway, Victor fires a Tony hospitality compliance query while holding 148 West Coast voters on sofas -> Irreversible consequence: Claire and Greg must deliver airtight zero-catering proof to Helen Brennan tonight while Clive builds LA/SF screening reach.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Celebrates 652 voters as total victory over Victor Chen.",
                    "original_chosen_reaction": "Immediately spotlights the 148 missing West Coast and Sun Belt voters still sitting in Victor's 4K sofa moat.",
                    "new_light_reframe": "Maintains realistic Broadway awards arithmetic instead of cheap triumphalism.",
                    "voice_fingerprint_check": "Blunt, decimal-obsessed Manhattan producer realism belongs strictly to Martha Rosen.",
                },
                {
                    "character_id": "npc_naomi",
                    "obvious_cliche_reaction": "Gives a sentimental speech about missing Broadway.",
                    "original_chosen_reaction": "Reports 148 Midwest scans and uploads zero-catering receipts immediately like a veteran artistic director.",
                    "new_light_reframe": "Reinforces Naomi's permanent, thriving Chicago home base.",
                    "voice_fingerprint_check": "Crisp, unsentimental Lake Michigan command belongs uniquely to Naomi Delgado.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded morning steadiness carried straight from Grove Street's quiet dark night without a trace of old siege fever.",
                    "whole_life_pressure": "Three hundred ninety-two Tony voters fill St. Mark's lobby in three hours, and Evelyn Cho's CPA arrives tomorrow at 11:15 AM.",
                    "sensory_perceptions": {
                        "sight": "Naomi smiling sharp beside Music Box's vintage velvet curtain on screen.",
                        "hearing": "Tessa's crisp British report overlapping Claire's scanner count.",
                        "touch_and_kinesthetics": "Hands relaxed along the rear booth rail.",
                        "smell": "Warm electronics and pine dust rising from the stalls.",
                        "taste": "Plain cold water.",
                    },
                    "triggered_memories": ["Beat 249 Naomi texting from Row Seven of Chicago's Music Box that white spike tape reached Lake Michigan."],
                    "emotions": {"surface_emotion": "sharp_three_city_tactical_calm", "hidden_underlying_emotion": "deep_pride_seeing_three_cities_move_without_him_pulling_strings"},
                    "needs": ["Clear Helen Brennan's hospitality query tonight and prepare unvarnished books for Evelyn Cho tomorrow"],
                    "intentions": "Sign off on St. Mark's zero-catering receipts with Greg and let the five leads own tonight's live house.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_greg",
                    "entity_type": "human",
                    "unconscious_effects": "Cold union disgust watching commercial lobbyists abuse awards compliance forms.",
                    "whole_life_pressure": "Equity US's antitrust counsel wants Diane Kessler's disclosed Mar 24 emails reviewed the instant Morales releases them tomorrow noon.",
                    "sensory_perceptions": {
                        "sight": "Helen Brennan's stamped verification sheet sitting flat beside Claire's scanner log.",
                        "hearing": "Tessa confirming plain tap water in London's foyer.",
                        "touch_and_kinesthetics": "Thumb pressing his union fountain pen cap shut.",
                        "smell": "Fresh printer toner.",
                        "taste": "Black coffee gone lukewarm.",
                    },
                    "triggered_memories": ["Beat 282 watching Diane Kessler slap her suspension order onto his pad five minutes after Helen Brennan's 9-3 vote."],
                    "emotions": {"surface_emotion": "cool_union_precision", "hidden_underlying_emotion": "quiet_anticipation_reading_diane_kessler_emails_tomorrow"},
                    "needs": ["Deliver spotless zero-catering compliance affidavits to Helen Brennan before 6 PM"],
                    "intentions": "Collect all three cities' signed venue affidavits and courier them straight to Helen Brennan's Midtown desk.",
                    "internal_monologue": "Victor Chen tried trapping us on free champagne when all three houses served tap water. Helen Brennan is going to sign our clearance before noon.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ewan",
                    "entity_type": "human",
                    "unconscious_effects": "Jet-lagged Clydeside pride checking into his Hell's Kitchen hotel with fresh Scottish wool felt rolls and brass calipers in his luggage.",
                    "whole_life_pressure": "His Leith workshop foreman texted about a May shipwright contract waiting back home.",
                    "sensory_perceptions": {"sight": "Yellow Midtown cabs streaming down Eighth Avenue.", "hearing": "Clive's voicemail asking him to meet at St. Mark at 10 AM sharp tomorrow.", "touch_and_kinesthetics": "Heavy canvas tool roll resting against his shin.", "smell": "Diesel exhaust and April mist.", "taste": "Airport shortbread."},
                    "triggered_memories": ["Beat 257 bolting Sitka spruce dead flush over Beat 1's worn white spike tape."],
                    "emotions": {"surface_emotion": "weary_glasgow_determination", "hidden_underlying_emotion": "quiet_joy_seeing_his_spruce_holding_broadway"},
                    "needs": ["Inspect St. Mark's mezzanine camera rail and Cortlandt's balcony baffles tomorrow"],
                    "intentions": "Sleep eight hours and walk through St. Mark's stage door at ten AM sharp.",
                    "internal_monologue": "Fourteen hours from Leith to Forty-Fourth Street with twenty yards of Scottish wool felt. Let us see what New York concrete tries humming tomorrow.",
                    "offscreen_activity": "Arrives in Manhattan from Glasgow with Scottish wool felt baffle stock and brass calipers ahead of Wednesday morning's St. Mark check.",
                },
            ],
        },
        "screenplay_beat": {"script": script293},
        "player_handoff": {
            "active_dilemma": "652 Tony voters cleared across three cities and zero-catering proof goes to Helen Brennan tonight; tomorrow morning Evelyn Cho brings her CPA to St. Mark's mezzanine right as Act Two of The Open House hits a live hardware clash downstairs.",
            "prompt": "Step forward to Wednesday morning, April 12, at 11:15 AM EDT in St. Mark's mezzanine lounge beside Evelyn Cho, her CPA, Martha, Greg, Priya, Clive, and freshly landed Ewan MacAllister as Claire buzzes urgent from downstairs.",
        },
    }

    # =========================================================================
    # BEAT 294: Wed Apr 12, 2028 - 15:15:00Z (11:15 AM EDT / 4:15 PM BST)
    # St. Mark Repertory, Mezzanine Lounge (above active Open House rehearsal!).
    # Pinch point! Upstairs: Evelyn Cho + CPA inspect unsubsidized Broadway
    # Clean-Glass books beside Clive, Martha, Greg, Priya & Ewan; Evelyn offers
    # a real commercial compromise (recoupment-indexed residual floor keeping
    # perpetual tails intact once production breaks even without flat buyouts!).
    # Downstairs: Claire buzzes intercom - Nadia & Devon's Act Two climax needs
    # two Sitka spruce panels unlatched mid-scene, clashing with Homecoming's
    # evening turnaround! Martha snaps at Julian to go downstairs and stop Devon.
    # Julian refuses 100%, keeping his boots upstairs & sending Ewan strictly as
    # master carpenter under Nadia & Devon's command!
    # =========================================================================
    p294 = (
        "Eighteen hours and forty-five minutes later on Wednesday morning, April 12, at eleven-fifteen AM EDT around St. Mark's walnut mezzanine table, "
        "five hours before Federal Mediation reconvenes downtown, I sit beside Martha Rosen, Greg Okafor, Priya Subramanian, Clive Henshaw, and freshly landed Ewan MacAllister "
        "while independent Broadway owner Evelyn Cho and her CPA finish auditing St. Mark's unsubsidized Broadway P&L sheets line by line. "
        "Listening sharply as Evelyn concedes Schedule B proved zero London subsidy touches Forty-Fourth Street YET insists she and six fellow League owners can ONLY break from Diane Kessler "
        "if Equity US writes a transparent recoupment-indexed residual threshold preserving perpetual actor tails without crushing low-margin commercial runs, "
        "the mezzanine intercom suddenly buzzes hard from downstairs: Claire warns Nadia Patel and Devon Brooks's Act Two half-clicked door reveal requires opening two of Ewan's spruce panels mid-scene, "
        "colliding straight with tonight's Homecoming turnaround, and Martha snaps furiously telling me to march downstairs and shut Devon's staging down before Saturday. "
        "Keeping my boots planted firmly upstairs beside the walnut table without flinching at Martha's glare, I answer both floors cleanly: "
        "\"My boots do NOT touch that stairwell during Nadia and Devon's rehearsal, Martha, not even to save a thirty-minute deck flip; my plain steel office key hangs on their belt now, not mine. "
        "Claire, send Ewan MacAllister downstairs strictly as union master carpenter under Nadia Patel and Devon Brooks's command to tell them whether a quick-release spruce channel clears Homecoming safely without touching Rafael's eighty-six-second ramp; whatever the co-directors decide stands. "
        "Now answer Miss Cho's CPA cleanly, Greg and Priya: zero flat buyouts and zero thirty-six-month sunset ever, YET indexing tiered perpetual residual bumps cleanly to audited Broadway streaming recoupment protects mid-sized commercial owners like Astor and Mansfield while keeping every actor and stage manager paid forever. "
        "Draft that exact clause before three o'clock, and let us see how many League owners walk out of Diane Kessler's room at four.\""
    )

    script294 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - LATE MORNING",
        "",
        "11:15 AM EDT / 4:15 PM BST. Open Broadway P&L binders cover walnut beside Clive's specs and Ewan's calipers. Evelyn Cho scans the final column with her CPA before Julian, Martha, Greg, Priya, Clive, and Ewan.",
        "",
        "EVELYN CHO",
        f"""Zero London charity cash inside your New York bank; my CPA verified every wire, Martha. Here is our line: my six partner owners hate Victor's monopoly AND refuse Sherman Act treble damages over Diane's March twenty-fourth emails. Give mid-sized commercial houses a recoupment-indexed residual ramp keeping perpetual tails intact without crushing break-even, and seven Broadway theatres break Diane's standstill at four! {sc("M", "person_or_agent", "npc_evelyn_cho", 50, {"emotional": "razor_probing_breakaway_interest -> decisive_seven_house_coalition_offer", "knowledge_gained": "Her CPA verified St. Mark runs 100% on unsubsidized Broadway revenue under Schedule B"}, "Evelyn Cho offered a 7-house breakaway from Diane's 29-house wall contingent on a recoupment-indexed perpetual residual ramp")}""",
        "",
        "PRIYA",
        "A recoupment-indexed floor pays baseline Equity US residuals from dollar one, stepping straight up to full perpetual equal-pool share at recoupment, ZERO sunset and ZERO buyout!",
        "",
        "Static snaps sharp across the wall intercom from downstairs.",
        "",
        "CLAIRE (OVER INTERCOM)",
        "Equity turnaround check, Martha: Nadia and Devon's Act Two climax behind the half-clicked door unlatches two spruce panels mid-scene, threatening tonight's Homecoming changeover!",
        "",
        "Martha shoves her chair back violently, glaring at Julian.",
        "",
        "MARTHA",
        f"""Unlatching Ewan's spruce mid-scene before tonight's Tony voters?! Julian, walk downstairs right now and tell Devon Brooks to keep his hands off our floor! {sc("M", "person_or_agent", "npc_martha", 25, {"emotional": "combative_producer_grit -> sharp_turnaround_panic_friction"}, "Martha snapped demanding Julian violate his surrendered office key to overrule Nadia and Devon downstairs")}""",
        "",
        "EWAN",
        "Hold fire, Martha! Nobody wrecks Clydeside spruce while I hold a chisel upstairs! Just tell me who commands the floor!",
        "",
        "JULIAN",
        f"""My boots do NOT touch that stairwell during Nadia and Devon's rehearsal, Martha, not even to save a thirty-minute deck flip; my plain steel office key hangs on their belt now, not mine. Claire, send Ewan MacAllister downstairs strictly as union master carpenter under Nadia Patel and Devon Brooks's command to tell them whether a quick-release spruce channel clears Homecoming safely without touching Rafael's eighty-six-second ramp; whatever the co-directors decide stands. Now answer Miss Cho's CPA cleanly, Greg and Priya: zero flat buyouts and zero thirty-six-month sunset ever, YET indexing tiered perpetual residual bumps cleanly to audited Broadway streaming recoupment protects mid-sized commercial owners like Astor and Mansfield while keeping every actor and stage manager paid forever. Draft that exact clause before three o'clock, and let us see how many League owners walk out of Diane Kessler's room at four. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "sharp_three_city_tactical_calm -> iron_hands_off_and_commercial_clarity"}, "Julian refused Martha's demand to step downstairs and unlocked Evelyn Cho's 7-house recoupment-indexed Clean-Glass ramp")}""",
        "",
        "EWAN",
        "Going down strictly under Patel and Brooks's orders, Claire! A flush brass spline flips two panels in twenty-two minutes flat!",
        "",
        "Evelyn Cho studies Julian sitting calm beside walnut, extending her hand to Greg.",
        "",
        "EVELYN CHO",
        "You actually refused to cross your own stairwell when your producer yelled. Draft that clause by three, Mr. Okafor; I am calling four theatre owners now.",
    ])

    beat294 = {
        "turn_metadata": {
            "beat_id": 294,
            "scene_title": "Auditing the Five-Minute Rule",
            "location_id": "loc_st_mark_mezzanine",
            "in_world_timestamp": "2028-04-12T15:15:00Z",
            "in_world_day_label": "Wednesday, Apr 12, 2028 - 11:15 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "18 hours 45 minutes",
            "calendar_check": "Advances monotonically from Beat 293 (Tue Apr 11, 2028 20:30:00Z) to Wed Apr 12, 2028 15:15:00Z (11:15 AM EDT / 4:15 PM BST).",
            "why_cut_here": "Cuts right as Evelyn Cho commits to calling four partner owners (7 Broadway houses total) off Equity's recoupment-indexed perpetual ramp while Ewan goes downstairs strictly under Nadia and Devon's authority.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Evelyn Cho wants a recoupment-indexed commercial floor from Equity US while Martha wants Julian to march downstairs and override Devon Brooks's Act Two deck reveal",
                    "what_if_they_fail": "Breaking Julian's succession compact kills St. Mark's credibility in front of Evelyn Cho, while refusing a commercial recoupment ramp keeps Diane's 29-house wall unbroken",
                    "why_now": "Five hours before Wednesday 4 PM FMCS reconvening as Act Two deck staging collides with Homecoming evening shows",
                },
                "value_charge_flip": "broadway_coalition: isolated_two_house_revolt -> potential_ten_house_breakthrough",
                "active_opposition_and_clock": "4:00 PM FMCS reconvening + Diane Kessler's noon email disclosure + 22-minute spruce changeover constraint",
                "someone_behaves_badly": "Martha panics over Homecoming's deck turnaround and sharply orders Julian to violate his surrendered steel key and shut Devon Brooks down.",
            },
            "core_problem": "Both Broadway commercial survival and genuine founder succession get tested at the exact same minute when high-stakes logistics collide.",
            "pressure_and_dilemma": "Can Equity US craft a commercial recoupment ramp without ever surrendering perpetual actor residuals, while Julian refuses to rescue Martha downstairs?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work hours; Simone is downstairs rehearsing Act Two under Nadia and Devon."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Schedule B's unsubsidized Broadway books pass Evelyn Cho's independent CPA audit cleanly."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Rafael's flush 86-second knee ramp remains strictly protected during Ewan's Act Two channel check."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Recoupment-indexed perpetual ramp bridges mid-sized commercial Broadway economics without flat buyouts or sunsets."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Julian refuses Martha's direct order to step downstairs, proving to Evelyn Cho that St. Mark's governance is real."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "firing", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Nadia and Devon face a live Act Two physical deck clash and receive Ewan strictly under their own co-directing authority."},
                {"trigger_id": "trg_shubert_alley_clean_glass_showdown", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_nadia_patel", "npc_devon_brooks", "npc_tessa", "npc_naomi"], "interaction_or_collision": "Seven League houses prepare to break Diane Kessler's 29-house wall ahead of 4 PM FMCS."},
            ],
            "who_knows_what": {
                "npc_evelyn_cho": {
                    "knows": ["St. Mark's Broadway P&L holds 100% unsubsidized", "Equity US can index perpetual residuals to capture recoupment with zero sunset", "Julian refused to cross his own stairwell even when Martha yelled at him"],
                    "falsely_believes": ["Breaking Diane's 29-house standstill with 7 houses will protect her Astor and Mansfield Theatres cleanly from Victor Chen"],
                    "hides": ["Genuine startled respect realizing this Co-Op is built on steel governance rather than PR"],
                    "must_not_know": ["That Victor Chen will later retaliate by revoking $2.4M in autumn Hudson Stream advances from her two theatres"],
                    "nested_tom": ["Evelyn believes Diane Kessler has zero idea four independent owners are about to break ranks at 4 PM"],
                },
                "npc_martha": {
                    "knows": ["Evelyn Cho's CPA cleared St. Mark's unsubsidized books", "Ewan believes a flush brass spline lets two Act Two panels flip in 22 minutes", "Julian refused to step onto Nadia and Devon's floor"],
                    "falsely_believes": ["Once Evelyn breaks Diane's wall at 4 PM, the entire Broadway League will fold automatically"],
                    "hides": ["Embarrassment realizing she nearly panicked Julian into breaking his succession compact in front of Evelyn Cho"],
                    "must_not_know": ["That Diane Kessler will counter-maneuver Morales into imposing a binding May 32-house ratification vote"],
                    "nested_tom": ["Martha believes Evelyn respected Julian twice as much for shutting her down cleanly"],
                },
            },
            "cause_and_effect": "Beat 291 brought Evelyn Cho's CPA into St. Mark's mezzanine -> Because St. Mark's unsubsidized books hold clean AND Julian refuses Martha's panic to step onto Nadia and Devon's floor, Evelyn commits to peeling 7 Broadway houses off Diane Kessler's wall under a recoupment-indexed perpetual residual clause -> Irreversible consequence: Diane Kessler walks into 4 PM FMCS completely blind to a 7-house revolt inside her own bloc.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_evelyn_cho",
                    "obvious_cliche_reaction": "Converts emotionally to idealistic theatre solidarity after a moving speech.",
                    "original_chosen_reaction": "Demands an exact recoupment-indexed residual ramp verified by her CPA before agreeing to call four fellow owners.",
                    "new_light_reframe": "Grounds Broadway labor reform in credible business architecture rather than magic persuasion.",
                    "voice_fingerprint_check": "Sharp, spreadsheet-anchored Broadway owner pragmatism belongs uniquely to Evelyn Cho.",
                },
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Patiently trusts Nadia and Devon to modify the stage floor.",
                    "original_chosen_reaction": "Snaps in genuine turnaround panic and tries ordering Julian downstairs to stop Devon Brooks.",
                    "new_light_reframe": "Tests Julian's surrendered steel key under real operational stress right in front of an outside witness.",
                    "voice_fingerprint_check": "Blunt, high-voltage Manhattan producer alarm belongs unmistakably to Martha Rosen.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet gratification realizing refusing Martha's stairwell demand cost him zero ego effort at all.",
                    "whole_life_pressure": "FMCS reconvenes in four hours and forty-five minutes at 26 Federal Plaza.",
                    "sensory_perceptions": {
                        "sight": "Evelyn Cho's sharp double-take watching him stay seated while Martha barked.",
                        "hearing": "Ewan's heavy Glasgow boots heading down the backstage stairs with a brass spline sketch.",
                        "touch_and_kinesthetics": "Walnut table edge cool beneath his folded wrists.",
                        "smell": "Fresh printer paper and sawdust drifting up from the stairs.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 277 Claire clipping his plain steel office key permanently onto PATEL / BROOKS."],
                    "emotions": {"surface_emotion": "iron_hands_off_and_commercial_clarity", "hidden_underlying_emotion": "fierce_hope_seeing_broadway_reform_turn_mathematically_viable"},
                    "needs": ["Get Greg and Priya's recoupment-indexed perpetual clause drafted cleanly by 3 PM for Foley Square"],
                    "intentions": "Work through the exact recoupment accounting schedule with Greg, Priya, Martha, and Clive before heading downtown.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ewan",
                    "entity_type": "human",
                    "unconscious_effects": "Delighted Scottish craft stubbornness eager to show Nadia Patel and Devon Brooks a clean 22-minute flush brass spline.",
                    "whole_life_pressure": "Still needs to inspect St. Mark's mezzanine camera rail before Friday's sound check.",
                    "sensory_perceptions": {
                        "sight": "Claire waiting at the foot of the backstage stairs holding Daniel's Act Two groundplan.",
                        "hearing": "Devon and Nadia debating the half-clicked door hinge downstage.",
                        "touch_and_kinesthetics": "Steel tape measure clipped heavy to his flannel belt.",
                        "smell": "Kiln-dried Sitka spruce.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Beat 167 telling Daniel never to lecture Clydeside carpenters on Scottish timber."],
                    "emotions": {"surface_emotion": "eager_clydeside_craft_focus", "hidden_underlying_emotion": "warm_pride_working_for_the_next_generation_of_directors"},
                    "needs": ["Keep Rafael's 86-second knee ramp untouched while giving Nadia and Devon their Act Two reveal"],
                    "intentions": "Step onto the spruce strictly under Nadia and Devon's authority to measure the two quick-release deck panels.",
                    "internal_monologue": "Flush brass splines let two panels unlatch in thirty seconds and lock back dead level for Rafael's ramp before seven o'clock. Let the young directors have their door.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helen_brennan",
                    "entity_type": "human",
                    "unconscious_effects": "Cold irritation reviewing St. Mark's, Music Box's, and Royal Court's spotless tap-water receipts after Victor Chen's proxy wasted her compliance desk's morning.",
                    "whole_life_pressure": "Tony Nominating Committee schedules lock in less than three weeks.",
                    "sensory_perceptions": {"sight": "Three cities' signed zero-catering affidavits neatly stacked on her mahogany desk.", "hearing": "Her compliance clerk confirming zero hospitality violations across 652 voters.", "touch_and_kinesthetics": "Heavy fountain pen poised over Tony Administration letterhead.", "smell": "Cedar desk polish.", "taste": "Earl Grey tea."},
                    "triggered_memories": ["Beat 282 watching Diane Kessler retaliate five minutes after her 9-3 eligibility vote."],
                    "emotions": {"surface_emotion": "austere_institutional_disapproval", "hidden_underlying_emotion": "sharp_distaste_for_victor_chen_weaponizing_awards_rules"},
                    "needs": ["Issue an unambiguous written compliance clearance before 3 PM so her committee stays uncorrupted"],
                    "intentions": "Sign and transmit the sworn compliance clearance directly to Greg Okafor and FMCS Room 14B.",
                    "internal_monologue": "Tap water and bare seats across three cities, and Hudson Stream tried calling it illicit hospitality. Diane Kessler gets my signed clearance letter straight in federal mediation.",
                    "offscreen_activity": "Signs a formal Tony Administration Compliance Clearance exonerating St. Mark's three-city independent voter screenings and transmits it ahead of 4 PM FMCS.",
                },
            ],
        },
        "screenplay_beat": {"script": script294},
        "player_handoff": {
            "active_dilemma": "Greg and Priya draft Equity US's recoupment-indexed perpetual residual ramp, Helen Brennan signs her zero-hospitality clearance, and Evelyn Cho calls four independent League owners ahead of 4 PM FMCS.",
            "prompt": "Step forward to 4:00 PM EDT inside FMCS Hearing Room 14B at 26 Federal Plaza as Commissioner Morales unseals Diane Kessler's March 24 emails and Evelyn Cho fractures the 29-house wall.",
        },
    }

    # =========================================================================
    # BEAT 295: Wed Apr 12, 2028 - 20:00:00Z (4:00 PM EDT / 9:00 PM BST)
    # 26 Federal Plaza, FMCS Hearing Room 14B.
    # MIDPOINT REVERSAL!
    # 1. Helen Brennan's sworn compliance clearance kills Victor's hospitality
    #    smear dead in Room 14B.
    # 2. Morales lays out Diane's disclosed Mar 24 - Apr 4 emails showing blunt
    #    coordination between League voter suspension and Victor's 29-house deal!
    # 3. EVELYN CHO shocks Diane Kessler on the federal record: 4 independent
    #    owners representing 7 of Diane's 29 houses (Astor, Mansfield + 5) break
    #    away onto Equity's recoupment-indexed perpetual ramp! 32-house map cracks
    #    from 29 vs 3 -> 22 hardline vs 10 Clean-Glass/independent!
    # 4. Diane does NOT fold like a cartoon: she pivots razor-fast, demanding
    #    Morales bar unilateral mandates on her remaining 22 houses and bind
    #    Broadway's five-year master agreement to a live May 32-house vote!
    # =========================================================================
    p295 = (
        "Four hours and forty-five minutes later at four o'clock EDT back inside FMCS Hearing Room 14B at 26 Federal Plaza, "
        "I sit beside Greg Okafor, Priya Subramanian, Martha Rosen, and Alistair Finch as Commissioner Raymond Morales drops two thick federal folders onto the scratched oak: "
        "Helen Brennan's signed Tony Administration clearance exonerating our three-city tap-water screenings, AND Diane Kessler's disclosed March twenty-fourth through April fourth emails revealing direct coordination with Victor Chen to choke St. Mark's voter reach. "
        "The instant Evelyn Cho rises calmly across the table and breaks Diane Kessler's twenty-nine-house wall wide open on the federal record, pulling seven independent Broadway theatres including Astor and Mansfield off the standstill petition to back Equity's recoupment-indexed perpetual residual ramp, "
        "Diane does not flinch for half a second, pivoting razor-sharp to demand Morales protect her remaining twenty-two League houses from unilateral mandates and tie permanent Broadway streaming law strictly to a live May thirty-two-house ratification vote after auditing our April captures. "
        "Meeting both Diane's steel pivot and Morales's searching gaze without asking federal mediation for a free shortcut, I answer straight across the oak: "
        "\"We accept Miss Kessler's exact challenge in broad daylight, Commissioner Morales. "
        "Ten Broadway theatres now stand free of her lockout, twenty-two remain skeptical, and nobody on our side wants federal mediation forcing perpetual residuals down twenty-two landlords' throats by fiat. "
        "Deny the standstill today so St. Mark captures under Ewan MacAllister's brass pins on April twenty-second and Alistair's Cortlandt Theatre captures on April twenty-fifth under your own federal hardware observer, enjoin Hudson Stream from obstructing our independent Los Angeles and San Francisco voter screenings, and let all thirty-two Broadway houses vote in May on live verified proof instead of Diane Kessler's fear.\""
    )

    script295 = "\n".join([
        "INT. 26 FEDERAL PLAZA - FMCS HEARING ROOM 14B - AFTERNOON",
        "",
        "4:00 PM EDT / 9:00 PM BST. Rain hammers downtown glass. Commissioner Morales taps Helen Brennan's signed compliance clearance beside a highlighted stack of Diane Kessler's Mar 24 - Apr 4 emails before both sides.",
        "",
        "MORALES",
        f"""First, Miss Kessler, Helen Brennan just buried your hospitality complaint: plain tap water across London, Chicago, and Forty-Fourth Street, zero violations. Second, your March twenty-fifth email to Mr. Chen explicitly ties suspending St. Mark's Tony screenings to forcing uniform flat-buyout compliance. That smells like a Sherman Act boycott in any courtroom in Manhattan. {sc("M", "person_or_agent", "npc_raymond_morales", 50, {"emotional": "flinty_unsentimental_federal_command -> cold_exasperated_antitrust_rebuke"}, "Morales rebuked Diane Kessler over her Mar 25 email tying voter suspension to Hudson Stream compliance")}""",
        "",
        "Before Diane Kessler finishes opening her binder, Evelyn Cho rises smoothly beside her own legal pad, voice calm and razor-clear across the oak.",
        "",
        "EVELYN CHO",
        f"""Commissioner, speaking for myself and three independent Broadway theatre owners representing seven of the twenty-nine houses on Miss Kessler's petition, including Astor and Mansfield: we formally WITHDRAW from this standstill petition immediately! We audited St. Mark's unsubsidized books this morning, Equity US drafted a clean recoupment-indexed perpetual residual ramp, and we refuse to carry federal antitrust liability for Hudson Stream! {sc("W", "group_or_faction", "grp_production_equity", 75, {"external_stance": "diane_29_house_wall_cracked_7_independent_houses_joined_st_mark_cortlandt_10_vs_22"}, "Evelyn Cho peeled 7 of Diane Kessler's 29 League houses loose, cracking the Broadway map to 22 hardline vs 10 independent/Clean-Glass")}""",
        "",
        "Stunned quiet hits Room 14B. Alistair Finch lets out one thin, appreciative whistle while Victor Chen's fingers freeze over his tablet. Diane Kessler does not lose a millimeter of composure; her voice turns to chilled steel.",
        "",
        "DIANE",
        f"""Noted cleanly, Evelyn; enjoy explaining recoupment waterfalls to commercial investors when Hudson Stream pulls your advances! Commissioner Morales, twenty-two Broadway League theatres STILL stand firmly opposed to unilateral perpetual mandates! Lift the standstill for St. Mark and Cortlandt if you must, YET you have zero statutory power to bind my twenty-two houses without a formal May thirty-two-house Master Contract ratification vote auditing whether their April captures actually hold sixteen decibels and commercial box office! {sc("M", "person_or_agent", "npc_diane_kessler", 50, {"emotional": "chilled_litigator_control -> ruthless_22_house_supermajority_counterpivot"}, "Diane Kessler absorbed the 7-house defection instantly and pivoted to a binding May 32-house Master Contract audit vote")}""",
        "",
        "GREG",
        "Twenty-two versus ten is still a real fight in May, Commissioner, and we welcome an open federal hardware observer on April twenty-second and twenty-fifth if Hudson Stream stops choking our West Coast voter screens!",
        "",
        "JULIAN",
        f"""We accept Miss Kessler's exact challenge in broad daylight, Commissioner Morales. Ten Broadway theatres now stand free of her lockout, twenty-two remain skeptical, and nobody on our side wants federal mediation forcing perpetual residuals down twenty-two landlords' throats by fiat. Deny the standstill today so St. Mark captures under Ewan MacAllister's brass pins on April twenty-second and Alistair's Cortlandt Theatre captures on April twenty-fifth under your own federal hardware observer, enjoin Hudson Stream from obstructing our independent Los Angeles and San Francisco voter screenings, and let all thirty-two Broadway houses vote in May on live verified proof instead of Diane Kessler's fear. {sc("M", "person_or_agent", "pc_julian", 25, {"emotional": "iron_hands_off_and_commercial_clarity -> razor_may_ratification_resolve"}, "Julian accepted Diane's May 32-house ratification challenge on live audited April captures")}""",
        "",
        "MORALES",
        "Sharp pivot, Miss Kessler; smart answer, Mr. Kaczmarek. Nobody leaves Manhattan tonight. Return tomorrow morning at eleven sharp for my binding written mediation order.",
    ])

    beat295 = {
        "turn_metadata": {
            "beat_id": 295,
            "scene_title": "Foley Square: The Fracture in the Twenty-Nine",
            "location_id": "loc_fmcs_federal_plaza",
            "in_world_timestamp": "2028-04-12T20:00:00Z",
            "in_world_day_label": "Wednesday, Apr 12, 2028 - 4:00 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 45 minutes",
            "calendar_check": "Advances monotonically from Beat 294 (Wed Apr 12, 2028 15:15:00Z) to Wed Apr 12, 2028 20:00:00Z (4:00 PM EDT / 9:00 PM BST).",
            "why_cut_here": "Cuts at peak reversal as Diane Kessler's 29-house wall cracks 22-vs-10 while Diane pivots hard into a May 32-house Master Contract ratification crucible set for Morales's Thursday 11 AM order.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Evelyn Cho wants immediate exit from Diane's Sherman Act boycott while Diane wants to lock the remaining 22 League houses behind a May 32-house ratification audit",
                    "what_if_they_fail": "Diane loses total control of the League immediately, OR St. Mark fails to lock federal protection for April captures and West Coast voter screens",
                    "why_now": "Morales just unsealed Diane's Mar 25 email coordinating voter suspension with Victor Chen alongside Helen Brennan's clearance",
                },
                "value_charge_flip": "league_monolith: 29_house_iron_wall -> fractured_22_vs_10_may_showdown",
                "active_opposition_and_clock": "Thu Apr 13 11:00 AM FMCS binding order + Diane's chilling warning to Evelyn Cho about Hudson Stream pulling advances",
                "someone_behaves_badly": "Diane Kessler immediately threatens Evelyn Cho in open federal mediation that Hudson Stream will pull her commercial advances for defecting.",
            },
            "core_problem": "Cracking Diane's 29-house monolith to 22-vs-10 wins April's capture window yet triggers a fierce commercial retaliation war over May's 32-house majority.",
            "pressure_and_dilemma": "Can St. Mark and Cortlandt prove flawless <= 16.0 dB Clean-Glass captures and >= 92.0% commercial math before May while shielding Evelyn Cho's 7 breakaway houses?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work-hour federal mediation; Simone is uptown preparing for Wednesday evening Homecoming."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Unsubsidized Schedule B open books directly powered Evelyn Cho's 7-house defection."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Helen Brennan's clearance shields the five equal leads' three-city voter screenings."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Coalition jumps from 3 houses (St. Mark + Cortlandt + 1 nonprofit) to 10 of 32 Broadway houses."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Nadia, Devon, and Ewan solve Act Two's quick-release deck uptown completely free of Julian."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Uptown Act Two rehearsals continue on schedule."},
                {"trigger_id": "trg_shubert_alley_clean_glass_showdown", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_nadia_patel", "npc_devon_brooks", "npc_tessa", "npc_naomi"], "interaction_or_collision": "Reaches decisive inflection point ahead of Commissioner Morales's Thursday 11 AM written mediation order."},
            ],
            "who_knows_what": {
                "npc_diane_kessler": {
                    "knows": ["Evelyn Cho peeled 7 of her 29 houses off the standstill petition", "Morales caught her Mar 25 email tying voter screening suspension to Victor Chen", "Helen Brennan cleared St. Mark's 3-city screenings"],
                    "falsely_believes": ["Threatening Evelyn Cho's Hudson Stream advances will frighten the remaining 22 League houses into holding solid through May"],
                    "hides": ["Furious sting realizing Evelyn Cho went straight to St. Mark's mezzanine behind her back this morning"],
                    "must_not_know": ["That Clive Henshaw and Nordic Art-House can step in later if Victor actually revokes Evelyn's $2.4M advance"],
                    "nested_tom": ["Diane believes Victor Chen will pull Evelyn's commercial streaming advances within days to make an example of Astor and Mansfield"],
                },
                "npc_alistair": {
                    "knows": ["Evelyn Cho just flipped 7 Broadway houses onto the Clean-Glass side (10 vs 22)", "Cortlandt's Apr 25 capture looks poised for federal clearance tomorrow morning"],
                    "falsely_believes": ["The remaining 22 houses will crumble smoothly once Cortlandt and St. Mark film in April"],
                    "hides": ["Genuine sharp glee watching Diane Kessler get blindsided in open mediation"],
                    "must_not_know": ["That Victor Chen is already texting Hudson Stream's CFO to revoke $2.4M from Evelyn Cho's theatres"],
                    "nested_tom": ["Alistair believes Julian's refusal to accept a federal fiat actually disarmed Diane's last legal weapon"],
                },
            },
            "cause_and_effect": "Beat 294 won Evelyn Cho's CPA audit and recoupment-indexed perpetual clause -> Because Evelyn pulls 7 Broadway houses off Diane's standstill right as Morales exposes Diane's Mar 25 boycott email, Diane's monolith cracks 22-vs-10 and she pivots to a May 32-house audit vote -> Irreversible consequence: Morales locks his binding Thursday 11 AM mediation order around April's dual live captures and May's 32-house Master Contract showdown.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_diane_kessler",
                    "obvious_cliche_reaction": "Explodes in hysterical rage and storms out defeated when Evelyn defects.",
                    "original_chosen_reaction": "Stays ice-cold, delivers a surgical threat about Hudson Stream advances, and pivots immediately to a May 32-house audit vote.",
                    "new_light_reframe": "Proves Diane Kessler is a formidable Broadway labor strategist who remains dangerous down to the final act.",
                    "voice_fingerprint_check": "Chilled, razor-fast Midtown labor litigator steel belongs solely to Diane Kessler.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Razor alertness catching Diane Kessler's exact warning to Evelyn Cho about Hudson Stream advances.",
                    "whole_life_pressure": "Morales rules tomorrow at 11 AM, and Wednesday evening Homecoming curtain rises at 7:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Victor Chen's thumb tapping fast across his phone screen beneath the oak table the instant Evelyn sat down.",
                        "hearing": "Diane's clipped voice weaponizing Hudson Stream's advances in open mediation.",
                        "touch_and_kinesthetics": "Hands calm and flat over Greg's open folder.",
                        "smell": "Wet wool and fluorescent heat.",
                        "taste": "Dry tap water.",
                    },
                    "triggered_memories": ["Beat 233 Thames Broadcast cancelling £90K in youth grants five minutes after losing in Chancery."],
                    "emotions": {"surface_emotion": "razor_may_ratification_resolve", "hidden_underlying_emotion": "watchful_concern_for_evelyn_cho_commercial_exposure"},
                    "needs": ["Secure Morales's written order tomorrow and prepare a commercial shield before Victor retaliates against Evelyn Cho"],
                    "intentions": "Speak briefly with Alistair, Martha, and Priya outside Room 14B before heading back uptown.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_victor_chen",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-cold corporate wrath seeing seven mid-sized theatres walk off his exclusive 29-house Tony portal.",
                    "whole_life_pressure": "Hudson Stream's board approved his Q2 acquisition budget assuming near-total Broadway League alignment.",
                    "sensory_perceptions": {
                        "sight": "Evelyn Cho signing her withdrawal sheet cleanly beside Greg Okafor.",
                        "hearing": "Morales shutting down his hospitality complaint in ten seconds flat.",
                        "touch_and_kinesthetics": "Phone glass heating against his palm as he messages Hudson Stream's CFO.",
                        "smell": "Stale corridor air.",
                        "taste": "Metallic dryness.",
                    },
                    "triggered_memories": ["Beat 258 Julian rejecting $650,000 flat across St. Mark's walnut table."],
                    "emotions": {"surface_emotion": "stony_executive_silence", "hidden_underlying_emotion": "vengeful_resolve_to_make_an_example_of_astor_and_mansfield"},
                    "needs": ["Stop any more of Diane's remaining 22 houses from following Evelyn Cho before May"],
                    "intentions": "Instruct Hudson Stream's finance desk to review revocation terms on Evelyn Cho's $2.4M autumn streaming advances.",
                    "internal_monologue": "If Evelyn Cho walks off our 29-house portal without paying a commercial price, eight more League owners flip by May first. Pull her autumn advance paper tonight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nadia_patel",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce creative momentum watching Ewan MacAllister chalk two flush brass splines onto St. Mark's spruce without touching Rafael's knee ramp.",
                    "whole_life_pressure": "Act Two pages 88-104 still need blocking before Saturday's double-duty crunch.",
                    "sensory_perceptions": {"sight": "Ewan's brass calipers measuring the exact 22-minute quick-release deck seam.", "hearing": "Devon laughing approvingly as Ewan proves the half-clicked door opens straight onto raw brick.", "touch_and_kinesthetics": "Julian's old steel office key clipped neatly inside her jacket pocket.", "smell": "Fresh sawdust and spruce resin.", "taste": "Ginger tea."},
                    "triggered_memories": ["Beat 285 shutting down Alistair Finch's three-week delay rider in front of Peter Halvorsen."],
                    "emotions": {"surface_emotion": "focused_co_director_relief", "hidden_underlying_emotion": "deep_gratitude_that_julian_never_once_walked_downstairs"},
                    "needs": ["Integrate Ewan's 22-minute channel into Act Two blocking cleanly before Saturday"],
                    "intentions": "Walk Devon and Claire through the exact scene-change counts before evening Homecoming half-hour call.",
                    "internal_monologue": "Ewan solved the spruce reveal in forty minutes without touching Rafael's ramp, and Julian stayed upstairs the entire time. Now let us earn Act Two.",
                    "offscreen_activity": "Finalizes Act Two's 22-minute quick-release spruce deck channel with Devon Brooks, Claire, and Ewan MacAllister cleanly ahead of evening Homecoming.",
                },
            ],
        },
        "screenplay_beat": {"script": script295},
        "player_handoff": {
            "active_dilemma": "Diane Kessler's 29-house wall cracked 22-vs-10, yet Diane pivoted to a binding May 32-house Master Contract audit vote while Victor Chen prepares commercial retaliation.",
            "prompt": "Step forward to Thursday morning, April 13, at 11:00 AM EDT inside FMCS Hearing Room 14B as Commissioner Morales delivers his binding federal mediation order, retiring trg_shubert_alley_clean_glass_showdown and locking the May Master Contract crucible.",
        },
    }

    # =========================================================================
    # BEAT 296: Thu Apr 13, 2028 - 15:00:00Z (11:00 AM EDT / 4:00 PM BST)
    # 26 Federal Plaza, FMCS Hearing Room 14B.
    # RETIRE `trg_shubert_alley_clean_glass_showdown` -> `expired`!
    # PLANT NEW TRIGGER #1: `trg_broadway_clean_glass_master_ratification_window`!
    # Commissioner Morales hands down his binding Federal Mediation Order:
    # 1. Diane's 29-house standstill DENIED; St. Mark (Apr 22) & Cortlandt (Apr 25)
    #    cleared to capture legally under Ewan's brass pins & Equity US perpetual
    #    residuals (with Evelyn Cho's recoupment-indexed ramp!).
    # 2. Hudson Stream enjoined from obstructing independent voter screenings
    #    (Evelyn Cho opens LA & SF partner arthouse screens via Clive/Naomi!).
    # 3. REAL BROADWAY PRICE: Morales refuses to bind Diane's 22 houses by fiat;
    #    all 32 Broadway theatres enter a binding May Master Contract Ratification
    #    Vote gated on Apr 22 & Apr 25 clearing <= 16.0 dB federal hardware audit,
    #    verified recoupment math, and >= 92.0% commercial box office!
    # =========================================================================
    p296 = (
        "Nineteen hours later on Thursday morning, April 13, at eleven o'clock EDT inside FMCS Hearing Room 14B, "
        "I sit beside Greg Okafor, Priya Subramanian, Martha Rosen, Alistair Finch, and Evelyn Cho opposite Diane Kessler and Victor Chen "
        "as Commissioner Raymond Morales reads his binding Federal Mediation Order into the record. "
        "Hearing Morales deny Diane's standstill petition outright, clear St. Mark's April twenty-second and Cortlandt's April twenty-fifth Clean-Glass captures under federal hardware observation, "
        "enjoin Hudson Stream from obstructing our expanded Los Angeles and San Francisco independent Tony voter screenings, AND simultaneously bolt Diane's real Broadway test onto May, "
        "binding all thirty-two Broadway League houses to a live May Master Contract Ratification Vote strictly contingent on both April captures clearing sixteen-point-zero decibels, honest recoupment-indexed accounting, and ninety-two-point-zero percent box office, "
        "I countersign Greg's Equity US ledger cleanly to close April tenth's showdown and lock May's crucible in broad daylight: "
        "\"Stamp our April Tenth Shubert Alley Clean-Glass Showdown fulfilled and permanently retired on open Equity US and Equity UK minutes, Greg and Priya: Diane Kessler's standstill is dead, St. Mark captures April twenty-second, Cortlandt captures April twenty-fifth, and Los Angeles and San Francisco open clean glass to our missing hundred forty-eight Tony voters. "
        "Now plant Commissioner Morales's May Broadway Clean-Glass Master Ratification Window straight into union ink beside it: zero shortcuts, zero federal coercion over Miss Kessler's twenty-two houses, sixteen-point-zero decibels verified live on Ewan MacAllister's brass pins, recoupment-indexed perpetual residuals audited cleanly for Miss Cho's seven houses, and ninety-two-point-zero percent box office proving commercial gravity before all thirty-two Broadway theatres cast their final May ballot. "
        "See you on West Forty-Fourth Street on April twenty-second, Diane.\""
    )

    script296 = "\n".join([
        "INT. 26 FEDERAL PLAZA - FMCS HEARING ROOM 14B - LATE MORNING",
        "",
        "11:00 AM EDT / 4:00 PM BST. Pale April light hits stamped federal pages. Commissioner Morales slides identical bound orders across scratched oak before Julian, Greg, Priya, Martha, Alistair, Evelyn Cho, Diane Kessler, and Victor Chen.",
        "",
        "MORALES",
        f"""Binding FMCS Mediation Order entered at eleven-oh-one AM. One: the Broadway League's standstill petition is DENIED. St. Mark Repertory on April twenty-second and Cortlandt Theatre on April twenty-fifth are legally cleared to execute brass-pinned Clean-Glass live captures under Equity US's recoupment-indexed perpetual residual schedule! Two: Hudson Stream Global and the League are enjoined from interfering with independent Tony voter screenings, including Miss Cho's newly partnered Los Angeles and San Francisco arthouse venues! {sc("N", "rule_or_effect", "trg_shubert_alley_clean_glass_showdown", 100, {"activation_status": "active -> expired"}, "Commissioner Morales denied the 29-house standstill, cleared Apr 22 & Apr 25 Clean-Glass captures, and protected independent voter screenings, retiring trg_shubert_alley_clean_glass_showdown cleanly", trigger_id="trg_shubert_alley_clean_glass_showdown")}""",
        "",
        "Morales holds up one square hand cutting off Martha's exhale, sliding a sharp glance straight onto Greg Okafor and Alistair Finch.",
        "",
        "MORALES",
        "Three, and hear the real teeth before anybody shakes hands: this agency refuses to impose perpetual residuals onto Miss Kessler's remaining twenty-two League houses by federal fiat. Instead, all thirty-two Broadway houses enter a binding May Master Contract Ratification Vote. Both April twenty-second and April twenty-fifth must pass my federal observer's sixteen-point-zero-decibel fixed-glass audit, verify recoupment-indexed commercial books, and hold ninety-two-point-zero percent box office. Fail one mark, and Miss Kessler puts Hudson Stream's thirty-six-month sunset straight onto Broadway's five-year ballot!",
        "",
        "DIANE",
        "Fair federal teeth, Commissioner. Ten houses against twenty-two heading into May, and one technical glitch or commercial dip hands Broadway back to sane multi-employer terms. Count every decibel, Julian.",
        "",
        "EVELYN CHO",
        "Clive Henshaw just confirmed Silver Lake and San Francisco arthouse screens lock green this weekend for those hundred forty-eight West Coast voters, Martha. Now let us prove Clean-Glass prints honest money in nine days.",
        "",
        "ALISTAIR",
        "April twenty-second on Forty-Fourth Street, April twenty-fifth on Forty-Fifth Street: two brass-pinned nights to flip seven more League houses before May! Splendid sport, Diane!",
        "",
        "JULIAN",
        f"""Stamp our April Tenth Shubert Alley Clean-Glass Showdown fulfilled and permanently retired on open Equity US and Equity UK minutes, Greg and Priya: Diane Kessler's standstill is dead, St. Mark captures April twenty-second, Cortlandt captures April twenty-fifth, and Los Angeles and San Francisco open clean glass to our missing hundred forty-eight Tony voters. Now plant Commissioner Morales's May Broadway Clean-Glass Master Ratification Window straight into union ink beside it: zero shortcuts, zero federal coercion over Miss Kessler's twenty-two houses, sixteen-point-zero decibels verified live on Ewan MacAllister's brass pins, recoupment-indexed perpetual residuals audited cleanly for Miss Cho's seven houses, and ninety-two-point-zero percent box office proving commercial gravity before all thirty-two Broadway theatres cast their final May ballot. See you on West Forty-Fourth Street on April twenty-second, Diane. {sc("N", "rule_or_effect", "trg_broadway_clean_glass_master_ratification_window", 100, {"name": "The May 2028 Broadway Clean-Glass Master Contract Ratification Window", "activation_status": "active", "condition": "Governs the federal FMCS May 2028 32-house Broadway Master Contract ratification vote (currently 10 Clean-Glass/independent houses vs. Diane Kessler's 22 locked League houses): requires BOTH St. Mark (Apr 22) and Cortlandt (Apr 25) to pass Commissioner Morales's <= 16.0 dB fixed brass-pinned hardware audit, verify Evelyn Cho's recoupment-indexed perpetual residual accounting, and maintain >= 92.0% paid capacity to win a 17-of-32 Broadway majority; failing any compliance bar lets Diane Kessler and Victor Chen lock Hudson Stream's 36-month sunset buyout into Broadway's 5-year master agreement.", "exceptions": ["Certified municipal force majeure power or venue closure verified by Equity US and FMCS"], "hard_invariants": ["Forbids trading perpetual US residuals for a 36-month sunset or bypassing the 16.0 dB fixed-lens brass pin seal to settle May's 32-house vote"], "intensity_driver": "fmcs_order_10_vs_22_broadway_houses_poised_for_apr_22_apr_25_and_may_master_vote", "cooldown_or_timer_hours": 672.0}, "Planted Commissioner Morales's May 2028 32-house Broadway Master Contract Ratification Window", trigger_id="trg_broadway_clean_glass_master_ratification_window", targets=["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_evelyn_cho", "npc_clive", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel"])}""",
        "",
        "GREG",
        "April Tenth Showdown retired cleanly at eleven-oh-nine AM! May Master Ratification Window live across all thirty-two Broadway houses!",
    ])

    beat296 = {
        "turn_metadata": {
            "beat_id": 296,
            "scene_title": "Morales's Order: The May Crucible",
            "location_id": "loc_fmcs_federal_plaza",
            "in_world_timestamp": "2028-04-13T15:00:00Z",
            "in_world_day_label": "Thursday, Apr 13, 2028 - 11:00 AM EDT",
        },
        "author_simulation": {
            "time_step_duration": "19 hours",
            "calendar_check": "Advances monotonically from Beat 295 (Wed Apr 12, 2028 20:00:00Z) to Thu Apr 13, 2028 15:00:00Z (11:00 AM EDT / 4:00 PM BST).",
            "why_cut_here": "Cuts right as trg_shubert_alley_clean_glass_showdown retires cleanly and trg_broadway_clean_glass_master_ratification_window locks Broadway's May 32-house final reckoning onto Apr 22 and Apr 25.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Both camps want binding federal ground rules from Commissioner Morales governing April captures and Broadway's permanent five-year contract",
                    "what_if_they_fail": "Failing Morales's <= 16.0 dB audit or 92.0% floor hands Broadway's five-year master agreement to Victor Chen's 36-month sunset buyout",
                    "why_now": "Thursday 11 AM binding written FMCS mediation order resolving Monday's 29-house standstill petition",
                },
                "value_charge_flip": "fmcs_verdict: standstill_broken -> harder_may_32_house_gauntlet",
                "active_opposition_and_clock": "9 days to St. Mark Apr 22 capture + 12 days to Cortlandt Apr 25 capture + May 32-house vote (10 vs 22, needing 7 more houses for 17)",
                "someone_behaves_badly": None,
            },
            "core_problem": "Breaking Diane Kessler's standstill only earns the right to prove Clean-Glass under federal audit while needing 7 more wavering commercial houses to carry May's 32-house vote.",
            "pressure_and_dilemma": "Yes, St. Mark and Cortlandt win April's capture window, BUT at the steep cost of zero margin for technical error or box-office softness heading into May.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work-hour federal order; Grove Street parity stays clean offstage."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Morales's 92.0% commercial floor raises the bar 2.0 points above Clause Four's 90.0% trigger."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "LA and SF arthouse screens now join NYC, Chicago, and London to reach the remaining 148 Tony voters."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Advances cleanly from survival defense to May's industry-wide Broadway codification battle."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Julian remains wholly off The Open House floor as Nadia and Devon push into full Act Two blocking."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Uptown Act Two rehearsals continue under Clause Four without founder steering."},
                {"trigger_id": "trg_shubert_alley_clean_glass_showdown", "status": "expired_explicitly", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_nadia_patel", "npc_devon_brooks", "npc_tessa", "npc_naomi"], "interaction_or_collision": "Explicitly fulfilled and retired upon Morales's binding April 13 order, handing off straight to trg_broadway_clean_glass_master_ratification_window."},
            ],
            "who_knows_what": {
                "npc_raymond_morales": {
                    "knows": ["Standstill denied, Apr 22 and Apr 25 cleared under federal hardware observation", "32-house Broadway Master Contract vote set for May (10 vs 22)", "Independent LA/SF voter screenings legally protected"],
                    "falsely_believes": ["Both sides will now keep the commercial fight strictly inside hardware audits and box-office numbers"],
                    "hides": ["Dry Bronx admiration watching a 26-year-old's union precedent and a Mayfair producer crack a 29-house wall"],
                    "must_not_know": ["That Victor Chen is quietly preparing to pull $2.4M in Hudson Stream autumn advances from Evelyn Cho's theatres"],
                    "nested_tom": ["Morales believes Diane Kessler still holds a real mathematical path to win May if either April capture slips"],
                },
                "npc_priya": {
                    "knows": ["trg_shubert_alley_clean_glass_showdown retired cleanly", "Equity US recoupment-indexed perpetual residuals stand cleared for both April captures", "May needs 7 more Broadway houses to reach 17 of 32"],
                    "falsely_believes": ["Morales's injunction against voter obstruction will also deter Victor Chen from hitting Evelyn Cho financially"],
                    "hides": ["Quiet exhilaration watching London's Clean-Glass template survive American federal mediation"],
                    "must_not_know": ["That Hudson Stream's finance desk is already drafting Evelyn Cho's $2.4M advance cancellation notice"],
                    "nested_tom": ["Priya believes Ewan MacAllister's brass pins hitting under 16.0 dB next week will be decisive for wavering League owners"],
                },
            },
            "cause_and_effect": "Beat 295 cracked Diane's 29-house wall to 22-vs-10 while Diane demanded a May ratification audit -> Because Morales denies the standstill, protects LA/SF voter screenings, and binds all 32 houses to May's audited Master Contract vote, trg_shubert_alley_clean_glass_showdown retires cleanly and trg_broadway_clean_glass_master_ratification_window activates -> Irreversible consequence: April 22 (St. Mark) and April 25 (Cortlandt) become live federal proof tests deciding Broadway's five-year streaming law.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_raymond_morales",
                    "obvious_cliche_reaction": "Awards St. Mark total victory and mandates perpetual residuals across all 32 Broadway theatres immediately.",
                    "original_chosen_reaction": "Breaks the boycott cleanly yet refuses federal fiat over 22 skeptical houses, imposing a brutal <= 16.0 dB and 92.0% live proof test for May's ballot.",
                    "new_light_reframe": "Preserves real institutional gravity and builds genuine Series Finale tension for Chunk 22.",
                    "voice_fingerprint_check": "Blunt, constitutionally scrupulous federal mediator voice belongs uniquely to Raymond Morales.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp focus recognizing this is the exact kind of honest, costed test St. Mark was built to pass.",
                    "whole_life_pressure": "Nine days until St. Mark's Apr 22 capture while Nadia and Devon push into heavy Act Two blocking of The Open House.",
                    "sensory_perceptions": {
                        "sight": "Diane Kessler slipping Morales's stamped order neatly into her red briefcase with zero tremor.",
                        "hearing": "Alistair already trading capture-night math with Evelyn Cho beside the doors.",
                        "touch_and_kinesthetics": "Cool black pen clicking shut after countersigning Greg's union sheet.",
                        "smell": "Stale federal air and damp wool.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Beat 233 Mr. Justice Henderson dismissing Thames Broadcast's injunction while leaving real teeth intact."],
                    "emotions": {"surface_emotion": "razor_may_ratification_resolve", "hidden_underlying_emotion": "quiet_respect_for_morales_keeping_the_stakes_honest"},
                    "needs": ["Support Ewan and Clive's hardware prep without ever crossing onto Nadia and Devon's rehearsal floor"],
                    "intentions": "Head uptown with Martha and Greg to coordinate St. Mark's April 22 capture logistics and leave Act Two strictly to Nadia and Devon.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_evelyn_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Brisk satisfaction blended with real commercial alertness knowing Victor Chen did not blink once during Morales's reading.",
                    "whole_life_pressure": "Her Astor Theatre's spring musical opens previews next Tuesday.",
                    "sensory_perceptions": {
                        "sight": "Victor Chen leaving Room 14B first without glancing back once.",
                        "hearing": "Clive confirming Silver Lake and San Francisco screens via Priya's phone.",
                        "touch_and_kinesthetics": "Cold leather folio pressed tight against her side.",
                        "smell": "Floor polish and rain.",
                        "taste": "Dry mineral water.",
                    },
                    "triggered_memories": ["Diane Kessler's icy line yesterday about commercial investors when Hudson Stream pulls advances."],
                    "emotions": {"surface_emotion": "pragmatic_breakaway_determination", "hidden_underlying_emotion": "uneasy_watchfulness_toward_victor_chen_next_move"},
                    "needs": ["Watch St. Mark and Cortlandt clear 16.0 dB and 92.0% cleanly so seven more League owners feel safe crossing over in May"],
                    "intentions": "Share her LA/SF arthouse partner contacts directly with Clive Henshaw and Martha before returning to 45th Street.",
                    "internal_monologue": "Morales gave us a fair test, and Victor Chen walked out way too quiet. I need my finance manager checking our Hudson Stream advance clauses tonight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_callum",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical fatigue building across his shoulders from rehearsing The Open House by day while playing eight Homecoming shows a week by night.",
                    "whole_life_pressure": "His lower back still needs twenty minutes of hot packs every night after Beat 248's spasm.",
                    "sensory_perceptions": {"sight": "Ewan's newly cut brass spline channel gleaming flush along Beat 1's Sitka spruce.", "hearing": "Devon pushing Simone and Rafael faster across Act Two's kitchen door.", "touch_and_kinesthetics": "Dull ache along his calves standing for the fifth afternoon pass.", "smell": "Fresh pine and stage rosin.", "taste": "Warm chamomile tea."},
                    "triggered_memories": ["Beat 248 Ewan fitting wool felt pads under his chair so he would not blow his back on capture night."],
                    "emotions": {"surface_emotion": "stubborn_glasgow_endurance", "hidden_underlying_emotion": "growing_frustration_at_devon_relentless_afternoon_pace"},
                    "needs": ["Protect his voice and back ahead of eight Homecoming performances and Apr 22 capture"],
                    "intentions": "Push through Thursday's blocking while watching Devon's afternoon stopwatch closely.",
                    "internal_monologue": "Devon has brilliant energy, truly, yet he is not playing two hours of Homecoming every night on top of Act Two. One more six-take sprint and somebody snaps.",
                    "offscreen_activity": "Rehearses Act Two's newly cut brass-spline door reveal under Devon Brooks and Nadia Patel while managing mounting double-duty fatigue.",
                },
            ],
        },
        "screenplay_beat": {"script": script296},
        "player_handoff": {
            "active_dilemma": "FMCS cleared Apr 22 and Apr 25 under Morales's May 32-house Master Ratification Window; meanwhile double-duty fatigue explodes downstairs in Act Two of The Open House.",
            "prompt": "Step forward two days to Saturday afternoon, April 15, at 2:30 PM EDT behind St. Mark's callboard glass as Ewan verifies the 22-minute spruce changeover and Callum Reid snaps hard at Devon Brooks mid-rehearsal.",
        },
    }

    return [(p293, beat293), (p294, beat294), (p295, beat295), (p296, beat296)]


def build_chunk_21_part_c() -> list[tuple[str, dict[str, Any]]]:
    """Beats 297-300: Ewan's Spruce and Act Two's Door, Week Six at Ninety-Seven Point One, Twenty-Eight Pages by Lamplight, Two Clocks on Scottish Spruce."""

    # =========================================================================
    # BEAT 297: Sat Apr 15, 2028 - 18:30:00Z (2:30 PM EDT / 7:30 PM BST)
    # St. Mark Repertory, Backstage Callboard Glass & Mainstage.
    # Julian stays 100% off the directing floor behind Claire's callboard glass
    # discussing Ewan's 22-minute spruce changeover budget with Martha & Ewan.
    # Live friction (`someone_behaves_badly`): double-duty exhaustion explodes!
    # Callum Reid snaps brutally at Devon Brooks when Devon pushes a 6th fast
    # Act Two pass before evening Homecoming curtain & next week's Apr 22 shoot.
    # Nadia Patel steps in peer-to-peer with Clause Four's stopwatch, calls an
    # immediate 15-minute Equity rest, and checks Devon without glancing once at
    # Julian behind the glass!
    # =========================================================================
    p297 = (
        "Two days and three hours and thirty minutes later on Saturday afternoon, April 15, at two-thirty PM EDT inside St. Mark's backstage vestibule behind Claire's glass callboard window, "
        "keeping my boots completely off the mainstage floor while I review Ewan MacAllister's twenty-two-minute flush brass-spline deck changeover budget with Martha Rosen, "
        "I watch real double-duty heat ignite through the open stage door on Act Two pages eighty-eight through one hundred four of The Open House. "
        "After Ewan's newly cut spruce panel unlatches cleanly behind the half-clicked kitchen door to reveal the raw brick fire wall, Devon Brooks snaps for a sixth high-velocity overlap pass at two-forty "
        "and Callum Reid drops his felt-padded chair flat onto the spruce, barking brutally at Devon that five leads are already carrying eight Homecoming shows a week plus April twenty-second's capture while Devon burns their throats dry before Saturday curtain. "
        "Holding wholly silent behind the glass as Nadia Patel steps straight between them with Clause Four's stopwatch, calls a mandatory fifteen-minute Equity rest, and checks Devon's afternoon pace peer-to-peer without a single glance toward the vestibule, "
        "I answer Martha's quiet, stunned murmur strictly on Ewan's carpentry sheet without crossing the threshold: "
        "\"Leave that glass door shut, Martha; you just watched Nadia Patel earn every millimeter of my old steel key in twelve seconds flat without once checking whether I was standing behind the pane. "
        "Approve Ewan's full overtime invoice for the flush brass-spline deck channel so Claire's twenty-two-minute turnaround protects Rafael's eighty-six-second ramp cleanly tonight, "
        "and let Nadia and Devon fix their own rehearsal schedule before five o'clock. "
        "My job is helping Greg and Priya protect April twenty-second's federal audit upstairs, not managing their floor.\""
    )

    script297 = "\n".join([
        "INT. ST. MARK REPERTORY - CALLBOARD VESTIBULE & MAINSTAGE - AFTERNOON",
        "",
        "2:30 PM EDT / 7:30 PM BST. Through open stage-door glass, Ewan's newly cut Sitka spruce trap panel clicks flush behind Act Two's half-clicked kitchen door. Julian, Martha, and Ewan stay strictly inside the vestibule as Devon claps for a sixth pass onstage.",
        "",
        "DEVON",
        "Reset top of page ninety-two, everybody! Faster on the threshold cross, Callum, hit Simone's tail before the door swings past raw brick! Take six, go!",
        "",
        "Callum sets his felt-padded wooden chair down hard onto the spruce, chest heaving as sharp Glasgow temper breaks clean across the bright work-lights.",
        "",
        "CALLUM",
        f"""Stop clapping at me, Devon! Five of us are rehearsing Act Two from ten to four AND playing eight ninety-six-percent Homecoming shows a week with a federal live capture seven days out! You are driving my back and Simone's voice into the dirt chasing take six two hours before Saturday curtain! {sc("M", "person_or_agent", "npc_callum", 25, {"emotional": "stubborn_glasgow_endurance -> sharp_double_duty_burnout_flare"}, "Callum snapped brutally at Devon over relentless double-duty pacing ahead of Saturday curtain")}""",
        "",
        "DEVON",
        "Nobody asked you to coast through Act Two, Callum! If that door reveal turns polite on page ninety-two, the entire second act dies on its feet!",
        "",
        "Before Rafael or Hannah can jump in, Nadia Patel steps squarely between Callum's chair and Devon, holding Claire's stopwatch aloft with cool, unmistakable command.",
        "",
        "NADIA PATEL",
        f"""Clock stopped at two-forty-one, Devon! Callum is dead right on Equity rest hours, and you are burning our actors' evening voices chasing velocity we already nailed on take four! Fifteen-minute vocal and back break right now, Claire! And Devon, we cut Act Two runs to three high-focus passes daily until April twenty-second clears, or we invoke Clause Four before Monday! {sc("M", "person_or_agent", "npc_nadia_patel", 25, {"emotional": "focused_co_director_relief -> sovereign_peer_floor_command"}, "Nadia checked Devon's double-duty overdrive cleanly with zero backward glance toward Julian")}""",
        "",
        "Devon freezes two beats, exhaling one sharp, sheepish laugh as he drops his rolled script onto his hip.",
        "",
        "DEVON",
        f"""Fair shot, Callum; fair stop, Nadia. Take four WAS sharp, and I got greedy on six. Take fifteen, everybody; sorry I pushed past your evening tank, Callum. {sc("M", "person_or_agent", "npc_devon_brooks", 25, {"emotional": "crisp_protective_co_director_command -> humbled_co_directing_balance"}, "Devon accepted Nadia's peer check and apologized cleanly to Callum")}""",
        "",
        "Behind the vestibule glass, Martha stares quietly at the stage where nobody once looked toward Julian's silhouette.",
        "",
        "MARTHA",
        "Did you see that, Julian? Not one pair of eyes glanced toward this glass, not even when Callum blew his stack. And Ewan says his flush brass spline flips the entire floor in twenty-one minutes flat.",
        "",
        "EWAN",
        "Twenty-one minutes and forty seconds timed twice, Martha, zero play on Rafael's knee ramp! Just sign my BECTU timber slip so I start St. Mark's mezzanine camera baffles Monday morning.",
        "",
        "JULIAN",
        f"""Leave that glass door shut, Martha; you just watched Nadia Patel earn every millimeter of my old steel key in twelve seconds flat without once checking whether I was standing behind the pane. Approve Ewan's full overtime invoice for the flush brass-spline deck channel so Claire's twenty-two-minute turnaround protects Rafael's eighty-six-second ramp cleanly tonight, and let Nadia and Devon fix their own rehearsal schedule before five o'clock. My job is helping Greg and Priya protect April twenty-second's federal audit upstairs, not managing their floor. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_st_mark_stage", "emotional": "razor_may_ratification_resolve -> quiet_unshakeable_succession_awe"}, "Julian stayed strictly off the directing floor behind glass as Nadia and Devon resolved Act Two friction independently")}""",
    ])

    beat297 = {
        "turn_metadata": {
            "beat_id": 297,
            "scene_title": "Ewan's Spruce and Act Two's Door",
            "location_id": "loc_st_mark_stage",
            "in_world_timestamp": "2028-04-15T18:30:00Z",
            "in_world_day_label": "Saturday, Apr 15, 2028 - 2:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 3 hours 30 minutes",
            "calendar_check": "Advances monotonically from Beat 296 (Thu Apr 13, 2028 15:00:00Z) to Sat Apr 15, 2028 18:30:00Z (2:30 PM EDT / 7:30 PM BST).",
            "why_cut_here": "Cuts cleanly on Nadia Patel checking Devon Brooks's overdrive peer-to-peer while Julian stays completely outside the glass approving Ewan's 22-minute spruce changeover.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Callum Reid wants physical and vocal preservation from Devon Brooks while Nadia Patel wants co-directing discipline that protects both Act Two and Homecoming",
                    "what_if_they_fail": "Overworked leads blow their voices or backs before Saturday curtain and next week's federal Apr 22 Clean-Glass capture",
                    "why_now": "Double-duty rehearsal-plus-eight-shows schedule hits peak physical friction seven days before Apr 22",
                },
                "value_charge_flip": "co_directing_pressure: rehearsal_burnout_clash -> self_correcting_peer_command",
                "active_opposition_and_clock": "7 days to Apr 22 federal capture + Equity weekly rehearsal-plus-performance ceiling tightening fast",
                "someone_behaves_badly": "Devon pushes a sixth sprint pass ignoring evening performance fatigue, and Callum snaps bluntly across the stage accusing him of burning the cast out.",
            },
            "core_problem": "Running brand-new Act Two rehearsals by day while carrying 97%-sold Homecoming performances by night strains human bodies to their union limit.",
            "pressure_and_dilemma": "Can Nadia and Devon protect cast bodies AND finish Act Two without Martha postponing May's World Premiere?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work hours; Simone works onstage wholly under Nadia and Devon."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Full union BECTU/US carpentry overtime honored transparently for Ewan's 22-minute brass-spline deck."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Callum asserts peer vocal/back safety cleanly on behalf of all five equal leads."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Evening Homecoming performances and Apr 22 capture remain safeguarded."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Julian remains behind the vestibule glass; zero actors look for founder intervention during a real blowup."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "firing", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Nadia invokes Clause Four's stopwatch authority cleanly to check Devon's pace and protect cast health."},
                {"trigger_id": "trg_broadway_clean_glass_master_ratification_window", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_evelyn_cho", "npc_clive", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel"], "interaction_or_collision": "Ewan prepares St. Mark's mezzanine wool baffles Monday to clear Morales's <= 16.0 dB federal bar."},
            ],
            "who_knows_what": {
                "npc_nadia_patel": {
                    "knows": ["Callum and the cast are feeling severe double-duty strain ahead of Apr 22", "Devon accepted her peer stop cleanly", "Ewan's brass spline flips the deck in 21m40s"],
                    "falsely_believes": ["Cutting to three daily passes alone keeps them safely beneath Equity's weekly maximum rehearsal-plus-performance ceiling"],
                    "hides": ["Quiet relief seeing Devon apologize to Callum instead of escalating into ego war"],
                    "must_not_know": ["That Equity's scheduling steward is about to flag them only 2.5 hours below weekly union limits tomorrow evening"],
                    "nested_tom": ["Nadia believes Devon respects her stopwatch twice as much now that she stood up to him in front of the cast"],
                },
                "npc_callum": {
                    "knows": ["Nadia enforced an immediate 15-minute break and capped Act Two sprints", "Devon owned getting greedy on take six", "Ewan protected Rafael's 86-second ramp cleanly"],
                    "falsely_believes": ["His evening back fatigue is the biggest threat to The Open House's May premiere"],
                    "hides": ["Lingering irritation softened immediately by Nadia's crisp intervention"],
                    "must_not_know": ["That Martha is about to threaten delaying The Open House to late June tomorrow over union rest hours"],
                    "nested_tom": ["Callum believes Julian staying behind the glass proved their company truly belongs to its artists"],
                },
            },
            "cause_and_effect": "Beat 296 set a nine-day countdown to Apr 22 while double-duty Act Two rehearsals ramped up -> Because Devon pushes a sixth pass and Callum erupts over evening fatigue, Nadia steps in with Clause Four's stopwatch and checks Devon peer-to-peer while Julian stays strictly off the floor -> Irreversible consequence: Co-directing leadership proves self-correcting under real exhaustion, yet union rest-hour limits are about to collide with Martha's May premiere calendar.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nadia_patel",
                    "obvious_cliche_reaction": "Gently begs both men to calm down and remember they are a family.",
                    "original_chosen_reaction": "Steps straight onto the spruce holding Claire's stopwatch, calls an immediate mandatory 15-minute rest, and warns Devon she will invoke Clause Four before Monday if he pushes past evening tanks.",
                    "new_light_reframe": "Proves Nadia holds genuine directorial spine equal to Devon's kinetic force.",
                    "voice_fingerprint_check": "Crisp, boundary-clear stage discipline belongs uniquely to Nadia Patel.",
                },
                {
                    "character_id": "npc_devon_brooks",
                    "obvious_cliche_reaction": "Storms out threatening to quit the co-directing compact.",
                    "original_chosen_reaction": "Stops two beats, laughs sheepishly admitting take four was sharp and he got greedy on six, and apologizes cleanly to Callum.",
                    "new_light_reframe": "Shows a real adult partnership growing sharper through friction rather than melodrama.",
                    "voice_fingerprint_check": "Blunt, zero-fluff Brooklyn candor belongs strictly to Devon Brooks.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, serene marvel realizing watching Nadia check Devon through glass gave him pure joy with zero impulse to interfere.",
                    "whole_life_pressure": "His unnamed Grove Street legal pad reached nineteen penciled pages at dawn today.",
                    "sensory_perceptions": {
                        "sight": "Nadia holding Claire's stopwatch dead steady between Callum's chair and Devon.",
                        "hearing": "Ewan tapping his pencil proudly against his 21-minute-40-second timing slip.",
                        "touch_and_kinesthetics": "Warm brass of Beat 64's key resting alone in his pocket.",
                        "smell": "Fresh-cut Sitka spruce shavings and rosin.",
                        "taste": "Plain black tea.",
                    },
                    "triggered_memories": ["Beat 274 refusing Rafael's appeal from Row Six when Nadia and Devon first clashed."],
                    "emotions": {"surface_emotion": "quiet_unshakeable_succession_awe", "hidden_underlying_emotion": "warm_pride_watching_nadia_outgrow_every_ceiling"},
                    "needs": ["Keep St. Mark's mezzanine hardware prep and Evelyn Cho's coalition steady ahead of tomorrow's Week Six audit"],
                    "intentions": "Sign off on Ewan's timber slip with Martha and give the cast quiet backstage air before evening half-hour.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Relief over Ewan's 21-minute changeover tangled with rising dread over Equity US weekly hour sheets sitting on her desk upstairs.",
                    "whole_life_pressure": "Week Six box-office returns close tomorrow at 5:45 PM alongside LA/SF voter screening tallies.",
                    "sensory_perceptions": {
                        "sight": "Callum rubbing his lower back while walking slowly toward the green-room kettle.",
                        "hearing": "Nadia enforcing fifteen minutes of vocal rest.",
                        "touch_and_kinesthetics": "Stiff ink pen signing Ewan's overtime sheet against her clipboard.",
                        "smell": "Sawdust and stage-door rain.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Beat 294 snapping at Julian to walk downstairs and being shut down clean."],
                    "emotions": {"surface_emotion": "relieved_producer_respect", "hidden_underlying_emotion": "looming_worry_over_equity_weekly_hour_limits"},
                    "needs": ["Verify exact union hour totals with Greg Okafor before tomorrow's Week Six wrap"],
                    "intentions": "Approve Ewan's overtime and pull Equity's weekly rest-hour ledger upstairs before tonight's curtain.",
                    "internal_monologue": "Nadia handled Devon brilliantly, and Ewan saved our deck. Now if Equity's weekly hour cap flags us tomorrow, May premiere is still in trouble.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_evelyn_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, sharp fury reading an urgent Saturday afternoon letter from Hudson Stream's CFO threatening to pull $2.4M in autumn advances from Astor and Mansfield.",
                    "whole_life_pressure": "Astor Theatre's new musical preview load-in bills clear Wednesday morning.",
                    "sensory_perceptions": {"sight": "Hudson Stream's formal 'Commercial Alignment Review' threat letter glowing on her office screen.", "hearing": "Her theatre general manager warning that losing $2.4M creates a sharp autumn liquidity gap.", "touch_and_kinesthetics": "Chilled glass of water untouched beside her elbow.", "smell": "Leather upholstery and Midtown traffic.", "taste": "Bitter espresso."},
                    "triggered_memories": ["Beat 295 Diane Kessler threatening her about Hudson Stream advances straight across FMCS oak."],
                    "emotions": {"surface_emotion": "iced_defiant_shock", "hidden_underlying_emotion": "real_commercial_fear_for_two_family_owned_houses"},
                    "needs": ["Tell Julian, Greg, and Priya about Victor Chen's $2.4M retaliation threat at tomorrow's Week Six meeting"],
                    "intentions": "Bring Hudson Stream's threat letter directly to St. Mark's mezzanine Sunday at 5:45 PM.",
                    "internal_monologue": "Victor did not even wait forty-eight hours after Morales's order. Two-point-four million in autumn advances held hostage to force my abstention in May.",
                    "offscreen_activity": "Receives Hudson Stream's written threat to pull $2.4M in autumn advances from Astor and Mansfield unless she abstains in May's League vote.",
                },
            ],
        },
        "screenplay_beat": {"script": script297},
        "player_handoff": {
            "active_dilemma": "Nadia Patel and Devon Brooks proved they can self-correct Act Two friction without you; tomorrow evening brings Week Six's audited box office, LA/SF voter tallies, Victor Chen's $2.4M retaliation against Evelyn Cho, and an Equity rest-hour crisis.",
            "prompt": "Step forward to Sunday evening, April 16, at 5:45 PM EDT inside St. Mark's mezzanine lounge for Week Six's audit alongside Martha, Greg, Priya, Evelyn Cho, Alistair, and live links to Chicago and London.",
        },
    }

    # =========================================================================
    # BEAT 298: Sun Apr 16, 2028 - 21:45:00Z (5:45 PM EDT / 10:45 PM BST / 4:45 PM CDT)
    # St. Mark Repertory, Mezzanine Lounge.
    # Week Six hits 97.1% paid capacity (zero discounts! vs Cortlandt 96.6%),
    # AND LA/SF + NYC/Chicago/London screens reach 744 of 800 Tony voters!
    # DOUBLE COUNTER-PUNCH:
    # 1. Evelyn Cho slaps Hudson Stream's letter on the walnut: Victor Chen
    #    just threatened to revoke $2.4M in autumn streaming advances from her
    #    Astor & Mansfield Theatres unless she abstains in May's League vote!
    # 2. Greg Okafor flags that double-duty rehearsals + Homecoming put all
    #    5 leads within 2.5 hours of Equity's weekly maximum cap - Martha
    #    demands pushing The Open House World Premiere back to late June!
    # =========================================================================
    p298 = (
        "Twenty-seven hours and fifteen minutes later on Sunday evening, April 16, at five-forty-five PM EDT around St. Mark's walnut mezzanine table, "
        "I sit beside Martha Rosen, Greg Okafor, Priya Subramanian, Evelyn Cho, Alistair Finch, Daniel, Nadia Patel, and Devon Brooks while Naomi Delgado in Chicago and Tessa Byrne in London join live on screen. "
        "Seconds after Martha stamps Week Six at ninety-seven-point-one percent paid capacity beating Cortlandt's ninety-six-point-six AND Clive confirms our newly linked Silver Lake and San Francisco arthouse screens lifted verified Tony voter reach to seven hundred forty-four of eight hundred, "
        "two hard Broadway blows slam onto the walnut at once: Evelyn Cho lays down Hudson Stream's Saturday threat to yank two-point-four million dollars in autumn digital advances from her Astor and Mansfield Theatres unless she abstains in May's thirty-two-house vote, "
        "AND Greg Okafor warns Equity's scheduling steward clocked our five double-duty leads within two and a half hours of weekly maximum rest limits, prompting Martha to demand pushing The Open House World Premiere back into late June. "
        "Looking calmly across Evelyn's threat letter first and Nadia and Devon's steady faces second, I refuse to fold either front: "
        "\"Ninety-seven-point-one percent on five equal names and seven hundred forty-four of eight hundred Tony voters reached cleanly across five cities: thank you, Naomi, Tessa, and Clive. "
        "Now hear me dead clear on Victor Chen's two-point-four-million squeeze against Astor and Mansfield, Evelyn: that exact intimidation letter goes straight into Priya's federal Sherman Act supplement tomorrow morning, AND Clive already rings Copenhagen tonight to see whether Nordic Art-House plus our Transatlantic Co-Op Cinema Network can backstop independent Broadway captures if Hudson Stream pulls a single dime. "
        "As for pushing The Open House into late June, Martha, my steel key is NOT on my belt anymore: give Nadia Patel, Devon Brooks, Claire, and Daniel until Friday three-thirty hardware check to bring us an airtight Split-Deck tech plan that honors every single minute of Equity rest without cutting one Homecoming curtain.\""
    )

    script298 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - EARLY EVENING",
        "",
        "5:45 PM EDT / 10:45 PM BST / 4:45 PM CDT. Martha stamps St. Mark's 97.1% Week Six sheet beside Cortlandt's 96.6% as Naomi in Chicago and Tessa in London watch on screen.",
        "",
        "MARTHA",
        f"""Week Six audited NINETY-SEVEN-POINT-ONE percent paid capacity, edging Cortlandt's ninety-six-point-six! With Silver Lake and San Francisco joining NYC, Chicago, and London, Clive verified SEVEN HUNDRED FORTY-FOUR of eight hundred Tony voters reached clean! {sc("W", "group_or_faction", "grp_production_equity", 50, {"resources": "week_six_97_1pct_and_744_of_800_tony_voters_reached_across_five_cities"}, "St. Mark climbed to 97.1% paid capacity and expanded independent Tony voter reach to 744 of 800 across NYC, Chicago, London, LA, and SF")}""",
        "",
        "NAOMI (ON SCREEN)",
        "Seven hundred forty-four of eight hundred without paying Victor a nickel! Lakeview is cheering loud!",
        "",
        "Evelyn Cho slides a blue-bordered Hudson Stream CFO letter across walnut.",
        "",
        "EVELYN CHO",
        f"""Hold applause: yesterday Hudson Stream threatened to revoke two-point-four million dollars in autumn digital advances from my Astor and Mansfield Theatres unless I abstain in May's thirty-two-house vote! Three partner owners are already shaking! {sc("M", "person_or_agent", "npc_evelyn_cho", 50, {"emotional": "pragmatic_breakaway_determination -> fierce_cornered_commercial_alarm", "knowledge_gained": "Hudson Stream threatened to revoke $2.4M in autumn advances from Astor and Mansfield unless she abstains in May"}, "Evelyn Cho revealed Victor Chen's $2.4M commercial advance retaliation threatening her 7-house breakaway")}""",
        "",
        "GREG",
        "And add an Equity scheduling wall, Nadia and Devon: rehearsing Act Two by day plus eight Homecoming shows puts all five leads within two and a half hours of weekly union limits!",
        "",
        "MARTHA",
        "Two and a half hours from union penalties six days before April twenty-second?! Push The Open House World Premiere back into late June!",
        "",
        "DEVON",
        "Push to June and you bury it after Tony season, Martha! Give us five days to solve Split-Deck tech inside union rest rules!",
        "",
        "NADIA PATEL",
        "Zero cast rest touched, Greg; we bring Ewan's twenty-two-minute spline schedule Friday three-thirty!",
        "",
        "JULIAN",
        f"""Ninety-seven-point-one percent on five equal names and seven hundred forty-four of eight hundred Tony voters reached cleanly across five cities: thank you, Naomi, Tessa, and Clive. Now hear me dead clear on Victor Chen's two-point-four-million squeeze against Astor and Mansfield, Evelyn: that exact intimidation letter goes straight into Priya's federal Sherman Act supplement tomorrow morning, AND Clive already rings Copenhagen tonight to see whether Nordic Art-House plus our Transatlantic Co-Op Cinema Network can backstop independent Broadway captures if Hudson Stream pulls a single dime. As for pushing The Open House into late June, Martha, my steel key is NOT on my belt anymore: give Nadia Patel, Devon Brooks, Claire, and Daniel until Friday three-thirty hardware check to bring us an airtight Split-Deck tech plan that honors every single minute of Equity rest without cutting one Homecoming curtain. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_st_mark_mezzanine", "emotional": "quiet_unshakeable_succession_awe -> razor_dual_crisis_command"}, "Julian mobilized Nordic/Co-Op counter-financing for Evelyn Cho while protecting Nadia and Devon's independent Friday tech deadline")}""",
        "",
        "TESSA (ON SCREEN)",
        "Ten-fifty PM London time, Evelyn: Royal Court and Nordic Art-House beat corporate cancellation once in November; ring Copenhagen tonight, Clive, we will stand beside Astor and Mansfield!",
    ])

    beat298 = {
        "turn_metadata": {
            "beat_id": 298,
            "scene_title": "Week Six at Ninety-Seven Point One",
            "location_id": "loc_st_mark_mezzanine",
            "in_world_timestamp": "2028-04-16T21:45:00Z",
            "in_world_day_label": "Sunday, Apr 16, 2028 - 5:45 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 3 hours 15 minutes",
            "calendar_check": "Advances monotonically from Beat 297 (Sat Apr 15, 2028 18:30:00Z) to Sun Apr 16, 2028 21:45:00Z (5:45 PM EDT / 10:45 PM BST / 4:45 PM CDT).",
            "why_cut_here": "Cuts at heightened double jeopardy: Victor Chen's $2.4M advance threat hits Evelyn Cho's 7-house coalition right as Equity's 2.5-hour rest-limit crunch threatens The Open House's May World Premiere.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Evelyn Cho wants commercial protection against Victor Chen's $2.4M threat while Nadia and Devon want five days from Martha to save The Open House's May premiere inside union limits",
                    "what_if_they_fail": "Evelyn's 3 shaking partner owners fold back to Diane Kessler before May, OR The Open House slips out of May's Season 5 culmination",
                    "why_now": "Six days before Apr 22 federal capture as double-duty cast hours hit 2.5 hours from Equity's cap",
                },
                "value_charge_flip": "momentum: 97_1pct_and_744_voters -> twin_retaliation_and_rest_cap_squeeze",
                "active_opposition_and_clock": "Victor Chen's $2.4M threat to Evelyn Cho + 2.5-hour Equity rest margin + Fri Apr 21 3:30 PM hardware & tech deadline",
                "someone_behaves_badly": "Victor Chen uses $2.4M in unrelated commercial streaming advances to coerce Evelyn Cho's May vote, and Martha briskly tries to shelve Nadia and Devon's May premiere.",
            },
            "core_problem": "Winning on artistic merit and voter reach triggers asymmetric commercial retaliation and real human scheduling ceilings.",
            "pressure_and_dilemma": "Can Nordic Art-House/Co-Op backstop Evelyn Cho's independent Broadway houses while Nadia and Devon solve Split-Deck tech without cutting a single minute of cast rest?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work-hour Sunday audit; Simone rests downstairs ahead of Monday dark day."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Week Six hits 97.1% clearing Morales's 92.0% floor by 5.1 points while London backs Evelyn Cho."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "744 of 800 Tony voters reached cleanly while Equity protects the five equal leads' weekly rest ceiling."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Victor Chen's $2.4M threat tests whether the 10-house anti-lockout coalition holds into May."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Julian defends Nadia and Devon's full scheduling sovereignty against Martha's June delay demand."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "firing", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Nadia and Devon take five days to engineer a Split-Deck Half-Day Tech plan respecting every Equity rest minute."},
                {"trigger_id": "trg_broadway_clean_glass_master_ratification_window", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_evelyn_cho", "npc_clive", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel"], "interaction_or_collision": "Victor Chen's $2.4M advance threat directly targets Evelyn Cho's 7-house bloc ahead of May's 32-house ballot."},
            ],
            "who_knows_what": {
                "npc_evelyn_cho": {
                    "knows": ["St. Mark hit 97.1% and 744 Tony voters across five cities", "Priya is filing Victor's $2.4M threat into federal Sherman Act records tomorrow", "Clive and Tessa are checking Nordic Art-House transatlantic cinema backstop"],
                    "falsely_believes": ["Threatening Sherman Act disclosure alone will make Victor Chen back off revoking her $2.4M advance"],
                    "hides": ["Genuine relief hearing Tessa Byrne pledge London solidarity without treating her like a charity case"],
                    "must_not_know": ["That Victor Chen is still going to execute the $2.4M revocation on April 25 straight after Cortlandt's capture"],
                    "nested_tom": ["Evelyn believes Alistair Finch is quietly calculating whether joining Nordic's Broadway pool boosts his own West 45th profits"],
                },
                "npc_nadia_patel": {
                    "knows": ["Five leads sit 2.5 hours from Equity's weekly maximum cap", "Martha tried pushing The Open House into late June", "Julian backed giving them until Friday 3:30 PM to build a clean Split-Deck tech plan"],
                    "falsely_believes": ["Solving the Split-Deck tech calendar before Friday solves the hardest test ahead of May previews"],
                    "hides": ["Fierce determination refusing to let The Open House slip out of May's spotlight"],
                    "must_not_know": ["That Act Two's half-clicked door lighting cue is still going to force a live Clause Four deadlock during Apr 28 first tech"],
                    "nested_tom": ["Nadia believes Devon and Claire can cut 6 redundant cue hours cleanly using Ewan's 22-minute brass spline"],
                },
            },
            "cause_and_effect": "Beat 297 revealed real double-duty exhaustion while Victor Chen prepared commercial retaliation -> Because Evelyn Cho brings Victor's $2.4M advance threat and Greg flags the 2.5-hour Equity rest limit, Martha demands delaying The Open House to June while Julian mobilizes Nordic/Co-Op backing and gives Nadia and Devon until Friday 3:30 PM -> Irreversible consequence: Both Broadway's May coalition and The Open House's May World Premiere converge onto Friday's hardware & tech gate.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Cheerfully approves May premiere regardless of union rest rules.",
                    "original_chosen_reaction": "Immediately demands pushing The Open House four weeks into late June to protect Homecoming and avoid an automatic Equity penalty.",
                    "new_light_reframe": "Creates real, justified internal conflict between producer prudence and co-directors' creative calendar.",
                    "voice_fingerprint_check": "Unflinching ledger-first urgency belongs uniquely to Martha Rosen.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Calm structural clarity spotting the exact parallel between Thames Broadcast's £90K school revenge and Victor Chen's $2.4M advance revenge.",
                    "whole_life_pressure": "Six days until St. Mark's Apr 22 federal capture while Simone's double-duty fatigue shows quietly beneath her poise.",
                    "sensory_perceptions": {
                        "sight": "Evelyn Cho's sharp fingers gripping the blue-bordered Hudson Stream CFO letter.",
                        "hearing": "Tessa's crisp London solidarity crackling over the speaker beside Naomi's Chicago cheer.",
                        "touch_and_kinesthetics": "Warmth of Beat 64's lone brass key in his pocket.",
                        "smell": "Evening coffee and rain mist drifting from West 44th.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Beat 234 answering Thames Broadcast's £90K cancellation with regional cinema math instead of panic."],
                    "emotions": {"surface_emotion": "razor_dual_crisis_command", "hidden_underlying_emotion": "quiet_tenderness_noticing_how_tired_simone_looked_after_matinee"},
                    "needs": ["Hold Evelyn Cho's 7-house bloc steady with Clive and protect Simone's rest on Grove Street"],
                    "intentions": "Connect Clive directly to Evelyn's finance manager after the call, then walk home quietly to Grove Street.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp Mayfair calculation seeing an extraordinary commercial opportunity if Hudson Stream vacates Evelyn Cho's autumn digital slots.",
                    "whole_life_pressure": "Cortlandt's Apr 25 capture still needs Clive's final balcony focus check next Monday.",
                    "sensory_perceptions": {
                        "sight": "Evelyn Cho's $2.4M Hudson Stream figure printed clean in black ink.",
                        "hearing": "Tessa naming Nordic Art-House's transatlantic cinema pool.",
                        "touch_and_kinesthetics": "Gold fountain pen turning once between his thumb and forefinger.",
                        "smell": "Walnut polish and wool.",
                        "taste": "Dry scotch remembered from dinner.",
                    },
                    "triggered_memories": ["Beat 252 realizing Lady Justice Ashworth's 3-0 ruling doubled his European cinema grosses overnight."],
                    "emotions": {"surface_emotion": "cool_calculating_mayfair_attention", "hidden_underlying_emotion": "amused_excitement_spotting_victor_chen_strategic_blunder"},
                    "needs": ["Keep Evelyn Cho's 7 houses firmly out of Diane's column so Broadway Clean-Glass clears May's vote"],
                    "intentions": "Invite Evelyn Cho for quiet breakfast coffee Tuesday morning to explore co-presenting transatlantic Clean-Glass prints alongside Nordic.",
                    "internal_monologue": "Victor Chen threatening to walk away from two prime Broadway houses over a grudge? If Nordic and Mayfair step into those autumn dates under Clean-Glass, we own half of Midtown.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Bone-deep physical tiredness from five days of Act Two blocking plus eight 97.1% Homecoming performances.",
                    "whole_life_pressure": "Her mother called from Boston asking whether she will actually have two days off after Tony nominations.",
                    "sensory_perceptions": {"sight": "Her Grove Street kitchen kettle steaming softly in low amber dusk.", "hearing": "Rain tapping fire-escape iron outside.", "touch_and_kinesthetics": "Warm wool socks and aching calves propped on an oak stool.", "smell": "Chamomile and lemon.", "taste": "Warm honey water."},
                    "triggered_memories": ["Beat 292 Julian's four penciled pages resting quietly beside the lamp."],
                    "emotions": {"surface_emotion": "deep_honest_physical_fatigue", "hidden_underlying_emotion": "curious_warmth_wondering_how_far_julian_new_pages_have_grown"},
                    "needs": ["Rest her voice cleanly on Monday dark day and talk honestly with Julian Tuesday night"],
                    "intentions": "Steep hot tea and rest her vocal cords completely through tomorrow's dark day.",
                    "internal_monologue": "Ninety-seven-point-one percent, eight shows, and five days of Act Two. Thank God tomorrow is dark day; Tuesday night I want to hear one paragraph of what Julian has been writing at dawn.",
                    "offscreen_activity": "Rests her voice completely on Grove Street ahead of Monday dark day while Julian's yellow legal pad stack quietly grows toward twenty-eight penciled pages.",
                },
            ],
        },
        "screenplay_beat": {"script": script298},
        "player_handoff": {
            "active_dilemma": "Victor Chen's $2.4M threat hangs over Evelyn Cho's 7 houses and Nadia & Devon race toward Friday's Split-Deck tech deadline; meanwhile Julian's unnamed handwritten pages on Grove Street have grown quietly to twenty-eight.",
            "prompt": "Step forward to Tuesday night, April 18, at 10:25 PM EDT inside Simone's Grove Street walk-up under trg_offstage_parity_vow as Simone asks to hear four raw lines from your twenty-eight handwritten pages aloud.",
        },
    }

    # =========================================================================
    # BEAT 299: Wed Apr 19, 2028 - 02:25:00Z (Tue Apr 18, 10:25 PM EDT)
    # Simone's 4th-Floor Grove Street Walk-Up, West Village.
    # EARNED GROVE STREET PARITY - INTIMACY SEQUENCE #2
    # (50% non-graphic soft-erotic adult prose / 50% crisp HBO fade-to-black!)
    # Both phones dark beside Beat 64's brass key in stoneware dish.
    # Julian's unnamed yellow legal pad stack now holds 28 handwritten pages!
    # Under Offstage Parity, Simone admits her real double-duty physical fatigue
    # AND asks Julian to read 4 raw unpolished penciled lines aloud - zero
    # director armor, terrifying vulnerability, met with luminous adult warmth
    # and unhurried consensual sensual intimacy before crisp FADE TO BLACK.
    # =========================================================================
    p299 = (
        "Two days and four hours and forty minutes later on Tuesday night, April 18, at ten-twenty-five PM EDT inside Simone's fourth-floor Grove Street walk-up "
        "after Tuesday's ninety-seven-point-two-percent evening curtain and a quiet dinner downstairs, I switch both our phones completely dark beside Beat Sixty-Four's lone brass key in the stoneware dish "
        "under one low amber lamp where my plain yellow legal pads now sit stacked twenty-eight penciled pages thick. "
        "When Simone leans back against the oak counter admitting honestly how bone-tired her calves and voice feel juggling Nadia and Devon's Act Two against eight Homecoming shows, "
        "and then asks softly under our Offstage Parity Rule to hear just four raw, unedited lines from page twenty-eight aloud before we leave the kitchen, "
        "I feel my pulse jump harder than it did at Federal Plaza, pick up the top yellow sheet without polishing a single syllable, and answer her completely unarmored: "
        "\"Both phones dark beside Beat Sixty-Four's key, zero Hudson Stream or Equity hour sheets crossing this latch tonight. "
        "You never have to play iron lead actress inside your own kitchen, Simone; eight shows a week on top of Act Two would drop anybody to their knees. "
        "And here are four raw lines straight off page twenty-eight, zero rewrite, zero director voice: 'Nobody locks a door because they hate the hallway. They lock it because they forgot how to sit at an empty table without counting who left first. Pull the chair out anyway. Let the cold air stay.' "
        "There it is, unedited and shaking slightly in my hand; now set the yellow pad down and come close to me.\""
    )

    script299 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - NIGHT",
        "",
        "10:25 PM EDT / 3:25 AM BST (Wed Apr 19). Spring breeze stirs sheer curtains above quiet brick. One amber lamp warms Beat 64's brass key in the dish, two dark phones, and a twenty-eight-page stack of penciled yellow pads. Simone rests by the oak counter in cream silk.",
        "",
        "SIMONE",
        f"""Take my honest Offstage Parity line first, Julian: my calves ache straight to the bone from eight Homecoming shows on top of Act Two, and yesterday I wondered if my voice would survive Saturday. Now pay me back straight: twenty-eight penciled pages by my lamp, and you still have not read four lines aloud. Read off the top sheet unedited. {sc("M", "person_or_agent", "npc_simone", 25, {"location": "loc_simone_apartment", "emotional": "deeply_grounded_intimate_devotion -> unguarded_weary_tender_curiosity"}, "Simone admitted her double-duty fatigue openly and invited Julian to share four unedited lines of his new writing")}""",
        "",
        "Julian lifts the top yellow sheet, fingers unsteady in warm light.",
        "",
        "JULIAN",
        f"""Both phones dark beside Beat Sixty-Four's key, zero Hudson Stream or Equity hour sheets crossing this latch tonight. You never have to play iron lead actress inside your own kitchen, Simone; eight shows a week on top of Act Two would drop anybody to their knees. And here are four raw lines straight off page twenty-eight, zero rewrite, zero director voice: 'Nobody locks a door because they hate the hallway. They lock it because they forgot how to sit at an empty table without counting who left first. Pull the chair out anyway. Let the cold air stay.' There it is, unedited and shaking slightly in my hand; now set the yellow pad down and come close to me. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_simone_apartment", "emotional": "razor_dual_crisis_command -> radiant_unarmored_creative_exposure"}, "Julian read four raw handwritten lines from his 28-page manuscript aloud to Simone completely unarmored")} {sc("N", "rule_or_effect", "trg_offstage_parity_vow", 25, {"activation_status": "firing", "intensity_level": "twenty_eight_pages_aloud_unarmored_grove_street_intimacy"}, "Offstage Parity Rule deepened as Julian shared raw creative vulnerability with Simone", trigger_id="trg_offstage_parity_vow")}""",
        "",
        "Simone stands still two quiet beats, gently laying his yellow sheet safe beside the lamp.",
        "",
        "SIMONE",
        "God, Julian... 'Pull the chair out anyway. Let the cold air stay.' Not one director trick inside those lines, just a man who stopped counting exits. Keep writing every dawn you want. Right now let me hold you until both our shoulders drop.",
        "",
        "She steps into his arms, lips parting warm beneath his deep, unhurried kiss as his palms glide down smooth cream silk along her waist and aching lower back.",
        "",
        "SIMONE",
        "Stay slow right here. Let me feel your mouth warm along my neck and your hands steady over my spine.",
        "",
        "His lips trace from the corner of her mouth along her heated jaw to the pulse below her ear and smooth collarbone as her fingers ease open his linen shirt over warm skin.",
        "",
        "SIMONE",
        f"""Right there. Zero stopwatches, just your warmth holding me straight through to morning. Come inside with me now. {sc("M", "person_or_agent", "npc_simone", 25, {"emotional": "unguarded_weary_tender_curiosity -> deeply_restored_intimate_peace"}, "Simone and Julian met in deeply restorative consensual adult closeness on Grove Street")}""",
        "",
        "Warm palms ease the silk strap off her shoulder as she kisses him deep beside the bedroom arch and clicks the lamp dark.",
        "",
        "FADE TO BLACK.",
    ])

    beat299 = {
        "turn_metadata": {
            "beat_id": 299,
            "scene_title": "Twenty-Eight Pages by Lamplight",
            "location_id": "loc_simone_apartment",
            "in_world_timestamp": "2028-04-19T02:25:00Z",
            "in_world_day_label": "Tuesday, Apr 18, 2028 - 10:25 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 4 hours 40 minutes",
            "calendar_check": "Advances monotonically from Beat 298 (Sun Apr 16, 2028 21:45:00Z) to Wed Apr 19, 2028 02:25:00Z (Tue Apr 18, 10:25 PM EDT / Wed 3:25 AM BST).",
            "why_cut_here": "Cuts cleanly on crisp HBO fade-to-black after Julian reads four raw lines of his 28-page manuscript completely unarmored and shares restorative consensual adult intimacy with Simone.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Simone wants Julian to share four raw unedited lines of his new writing aloud without armor after admitting her own double-duty exhaustion",
                    "what_if_they_fail": "Julian hides his new creative self behind dry modesty, keeping part of his inner life guarded offstage",
                    "why_now": "Three days before Friday's hardware & Split-Deck tech gate and four days before St. Mark's Apr 22 federal live capture",
                },
                "value_charge_flip": "creative_identity: private_hidden_pages -> witnessed_equal_vulnerability",
                "active_opposition_and_clock": "Fri Apr 21 3:30 PM federal hardware check & Split-Deck tech deadline + Sat Apr 22 Broadway Clean-Glass Capture",
                "someone_behaves_badly": None,
            },
            "core_problem": "Starting an original piece of art from scratch after surrendering institutional power requires risking genuine unpolished exposure in front of the person who knows you best.",
            "pressure_and_dilemma": "Can Julian read four raw penciled lines aloud with shaking hands while Simone drops her lead-actress resilience beside him?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "firing", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Fires at full depth: both phones dark beside Beat 64's brass key, mutual vulnerability honored completely."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Left cleanly outside Grove Street's deadbolt until sunrise."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Off-duty; Simone honors her own human fatigue honestly offstage."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Paused outside Grove Street ahead of Friday's hardware seal."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Julian's 28 handwritten pages deepen his genuine post-founder artistic rebirth without competing with The Open House."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "suppressed_by_context", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Nadia and Devon finalize their Split-Deck tech schedule offstage with Claire."},
                {"trigger_id": "trg_broadway_clean_glass_master_ratification_window", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_evelyn_cho", "npc_clive", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel"], "interaction_or_collision": "Federal capture audit resumes Friday at 3:30 PM."},
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": ["Julian has written 28 raw handwritten pages at dawn", "Four lines aloud carried stark, unvarnished emotional honesty free of old director tricks", "Julian honored her fatigue without trying to manage her schedule"],
                    "falsely_believes": ["Nadia and Devon's Split-Deck tech schedule will pass Martha's scrutiny easily on Friday"],
                    "hides": ["Quiet awe realizing she just fell in love with a brand-new chapter of Julian Kaczmarek"],
                    "must_not_know": ["That Clive Henshaw and Ewan MacAllister are wrestling with a stubborn mezzanine AC hum at St. Mark right now"],
                    "nested_tom": ["Simone believes Julian's hands stopped shaking the second she set the yellow page safely beside the lamp"],
                },
            },
            "cause_and_effect": "Beat 292 planted Julian's first four penciled pages -> Because Simone admits her double-duty fatigue and asks to hear four unedited lines from page twenty-eight, Julian drops his last creative guard and shares deeply restorative adult intimacy -> Irreversible consequence: Julian's next artistic life stands witnessed in daylight beside Simone ahead of the final Broadway gauntlet.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Immediately urges Julian to submit his 28 pages to Martha and Royal Court for next season.",
                    "original_chosen_reaction": "Echoes his exact line with quiet shock, sets the yellow page safely beside the lamp, and tells him to keep writing at dawn with zero eyes over his shoulder.",
                    "new_light_reframe": "Honors his nascent work as private creative flow rather than turning it into another Broadway commodity.",
                    "voice_fingerprint_check": "Grounded, emotionally exact West Village warmth belongs solely to Simone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Startled lightness feeling twenty years of perfectionist armor fall away the instant his four raw lines landed aloud.",
                    "whole_life_pressure": "Friday's 3:30 PM federal acoustic check and Saturday's Apr 22 Clean-Glass capture approach fast.",
                    "sensory_perceptions": {
                        "sight": "Yellow lined paper resting safe beneath the amber lamp beside Beat 64's brass key.",
                        "hearing": "Simone repeating 'Let the cold air stay' softly in the quiet room.",
                        "touch_and_kinesthetics": "Warmth of Simone's palms sliding along his ribs and smooth cream silk under his hands.",
                        "smell": "Warm skin, cotton, and cool West Village air.",
                        "taste": "Soft warmth on her lips.",
                    },
                    "triggered_memories": ["Beat 292 admitting four blank pages scared him more than Diane Kessler."],
                    "emotions": {"surface_emotion": "radiant_unarmored_creative_exposure", "hidden_underlying_emotion": "profound_restorative_belonging"},
                    "needs": ["Hold Simone completely off the clock and let her shoulders drop after a brutal week"],
                    "intentions": "Step away from the lamp and follow Simone into the quiet bedroom.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Physical exhaustion softening into deep emotional safety inside Julian's unhurried warmth.",
                    "whole_life_pressure": "Four days until Saturday night's Apr 22 Broadway Clean-Glass capture across five cities.",
                    "sensory_perceptions": {
                        "sight": "Julian's dark eyes completely open and steady in amber light.",
                        "hearing": "Quiet night air drifting past the fire escape.",
                        "touch_and_kinesthetics": "His steady palms easing the ache across her lower back.",
                        "smell": "Clean linen and warm cedar.",
                        "taste": "Warm lips and quiet breath.",
                    },
                    "triggered_memories": ["Beat 253 Southwark flat where Julian first whispered about building ordinary mornings once the siege ends."],
                    "emotions": {"surface_emotion": "deeply_restored_intimate_peace", "hidden_underlying_emotion": "quiet_certainty_that_julian_new_writing_is_real"},
                    "needs": ["Rest fully in Julian's arms completely off Forty-Fourth Street's clock"],
                    "intentions": "Draw Julian into the darkened bedroom and click the amber lamp off.",
                    "internal_monologue": "Four lines on lined paper and he sounded truer than anything he ever yelled across a loft. Right now the whole week falls off at this doorway.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ewan",
                    "entity_type": "human",
                    "unconscious_effects": "Stubborn Scottish satisfaction fitting double-walled wool baffles around St. Mark's mezzanine camera mount right above Row Nine.",
                    "whole_life_pressure": "Cortlandt's balcony baffles still need his final brass dowel check Monday.",
                    "sensory_perceptions": {"sight": "Clive's digital meter dropping steadily past 16.0 dB toward 15.7 dB in the empty stalls.", "hearing": "Midtown traffic muffled cleanly behind St. Mark's brick doors.", "touch_and_kinesthetics": "Heavy Scottish wool felt warming his palms.", "smell": "Wool lanolin and spruce dust.", "taste": "Hot builders' tea."},
                    "triggered_memories": ["Beat 245 beating Lyttelton's 1970s concrete duct down to 15.8 dB."],
                    "emotions": {"surface_emotion": "fierce_craft_satisfaction", "hidden_underlying_emotion": "quiet_pride_serving_both_44th_and_45th_street"},
                    "needs": ["Lock St. Mark below 16.0 dB cleanly ahead of Friday's federal acoustic check"],
                    "intentions": "Tighten the second brass lock dowel and lock the mezzanine rail for Friday afternoon.",
                    "internal_monologue": "Fifteen-point-seven inside a hundred-year-old Broadway balcony! Let Raymond Morales's federal inspector bring two meters Friday.",
                    "offscreen_activity": "Completes St. Mark's doubled Scottish wool baffle installation with Clive Henshaw ahead of Friday 3:30 PM federal acoustic certification.",
                },
            ],
        },
        "screenplay_beat": {"script": script299},
        "player_handoff": {
            "active_dilemma": "Friday afternoon brings St. Mark's federal <= 16.0 dB acoustic certification 28 hours before Broadway's first Clean-Glass live capture AND Nadia and Devon's deadline to save The Open House's May World Premiere inside Equity rest limits.",
            "prompt": "Fade in Friday afternoon, April 21, at 3:30 PM EDT on St. Mark's mainstage as Priya certifies Ewan's 15.7 dB brass-pinned rig and Nadia Patel and Devon Brooks unveil their Split-Deck Half-Day Tech Protocol.",
        },
    }

    # =========================================================================
    # BEAT 300: Fri Apr 21, 2028 - 19:30:00Z (3:30 PM EDT / 8:30 PM BST)
    # St. Mark Repertory, Mainstage.
    # 28 hours before Broadway's Apr 22 Clean-Glass Capture!
    # 1. Priya Subramanian & Morales's federal observer certify Ewan's doubled
    #    Scottish wool baffles & twin brass pins at 15.7 dB (clearing Morales's
    #    <= 16.0 dB federal bar by 0.3 dB, red tally LED black-taped dead!).
    # 2. Nadia Patel, Devon Brooks, Daniel & Claire answer Martha's June-delay
    #    threat with their Split-Deck Half-Day Tech Protocol using Ewan's 22-min
    #    brass-spline channel cleanly inside Equity rest caps!
    # PLANT NEW TRIGGER #2: `trg_open_house_tech_and_premiere_crucible`!
    # =========================================================================
    p300 = (
        "Two days and seventeen hours and five minutes later past the fade-to-black on Friday afternoon, April 21, at three-thirty PM EDT on St. Mark's work-lit Sitka spruce, "
        "twenty-eight hours before Broadway's first Clean-Glass live capture, I stand quietly beside Martha Rosen, Greg Okafor, and Priya Subramanian as Commissioner Morales's federal observer certifies Ewan MacAllister's doubled wool baffles and Clive Henshaw's brass-pinned wide thirty-five-millimeter lens at fifteen-point-seven decibels, "
        "three-tenths cleanly beneath Morales's sixteen-point-zero federal ceiling with Clive's red tally LED black-taped dead. "
        "Moments later Nadia Patel, Devon Brooks, Daniel, and Claire step onto Beat One's worn white spike tape laying down their audited Split-Deck Half-Day Tech Protocol: "
        "splitting lighting and sound focus into actor-free morning blocks while running Ewan's twenty-two-minute flush brass-spline deck change strictly inside three-hour afternoon windows so all five double-duty leads keep five full hours of Equity rest margin AND hold May's World Premiere of The Open House on schedule without a single founder note from me. "
        "Watching Martha exhale sharp surprise before tearing up her June delay memo, I lock their May premiere crucible straight into Equity US ink without stepping a millimeter onto their floor: "
        "\"Fifteen-point-seven decibels stamped in federal ink, Ewan and Clive, three-tenths under Morales's ceiling with both brass pins locked dead still; tomorrow night at seven-thirty Broadway sees what honest glass looks like across five cities. "
        "And listen to what Nadia Patel, Devon Brooks, Daniel, and Claire just put on Martha's desk without a single suggestion from me: five full hours of union rest cushion preserved while holding May's World Premiere solid. "
        "Stamp our Open House Tech-Week and World Premiere Crucible active on Equity US minutes right now, Greg: zero founder floor override, zero cutting Homecoming's eight weekly curtains, full Clause Four co-director command straight through Friday April twenty-eighth's first full tech run and May's opening curtain. "
        "Go rest your voices tonight, all five of you; tomorrow night makes Broadway history.\""
    )

    script300 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - AFTERNOON",
        "",
        "FADE IN.",
        "",
        "3:30 PM EDT / 8:30 PM BST. Twenty-eight hours to Apr 22 capture. At the rear mezzanine rail, Ewan's doubled wool baffles encase Clive's brass-pinned 35mm lens as Priya checks the Equity decibel meter beside FMCS's federal observer. Below on spruce stand Nadia Patel, Devon Brooks, Daniel, Claire, Martha, Greg, Julian, and all five leads.",
        "",
        "PRIYA",
        f"""Three-thirty-two PM certified jointly with Commissioner Morales's federal acoustic observer: FIFTEEN-POINT-SEVEN decibels across empty stalls, three-tenths cleanly under sixteen-point-zero! Twin machined brass pins sealed tight, zero motorized pan-head, red tally LED black-taped dark! {sc("W", "loc_st_mark_stage", "loc_st_mark_stage", 50, {"physical_condition": "15_7db_doubled_wool_baffles_twin_brass_pins_and_22min_brass_spline_channel_certified"}, "St. Mark passed Morales's federal <= 16.0 dB Clean-Glass acoustic check at 15.7 dB alongside Ewan's 22-minute brass-spline deck")}""",
        "",
        "EWAN",
        "Scottish wool beat London concrete in November and just beat a hundred-year-old Manhattan balcony in April! Cortlandt gets my final dowel check Monday afternoon, Clive!",
        "",
        "Nadia Patel steps calmly onto Beat 1's worn white spike tape beside Devon Brooks and Claire, sliding a crisp color-coded union schedule straight onto Martha's clipboard.",
        "",
        "NADIA PATEL",
        "Before you mention late June again, Martha, read our Split-Deck Half-Day Tech Protocol verified by Greg's scheduling steward ten minutes ago! Claire and Ewan run dry lighting, sound, and twenty-two-minute spline cues strictly actor-free from nine to noon; our five leads work strictly inside three-hour focused afternoon blocks!",
        "",
        "DEVON",
        "That buys back FIVE FULL HOURS under Equity's weekly maximum cap without trimming one second of Homecoming's eight performances! First full tech hits Friday April twenty-eighth at three PM, locking May previews and World Premiere dead on schedule!",
        "",
        "GREG",
        "Equity US scheduling steward signed off at three-twenty-five PM, Martha: zero rest-hour breaches, zero actor overtime penalties, zero founder notes anywhere on the sheet!",
        "",
        "Martha scans Claire's grid twice, then rips her folded June-delay memo neatly down the center with a sharp, unsentimental grin.",
        "",
        "MARTHA",
        f"""Five full hours of union cushion AND May premiere stays alive right inside Tony season?! Damn it, Patel and Brooks, you two just earned every nickel on that callboard key! {sc("M", "person_or_agent", "npc_martha", 25, {"emotional": "sharp_turnaround_panic_friction -> thrilled_unsentimental_co_director_respect"}, "Martha tore up her June delay memo after Nadia and Devon's Split-Deck tech schedule cleared Equity rest limits")}""",
        "",
        "JULIAN",
        f"""Fifteen-point-seven decibels stamped in federal ink, Ewan and Clive, three-tenths under Morales's ceiling with both brass pins locked dead still; tomorrow night at seven-thirty Broadway sees what honest glass looks like across five cities. And listen to what Nadia Patel, Devon Brooks, Daniel, and Claire just put on Martha's desk without a single suggestion from me: five full hours of union rest cushion preserved while holding May's World Premiere solid. Stamp our Open House Tech-Week and World Premiere Crucible active on Equity US minutes right now, Greg: zero founder floor override, zero cutting Homecoming's eight weekly curtains, full Clause Four co-director command straight through Friday April twenty-eighth's first full tech run and May's opening curtain. Go rest your voices tonight, all five of you; tomorrow night makes Broadway history. {sc("N", "rule_or_effect", "trg_open_house_tech_and_premiere_crucible", 100, {"name": "The Open House Split-Deck Tech-Week & May 2028 World Premiere Crucible", "activation_status": "active", "condition": "Governs Nadia Patel & Devon Brooks's Split-Deck Half-Day Tech Protocol on Daniel's complete 118-page The Open House utilizing Ewan MacAllister's 22-minute brass-spline Sitka spruce channel through April 28 First Tech and May 2028 World Premiere Curtain: mandates zero Equity rest-hour breaches across the five double-duty Homecoming leads, full Clause Four 5-minute two-take actor deadlock autonomy, and absolute zero founder floor intervention from Julian Kaczmarek.", "exceptions": ["Formal physical stage safety hold invoked by Production Stage Manager Claire"], "hard_invariants": ["Forbids Julian Kaczmarek from stepping back onto the directing floor or delaying The Open House past May to shield Homecoming"], "intensity_driver": "split_deck_tech_protocol_ratified_for_apr_28_first_tech_and_may_world_premiere", "cooldown_or_timer_hours": 504.0}, "Planted The Open House Split-Deck Tech-Week and May 2028 World Premiere Crucible", trigger_id="trg_open_house_tech_and_premiere_crucible", targets=["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_claire", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "pc_julian"])}""",
        "",
        "SIMONE",
        "Fifteen-point-seven decibels, five hours of real rest, and May premiere locked. See you behind the rail tomorrow night, Julian.",
    ])

    beat300 = {
        "turn_metadata": {
            "beat_id": 300,
            "scene_title": "Two Clocks on Scottish Spruce",
            "location_id": "loc_st_mark_stage",
            "in_world_timestamp": "2028-04-21T19:30:00Z",
            "in_world_day_label": "Friday, Apr 21, 2028 - 3:30 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 17 hours 5 minutes",
            "calendar_check": "Advances monotonically from Beat 299 (Wed Apr 19, 2028 02:25:00Z) to Fri Apr 21, 2028 19:30:00Z (3:30 PM EDT / 8:30 PM BST).",
            "why_cut_here": "Cuts cleanly 28 hours before Broadway's first Clean-Glass capture with 15.7 dB federally stamped and trg_open_house_tech_and_premiere_crucible planted for Apr 28 tech and May's World Premiere.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nadia Patel and Devon Brooks want Martha to tear up her June delay memo while Ewan and Clive need federal <= 16.0 dB certification for tomorrow's Apr 22 capture",
                    "what_if_they_fail": "Breaking 16.0 dB fails Morales's order immediately, and losing May's premiere relegates Daniel's trilogy capstone out of Season 5's spotlight",
                    "why_now": "28 hours before St. Mark's federally observed Apr 22 Broadway Clean-Glass Capture",
                },
                "value_charge_flip": "dual_readiness: rest_cap_and_acoustic_risk -> federally_certified_and_may_premiere_locked",
                "active_opposition_and_clock": "28 hours to Apr 22 St. Mark Capture + Apr 25 Cortlandt Capture + Apr 28 Open House First Tech",
                "someone_behaves_badly": None,
            },
            "core_problem": "Holding federal hardware compliance and Equity human rest limits simultaneously leaves zero margin for sloppy scheduling or ego shortcuts.",
            "pressure_and_dilemma": "Can both April live captures pass Morales's observer spotless AND can Nadia and Devon's Split-Deck tech survive real Act Two lighting/door collision on April 28?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work-hour stage audit; Grove Street closeness steadies both ahead of capture eve."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Open-ledger Equity rest compliance stays ironclad without cutting Homecoming curtains."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Five hours of union rest cushion safeguarded ahead of tomorrow's five-city Clean-Glass capture."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "St. Mark certifies 15.7 dB brass-pinned fixed glass on Broadway for the first time in history."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Nadia and Devon defeat Martha's June delay entirely on their own Split-Deck craft."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "firing", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Escalates smoothly into newly planted trg_open_house_tech_and_premiere_crucible for May's World Premiere."},
                {"trigger_id": "trg_broadway_clean_glass_master_ratification_window", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_evelyn_cho", "npc_clive", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel"], "interaction_or_collision": "Pre-capture hardware bar cleared cleanly at 15.7 dB (<= 16.0 dB federal requirement) ahead of tomorrow night."},
            ],
            "who_knows_what": {
                "npc_daniel": {
                    "knows": ["St. Mark's brass-pinned camera passed at 15.7 dB with red tally LED taped dark", "Nadia and Devon locked May's World Premiere of The Open House cleanly inside union rest hours"],
                    "falsely_believes": ["Tomorrow night's Manhattan capture will feel calmer than Lyttelton's November gale"],
                    "hides": ["Quiet awe seeing his 118-page trilogy capstone stay on track for May without burning out five actors"],
                    "must_not_know": ["That an FDNY ambulance siren will wail past West 44th Street right inside Act Two's final ten-second silence tomorrow night"],
                    "nested_tom": ["Daniel believes Julian will keep his red veto pen honored completely from behind the rail tomorrow"],
                },
                "npc_clive": {
                    "knows": ["St. Mark passed 15.7 dB federal certification cleanly", "All five independent cinema cities (NYC, Chicago, London, LA, SF) test green on uncompressed fiber"],
                    "falsely_believes": ["Cortlandt's Tuesday Apr 25 capture will close the commercial drama smoothly"],
                    "hides": ["Fierce craft pride planting Clean-Glass permanently onto Broadway"],
                    "must_not_know": ["That Victor Chen will formally execute his $2.4M advance cancellation against Evelyn Cho on Tuesday Apr 25 right before Cortlandt bows"],
                    "nested_tom": ["Clive believes Copenhagen's Nordic board will back Evelyn Cho if Hudson Stream actually pulls the trigger"],
                },
            },
            "cause_and_effect": "Beat 298 threatened May's premiere over Equity rest limits -> Because Ewan certifies 15.7 dB baffles and Nadia and Devon unveil their Split-Deck Half-Day Tech Protocol preserving five hours of union rest cushion, Martha tears up her June delay memo and Julian plants trg_open_house_tech_and_premiere_crucible -> Irreversible consequence: Both Broadway's historic Apr 22 capture and The Open House's May World Premiere stand armed for Season 5's endgame.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Still clings stubbornly to delaying premiere just to create artificial conflict.",
                    "original_chosen_reaction": "Checks the union-approved five-hour cushion twice and tears her own June-delay memo in half on the spot with blunt Broadway respect.",
                    "new_light_reframe": "Rewards Nadia and Devon's concrete operational problem-solving with genuine earned authority.",
                    "voice_fingerprint_check": "Crisp, unsentimental ledger-driven pivot belongs strictly to Martha Rosen.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, grounded equilibrium watching Ewan's brass pins and Nadia's schedule lock together without him stepping onto a single plank.",
                    "whole_life_pressure": "Twenty-eight hours until St. Mark's live federal capture while Evelyn Cho waits for Copenhagen's formal cinema reply.",
                    "sensory_perceptions": {
                        "sight": "Martha tearing her folded June-delay memo neatly above Beat 1's worn white spike tape.",
                        "hearing": "Priya reading fifteen-point-seven decibels straight into Morales's observer's recorder.",
                        "touch_and_kinesthetics": "Hands easy at his sides beside Greg's open union ledger.",
                        "smell": "Kiln-dried Sitka spruce and wool baffle felt.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 245 watching Daniel inspect Clive's wide viewfinder at Lyttelton and Clive taping the red tally light dark."],
                    "emotions": {"surface_emotion": "composed_pre_capture_conviction", "hidden_underlying_emotion": "fierce_gratitude_seeing_every_piece_stand_on_its_own_legs"},
                    "needs": ["Keep tomorrow night's Broadway capture pure, unhurried, and federally spotless"],
                    "intentions": "Confirm fiber handshakes with Clive and Naomi's Chicago booth, then let the five leads sleep clean tonight.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nadia_patel",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp triumph keeping May's World Premiere alive strictly through operational precision rather than argument.",
                    "whole_life_pressure": "Act Two lighting cues still need two early mornings with Claire before April 28 first tech.",
                    "sensory_perceptions": {
                        "sight": "Torn halves of Martha's June-delay memo dropping into the wing bin.",
                        "hearing": "Devon exhaling low beside her as Greg stamps the new crucible.",
                        "touch_and_kinesthetics": "Steel director's office key steady inside her jacket pocket.",
                        "smell": "Pine boards and hot theatrical lamps.",
                        "taste": "Cardamom tea.",
                    },
                    "triggered_memories": ["Beat 297 checking Devon's stopwatch pace when Callum flared over evening fatigue."],
                    "emotions": {"surface_emotion": "crisp_vindicated_co_director_poise", "hidden_underlying_emotion": "quiet_thrill_watching_may_premiere_stay_locked"},
                    "needs": ["Protect cast rest tomorrow night during St. Mark's capture and crush Apr 28 first tech"],
                    "intentions": "Walk Devon and Claire through Monday morning's actor-free Split-Deck cue map before heading home.",
                    "internal_monologue": "Five hours of union cushion and May premiere stays in ink. Tomorrow belongs to Homecoming's glass; Friday belongs to The Open House.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_diane_kessler",
                    "entity_type": "human",
                    "unconscious_effects": "Razor-cold calculation lining up her remaining 22 League landlords for an emergency supermajority block ahead of May.",
                    "whole_life_pressure": "Two mid-sized landlords among her 22 rang asking whether St. Mark actually cleared 15.7 dB today.",
                    "sensory_perceptions": {"sight": "A 22-theatre League roll call open across her Midtown mahogany desk.", "hearing": "Victor Chen confirming Hudson Stream's $2.4M revocation notice to Evelyn Cho is dated for Tuesday afternoon.", "touch_and_kinesthetics": "Heavy red fountain pen poised beside May's 75% voting rule.", "smell": "Polished mahogany and Midtown espresso.", "taste": "Dry mineral water."},
                    "triggered_memories": ["Beat 295 Evelyn Cho walking 7 houses out of Room 14B in broad daylight."],
                    "emotions": {"surface_emotion": "iced_strategic_steel", "hidden_underlying_emotion": "fierce_resolve_to_keep_22_houses_locked_through_may"},
                    "needs": ["Hold at least 16 of 22 remaining League houses solid in May and punish Evelyn Cho's defection visibly"],
                    "intentions": "Prepare the League's emergency May voting charter and wait for Victor Chen's Tuesday strike against Evelyn Cho.",
                    "internal_monologue": "Fifteen-point-seven decibels proves their carpenter is good, nothing more. The second Victor revokes two-point-four million from Astor and Mansfield Tuesday, none of my twenty-two houses dare cross that line.",
                    "offscreen_activity": "Coordinates with Victor Chen on Tuesday's $2.4M advance revocation against Evelyn Cho while rallying her 22 locked Broadway League houses.",
                },
            ],
        },
        "screenplay_beat": {"script": script300},
        "player_handoff": {
            "active_dilemma": "St. Mark cleared 15.7 dB federally and Nadia & Devon locked The Open House's May premiere crucible; tomorrow night Broadway executes its first Clean-Glass live capture under Morales's federal observer.",
            "prompt": "Step forward to Saturday night, April 22, at 9:56 PM EDT at St. Mark's darkened rear rail as five sovereign leads hold Act Two's final ten-second silence straight through a wailing West 44th Street siren across five cities.",
        },
    }

    return [(p297, beat297), (p298, beat298), (p299, beat299), (p300, beat300)]


def build_chunk_21_part_d() -> list[tuple[str, dict[str, Any]]]:
    """Beats 301-304: Clean-Glass on West Forty-Fourth, Shubert Alley Two Houses in Glass, The Open House First Tech Without the Founder, Season 5 Act III Cliffhanger Eve of the Final Curtain."""

    # =========================================================================
    # BEAT 301: Sun Apr 23, 2028 - 01:56:00Z (Sat Apr 22, 9:56 PM EDT / 2:56 AM BST / 8:56 PM CDT)
    # St. Mark Repertory, Mainstage & Rear Mezzanine Rail.
    # BROADWAY'S FIRST EQUITY US CLEAN-GLASS LIVE CAPTURE!
    # 15.7 dB unbroken on Ewan's twin brass pins & doubled wool baffles under
    # Commissioner Morales's federal observer! During Act Two's final 10-second
    # stillness, an FDNY siren wails past West 44th Street - all five leads hold
    # straight through the Manhattan street noise without blinking once!
    # Daniel caps his red veto pen; federal observer stamps St. Mark Audit PASSED!
    # =========================================================================
    p301 = (
        "Thirty hours and twenty-six minutes later on Saturday night, April 22, at nine-fifty-six PM EDT at the darkened rear mezzanine rail of a sold-out St. Mark Repertory, "
        "standing motionless beside Daniel, Greg Okafor, Priya Subramanian, Clive Henshaw, Ewan MacAllister, Evelyn Cho, and Commissioner Morales's federal observer while our week hits ninety-seven-point-four percent paid capacity, "
        "I watch Broadway's first brass-pinned Clean-Glass live capture hold fifteen-point-seven decibels spotless inside Clive's single unmoving thirty-five-millimeter wide frame across five hundred seats and five independent cinema cities. "
        "Right inside Act Two's closing ten-second stillness, as Rafael glides dead level across Ewan's flush spruce ramp and Hannah and Imogen glide Callum's felt-padded chair silently onto Beat One's worn white spike tape, "
        "a fire siren wails sharp down West Forty-Fourth Street past the brick alley doors, and all five leads hold their exact breath straight through real Manhattan street noise until blackout detonates across New York, Chicago's Music Box, London's Royal Court, Silver Lake, and San Francisco. "
        "Watching Daniel cap his red veto pen calmly and Morales's federal observer stamp St. Mark's Audit One PASSED spotless, I keep my voice low beside the blackened baffle box: "
        "\"Ten unbroken seconds straight through a Forty-Fourth Street siren inside one unmoving wide lens at fifteen-point-seven decibels, Daniel: Broadway did not blink once. "
        "Thank you for keeping your red pen honest straight to blackout, and thank you for capping it on live Manhattan truth. "
        "Stamp Audit One PASSED under Commissioner Morales's federal seal, Greg and Priya: zero pan, zero zoom, zero buyouts, ninety-seven-point-four percent paid capacity, and five cities standing on their feet in real time. "
        "See you across Shubert Alley at Cortlandt Theatre Tuesday night, Alistair and Evelyn; one house cleared in glass, one more to go before May.\""
    )

    script301 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE & REAR MEZZANINE RAIL - NIGHT",
        "",
        "9:56 PM EDT / 2:56 AM BST (Sun Apr 23) / 8:56 PM CDT. Inside Clive's unmoving brass-pinned 35mm wide frame, Amber Nine narrows over Ewan's Sitka spruce. Rafael glides level across the flush ramp; Hannah and Imogen glide Callum's felt chair silently. An FDNY siren wails past West 44th Street right inside Act Two's final ten-second stillness. None of the five leads flinches before blackout erupts across 500 seats.",
        "",
        "CLIVE",
        f"""Nine-fifty-six PM! Fifteen-point-seven decibels unbroken across two hours thirty-six minutes! Zero zoom, zero pan, both brass pins sealed spotless, and all five cities held green through blackout: Chicago Music Box, London Royal Court, Silver Lake, and San Francisco! {sc("W", "group_or_faction", "grp_production_equity", 50, {"resources": "st_mark_apr_22_broadway_clean_glass_capture_passed_15_7db_across_five_cities"}, "St. Mark completed Broadway's first Clean-Glass live capture at 15.7 dB across five independent cinema cities")}""",
        "",
        "Daniel stares two quiet beats at Clive's unmoving wide monitor as five linked actors take one flat bow, then slowly clicks the cap onto his red veto pen.",
        "",
        "DANIEL",
        f"""A fire truck screamed past West Forty-Fourth Street right on count six, and Simone and Imogen breathed straight through it without stealing one blink. Zero veto invoked, Greg. Put Broadway in the archive. {sc("M", "person_or_agent", "npc_daniel", 25, {"emotional": "profound_unarmored_artistic_peace -> quiet_historic_broadway_vindication"}, "Daniel capped his red veto pen after five leads held Act Two's silence through a live Manhattan siren")}""",
        "",
        "PRIYA",
        "Commissioner Morales's federal observer just signed Audit One PASSED in ink at nine-fifty-eight PM! Zero moving glass, fifteen-point-seven decibels, full recoupment-indexed perpetual Equity US residuals certified!",
        "",
        "Beside the blackened wool baffle, Evelyn Cho lifts her phone showing glowing box-office confirmations from Los Angeles and San Francisco, genuine exhilaration breaking through her cool polish.",
        "",
        "EVELYN CHO",
        "Seven hundred fifty-eight of eight hundred Tony voters just verified clean, Martha, AND two of Diane Kessler's wavering Manhattan landlords sitting in Row Nine just whispered they want to see my recoupment spreadsheet Monday!",
        "",
        "EWAN",
        "Scottish wool felt and two Clydeside brass pins beat Forty-Fourth Street sirens dead cold! Tuesday night we seal Cortlandt Theatre across the alley!",
        "",
        "JULIAN",
        f"""Ten unbroken seconds straight through a Forty-Fourth Street siren inside one unmoving wide lens at fifteen-point-seven decibels, Daniel: Broadway did not blink once. Thank you for keeping your red pen honest straight to blackout, and thank you for capping it on live Manhattan truth. Stamp Audit One PASSED under Commissioner Morales's federal seal, Greg and Priya: zero pan, zero zoom, zero buyouts, ninety-seven-point-four percent paid capacity, and five cities standing on their feet in real time. See you across Shubert Alley at Cortlandt Theatre Tuesday night, Alistair and Evelyn; one house cleared in glass, one more to go before May. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_st_mark_stage", "emotional": "composed_pre_capture_conviction -> serene_historic_broadway_pride"}, "Julian certified Broadway's first Clean-Glass capture passed spotless under federal seal")}""",
        "",
        "CLAIRE (OVER HEADSET)",
        "House lights full at nine-fifty-nine PM, zero technical faults, zero director notes! Rest up, everybody; Tuesday night belongs to West Forty-Fifth Street!",
    ])

    beat301 = {
        "turn_metadata": {
            "beat_id": 301,
            "scene_title": "Clean-Glass on West Forty-Fourth",
            "location_id": "loc_st_mark_stage",
            "in_world_timestamp": "2028-04-23T01:56:00Z",
            "in_world_day_label": "Saturday, Apr 22, 2028 - 9:56 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "1 day 6 hours 26 minutes",
            "calendar_check": "Advances monotonically from Beat 300 (Fri Apr 21, 2028 19:30:00Z) to Sun Apr 23, 2028 01:56:00Z (Sat Apr 22, 9:56 PM EDT / Sun 2:56 AM BST / Sat 8:56 PM CDT).",
            "why_cut_here": "Cuts at peak Act III triumph as Broadway's first Clean-Glass capture clears Morales's federal observer at 15.7 dB straight through a West 44th Street siren while setting up Cortlandt's Apr 25 capture.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The Co-Op wants federal Audit One certification and uncompromised live truth across five cities without Daniel invoking his veto",
                    "what_if_they_fail": "Breaking 16.0 dB or losing live presence hands Diane Kessler Broadway's five-year Master Contract by default",
                    "why_now": "Live Apr 22 federally observed Broadway Clean-Glass capture night under Morales's order",
                },
                "value_charge_flip": "broadway_proof: contested_theory -> federally_stamped_manhattan_fact",
                "active_opposition_and_clock": "Cortlandt Theatre Apr 25 federal Audit Two in 72 hours + Victor Chen preparing his Tuesday $2.4M strike against Evelyn Cho",
                "someone_behaves_badly": None,
            },
            "core_problem": "Live theatre on West 44th Street refuses controlled studio silence, testing whether unmoving Clean-Glass honors real Manhattan noise instead of hiding it.",
            "pressure_and_dilemma": "Can five equal leads hold ten seconds of stillness through a roaring Broadway siren inside one unmoving lens, proving Clean-Glass works in commercial Manhattan?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Simone commands the stage equally with four peers while Julian watches wholly hands-off."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Week Seven paces at 97.4% paid capacity with zero discounts."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads breathe through a West 44th Street siren and take one flat bow across five cities (758 Tony voters verified)."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "First Broadway Clean-Glass capture completes spotless under Equity US perpetual residuals."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Nadia Patel and Devon Brooks watch calmly from the back row ahead of Apr 28 first tech."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Split-Deck rest hours preserved all five leads' voices spotless for tonight's capture."},
                {"trigger_id": "trg_broadway_clean_glass_master_ratification_window", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_evelyn_cho", "npc_clive", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel"], "interaction_or_collision": "Audit One of Two PASSED federally at 15.7 dB (<= 16.0 dB), impressing two wavering League landlords in Row Nine."},
                {"trigger_id": "trg_open_house_tech_and_premiere_crucible", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_claire", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "pc_julian"], "interaction_or_collision": "Six days remain until Apr 28 First Tech of The Open House."},
            ],
            "who_knows_what": {
                "npc_evelyn_cho": {
                    "knows": ["St. Mark cleared federal Audit One at 15.7 dB", "Two wavering League landlords in Row Nine asked for her recoupment spreadsheet Monday", "758 Tony voters verified clean across five cities"],
                    "falsely_believes": ["Two wavering landlords asking for spreadsheets means Victor Chen will hesitate to burn bridges with Astor and Mansfield"],
                    "hides": ["Genuine, bright thrill realizing Clean-Glass just captured Manhattan's imagination"],
                    "must_not_know": ["That Victor Chen is going to pull the trigger on her $2.4M advance cancellation at 5:00 PM Tuesday right before Cortlandt's capture"],
                    "nested_tom": ["Evelyn believes Diane Kessler will panic the second she hears two of her 22 landlords sat in Row Nine tonight"],
                },
                "npc_daniel": {
                    "knows": ["All five leads held Act Two's silence straight through a West 44th Street fire siren", "Clive's unmoving wide lens passed at 15.7 dB with zero zoom"],
                    "falsely_believes": ["Once Cortlandt clears Tuesday night, May's League vote will roll cleanly in their favor"],
                    "hides": ["Deep, unsentimental gratitude toward Julian, Simone, and Clive for honoring his silence across two continents"],
                    "must_not_know": ["That his 118-page Open House Act Two lighting cue will trigger a blistering live Clause Four deadlock during Apr 28 first tech"],
                    "nested_tom": ["Daniel believes Julian looks completely at peace watching from behind the rail without an office key"],
                },
            },
            "cause_and_effect": "Beat 300 certified 15.7 dB hardware and five hours of cast rest -> Because all five leads hold ten seconds of stillness through a real West 44th Street siren inside Clive's unmoving brass-pinned wide lens, Daniel caps his red pen and Morales's observer stamps Audit One PASSED -> Irreversible consequence: Broadway Clean-Glass stands federally proven on West 44th Street, drawing wavering League landlords toward Evelyn Cho and pushing Victor Chen to strike hard Tuesday.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Delivers a sweeping curtain speech celebrating the triumph of live art over streaming.",
                    "original_chosen_reaction": "Quietly points out the fire truck screaming past West 44th on count six and caps his red pen with dry New York understatement.",
                    "new_light_reframe": "Makes Broadway Clean-Glass feel grounded in real Manhattan air rather than sanitized myth.",
                    "voice_fingerprint_check": "Dry, unsentimental Brooklyn playwright voice belongs strictly to Daniel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, luminous stillness realizing his journey from Beat 1's brass click to Ewan's silent brass pins just came full circle on West 44th Street.",
                    "whole_life_pressure": "Cortlandt's Apr 25 federal capture runs in 72 hours, and his Grove Street manuscript waits quietly at thirty-one pages.",
                    "sensory_perceptions": {
                        "sight": "Five linked equal leads bowing flat across Ewan's Sitka spruce under warm house lights.",
                        "hearing": "Roaring five-hundred-seat applause mixing with the distant fade of the 44th Street siren.",
                        "touch_and_kinesthetics": "Cool wooden rail beneath his empty hands.",
                        "smell": "Warm house velvet and pine.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 1 clicking a tarnished brass lighter on this exact address seventeen months ago."],
                    "emotions": {"surface_emotion": "serene_historic_broadway_pride", "hidden_underlying_emotion": "watchful_alertness_waiting_for_victor_chen_counterblow"},
                    "needs": ["Keep Cortlandt spotless Tuesday and protect Evelyn Cho's 7-house bloc from Hudson Stream retaliation"],
                    "intentions": "Meet Simone at the stage door once bows clear and walk quietly down to Grove Street.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clive",
                    "entity_type": "human",
                    "unconscious_effects": "Deep artistic relief watching his unmoving wide lens earn Broadway's federal seal.",
                    "whole_life_pressure": "Copenhagen's Nordic Art-House board convenes Monday morning on Evelyn Cho's potential $2.4M backstop.",
                    "sensory_perceptions": {
                        "sight": "Five green uplink bars glowing steady beside his black-taped tally diode.",
                        "hearing": "Naomi Delgado cheering briefly over Chicago's booth intercom.",
                        "touch_and_kinesthetics": "Warm steel handle of Ewan's baffled camera casing.",
                        "smell": "Warm electronics and Scottish wool.",
                        "taste": "Lukewarm black coffee.",
                    },
                    "triggered_memories": ["Beat 203 owning his 2mm Lens Two thumb slip and asking Ewan to drill physical brass pins."],
                    "emotions": {"surface_emotion": "proud_craft_exhilaration", "hidden_underlying_emotion": "determination_to_deliver_nordic_backing_for_evelyn_cho"},
                    "needs": ["Seal Cortlandt Theatre at 15.6 dB Tuesday night and secure Copenhagen's commercial commitment"],
                    "intentions": "Verify archival master backups with Ewan and dial Nordic's board chair at dawn Copenhagen time.",
                    "internal_monologue": "Wait till Copenhagen hears five cities held green through a Forty-Fourth Street siren. If Victor Chen pulls Evelyn Cho's money Tuesday, Nordic is ready to jump.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_victor_chen",
                    "entity_type": "human",
                    "unconscious_effects": "Cold executive alarm learning two of Diane's wavering Broadway landlords sat in Row Nine tonight asking Evelyn Cho for recoupment spreadsheets.",
                    "whole_life_pressure": "Hudson Stream's board demands he hold Broadway's five-year master template by May.",
                    "sensory_perceptions": {"sight": "Diane Kessler's urgent text reporting Row Nine's two landlords.", "hearing": "His legal counsel confirming the 5:00 PM Tuesday revocation window on Astor and Mansfield's $2.4M advances.", "touch_and_kinesthetics": "Cold glass of scotch set untasted on his counter.", "smell": "Rain-cooled Midtown loft air.", "taste": "Dry bitterness."},
                    "triggered_memories": ["Beat 295 Evelyn Cho peeling seven theatres off Diane's petition in Room 14B."],
                    "emotions": {"surface_emotion": "icy_corporate_decisiveness", "hidden_underlying_emotion": "urgent_need_to_stop_more_landlords_defecting_before_may"},
                    "needs": ["Execute the $2.4M advance revocation on Evelyn Cho Tuesday at 5 PM to freeze the remaining 22 League houses in line"],
                    "intentions": "Sign the revocation order Monday morning and deliver it beside Diane Kessler at Cortlandt Theatre Tuesday night.",
                    "internal_monologue": "Two more landlords sniffing Evelyn's spreadsheet means Diane's wall drops to twenty by Wednesday unless Astor and Mansfield bleed publicly Tuesday afternoon.",
                    "offscreen_activity": "Finalizes formal revocation of $2.4M in Hudson Stream autumn advances from Evelyn Cho's Astor and Mansfield Theatres for 5:00 PM Tuesday execution.",
                },
            ],
        },
        "screenplay_beat": {"script": script301},
        "player_handoff": {
            "active_dilemma": "St. Mark cleared federal Audit One at 15.7 dB across five cities; three nights later Alistair Finch's Cortlandt Theatre faces Audit Two while Victor Chen prepares a $2.4M ambush against Evelyn Cho.",
            "prompt": "Step forward to Tuesday night, April 25, at 10:15 PM EDT inside Cortlandt Theatre's marble lobby moments after Hargrave clears Audit Two at 15.6 dB and Diane Kessler and Victor Chen deliver their brutal $2.4M counter-strike.",
        },
    }

    # =========================================================================
    # BEAT 302: Wed Apr 26, 2028 - 02:15:00Z (Tue Apr 25, 10:15 PM EDT / 3:15 AM BST)
    # Cortlandt Theatre, West 45th Street - Stalls & Marble Lobby.
    # Alistair Finch's Hargrave clears Audit Two spotless at 15.6 dB under
    # Halvorsen & Clive with Ewan's twin brass pins & 14 Cortlandt actors in
    # perpetual Equity US residuals! Nadia Patel watches cleanly as invited
    # guest beside Devon Brooks.
    # BRUTAL COUNTER-STRIKE: Diane Kessler & Victor Chen step into the lobby -
    # Victor formally REVOKED $2.4M in Hudson Stream autumn advances from
    # Evelyn Cho's Astor & Mansfield Theatres at 5:00 PM today, AND Diane
    # announces her 22 locked League houses just called May's Master Contract
    # ratification vote daring any wavering owner to risk Victor's cash choke!
    # =========================================================================
    p302 = (
        "Three days and nineteen minutes later on Tuesday night, April 25, at ten-fifteen PM EDT inside the gilt marble lobby of Alistair Finch's Cortlandt Theatre on West Forty-Fifth Street, "
        "I stand beside Simone, Martha Rosen, Greg Okafor, Priya Subramanian, Alistair Finch, Peter Halvorsen, Clive Henshaw, Ewan MacAllister, and Evelyn Cho "
        "as Nadia Patel and Devon Brooks clap warmly from the aisle purely as invited guests after Hargrave cleared federal Audit Two spotless at fifteen-point-six decibels on Ewan's twin brass pins. "
        "Before the ink dries on Commissioner Morales's observer sheet certifying all fourteen Cortlandt actors under perpetual Equity US residuals, Diane Kessler and Victor Chen step cleanly out from the box-office archway delivering their hardest blow of the entire season: "
        "Victor served formal revocation of two-point-four million dollars in pre-booked Hudson Stream autumn digital advances against Evelyn Cho's Astor and Mansfield Theatres at five o'clock today, "
        "while Diane announces her twenty-two locked League houses just docketed May's Master Contract ratification vote with commercial intimidation aimed straight at every wavering landlord in Midtown. "
        "Watching Evelyn Cho's color drain half a shade without flinching an inch, I look straight from Clive Henshaw's freshly arrived Copenhagen cable onto Alistair Finch and answer Diane and Victor dead cold across the marble: "
        "\"Both federal audits just cleared spotless, Diane: St. Mark at fifteen-point-seven decibels, Cortlandt at fifteen-point-six, nineteen Broadway actors locked in perpetual Equity US residuals, zero moving glass, and zero compliance excuses left in your red briefcase. "
        "And thank you for proving Greg Okafor's Sherman Act brief in broad daylight, Victor: yanking two-point-four million dollars off Astor and Mansfield five hours before Cortlandt cleared audit is pure commercial coercion meant to terrify twenty-two landlords before May. "
        "Keep your cancelled advances, Victor; Friday afternoon at four-thirty right after Nadia and Devon finish first tech of The Open House, Clive Henshaw, Alistair Finch, Martha, and Evelyn Cho sit around St. Mark's walnut table with Copenhagen's Nordic Art-House cinema consortium to answer your two-point-four-million choke dollar for dollar without one flat buyout.\""
    )

    script302 = "\n".join([
        "INT. CORTLANDT THEATRE, WEST 45TH STREET - STALLS & MARBLE LOBBY - NIGHT",
        "",
        "10:15 PM EDT / 3:15 AM BST (Wed Apr 26). Warm chandelier light shines over gilt marble after Hargrave's final bows. Commissioner Morales's observer signs Audit Two PASSED beside Clive, Ewan, Halvorsen, Alistair, Greg, Priya, Martha, Evelyn Cho, Simone, Julian, and guests Nadia Patel and Devon Brooks.",
        "",
        "HALVORSEN",
        "Audit Two certified PASSED at fifteen-point-six decibels! Fourteen Cortlandt actors locked in perpetual Equity US residuals, zero motorized mounts, and thank you for sitting in Row Four strictly as a visiting director tonight, Nadia!",
        "",
        "NADIA PATEL",
        "My pleasure, Peter! Friday three PM Devon and I run first full tech of The Open House on Forty-Fourth Street!",
        "",
        "Heavy brass vestibule doors swing smooth. Diane Kessler and Victor Chen step into the lobby glow, Victor sliding a stamped blue cancellation order straight into Evelyn Cho's hand.",
        "",
        "VICTOR",
        f"""Splendid fifteen-point-six decibels, Alistair. Purely so nobody mistakes federal compliance for commercial shelter, Evelyn: at five PM today Hudson Stream Global formally REVOKED two-point-four million dollars in pre-booked autumn digital advances for your Astor and Mansfield Theatres. Commercial platforms are not obligated to subsidize perpetual-residual experiments! {sc("M", "person_or_agent", "npc_evelyn_cho", 75, {"emotional": "fierce_cornered_commercial_alarm -> pale_unbending_siege_shock", "knowledge_gained": "Hudson Stream formally revoked $2.4M in autumn advances from Astor and Mansfield at 5 PM Apr 25"}, "Victor Chen formally executed the $2.4M advance revocation against Evelyn Cho right after Cortlandt cleared Audit Two")}""",
        "",
        "DIANE",
        f"""And effective tonight, my twenty-two locked Broadway League houses officially docketed our May thirty-two-house Master Contract Ratification Vote! Ten houses against twenty-two, Julian; let us see how many commercial landlords dare flip seven seats after watching Astor and Mansfield lose two-point-four million before breakfast! {sc("W", "group_or_faction", "grp_production_equity", 50, {"alert_level": "victor_revoked_2_4m_from_evelyn_cho_and_diane_docketed_may_32_house_master_vote"}, "Diane Kessler docketed May's 32-house Master Contract vote immediately alongside Victor Chen's $2.4M punishment of Evelyn Cho")}""",
        "",
        "Evelyn's fingers grip the blue cancellation order without trembling, though her color drops half a shade. Alistair Finch glances sharply at Clive Henshaw's glowing phone, cool Mayfair steel flashing.",
        "",
        "ALISTAIR",
        f"""Really, Victor, you just handed Nordic Art-House and Mayfair two of the finest historic playhouses in Midtown out of spite! Clive's Copenhagen cable landed twenty minutes ago: European theatrical cinema loves Broadway plays! {sc("M", "person_or_agent", "npc_alistair", 50, {"emotional": "cool_calculating_mayfair_attention -> razor_transatlantic_commercial_counterstrike"}, "Alistair stepped straight into Victor Chen's commercial vacuum beside Clive Henshaw's Copenhagen consortium")}""",
        "",
        "CLIVE",
        "Nordic's board authorized preliminary Broadway Clean-Glass distribution terms tonight, Evelyn! Zero flat buyouts, global theatrical cinema plus recoupment-indexed streaming!",
        "",
        "JULIAN",
        f"""Both federal audits just cleared spotless, Diane: St. Mark at fifteen-point-seven decibels, Cortlandt at fifteen-point-six, nineteen Broadway actors locked in perpetual Equity US residuals, zero moving glass, and zero compliance excuses left in your red briefcase. And thank you for proving Greg Okafor's Sherman Act brief in broad daylight, Victor: yanking two-point-four million dollars off Astor and Mansfield five hours before Cortlandt cleared audit is pure commercial coercion meant to terrify twenty-two landlords before May. Keep your cancelled advances, Victor; Friday afternoon at four-thirty right after Nadia and Devon finish first tech of The Open House, Clive Henshaw, Alistair Finch, Martha, and Evelyn Cho sit around St. Mark's walnut table with Copenhagen's Nordic Art-House cinema consortium to answer your two-point-four-million choke dollar for dollar without one flat buyout. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_cortlandt_stalls", "emotional": "serene_historic_broadway_pride -> steely_counter_siege_command"}, "Julian locked Friday's transatlantic Nordic/Co-Op commercial backstop summit to neutralize Victor Chen's $2.4M strike")}""",
        "",
        "EVELYN CHO",
        "Four-thirty Friday on Forty-Fourth Street, Clive and Alistair. Tell your twenty-two landlords, Diane: Astor and Mansfield are NOT abstaining in May.",
    ])

    beat302 = {
        "turn_metadata": {
            "beat_id": 302,
            "scene_title": "Shubert Alley: Two Houses in Glass",
            "location_id": "loc_cortlandt_stalls",
            "in_world_timestamp": "2028-04-26T02:15:00Z",
            "in_world_day_label": "Tuesday, Apr 25, 2028 - 10:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "3 days 19 minutes",
            "calendar_check": "Advances monotonically from Beat 301 (Sun Apr 23, 2028 01:56:00Z) to Wed Apr 26, 2028 02:15:00Z (Tue Apr 25, 10:15 PM EDT / Wed 3:15 AM BST).",
            "why_cut_here": "Cuts at electric escalation as BOTH Broadway Clean-Glass captures pass federally while Victor Chen revokes $2.4M from Evelyn Cho and Diane dockets May's 32-house Master Contract vote.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Victor Chen and Diane Kessler want to terrify all 22 locked League owners into holding solid by punishing Evelyn Cho for $2.4M right as Cortlandt clears Audit Two",
                    "what_if_they_fail": "If Nordic Art-House and Mayfair replace Victor's $2.4M on Clean-Glass terms Friday, Hudson Stream loses its commercial monopoly club over Midtown landlords",
                    "why_now": "Immediate aftermath of both Apr 22 (15.7 dB) and Apr 25 (15.6 dB) passing Morales's federal hardware audits",
                },
                "value_charge_flip": "dual_audit_victory: both_houses_passed -> 2_4m_commercial_retaliation_and_may_ballot_docketed",
                "active_opposition_and_clock": "May 32-house Master Contract vote (10 vs 22) + Evelyn Cho's $2.4M liquidity hole + Fri Apr 28 3 PM Open House First Tech & 4:30 PM Nordic backstop summit",
                "someone_behaves_badly": "Victor Chen walks straight into Cortlandt's celebratory lobby to hand Evelyn Cho a formal $2.4M revocation notice in front of everybody.",
            },
            "core_problem": "Passing both federal hardware audits strips Diane of technical excuses, driving Victor Chen to deploy raw capital punishment against Evelyn Cho.",
            "pressure_and_dilemma": "Can Nordic Art-House, Alistair Finch, and the Co-Op assemble a credible $2.4M commercial cinema bridge by Friday afternoon without turning independent theatre into another corporate monopoly?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Simone stands steady beside Julian in Cortlandt's lobby on work-adjacent theatre night."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Transatlantic Co-Op network steps up to help answer Hudson Stream's capital choke without billionaire buyouts."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads await May 2 Tony Nominations while Cortlandt's 14 actors lock equal perpetual residuals."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Both St. Mark and Cortlandt stand certified in Clean-Glass ink across Shubert Alley."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Nadia Patel attends Hargrave's capture purely as a visiting Broadway director beside Devon Brooks."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Three days remain until Friday 3 PM First Full Tech of The Open House."},
                {"trigger_id": "trg_broadway_clean_glass_master_ratification_window", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_evelyn_cho", "npc_clive", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel"], "interaction_or_collision": "Both Apr 22 (15.7 dB) and Apr 25 (15.6 dB) federal audits PASSED; Diane dockets May's 32-house vote while Victor revokes $2.4M from Evelyn Cho."},
                {"trigger_id": "trg_open_house_tech_and_premiere_crucible", "status": "active_latent", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_claire", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "pc_julian"], "interaction_or_collision": "Nadia and Devon confirm Friday 3 PM First Tech on Forty-Fourth Street right before the 4:30 PM Nordic backstop summit."},
            ],
            "who_knows_what": {
                "npc_evelyn_cho": {
                    "knows": ["Hudson Stream formally revoked $2.4M from Astor and Mansfield at 5 PM today", "Diane docketed May's 32-house vote", "Clive Henshaw's Copenhagen Nordic board sent preliminary Broadway Clean-Glass terms tonight", "Alistair Finch wants to co-present transatlantic cinema prints"],
                    "falsely_believes": ["Nordic Art-House alone can match Hudson Stream's full $2.4M cash advance overnight without co-financing terms"],
                    "hides": ["Sharp private adrenaline knowing she just burned her last bridge with Hudson Stream publicly"],
                    "must_not_know": ["How fiercely Diane's remaining 22 landlords are watching whether Friday's 4:30 PM Nordic summit actually delivers real cash"],
                    "nested_tom": ["Evelyn believes Victor Chen miscalculated badly by pushing Alistair Finch and Copenhagen straight into her lobby"],
                },
                "npc_victor_chen": {
                    "knows": ["Both St. Mark (15.7 dB) and Cortlandt (15.6 dB) passed federal hardware audits", "Evelyn Cho refused to fold in the lobby", "Clive Henshaw brought Copenhagen's Nordic Art-House into Broadway Friday"],
                    "falsely_believes": ["European art-house cinema cannot raise $2.4M in Manhattan advance capital inside seventy-two hours"],
                    "hides": ["Unexpected irritation hearing Alistair Finch jump straight onto Evelyn Cho's side with Copenhagen backing"],
                    "must_not_know": ["That Nordic Art-House plus Mayfair commercial cinema pre-sales will actually close Evelyn's $2.4M bridge by Friday 4:30 PM"],
                    "nested_tom": ["Victor believes Diane's 22 locked houses will hold steady as long as Astor and Mansfield stay cash-squeezed"],
                },
            },
            "cause_and_effect": "Beat 301 cleared St. Mark's Audit One at 15.7 dB -> Because Cortlandt clears Audit Two at 15.6 dB stripping Diane's technical excuses, Victor Chen executes his $2.4M advance revocation against Evelyn Cho right as Diane dockets May's 32-house vote -> Irreversible consequence: Friday afternoon converges both The Open House's first full tech run AND a transatlantic Nordic/Mayfair commercial bridge to shatter Hudson Stream's capital monopoly.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Offers Evelyn Cho a generous interest-free personal loan out of sudden moral conversion.",
                    "original_chosen_reaction": "Laughs sharply at Victor Chen's strategic blunder and jumps straight beside Copenhagen's Nordic Art-House because transatlantic Broadway cinema prints real commercial money.",
                    "new_light_reframe": "Keeps Alistair 100% consistent as a razor-sharp capitalist whose self-interest aligns with Clean-Glass.",
                    "voice_fingerprint_check": "Acidic, opportunistic Mayfair commercial relish belongs uniquely to Alistair Finch.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Cold tactical clarity realizing Victor Chen just made the exact same overreach Thames Broadcast made when they cancelled £90K in London school grants.",
                    "whole_life_pressure": "Three days until Friday's Open House First Tech and Nordic backstop summit, and seven days until May 2 Tony Nominations.",
                    "sensory_perceptions": {
                        "sight": "Evelyn Cho holding the blue cancellation letter steady under Cortlandt's bright crystal chandeliers.",
                        "hearing": "Diane Kessler's crisp heels turning cleanly toward West 45th Street.",
                        "touch_and_kinesthetics": "Warmth of Simone's shoulder brushing lightly beside his wool sleeve.",
                        "smell": "Cold marble, night rain, and theatrical greasepaint.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Beat 233 Martin Cavendish handing Harriet Benton Thames Broadcast's £90K cancellation envelope outside Chancery Courtroom 12."],
                    "emotions": {"surface_emotion": "steely_counter_siege_command", "hidden_underlying_emotion": "fierce_determination_not_to_let_evelyn_cho_bleed_alone"},
                    "needs": ["Assemble Nordic's and Alistair's transparent $2.4M Clean-Glass bridge by Friday 4:30 PM while staying 100% off Nadia and Devon's 3 PM First Tech floor"],
                    "intentions": "Walk back down Shubert Alley with Simone and confirm Copenhagen's Friday term sheet with Clive tomorrow morning.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_evelyn_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline racing behind her calm poker face knowing Astor and Mansfield's autumn cash flow now rides on Friday 4:30 PM.",
                    "whole_life_pressure": "Her general manager will panic at 8 AM when the Hudson Stream wire cancellation posts.",
                    "sensory_perceptions": {
                        "sight": "Alistair Finch grinning like a fox beside Clive Henshaw's glowing phone.",
                        "hearing": "Julian naming Friday four-thirty right in front of Victor Chen.",
                        "touch_and_kinesthetics": "Stiff blue cancellation paper folded once sharp between her fingers.",
                        "smell": "Marble dust and damp wool.",
                        "taste": "Metallic tension.",
                    },
                    "triggered_memories": ["Beat 294 deciding to trust St. Mark's open Broadway ledger over Diane Kessler's fear."],
                    "emotions": {"surface_emotion": "pale_unbending_siege_shock", "hidden_underlying_emotion": "fierce_refusal_to_crawl_back_to_victor_chen"},
                    "needs": ["Verify Copenhagen and Mayfair's exact Clean-Glass distribution numbers before her 3 shaking partner owners bolt"],
                    "intentions": "Bring her CPA and two partner owners to St. Mark's mezzanine at 4:30 PM Friday.",
                    "internal_monologue": "Two-point-four million gone in one afternoon. If Clive Henshaw and Alistair Finch actually bring real European cinema ink Friday at four-thirty, Victor Chen just handed us May's vote.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp stage-management precision double-checking every lighting and brass-spline deck cue for Friday's 3:00 PM First Full Tech of The Open House.",
                    "whole_life_pressure": "Homecoming evening shows still run nightly at 97%+ right on top of Split-Deck morning tech.",
                    "sensory_perceptions": {"sight": "Color-coded Act Two cue columns glowing on her St. Mark lighting console.", "hearing": "Ewan's brass spline clicking flush one final time before lockup.", "touch_and_kinesthetics": "Headset coiled neatly beside the PATEL / BROOKS key hook.", "smell": "Pine resin and warm dimmer packs.", "taste": "Hot peppermint tea."},
                    "triggered_memories": ["Beat 277 clipping Julian's plain steel office key onto the PATEL / BROOKS tag."],
                    "emotions": {"surface_emotion": "razor_tech_week_focus", "hidden_underlying_emotion": "quiet_thrill_calling_daniel_third_play_for_two_new_directors"},
                    "needs": ["Keep Friday's First Tech spotless inside Equity rest limits without a single safety slip"],
                    "intentions": "Lock the Act Two lighting timing cue sheet for Friday 3 PM sharp.",
                    "internal_monologue": "Cue Eighty-Four on the half-clicked kitchen door is razor tight. Nadia wants cold draft silence; Devon wants amber snap. Friday afternoon is going to spark.",
                    "offscreen_activity": "Finalizes Act Two's Split-Deck lighting and brass-spline cue sheets at St. Mark ahead of Friday 3:00 PM First Full Tech.",
                },
            ],
        },
        "screenplay_beat": {"script": script302},
        "player_handoff": {
            "active_dilemma": "Both April Clean-Glass captures passed federally (15.7 dB & 15.6 dB), Victor Chen revoked $2.4M from Evelyn Cho, Diane docketed May's 32-house vote, and Friday brings BOTH The Open House's First Full Tech (3 PM) AND the Nordic/Mayfair commercial backstop summit (4:30 PM).",
            "prompt": "Step forward to Friday afternoon, April 28, at 3:00 PM EDT as Nadia Patel and Devon Brooks hit live Clause Four fire during First Full Tech of The Open House while Julian stays strictly outside until invited as a peer guest before launching the 4:30 PM Nordic backstop.",
        },
    }

    # =========================================================================
    # BEAT 303: Fri Apr 28, 2028 - 19:00:00Z (3:00 PM EDT / 8:00 PM BST)
    # St. Mark Repertory, Mainstage & Mezzanine.
    # FIRST FULL TECH OF THE OPEN HOUSE WITHOUT THE FOUNDER!
    # Julian stays 100% outside in the lobby until invited post-tech by Nadia &
    # Devon as a peer guest!
    # Live tech fire: Ewan's 22-minute brass-spline deck opens Act Two's brick
    # wall behind the half-clicked door; Cue 84 drops half a second late and
    # Devon & Nadia hit a blistering live 5-minute Clause Four deadlock in front
    # of Martha & Daniel - running BOTH takes back-to-back in 4 minutes flat
    # with ZERO glance toward the lobby so all five leads pick Take Two's cold
    # draft + amber silhouette!
    # Post-tech (invited into Row Ten strictly as peer guest): Julian honors
    # their room completely, then brings Evelyn Cho, Alistair, Clive & Martha
    # into the mezzanine to sign Copenhagen's $2.4M Clean-Glass Broadway Cinema
    # Bridge replacing Hudson Stream's revoked advances dollar for dollar!
    # =========================================================================
    p303 = (
        "Two days and sixteen hours and forty-five minutes later on Friday afternoon, April 28, at three o'clock EDT inside St. Mark's lobby vestibule, "
        "keeping completely outside the closed crimson auditorium doors while Nadia Patel and Devon Brooks run first full technical rehearsal of Daniel's hundred-eighteen-page The Open House under Split-Deck rest rules, "
        "I wait quietly beside Evelyn Cho, Alistair Finch, Clive Henshaw, Greg Okafor, and Priya Subramanian clutching Nordic Art-House's freshly cabled Broadway Clean-Glass commercial term sheet. "
        "At four-twenty PM the brass auditorium doors swing wide and Claire calls me inside strictly as an invited peer guest straight to Row Ten, where Nadia, Devon, Daniel, Martha, and all five leads are buzzing off a live Act Two lighting clash on Cue Eighty-Four "
        "that triggered Clause Four's five-minute two-take actor rule without a single person glancing toward the lobby, uncovering a razor-sharp cold-draft amber silhouette across Ewan's unlatched spruce wall that locked May previews solid. "
        "Standing quietly at Row Ten without offering one single director's note before inviting Evelyn, Alistair, Clive, Martha, and Greg straight upstairs to sign Copenhagen's two-point-four-million-dollar Broadway Clean-Glass Cinema Bridge replacing Victor Chen's revoked advances, I answer both generations cleanly: "
        "\"Zero notes from Row Ten, Nadia and Devon; hearing you solved a live Cue Eighty-Four tech collision in four minutes flat without once reaching for a founder tells Daniel everything he ever needed to know about May's World Premiere. "
        "Take your Equity rest break cleanly, all five of you; The Open House stands tech-ready completely on your own legs. "
        "Now walk upstairs to the walnut table with me, Evelyn, Alistair, Clive, and Martha: Copenhagen's Nordic Art-House consortium and Mayfair theatrical cinema just wired two-point-four million dollars in Clean-Glass commercial distribution commitments for Astor, Mansfield, and your five partner houses, zero flat buyouts, zero thirty-six-month sunsets, full Equity US recoupment-indexed perpetual residuals. "
        "Sign that bridge before five o'clock, Evelyn, and watch Victor Chen's monopoly club shatter straight across Diane Kessler's twenty-two remaining houses.\""
    )

    script303 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE & LOBBY DOORS - AFTERNOON",
        "",
        "3:00 PM EDT / 8:00 PM BST. Inside closed auditorium doors, Ewan's brass-spline deck unlatches cleanly behind Act Two's half-clicked kitchen door. Cue Eighty-Four drops half a second late; Devon snaps for crisp blackout while Nadia calls for cold-draft amber light. Claire clicks Clause Four's five-minute timer cleanly.",
        "",
        "CLAIRE (OVER HEADSET)",
        "Three-forty-two PM! Live Clause Four five-minute deadlock on Cue Eighty-Four! Zero lobby calls! Running Take One blackout and Take Two cold-draft amber silhouette back-to-back right now; five leads decide!",
        "",
        "Four minutes later, Simone, Imogen, Rafael, Hannah, and Callum point unanimously at Take Two's amber shaft slicing past the half-clicked door onto bare brick. Daniel lets out one stunned laugh from Row Four.",
        "",
        "SIMONE",
        f"""Take Two unanimous, five to zero! That amber slice across Ewan's raw brick wall behind Callum's chair just turned Act Two into pure lightning! {sc("N", "rule_or_effect", "trg_open_house_tech_and_premiere_crucible", 50, {"activation_status": "firing", "intensity_level": "apr_28_first_full_tech_passed_via_clause_four_zero_founder_override"}, "The Open House passed First Full Tech via live Clause Four actor tie-breaker with zero founder contact", trigger_id="trg_open_house_tech_and_premiere_crucible")}""",
        "",
        "At 4:20 PM Claire unlocks the crimson lobby doors, inviting Julian inside strictly as a peer guest beside Evelyn Cho, Alistair Finch, Clive Henshaw, Greg Okafor, and Priya.",
        "",
        "NADIA PATEL",
        "First full tech of all hundred eighteen pages locked clean inside Split-Deck union rest hours, Martha! One real Cue Eighty-Four blowup, solved via Clause Four in four minutes flat!",
        "",
        "DEVON",
        "Zero founder rescue, Julian, and fair warning: when you sit in Row Ten for May previews, bring a sweater because Act Two's door draft cuts cold!",
        "",
        "CLIVE",
        f"""And Evelyn, read Copenhagen's executed wire authorization stamped three-fifty PM: Nordic Art-House joined by Alistair's European theatrical partners commits two-point-four million dollars in Clean-Glass commercial cinema advances across Astor, Mansfield, and your five independent Broadway houses! Zero flat buyouts, full Equity US recoupment-indexed perpetual residuals! {sc("W", "group_or_faction", "grp_production_equity", 75, {"resources": "2_4m_nordic_and_mayfair_clean_glass_broadway_cinema_bridge_signed_replacing_hudson_stream"}, "Nordic Art-House and Mayfair commercial cinema partners replaced Victor Chen's revoked $2.4M advances for Evelyn Cho's 7 Broadway houses")}""",
        "",
        "EVELYN CHO",
        f"""Dollar for dollar, zero flat buyouts, AND two more of Diane's twenty-two landlords already texted asking for copies of this exact bridge term sheet before Sunday! Victor Chen just burned his biggest hammer for nothing! {sc("M", "person_or_agent", "npc_evelyn_cho", 50, {"emotional": "pale_unbending_siege_shock -> fiercely_vindicated_commercial_triumph"}, "Evelyn Cho secured the $2.4M Clean-Glass Cinema Bridge neutralizing Hudson Stream's retaliation")}""",
        "",
        "JULIAN",
        f"""Zero notes from Row Ten, Nadia and Devon; hearing you solved a live Cue Eighty-Four tech collision in four minutes flat without once reaching for a founder tells Daniel everything he ever needed to know about May's World Premiere. Take your Equity rest break cleanly, all five of you; The Open House stands tech-ready completely on your own legs. Now walk upstairs to the walnut table with me, Evelyn, Alistair, Clive, and Martha: Copenhagen's Nordic Art-House consortium and Mayfair theatrical cinema just wired two-point-four million dollars in Clean-Glass commercial distribution commitments for Astor, Mansfield, and your five partner houses, zero flat buyouts, zero thirty-six-month sunsets, full Equity US recoupment-indexed perpetual residuals. Sign that bridge before five o'clock, Evelyn, and watch Victor Chen's monopoly club shatter straight across Diane Kessler's twenty-two remaining houses. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_st_mark_stage", "emotional": "steely_counter_siege_command -> radiant_dual_triumph_poise"}, "Julian honored Nadia and Devon's independent first tech and closed the $2.4M Clean-Glass Cinema Bridge for Evelyn Cho")}""",
    ])

    beat303 = {
        "turn_metadata": {
            "beat_id": 303,
            "scene_title": "The Open House: First Tech Without the Founder",
            "location_id": "loc_st_mark_stage",
            "in_world_timestamp": "2028-04-28T19:00:00Z",
            "in_world_day_label": "Friday, Apr 28, 2028 - 3:00 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 16 hours 45 minutes",
            "calendar_check": "Advances monotonically from Beat 302 (Wed Apr 26, 2028 02:15:00Z) to Fri Apr 28, 2028 19:00:00Z (3:00 PM EDT / 8:00 PM BST).",
            "why_cut_here": "Cuts on electric double convergence: The Open House clears First Full Tech via Clause Four completely outside Julian's reach while Copenhagen and Mayfair replace Victor Chen's $2.4M advance dollar for dollar.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nadia and Devon want First Full Tech locked without founder help while Evelyn Cho needs $2.4M in real commercial cinema ink from Nordic/Mayfair before Diane's 22 landlords harden",
                    "what_if_they_fail": "Tech failure stalls May's World Premiere, and leaving Evelyn Cho cash-starved hands Diane Kessler May's 32-house vote",
                    "why_now": "72 hours after Victor's $2.4M strike and 4 days before May 2 Tony Nominations morning",
                },
                "value_charge_flip": "siege_pressure: victor_2_4m_choke_and_tech_clash -> clean_glass_bridge_and_sovereign_tech_lock",
                "active_opposition_and_clock": "Diane Kessler's 22 remaining League houses still hold a mathematical edge entering May (need 7 flips for 17 of 32) + May 2 Tony Nominations morning",
                "someone_behaves_badly": "Devon and Nadia clash sharply in front of Martha and Daniel over Cue 84's blackout vs amber silhouette before executing Clause Four cleanly.",
            },
            "core_problem": "Proving both artistic succession and commercial independence simultaneously without a single shortcut from the founder or corporate monopoly.",
            "pressure_and_dilemma": "Even with $2.4M replaced and First Tech locked, seven more commercial League houses must still choose Clean-Glass in May while five equal leads face 5-way Tony ballot splitting on May 2.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work hours; Simone votes on Take Two completely independently of Julian."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Transatlantic Clean-Glass model scales commercially to $2.4M across independent Broadway houses."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads exercise unanimous artistic authority on Cue 84 inside Split-Deck rest hours."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Nordic/Mayfair $2.4M Clean-Glass bridge breaks Hudson Stream's capital choke before May."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Julian waits outside closed doors until formally invited into Row Ten as a peer guest post-tech."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "firing", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Clause Four resolves a live lighting/door tech clash in four minutes flat without founder appeal."},
                {"trigger_id": "trg_broadway_clean_glass_master_ratification_window", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_evelyn_cho", "npc_clive", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel"], "interaction_or_collision": "Nordic/Mayfair $2.4M Clean-Glass bridge neutralizes Victor's retaliation and draws two more wavering landlords toward May's 17-house threshold."},
                {"trigger_id": "trg_open_house_tech_and_premiere_crucible", "status": "firing", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_claire", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "pc_julian"], "interaction_or_collision": "Apr 28 First Full Tech passed cleanly inside Split-Deck union rest hours, locking May previews and World Premiere."},
            ],
            "who_knows_what": {
                "npc_devon_brooks": {
                    "knows": ["First Full Tech of all 118 pages locked cleanly inside Equity rest hours", "Clause Four solved Cue 84 in four minutes flat", "Julian waited outside closed lobby doors until invited in post-tech"],
                    "falsely_believes": ["The hardest technical hurdle before May's World Premiere is already conquered"],
                    "hides": ["Genuine warm respect realizing Julian truly meant every word about surrendering the chair"],
                    "must_not_know": ["What Tony Nominations morning on May 2 will do to the ensemble's emotional focus heading into May previews"],
                    "nested_tom": ["Devon believes Nadia and he now trust Clause Four completely under live fire"],
                },
                "npc_alistair": {
                    "knows": ["Nordic and Mayfair just replaced Victor Chen's $2.4M advances for Evelyn Cho's 7 houses", "Two more of Diane's 22 landlords already requested the bridge term sheet"],
                    "falsely_believes": ["Diane Kessler has zero remaining legal or commercial cards left to play in May"],
                    "hides": ["Pure, wicked Mayfair satisfaction beating Hudson Stream on Broadway's own balance sheet"],
                    "must_not_know": ["How ruthlessly Diane Kessler will still fight to hold 16 of 22 commercial houses in May's ratification vote"],
                    "nested_tom": ["Alistair believes Evelyn Cho is about to become Broadway's most influential swing broker"],
                },
            },
            "cause_and_effect": "Beat 302 hit Evelyn Cho with Victor's $2.4M revocation -> Because Nadia and Devon clear First Full Tech via Clause Four completely free of Julian AND Clive and Alistair deliver Copenhagen's $2.4M Clean-Glass Cinema Bridge, both May's World Premiere and Evelyn Cho's 7-house coalition hold solid -> Irreversible consequence: All four Season 5 endgame threads converge onto Sunday April 30's Eve of the Final Curtain.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_devon_brooks",
                    "obvious_cliche_reaction": "Offers Julian a sentimental thank-you speech inviting him to co-direct final dress.",
                    "original_chosen_reaction": "Cracks a dry joke telling Julian to bring a sweater to Row Ten for May previews because Act Two's door draft cuts cold.",
                    "new_light_reframe": "Locks in true peer-to-peer equality with zero founder nostalgia.",
                    "voice_fingerprint_check": "Dry, kinetic Brooklyn humor belongs uniquely to Devon Brooks.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Serene, incandescent joy standing in Row Ten strictly as a guest while his old theatre thrives completely beyond him.",
                    "whole_life_pressure": "His unnamed handwritten manuscript on Grove Street reached thirty-four pages at dawn today.",
                    "sensory_perceptions": {
                        "sight": "Take Two's warm amber shaft still glowing faintly across Ewan's raw brick wall behind the half-clicked door.",
                        "hearing": "Evelyn Cho laughing sharp and bright over Copenhagen's wire confirmation.",
                        "touch_and_kinesthetics": "Hands easy in his coat pockets beside Beat 64's lone brass Grove Street key.",
                        "smell": "Warm lighting gels, spruce, and spring rain.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 255 Tessa, Hannah, and Simone daring him in London to prove this room outlives its founder."],
                    "emotions": {"surface_emotion": "radiant_dual_triumph_poise", "hidden_underlying_emotion": "deep_humble_peace_ready_for_may_final_act"},
                    "needs": ["Close April cleanly Sunday evening and face May 2 Tony Nominations, May's 32-house Master Contract vote, and May's Open House World Premiere"],
                    "intentions": "Step upstairs to witness Evelyn Cho, Clive, Alistair, and Martha countersigning the $2.4M Clean-Glass Cinema Bridge.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nadia_patel",
                    "entity_type": "human",
                    "unconscious_effects": "Electric pride holding her first complete Broadway technical rehearsal together under real fire.",
                    "whole_life_pressure": "Final dress cues and May preview curtain stand less than two weeks away.",
                    "sensory_perceptions": {
                        "sight": "Julian smiling easy from Row Ten without holding a single pencil or notebook.",
                        "hearing": "Claire shutting down the work deck cleanly ahead of evening Homecoming half-hour.",
                        "touch_and_kinesthetics": "Plain steel office key resting warm inside her jacket pocket.",
                        "smell": "Pine resin and warm stage lamps.",
                        "taste": "Ginger tea.",
                    },
                    "triggered_memories": ["Beat 277 clipping the steel key onto PATEL / BROOKS after 6-0 ratification."],
                    "emotions": {"surface_emotion": "electric_sovereign_tech_command", "hidden_underlying_emotion": "fierce_readiness_for_may_world_premiere"},
                    "needs": ["Keep the cast fresh through Tuesday's Tony Nominations shockwaves into May previews"],
                    "intentions": "Lock Monday's final notes with Devon and Claire and prepare for Sunday's April 30 company wrap.",
                    "internal_monologue": "One hundred eighteen pages locked inside union rest hours, and Cue Eighty-Four broke straight into lightning. May is ours.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helen_brennan",
                    "entity_type": "human",
                    "unconscious_effects": "Austere focus sealing the final audited Tony Nominating Committee tally behind locked Midtown doors ahead of Tuesday May 2 at 8:30 AM.",
                    "whole_life_pressure": "Zero leaks allowed over the next eighty-eight hours before live national television broadcast.",
                    "sensory_perceptions": {"sight": "Sealed cream nomination envelopes stamped by independent accountants.", "hearing": "Her committee clerk locking the Midtown boardroom deadbolt.", "touch_and_kinesthetics": "Cool brass seal pressing wax.", "smell": "Cedar wood and fresh print ink.", "taste": "Unsweetened Earl Grey."},
                    "triggered_memories": ["Beat 282 warning all five St. Mark leads that equal Leading standing carries ruthless five-way ballot gravity."],
                    "emotions": {"surface_emotion": "grave_procedural_neutrality", "hidden_underlying_emotion": "genuine_curiosity_watching_how_broadway_reacts_tuesday_morning"},
                    "needs": ["Keep every ballot envelope airtight until Tuesday May 2 8:30 AM EDT"],
                    "intentions": "Deliver the sealed accounting tallies to Tuesday morning's broadcast producers.",
                    "internal_monologue": "Seven hundred sixty-eight voters saw St. Mark one way or another, and five equal names stood side by side on the exact same Leading line. Tuesday at eight-thirty AM tells Broadway what parity costs.",
                    "offscreen_activity": "Seals the final Tony Nominating Committee envelopes behind closed Midtown doors ahead of Tuesday, May 2 at 8:30 AM EDT.",
                },
            ],
        },
        "screenplay_beat": {"script": script303},
        "player_handoff": {
            "active_dilemma": "The Open House passed First Full Tech via Clause Four and Nordic/Mayfair closed Evelyn Cho's $2.4M Clean-Glass bridge; forty-eight hours later April closes on the eve of the Grand Series Finale.",
            "prompt": "Step forward to Sunday late afternoon, April 30, 2028 at 5:15 PM EDT on St. Mark's Sitka spruce for the Season 5 Act III Cliffhanger, thirty-nine hours before Tuesday May 2 Tony Nominations, May's 32-house Master Contract vote, and The Open House's World Premiere.",
        },
    }

    # =========================================================================
    # BEAT 304: Sun Apr 30, 2028 - 21:15:00Z (5:15 PM EDT / 10:15 PM BST / 4:15 PM CDT)
    # St. Mark Repertory, Mainstage - SEASON 5 ACT III CLIFFHANGER!
    # GRAND SERIES FINALE LAUNCHPAD (Chunk 22: Beats 305-320)!
    # DO NOT RESOLVE THE SERIES FINALE HERE! Leave every culminating thread
    # white-knuckle poised:
    # 1. Week Eight hits 97.6% paid capacity (vs Cortlandt 96.9%) + 768 of 800
    #    Tony voters verified across NYC, Chicago Music Box, Royal Court London,
    #    Silver Lake LA, and San Francisco!
    # 2. 39 HOURS to Tue May 2, 2028 8:30 AM EDT Tony Nominations Morning (will
    #    five equal Leading names survive 5-way ballot splitting or zero out?!).
    # 3. May 2028 32-House Broadway Master Contract Ratification Vote: 10 Clean-
    #    Glass/independent houses (backed by Evelyn Cho's signed $2.4M Nordic
    #    bridge!) vs Diane Kessler's 22 locked League houses - needing 7 more
    #    flips to carry Broadway's five-year law (17 of 32)!
    # 4. May 2028 World Premiere Curtain of Daniel's 118-page The Open House
    #    under Nadia Patel & Devon Brooks with Julian's surrendered steel office
    #    key hanging proud on Claire's PATEL / BROOKS hook!
    # 5. Julian's unarmored next chapter: Beat 64's lone brass Grove Street key
    #    in his coat pocket beside Simone on Beat 1's worn white spike tape,
    #    34 handwritten pages of his own brand-new play waiting at Grove Street!
    # =========================================================================
    p304 = (
        "Two days and two hours and fifteen minutes later on Sunday late afternoon, April 30, 2028 at five-fifteen PM EDT, ten-fifteen London time, four-fifteen in Chicago, "
        "I stand empty-handed on Ewan MacAllister's Sitka spruce right over Beat One's worn white spike tape beside Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Martha Rosen, Greg Okafor, and Priya Subramanian "
        "as Nadia Patel and Devon Brooks stand beside Claire's PATEL slash BROOKS hook holding Daniel's locked hundred-eighteen-page tech script while Alistair Finch, Peter Halvorsen, Clive Henshaw, and Evelyn Cho step in from Shubert Alley and Naomi Delgado in Chicago joins Tessa Byrne, Gareth Price, and Sir Malcolm Aldridge live on screen from London. "
        "Hearing Martha stamp Week Eight at ninety-seven-point-six percent paid capacity with seven hundred sixty-eight of eight hundred Tony voters verified across five cities, thirty-nine hours ahead of Tuesday May second's eight-thirty AM Tony Nominations broadcast, "
        "and listening to Evelyn Cho confirm ten Broadway houses stand locked behind Clean-Glass chasing seven decisive flips out of Diane Kessler's twenty-two remaining landlords before May's thirty-two-house Master Contract vote, "
        "I rest one calm hand over Beat Sixty-Four's lone brass Grove Street key in my coat pocket knowing thirty-four handwritten pages of my own wait quietly at home, and answer every city cleanly at the threshold of our final curtain: "
        "\"Thirty-nine hours to Tony Nominations morning, ninety-seven-point-six percent on five equal Leading names, both Broadway Clean-Glass captures federally stamped at fifteen-point-seven and fifteen-point-six decibels, and seven hundred sixty-eight Tony voters reached across five cities without paying Hudson Stream a single nickel. "
        "Tuesday at eight-thirty AM we face five-way Leading ballot math with our eyes wide open and zero regrets; next week ten Broadway houses walk into May's thirty-two-house Master Contract ballot beside Evelyn Cho and Alistair Finch needing seven more flips to write perpetual Clean-Glass into American theatre law forever; "
        "and right here on Ewan's Sitka spruce, Nadia Patel and Devon Brooks take Daniel's hundred-eighteen-page The Open House straight into its May World Premiere without me touching a single cue. "
        "Eighteen months since one brass click on this exact white spike tape: let us walk into May together and finish what we started.\""
    )

    script304 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - LATE AFTERNOON",
        "",
        "5:15 PM EDT / 10:15 PM BST / 4:15 PM CDT. Golden late-April light crosses Ewan's spruce, Beat 1's worn white spike tape, Callum's felt chair, the flush 86-second ramp, and Claire's PATEL / BROOKS hook. Julian stands empty-handed beside Simone, Imogen, Rafael, Hannah, Callum, Daniel, Claire, Martha, Greg, Priya, Nadia Patel, Devon Brooks, Alistair, Halvorsen, Clive, and Evelyn Cho, with Naomi Delgado, Tessa Byrne, Gareth Price, and Sir Malcolm live on screen.",
        "",
        "MARTHA",
        f"""Week Eight audited clean at NINETY-SEVEN-POINT-SIX percent paid capacity, zero discounts, ahead of Cortlandt's ninety-six-point-nine! Seven hundred sixty-eight of eight hundred Tony voters verified across New York, Chicago, London, Los Angeles, and San Francisco! Thirty-nine hours until Tuesday May second eight-thirty AM Tony Nominations morning! {sc("W", "group_or_faction", "grp_production_equity", 50, {"resources": "week_eight_97_6pct_and_768_of_800_tony_voters_reached_ahead_of_may_2_nominations"}, "St. Mark closed April at 97.6% paid capacity with 768 of 800 Tony voters verified across five cities")}""",
        "",
        "EVELYN CHO",
        "Our two-point-four-million Nordic and Mayfair Clean-Glass Cinema Bridge signed clean Friday afternoon! Ten Broadway houses stand united against Diane Kessler's twenty-two; seven more commercial houses flipping in May gives perpetual Clean-Glass a seventeen-to-fifteen Broadway Master Contract majority!",
        "",
        "ALISTAIR",
        "And three of Diane's twenty-two landlords already booked private breakfasts with Evelyn and me before Thursday! May's ballot is going to be delicious!",
        "",
        "NAOMI (ON SCREEN)",
        "Four-sixteen Chicago time: Music Box cleared every last Midwest voter, and my storefront plane ticket to New York for The Open House World Premiere is already booked! Tear May apart, Nadia and Devon!",
        "",
        "NADIA PATEL",
        "Hundred-eighteen-page tech script locked, Ewan's twenty-two-minute brass spline ready, and five hours of union rest margin untouched! May previews open clean without a single founder cue!",
        "",
        "RAFAEL",
        "Five equal Leading names hitting one finite Tony ballot in thirty-nine hours! Either we make Broadway history Tuesday morning or we go down standing dead level together!",
        "",
        "JULIAN",
        f"""Thirty-nine hours to Tony Nominations morning, ninety-seven-point-six percent on five equal Leading names, both Broadway Clean-Glass captures federally stamped at fifteen-point-seven and fifteen-point-six decibels, and seven hundred sixty-eight Tony voters reached across five cities without paying Hudson Stream a single nickel. Tuesday at eight-thirty AM we face five-way Leading ballot math with our eyes wide open and zero regrets; next week ten Broadway houses walk into May's thirty-two-house Master Contract ballot beside Evelyn Cho and Alistair Finch needing seven more flips to write perpetual Clean-Glass into American theatre law forever; and right here on Ewan's Sitka spruce, Nadia Patel and Devon Brooks take Daniel's hundred-eighteen-page The Open House straight into its May World Premiere without me touching a single cue. Eighteen months since one brass click on this exact white spike tape: let us walk into May together and finish what we started. {sc("M", "person_or_agent", "pc_julian", 50, {"location": "loc_st_mark_stage", "emotional": "radiant_dual_triumph_poise -> incandescent_series_finale_threshold_poise"}, "Julian closed Season 5 Act III poised 39 hours before May 2 Tony Nominations, May's 32-house Master Contract vote, and The Open House World Premiere")}""",
        "",
        "Simone slips her warm fingers cleanly against Julian's empty palm beside Beat 1's worn white spike tape, dark eyes luminous.",
        "",
        "SIMONE",
        "Thirty-four handwritten pages waiting by our lamp on Grove Street, thirty-nine hours to Tuesday morning, ten houses chasing seventeen, and two brand-new directors holding your old key. May is here, Julian. Let us take the final curtain.",
        "",
        "FADE OUT.",
    ])

    beat304 = {
        "turn_metadata": {
            "beat_id": 304,
            "scene_title": "Season 5 Act III Cliffhanger: Eve of the Final Curtain",
            "location_id": "loc_st_mark_stage",
            "in_world_timestamp": "2028-04-30T21:15:00Z",
            "in_world_day_label": "Sunday, Apr 30, 2028 - 5:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "2 days 2 hours 15 minutes",
            "calendar_check": "Advances monotonically from Beat 303 (Fri Apr 28, 2028 19:00:00Z) to Sun Apr 30, 2028 21:15:00Z (5:15 PM EDT / 10:15 PM BST / 4:15 PM CDT; exact 2028 leap-year calendar verified).",
            "why_cut_here": "Cuts squarely on Season 5 Act III's white-knuckle Series Finale launchpad: 39 hours to Tue May 2 Tony Nominations (5-way split math), 10 vs 22 Broadway Master Contract vote (needing 7 flips for 17), The Open House May World Premiere under Nadia & Devon, and Julian's 34 raw pages waiting on Grove Street.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The entire transatlantic Co-Op wants to survive Tuesday's 5-way Tony ballot, flip 7 more commercial houses in May's 32-house Master Contract vote, and open The Open House cleanly under Nadia & Devon",
                    "what_if_they_fail": "Five-way ballot splitting could shut out all five leads Tuesday, falling short of 17 houses hands Broadway's five-year contract to Victor Chen's 36-month sunset, and May's premiere proves whether succession truly flies",
                    "why_now": "Eve of May 2028 - 39 hours before Tue May 2 8:30 AM EDT Tony Nominations open the Grand Series Finale",
                },
                "value_charge_flip": "act_three_close: dual_captures_and_bridge_won -> three_irreversible_series_finale_reckonings",
                "active_opposition_and_clock": "39 hours to Tue May 2 Tony Nominations + May 32-house Master Contract ratification vote (10 vs 22) + May World Premiere of The Open House",
                "someone_behaves_badly": None,
            },
            "core_problem": "Every artistic, labor, commercial, and personal arc across 304 beats now faces its final irreversible reckoning in May and June 2028.",
            "pressure_and_dilemma": "Can five sovereign leads survive 5-way Tony math, can 10 Broadway houses flip 7 more to codify US Clean-Glass permanently, and can Nadia and Devon open The Open House while Julian steps into his own brand-new chapter?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "firing", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Beat 64's lone brass Grove Street key and Julian's 34 handwritten pages anchor Julian and Simone entering the Series Finale."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Week Eight hits 97.6% with NYC, Chicago, and London standing united."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "39 hours until five equal Leading actors learn whether 5-way ballot splitting survives Tony Nominations morning."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Both St. Mark and Cortlandt stand federally certified in perpetual Clean-Glass ink entering May's final vote."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Julian enters the Series Finale completely free of the directing chair with 34 fresh handwritten pages waiting at Grove Street."},
                {"trigger_id": "trg_shared_floor_co_directing_compact", "status": "firing", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_greg", "pc_julian"], "interaction_or_collision": "Nadia and Devon hold the PATEL / BROOKS steel key ready for May's World Premiere."},
                {"trigger_id": "trg_broadway_clean_glass_master_ratification_window", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_priya", "npc_alistair", "npc_diane_kessler", "npc_victor_chen", "npc_evelyn_cho", "npc_clive", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel"], "interaction_or_collision": "Both April captures passed federally; 10 Broadway houses chase 7 flips out of Diane Kessler's 22 to reach 17 of 32 in May."},
                {"trigger_id": "trg_open_house_tech_and_premiere_crucible", "status": "firing", "targets": ["npc_nadia_patel", "npc_devon_brooks", "npc_daniel", "npc_claire", "npc_ewan", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "pc_julian"], "interaction_or_collision": "First Full Tech locked inside union rest hours; May previews and World Premiere Curtain stand poised for Chunk 22."},
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": ["Week Eight hit 97.6% and 768 of 800 Tony voters verified clean", "39 hours remain until May 2 Tony Nominations morning", "Julian now has 34 handwritten pages waiting at Grove Street", "10 Broadway houses chase 7 flips in May"],
                    "falsely_believes": ["Tuesday morning's 5-way ballot risk might leave at most one or two of them nominated"],
                    "hides": ["Fierce, luminous love knowing every sacrifice across 18 months built a room that lasts forever"],
                    "must_not_know": ["What Helen Brennan's sealed Tony envelopes actually contain Tuesday morning or which 7 League houses break in May"],
                    "nested_tom": ["Simone believes Julian is genuinely excited for May rather than mourning the director's chair"],
                },
                "npc_evelyn_cho": {
                    "knows": ["Her $2.4M Nordic/Mayfair Clean-Glass Cinema Bridge is signed in black ink", "Three of Diane's 22 landlords booked private breakfasts with her and Alistair before Thursday"],
                    "falsely_believes": ["Flipping those first three landlords will automatically tip the next four smoothly"],
                    "hides": ["Quiet exhilaration becoming the commercial pivot of Broadway's biggest labor contract in fifty years"],
                    "must_not_know": ["What last-ditch commercial counter-offer Diane Kessler and Victor Chen will drop on the floor during May's 32-house Assembly"],
                    "nested_tom": ["Evelyn believes Alistair Finch is having the best spring of his entire career"],
                },
            },
            "cause_and_effect": "Beat 303 passed Open House First Tech via Clause Four and signed the $2.4M Nordic/Mayfair bridge -> Because Week Eight closes at 97.6% with 768 Tony voters verified and three wavering landlords booking breakfasts with Evelyn Cho and Alistair, every thread locks onto May 2028 -> Irreversible consequence: The entire 304-beat saga stands poised on the exact threshold of the Grand Series Finale (Chunk 22, Beats 305-320).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Predicts all five of them are guaranteed to sweep the Tonys together.",
                    "original_chosen_reaction": "Names the brutal 5-way ballot gravity straight out loud with fearless grit: either make Broadway history or go down standing dead level together.",
                    "new_light_reframe": "Preserves real stakes entering Chunk 22's May 2 Tony Nominations morning.",
                    "voice_fingerprint_check": "Unvarnished, shoulder-to-shoulder Broadway fire belongs strictly to Rafael Vega.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear, incandescent stillness feeling eighteen months of craft, union solidarity, and surrendered control gather cleanly under golden late-April light.",
                    "whole_life_pressure": "Thirty-nine hours to May 2 Tony Nominations, May's 32-house Broadway Master Contract vote, May's World Premiere of The Open House, and thirty-four raw penciled pages on Grove Street.",
                    "sensory_perceptions": {
                        "sight": "Beat 1's worn white spike tape beneath Ewan's spruce, Claire's PATEL / BROOKS hook, and Simone's dark eyes shining beside him.",
                        "hearing": "Naomi Delgado cheering from Chicago beside Tessa and Sir Malcolm in London.",
                        "touch_and_kinesthetics": "Warmth of Simone's fingers resting cleanly in his empty palm while Beat 64's brass key sits alone in his coat.",
                        "smell": "Kiln-dried Sitka spruce and April Manhattan dusk.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 1 clicking a tarnished brass lighter on this exact tape at 9:15 PM on November 4, 2026."],
                    "emotions": {"surface_emotion": "incandescent_series_finale_threshold_poise", "hidden_underlying_emotion": "profound_unarmored_readiness_for_the_final_curtain"},
                    "needs": ["Walk beside Simone and all five leads into Tuesday's Tony Nominations, May's 32-house vote, and The Open House World Premiere"],
                    "intentions": "Close April cleanly on Beat 1's worn white spike tape and enter the Grand Series Finale.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, luminous calm standing beside an unarmored partner and four sovereign co-leads thirty-nine hours before Broadway votes.",
                    "whole_life_pressure": "May 2 Tony Nominations morning at 8:30 AM, Homecoming closing month, and May World Premiere of The Open House.",
                    "sensory_perceptions": {
                        "sight": "Julian's empty hands, Ewan's Sitka spruce, and Nadia Patel and Devon Brooks holding the locked 118-page tech script.",
                        "hearing": "Alistair trading quiet breakfast logistics with Evelyn Cho near the proscenium.",
                        "touch_and_kinesthetics": "Solid warmth of Julian's palm meeting hers right over white spike tape.",
                        "smell": "Pine boards and spring dusk.",
                        "taste": "Warm ginger tea.",
                    },
                    "triggered_memories": ["Beat 299 hearing Julian read four raw lines from page twenty-eight without a shred of armor."],
                    "emotions": {"surface_emotion": "luminous_series_finale_readiness", "hidden_underlying_emotion": "deep_love_watching_every_promise_across_five_seasons_hold"},
                    "needs": ["Step into May 2028 beside Julian and four equal leads with zero masks left"],
                    "intentions": "Walk out into April twilight with Julian toward the Grand Series Finale.",
                    "internal_monologue": "Eighteen months since Beat One. Thirty-four raw pages by our lamp, thirty-nine hours to Tony morning, ten houses chasing seventeen, and two new directors ready for opening night. Let us take the final curtain.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_diane_kessler",
                    "entity_type": "human",
                    "unconscious_effects": "Razor-taut vigilance counting every single one of her 22 remaining League houses after hearing Nordic and Mayfair replaced Evelyn Cho's $2.4M advances.",
                    "whole_life_pressure": "Three mid-sized landlords in her 22-house bloc stopped returning her weekend calls.",
                    "sensory_perceptions": {"sight": "Her 22-theatre Broadway tally sheet marked in red ink beneath a brass Midtown desk lamp.", "hearing": "Victor Chen insisting on speaker that Hudson Stream must raise its 36-month offer or lose Broadway forever.", "touch_and_kinesthetics": "Fountain pen resting still over the 17-house majority line.", "smell": "Polished oak and cold espresso.", "taste": "Dry mineral water."},
                    "triggered_memories": ["Beat 295 Evelyn Cho peeling seven houses loose right in front of Commissioner Morales."],
                    "emotions": {"surface_emotion": "braced_endgame_litigator_steel", "hidden_underlying_emotion": "cold_recognition_that_victor_2_4m_strike_backfired"},
                    "needs": ["Hold at least 16 of her 22 remaining League houses in May's Master Contract vote or negotiate a dignified Broadway settlement"],
                    "intentions": "Convene an emergency Monday evening caucus of her 22 League owners ahead of Tuesday's Tony Nominations shockwave.",
                    "internal_monologue": "Three of my landlords booked breakfast with Evelyn Cho and Alistair Finch. Tuesday's Tony Nominations decide whether my wall holds sixteen houses or breaks straight past seventeen.",
                    "offscreen_activity": "Calls an emergency Monday evening caucus of her 22 locked League owners ahead of May 2 Tony Nominations and May's 32-house Master Contract vote.",
                },
            ],
        },
        "screenplay_beat": {"script": script304},
        "player_handoff": {
            "active_dilemma": "Season 5 Act III closes on Sunday, April 30, 2028 exactly 39 hours before Tuesday May 2 Tony Nominations morning (5-way Leading ballot risk), with 10 Clean-Glass Broadway houses chasing 7 flips against Diane Kessler's 22 for May's 32-house Master Contract vote, Nadia Patel & Devon Brooks locked for The Open House's May World Premiere, and 34 fresh handwritten pages waiting on Grove Street.",
            "prompt": "Enter the GRAND SERIES FINALE (Chunk 22, Beats 305-320) on Tuesday morning, May 2, 2028 at 8:30 AM EDT as Tony Nominations read live, May's 32-house Broadway Clean-Glass Master Contract goes to the floor, The Open House takes its World Premiere Curtain, and The Fourth Wall Rehearsal reaches its permanent closing ghost light.",
        },
    }

    return [(p301, beat301), (p302, beat302), (p303, beat303), (p304, beat304)]


def build_chunk_21_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        build_chunk_21_part_a()
        + build_chunk_21_part_b()
        + build_chunk_21_part_c()
        + build_chunk_21_part_d()
    )


def append_curated_chunk_21_qa(qa_path: Path) -> int:
    """Append 8 curated cross-season Beat 1->304 multi-hop & Season 5 Act III QA items."""
    existing_lines = [ln for ln in qa_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing_lines) + 1

    curated = [
        {
            "category": "fmcs_federal_mediation_showdown_and_morales_order",
            "target_entity": "trg_shubert_alley_clean_glass_showdown",
            "evidence_beats": [287, 288, 290, 291, 294, 295, 296],
            "question": "Trace how Commissioner Raymond Morales handled Diane Kessler's 29-house FMCS Multi-Employer Impasse petition across Beats 290-296, what specific commercial compromise fractured Diane's 29-house wall, what exact trigger retired cleanly to expired, and what binding May condition Morales bolted onto Broadway?",
            "ground_truth": {
                "fmcs_arc_and_ruling": "Opening Mon Apr 10 at 26 Federal Plaza (Beat 290), Bronx-born FMCS Commissioner Raymond Morales (58) cut cleanly past both UK appellate rhetoric and League bluster, imposing a 48-hour evidentiary hold and ordering Diane Kessler to disclose Mar 24 - Apr 4 League emails after Greg Okafor presented Diane's retaliatory Mar 24 voter-screening order alongside 19 sworn Equity US actors (5 St. Mark at 96.8% + 14 Cortlandt at 96.2%). When independent 2-house League owner Evelyn Cho (52, Astor & Mansfield Theatres) brought her own CPA to audit St. Mark's unsubsidized Schedule B Broadway books on Wed Apr 12 (Beat 294), Equity US crafted a recoupment-indexed perpetual residual ramp (baseline residuals from dollar one stepping up to full equal-pool perpetual share upon capture recoupment, with zero flat buyout and zero 36-month sunset). At Wed 4 PM FMCS (Beat 295), after Helen Brennan's sworn compliance clearance killed Victor Chen's hospitality smear and Morales exposed Diane's Mar 25 email tying voter suspension to Hudson Stream compliance, Evelyn Cho pulled 7 of Diane's 29 locked houses off the petition (cracking the 32-house Broadway map to 22 hardline vs. 10 Clean-Glass/independent). On Thu Apr 13 (Beat 296), Morales DENIED the standstill (clearing St. Mark Apr 22 & Cortlandt Apr 25 captures and protecting independent LA/SF voter screenings), RETIRING trg_shubert_alley_clean_glass_showdown cleanly to expired while refusing federal fiat over Diane's remaining 22 houses and PLANTING trg_broadway_clean_glass_master_ratification_window: a binding May 32-house Master Contract ratification vote requiring both April captures to clear <= 16.0 dB fixed brass-pinned federal hardware audits, verified recoupment accounting, and >= 92.0% commercial box office."
            },
        },
        {
            "category": "victor_chen_voter_blackout_and_five_city_clean_glass_counter",
            "target_entity": "npc_victor_chen",
            "evidence_beats": [287, 288, 291, 293, 295, 298, 301, 304],
            "question": "Trace the escalation between Victor Chen's 29-house Tony voter digital lockout and St. Mark's independent voter screening network from Beat 288 through Beat 304, including exact verified voter totals across cities.",
            "ground_truth": {
                "voter_war_progression": "After buying exclusive North American Tony Voter Digital Screening rights across Diane Kessler's 29 League houses (Beat 287), Victor Chen escalated during Mon Apr 10 FMCS recess (Beat 291) by launching an automated free 4K home-streaming portal hitting all 800 Tony voters for all 29 League shows, specifically exploiting couch convenience against West Coast/Sun Belt voters who could not reach NYC, Chicago, or London. On Tue Apr 11 (Beat 293), St. Mark's three-city tap-water screenings verified 652 of 800 Tony voters (112 UK/European voters via Tessa Byrne at Royal Court London, 148 Midwest voters via Naomi Delgado at Chicago's Music Box, and 392 NYC live voters at St. Mark) while Victor's proxy filed a cynical Tony hospitality-rule complaint that Helen Brennan swiftly exonerated via zero-catering affidavits (Beat 295). Following Morales's Apr 13 injunction protecting independent screenings, Evelyn Cho and Clive Henshaw added Silver Lake (Los Angeles) and San Francisco arthouse dark-fiber screens, lifting verified independent voter reach to 744 of 800 by Sun Apr 16 (Beat 298), 758 by Sat Apr 22's capture (Beat 301), and 768 of 800 by Sun Apr 30 (Beat 304), 39 hours before Tue May 2 Tony Nominations."
            },
        },
        {
            "category": "nadia_patel_devon_brooks_april_10_to_first_tech_succession_proof",
            "target_entity": "trg_open_house_tech_and_premiere_crucible",
            "evidence_beats": [272, 277, 286, 289, 294, 297, 298, 300, 303],
            "question": "Track every test Nadia Patel and Devon Brooks survived launching Daniel's complete 118-page The Open House across Beats 289-303 while Julian honored his surrendered steel office key 100%, including Ewan's hardware solution and the newly planted Season 5 Act III crucible.",
            "ground_truth": {
                "co_directing_tech_proof": "On Mon Apr 10 at 8:55 AM (Beat 289), Nadia Patel lifted Julian's plain steel office key cleanly off Claire's PATEL / BROOKS hook beside Devon Brooks; when Daniel delivered 53 new Act Two pages (completing the 118-page draft) and reflexively handed the top copy toward Julian, Devon smoothly intercepted it and Julian backed him without peeking at a page. On Wed Apr 12 (Beat 294), when Act Two's half-clicked door reveal required unlatching two Sitka spruce panels mid-scene and Martha angrily ordered Julian downstairs to stop Devon, Julian refused 100% and sent Ewan MacAllister strictly as union master carpenter under Patel/Brooks's command, leading Ewan to engineer a 21m40s flush brass-spline deck channel protecting Rafael's 86-second ramp. On Sat Apr 15 (Beat 297), when double-duty exhaustion made Callum Reid snap at Devon over a 6th pass, Nadia stepped in peer-to-peer with Clause Four's stopwatch calling a 15-minute Equity rest while Julian stayed completely behind vestibule glass. When Equity warned double-duty casts sat 2.5 hours from weekly rest limits and Martha demanded delaying premiere to late June (Beat 298), Nadia, Devon, Daniel, and Claire unveiled their Split-Deck Half-Day Tech Protocol on Fri Apr 21 (Beat 300), recovering 5 full hours of union rest margin, making Martha tear up her delay memo and planting trg_open_house_tech_and_premiere_crucible. Finally, on Fri Apr 28 (Beat 303), with Julian waiting outside closed lobby doors, Devon and Nadia solved a live Cue 84 tech deadlock in 4 minutes via Clause Four's two-take actor rule (5-0 for Take Two's cold-draft amber silhouette) before inviting Julian strictly as a peer guest into Row Ten."
            },
        },
        {
            "category": "dual_broadway_clean_glass_federal_captures_15_7db_and_15_6db",
            "target_entity": "trg_broadway_clean_glass_master_ratification_window",
            "evidence_beats": [202, 245, 250, 285, 296, 300, 301, 302],
            "question": "Compare the exact acoustic certification numbers, hardware safeguards, live contingencies, and federal audit outcomes of Broadway's first two Clean-Glass live captures at St. Mark (Apr 22) and Cortlandt Theatre (Apr 25) across Beats 300-302.",
            "ground_truth": {
                "dual_broadway_captures": "Under Commissioner Morales's Apr 13 order requiring <= 16.0 dB fixed brass-pinned compliance, Ewan MacAllister and Clive Henshaw fitted St. Mark's rear mezzanine rail with doubled Scottish wool duct baffles, twin machined brass lock pins (focus + base dowel), zero motorized pan-heads, and matte black gaffer tape burying the red tally LED, earning federal pre-check certification at 15.7 dB on Fri Apr 21 (Beat 300). On Sat Apr 22 (Beat 301), St. Mark executed Broadway's first Equity US Clean-Glass live capture at 15.7 dB unbroken across 2h36m (97.4% week pace); when an FDNY siren wailed past West 44th Street during Act Two's closing 10-second stillness, all five equal leads held their breath straight through the Manhattan street noise without blinking, prompting Daniel to cap his red veto pen and Morales's observer to stamp Audit One PASSED across NYC, Chicago Music Box, Royal Court London, Silver Lake LA, and San Francisco. Three nights later on Tue Apr 25 (Beat 302), Alistair Finch's Cortlandt Theatre across Shubert Alley cleared Audit Two PASSED at 15.6 dB under Peter Halvorsen and Clive Henshaw with Ewan's twin brass pins and all 14 Cortlandt actors locked under perpetual Equity US residuals, with Nadia Patel watching strictly as an invited Broadway guest beside Devon Brooks."
            },
        },
        {
            "category": "evelyn_cho_2_4m_retaliation_and_nordic_mayfair_cinema_bridge",
            "target_entity": "npc_evelyn_cho",
            "evidence_beats": [233, 234, 290, 294, 295, 298, 302, 303, 304],
            "question": "How did Hudson Stream Global retaliate against independent Broadway theatre owner Evelyn Cho after she broke Diane Kessler's 29-house wall (Beats 298 & 302), and what exact commercial coalition answered that retaliation dollar for dollar by Beat 303?",
            "ground_truth": {
                "evelyn_cho_bridge": "After Evelyn Cho (owner of the Astor and Mansfield Theatres) peeled 7 of Diane Kessler's 29 locked houses off the FMCS standstill petition on Wed Apr 12 (Beat 295), Victor Chen first threatened (Beat 298, Sun Apr 16) and then formally executed at 5:00 PM Tue Apr 25 (Beat 302, delivered directly inside Cortlandt Theatre's lobby right as Diane docketed May's 32-house Master Contract vote) a $2.4 million revocation of pre-booked Hudson Stream autumn digital advances for Astor and Mansfield to terrify Diane's remaining 22 landlords. Mirroring Season 4's answer to Thames Broadcast's £90K youth-grant retaliation (Beats 233-234), Clive Henshaw mobilized Copenhagen's Nordic Art-House consortium alongside Alistair Finch's self-interested European theatrical cinema partners and Martha Rosen: on Fri Apr 28 (Beat 303), they executed a $2.4 million Broadway Clean-Glass Commercial Cinema Bridge covering Astor, Mansfield, and Evelyn's five partner houses with zero flat buyouts, zero 36-month sunsets, and full Equity US recoupment-indexed perpetual residuals - immediately drawing three more of Diane's 22 wavering landlords into private breakfast talks ahead of May's 17-of-32 majority vote (Beat 304)."
            },
        },
        {
            "category": "julian_creative_rebirth_from_blank_pad_to_34_pages_beat_1_to_304",
            "target_entity": "pc_julian",
            "evidence_beats": [1, 42, 64, 272, 276, 283, 289, 292, 299, 304],
            "question": "Trace Julian Kaczmarek's private creative transformation under trg_offstage_parity_vow across Season 5 Act III (Beats 289, 292, 299, and 304), connecting his lone Grove Street key to his brand-new handwritten manuscript pages.",
            "ground_truth": {
                "julian_handwritten_manuscript_arc": "Having permanently sealed Beat 1's brass lighter in Equity File 44-B (Beat 42) and permanently transferred his plain steel St. Mark director's office key onto Claire's PATEL / BROOKS hook (Beats 272, 277, lifted into active co-director use in Beat 289), Julian's key ring holds ONLY Beat 64's ordinary brass Grove Street house key. On Mon Apr 10 dark night (Beat 292), Simone spotted a plain yellow legal pad beside the Grove Street lamp holding Julian's first 4 penciled pages written from scratch at dawn; under Offstage Parity, Julian dropped all strategist composure and admitted that starting as an unasked-for beginner scared him more than Diane Kessler because the pages might be terrible, and Simone protected his space by leaving the pad untouched. By Tue Apr 18 (Beat 299), the unnamed yellow legal pad stack grew to 28 handwritten pages; after Simone confessed her own double-duty physical fatigue, Julian risked raw exposure by reading four unedited lines aloud ('Nobody locks a door because they hate the hallway. They lock it because they forgot how to sit at an empty table without counting who left first. Pull the chair out anyway. Let the cold air stay.'), deepening their unarmored adult intimacy. By Beat 304 (Sun Apr 30), the manuscript reached 34 handwritten pages waiting quietly beside Grove Street's lamp entering the Grand Series Finale."
            },
        },
        {
            "category": "broadway_32_house_math_and_box_office_trajectory_beat_288_to_304",
            "target_entity": "grp_production_equity",
            "evidence_beats": [278, 284, 288, 295, 296, 298, 301, 304],
            "question": "Verify the exact 32-theatre Broadway League faction arithmetic and St. Mark's zero-discount box-office progression across Season 5 Act III (Beats 288 through 304) entering the May 2028 Grand Series Finale.",
            "ground_truth": {
                "faction_and_gross_math": "Entering Chunk 21 at Beat 288, Diane Kessler held 29 of 32 Broadway theatres locked against 3 holdouts (St. Mark, Alistair Finch's Cortlandt Theatre, and 1 downtown non-profit), with St. Mark Week Five at 96.8% paid capacity. On Wed Apr 12 (Beat 295), Evelyn Cho pulled 7 of Diane's 29 houses (Astor, Mansfield, and 5 partner independent venues) off the FMCS standstill petition, shifting the 32-house Broadway balance cleanly to 10 Clean-Glass/independent houses vs. Diane Kessler's 22 locked League houses (10 + 22 = 32), meaning the Clean-Glass coalition needs 7 more commercial houses to flip in May to achieve a 17-to-15 majority on Broadway's five-year Master Contract (Beat 304). Simultaneously, St. Mark climbed every single week with zero flash discounts well clear of both Clause Four (90.0%) and Commissioner Morales's federal commercial floor (92.0%): 96.8% Week Five (Beat 288) -> 97.1% Week Six (Beat 298, vs. Cortlandt 96.6%) -> 97.4% Week Seven capture week (Beat 301) -> 97.6% Week Eight close on Sun Apr 30 (Beat 304, vs. Cortlandt 96.9%)."
            },
        },
        {
            "category": "season_5_act_3_exact_2028_calendar_and_timezone_verification",
            "target_entity": "trg_transatlantic_coop_guild_charter",
            "evidence_beats": [288, 289, 292, 293, 296, 299, 301, 304],
            "question": "Verify the exact monotonic 2028 leap-year dates, days of the week, and three-city timezone offsets (New York EDT, Chicago CDT, London BST) across Season 5 Act III (Beats 289-304).",
            "ground_truth": {
                "calendar_and_timezone_check": "Chunk 21 runs strictly monotonically from Mon Apr 10, 2028 08:55 AM EDT (2028-04-10T12:55:00Z, Beat 289) through Sun Apr 30, 2028 05:15 PM EDT (2028-04-30T21:15:00Z, Beat 304), exactly 39 hours ahead of Tue May 2, 2028 8:30 AM EDT Tony Nominations morning. Because both US DST (EDT = UTC-4, Chicago CDT = UTC-5) and UK BST (UTC+1) remain continuously active throughout April 2028, every transatlantic link accurately maintains a 5-hour NYC-to-London gap and 1-hour NYC-to-Chicago gap (e.g., Beat 293 Tue Apr 11: 4:30 PM EDT / 9:30 PM BST London Royal Court wrap / 3:30 PM CDT Chicago Music Box check-in; Beat 298 Sun Apr 16: 5:45 PM EDT / 10:45 PM BST / 4:45 PM CDT; Beat 304 Sun Apr 30: 5:15 PM EDT / 10:15 PM BST / 4:15 PM CDT), with late-evening NYC Grove Street / capture beats correctly rolling UTC into the following morning (e.g., Mon Apr 10 10:20 PM EDT = 2028-04-11T02:20:00Z in Beat 292; Sat Apr 22 9:56 PM EDT = 2028-04-23T01:56:00Z in Beat 301)."
            },
        },
    ]

    with qa_path.open("a", encoding="utf-8") as f:
        for item in curated:
            full_item = {"qa_id": f"rpg_qa_{next_id:04d}", **item}
            f.write(json.dumps(full_item, ensure_ascii=False) + "\n")
            next_id += 1
    return next_id - 1


def append_chunk_22_handoff_brief(handoff_path: Path) -> None:
    """Append Season 5 GRAND SERIES FINALE Launchpad Brief (Chunk 22: Beats 305-320)."""
    extra = """
---

## 3. Season 5 GRAND SERIES FINALE Launchpad Brief (Chunk 22: Beats 305-320: *May-June 2028: Tony Nominations & Ceremony, The 32-House Broadway Clean-Glass Ratification, The Open House World Premiere & The Final Ghost Light*)

### Season 5 Act III Settled Ledger (Beats 289-304: Closed & Irreversible)
1. **FMCS Federal Mediation Victory With Real Broadway Teeth (Beats 290-291, 294-296):** At 26 Federal Plaza before dry Bronx-born Senior Federal Mediator **Raymond Morales (58)**, Julian, Greg Okafor, Priya Subramanian, Martha Rosen, Alistair Finch, and 19 sworn Equity US actors (5 St. Mark + 14 Cortlandt) defeated Diane Kessler's 29-house Multi-Employer standstill petition. Independent 2-house League owner **Evelyn Cho (52, Astor & Mansfield Theatres)** brought her CPA to audit St. Mark's unsubsidized Schedule B Broadway books (Beat 294), unlocking Equity US's **recoupment-indexed perpetual residual ramp** (baseline residuals from dollar one stepping up to full equal-pool perpetual share upon recoupment, zero buyouts, zero 36-month sunset) and peeling **7 of Diane Kessler's 29 locked houses** off the petition in Room 14B (Beat 295, cracking the 32-house Broadway map to **10 Clean-Glass/independent vs. 22 hardline League houses**). On Thu Apr 13 (Beat 296), Commissioner Morales **DENIED the standstill**, cleared Apr 22 & Apr 25 captures, enjoined Hudson Stream from obstructing independent LA/SF voter screenings, **retired `trg_shubert_alley_clean_glass_showdown` cleanly to `expired`**, and **planted `trg_broadway_clean_glass_master_ratification_window`**: a binding May 32-house Master Contract ratification vote requiring both April captures to clear `<= 16.0 dB` federal hardware compliance, verified recoupment accounting, and `>= 92.0%` box office!
2. **Dual Historic Broadway Clean-Glass Live Captures & The $2.4M Cinema Bridge (Beats 293, 298, 300-303):** Countering Victor Chen's 29-house 4K home Tony voter portal and a swiftly debunked hospitality-rule smear (exonerated by Helen Brennan's signed clearance!), Martha, Naomi Delgado (Chicago Music Box), Tessa Byrne (Royal Court London), Evelyn Cho, and Clive Henshaw expanded independent voter reach across 5 cities (NYC, Chicago, London, Silver Lake LA, San Francisco) to **`768 of 800 Tony voters`**. Ewan MacAllister's doubled Scottish wool baffles and twin machined brass lock pins passed federal audits at **`15.7 dB`** at St. Mark (Sat Apr 22, Beat 301 - five leads holding 10 seconds of silence straight through a wailing West 44th Street fire siren; Daniel capping his red veto pen!) and **`15.6 dB`** at Cortlandt Theatre (Tue Apr 25, Beat 302 - 14 Cortlandt actors locked under perpetual residuals!). When Victor Chen retaliated at 5 PM Apr 25 by formally revoking **$2.4M** in Hudson Stream autumn advances from Evelyn Cho's Astor & Mansfield Theatres right as Diane docketed May's 32-house vote, Clive Henshaw's Copenhagen **Nordic Art-House consortium + Alistair Finch's European theatrical cinema partners** closed a **$2.4M Broadway Clean-Glass Cinema Bridge** on Fri Apr 28 (Beat 303), immediately pulling three more of Diane's 22 wavering landlords into private breakfast meetings!
3. **Nadia Patel & Devon Brooks Passing Real Tech-Week Fire Completely Free of Julian (Beats 289, 294, 297-298, 300, 303):** Lifting Julian's plain steel director's office key off Claire's `PATEL / BROOKS` hook on Mon Apr 10 (Beat 289) as Daniel delivered his complete **118-page script** of *The Open House*, Nadia and Devon survived every crucible without a single founder note: Devon intercepting Daniel's habitual script handoff (Beat 289), Julian refusing Martha's order to cross the stairwell and sending Ewan strictly under Patel/Brooks's command to engineer a **21m40s flush brass-spline deck channel** protecting Rafael's 86-second ramp (Beat 294), Nadia checking Devon's double-duty overdrive with Clause Four's stopwatch when Callum snapped (Beat 297), their **Split-Deck Half-Day Tech Protocol** recovering **5 full hours** of Equity rest margin so Martha tore up her June delay memo (**planting `trg_open_house_tech_and_premiere_crucible`**, Beat 300), and solving a live Cue 84 lighting/door tech deadlock in 4 minutes via Clause Four's two-take actor rule on Fri Apr 28 (Beat 303) before inviting Julian strictly as a peer guest into Row Ten!
4. **Earned Grove Street Parity & Julian's 34 Fresh Handwritten Pages (Beats 292, 299, 304):** Two deeply restorative consensual adult intimate sequences under `trg_offstage_parity_vow` (50% non-graphic soft-erotic / 50% crisp HBO fade-to-black) honoring Beat 64's lone brass Grove Street key as Julian risked raw beginner vulnerability writing from scratch (`4 pages -> 28 pages -> 34 pages` by Apr 30), reading four unedited lines aloud to Simone in Beat 299 without a scrap of old director armor.
5. **Beat 304 Season 5 Act III Cliffhanger (`2028-04-30T21:15:00Z`, Sun Apr 30, 5:15 PM EDT / 10:15 PM BST / 4:15 PM CDT):** St. Mark closes Week Eight at **`97.6%`** (Cortlandt `96.9%`) with **`768 of 800 Tony voters`** reached - **39 hours** before **Tue May 2, 2028 8:30 AM EDT Tony Nominations Morning** (real 5-way Leading ballot splitting!), **May's 32-house Broadway Master Contract Ratification Vote** (`10 vs. 22`, chasing 7 decisive commercial flips for `17 of 32`!), **May's World Premiere Curtain of *The Open House*** under Nadia Patel & Devon Brooks, and Julian's **34 handwritten pages** waiting beside Simone's lamp!

### Active Triggers Entering THE GRAND SERIES FINALE (8 Active: 3 Core Anchors + 2 Season 5 Hooks + 1 Act II Clock + 2 Act III Clocks)
1. **`trg_offstage_parity_vow`** (`active`, Core Anchor #1): Julian & Simone anchored completely unarmored on Grove Street (Beat 64's lone brass key + Julian's 34 fresh handwritten pages).
2. **`trg_transatlantic_coop_guild_charter`** (`active`, Core Anchor #2): Year Two roaring at `97.6%` across NYC, Chicago, London, LA, and SF.
3. **`trg_five_seat_repertory_equal_cast_pact`** (`active`, Core Anchor #3): 39 hours to May 2 Tony Nominations morning facing genuine 5-way Leading ballot splitting!
4. **`trg_broadway_clean_glass_homecoming_pact`** (`active`, Season 5 Hook #1): Both St. Mark (`15.7 dB`) and Cortlandt (`15.6 dB`) federally certified entering May's industry-wide Broadway codification vote.
5. **`trg_coop_founder_succession_crucible`** (`active`, Season 5 Hook #2): Poised for permanent completion upon *The Open House*'s May World Premiere Curtain!
6. **`trg_shared_floor_co_directing_compact`** (`active`, Season 5 Act II Clock #1): Nadia Patel & Devon Brooks holding `PATEL / BROOKS` steel key into final dress & Opening Night.
7. **`trg_broadway_clean_glass_master_ratification_window`** (`active`, Season 5 Act III Clock #1 - planted Beat 296): May 2028 32-house Broadway Master Contract ratification vote (`10 vs. 22`, chasing 7 flips for `17 of 32`)!
8. **`trg_open_house_tech_and_premiere_crucible`** (`active`, Season 5 Act III Clock #2 - planted Beat 300): May 2028 World Premiere Curtain of Daniel's 118-page *The Open House* under Split-Deck rest rules and zero founder override!

### GRAND SERIES FINALE MANDATE (Chunk 22, Beats 305-320)
- Deliver an unforgettable, earned, HBO-prestige **Series Finale** (never cheap or saccharine - honor real 5-way Tony split math cleanly, fight Diane Kessler & Victor Chen down to the wire on the 32-house Broadway League floor, let Nadia Patel & Devon Brooks open *The Open House* to thunderous truth with Naomi Delgado flying in from Chicago and Tessa/Sir Malcolm/Gareth/Harriet/Priya/Ewan/Clive/Alistair/Halvorsen witnessing the full 5-season tapestry, retire all remaining operational Season 5 clocks cleanly while preserving the enduring core vows, and close Beat 320 at **9:15 PM EDT** beneath one warm ghost light over Beat 1's worn white spike tape echoing Beats 1, 64, 128, 192, and 256!).
"""
    with handoff_path.open("a", encoding="utf-8") as f:
        f.write(extra)


def main() -> None:
    engine = ensure_chunk_20_checkpoint()
    beats = build_chunk_21_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 21, got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_metrics: list[dict[str, Any]] = []

    print(
        f"Building Chunk 21 Season 5 Act III (Beats 289-304) for {engine.title} "
        f"from checkpoint beat_count={engine.beat_count}..."
    )
    for offset, (player_input, beat_json) in enumerate(beats, start=289):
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

    assert engine.beat_count == 304, f"Expected 304 cumulative beats, got {engine.beat_count}"

    chronicle_summary = (
        "Across Season 5 Act III (Apr 10 - Apr 30, 2028), Nadia Patel closed Hargrave cleanly and lifted Julian's plain steel director's office key "
        "off Claire's PATEL / BROOKS hook beside Devon Brooks as Daniel delivered the complete 118-page script of The Open House, with Julian honoring "
        "his surrendered floor 100% across every collision while quietly writing his own first 34 raw penciled pages at Grove Street beside Simone "
        "(reading four unedited lines aloud under Offstage Parity). Downtown at 26 Federal Plaza before sharp FMCS Commissioner Raymond Morales (58), "
        "Diane Kessler's 29-house Multi-Employer standstill and Victor Chen's 4K 800-voter home portal collided against St. Mark (96.8% -> 97.6%), "
        "Cortlandt's 14 sworn Equity actors, Helen Brennan's zero-hospitality clearance of NYC/Chicago/London voter screenings, and independent 2-house "
        "League owner Evelyn Cho (52, Astor & Mansfield Theatres), who audited St. Mark's unsubsidized Schedule B books and peeled 7 of Diane's 29 houses "
        "loose onto Equity US's recoupment-indexed perpetual residual ramp (cracking Broadway 10 vs. 22). On Apr 13 Morales denied the standstill, "
        "protected LA/SF independent voter screenings (reaching 768 of 800 Tony voters), retired trg_shubert_alley_clean_glass_showdown to expired, and "
        "planted trg_broadway_clean_glass_master_ratification_window gating May's 32-house Master Contract vote on federal <= 16.0 dB audits. Both "
        "St. Mark (Apr 22 at 15.7 dB through a West 44th siren) and Cortlandt (Apr 25 at 15.6 dB) passed spotless under Ewan's twin brass pins and Clive's "
        "unmoving wide frame. When Victor Chen retaliated by revoking $2.4M in Hudson Stream advances from Evelyn Cho's houses as Diane docketed May's vote, "
        "Nordic Art-House and Alistair's European cinema partners replaced all $2.4M on Clean-Glass terms, while Nadia and Devon beat Martha's June delay "
        "via their Split-Deck Half-Day Tech Protocol (planting trg_open_house_tech_and_premiere_crucible) and solved Cue 84 via Clause Four on Apr 28, "
        "leaving May 2 Tony Nominations (39 hours out), May's 32-house vote (10 chasing 17), and The Open House World Premiere poised for the Grand Series Finale."
    )
    engine.arc_summaries.append({
        "chunk_index": 21,
        "beat_range": "289-304",
        "time_span": "2028-04-10T12:55:00Z -> 2028-04-30T21:15:00Z (20d 8h 20m across 16 sequential beats)",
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
    total_qa_with_curated = append_curated_chunk_21_qa(OUT_DIR / "benchmark_qa.jsonl")
    qa_info["total_qa_items"] = total_qa_with_curated

    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=22,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_22_handoff.md",
    )
    append_chunk_22_handoff_brief(handoff_path)

    chunk21_words = sum(m["clean_words"] for m in beat_metrics)
    cum_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    cum_total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    all_triggers = {tid: tr.status for tid, tr in engine.triggers.items()}

    summary = {
        "cumulative_beats": engine.beat_count,
        "chunk_21_beats": len(beats),
        "chunk_21_errors": total_errors,
        "chunk_21_warnings": total_warnings,
        "chunk_21_visible_words": chunk21_words,
        "chunk_21_avg_dialogue_ratio": round(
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
        "chunk_21_beat_metrics": beat_metrics,
        "screenplay": sp_info,
        "benchmark_qa": qa_info,
        "handoff_path": str(handoff_path),
        "world_state_path": str(OUT_DIR / "world_state.json"),
        "beats_jsonl_path": str(OUT_DIR / "beats.jsonl"),
    }
    print("\n=== CHUNK 21 (SEASON 5 ACT III) BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
