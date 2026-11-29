#!/usr/bin/env python3
"""Build Chunk 19 (Beats 257-272, Season 5 - THE FINAL SEASON - Act I:
Homecoming on Forty-Fourth Street & The Empty Director's Chair)
for Scenario 02: The Fourth Wall Rehearsal.

Resumes reproducibly from the verified Chunk 18 checkpoint (beat_count == 256,
running build_chunk_18.py first if needed), advances 16 sequential HBO-grade beats
(Beats 257-272) with monotonic ISO timestamps (2028-02-28T15:00:00Z ->
2028-03-13T21:15:00Z, strictly honoring 2028 leap day Tue Feb 29 and US DST
spring-forward Sun Mar 12), validates every beat via validate_beat() asserting
0 errors, 0 warnings, 350-500 visible words, >=80% dialogue discipline, zero
em-dashes, zero en-dashes, and zero rolling lexical tics, folds all inline W/M/N
state changes, executes:
  - Homecoming load-in of Ewan MacAllister's Sitka spruce deck, flush 86-second
    wedge ramp, Callum's felt-padded chair, and twin brass pins over Beat 1's
    white spike tape at St. Mark (West 44th Street) opposite Alistair Finch's
    West 45th Street Cortlandt Theatre transfer of Hargrave (with Peter Halvorsen
    & Associate Director Nadia Patel);
  - Sharp, non-cartoonish institutional clashes with Broadway League labor counsel
    Diane Kessler (56), Hudson Stream EVP Victor Chen (47), and Tony Eligibility
    Chair Helen Brennan (62), planting trg_broadway_five_lead_tony_eligibility_gate;
  - Naomi Delgado (32) visiting honestly for 48 hours from her thriving Chicago
    storefront (never abandoning Chicago!) to anchor open peer-director interviews
    with Devon Brooks (37) and Nadia Patel (26) on Daniel's 65-page Act One draft
    of The Open House;
  - Exact 1-year anniversary of Beat 126's Transatlantic Co-Op Guild Charter
    (Wed Mar 8, 2028) paired with trg_open_house_peer_director_trial_window
    (Row Four Silence Bar), live blind-floor trials by Devon Brooks and Nadia
    Patel, a razor-sharp 3-3 ensemble deadlock where Julian voluntarily abstains
    from breaking the tie, and Beat 272's Season 5 Act I cliffhanger;
  - Two earned consenting adult sensual sequences on Grove Street under
    trg_offstage_parity_vow honoring Beat 64's brass key (50% non-graphic
    soft-erotic / 50% crisp HBO fade-to-black).
Exports:
  - world_state.json (272 cumulative beats)
  - beats.jsonl (272 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 272 beats, zero em-dashes, zero en-dashes)
  - benchmark_qa.jsonl (cross-season Beat 1->272 multi-hop & Season 5 Act I QA)
  - chunk_20_handoff.md (Season 5 Act II brief for Beats 273-288)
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
CHUNK18_SCRIPT = OUT_DIR / "build_chunk_18.py"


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


def ensure_chunk_18_checkpoint() -> RPGStateEngine:
    """Ensure OUT_DIR holds the exact Beat-256 Chunk 18 checkpoint before loading."""
    ws_path = OUT_DIR / "world_state.json"
    needs_rebuild = True
    if ws_path.exists():
        try:
            data = json.loads(ws_path.read_text(encoding="utf-8"))
            if int(data.get("beat_count", -1)) == 256:
                needs_rebuild = False
        except Exception:
            needs_rebuild = True

    if needs_rebuild:
        print("Rebuilding verified Chunk 18 checkpoint (Beats 1-256) first...")
        subprocess.run([sys.executable, str(CHUNK18_SCRIPT)], check=True)

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 256, f"Expected Chunk 18 checkpoint at beat_count==256, got {engine.beat_count}"
    return engine


def build_chunk_19_part_a() -> list[tuple[str, dict[str, Any]]]:
    """Beats 257-260: Spruce Back on Forty-Fourth, TULRCA Stops at the Atlantic, Leap Day in Shubert Alley, Beat Sixty-Four Key in the Deadbolt."""

    # =========================================================================
    # BEAT 257: Mon Feb 28, 2028 - 15:00:00Z (10:00 AM EST / 3:00 PM GMT)
    # St. Mark Repertory, West 44th Street, Mainstage.
    # Homecoming load-in: Ewan's Sitka spruce, flush 86-second wedge ramp,
    # Callum's felt-padded chair, and twin brass pins rest over Beat 1's worn
    # white spike tape. December South Bank closed solvent (96.4%), £92,500
    # funded 13 state schools, St. Mark docket buried since Week 45's 92.3%.
    # Daniel carries 65 complete Act One pages of The Open House.
    # Martha & Greg report Finch's Hargrave on West 45th Street (Cortlandt
    # Theatre) already at 91% spring advance with Halvorsen & Nadia Patel,
    # and Broadway League counsel Diane Kessler + Hudson Stream EVP Victor
    # Chen requested a formal 2:30 PM meeting upstairs in St. Mark's mezzanine.
    # =========================================================================
    p257 = (
        "Three and a half months across the Atlantic after South Bank's December extension closed solvent at ninety-six-point-four percent, "
        "on crisp Monday morning February 28, 2028 at ten o'clock EST inside St. Mark Repertory on West Forty-Fourth Street, I watch Ewan MacAllister "
        "bolt his final kiln-dried Sitka spruce panel and flush eighty-six-second knee ramp right over Beat One's worn white spike tape while Callum Reid "
        "glides his felt-padded sideways chair beside Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Claire, Daniel clutching sixty-five fresh yellow pages "
        "of Act One of The Open House, Martha Rosen, and Actors' Equity US deputy Greg Okafor as Tessa Byrne and Gareth Price watch on the London monitor. "
        "When Martha points straight through the brick wall toward West Forty-Fifth Street reporting Alistair Finch's Cortlandt Theatre transfer of Hargrave "
        "already lit its marquee at ninety-one percent spring advance with Peter Halvorsen and Associate Director Nadia Patel, and Greg warns Broadway League "
        "labor counsel Diane Kessler plus Hudson Stream executive Victor Chen requested a two-thirty PM meeting upstairs in our mezzanine, I keep both hands "
        "out of my pockets beside Beat One's tape and answer both rooms cleanly: "
        "\"Welcome home to West Forty-Fourth Street, everybody, and welcome to Broadway on equal footing, Imogen. "
        "Ninety-two thousand five hundred pounds funded thirteen London state schools, our November closing docket stayed buried since Week Forty-Five, "
        "and Ewan's Sitka spruce fits right over Beat One's spike tape without hiding a single scuff. "
        "Do not flinch at Alistair Finch hitting ninety-one percent one block north on Forty-Fifth Street; we already beat velvet twice on honest boards. "
        "Open the mezzanine doors wide for Diane Kessler and Victor Chen at two-thirty sharp, Martha, put Priya Subramanian on London speaker beside Greg, "
        "and let Daniel's sixty-five pages of The Open House wait strictly for our ensemble's open peer-director pool.\""
    )

    script257 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - MORNING",
        "",
        "10:00 AM EST / 3:00 PM GMT. Crisp winter sun cuts across Ewan MacAllister's Sitka spruce deck, flush 86-second ramp, Callum's felt-padded chair, and Beat 1's worn white spike tape. Julian, Simone, Imogen, Rafael, Hannah, Callum, Claire, Daniel (holding 65 yellow pages of 'THE OPEN HOUSE'), Martha, and Greg face Tessa and Gareth on monitor.",
        "",
        "EWAN",
        f"""Sixteen spruce panels bolted dead flush over your original Manhattan white tape, Julian, felt pads fresh under Callum's chair, and both fifteen-point-eight-decibel brass lock pins sitting shiny in Claire's steel case! Clydeside wood just crossed the Atlantic! {sc("W", "loc_rehearsal_stage", "loc_st_mark_stage", 50, {"physical_condition": "ewan_sitka_spruce_86s_ramp_and_beat_1_white_spike_tape_installed", "atmosphere": "electric_spring_2028_broadway_homecoming_load_in"}, "Ewan installed the Sitka spruce deck and flush knee ramp directly onto St. Mark's Broadway stage")}""",
        "",
        "IMOGEN",
        "My mum saw a photo of West Forty-Fourth Street on her phone at Manchester breakfast and nearly dropped her kettle! Five equal names above a Broadway marquee, zero probation tier!",
        "",
        "MARTHA",
        f"""Enjoy ten seconds of homecoming, everybody, then look straight through our north brick wall onto West Forty-Fifth Street! Alistair Finch lit Hargrave's marquee at the Cortlandt Theatre last night already at ninety-one percent spring advance, with Peter Halvorsen directing and Nadia Patel listed as Associate Director! {sc("W", "group_or_faction", "grp_production_equity", 25, {"alert_level": "finch_west_45th_cortlandt_91pct_advance_and_broadway_league_230pm_summons"}, "Finch's West 45th Street transfer opened at 91% advance alongside the Broadway League's 2:30 PM meeting demand")}""",
        "",
        "GREG",
        "And two minutes ago Broadway League lead labor counsel Diane Kessler called my desk requesting a formal two-thirty PM sit-down in your mezzanine alongside Victor Chen, head of live theatre acquisitions at Hudson Stream Global. They want an answer on Clean-Glass residuals before Broadway spring previews open.",
        "",
        "DANIEL",
        f"""Before anyone schedules my afternoon, sixty-five finished yellow pages of Act One of The Open House sit right here in daylight, Tessa and Hannah. Zero notes from Julian, strictly ready for our open peer-director shortlist. {sc("M", "person_or_agent", "npc_daniel", 25, {"location": "loc_st_mark_stage", "knowledge_gained": "Completed 65-page Act One draft of The Open House ready for peer-director interviews"}, "Daniel delivered Act One of his trilogy capstone for the ensemble's open director search")}""",
        "",
        "JULIAN",
        f"""Welcome home to West Forty-Fourth Street, everybody, and welcome to Broadway on equal footing, Imogen. Ninety-two thousand five hundred pounds funded thirteen London state schools, our November closing docket stayed buried since Week Forty-Five, and Ewan's Sitka spruce fits right over Beat One's spike tape without hiding a single scuff. Do not flinch at Alistair Finch hitting ninety-one percent one block north on Forty-Fifth Street; we already beat velvet twice on honest boards. Open the mezzanine doors wide for Diane Kessler and Victor Chen at two-thirty sharp, Martha, put Priya Subramanian on London speaker beside Greg, and let Daniel's sixty-five pages of The Open House wait strictly for our ensemble's open peer-director pool. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_st_mark_stage", "emotional": "serene_season_4_finale_grace -> razor_season_5_homecoming_focus"}, "Julian opened Season 5 Homecoming on West 44th Street facing Finch on 45th and the Broadway League at 2:30 PM")}""",
        "",
        "TESSA (ON SCREEN)",
        "Priya is already clearing her seven-thirty London calendar for your mezzanine speaker, Julian. Remember March eighth is one week away: our Co-Op Charter's exact one-year anniversary!",
        "",
        "SIMONE",
        "One block south of Finch, two-thirty upstairs, and Beat One's spike tape right under our boots. Good to be home.",
    ])

    beat257 = {
        "turn_metadata": {
            "beat_id": 257,
            "scene_title": "Spruce Back on Forty-Fourth",
            "location_id": "loc_st_mark_stage",
            "in_world_timestamp": "2028-02-28T15:00:00Z",
            "in_world_day_label": "Monday, Feb 28, 2028 - 10:00 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "104 days 17 hours 45 minutes",
            "calendar_check": "Advances monotonically across the Atlantic from Beat 256 (Mon Nov 15, 2027 21:15:00Z) past December's solvent South Bank extension to Mon Feb 28, 2028 15:00:00Z (10:00 AM EST / 3:00 PM GMT; 2028 is a verified leap year).",
            "why_cut_here": "Cuts right as the entire five-lead Co-Op lands physically back on Beat 1's white spike tape facing both Alistair Finch's 91% West 45th Street marquee and the Broadway League's 2:30 PM mezzanine reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "The Co-Op wants to launch its Spring 2028 Broadway Homecoming intact on West 44th Street while the Broadway League and Finch's 45th Street transfer immediately press in",
                    "what_if_they_fail": "American syndicates crush Clean-Glass at the Atlantic or break five-lead parity before spring previews even open",
                    "why_now": "Load-in morning Feb 28 with Diane Kessler and Victor Chen arriving upstairs in four and a half hours",
                },
                "value_charge_flip": "homecoming_warmth: triumphant_return -> immediate_manhattan_pressure",
                "active_opposition_and_clock": "Broadway League 2:30 PM summons + Alistair Finch's 91%-sold Cortlandt Theatre transfer one block north + March 8 Co-Op Charter 1-year anniversary",
                "someone_behaves_badly": None,
            },
            "core_problem": "London's 3-0 Court of Appeal victory won British law, yet West 44th Street runs under American commercial Broadway League rules right across the alley from Finch.",
            "pressure_and_dilemma": "Defend both Broadway Clean-Glass residuals and five-lead equal billing while keeping Julian cleanly off the directing floor for Daniel's 65-page Act One of The Open House.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work-hour stage load-in; Julian and Simone return to Grove Street together this week."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Approaches exact 1-year renewal anniversary on Wed Mar 8, 2028 with Clause Four's 90.0% floor active."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Imogen Adeyemi steps onto Broadway on full equal five-lead parity with zero probation tier."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Fires immediately as Finch hits 91% on West 45th Street and Broadway League counsel Diane Kessler requests a 2:30 PM meeting."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Daniel delivers 65 completed Act One pages of The Open House strictly for the open peer-director pool, keeping Julian hands-off."},
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": ["Alistair Finch's Hargrave lit the Cortlandt Theatre marquee on West 45th Street at 91% advance", "Diane Kessler and Victor Chen requested a 2:30 PM mezzanine meeting", "December Lyttelton closed solvent at 96.4% and St. Mark's closing docket stayed buried"],
                    "falsely_believes": ["Victor Chen is coming upstairs simply to bid up Clean-Glass streaming fees"],
                    "hides": ["Sharp producer hunger for clean US capital to underwrite Daniel's third play"],
                    "must_not_know": ["That Victor Chen is carrying a $650,000 buyout offer explicitly requiring breaking five-lead billing"],
                    "nested_tom": ["Martha believes Julian's calm tone hides how nervous he is about stepping off Daniel's third play"],
                },
                "npc_daniel": {
                    "knows": ["His 65-page Act One draft of The Open House is ready for peer director candidates", "Nadia Patel is across the alley at Cortlandt Theatre as Halvorsen's Associate Director"],
                    "falsely_believes": ["Every shortlisted peer director will naturally preserve his signature silent-pause tempo"],
                    "hides": ["Quiet nervousness handing his culminating trilogy script to a brand-new director"],
                    "must_not_know": ["That Brooklyn indie contender Devon Brooks plans to challenge his pause aesthetic head-on"],
                    "nested_tom": ["Daniel believes Julian will find sitting silently in Row Four harder than any courtroom fight"],
                },
            },
            "cause_and_effect": "Beat 256 closed Season 4 with both Season 5 hooks inked -> Because the Co-Op brought Ewan's Sitka spruce and all five equal leads back to West 44th Street opposite Finch's 91% transfer, Broadway League counsel Diane Kessler and Hudson Stream summon a 2:30 PM reckoning -> Irreversible consequence: Season 5's transatlantic homecoming enters live Manhattan combat immediately.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Gives a tearful speech welcoming the cast back to New York.",
                    "original_chosen_reaction": "Grants ten seconds of homecoming warmth before pointing straight through the north brick wall at Finch's 91% West 45th Street marquee.",
                    "new_light_reframe": "Immediately re-establishes Martha's sharp commercial realism and grounds Season 5's Broadway geography.",
                    "voice_fingerprint_check": "Blunt West 44th Street producer arithmetic belongs uniquely to Martha Rosen.",
                },
                {
                    "character_id": "npc_imogen",
                    "obvious_cliche_reaction": "Acts awestruck and timid stepping onto a Broadway stage.",
                    "original_chosen_reaction": "Drops a warm Manchester line about her mum's kettle while immediately claiming equal five-lead Broadway footing.",
                    "new_light_reframe": "Locks Imogen's Beat 196 equal-peer parity into Season 5 from the very first beat.",
                    "voice_fingerprint_check": "Grounded Salford warmth paired with fearless working-class candor belongs solely to Imogen Adeyemi.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical familiarity returning to Beat 1's worn white spike tape paired with a sharp, honest twinge glancing at Daniel's 65 yellow pages he cannot direct.",
                    "whole_life_pressure": "Four and a half hours until Diane Kessler and Victor Chen sit down upstairs.",
                    "sensory_perceptions": {
                        "sight": "Kiln-dried Sitka spruce flush over Beat 1's scuffed white spike tape; Daniel's thick yellow folder.",
                        "hearing": "Ewan's ratchet settling cleanly and Broadway trucks rumbling outside West 44th Street.",
                        "touch_and_kinesthetics": "Cool February draft slipping off the stage-door alley across empty palms.",
                        "smell": "Fresh-planed Scottish spruce and Manhattan coffee.",
                        "taste": "Crisp black coffee.",
                    },
                    "triggered_memories": ["Beat 1 clicking tarnished brass on this exact floor sixteen months ago."],
                    "emotions": {"surface_emotion": "steady_homecoming_command", "hidden_underlying_emotion": "sharp_quiet_ache_facing_the_empty_directors_chair"},
                    "needs": ["Meet Diane Kessler and Victor Chen openly with both Equity unions on the record at 2:30 PM"],
                    "intentions": "Prepare St. Mark's mezzanine with Priya Subramanian live on speaker beside Greg Okafor.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Razor alertness seeing Finch's 91% billboards one block away while St. Mark has yet to post spring preview numbers.",
                    "whole_life_pressure": "Spring insurance binder and Broadway League dues sit on her office desk.",
                    "sensory_perceptions": {
                        "sight": "Ewan's pale Scottish wood glowing under St. Mark's old house lights.",
                        "hearing": "Greg Okafor naming Diane Kessler and Victor Chen calmly.",
                        "touch_and_kinesthetics": "Cold leather folio tucked tight beneath one forearm.",
                        "smell": "Wood dust and stale radiator heat.",
                        "taste": "Sharp black tea.",
                    },
                    "triggered_memories": ["Beat 254 tearing up Nov 15's closing notice when St. Mark hit 92.3%."],
                    "emotions": {"surface_emotion": "unsentimental_broadway_grit", "hidden_underlying_emotion": "wary_curiosity_about_what_victor_chen_is_offering"},
                    "needs": ["Keep St. Mark solvent above Clause Four's 90.0% floor opposite West 45th Street"],
                    "intentions": "Seat Diane Kessler and Victor Chen at 2:30 PM and hear exact dollar numbers.",
                    "internal_monologue": "Ninety-one percent one block north before our first preview even loads in. Let us hear what Hudson Stream puts on walnut before anyone gives a speech.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_diane_kessler",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp labor-lawyer conviction that imported UK appellate doctrines cannot be allowed to fracture Broadway League multi-employer capitalization.",
                    "whole_life_pressure": "Three Broadway League producer board calls stacked before 5:00 PM.",
                    "sensory_perceptions": {"sight": "Red-tabbed US Taft-Hartley brief beside Victor Chen's Hudson Stream term sheet.", "hearing": "Midtown sirens ten floors below Times Square.", "touch_and_kinesthetics": "Heavy briefcase clasp snapping shut.", "smell": "Fresh legal paper and espresso.", "taste": "Mint."},
                    "triggered_memories": ["Reading Lady Justice Ashworth's Nov 12 London ruling over Thanksgiving weekend and spotting its US contagion risk."],
                    "emotions": {"surface_emotion": "cool_institutional_precision", "hidden_underlying_emotion": "genuine_respect_for_priya_subramanian_paired_with_iron_resolve"},
                    "needs": ["Contain Clean-Glass residuals before Equity US writes them into Broadway's 2028 standard agreement"],
                    "intentions": "Lay down the Broadway League's legal wall at 2:30 PM while Victor Chen tests St. Mark's unity with $650,000.",
                    "internal_monologue": "London's Court of Appeal was impressive theatre, Julian. Now let us see how your five-lead republic handles American capitalization and a six-hundred-fifty-thousand-dollar check.",
                    "offscreen_activity": "Reviews her Taft-Hartley brief with Victor Chen at Broadway League headquarters before walking three blocks down to St. Mark.",
                },
            ],
        },
        "screenplay_beat": {"script": script257},
        "player_handoff": {
            "active_dilemma": "Diane Kessler (Broadway League) and Victor Chen (Hudson Stream Global) arrive upstairs in four and a half hours to confront St. Mark's Clean-Glass residual pact and five-lead parity.",
            "prompt": "Step forward to 2:30 PM EST in St. Mark's mezzanine lounge to face Diane Kessler and Victor Chen with Priya Subramanian live on London speaker beside Greg Okafor.",
        },
    }

    # =========================================================================
    # BEAT 258: Mon Feb 28, 2028 - 19:30:00Z (+4h30m; 2:30 PM EST / 7:30 PM GMT)
    # St. Mark Mezzanine Lounge.
    # Diane Kessler (56, Broadway League Labor Counsel) & Victor Chen (47, EVP
    # Hudson Stream Global) confront Julian, Martha, Greg Okafor, Simone, Imogen,
    # Daniel, and Priya Subramanian (on speaker from London).
    # Diane argues smartly that UK TULRCA/Albany stops at the Atlantic and US
    # commercial capitalization cannot absorb uncapped perpetual streaming pools;
    # Victor Chen lays down $650,000 ($500K flat buyout + $150K "marquee bonus"
    # if Simone is billed solo above the title!).
    # FRICTION (someone_behaves_badly): Martha momentarily wavers aloud over $650K
    # funding The Open House outright, drawing sharp fire from Imogen & Simone.
    # Julian kills the buyout & billing split cold on open Equity US record.
    # =========================================================================
    p258 = (
        "Four hours and thirty minutes later at two-thirty PM EST around the walnut table in St. Mark's mezzanine lounge, "
        "I sit beside Simone, Imogen Adeyemi, Daniel, Martha Rosen, and Equity US deputy Greg Okafor with Priya Subramanian live on speaker from London "
        "facing Broadway League lead labor counsel Diane Kessler and Hudson Stream Global vice president Victor Chen. "
        "Listening evenly as Diane lays down her crisp American statutory brief arguing Lady Justice Ashworth's three-to-zero UK TULRCA ruling stops cold at the Atlantic "
        "and warning uncapped perpetual residuals will spook commercial Broadway capitalization, right before Victor slides a sleek six-hundred-fifty-thousand-dollar "
        "US live-capture contract across the wood offering five hundred thousand flat buyout plus a one-hundred-fifty-thousand-dollar marquee bonus if St. Mark "
        "elevates Simone solo above the title, I watch sharp heat erupt when Martha hesitates aloud over six hundred fifty thousand funding Daniel's third play outright "
        "and Imogen and Simone cut straight across her. Resting both palms flat on the walnut without blinking at Victor's figure, I answer all three of them straight: "
        "\"Credit to you for bringing real Broadway arithmetic instead of London threats, Diane, and nobody at this table thinks British statutes rewrite US labor law by magic. "
        "Hear what you actually just offered us, Victor: five hundred thousand flat buyout erasing every actor and stage manager's perpetual residual tail, "
        "plus one hundred fifty thousand in bribe money to demote four equal co-leads beneath Simone's name so Hudson Stream can sell a familiar star poster. "
        "Martha, breathe past that check for ten seconds: breaking Beat One-Ninety-Six's five-seat parity kills the exact ensemble that saved St. Mark in November. "
        "Keep your six hundred fifty thousand, Victor; if the Broadway League wants to challenge Equity US Clean-Glass residuals, put your objections in open union minutes, Diane.\""
    )

    script258 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - AFTERNOON",
        "",
        "2:30 PM EST / 7:30 PM GMT. Crisp winter glare crosses walnut. DIANE KESSLER (56, tailored navy blazer, red-tabbed US labor brief) and VICTOR CHEN (47, crisp charcoal knit, Hudson Stream folder) face Julian, Martha, Greg, Simone, Imogen, and Daniel with Priya live on London speaker.",
        "",
        "DIANE",
        f"""Congratulations on London, Julian, and genuine professional respect to Miss Subramanian on the line. Now hear plain New York law: UK TULRCA and Albany stop dead at the Atlantic. Broadway runs on multi-employer commercial capitalization where investors risk eight million dollars a season. Importing uncapped perpetual streaming pools unilaterally outside Broadway League bargaining invites a League-wide investor freeze! {sc("M", "person_or_agent", "npc_diane_kessler", 25, {"location": "loc_st_mark_mezzanine", "age": 56, "role": "broadway_league_labor_counsel", "emotional": "cool_institutional_precision -> razor_statutory_warning"}, "Diane Kessler formally challenged applying UK TULRCA Clean-Glass residuals on Broadway")}""",
        "",
        "Victor slides a clean ribbon-bound Hudson Stream Global offer dead center across the walnut table.",
        "",
        "VICTOR",
        f"""Which is why Hudson Stream brought grown-up American money instead of lawyers, Martha. Six hundred fifty thousand dollars upfront for North American streaming rights, four camera angles, zero residual accounting drag: five hundred thousand base buyout, PLUS a one-hundred-fifty-thousand-dollar marquee bonus the day St. Mark bills Simone Baptiste solo above the title! {sc("M", "person_or_agent", "npc_victor_chen", 25, {"location": "loc_st_mark_mezzanine", "age": 47, "role": "hudson_stream_evp", "emotional": "urbane_data_driven_poise -> sharp_commercial_gambit"}, "Victor Chen offered $650K flat buyout tied to breaking St. Mark's five-lead equal billing")}""",
        "",
        "Martha's fingers pause visibly two inches from Victor's folder, voice dropping into raw producer hunger.",
        "",
        "MARTHA",
        "Wait one second before anybody throws that folder out the window! Six hundred fifty thousand dollars capitalizes Daniel's third play in cash tomorrow morning without begging a single bridge lender! Maybe we at least counter Victor on the billing line!",
        "",
        "IMOGEN",
        "Bloody hell, Martha! Five hours off the Heathrow plane and you are already pricing whether to shove four of us below the title for a hundred and fifty grand?!",
        "",
        "SIMONE",
        "Touch my name above Imogen, Rafael, Hannah, or Callum and I walk out onto West Forty-Fourth Street before five o'clock, Martha. We buried star cages in Beat Thirty-Nine.",
        "",
        "PRIYA (V.O.)",
        "And notice Victor's cleverest omission, Greg: four moving cameras erase Ewan's brass focus pins AND strip Claire's stage-management residual line to zero!",
        "",
        "JULIAN",
        f"""Credit to you for bringing real Broadway arithmetic instead of London threats, Diane, and nobody at this table thinks British statutes rewrite US labor law by magic. Hear what you actually just offered us, Victor: five hundred thousand flat buyout erasing every actor and stage manager's perpetual residual tail, plus one hundred fifty thousand in bribe money to demote four equal co-leads beneath Simone's name so Hudson Stream can sell a familiar star poster. Martha, breathe past that check for ten seconds: breaking Beat One-Ninety-Six's five-seat parity kills the exact ensemble that saved St. Mark in November. Keep your six hundred fifty thousand, Victor; if the Broadway League wants to challenge Equity US Clean-Glass residuals, put your objections in open union minutes, Diane. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_st_mark_mezzanine", "emotional": "razor_season_5_homecoming_focus -> unbending_broadway_parity_resolve"}, "Julian rejected Hudson Stream's $650K buyout and marquee split flatly on open Equity US record")}""",
        "",
        "DIANE",
        "Noted cleanly for the Broadway League board, Greg. Enjoy defending five equal leads to Helen Brennan at the Tony Eligibility Committee Wednesday morning.",
    ])

    beat258 = {
        "turn_metadata": {
            "beat_id": 258,
            "scene_title": "TULRCA Stops at the Atlantic",
            "location_id": "loc_st_mark_mezzanine",
            "in_world_timestamp": "2028-02-28T19:30:00Z",
            "in_world_day_label": "Monday, Feb 28, 2028 - 02:30 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 30 minutes",
            "calendar_check": "Advances monotonically +4h30m from Beat 257 (2028-02-28T15:00:00Z) to Mon Feb 28, 2028 19:30:00Z (2:30 PM EST / 7:30 PM GMT).",
            "why_cut_here": "Cuts on Diane Kessler's icy parting blade naming Tony Eligibility Chair Helen Brennan for Wednesday morning right after Julian shuts down Victor Chen's $650,000 flat buyout and marquee split.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Diane Kessler and Victor Chen want St. Mark to accept a $650K flat buyout and solo star billing before Clean-Glass residuals spread into Equity US Broadway templates",
                    "what_if_they_fail": "Equity US gains a live Broadway Clean-Glass beachhead on West 44th Street, threatening commercial Broadway streaming margins",
                    "why_now": "Spring 2028 Broadway previews open next week and Tony Eligibility deadlines lock in March",
                },
                "value_charge_flip": "broadway_leverage: london_momentum -> sharp_american_institutional_wall",
                "active_opposition_and_clock": "Broadway League multi-employer warning + Hudson Stream $650K wedge + Wednesday morning Tony Eligibility Chair Helen Brennan",
                "someone_behaves_badly": "Martha Rosen momentarily wavers aloud over Victor Chen's $650,000 check funding The Open House, provoking an immediate, raw flare from Imogen Adeyemi and Simone.",
            },
            "core_problem": "American Broadway capitalization treats perpetual streaming pools and five-lead equal billing as existential threats to commercial investor math.",
            "pressure_and_dilemma": "Refuse $650,000 that would capitalize Daniel's third play outright in order to protect five-lead equality and perpetual US residuals, triggering a League and Tony Eligibility counter-strike.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work-hour negotiation; Simone stands fierce beside Julian and Imogen."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Martha feels intense capitalization temptation yet honors open-ledger ratification."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Directly targeted by Victor Chen's $150K solo-star marquee bonus; Simone and Imogen crush it immediately."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Diane Kessler formally asserts UK TULRCA stops at the Atlantic and flags Tony Eligibility Chair Helen Brennan."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Capitalization of The Open House stays unentangled with flat streaming buyouts."},
            ],
            "who_knows_what": {
                "npc_diane_kessler": {
                    "knows": ["St. Mark rejected $650,000 flat buyout and refused to break five-lead equal billing", "Priya Subramanian is advising Greg Okafor across the Atlantic"],
                    "falsely_believes": ["Tony Eligibility Committee Chair Helen Brennan's billing rules will force Martha or Rafael to blink on five-lead parity Wednesday"],
                    "hides": ["Genuine sharp concern that Alistair Finch's West 45th Street transfer might quietly undercut League unity over cinema rights"],
                    "must_not_know": ["That Alistair Finch already declined Victor Chen's flat buyout privately to protect his European cinema tail"],
                    "nested_tom": ["Diane believes Martha Rosen's brief hesitation over $650K shows real cracks inside St. Mark's commercial nerve"],
                },
                "npc_victor_chen": {
                    "knows": ["Julian and Simone refused to elevate Simone solo above the title for $150,000", "Priya flagged his four-camera plan as breaching Ewan's brass pins"],
                    "falsely_believes": ["St. Mark will soften once spring preview box office meets Finch's West 45th Street competition"],
                    "hides": ["Quiet annoyance that neither Finch nor Julian took his opening flat buyout"],
                    "must_not_know": ["That Julian will invite public open-ledger comparison across Shubert Alley next week"],
                    "nested_tom": ["Victor believes Martha is the one realist at St. Mark who will eventually call him back for a 36-month compromise"],
                },
            },
            "cause_and_effect": "Beat 257 scheduled Diane Kessler and Victor Chen at 2:30 PM -> Because St. Mark rejects $650,000 flat buyout and solo marquee billing in front of Equity US, Diane pivots straight to the Tony Eligibility Committee -> Irreversible consequence: Wednesday's Tony Eligibility hearing becomes the Broadway League's primary wedge against five-lead parity.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_diane_kessler",
                    "obvious_cliche_reaction": "Threatens angrily to blacklist Julian from New York theatre forever.",
                    "original_chosen_reaction": "Compliments Priya Subramanian calmly, states plain US multi-employer capitalization law, and leaves Helen Brennan's Wednesday Tony Eligibility date hanging like cold wire.",
                    "new_light_reframe": "Establishes Diane Kessler as a formidable, grounded Broadway institutional rival rather than a cartoon villain.",
                    "voice_fingerprint_check": "Dry Midtown labor-counsel precision belongs uniquely to Diane Kessler.",
                },
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Instantly joins the chorus lecturing Victor Chen about artistic purity.",
                    "original_chosen_reaction": "Pauses two inches from $650,000 aloud because funding Daniel's third play in cash is a real producer temptation, taking Imogen's immediate blast honestly.",
                    "new_light_reframe": "Prevents polite-ethics theatre and shows the real financial gravity of Season 5's choices.",
                    "voice_fingerprint_check": "Blunt, cash-real Broadway producer candor belongs solely to Martha Rosen.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Instant recognition of Beat 39's billing-split tactic dressed in $650,000 streaming stationery.",
                    "whole_life_pressure": "Wednesday's Tony Eligibility showdown now sits 44 hours away.",
                    "sensory_perceptions": {
                        "sight": "Victor Chen's sleek ribbon-bound offer lying two inches from Martha's motionless fingers.",
                        "hearing": "Imogen's sharp Manchester snap cutting straight across the walnut table.",
                        "touch_and_kinesthetics": "Solid cool oak beneath both flat palms.",
                        "smell": "Black coffee and fresh toner.",
                        "taste": "Dry mineral water.",
                    },
                    "triggered_memories": ["Beat 39 refusing Arthur Lindholm's $1.8M rider demanding Rafael's billing demotion."],
                    "emotions": {"surface_emotion": "cool_unblinking_clarity", "hidden_underlying_emotion": "fierce_admiration_watching_simone_and_imogen_lock_ranks"},
                    "needs": ["Keep five-lead parity and perpetual US residuals unified entering Wednesday's Tony Eligibility meeting"],
                    "intentions": "Prep audited stage-time logs with Greg Okafor and Claire before Helen Brennan arrives Wednesday.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_diane_kessler",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp legal satisfaction clocking Martha's two-second hesitation over $650,000.",
                    "whole_life_pressure": "Late afternoon briefing with Shubert and Nederlander labor reps.",
                    "sensory_perceptions": {
                        "sight": "Martha's hand hovering near Victor's folder before Simone shuts the door cold.",
                        "hearing": "Priya Subramanian's crisp voice carrying across five time zones.",
                        "touch_and_kinesthetics": "Smooth leather folder resting neatly under her wrist.",
                        "smell": "Espresso and old Broadway wood polish.",
                        "taste": "Dry peppermint.",
                    },
                    "triggered_memories": ["Twenty years of Broadway League bargaining tables where idealistic independent runs broke on spring cash flow."],
                    "emotions": {"surface_emotion": "composed_midtown_steel", "hidden_underlying_emotion": "quiet_certainty_that_tony_rules_will_test_this_cast_harder"},
                    "needs": ["Use Tony Eligibility billing precedent Wednesday to split St. Mark's five-lead alignment"],
                    "intentions": "Confirm Helen Brennan's Wednesday 10:30 AM mezzanine slot before leaving West 44th Street.",
                    "internal_monologue": "Julian held his cast cleanly today, yet Martha blinked for two full seconds at six hundred fifty thousand. Let us see what happens when Helen Brennan explains Tony Lead versus Featured math on Wednesday.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Dry Mayfair relish watching the Broadway League try to wrestle Julian across West 44th Street.",
                    "whole_life_pressure": "Checking morning rigging focus at the Cortlandt Theatre on West 45th Street.",
                    "sensory_perceptions": {"sight": "Hargrave's gleaming marquee bulbs glowing down West 45th Street.", "hearing": "Peter Halvorsen calling lighting focus inside the stalls.", "touch_and_kinesthetics": "Cold brass door handle of the Cortlandt lobby.", "smell": "Fresh paint and Manhattan winter air.", "taste": "Single-origin espresso."},
                    "triggered_memories": ["Declining Victor Chen's flat buyout last night strictly because Europe proved Clean-Glass cinema prints hold far higher long-term value."],
                    "emotions": {"surface_emotion": "urbane_amusement", "hidden_underlying_emotion": "sharp_irritation_noticing_nadia_patel_glancing_toward_44th_street"},
                    "needs": ["Keep Hargrave's Broadway previews spotless while watching St. Mark collide with the Broadway League"],
                    "intentions": "Walk Shubert Alley tomorrow morning with Halvorsen and Nadia Patel after rigging check.",
                    "internal_monologue": "Victor offered me the exact same flat buyout last night and I sent him packing because Nordic's European grosses taught me better math. Now let us see how Julian handles Helen Brennan's Tony scissors.",
                    "offscreen_activity": "Checks Cortlandt Theatre's 91% spring advance tally and schedules Tuesday morning rigging walk-through with Halvorsen and Nadia Patel.",
                },
            ],
        },
        "screenplay_beat": {"script": script258},
        "player_handoff": {
            "active_dilemma": "Diane Kessler just aimed Tony Eligibility Chair Helen Brennan straight at St. Mark's five-lead parity for Wednesday morning, while Alistair Finch, Peter Halvorsen, and Nadia Patel are rigging Hargrave one block north on West 45th Street.",
            "prompt": "Advance to Leap Day, Tuesday morning February 29, at 11:00 AM EST walking Shubert Alley between West 44th and West 45th Street with Simone and Daniel.",
        },
    }

    # =========================================================================
    # BEAT 259: Tue Feb 29, 2028 (LEAP DAY!) - 16:00:00Z (+20h30m; 11:00 AM EST / 4:00 PM GMT)
    # Shubert Alley between West 44th Street (St. Mark) and West 45th Street (Cortlandt Theatre).
    # Julian, Simone, and Daniel collide cleanly with Alistair Finch, Peter Halvorsen,
    # and Nadia Patel (26) emerging from Hargrave's morning rigging check.
    # Alistair shrewdly reveals he turned down Victor Chen's flat buyout strictly
    # on superior European Clean-Glass cinema math, yet warns coldly that Helen Brennan's
    # Tony Eligibility rules will slice Julian's five-lead cast open tomorrow!
    # Nadia Patel announces cleanly in broad daylight right in front of Finch that she
    # formally applied to St. Mark's open peer-director pool for Daniel's The Open House!
    # FRICTION (someone_behaves_badly): Finch flashes icy proprietary irritation at Nadia;
    # Julian keeps his hands 100% clean of steering or endorsing Nadia on the pavement!
    # =========================================================================
    p259 = (
        "Twenty hours and thirty minutes later on crisp Leap Day morning, Tuesday February 29, 2028 at eleven o'clock EST "
        "walking down narrow brick Shubert Alley between West Forty-Fourth and West Forty-Fifth Street beside Simone and Daniel, "
        "we come face to face with Alistair Finch, Peter Halvorsen, and twenty-six-year-old Associate Director Nadia Patel stepping cleanly out "
        "from the Cortlandt Theatre stage door after Hargrave's morning rigging check. "
        "Listening with dry recognition as Alistair remains wholly unreformed, noting with Mayfair amusement that he turned down Victor Chen's flat buyout "
        "last night solely because European Clean-Glass cinema prints pay far better long-term while warning coolly that Helen Brennan's Tony Eligibility rules "
        "will slice our five-lead republic down the middle tomorrow morning, I freeze motionless when Nadia Patel steps square onto the brick pavement "
        "in broad daylight and tells Alistair, Peter, and Daniel to their faces that she formally submitted her written application for St. Mark's open "
        "peer-director pool on The Open House, sparking an immediate possessive frost from Finch. "
        "Keeping my pockets empty and honoring my signed Founder Succession covenant to the exact millimeter, I answer all three of them evenly in the cold alley light: "
        "\"Welcome to West Forty-Fifth Street, Alistair and Peter; trust Mayfair to reject a flat streaming buyout strictly because European math proved us right. "
        "Fair warning taken on Helen Brennan tomorrow morning; five equal leads do not need commercial permission to stand on the same line. "
        "And stop glaring at Nadia like she broke a curio cabinet, Alistair; under my signed union succession covenant I do NOT recruit, steer, or endorse "
        "a single candidate for Daniel's third play. Good luck in our ensemble's open pool, Nadia, right beside every independent director who applied; "
        "Naomi Delgado flies in from Chicago Thursday to keep the whole room honest.\""
    )

    script259 = "\n".join([
        "EXT. SHUBERT ALLEY - BETWEEN WEST 44TH & WEST 45TH STREET - MORNING",
        "",
        "11:00 AM EST / 4:00 PM GMT. Bright Leap Day cold hits red Broadway brick between St. Mark and Cortlandt Theatre. Julian, Simone, and Daniel meet Alistair Finch, Peter Halvorsen, and NADIA PATEL (26, dark wool coat, crisp prompt-book) stepping from Hargrave's stage door.",
        "",
        "ALISTAIR",
        f"""Leap Day across the alley, Julian and Simone! Purely so you do not imagine Mayfair plays Victor Chen's errand boy: I declined Hudson Stream's flat buyout over dinner last night strictly because our October twenty-eighth European cinema grosses proved perpetual prints pay twice as much long-term. Do brace yourself for Helen Brennan tomorrow morning, however; Tony Eligibility rules adore tidy lead-versus-featured boxes, and Diane Kessler knows exactly where five equal leads bleed. {sc("M", "person_or_agent", "npc_alistair", 25, {"location": "loc_shubert_alley", "emotional": "shrewd_transatlantic_anticipation -> urbane_manhattan_relish", "knowledge_gained": "Declined Victor Chen's flat buyout privately while watching the Broadway League test St. Mark's 5-lead Tony billing"}, "Alistair met Julian across Shubert Alley wholly unreformed and warned of Wednesday's Tony Eligibility clash")}""",
        "",
        "HALVORSEN",
        "Good morning, Daniel and Simone. Ninety-one percent advance keeps Alistair cheerful, though wait until you hear what Nadia just put on our callboard ten minutes ago.",
        "",
        "Nadia Patel meets Alistair's cool gaze without blinking an inch before turning steady, level eyes onto Daniel.",
        "",
        "NADIA PATEL",
        f"""Zero whispers behind stage doors, Mr. Finch: I logged my written notice with Cortlandt management this morning that my Hargrave Associate contract closes clean on April tenth, and at nine-thirty AM I submitted my formal application to St. Mark's open peer-director pool for The Open House. {sc("M", "person_or_agent", "npc_nadia_patel", 25, {"location": "loc_shubert_alley", "age": 26, "emotional": "effortless_west_end_command -> fearless_independent_ambition", "social_relational": "formally_applied_to_open_house_peer_director_pool_while_honoring_hargrave_notice"}, "Nadia Patel disclosed her application to St. Mark's peer-director pool straight to Alistair Finch in daylight")}""",
        "",
        "Alistair's polished smile vanishes for one icy, proprietary second as he pivots sharp toward Nadia.",
        "",
        "ALISTAIR",
        "Really, Miss Patel? I bring you across the Atlantic on an O-One visa to anchor my West Forty-Fifth Street transfer, and before our first preview lights even focus you are auditioning for the rival director one block south?!",
        "",
        "NADIA PATEL",
        "Check my contract, Mr. Finch: zero exclusivity past April tenth, every Hargrave cue honored to the minute, and I am auditioning for an ensemble, never for Julian.",
        "",
        "JULIAN",
        f"""Welcome to West Forty-Fifth Street, Alistair and Peter; trust Mayfair to reject a flat streaming buyout strictly because European math proved us right. Fair warning taken on Helen Brennan tomorrow morning; five equal leads do not need commercial permission to stand on the same line. And stop glaring at Nadia like she broke a curio cabinet, Alistair; under my signed union succession covenant I do NOT recruit, steer, or endorse a single candidate for Daniel's third play. Good luck in our ensemble's open pool, Nadia, right beside every independent director who applied; Naomi Delgado flies in from Chicago Thursday to keep the whole room honest. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_shubert_alley", "emotional": "unbending_broadway_parity_resolve -> disciplined_hands_off_succession_poise"}, "Julian honored trg_coop_founder_succession_crucible cleanly in Shubert Alley without steering Nadia Patel")}""",
        "",
        "DANIEL",
        "Thursday at eleven, Nadia. Bring a sharp pencil; sixty-five pages of Act One do not flatter anybody.",
        "",
        "SIMONE",
        "And enjoy your first Leap Day on Broadway, Peter. Watch West Forty-Fourth tomorrow.",
    ])

    beat259 = {
        "turn_metadata": {
            "beat_id": 259,
            "scene_title": "Leap Day in Shubert Alley",
            "location_id": "loc_shubert_alley",
            "in_world_timestamp": "2028-02-29T16:00:00Z",
            "in_world_day_label": "Tuesday, Feb 29, 2028 - 11:00 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "20 hours 30 minutes",
            "calendar_check": "Advances monotonically +20h30m from Beat 258 (2028-02-28T19:30:00Z) to Leap Day Tue Feb 29, 2028 16:00:00Z (11:00 AM EST / 4:00 PM GMT).",
            "why_cut_here": "Cuts cleanly after Alistair reveals his commercial alignment against flat buyouts, flags Helen Brennan's Tony scissors, and snaps coldly at Nadia Patel for entering St. Mark's open peer-director pool.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nadia Patel wants clean daylight independence to enter The Open House director pool without breaching Hargrave, while Alistair wants to keep control over his West 45th Street room",
                    "what_if_they_fail": "Finch paints Nadia's candidacy as Julian poaching across the alley, contaminating both succession and Shubert Alley truce",
                    "why_now": "Leap Day morning 23.5 hours before Helen Brennan's Tony Eligibility clash and 48 hours before Naomi Delgado lands from Chicago",
                },
                "value_charge_flip": "shubert_alley_truce: urbane_greeting -> exposed_succession_and_tony_pressure",
                "active_opposition_and_clock": "Alistair Finch's proprietary hold over West 45th Street + Helen Brennan's Wed 10:30 AM Tony Eligibility meeting",
                "someone_behaves_badly": "Alistair Finch drops his urbane Mayfair veneer for one icy, proprietary flash, snapping at Nadia Patel over her O-1 visa and West 45th Street loyalty right on Shubert Alley pavement.",
            },
            "core_problem": "Nadia Patel's legitimate independence collides simultaneously with Alistair Finch's territorial pride and Julian's strict oath not to steer his own successor.",
            "pressure_and_dilemma": "Defend Nadia's right to compete fairly without crossing into recruiting or favoring her over independent candidates outside Julian's lineage.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Simone walks beside Julian across Shubert Alley; Grove Street homecoming waits tonight."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Open-ledger transparency keeps Shubert Alley free of backroom poaching."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Alistair warns Diane Kessler is aiming Helen Brennan's Tony Eligibility boxes directly at five-lead parity tomorrow."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Alistair shrewdly rejected Victor Chen's flat buyout solely on superior European Clean-Glass cinema math, complicating League unity."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Nadia Patel formally enters the open peer-director pool; Julian strictly refuses to recruit, steer, or endorse her."},
            ],
            "who_knows_what": {
                "npc_alistair": {
                    "knows": ["Nadia Patel logged clean April 10 notice and formally applied for The Open House peer-director pool", "Naomi Delgado is flying in from Chicago Thursday", "Julian refused Victor Chen's $650K buyout"],
                    "falsely_believes": ["Julian quietly nudged Nadia to apply to keep his own directing lineage inside St. Mark"],
                    "hides": ["Genuine sting realizing his sharpest young associate is outgrowing West 45th Street"],
                    "must_not_know": ["That independent Brooklyn director Devon Brooks is also entering St. Mark's shortlist to challenge Julian's entire aesthetic"],
                    "nested_tom": ["Alistair believes Helen Brennan's Tony rules will break St. Mark's five-lead equality by Friday"],
                },
                "npc_nadia_patel": {
                    "knows": ["Her Hargrave contract ends clean April 10 with zero exclusivity beyond it", "Julian refused to endorse her publicly, confirming the pool is genuinely open", "Naomi Delgado arrives Thursday from Chicago"],
                    "falsely_believes": ["She is competing primarily against older regional establishment directors rather than a fierce Brooklyn indie peer"],
                    "hides": ["Quiet adrenaline knowing she stood dead level against Alistair Finch on Broadway brick"],
                    "must_not_know": ["That Obie-winner Devon Brooks is about to sharpen the shortlist into a two-director crucible"],
                    "nested_tom": ["Nadia believes Peter Halvorsen privately cheers her stepping up to her own mainstage play"],
                },
            },
            "cause_and_effect": "Beat 258 revealed Diane Kessler's Wednesday Tony Eligibility threat -> Because Nadia Patel openly declares her application for The Open House right beside Finch in Shubert Alley, both Season 5 crucibles collide physically across one city block -> Irreversible consequence: Nadia enters the open shortlist transparently while Julian keeps strict hands-off integrity ahead of Wednesday's Tony reckoning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Smoothly blesses Nadia Patel and wishes St. Mark good fortune.",
                    "original_chosen_reaction": "Stays shrewdly unreformed - rejecting flat buyouts strictly for his own profit while snapping coldly at Nadia over her O-1 visa when she asserts independence.",
                    "new_light_reframe": "Preserves Alistair Finch's sharp, non-cartoonish complexity: brilliant pragmatist, never suddenly reformed.",
                    "voice_fingerprint_check": "Velvet Mayfair wit cutting instantly into patrician ownership belongs solely to Alistair Finch.",
                },
                {
                    "character_id": "npc_nadia_patel",
                    "obvious_cliche_reaction": "Whispers her application privately to Julian after Finch walks away.",
                    "original_chosen_reaction": "Declares her clean April 10 notice and open-pool application straight to Finch's face on Shubert Alley brick and makes clear she is auditioning for the ensemble, not Julian.",
                    "new_light_reframe": "Proves Nadia Patel is a sovereign Season 5 peer, never a compliant protégé.",
                    "voice_fingerprint_check": "Crisp, fearless, zero-deference professionalism belongs uniquely to Nadia Patel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet pride watching Nadia Patel refuse to blink at Finch, tightly checked so zero favoritism leaks into the open pool.",
                    "whole_life_pressure": "First quiet Leap Night back in Simone's Grove Street walk-up tonight before Helen Brennan arrives tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Red brick alley walls framing both St. Mark and Cortlandt Theatre marquees.",
                        "hearing": "Alistair's sudden crisp edge cracking over O-1 visa sponsorship.",
                        "touch_and_kinesthetics": "Chilled February air biting across bare knuckles in coat pockets.",
                        "smell": "Roasting chestnuts from Eighth Avenue and cold mortar.",
                        "taste": "Cold morning air.",
                    },
                    "triggered_memories": ["Beat 179 when Nadia Patel stood in Row Five at Royal Court asking why young directors should ever surrender control."],
                    "emotions": {"surface_emotion": "dry_unruffled_boundary", "hidden_underlying_emotion": "quiet_awe_watching_her_outgrow_both_mentors"},
                    "needs": ["Protect absolute neutrality in the succession pool and prepare for Helen Brennan tomorrow morning"],
                    "intentions": "Return home to Grove Street tonight with Simone and drop every Broadway ledger at the door.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nadia_patel",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce determination never to be labeled either Alistair's property or Julian's carbon copy.",
                    "whole_life_pressure": "Act Three lighting focus at Cortlandt starts in twenty minutes.",
                    "sensory_perceptions": {
                        "sight": "Daniel's curious gaze sizing her up across the brick alley.",
                        "hearing": "Julian stating flatly he does not endorse a single candidate.",
                        "touch_and_kinesthetics": "Heavy prompt-book pressed steady against her wool coat.",
                        "smell": "Cold asphalt and street steam.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Beat 215 leading Covent Garden's 13-to-1 Equity ballot after turning down Finch's triple-salary bribe."],
                    "emotions": {"surface_emotion": "razor_poised_independence", "hidden_underlying_emotion": "bright_exhilaration_stepping_into_her_own_name"},
                    "needs": ["Deliver spotless Associate work for Halvorsen while competing fairly for The Open House"],
                    "intentions": "Finish rigging check at Cortlandt and prepare thoroughly for Friday's interview.",
                    "internal_monologue": "Alistair hates losing leverage almost as much as he loves winning a gross sheet. Good. Let both streets know I answer to my own work.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helen_brennan",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, lifelong stewardship of Tony Award administration rules clashing against genuine curiosity about St. Mark's five-lead repertory.",
                    "whole_life_pressure": "Thirty-six Broadway spring openings crowding her March eligibility calendar.",
                    "sensory_perceptions": {"sight": "St. Mark's proposed five-lead above-the-title Playbill proof spread across her mahogany desk.", "hearing": "Quiet Midtown clock ticking on West 47th Street.", "touch_and_kinesthetics": "Silver fountain pen tapping the eligibility rulebook.", "smell": "Old archive ink and lemon tea.", "taste": "Warm lemon tea."},
                    "triggered_memories": ["Past ensemble plays where refusing a Lead/Featured split knocked every performer off the final Tony ballot."],
                    "emotions": {"surface_emotion": "austere_procedural_rigor", "hidden_underlying_emotion": "honest_skepticism_about_whether_five_equals_works_on_a_ballot"},
                    "needs": ["Give St. Mark clear statutory notice Wednesday morning before March 24 eligibility cutoffs lock"],
                    "intentions": "Walk into St. Mark's mezzanine at 10:30 AM tomorrow beside Diane Kessler with exact stage-time precedents.",
                    "internal_monologue": "Five equal leads above the title sounds noble in a manifesto, yet Tony voters split votes mercilessly. Tomorrow I lay the exact precedent on their walnut table.",
                    "offscreen_activity": "Compiles twenty years of Tony Administration Committee billing rulings ahead of her Wednesday 10:30 AM meeting at St. Mark.",
                },
            ],
        },
        "screenplay_beat": {"script": script259},
        "player_handoff": {
            "active_dilemma": "Helen Brennan arrives tomorrow morning at 10:30 AM to challenge five-lead Tony billing, while tonight marks Julian and Simone's first Leap Night back home on Grove Street since London.",
            "prompt": "Step forward to Leap Night at 10:15 PM EST inside Simone's fourth-floor Grove Street walk-up, turning Beat 64's ordinary brass key in the deadbolt under trg_offstage_parity_vow.",
        },
    }

    # =========================================================================
    # BEAT 260: Wed Mar 1, 2028 - 03:15:00Z (+11h15m; Tue Feb 29, 2028 10:15 PM EST)
    # Simone's West Village Walk-Up, Grove Street.
    # EARNED CONSENTING ADULT INTIMACY #1 (50% non-graphic soft-erotic / 50% FADE TO BLACK)
    # under trg_offstage_parity_vow!
    # Beat 64's ordinary brass key turns in the Grove Street deadbolt for the first
    # time since London. Both phones powered dark beside the stoneware dish.
    # Julian admits the rawest psychological sting of Season 5: reading Daniel's 65
    # pages of The Open House earlier made every directing instinct ache to block
    # Act One, testing whether he truly meant Beat 253's Southwark vow.
    # =========================================================================
    p260 = (
        "Eleven hours and fifteen minutes later on Leap Night, Tuesday February 29, at ten-fifteen PM EST inside Simone's fourth-floor Grove Street walk-up "
        "for our first quiet night back in Manhattan after London, I turn Beat Sixty-Four's ordinary brass spare key cleanly in the deadbolt, "
        "set it into the hallway stoneware dish beside both our powered-off phones, and leave every Tony rulebook and Broadway League brief outside on the landing. "
        "Crossing warm floorboards toward the shuttered West Village window where Simone waits in a deep midnight-blue silk slip dress with her dark hair "
        "unpinned across one shoulder, I strip away every scrap of stoic director composure under our Offstage Parity Rule before stepping into her reach: "
        "\"Beat Sixty-Four's brass key back in your stoneware dish, both phones completely dark, and zero Helen Brennan or Shubert Alley crossing this threshold tonight. "
        "Take the rawest truth I carried up those four flights before I touch you, Simone: sitting at the back table after lunch reading Daniel's sixty-five fresh pages "
        "of The Open House made every old nerve in my hands ache to walk onto white spike tape and block Act One myself. "
        "Friday I sit silent in Row Four watching strangers audition for my own chair, and pretending that does not cut deep would be a lie. "
        "Leave West Forty-Fourth Street in the cold and come close to me.\""
    )

    script260 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - NIGHT",
        "",
        "10:15 PM EST / 3:15 AM GMT (Wed Mar 1). Winter moonlight touches West Village brick outside tall glass. One warm amber lamp glows beside Beat 64's brass key in the stoneware dish and two dark phones. Simone turns from the sill in a deep midnight-blue silk slip dress.",
        "",
        "JULIAN",
        f"""Beat Sixty-Four's brass key back in your stoneware dish, both phones completely dark, and zero Helen Brennan or Shubert Alley crossing this threshold tonight. Take the rawest truth I carried up those four flights before I touch you, Simone: sitting at the back table after lunch reading Daniel's sixty-five fresh pages of The Open House made every old nerve in my hands ache to walk onto white spike tape and block Act One myself. Friday I sit silent in Row Four watching strangers audition for my own chair, and pretending that does not cut deep would be a lie. Leave West Forty-Fourth Street in the cold and come close to me. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_simone_apartment", "emotional": "disciplined_hands_off_succession_poise -> unarmored_grove_street_honesty"}, "Julian honored trg_offstage_parity_vow on Grove Street admitting his real ache over stepping out of the director's chair")}""",
        "",
        "Simone smiles slow and luminous, crossing worn oak boards straight into his warmth as both palms lift gently along his chilled jawline.",
        "",
        "SIMONE",
        f"""Sixteen months since I put that ordinary brass key in your palm on white spike tape, Julian, and look at the man standing in my doorway tonight. Of course your hands ached reading Daniel's sixty-five pages; you are a director down to the bone, not a statue! If giving up that chair did not cost you real blood, your promise in Southwark would have been cheap talk. Right now, though, nobody on West Forty-Fourth Street owns a single breath of our Leap Night home. Kiss me slow. {sc("M", "person_or_agent", "npc_simone", 25, {"location": "loc_simone_apartment", "emotional": "serene_unarmored_belonging -> luminous_grove_street_intimacy"}, "Simone met Julian's unarmored succession candor with deep consensual adult warmth on Grove Street")}""",
        "",
        "Her lips part warm beneath his deep, unhurried kiss as Julian's palms glide gently down smooth midnight silk along her waist and lower back, drawing her flush against his chest.",
        "",
        "SIMONE",
        "Stay slow right here, Julian. Let me feel your mouth warm along my throat and your hands steady against me while Grove Street sleeps outside. Zero hurry tonight.",
        "",
        "His lips trace softly from the corner of her mouth along her heated jaw to the quiet pulse below her ear and across her smooth collarbone. Her fingertips slip open the buttons of his dark linen shirt, gliding warm over his chest as unhurried breath mingles close in the amber hush.",
        "",
        "SIMONE",
        "Right there. Keep your mouth warm along my neck and stay right inside this quiet with me until morning wakes up. Come inside with me now.",
        "",
        "Warm palms ease the slender midnight silk strap softly off her shoulder, skin meeting heated skin without rush as she kisses him deep once more beside the bedroom arch and clicks the amber lamp dark.",
        "",
        "FADE TO BLACK.",
    ])

    beat260 = {
        "turn_metadata": {
            "beat_id": 260,
            "scene_title": "Beat Sixty-Four Key in the Deadbolt",
            "location_id": "loc_simone_apartment",
            "in_world_timestamp": "2028-03-01T03:15:00Z",
            "in_world_day_label": "Tuesday, Feb 29, 2028 - 10:15 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 15 minutes",
            "calendar_check": "Advances monotonically +11h15m from Beat 259 (2028-02-29T16:00:00Z) to 2028-03-01T03:15:00Z (Leap Night Tue Feb 29, 2028 10:15 PM EST / Wed Mar 1 03:15 AM GMT).",
            "why_cut_here": "Executes crisp HBO fade-to-black after earned unarmored Grove Street intimacy honoring Beat 64's key and naming Julian's deepest Season 5 succession ache ahead of Wednesday's Tony reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Simone want one wholly unarmored homecoming night on Grove Street honoring Beat 64's key without hiding how hard stepping out of the director's chair hurts",
                    "what_if_they_fail": "Julian retreats behind stoic founder armor right before Row Four's hardest psychological tests begin",
                    "why_now": "First Leap Night back home in Manhattan, twelve hours before Helen Brennan's Tony Eligibility showdown",
                },
                "value_charge_flip": "founder_ache: solitary_hidden_sting -> shared_unarmored_intimacy",
                "active_opposition_and_clock": "Helen Brennan's 10:30 AM Wednesday Tony Eligibility meeting + Friday's open peer-director interviews",
                "someone_behaves_badly": None,
            },
            "core_problem": "Surrendering directorial control on Daniel's culminating play hurts Julian deeply, testing whether he hides that wound behind calm competence or meets Simone honestly.",
            "pressure_and_dilemma": "Name the real ache of watching strangers audition for his own chair without letting work poison their homecoming night.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "firing", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Fires cleanly on Grove Street: zero cues, zero armor, full adult emotional and physical parity."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Locked strictly outside the Grove Street deadbolt until morning."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Off-hours sanctuary before Wednesday morning's Tony Eligibility hearing."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Both phones powered dark until Wednesday dawn."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Julian names the honest inner cost of stepping back from The Open House cleanly to Simone."},
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": ["Reading Daniel's 65 yellow pages made Julian's hands genuinely ache to direct Act One", "Helen Brennan arrives tomorrow at 10:30 AM", "Both phones are dark beside Beat 64's brass key"],
                    "falsely_believes": ["Julian will automatically feel relieved once a peer director steps onto the wood Friday"],
                    "hides": ["Quiet protective tenderness knowing Friday's interviews are going to test Julian's pride harder than London did"],
                    "must_not_know": ["That Devon Brooks will bluntly attack Julian's entire pause aesthetic to his face on Friday"],
                    "nested_tom": ["Simone believes Julian admitting that ache tonight keeps their Grove Street home unbreakable"],
                },
            },
            "cause_and_effect": "Beat 259 saw Nadia Patel enter the open pool and Finch warn of Helen Brennan -> Because Julian returns home to Grove Street and drops all stoic armor under Beat 64's key, he faces Wednesday's Tony Eligibility ambush grounded in full adult parity -> Irreversible consequence: Julian and Simone enter Season 5's Broadway storm wholly united.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Reassures Julian politely that he should direct Act One after all.",
                    "original_chosen_reaction": "Affirms his ache as proof his Southwark vow is real blood rather than cheap talk, then pulls him out of West 44th Street into unhurried closeness.",
                    "new_light_reframe": "Balances fierce artistic integrity with earned adult sensuality and crisp HBO fade-to-black.",
                    "voice_fingerprint_check": "Warm, direct, unsentimental West Village candor belongs solely to Simone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical exhale returning to Grove Street floorboards beneath Beat 64's key after months overseas.",
                    "whole_life_pressure": "Helen Brennan and Diane Kessler sit down at St. Mark at 10:30 AM tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Beat 64's brass key resting inside the stoneware dish under one warm amber lamp.",
                        "hearing": "Quiet February wind down Grove Street and Simone's unhurried breath.",
                        "touch_and_kinesthetics": "Smooth midnight silk warming beneath steady palms.",
                        "smell": "Warm linen, cedar, and faint winter air.",
                        "taste": "Clean warmth along her lips.",
                    },
                    "triggered_memories": ["Beat 64 when Simone first placed this exact brass key into his open palm on St. Mark's stage."],
                    "emotions": {"surface_emotion": "unarmored_grove_street_honesty", "hidden_underlying_emotion": "deep_settled_belonging"},
                    "needs": ["Rest wholly unarmored beside Simone before Wednesday's Tony hearing"],
                    "intentions": "Switch off the world cleanly for Leap Night.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, radiant peace having Julian back inside her Grove Street deadbolt without an ocean between them.",
                    "whole_life_pressure": "10:30 AM Tony Eligibility meeting tomorrow morning with all five leads.",
                    "sensory_perceptions": {
                        "sight": "Julian's dark eyes wholly clear in low amber lamplight.",
                        "hearing": "Radiator pipe ticking softly against brick.",
                        "touch_and_kinesthetics": "Warm lips tracing smoothly down her jawline and collarbone.",
                        "smell": "Clean cotton and winter night air.",
                        "taste": "Warm breath against her mouth.",
                    },
                    "triggered_memories": ["Beat 253 in Southwark when he first named building a room that never trembles when he walks out."],
                    "emotions": {"surface_emotion": "luminous_grove_street_intimacy", "hidden_underlying_emotion": "fierce_quiet_pride_in_his_honesty"},
                    "needs": ["Hold Julian close through their first Leap Night home in Manhattan"],
                    "intentions": "Draw him into the quiet bedroom and click the amber lamp dark.",
                    "internal_monologue": "He actually said out loud that his hands ached reading Daniel's pages, instead of playing saint. That is the man I gave my key to.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Restless midnight pride weighing Helen Brennan's looming Tony Lead versus Featured question.",
                    "whole_life_pressure": "His mother from Newark already asked whether Broadway five-lead billing still qualifies him for Lead Actor.",
                    "sensory_perceptions": {"sight": "Glowing Playbill proof open on his Washington Heights kitchen table.", "hearing": "A-train rumble beneath Broadway.", "touch_and_kinesthetics": "Ice pack resting lightly across his cleared right knee.", "smell": "Cold peppermint balm.", "taste": "Tap water."},
                    "triggered_memories": ["Beat 163 turning down Finch's triple-scale West End offer to keep equal billing on St. Mark."],
                    "emotions": {"surface_emotion": "restless_ambition", "hidden_underlying_emotion": "honest_fear_of_losing_a_career_defining_tony_lead_slot_to_vote_splitting"},
                    "needs": ["Hear Helen Brennan's exact Tony Administration numbers tomorrow morning before voting"],
                    "intentions": "Speak honestly at 10:30 AM instead of pretending Tony Lead eligibility does not matter to him.",
                    "internal_monologue": "I gave up triple scale in London for equal billing, and I mean every word of it. Still, if five leads split our own Tony ballots and none of us make the sheet, nobody gets to pretend that does not sting.",
                    "offscreen_activity": "Reads past Tony Administration Committee rulings online in his Washington Heights kitchen ahead of Wednesday 10:30 AM.",
                },
            ],
        },
        "screenplay_beat": {"script": script260},
        "player_handoff": {
            "active_dilemma": "At 10:30 AM Wednesday morning, Tony Eligibility Committee Chair Helen Brennan and Broadway League counsel Diane Kessler confront all five leads over equal above-the-title billing.",
            "prompt": "Cut past the fade-to-black to Wednesday morning, March 1, 2028 at 10:30 AM EST in St. Mark's mezzanine lounge as Helen Brennan lays down the Tony Eligibility Committee's 2-Lead / 3-Featured split warning.",
        },
    }

    return [(p257, beat257), (p258, beat258), (p259, beat259), (p260, beat260)]


def build_chunk_19_part_b() -> list[tuple[str, dict[str, Any]]]:
    """Beats 261-264: Two Above, Three Below; Chicago Lands on Forty-Fourth; The Open House: Candidate One; The Open House: Candidate Two."""

    # =========================================================================
    # BEAT 261: Wed Mar 1, 2028 - 15:30:00Z (+12h15m; 10:30 AM EST / 3:30 PM GMT)
    # St. Mark Mezzanine Lounge.
    # FADE IN. Tony Eligibility Chair Helen Brennan (62) + Diane Kessler face
    # Julian, Martha, Greg, Daniel, Claire, and all five equal leads.
    # Helen warns that five equal co-leads above the title risks catastrophic
    # Tony vote-splitting or an adverse March 24 committee ruling costing ~$1.2M
    # in spring advance, advising 2 Lead (Simone, Rafael) + 3 Featured (Imogen,
    # Hannah, Callum).
    # FRICTION (someone_behaves_badly): Rafael admits rawly he wants an honest
    # Lead Actor Tony shot without splitting votes, sparking instant steel from
    # Callum and Hannah!
    # Julian refuses to demote a single peer or guilt-trip Rafael, planting
    # NEW TRIGGER #1: trg_broadway_five_lead_tony_eligibility_gate!
    # =========================================================================
    p261 = (
        "Cutting twelve hours and fifteen minutes past the fade-to-black into crisp Wednesday morning, March 1, at ten-thirty AM EST "
        "around St. Mark's walnut mezzanine table, I sit beside Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, "
        "Martha Rosen, and Equity US deputy Greg Okafor opposite Broadway League counsel Diane Kessler and sixty-two-year-old Tony Eligibility Committee Chair Helen Brennan. "
        "Listening carefully as Helen warns with austere procedural candor that billing five equal co-leads above the title threatens severe Tony vote-splitting "
        "or an adverse March twenty-fourth Administration ruling costing St. Mark roughly one-point-two million in spring advance unless we split two Leading "
        "slots for Simone and Rafael above three Featured slots for Imogen, Hannah, and Callum, I feel real fault lines crack open when Rafael admits rawly "
        "he wants a fair Lead Tony shot without splitting ballots and Callum snaps straight back across the wood. "
        "Refusing either to shame Rafael's ambition or to demote a single equal lead, I lay Claire's audited stage-time parity sheets beside Helen's rulebook "
        "and plant our binding Broadway Five-Lead Equal Billing and Clean-Glass Ratification Gate straight into Equity US record: "
        "\"Nobody shames Rafael for wanting a fair shot at a Lead ballot, Callum; after two winters holding this porch together, honesty beats polite silence. "
        "Now read Claire's audited stage-time parity ledger straight across both plays, Helen: all five actors carry within four minutes of identical live stage weight, "
        "zero supporting hierarchy, zero star billing. Stamp our Broadway Five-Lead Equal Billing and Clean-Glass Ratification Gate into Equity US minutes right now, Greg: "
        "for the next twenty-one days through March twenty-second ahead of your March twenty-fourth ruling, St. Mark defends all five equal leads above the title "
        "AND perpetual Clean-Glass residuals with zero flat buyouts and zero billing demotions, staking Clause Four's ninety-percent floor right across the alley from Finch. "
        "If Tony voters split our ballots, we take that cost together with our spines intact.\""
    )

    script261 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - MORNING",
        "",
        "FADE IN.",
        "",
        "10:30 AM EST / 3:30 PM GMT. Sharp winter sun crosses the walnut table. HELEN BRENNAN (62, silver bun, Tony Administration rulebook) sits beside Diane Kessler opposite Julian, Martha, Greg, Daniel, Claire, and all five equal leads.",
        "",
        "HELEN",
        f"""Let us skip rhetoric and read Tony Administration precedent, Martha and Julian. Placing five actors in equal above-the-title parity violates sixty years of standard billing categorization. Unless you designate Simone Baptiste and Rafael Vega Leading and place Imogen, Hannah, and Callum Featured before March twenty-fourth, our committee may issue an involuntary split ruling OR watch Tony voters fracture your ballots across five names, costing St. Mark roughly one-point-two million in spring bounce! {sc("M", "person_or_agent", "npc_helen_brennan", 25, {"location": "loc_st_mark_mezzanine", "age": 62, "role": "tony_eligibility_chair", "emotional": "austere_procedural_rigor -> stark_march_24_ultimatum"}, "Helen Brennan warned St. Mark that five-lead parity risks involuntary Tony reclassification by March 24")}""",
        "",
        "Rafael leans forward slowly over his folded wrists, jaw set with blunt, uncomfortable candor.",
        "",
        "RAFAEL",
        "Wait one second before everybody cheers solidarity. I turned down Alistair Finch's triple scale in London for equal billing, and I do not regret a cent. Still, Helen is not making up vote-splitting: if five names cancel each other out on a Lead ballot, my one real shot at a Broadway Lead nomination disappears! Can we at least ask whether Featured hurts anybody?",
        "",
        "CALLUM",
        "Featured does not hurt anybody when YOUR name stays up top, Rafael! Ask Imogen how 'Featured' sounds after she carried Manchester and South Bank equal beside you!",
        "",
        "HANNAH",
        "And notice Diane Kessler sitting beside Helen smiling like a cat! Two above and three below is literally Victor Chen's star-hierarchy wedge dressed in Tony stationery!",
        "",
        "SIMONE",
        "My name does not sit one millimeter above Imogen, Hannah, or Callum, Rafael, not even to chase a gold medallion. Read Claire's stopwatch sheets, Helen.",
        "",
        "JULIAN",
        f"""Nobody shames Rafael for wanting a fair shot at a Lead ballot, Callum; after two winters holding this porch together, honesty beats polite silence. Now read Claire's audited stage-time parity ledger straight across both plays, Helen: all five actors carry within four minutes of identical live stage weight, zero supporting hierarchy, zero star billing. Stamp our Broadway Five-Lead Equal Billing and Clean-Glass Ratification Gate into Equity US minutes right now, Greg: for the next twenty-one days through March twenty-second ahead of your March twenty-fourth ruling, St. Mark defends all five equal leads above the title AND perpetual Clean-Glass residuals with zero flat buyouts and zero billing demotions, staking Clause Four's ninety-percent floor right across the alley from Finch. If Tony voters split our ballots, we take that cost together with our spines intact. {sc("N", "rule_or_effect", "trg_broadway_five_lead_tony_eligibility_gate", 75, {"name": "The Broadway Five-Lead Equal Billing & Clean-Glass Ratification Gate", "activation_status": "active", "condition": "Locks a 21-day public Broadway preview and audit gate (Mar 1 - Mar 22) defending five equal above-the-title leads via audited stage-time parity logs before Helen Brennan's Mar 24 Tony Eligibility ruling while holding Equity US Clean-Glass perpetual residuals and Clause Four's 90.0% floor opposite Finch's West 45th Street transfer.", "exceptions": ["Unanimous five-lead written waiver logged before Equity US", "Certified force majeure Broadway house closure"], "hard_invariants": ["Forbids demoting any co-lead to Featured or signing a flat streaming buyout to secure commercial capitalization or Tony slots"], "intensity_driver": "helen_brennan_mar_24_tony_split_warning_and_league_pressure", "cooldown_or_timer_hours": 504.0}, "Julian and Greg planted the 21-day Broadway Five-Lead Equal Billing & Clean-Glass Ratification Gate before Helen Brennan and Diane Kessler", trigger_id="trg_broadway_five_lead_tony_eligibility_gate", targets=["pc_julian", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "npc_helen_brennan", "npc_diane_kessler"])}""",
        "",
        "Rafael exhales slowly, meeting Callum's glare with quiet, unvarnished grit.",
        "",
        "RAFAEL",
        "Fair hit, Callum; I needed to say it out loud instead of letting it rot. Five equal names above the title, Helen. Put my ink right beside Simone's.",
        "",
        "HELEN",
        "Audited stage-time logs accepted for committee review, Greg. Expect a formal joint eligibility hearing before March twenty-fourth.",
    ])

    beat261 = {
        "turn_metadata": {
            "beat_id": 261,
            "scene_title": "Two Above, Three Below",
            "location_id": "loc_st_mark_mezzanine",
            "in_world_timestamp": "2028-03-01T15:30:00Z",
            "in_world_day_label": "Wednesday, Mar 1, 2028 - 10:30 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 15 minutes",
            "calendar_check": "Advances monotonically +12h15m from Beat 260 (2028-03-01T03:15:00Z) past fade-to-black to Wed Mar 1, 2028 15:30:00Z (10:30 AM EST / 3:30 PM GMT).",
            "why_cut_here": "Cuts cleanly after Rafael works through real ambition friction without shaming, five-lead parity holds, and Julian plants trg_broadway_five_lead_tony_eligibility_gate ahead of Helen Brennan's March 24 ruling.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helen Brennan and Diane Kessler press St. Mark to split into 2 Leading + 3 Featured slots to fit Tony Administration precedent and commercial advance math",
                    "what_if_they_fail": "St. Mark forces an unprecedented five-lead Tony Eligibility hearing challenging Broadway League star-hierarchy orthodoxy",
                    "why_now": "March 24 Tony Eligibility cutoff sits 23 days away with Spring previews loading in",
                },
                "value_charge_flip": "ensemble_unity: stressed_by_real_ambition -> forged_into_21_day_gate",
                "active_opposition_and_clock": "Helen Brennan's Mar 24 Tony Eligibility ruling + Diane Kessler's Broadway League pressure + 21-day gate clock",
                "someone_behaves_badly": "Rafael rawly voices his personal hunger for a Lead Actor Tony nomination without vote-splitting, sparking a sharp, biting rebuke from Callum Reid across the walnut table.",
            },
            "core_problem": "Genuine individual career ambition collides with collective five-lead parity under real Broadway Tony Administration rules.",
            "pressure_and_dilemma": "Hold five equal names above the title at the real risk of losing $1.2M in Tony-bounce advance or vote-splitting, versus demoting three peers into Featured slots.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work-hour mezzanine meeting; Simone backs five-lead parity fiercely beside Julian."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Staking Clause Four's 90.0% floor squarely against West 45th Street without commercial star billing."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Tested severely by Rafael's raw Tony ambition; holds unanimous after honest daylight friction."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Spawns operational 21-day gate trg_broadway_five_lead_tony_eligibility_gate defending both billing parity and perpetual US residuals."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Naomi Delgado lands tomorrow from Chicago to open the peer-director interview sequence."},
                {"trigger_id": "trg_broadway_five_lead_tony_eligibility_gate", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "npc_helen_brennan", "npc_diane_kessler"], "interaction_or_collision": "Planted live in Equity US minutes locking 21-day stage-time audit defense ahead of March 24."},
            ],
            "who_knows_what": {
                "npc_helen_brennan": {
                    "knows": ["All five leads signed behind equal above-the-title parity despite Rafael's honest hesitation", "Claire submitted audited stage-time sheets showing all five roles within 4 minutes of equal stage weight"],
                    "falsely_believes": ["St. Mark's preview grosses will drop enough to force Martha to petition for a 2/3 split before March 24"],
                    "hides": ["Grudging procedural respect for Claire's forensic stopwatch evidence"],
                    "must_not_know": ["That Diane Kessler is already drafting a Broadway League commercial lockout pledge targeting St. Mark's Tony voter screenings"],
                    "nested_tom": ["Helen believes Julian's refusal to shame Rafael kept the room from splitting right in front of Diane Kessler"],
                },
                "npc_rafael": {
                    "knows": ["Five equal leads stay locked above the title through the 21-day gate", "Callum called out his self-interest bluntly without destroying their peer bond"],
                    "falsely_believes": ["Voting five equal leads ends his personal friction for the rest of March"],
                    "hides": ["Quiet relief that Julian let him voice his ambition aloud without treating him like a traitor"],
                    "must_not_know": ["That Devon Brooks's Friday interview is going to electrify him and put him on the opposite side of a 3-3 succession vote from Callum"],
                    "nested_tom": ["Rafael believes Callum respected him more after he signed equal parity in ink"],
                },
            },
            "cause_and_effect": "Beat 258 saw Diane Kessler aim Helen Brennan at St. Mark -> Because Helen threatens a March 24 split ruling and Rafael voices real Tony ambition before closing ranks, Julian plants trg_broadway_five_lead_tony_eligibility_gate backed by Claire's stage-time audits -> Irreversible consequence: St. Mark enters a live 21-day Broadway billing and Clean-Glass countdown.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Instantly declares he does not care about Tony awards at all.",
                    "original_chosen_reaction": "Admits rawly to the room that vote-splitting genuinely threatens his one career shot at a Lead Tony ballot, takes Callum's sharp blast, and then chooses equal parity with open eyes.",
                    "new_light_reframe": "Makes five-lead solidarity genuinely earned and human rather than saintly slogans.",
                    "voice_fingerprint_check": "Blunt, ambitious Washington Heights grit paired with fierce eventual loyalty belongs solely to Rafael.",
                },
                {
                    "character_id": "npc_helen_brennan",
                    "obvious_cliche_reaction": "Sneers corruptly at independent theatre.",
                    "original_chosen_reaction": "Cites sixty years of real Tony Administration precedent calmly and accepts Claire's audited stopwatch sheets strictly on procedural merit.",
                    "new_light_reframe": "Keeps institutional opposition sharp, credible, and grounded in real Broadway rules.",
                    "voice_fingerprint_check": "Crisp, procedural Midtown committee authority belongs uniquely to Helen Brennan.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Instant protective steadiness refusing to let guilt become a covert control lever over Rafael.",
                    "whole_life_pressure": "Naomi Delgado lands from Chicago tomorrow morning for 48 hours.",
                    "sensory_perceptions": {
                        "sight": "Claire's neat stage-time parity charts spread beside Helen Brennan's silver-tabbed Tony rulebook.",
                        "hearing": "Callum's crisp Glaswegian bite colliding with Rafael's candid ambition.",
                        "touch_and_kinesthetics": "Warm pen barrel resting steady beside Greg's yellow clipboard.",
                        "smell": "Fresh paper and black coffee.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Beat 161 telling Rafael with zero cages that this Co-Op never locks grown artists inside a room."],
                    "emotions": {"surface_emotion": "composed_unflinching_fairness", "hidden_underlying_emotion": "deep_pride_watching_rafael_choose_parity_freely"},
                    "needs": ["Lock the 21-day Broadway billing gate cleanly and welcome Naomi Delgado tomorrow"],
                    "intentions": "Deliver Claire's audited logs to Helen Brennan and prepare St. Mark's stage for tomorrow's shortlist meeting.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp flash of bruised ambition cooling quickly once Julian refuses to lecture him.",
                    "whole_life_pressure": "His Newark family already booked opening-week tickets expecting to see him billed Lead.",
                    "sensory_perceptions": {
                        "sight": "Imogen's quiet, unblinking gaze across the walnut table.",
                        "hearing": "Callum calling him out straight without dressing it up.",
                        "touch_and_kinesthetics": "Dry ink nib scratching solidly across Greg's ledger.",
                        "smell": "Old Broadway oak and steam heat.",
                        "taste": "Dry mouth from speaking blunt truth.",
                    },
                    "triggered_memories": ["Beat 223 when Imogen checked his pride over his taped knee and saved Opening Night."],
                    "emotions": {"surface_emotion": "chastened_honest_grit", "hidden_underlying_emotion": "fierce_loyalty_knowing_he_chose_his_peers_eyes_open"},
                    "needs": ["Stand equal beside all four leads without hiding ambition"],
                    "intentions": "Run full afternoon preview tech on Ewan's flush 86-second spruce ramp.",
                    "internal_monologue": "Callum was right to swing at me, and Julian was right not to shame me. Five equal names above the title, come what may.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp artistic-director focus packing her battered Chicago prompt-book for a strict 48-hour New York dark-day trip.",
                    "whole_life_pressure": "Her Chicago storefront opens its next mainstage tech Monday morning at 9:00 AM CST sharp.",
                    "sensory_perceptions": {"sight": "Her framed Beat 190 Edinburgh profit voucher hanging beside Chicago's winter box-office board.", "hearing": "Brown Line train rattling past Southport Avenue.", "touch_and_kinesthetics": "Worn canvas duffel strap slung clean over her wool coat.", "smell": "Midwest cold air and stage coffee.", "taste": "Strong diner coffee."},
                    "triggered_memories": ["Beat 249 sitting in Row Seven of Chicago's sold-out Music Box watching Imogen Adeyemi blow the roof off Lakeview."],
                    "emotions": {"surface_emotion": "brisk_chicago_authority", "hidden_underlying_emotion": "warm_excitement_meeting_imogen_face_to_face_on_beat_1_tape"},
                    "needs": ["Fly east strictly for 48 hours to keep St. Mark's succession pool razor-honest without ever blurring her Chicago home"],
                    "intentions": "Catch the early Thursday O'Hare-LaGuardia flight and walk straight onto West 44th Street by 11:00 AM.",
                    "internal_monologue": "Forty-eight hours in Manhattan, zero confusion about where my theatre lives, and I finally get to shake Imogen Adeyemi's hand on Beat One's spike tape.",
                    "offscreen_activity": "Locks her Chicago storefront rehearsal schedule for her assistant director and checks in for Thursday morning's O'Hare flight to New York.",
                },
            ],
        },
        "screenplay_beat": {"script": script261},
        "player_handoff": {
            "active_dilemma": "The 21-day Broadway billing gate is locked, and tomorrow morning at 11:00 AM Naomi Delgado flies in from Chicago for 48 hours to meet Imogen Adeyemi and lock the open peer-director shortlist for The Open House.",
            "prompt": "Advance to Thursday morning, March 2, 2028 at 11:00 AM EST on St. Mark's Sitka spruce stage as Naomi Delgado walks through the stage door straight off her Chicago flight.",
        },
    }

    # =========================================================================
    # BEAT 262: Thu Mar 2, 2028 - 16:00:00Z (+24h30m; 11:00 AM EST / 4:00 PM GMT)
    # St. Mark Mainstage (Sitka spruce over Beat 1 white spike tape).
    # Naomi Delgado (32) arrives straight off O'Hare carrying her Chicago
    # prompt-book, immediately setting an iron boundary: 48 hours ONLY on her
    # Chicago dark-day break, she is NOT abandoning her thriving Chicago
    # storefront to direct St. Mark, and she is here strictly as an honest peer
    # advisor for the open director pool!
    # First live meeting between Naomi Delgado and Imogen Adeyemi on Beat 1's
    # white spike tape (after Naomi watched Nov 11 from Row Seven of Chicago's
    # Music Box Theatre!).
    # Claire + Tessa/Gareth (on London monitor) confirm the third regional
    # applicant withdrew overnight, locking tomorrow's two-candidate shortlist
    # for Daniel's 65-page The Open House: Brooklyn indie Obie-winner Devon
    # Brooks (37) at 10:00 AM and Nadia Patel (26) at 2:00 PM!
    # =========================================================================
    p262 = (
        "Twenty-four hours and thirty minutes later on Thursday morning, March 2, at eleven o'clock EST on St. Mark's Sitka spruce deck, "
        "I watch the steel stage door swing open and Naomi Delgado walk straight onto Beat One's worn white spike tape carrying her battered Chicago prompt-book "
        "off the morning O'Hare flight, immediately setting her boundary clear across the room before anyone can misread her suitcase: "
        "forty-eight hours ONLY on her Chicago storefront's dark-day break, zero chance she abandons Lake Michigan to take St. Mark's chair, "
        "flying east strictly to anchor our ensemble's peer-director interviews in daylight. "
        "Watching Naomi finally shake hands face to face with Imogen Adeyemi on Beat One's spike tape after watching November eleventh quietly from Row Seven "
        "of Chicago's Music Box Theatre, right as Claire and Tessa Byrne on London's monitor confirm our third regional contender withdrew overnight, "
        "locking tomorrow's open Equity-minuted interviews down to two razor-sharp finalists, Obie-winning Brooklyn director Devon Brooks at ten AM "
        "and Nadia Patel at two PM, I keep my stitched notebook zipped inside my coat and answer Naomi and the five leads cleanly: "
        "\"Welcome back onto Beat One's white spike tape, Director Delgado, and thank you for making your Saturday night return flight to Chicago crystal clear "
        "in thirty seconds flat; nobody in this building ever mistakes your storefront for a pit stop. "
        "Seeing you and Imogen stand peer to peer on Ewan's spruce beats every poster on Broadway. "
        "Two finalists left for Daniel's sixty-five pages tomorrow: Devon Brooks from Brooklyn at ten AM with zero prior loyalty to me, "
        "and Nadia Patel across the alley at two PM. My notebook stays shut in Row Four tomorrow, Greg; Naomi and the six of you run both interviews completely.\""
    )

    script262 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - MORNING",
        "",
        "11:00 AM EST / 4:00 PM GMT. Bright work-lamps wash Ewan's Sitka spruce and Beat 1's white spike tape. NAOMI DELGADO (32, winter parka, battered Chicago prompt-book) drops her canvas duffel cleanly beside Claire's desk as Simone, Imogen, Rafael, Hannah, Callum, Daniel, Greg, and Julian gather with Tessa and Gareth on monitor.",
        "",
        "NAOMI",
        f"""Before anybody gets sentimental over my rolling bag, hear Chicago's ground rules in thirty seconds flat: I am in New York for forty-eight hours ONLY on my storefront's dark-day break, my return flight to O'Hare leaves Saturday night, and I am NOT trading my Chicago company for St. Mark's directing chair. I flew east strictly to sit on your peer advisory table so Julian's succession stays brutally honest! {sc("M", "person_or_agent", "npc_naomi", 25, {"location": "loc_st_mark_stage", "age": 32, "emotional": "luminous_earned_sovereign_farewell -> razor_chicago_artistic_director_command", "social_relational": "visiting_st_mark_48_hours_strictly_as_independent_chicago_peer_advisor"}, "Naomi Delgado arrived on her own Chicago terms to anchor the peer-director interviews without leaving Chicago")}""",
        "",
        "Naomi turns straight onto Beat 1's white spike tape and extends a firm hand to Imogen Adeyemi with a bright, unsentimental grin.",
        "",
        "NAOMI",
        "And finally face to face, Imogen! I watched you from Row Seven of Chicago's Music Box on November eleventh while seven hundred people stopped breathing over Callum's gliding chair. Zero imitation of my diagonal, pure Manchester blade!",
        "",
        "IMOGEN",
        "Bloody brilliant meeting you properly, Naomi! And thank you for telling Row Four not to meddle before my Day Ten even finished!",
        "",
        "CLAIRE",
        "Official Equity succession shortlist update at eleven-oh-four AM: our third finalist from Minneapolis withdrew overnight to run a regional season, leaving TWO live open-pool candidates for Daniel's sixty-five pages tomorrow: Brooklyn Obie-winner Devon Brooks at ten AM sharp, and Nadia Patel at two PM on her cleared Hargrave break.",
        "",
        "TESSA (ON SCREEN)",
        "Good. Devon Brooks directed two blistering Soho Rep premieres and owes Julian zero favors; Nadia Patel stood thirteen-to-one against Mayfair. That is a real crucible.",
        "",
        "JULIAN",
        f"""Welcome back onto Beat One's white spike tape, Director Delgado, and thank you for making your Saturday night return flight to Chicago crystal clear in thirty seconds flat; nobody in this building ever mistakes your storefront for a pit stop. Seeing you and Imogen stand peer to peer on Ewan's spruce beats every poster on Broadway. Two finalists left for Daniel's sixty-five pages tomorrow: Devon Brooks from Brooklyn at ten AM with zero prior loyalty to me, and Nadia Patel across the alley at two PM. My notebook stays shut in Row Four tomorrow, Greg; Naomi and the six of you run both interviews completely. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_st_mark_stage", "emotional": "unarmored_grove_street_honesty -> steady_succession_readiness"}, "Julian welcomed Naomi strictly on her Chicago terms and handed both Friday interviews completely to the ensemble")}""",
        "",
        "DANIEL",
        "Ten AM sharp tomorrow, everybody. Wait till you see whether either of them dares cut page forty-two.",
        "",
        "NAOMI",
        "Trust me, Daniel: if they do not try cutting at least two of your pages, we send them both home!",
    ])

    beat262 = {
        "turn_metadata": {
            "beat_id": 262,
            "scene_title": "Chicago Lands on Forty-Fourth",
            "location_id": "loc_st_mark_stage",
            "in_world_timestamp": "2028-03-02T16:00:00Z",
            "in_world_day_label": "Thursday, Mar 2, 2028 - 11:00 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "24 hours 30 minutes",
            "calendar_check": "Advances monotonically +24h30m from Beat 261 (2028-03-01T15:30:00Z) to Thu Mar 2, 2028 16:00:00Z (11:00 AM EST / 4:00 PM GMT).",
            "why_cut_here": "Cuts cleanly after Naomi establishes her permanent Chicago sovereignty, meets Imogen face to face on Beat 1's white spike tape, and locks Friday's two-candidate director showdown (Devon Brooks vs. Nadia Patel).",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "The ensemble wants a razor-honest peer director pool uncorrupted by Julian's ego or insider coronation, and Naomi wants to lend her Chicago eye without abandoning her own theatre",
                    "what_if_they_fail": "The succession search becomes polite theatre rubber-stamping Julian's taste",
                    "why_now": "Naomi has a strict 48-hour dark-day window before Saturday night's O'Hare flight and Friday interviews open in 23 hours",
                },
                "value_charge_flip": "succession_pool: wide_theoretical_list -> razor_two_candidate_crucible",
                "active_opposition_and_clock": "48-hour Chicago visit clock + Friday 10 AM & 2 PM open Equity interviews + 21-day Tony Eligibility gate",
                "someone_behaves_badly": None,
            },
            "core_problem": "Founder succession fails if the founder's allies turn it into a nostalgic reunion rather than a real artistic challenge.",
            "pressure_and_dilemma": "Honor Naomi's permanent Chicago independence while narrowing Daniel's trilogy capstone to two sharply contrasting directors.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work-hour stage gathering; Simone welcomes Naomi warmly beside Imogen."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Tessa and Gareth monitor transparently from Sloane Square six days before March 8's 1-year anniversary."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Naomi Delgado and Imogen Adeyemi meet peer to peer on Beat 1's tape with zero hierarchy."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Homecoming previews approach across the alley from Finch's West 45th Street transfer."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Shortlist locks to Devon Brooks (outside Julian's lineage) vs. Nadia Patel (June 15 workshop lineage) with Naomi chairing peer candor."},
                {"trigger_id": "trg_broadway_five_lead_tony_eligibility_gate", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "npc_helen_brennan", "npc_diane_kessler"], "interaction_or_collision": "Day 2 of 21-day gate; Claire's audited logs sit on Helen Brennan's desk."},
            ],
            "who_knows_what": {
                "npc_naomi": {
                    "knows": ["Her stay is strictly 48 hours until Saturday night's O'Hare flight", "Imogen Adeyemi holds equal five-lead Broadway parity cleanly", "Devon Brooks and Nadia Patel are tomorrow's two finalists"],
                    "falsely_believes": ["Julian has already made complete emotional peace with watching someone else direct Daniel's final play"],
                    "hides": ["Sharp protective watchfulness planning to study Julian's body language in Row Four tomorrow"],
                    "must_not_know": ["That Julian's hands literally ached reading Daniel's 65 yellow pages on Leap Day"],
                    "nested_tom": ["Naomi believes Tessa specifically wanted Devon Brooks in the room to break any cosy Co-Op echo chamber"],
                },
                "npc_imogen": {
                    "knows": ["Naomi watched Nov 11 from Row Seven of Chicago's Music Box Theatre", "Naomi has zero interest in reclaiming her old Broadway chair"],
                    "falsely_believes": ["Both Friday candidates will share roughly similar bare-boards instincts"],
                    "hides": ["Genuine thrill finally shaking hands with the actress whose Chicago stride she admired from afar"],
                    "must_not_know": ["That Devon Brooks is going to dismantle Julian's entire pause aesthetic tomorrow morning"],
                    "nested_tom": ["Imogen believes Naomi's blunt Chicago lens will cut straight through any polite interview polish"],
                },
            },
            "cause_and_effect": "Beat 261 locked the 21-day Tony gate -> Because Naomi Delgado arrives strictly on her Chicago dark-day break and the third regional finalist drops out, tomorrow's peer-director interviews narrow cleanly into Devon Brooks vs. Nadia Patel -> Irreversible consequence: Julian faces an authentic outside challenge to his artistic identity in Row Four tomorrow morning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_naomi",
                    "obvious_cliche_reaction": "Hints wistfully that she misses Broadway and might move back to New York.",
                    "original_chosen_reaction": "Sets her 48-hour Chicago boundary in the first thirty seconds flat, honors Imogen's Manchester craft from Music Box Row Seven, and sharpens the interview table.",
                    "new_light_reframe": "Protects Naomi Delgado's hard-won Chicago permanence while making her Season 5 cameo indispensable.",
                    "voice_fingerprint_check": "Crisp, grounded Chicago storefront director clarity belongs uniquely to Naomi Delgado.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine warmth seeing Naomi thriving on her own terms mixed with quiet tension knowing Devon Brooks owes him nothing tomorrow.",
                    "whole_life_pressure": "Tomorrow's 10:00 AM and 2:00 PM open interviews test his Row Four restraint live.",
                    "sensory_perceptions": {
                        "sight": "Naomi and Imogen shaking hands squarely atop Beat 1's worn white spike tape.",
                        "hearing": "Naomi's dry laugh cutting through Daniel's protective pride over page forty-two.",
                        "touch_and_kinesthetics": "Beat 124's stitched notebook zipped firmly inside his wool coat.",
                        "smell": "Cold Chicago parka wool and warm Sitka spruce.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 188 watching Naomi close her Edinburgh handoff cleanly before heading west to Lake Michigan."],
                    "emotions": {"surface_emotion": "warm_unsentimental_steadiness", "hidden_underlying_emotion": "braced_nerve_for_friday_morning_in_row_four"},
                    "needs": ["Keep his notebook shut and hands completely off Friday's two open interviews"],
                    "intentions": "Take his silent seat in Row Four at 10:00 AM tomorrow.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet joy standing on West 44th Street as a visiting peer rather than a standby fighting for billing.",
                    "whole_life_pressure": "Needs to text her Chicago lighting designer before lunch about Monday morning's tech load-in.",
                    "sensory_perceptions": {
                        "sight": "Ewan's Sitka spruce laid right over the exact white spike tape where she broke Rafael's rhythm in Beat 66.",
                        "hearing": "Imogen's warm Manchester accent ringing clear across St. Mark.",
                        "touch_and_kinesthetics": "Solid handshake gripping Imogen's calloused fingers.",
                        "smell": "Fresh timber and familiar West 44th Street coffee.",
                        "taste": "Peppermint gum from the plane.",
                    },
                    "triggered_memories": ["Beat 249 sitting in Row Seven of Chicago's Music Box watching 700 strangers hold their breath."],
                    "emotions": {"surface_emotion": "brisk_affectionate_command", "hidden_underlying_emotion": "watchful_intent_to_test_julians_row_four_restraint"},
                    "needs": ["Keep Friday's director interviews razor-honest and fly back to Chicago Saturday night"],
                    "intentions": "Read Daniel's 65 yellow pages cover to cover tonight before 10:00 AM.",
                    "internal_monologue": "Imogen is the real deal, and St. Mark feels taller than when I left it. Tomorrow I watch Row Four as closely as I watch the two directors onstage.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_devon_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce Brooklyn indie skepticism toward legendary avant-garde founders who claim they are stepping back.",
                    "whole_life_pressure": "Finishing redline notes on Daniel's 65 yellow pages in his Fort Greene apartment.",
                    "sensory_perceptions": {"sight": "Daniel's yellow script covered in jagged blue ink brackets.", "hearing": "C-train rumbling down Fulton Street.", "touch_and_kinesthetics": "Blue felt pen tapping rapidly on oak.", "smell": "Roasted garlic and dark coffee.", "taste": "Black espresso."},
                    "triggered_memories": ["Watching The Glass Porch from the balcony in 2027 - admiring the actors while thinking its monastic silences would kill Daniel's sharp new comedy-tragedy."],
                    "emotions": {"surface_emotion": "sharp_unsentimental_hunger", "hidden_underlying_emotion": "determined_test_of_whether_julian_can_actually_let_go"},
                    "needs": ["Walk into St. Mark at 10:00 AM tomorrow telling Daniel the unvarnished truth instead of auditioning for Julian's approval"],
                    "intentions": "Challenge Julian's pause aesthetic directly and insist on a founder-free rehearsal building during Act One.",
                    "internal_monologue": "If they want a museum curator for Julian Kaczmarek's famous eight-second silences, they can hire somebody else. Daniel wrote a noisy, bleeding kitchen fight, and I am telling him that straight to his face tomorrow.",
                    "offscreen_activity": "Marks up page 42 through page 65 of The Open House in Fort Greene preparing for Friday's 10:00 AM open interview.",
                },
            ],
        },
        "screenplay_beat": {"script": script262},
        "player_handoff": {
            "active_dilemma": "Friday morning at 10:00 AM, independent Obie-winning Brooklyn director Devon Brooks steps onto Beat 1's white spike tape for Candidate Interview #1 with zero loyalty to Julian Kaczmarek.",
            "prompt": "Advance to Friday morning, March 3, 2028 at 10:00 AM EST in Row Four of St. Mark's auditorium as Devon Brooks confronts Daniel's 65 yellow pages and Julian's entire aesthetic.",
        },
    }

    # =========================================================================
    # BEAT 263: Fri Mar 3, 2028 - 15:00:00Z (+23h00m; 10:00 AM EST / 3:00 PM GMT)
    # St. Mark Mainstage.
    # Open Equity-minuted Peer Interview #1: DEVON BROOKS (37, Brooklyn indie
    # Obie-winner, Soho Rep / Public Theater pedigree, zero loyalty to Julian).
    # Julian sits silent in Row Four with Beat 124's stitched notebook closed
    # flat across his knee as Simone, Imogen, Rafael, Hannah, Callum, Daniel,
    # Claire, Naomi Delgado, and Greg Okafor sit onstage.
    # FRICTION (someone_behaves_badly): Devon bluntly attacks Julian's entire
    # signature silent-pause aesthetic right to Daniel's face - calling 8-second
    # silences a "monastic trademark" that would suffocate The Open House's
    # jagged kitchen comedy-tragedy - and declares straight at Row Four that if
    # elected, Julian stays out of the rehearsal building entirely during Act One!
    # Daniel leans forward intrigued; Rafael lights up; Julian absorbs the white-hot
    # sting without defending a single breath of his own craft!
    # =========================================================================
    p263 = (
        "Twenty-three hours later on Friday morning, March 3, at ten o'clock EST inside St. Mark's bright work-lit auditorium, "
        "I sit completely motionless in Row Four with Beat One-Twenty-Four's stitched notebook closed flat across my knee while Simone, Imogen Adeyemi, "
        "Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Naomi Delgado, and Equity US deputy Greg Okafor interview thirty-seven-year-old "
        "Obie-winning Brooklyn director Devon Brooks onstage over Daniel's sixty-five yellow pages of The Open House. "
        "Feeling every old instinct in my ribs flare white-hot as Devon flips open Daniel's blue-bracketed script and attacks my entire signature "
        "silent-pause aesthetic straight to Daniel's face, warning that treating The Open House like a third solemn pause play will suffocate its "
        "jagged domestic comedy-tragedy, AND turning straight toward Row Four to state flatly that if elected Devon bans me from the rehearsal building "
        "completely during Act One so actors stop checking my shadow for approval, I watch Daniel lean forward genuinely fascinated while Rafael grins wide. "
        "Keeping my voice level and refusing to defend my own past craft for half a second when Greg Okafor asks whether the founder objects to Devon's building-ban condition, "
        "I answer straight from Row Four without touching my closed notebook: "
        "\"Zero founder objection logged on Equity US minutes, Greg. "
        "You did not walk onto white spike tape to flatter my old work, Devon, and if an ensemble elects a director who wants the founder completely outside "
        "the building during Act One so nobody glances toward Row Four, that is literally what I signed in London on November fifteenth. "
        "My notebook stays shut, my opinions on Daniel's pauses stay off your floor, and the six artists onstage plus Naomi own every question left in this hour.\""
    )

    script263 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - MORNING",
        "",
        "10:00 AM EST / 3:00 PM GMT. Full work-lamps light Ewan's spruce. DEVON BROOKS (37, crisp denim overshirt, blue-bracketed copy of 'THE OPEN HOUSE') sits opposite Simone, Imogen, Rafael, Hannah, Callum, Daniel, Naomi, Claire, and Greg. Julian sits alone in Row Four, stitched notebook closed across his knee.",
        "",
        "DEVON",
        f"""Let us save everyone forty minutes of polite Broadway theatre, Daniel. I saw The Glass Porch from the balcony and admired your actors. Now hear the blunt truth about these sixty-five pages: The Open House is NOT a third solemn monument to eight-second pauses! You wrote a jagged, overlapping family kitchen fight where people interrupt each other mid-syllable because nobody can bear hearing the truth! Put Julian Kaczmarek's famous monastic silences on page forty-two and you suffocate your own third play! {sc("M", "person_or_agent", "npc_devon_brooks", 25, {"location": "loc_st_mark_stage", "age": 37, "role": "independent_peer_director_candidate", "emotional": "sharp_unsentimental_hunger -> fearless_aesthetic_challenge"}, "Devon Brooks bluntly challenged Julian's signature silent-pause aesthetic directly in front of Daniel and the cast")}""",
        "",
        "Hannah blinks once sharply, while Daniel slowly lowers his red pencil, sudden unmistakable spark lighting his eyes.",
        "",
        "DANIEL",
        "Hold on, Devon. You actually think cutting my Beat Seventeen rhythm and running page forty-two overlapping makes the kitchen break harder?",
        "",
        "RAFAEL",
        "Wait a second: running five actors overlapping through a kitchen door with zero monastic pauses?! That sounds electric as hell, Daniel!",
        "",
        "NAOMI",
        "Sharp swing, Devon. Now tell us the hard governance half: if we elect you, what exact boundary do you set with our founder sitting right down there in Row Four?",
        "",
        "Devon pivots cleanly toward Row Four, eyes cool, unintimidated, and wholly unsentimental.",
        "",
        "DEVON",
        "Simple, Naomi: if this ensemble hires me, Julian Kaczmarek does NOT sit in Row Four during Act One rehearsals, period! Not quietly, not with a closed notebook, not in the hallway! Actors smell a legendary founder through concrete walls, and I will not direct a room glancing over its shoulder for dad's nod!",
        "",
        "Sharp silence drops across the spruce. Greg Okafor turns calmly toward Row Four, pen poised above his yellow sheet.",
        "",
        "GREG",
        "For open Equity US record under the Founder Succession Crucible, Julian: does the founder log any objection to an elected director barring him from the rehearsal building?",
        "",
        "JULIAN",
        f"""Zero founder objection logged on Equity US minutes, Greg. You did not walk onto white spike tape to flatter my old work, Devon, and if an ensemble elects a director who wants the founder completely outside the building during Act One so nobody glances toward Row Four, that is literally what I signed in London on November fifteenth. My notebook stays shut, my opinions on Daniel's pauses stay off your floor, and the six artists onstage plus Naomi own every question left in this hour. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_st_mark_stage", "emotional": "steady_succession_readiness -> stung_yet_iron_disciplined_restraint"}, "Julian absorbed Devon Brooks's direct critique and building-ban demand cleanly without defending his ego")}""",
        "",
        "SIMONE",
        "Logged clean, Greg. Now show us page forty-two's overlaps in detail, Devon.",
    ])

    beat263 = {
        "turn_metadata": {
            "beat_id": 263,
            "scene_title": "The Open House: Candidate One",
            "location_id": "loc_st_mark_stage",
            "in_world_timestamp": "2028-03-03T15:00:00Z",
            "in_world_day_label": "Friday, Mar 3, 2028 - 10:00 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "23 hours 0 minutes",
            "calendar_check": "Advances monotonically +23h00m from Beat 262 (2028-03-02T16:00:00Z) to Fri Mar 3, 2028 15:00:00Z (10:00 AM EST / 3:00 PM GMT).",
            "why_cut_here": "Cuts right as Julian passes his sharpest psychological ego test yet - logging zero objection while Devon Brooks dismantles his pause aesthetic and demands a full Act One building ban.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Devon Brooks wants to prove he is not a museum caretaker for Julian's aesthetic and test whether the founder actually meant his succession oath",
                    "what_if_they_fail": "Julian snaps defensively from Row Four, exposing the succession crucible as vanity theatre",
                    "why_now": "Candidate Interview #1 live on Beat 1's white spike tape under Equity US minutes",
                },
                "value_charge_flip": "founder_comfort: abstract_noble_exit -> visceral_aesthetic_displacement",
                "active_opposition_and_clock": "Devon Brooks's uncompromising independence + Julian's own Row Four pride + 2:00 PM Nadia Patel interview",
                "someone_behaves_badly": "Devon Brooks bluntly dismisses Julian's signature eight-second silences as 'monastic' and tells the room straight to Julian's face that actors should not be glancing over their shoulders 'for dad's nod.'",
            },
            "core_problem": "True succession means handing your life's theatre to someone who may reject the exact craft signature that made you famous.",
            "pressure_and_dilemma": "Absorb a sharp public rejection of his artistic signature and accept being banned from his own rehearsal building without pulling a single covert string.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Simone watches Julian absorb Devon's strike with clear, unblinking respect."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Open-minutes Equity US governance protects candid artistic collision."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads grill Devon freely; Rafael instantly lights up at the overlapping energy."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Evening preview tech resumes after both director interviews wrap."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Fires at full psychological heat: Julian formally accepts an Act One building ban on open Equity US record."},
                {"trigger_id": "trg_broadway_five_lead_tony_eligibility_gate", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "npc_helen_brennan", "npc_diane_kessler"], "interaction_or_collision": "Day 3 of 21-day gate; Helen Brennan reviewing Claire's parity logs."},
            ],
            "who_knows_what": {
                "npc_devon_brooks": {
                    "knows": ["Julian logged zero objection to being barred from Act One rehearsals", "Daniel and Rafael responded immediately to his overlapping kitchen pacing"],
                    "falsely_believes": ["Julian's calm tone in Row Four means he secretly plans to steer the cast toward Nadia Patel at 2:00 PM"],
                    "hides": ["Startled genuine respect that Julian did not flinch once at the 'dad's nod' jab"],
                    "must_not_know": ["That Nadia Patel is also planning to challenge Daniel's script rhythm at 2:00 PM rather than copying Julian"],
                    "nested_tom": ["Devon believes Naomi Delgado spotted Julian's brief tension around his closed notebook"],
                },
                "npc_daniel": {
                    "knows": ["Devon Brooks believes overlapping interruptions unlock page 42 better than eight-second silences", "Julian did not fight back once"],
                    "falsely_believes": ["Nadia Patel will automatically offer the safer, quieter Season 1-4 pause style at 2:00 PM"],
                    "hides": ["Electric playwright excitement realizing a sharp new director might push his writing somewhere brand new"],
                    "must_not_know": ["That Nadia Patel is bringing an equally fearless structural critique of page 42 this afternoon"],
                    "nested_tom": ["Daniel believes Julian's knuckles around that stitched notebook proved how much real nerve today cost him"],
                },
            },
            "cause_and_effect": "Beat 262 locked Devon Brooks as Candidate One -> Because Devon brutally challenges Julian's pause legacy and demands a full Act One building ban while Julian logs zero objection, the ensemble realizes the succession is genuinely real -> Irreversible consequence: Daniel and Rafael lean hard toward Devon's kinetic vision entering Nadia Patel's 2:00 PM interview.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_devon_brooks",
                    "obvious_cliche_reaction": "Praises Julian's genius reverently and promises to uphold the Co-Op's signature style.",
                    "original_chosen_reaction": "Tears into Julian's eight-second pauses as suffocating for Daniel's new script and demands Julian stay completely out of the building during Act One.",
                    "new_light_reframe": "Turns founder succession from a polite ceremony into a genuine artistic and ego crucible.",
                    "voice_fingerprint_check": "Fast, unsentimental Brooklyn indie directness belongs solely to Devon Brooks.",
                },
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Defends his old Beat 17 pauses furiously against the newcomer.",
                    "original_chosen_reaction": "Lowers his red pencil intrigued, genuinely curious whether overlapping kitchen chaos cuts deeper on page forty-two.",
                    "new_light_reframe": "Shows Daniel growing across five seasons as an artist hungry for live truth over comfort.",
                    "voice_fingerprint_check": "Dry, razor-alert playwright curiosity anchored in specific page numbers belongs solely to Daniel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "White-hot flash of old Row Four pride hearing his signature stillness called 'monastic' and 'dad's nod' - held cleanly beneath disciplined stillness.",
                    "whole_life_pressure": "Nadia Patel walks onto the exact same spruce at 2:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Daniel lowering his red pencil intrigued while Rafael grins wide at Devon Brooks.",
                        "hearing": "Devon's crisp Brooklyn voice bouncing clean off St. Mark's balcony.",
                        "touch_and_kinesthetics": "Warm linen binding of Simone's stitched notebook pressed tight beneath steady thumbs.",
                        "smell": "Sitka spruce and black coffee.",
                        "taste": "Dry metallic adrenaline.",
                    },
                    "triggered_memories": ["Beat 1 clicking tarnished brass because he believed nobody else could unlock Daniel's text."],
                    "emotions": {"surface_emotion": "stung_yet_iron_disciplined_restraint", "hidden_underlying_emotion": "raw_humbling_proof_that_letting_go_actually_bleeds"},
                    "needs": ["Keep total neutrality through Nadia Patel's 2:00 PM interview as well"],
                    "intentions": "Eat quiet lunch offstage without whispering a word to Daniel or Simone before 2:00 PM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Laser-sharp Chicago observation noticing Julian's thumbs lock briefly around Beat 124's stitched notebook when Devon said 'dad's nod.'",
                    "whole_life_pressure": "Flying back to O'Hare tomorrow evening; wants to speak plain to Julian before leaving.",
                    "sensory_perceptions": {
                        "sight": "Julian's thumbs pressing white-edged along his closed notebook cover for two seconds before relaxing.",
                        "hearing": "Julian logging zero founder objection in an unshakeable voice.",
                        "touch_and_kinesthetics": "Battered Chicago prompt-book resting open across her lap.",
                        "smell": "Warm work-lamps and spruce.",
                        "taste": "Cold tea.",
                    },
                    "triggered_memories": ["Beat 133 watching Hannah Doyle catch Julian's notebook reflex across the Atlantic."],
                    "emotions": {"surface_emotion": "sharp_approving_alertness", "hidden_underlying_emotion": "quiet_resolve_to_check_julian_honestly_before_saturday_flight"},
                    "needs": ["Put Nadia Patel through the exact same unsentimental test at 2:00 PM"],
                    "intentions": "Prepare hard questions on lineage and independence for Nadia Patel.",
                    "internal_monologue": "Devon swung hard and Julian took it straight in the ribs without swinging back. Still saw his thumbs lock on that notebook for two seconds, though. I am calling him on it before my plane tomorrow.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nadia_patel",
                    "entity_type": "human",
                    "unconscious_effects": "Calm, coiled focus reviewing her yellow pages in a diner booth on Eighth Avenue ahead of 2:00 PM.",
                    "whole_life_pressure": "Cleared her 1:45-3:15 PM break openly with Peter Halvorsen while Alistair watches Cortlandt's box office.",
                    "sensory_perceptions": {"sight": "Page 42 of The Open House mapped in crisp green pencil.", "hearing": "Diner plates clattering on Eighth Avenue.", "touch_and_kinesthetics": "Warm ceramic mug between steady palms.", "smell": "Toast and black tea.", "taste": "Strong tea."},
                    "triggered_memories": ["Beat 180 telling Julian she was carrying bare-boards silence straight back to Covent Garden."],
                    "emotions": {"surface_emotion": "collected_steel", "hidden_underlying_emotion": "fierce_determination_to_prove_she_is_nobody_elses_echo"},
                    "needs": ["Show Hannah, Naomi, and Daniel an original directing architecture at 2:00 PM"],
                    "intentions": "Walk into St. Mark at 1:55 PM sharp with zero deference to Row Four.",
                    "internal_monologue": "Hannah and Naomi are going to test whether I am just Julian's smart young pupil. Wait until Daniel hears what I want to do to page forty-two's kitchen floor.",
                    "offscreen_activity": "Finalizes her structural kitchen-blocking notes on Eighth Avenue before walking across to St. Mark for 2:00 PM.",
                },
            ],
        },
        "screenplay_beat": {"script": script263},
        "player_handoff": {
            "active_dilemma": "Devon Brooks just lit up Daniel and Rafael by dismantling Julian's silent-pause legacy and demanding a building ban; at 2:00 PM Nadia Patel walks across Shubert Alley for Candidate Interview #2.",
            "prompt": "Step forward four hours to Friday afternoon, March 3, 2028 at 2:00 PM EST on St. Mark's stage as Nadia Patel takes the floor opposite Hannah Doyle, Naomi Delgado, and Daniel.",
        },
    }

    # =========================================================================
    # BEAT 264: Fri Mar 3, 2028 - 19:00:00Z (+4h00m; 2:00 PM EST / 7:00 PM GMT)
    # St. Mark Mainstage.
    # Open Equity-minuted Peer Interview #2: NADIA PATEL (26).
    # Hannah Doyle and Naomi Delgado grill Nadia ruthlessly: is she too close
    # to Julian's June 15 workshop lineage, and will Alistair Finch retaliate
    # on West 45th Street?
    # Nadia proves she is nobody's protégé: April 10 notice locked clean, zero
    # loyalty to copying Julian OR Devon, and drops a surgical structural note
    # on Daniel's page 42: split the kitchen floor into two colliding domestic
    # currents (Simone + Hannah overlapping) while Imogen and Callum drop into
    # ONE earned four-second bare stillness only after the noise cracks!
    # Julian stays totally neutral in Row Four, confirming equal blind-floor
    # eligibility for both Devon Brooks and Nadia Patel!
    # =========================================================================
    p264 = (
        "Four hours later at two o'clock EST back on St. Mark's work-lit Sitka spruce, "
        "I keep my exact quiet seat in Row Four with Beat One-Twenty-Four's stitched notebook closed flat on my knee as twenty-six-year-old Nadia Patel "
        "steps onto Beat One's white spike tape on her cleared Hargrave lunch break opposite Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, "
        "Daniel, Naomi Delgado, Claire, and Equity US deputy Greg Okafor. "
        "Watching Hannah and Naomi grill Nadia without a shred of sentiment over whether she is simply Julian Kaczmarek's June fifteenth pupil "
        "or vulnerable to Alistair Finch cutting her off West Forty-Fifth Street, I feel genuine startled admiration as Nadia refuses to imitate either "
        "my stillness or Devon's speed, instead laying a razor-sharp structural diagnosis straight onto Daniel's page forty-two: "
        "split the kitchen threshold into two colliding domestic currents where Simone and Hannah overlap fast until Imogen and Callum break the room "
        "into one sudden, earned four-second silence only AFTER the noise shatters! "
        "Seeing Imogen, Hannah, and Callum light up immediately while Daniel stares stunned at his own pages, I speak strictly when Greg Okafor calls "
        "Row Four for governance certification: "
        "\"Both finalists completed open Equity US interviews cleanly with zero founder intervention, Greg. "
        "Notice what both Devon Brooks this morning and Nadia Patel this afternoon just proved in broad daylight: neither candidate wants to curate "
        "my old rehearsals, and both just found truths inside Daniel's sixty-five pages I never would have seen. "
        "My seat stays off the floor; let Naomi and all six of you decide tomorrow whether both finalists move straight onto live blind-floor trials next week.\""
    )

    script264 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - AFTERNOON",
        "",
        "2:00 PM EST / 7:00 PM GMT. Crisp afternoon glare hits Ewan's spruce. NADIA PATEL (26, green-penciled pages of 'THE OPEN HOUSE') sits opposite Simone, Imogen, Rafael, Hannah, Callum, Daniel, Naomi, Claire, and Greg while Julian remains silent in Row Four.",
        "",
        "HANNAH",
        "No warm London nostalgia today, Nadia, because we love you too much to go soft. You sat in Row Five at Royal Court in June and led Covent Garden's ballot beside us. Why shouldn't this ensemble worry you are simply Julian's brilliant younger echo, OR that Alistair Finch yanks your O-One visa before April tenth?",
        "",
        "NADIA PATEL",
        f"""First, my O-One visa is sponsored through Equity's union consortium, never Alistair's private office, and my Hargrave notice closes April tenth clean. Second, Hannah and Naomi, I have zero interest in replicating Julian's Beat One silences! Read Daniel's page forty-two: if you hold stillness from line one, you repeat The Glass Porch. Yet if you run pure overlapping noise straight to blackout, you lose the gut punch! {sc("M", "person_or_agent", "npc_nadia_patel", 25, {"location": "loc_st_mark_stage", "emotional": "fearless_independent_ambition -> incandescent_directorial_command"}, "Nadia Patel answered Hannah's lineage challenge and unveiled an original structural vision for The Open House")}""",
        "",
        "Nadia stands calmly on Beat 1's spike tape, dividing the wooden floor with two crisp chalk gestures toward Imogen and Callum.",
        "",
        "NADIA PATEL",
        "Split the kitchen physically! Let Simone and Hannah overlap fast along the table edge until the domestic argument actually tears open, THEN let Imogen and Callum drop Callum's chair dead still for four sudden seconds ONLY after the noise shatters! Silence earned out of collision instead of silence posed from curtain up! And like any peer director here, Julian gets zero floor notes unless I invite him in open Equity ink!",
        "",
        "IMOGEN",
        "Oh, bloody hell! Hearing the noise tear apart and THEN dropping dead still beside Callum?! My shoulders just lit straight up!",
        "",
        "CALLUM",
        "Wait till you test that chair drop live, Nadia. Not Julian's play, not pure Brooklyn chaos either; that is its own razor blade!",
        "",
        "NAOMI",
        "Look at Daniel's face, everybody: two directors in one day just proved this room is bigger than one style. Greg, founder governance check from Row Four?",
        "",
        "JULIAN",
        f"""Both finalists completed open Equity US interviews cleanly with zero founder intervention, Greg. Notice what both Devon Brooks this morning and Nadia Patel this afternoon just proved in broad daylight: neither candidate wants to curate my old rehearsals, and both just found truths inside Daniel's sixty-five pages I never would have seen. My seat stays off the floor; let Naomi and all six of you decide tomorrow whether both finalists move straight onto live blind-floor trials next week. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_st_mark_stage", "emotional": "stung_yet_iron_disciplined_restraint -> humbled_unsentimental_awe"}, "Julian certified both interviews cleanly without favoring either candidate and backed live blind-floor trials")}""",
        "",
        "GREG",
        "Both open Equity US interviews certified clean at two-forty-two PM. Live blind-floor trial terms lock Tuesday morning.",
    ])

    beat264 = {
        "turn_metadata": {
            "beat_id": 264,
            "scene_title": "The Open House: Candidate Two",
            "location_id": "loc_st_mark_stage",
            "in_world_timestamp": "2028-03-03T19:00:00Z",
            "in_world_day_label": "Friday, Mar 3, 2028 - 02:00 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 0 minutes",
            "calendar_check": "Advances monotonically +4h00m from Beat 263 (2028-03-03T15:00:00Z) to Fri Mar 3, 2028 19:00:00Z (2:00 PM EST / 7:00 PM GMT).",
            "why_cut_here": "Cuts cleanly after Nadia Patel proves sovereign directorial originality on page 42, galvanizing Imogen and Callum and setting up an authentic two-way ensemble split.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nadia Patel wants to prove she is neither Julian's protégé nor Finch's captive, while Hannah and Naomi test her independence ruthlessly",
                    "what_if_they_fail": "The ensemble dismisses Nadia as an insider echo and hands the play to Devon by default",
                    "why_now": "Candidate Interview #2 on Nadia's narrow Hargrave lunch break four hours after Devon Brooks rocked the room",
                },
                "value_charge_flip": "succession_contest: one_outsider_favorite -> razor_even_two_vision_crucible",
                "active_opposition_and_clock": "Hannah and Naomi's relentless independence test + Hargrave 3:15 PM call + Saturday Chicago departure clock",
                "someone_behaves_badly": None,
            },
            "core_problem": "Now BOTH candidates offer genuinely formidable, conflicting artistic visions that split the five leads cleanly down the middle.",
            "pressure_and_dilemma": "Celebrate two authentic peer visions without subtly tipping the ensemble toward either Nadia's familiar lineage or Devon's radical break.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Simone quietly weighs Devon's challenge against Nadia's synthesis."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Equity US logs both interviews transparently on the Co-Op ledger."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Imogen and Callum spark immediately to Nadia's earned silence while Rafael and Daniel still feel Devon's morning jolt."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Nadia clarifies her O-1 visa sits cleanly under Equity consortium sponsorship, insulating her from Finch retaliation."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Nadia independently locks zero uninvited Row Four floor notes into her own terms."},
                {"trigger_id": "trg_broadway_five_lead_tony_eligibility_gate", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "npc_helen_brennan", "npc_diane_kessler"], "interaction_or_collision": "Day 3 of 21-day gate; Diane Kessler prepares a weekend Broadway League counter-strike offscreen."},
            ],
            "who_knows_what": {
                "npc_nadia_patel": {
                    "knows": ["Imogen and Callum sparked visibly to her split-kitchen architecture", "Julian certified strict hands-off neutrality from Row Four", "Live blind-floor trial terms lock Tuesday"],
                    "falsely_believes": ["Alistair Finch will ignore her cleared lunch-break interview until April 10"],
                    "hides": ["Quiet rush realizing she held Beat 1's white spike tape as an equal peer director"],
                    "must_not_know": ["That Devon Brooks's morning pitch already deeply hooked Rafael and Daniel"],
                    "nested_tom": ["Nadia believes Hannah Doyle dropped her lineage skepticism the moment she proposed cutting Beat 1's opening stillness"],
                },
                "npc_hannah": {
                    "knows": ["Nadia's O-1 visa is Equity-consortium sponsored, not Finch-owned", "Nadia rejected curating Julian's pauses in favor of collision-earned silence"],
                    "falsely_believes": ["Simone and Daniel will naturally lean toward Nadia after seeing her structural grasp"],
                    "hides": ["Fierce satisfaction watching a 26-year-old woman command St. Mark's floor with zero deference"],
                    "must_not_know": ["That Simone is quietly drawn to Devon Brooks precisely because Devon refuses to let her glance at Row Four"],
                    "nested_tom": ["Hannah believes Imogen and Callum are already firmly behind Nadia Patel"],
                },
            },
            "cause_and_effect": "Beat 263 saw Devon Brooks electrify Daniel and Rafael -> Because Nadia Patel rejects being Julian's echo and pitches a collision-earned silence that ignites Imogen, Callum, and Hannah, the ensemble splits evenly between two genuine peer visions -> Irreversible consequence: live blind-floor trials next week become essential while Naomi prepares to call Julian out before flying home to Chicago.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nadia_patel",
                    "obvious_cliche_reaction": "Defers modestly to Julian's wisdom and promises to consult him every morning.",
                    "original_chosen_reaction": "Declares her visa is union-sponsored, rejects Beat 1's opening stillness outright, and insists Julian gets zero uninvited floor notes on her watch too.",
                    "new_light_reframe": "Makes Nadia vs. Devon a genuinely tough, adult artistic choice rather than insider-vs-outsider caricature.",
                    "voice_fingerprint_check": "Crisp, structural London directing precision paired with fearless candor belongs solely to Nadia Patel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Unexpected blend of genuine awe and sharper personal humility realizing BOTH candidates found stronger rhythms in Daniel's kitchen than his own first instinct.",
                    "whole_life_pressure": "Naomi leaves for Chicago tomorrow evening; Broadway League silence since Wednesday feels ominously quiet.",
                    "sensory_perceptions": {
                        "sight": "Nadia dividing Beat 1's white spike tape with two crisp chalk gestures.",
                        "hearing": "Imogen's startled Manchester laugh lifting straight to the balcony.",
                        "touch_and_kinesthetics": "Hands resting relaxed atop the closed stitched notebook.",
                        "smell": "Warm pine boards and faint street cold.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 236 standing silently behind Duke of York's glass rail while Nadia held thirteen Equity ballots steady."],
                    "emotions": {"surface_emotion": "humbled_unsentimental_awe", "hidden_underlying_emotion": "quiet_temptation_to_lean_toward_nadia_he_must_police_ruthlessly"},
                    "needs": ["Keep total impartiality before Naomi departs for Chicago tomorrow"],
                    "intentions": "Speak openly with Naomi tomorrow afternoon before her O'Hare flight.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_imogen",
                    "entity_type": "human",
                    "unconscious_effects": "Electric actor's hunger imagining Callum's chair dropping dead still after noisy domestic chaos.",
                    "whole_life_pressure": "Calling her Salford mum tonight before Saturday preview rehearsal.",
                    "sensory_perceptions": {
                        "sight": "Callum nodding sharp beside her as Nadia sketches the four-second drop.",
                        "hearing": "Nadia refusing to imitate Julian's Beat 1 style.",
                        "touch_and_kinesthetics": "Warm steel tea flask resting beside her boot.",
                        "smell": "Wood dust and Earl Grey.",
                        "taste": "Hot tea.",
                    },
                    "triggered_memories": ["Beat 250 gliding Callum's felt-padded chair silently across Lyttelton's spruce."],
                    "emotions": {"surface_emotion": "bright_creative_fire", "hidden_underlying_emotion": "growing_conviction_that_nadia_understands_this_ensemble"},
                    "needs": ["Test both directors live on white spike tape next week"],
                    "intentions": "Back blind-floor trials for both Devon and Nadia cleanly.",
                    "internal_monologue": "Devon woke Rafael straight up, and Nadia just handed Callum and me the sharpest four seconds I have imagined all year. Let us put both of them on the spruce next week.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_diane_kessler",
                    "entity_type": "human",
                    "unconscious_effects": "Cold tactical pivot drafting a formal Broadway League Multi-Employer Bargaining Notice ahead of tomorrow.",
                    "whole_life_pressure": "Coordinating 32 Broadway commercial theatre owners before Monday's West 45th Street preview.",
                    "sensory_perceptions": {"sight": "Red-stamped Multi-Employer Notice printing warm off her Midtown laser tray.", "hearing": "Friday rush traffic along Broadway.", "touch_and_kinesthetics": "Crisp legal paper sliding into a courier sleeve.", "smell": "Warm laser toner.", "taste": "Black coffee."},
                    "triggered_memories": ["Watching St. Mark hold unanimous five-lead parity before Helen Brennan Wednesday."],
                    "emotions": {"surface_emotion": "surgical_midtown_resolve", "hidden_underlying_emotion": "irritation_that_alistair_finch_has_not_returned_her_call_yet"},
                    "needs": ["Serve Greg Okafor formal League notice Saturday warning of Tony voter screening repercussions"],
                    "intentions": "Deliver the League's Multi-Employer Notice to St. Mark tomorrow afternoon and set up Victor Chen's revised Monday 36-month offer.",
                    "internal_monologue": "Five equal leads held Wednesday because they think they are isolated on Forty-Fourth Street. Tomorrow afternoon Greg Okafor reads what breaking multi-employer bargaining costs on Tony voter screens.",
                    "offscreen_activity": "Finalizes the Broadway League's formal Multi-Employer Bargaining Notice for Saturday delivery to Actors' Equity US.",
                },
            ],
        },
        "screenplay_beat": {"script": script264},
        "player_handoff": {
            "active_dilemma": "Both Devon Brooks and Nadia Patel lit up different halves of the ensemble, Naomi Delgado departs for Chicago tomorrow evening with one sharp personal truth for Julian, and Diane Kessler is preparing a Saturday Broadway League strike.",
            "prompt": "Advance to Saturday late afternoon, March 4, 2028 at 5:15 PM EST beside St. Mark's open green-room callboard as Naomi Delgado packs for O'Hare and Greg Okafor walks in with Diane Kessler's League notice.",
        },
    }

    return [(p261, beat261), (p262, beat262), (p263, beat263), (p264, beat264)]


def build_chunk_19_part_c() -> list[tuple[str, dict[str, Any]]]:
    """Beats 265-268: Forty-Eight Hours of Chicago Truth; West 45th Street's First Preview & The League Squeeze; The Row Four Silence Bar; Grove Street Before the Charter Anniversary."""

    # =========================================================================
    # BEAT 265: Sat Mar 4, 2028 - 22:15:00Z (+27h15m; 5:15 PM EST / 10:15 PM GMT)
    # St. Mark Green Room (open glass corridor, Claire visible at callboard).
    # Naomi Delgado (32) packs for her Saturday evening flight back to O'Hare
    # (honoring her permanent Chicago storefront!). She catches Julian for ten
    # open-door minutes and delivers a sharp Chicago mirror: she saw Julian's
    # thumbs lock on Beat 124's notebook when Devon said "dad's nod" - warning
    # him not to subtly favor Nadia OR over-correct by nudging Daniel toward Devon!
    # Greg Okafor walks in carrying Diane Kessler's newly served Broadway League
    # Multi-Employer Bargaining Notice threatening to bar St. Mark from official
    # League-sponsored Tony voter screenings if St. Mark signs perpetual US
    # streaming residuals outside League terms!
    # =========================================================================
    p265 = (
        "Twenty-seven hours and fifteen minutes later on Saturday late afternoon, March 4, at five-fifteen PM EST inside St. Mark's "
        "green room with Claire clearly visible through the open glass corridor beside the callboard, I help Naomi Delgado lift her "
        "packed Chicago duffel beside the coat rack two hours before her flight back to O'Hare. "
        "Standing completely still as Naomi looks straight through my calm posture and tells me bluntly she watched my thumbs lock white-tight "
        "around Beat One-Twenty-Four's stitched notebook when Devon Brooks said 'dad's nod' yesterday, warning me that either quietly favoring "
        "Nadia Patel OR over-correcting to look noble by nudging Daniel toward Devon will poison the whole succession, I hear the corridor door "
        "swing open as Equity US deputy Greg Okafor walks in holding a red-stamped Broadway League Multi-Employer Bargaining Notice served by Diane Kessler "
        "threatening to bar St. Mark from official League-sponsored Tony voter screenings if we execute perpetual Clean-Glass residuals outside League terms. "
        "Meeting Naomi's fearless Chicago gaze first before turning cleanly to Greg's union folder, I answer both of them straight: "
        "\"Fair catch straight between the ribs, Naomi; my thumbs DID lock on that notebook for two seconds yesterday when Devon cut straight at my pride, "
        "and thank you for flying forty-eight hours from Chicago just to keep me honest about it. "
        "Safe flight home to Lake Michigan tonight; I swear in front of Claire and Greg that I will NOT nudge a single vote toward Nadia OR Devon, "
        "and Tuesday morning I will lock an iron silence bar over Row Four for both live blind-floor trials. "
        "Now put Diane Kessler's Multi-Employer Notice straight onto our open Monday eleven AM mezzanine agenda, Greg: "
        "if the Broadway League wants to exclude five equal leads from official Tony voter screenings over perpetual streaming residuals, "
        "let them explain that threat to Nadia Osei and Owen Pritchard in broad daylight.\""
    )

    script265 = "\n".join([
        "INT. ST. MARK REPERTORY - GREEN ROOM - LATE AFTERNOON",
        "",
        "5:15 PM EST / 10:15 PM GMT. Through open glass, Claire checks callboard timings. Naomi Delgado zips her Chicago duffel beside Julian as winter dusk deepens outside West 44th Street.",
        "",
        "NAOMI",
        f"""My cab to LaGuardia pulls up in fifteen minutes, Julian, and Chicago tech starts Monday morning at nine sharp, so take one blunt Lake Michigan mirror before I walk out. I watched your thumbs lock around Simone's stitched notebook for two solid seconds when Devon Brooks said 'dad's nod' yesterday morning. You held your voice steady like a pro, yet do NOT fool yourself: if you subtly lean toward Nadia Patel because she came through our June workshop, OR over-correct to look noble by nudging Daniel toward Devon, you poison the whole succession! {sc("M", "person_or_agent", "npc_naomi", 25, {"location": "loc_st_mark_green_room", "emotional": "razor_chicago_artistic_director_command -> unsentimental_parting_candor"}, "Naomi called out Julian's Row Four notebook reflex honestly before returning home to Chicago")}""",
        "",
        "The corridor door clicks open. Greg Okafor steps inside holding a red-stamped Broadway League Multi-Employer Bargaining Notice.",
        "",
        "GREG",
        f"""Hate interrupting Chicago goodbyes, Naomi, yet Diane Kessler just served formal Broadway League notice at four-fifty PM! She cites Multi-Employer Bargaining exclusivity: if St. Mark executes perpetual Clean-Glass streaming residuals outside Broadway League commercial terms, the League moves to exclude St. Mark from official League-sponsored Tony voter screenings AND presses Victor Chen's revised Monday offer! {sc("W", "group_or_faction", "grp_production_equity", 25, {"alert_level": "broadway_league_multi_employer_notice_threatens_tony_voter_screening_exclusion"}, "Diane Kessler served a Broadway League Multi-Employer Notice threatening St. Mark's Tony voter screenings")}""",
        "",
        "CLAIRE",
        "Wait a minute, Greg: cutting St. Mark out of official Tony voter screenings right before West Forty-Fifth Street opens previews Monday night?! Diane Kessler swings low!",
        "",
        "NAOMI",
        "Same old commercial playbook, different ocean! Put my Chicago peer report in Claire's folder, Greg: both Devon and Nadia earned live blind-floor trials next week, and keep Row Four muted!",
        "",
        "JULIAN",
        f"""Fair catch straight between the ribs, Naomi; my thumbs DID lock on that notebook for two seconds yesterday when Devon cut straight at my pride, and thank you for flying forty-eight hours from Chicago just to keep me honest about it. Safe flight home to Lake Michigan tonight; I swear in front of Claire and Greg that I will NOT nudge a single vote toward Nadia OR Devon, and Tuesday morning I will lock an iron silence bar over Row Four for both live blind-floor trials. Now put Diane Kessler's Multi-Employer Notice straight onto our open Monday eleven AM mezzanine agenda, Greg: if the Broadway League wants to exclude five equal leads from official Tony voter screenings over perpetual streaming residuals, let them explain that threat to Nadia Osei and Owen Pritchard in broad daylight. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_st_mark_green_room", "emotional": "humbled_unsentimental_awe -> sharpened_dual_front_resolve"}, "Julian accepted Naomi's Chicago mirror cleanly and prepared to face the Broadway League's Monday squeeze in daylight")}""",
        "",
        "Naomi slings her canvas duffel onto her shoulder with a warm, fearless grin from the open doorway.",
        "",
        "NAOMI",
        "Hold Forty-Fourth Street clean, Julian. Text me Saturday's ballot from Illinois; my cab is blinking outside!",
    ])

    beat265 = {
        "turn_metadata": {
            "beat_id": 265,
            "scene_title": "Forty-Eight Hours of Chicago Truth",
            "location_id": "loc_st_mark_green_room",
            "in_world_timestamp": "2028-03-04T22:15:00Z",
            "in_world_day_label": "Saturday, Mar 4, 2028 - 05:15 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "27 hours 15 minutes",
            "calendar_check": "Advances monotonically +27h15m from Beat 264 (2028-03-03T19:00:00Z) to Sat Mar 4, 2028 22:15:00Z (5:15 PM EST / 10:15 PM GMT).",
            "why_cut_here": "Cuts cleanly as Naomi departs for Chicago honoring her storefront home while leaving Julian both a sharper self-audit and Diane Kessler's formal Broadway League Multi-Employer threat.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Naomi wants Julian to police his own unconscious bias before leaving for Chicago, while Diane Kessler wants to isolate St. Mark from Tony voter screenings before Monday previews",
                    "what_if_they_fail": "Julian subtly contaminates the succession vote OR the Broadway League chokes off St. Mark's Tony visibility",
                    "why_now": "Naomi's 48-hour visit ends in 15 minutes and Finch's West 45th Street previews begin in 48 hours",
                },
                "value_charge_flip": "weekend_breathing_room: earned_interview_clarity -> league_multi_employer_pincer",
                "active_opposition_and_clock": "Broadway League Multi-Employer Notice + Monday 11 AM Victor Chen/Diane Kessler return + West 45th Street Monday preview opening",
                "someone_behaves_badly": None,
            },
            "core_problem": "Institutional pressure from the Broadway League escalates right as Julian must confront his own subtle emotional reflexes toward his succession.",
            "pressure_and_dilemma": "Expose Diane Kessler's Tony voter screening threat without fracturing Martha's commercial nerve, while locking a formal silence bar over his own Row Four instincts.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Open green room beside Claire; Julian practices total candor with Naomi."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Four days to March 8's 1-year Co-Op Charter anniversary as Broadway League attacks Equity US residuals."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads' Tony voter screening access now directly threatened by Diane Kessler."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Broadway League serves formal Multi-Employer Notice tying Clean-Glass residuals to Tony voter exclusion."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Naomi files her Chicago peer recommendation for blind-floor trials and leaves cleanly for O'Hare."},
                {"trigger_id": "trg_broadway_five_lead_tony_eligibility_gate", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "npc_helen_brennan", "npc_diane_kessler"], "interaction_or_collision": "Day 4 of 21-day gate; Diane weaponizes League voter screenings ahead of Monday's return."},
            ],
            "who_knows_what": {
                "npc_naomi": {
                    "knows": ["Julian admitted his thumbs locked on the notebook and committed to locking a Row Four Silence Bar Tuesday", "Diane Kessler served a Multi-Employer Notice threatening Tony voter screenings", "She is boarding her flight home to Chicago on schedule"],
                    "falsely_believes": ["Daniel will strictly respect Julian's silence without texting him late at night"],
                    "hides": ["Deep, unsentimental affection knowing St. Mark grew up enough to take a Chicago mirror without flinching"],
                    "must_not_know": ["That Saturday's ensemble ballot will split 3-3 leaving Julian holding the tie-breaker"],
                    "nested_tom": ["Naomi believes Julian's instant candor proves he is genuinely ready to let go"],
                },
                "npc_greg": {
                    "knows": ["Diane Kessler served formal Multi-Employer Notice at 4:50 PM", "Victor Chen is returning beside Diane Monday at 11:00 AM with a revised offer"],
                    "falsely_believes": ["Victor Chen's Monday offer will still be an outright zero-residual flat buyout"],
                    "hides": ["Quiet anger watching the Broadway League tie union bargaining to Tony voter access"],
                    "must_not_know": ["That Victor Chen is bringing a dangerously tempting 36-month sunset residual compromise Monday"],
                    "nested_tom": ["Greg believes Priya Subramanian will spot the exact legal flaw in Diane's Multi-Employer notice Monday morning"],
                },
            },
            "cause_and_effect": "Beat 264 locked two live finalists -> Because Naomi calls out Julian's subtle Row Four tension right before departing for Chicago AND Diane Kessler serves a formal Multi-Employer Notice threatening Tony voter screenings, both Season 5 fronts tighten simultaneously -> Irreversible consequence: Monday's 11:00 AM mezzanine clash and Tuesday's formal Row Four Silence Bar become decisive.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_naomi",
                    "obvious_cliche_reaction": "Gives a tearful farewell hug saying she wishes she could stay on Broadway.",
                    "original_chosen_reaction": "Gives Julian a razor-sharp Chicago truth check about his thumbs locking on Beat 124's notebook, files her peer recommendation, and heads straight for her O'Hare cab with zero regret.",
                    "new_light_reframe": "Honors Naomi's complete Chicago autonomy while sharpening Julian's inner Season 5 arc.",
                    "voice_fingerprint_check": "Brisk, unsentimental Lake Michigan clarity belongs solely to Naomi Delgado.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp relief mixed with humbling honesty realizing Naomi spotted his two-second thumb lock from onstage.",
                    "whole_life_pressure": "Monday 11:00 AM brings Diane Kessler and Victor Chen back right as Finch's West 45th Street previews open.",
                    "sensory_perceptions": {
                        "sight": "Red-stamped Broadway League notice beside Naomi's worn Chicago duffel.",
                        "hearing": "Naomi's crisp voice naming the exact two seconds his pride twitched.",
                        "touch_and_kinesthetics": "Cool doorframe wood against one steady palm.",
                        "smell": "Cold West 44th Street dusk and stage coffee.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Beat 101 when Hannah Doyle laid her palm over his stitched notebook in Chelsea and stopped his old reflex cold."],
                    "emotions": {"surface_emotion": "sharpened_dual_front_resolve", "hidden_underlying_emotion": "deep_gratitude_for_peers_who_never_let_him_slide"},
                    "needs": ["Confront Diane Kessler and Victor Chen Monday at 11:00 AM and lock a formal Row Four Silence Bar Tuesday"],
                    "intentions": "Prepare Priya Subramanian and Martha for Monday morning's League confrontation.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_greg",
                    "entity_type": "human",
                    "unconscious_effects": "Disciplined Equity US fury at seeing Tony voter access used as a labor-bargaining club.",
                    "whole_life_pressure": "His daughter's Brooklyn college visit starts Sunday afternoon.",
                    "sensory_perceptions": {
                        "sight": "Red multi-employer stamp gleaming under warm green-room bulbs.",
                        "hearing": "Claire snapping over Diane Kessler swinging low.",
                        "touch_and_kinesthetics": "Battered yellow union clipboard tucked steady beneath his elbow.",
                        "smell": "Ink and wool coats.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 251 listening to Priya and Julian refuse Cavendish's corridor carve-out in London."],
                    "emotions": {"surface_emotion": "grave_union_steadiness", "hidden_underlying_emotion": "quiet_pride_seeing_julian_refuse_to_blink_at_midtown_threats"},
                    "needs": ["Coordinate Equity US antitrust counsel with Priya Subramanian before Monday 11:00 AM"],
                    "intentions": "Send Diane's notice straight to Equity US legal and London tonight.",
                    "internal_monologue": "Threatening Tony voter screening access to break a lawful union residual demand is walking straight into federal restraint-of-trade territory. Diane Kessler is playing with matches.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Acute box-office tension staring at St. Mark's 90.7% preview advance against Cortlandt Theatre's 94.8% buzz.",
                    "whole_life_pressure": "St. Mark's spring operating line sits seven-tenths above Clause Four's automatic fee freeze.",
                    "sensory_perceptions": {"sight": "Ticketmaster advance column glowing 90.7% beside Cortlandt's 94.8% trade flash.", "hearing": "Saturday traffic rolling past West 44th Street.", "touch_and_kinesthetics": "Cold coffee cup gripped between dry fingers.", "smell": "Old ledgers and radiator dust.", "taste": "Lukewarm coffee."},
                    "triggered_memories": ["Beat 217 watching Clause Four freeze her fees to zero when St. Mark slipped to 89.8%."],
                    "emotions": {"surface_emotion": "taut_commercial_vigilance", "hidden_underlying_emotion": "real_temptation_to_hear_victor_chens_revised_monday_offer"},
                    "needs": ["Keep St. Mark above 90.0% entering Homecoming Preview Week One"],
                    "intentions": "Walk into Monday 11:00 AM determined to hear every dollar Victor Chen puts on walnut.",
                    "internal_monologue": "Ninety-point-seven percent against Alistair's ninety-four-point-eight across the alley. If Victor Chen brings real residuals Monday instead of a flat buyout, I am making everybody listen.",
                    "offscreen_activity": "Audits St. Mark's Homecoming preview advance sheets in her office and confirms Victor Chen's 11:00 AM Monday return.",
                },
            ],
        },
        "screenplay_beat": {"script": script265},
        "player_handoff": {
            "active_dilemma": "Monday morning at 11:00 AM, Alistair Finch's Hargrave opens West 45th Street previews at 94.8% while St. Mark sits at 90.7%, and Diane Kessler returns beside Victor Chen carrying a sleek new 36-month residual compromise.",
            "prompt": "Advance to Monday morning, March 6, 2028 at 11:00 AM EST in St. Mark's mezzanine lounge to face Victor Chen's 36-month residual gambit and Martha's Clause Four pressure.",
        },
    }

    # =========================================================================
    # BEAT 266: Mon Mar 6, 2028 - 16:00:00Z (+41h45m; 11:00 AM EST / 4:00 PM GMT)
    # St. Mark Mezzanine Lounge.
    # Alistair Finch's Hargrave opens Broadway previews tonight on West 45th
    # Street at 94.8% advance while St. Mark Homecoming preview advance sits
    # at 90.7% (0.7% above Clause Four's 90.0% cliff!).
    # Victor Chen & Diane Kessler return with a dangerously smart revised offer:
    # $400,000 WITH real streaming residuals - CAPPED AT 36 MONTHS (zero perpetual
    # tail!) - IF St. Mark drops its push to make perpetual Clean-Glass an
    # Equity US Broadway template AND accepts Helen Brennan's 2-Lead/3-Featured
    # split to calm commercial investors!
    # Martha presses hard to test the 36-month bridge; Priya Subramanian (live
    # on video from London beside Gareth Price) & Greg expose the trap: a
    # 36-month sunset cuts actors off right when streaming libraries turn pure
    # profit! Julian rejects the sunset trap cleanly and counters with a public
    # March 8 Charter Anniversary Open-Ledger Preview putting both streets in daylight.
    # =========================================================================
    p266 = (
        "Forty-one hours and forty-five minutes later on Monday morning, March 6, at eleven o'clock EST around St. Mark's walnut mezzanine table, "
        "hours before Alistair Finch's Hargrave opens Broadway previews across the alley at ninety-four-point-eight percent while our own Homecoming "
        "preview advance sits at a razor-thin ninety-point-seven percent, seven-tenths above Clause Four's fee-freeze line, I sit beside Simone, "
        "Imogen Adeyemi, Daniel, Martha Rosen, and Greg Okafor with Priya Subramanian and Gareth Price live on video from London facing Diane Kessler "
        "and Victor Chen. Listening calmly as Victor unveils a far craftier revised gambit, four hundred thousand dollars WITH Equity US streaming "
        "residuals strictly capped at thirty-six months IF St. Mark drops perpetual Clean-Glass as a Broadway template AND accepts a two-above, "
        "three-below Tony billing split so Diane withdraws Saturday's voter-screening notice, I watch Martha push hard to consider thirty-six months "
        "before Priya and Greg expose the math: a three-year sunset severs actors and stage management right when global streaming libraries turn pure profit. "
        "Keeping my voice dead steady across walnut and glass without mocking Martha's ninety-point-seven-percent stress, I shut the thirty-six-month trap cold: "
        "\"Clever revision, Victor: wrap a three-year sunset around a four-hundred-thousand-dollar check so it looks reasonable to a worried producer sitting "
        "seven-tenths above Clause Four. Hear Priya's arithmetic clean, Martha: stage streaming prints do not burn out in thirty-six months; they earn steady "
        "library cash for twenty years, which is literally why Alistair Finch declined Victor's flat buyout across the alley last week! "
        "We do NOT trade perpetual Equity US residuals OR demote Imogen, Hannah, and Callum into Featured slots to buy our way back onto League voter screens, Diane. "
        "Keep your Multi-Employer Notice live if you want a federal restraint-of-trade headline, because Wednesday March eighth marks our Co-Op Charter's "
        "exact one-year anniversary, and we are posting every audited dollar of St. Mark's open ledger straight into Nadia Osei's column.\""
    )

    script266 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - MORNING",
        "",
        "11:00 AM EST / 4:00 PM GMT. Cortlandt's 94.8% preview trade sheet lies beside St. Mark's 90.7% advance ledger. Victor Chen and Diane Kessler face Julian, Martha, Greg, Simone, Imogen, and Daniel with Priya and Gareth live on screen.",
        "",
        "VICTOR",
        f"""Zero flat buyout today, Greg and Julian; Hudson Stream listened. Four hundred thousand dollars upfront PLUS genuine Equity US streaming residuals across all five leads and stage management, capped cleanly at thirty-six months! One straightforward commercial condition: St. Mark drops perpetual Clean-Glass as a Broadway League template and lets Helen Brennan place two leads above and three Featured so commercial investors breathe again! {sc("M", "person_or_agent", "npc_victor_chen", 25, {"location": "loc_st_mark_mezzanine", "emotional": "sharp_commercial_gambit -> sleek_sunset_compromise"}, "Victor Chen offered $400K with 36-month sunset residuals tied to abandoning perpetual Clean-Glass and 5-lead parity")}""",
        "",
        "DIANE",
        "Sign Victor's thirty-six-month compromise before Wednesday noon, Martha, and the Broadway League withdraws Saturday's Multi-Employer Notice immediately with full Tony voter screening access restored.",
        "",
        "MARTHA",
        "Hold on, everybody! Alistair Finch opens West Forty-Fifth Street tonight at ninety-four-point-eight percent while St. Mark sits at ninety-point-seven, seven-tenths above Clause Four! Three full years of real union residuals plus four hundred grand is NOT a flat buyout, Julian!",
        "",
        "PRIYA (ON SCREEN)",
        "Look straight at year four through year twenty, Martha! Theatrical captures earn seventy percent of their streaming lifetime AFTER month thirty-six! A thirty-six-month sunset pays actors pennies during initial rollout, then hands Hudson Stream perpetual global ownership for free!",
        "",
        "GREG",
        "And notice Diane tying official Tony voter screening access straight to waiving perpetual union bargaining: Equity US legal already drafted a federal Sherman Act inquiry if that notice stays live past Wednesday!",
        "",
        "IMOGEN",
        "Plus read the second half of Victor's sentence again, Martha: he STILL wants three of us shoved below the title to calm commercial investors! Not happening!",
        "",
        "JULIAN",
        f"""Clever revision, Victor: wrap a three-year sunset around a four-hundred-thousand-dollar check so it looks reasonable to a worried producer sitting seven-tenths above Clause Four. Hear Priya's arithmetic clean, Martha: stage streaming prints do not burn out in thirty-six months; they earn steady library cash for twenty years, which is literally why Alistair Finch declined Victor's flat buyout across the alley last week! We do NOT trade perpetual Equity US residuals OR demote Imogen, Hannah, and Callum into Featured slots to buy our way back onto League voter screens, Diane. Keep your Multi-Employer Notice live if you want a federal restraint-of-trade headline, because Wednesday March eighth marks our Co-Op Charter's exact one-year anniversary, and we are posting every audited dollar of St. Mark's open ledger straight into Nadia Osei's column. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_st_mark_mezzanine", "emotional": "sharpened_dual_front_resolve -> razor_open_ledger_defiance"}, "Julian exposed and rejected Victor Chen's 36-month sunset trap and invoked the March 8 Charter anniversary")}""",
        "",
        "Diane freezes one sharp half-second at Alistair Finch's name before snapping her red folder closed coldly.",
        "",
        "DIANE",
        "Alistair declined Hudson Stream's flat buyout last week without informing the League? Fascinating. Enjoy ninety-point-seven percent against Cortlandt tonight, Julian; I have a phone call to make across Shubert Alley.",
    ])

    beat266 = {
        "turn_metadata": {
            "beat_id": 266,
            "scene_title": "West 45th Street's First Preview & The League Squeeze",
            "location_id": "loc_st_mark_mezzanine",
            "in_world_timestamp": "2028-03-06T16:00:00Z",
            "in_world_day_label": "Monday, Mar 6, 2028 - 11:00 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "41 hours 45 minutes",
            "calendar_check": "Advances monotonically +41h45m from Beat 265 (2028-03-04T22:15:00Z) to Mon Mar 6, 2028 16:00:00Z (11:00 AM EST / 4:00 PM GMT).",
            "why_cut_here": "Cuts cleanly as Julian's truthful mention of Alistair Finch rejecting Victor's buyout cracks Diane Kessler's assumption of Broadway League unity, sending her straight across Shubert Alley.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Victor Chen and Diane Kessler want to lure St. Mark into a 36-month residual sunset and 2/3 Tony billing split using 90.7% box-office anxiety as leverage",
                    "what_if_they_fail": "St. Mark rejects the sunset trap AND exposes a hidden fracture between the Broadway League and Alistair Finch on West 45th Street",
                    "why_now": "Finch opens West 45th Street previews tonight at 94.8% while St. Mark sits 0.7% above Clause Four",
                },
                "value_charge_flip": "league_unity: monolithic_wall -> cracked_over_alistair_finch_dissent",
                "active_opposition_and_clock": "90.7% St. Mark vs. 94.8% Cortlandt preview clash + 36-month sunset wedge + Wed Mar 8 Co-Op Charter 1-year anniversary",
                "someone_behaves_badly": None,
            },
            "core_problem": "Commercial streaming syndicates rarely ask directly for zero rights anymore; they offer plausible 36-month compromises designed to strip long-tail ownership quietly.",
            "pressure_and_dilemma": "Turn down $400,000 and immediate Tony voter clearance at 90.7% advance to preserve perpetual US residuals and five-lead equal billing.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Work-hour negotiation; Simone stands steady beside Imogen and Julian."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "90.7% advance sits 0.7% above Clause Four's automatic freeze; exact 1-year anniversary hits Wednesday March 8."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Imogen immediately catches Victor Chen still bundling Featured demotion inside his 36-month offer."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Priya and Greg dismantle the 36-month sunset; Julian accidentally exposes Alistair Finch's private buyout refusal to Diane Kessler."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Tomorrow morning locks the formal blind-floor trial terms for Devon Brooks and Nadia Patel."},
                {"trigger_id": "trg_broadway_five_lead_tony_eligibility_gate", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "npc_helen_brennan", "npc_diane_kessler"], "interaction_or_collision": "Day 6 of 21-day gate; Greg warns Diane of federal Sherman Act exposure over Tony voter screening retaliation."},
            ],
            "who_knows_what": {
                "npc_diane_kessler": {
                    "knows": ["St. Mark rejected Victor Chen's $400K 36-month sunset compromise", "Equity US prepared a federal Sherman Act inquiry over Tony voter screening exclusion", "Alistair Finch privately turned down Victor Chen's flat buyout last week without telling the League"],
                    "falsely_believes": ["She can pressure Alistair Finch into signing a formal 32-theatre Commercial Streaming Lockout Pledge by Monday"],
                    "hides": ["Sharp alarm realizing London's Clean-Glass profit math already infected a major West 45th Street producer"],
                    "must_not_know": ["That Alistair Finch will hold her Lockout Pledge unsigned as his own commercial leverage over both sides"],
                    "nested_tom": ["Diane believes accelerating Helen Brennan's joint hearing to Monday March 13 will hit St. Mark while box office stays razor-thin"],
                },
                "npc_martha": {
                    "knows": ["St. Mark sits at 90.7% against Finch's 94.8%", "70% of stage streaming revenue arrives after month 36", "Julian announced an open-ledger March 8 Charter Anniversary press push"],
                    "falsely_believes": ["Nadia Osei's column will lift St. Mark comfortably past 93% by Sunday"],
                    "hides": ["Dry relief after Priya exposed the year-four profit cliff inside Victor's contract"],
                    "must_not_know": ["That Homecoming Preview Week One will scrape 90.2% against Finch's 96.1% next Monday"],
                    "nested_tom": ["Martha believes Diane Kessler looked genuinely rattled hearing Alistair Finch rejected Victor Chen"],
                },
            },
            "cause_and_effect": "Beat 265 delivered Diane's Multi-Employer Notice -> Because Priya exposes Victor Chen's 36-month sunset cliff and Julian notes Finch's own buyout refusal, St. Mark kills the compromise while fracturing Broadway League unity -> Irreversible consequence: Diane escalates toward a 32-theatre Commercial Streaming Lockout Pledge and pushes Helen Brennan to move the joint hearing up to Monday March 13.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_victor_chen",
                    "obvious_cliche_reaction": "Storms out yelling about greedy actors.",
                    "original_chosen_reaction": "Pitches a genuinely seductive, industry-realistic 36-month residual sunset with $400,000 upfront that almost hooks Martha until Priya exposes the year-four library curve.",
                    "new_light_reframe": "Elevates Season 5's labor drama to authentic HBO prestige realism.",
                    "voice_fingerprint_check": "Polished, metric-fluent streaming executive logic belongs solely to Victor Chen.",
                },
                {
                    "character_id": "npc_diane_kessler",
                    "obvious_cliche_reaction": "Ignores Julian's remark about Alistair Finch completely.",
                    "original_chosen_reaction": "Catches Alistair's private buyout refusal immediately, freezes one sharp half-second, and announces she has a phone call to make across Shubert Alley.",
                    "new_light_reframe": "Links Season 4's unreformed Alistair Finch directly into Season 5's Broadway League power struggle.",
                    "voice_fingerprint_check": "Cold, razor-alert Midtown legal instincts belong uniquely to Diane Kessler.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp strategic satisfaction spotting Diane Kessler freeze when Alistair Finch's buyout refusal crossed the table.",
                    "whole_life_pressure": "Tomorrow morning at 10:30 AM locks the formal Row Four Silence Bar ahead of Wednesday and Thursday trials.",
                    "sensory_perceptions": {
                        "sight": "Diane Kessler's fingers pausing cold atop her red folder at Alistair's name.",
                        "hearing": "Priya's sharp London clarity dissecting year-four streaming curves across the speaker.",
                        "touch_and_kinesthetics": "Warm oak edge under calm forearms.",
                        "smell": "Black coffee and cold Midtown air.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Beat 252 watching Alistair relish how London's 3-0 judgment doubled his European print value."],
                    "emotions": {"surface_emotion": "razor_open_ledger_defiance", "hidden_underlying_emotion": "wary_respect_for_how_close_90_7_sits_to_clause_four"},
                    "needs": ["Lock Tuesday's Row Four Silence Bar cleanly and drive St. Mark's March 8 Charter Anniversary press push"],
                    "intentions": "Meet Daniel, Claire, Greg, and the five leads onstage tomorrow at 10:30 AM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_priya",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp legal focus translating UK appellate victory into real economic ammunition for Equity US.",
                    "whole_life_pressure": "Three UK West End broadcast contracts waiting on her London desk for 5:00 PM sign-off.",
                    "sensory_perceptions": {
                        "sight": "St. Mark's sunlit walnut table glowing across her London monitor.",
                        "hearing": "Martha's anxious 90.7% warning yielding instantly to year-four library math.",
                        "touch_and_kinesthetics": "Red pen resting neatly beside her tea cup.",
                        "smell": "London rain and black tea.",
                        "taste": "Hot Darjeeling.",
                    },
                    "triggered_memories": ["Beat 194 dissecting Thames Broadcast's Schedule Four buyout line by line."],
                    "emotions": {"surface_emotion": "forensic_union_command", "hidden_underlying_emotion": "warm_satisfaction_watching_greg_okafor_wield_sherman_act_teeth"},
                    "needs": ["Back Greg Okafor on federal restraint-of-trade parallels while keeping UK and US jurisdictions clean"],
                    "intentions": "Email Greg the exact UK cinema long-tail revenue tables before London midnight.",
                    "internal_monologue": "Thirty-six months is the oldest trick in streaming law: pay through launch hype, then own twenty years free. Glad Martha saw the cliff in time.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Restless midnight playwright urge to bounce two Act One page-42 cuts off the director he has trusted for sixteen months.",
                    "whole_life_pressure": "Finalizing the exact 12-page blind-floor trial packet (pages 40-51) for Devon Brooks and Nadia Patel.",
                    "sensory_perceptions": {"sight": "Yellow legal pad glowing under his Brooklyn desk lamp tonight.", "hearing": "Quiet radiator hiss.", "touch_and_kinesthetics": "Thumb hovering above Julian's text thread.", "smell": "Fresh pencil shavings.", "taste": "Cold seltzer."},
                    "triggered_memories": ["Beat 12 sharing four restored words on page sixty-five beside St. Mark's callboard."],
                    "emotions": {"surface_emotion": "wired_creative_restlessness", "hidden_underlying_emotion": "habitual_pull_to_check_with_julian_before_letting_go"},
                    "needs": ["Decide whether to leave page 42's two disputed lines untouched for both blind-floor trials"],
                    "intentions": "Send Julian a quick midnight text tonight asking his honest instinct on page 42, not realizing how sharply it tests the succession pact.",
                    "internal_monologue": "Sixteen months of fighting and building together, and suddenly I am not supposed to ask him whether two lines on page forty-two are dead weight. One quick text hurts nobody.",
                    "offscreen_activity": "Assembles the 12-page blind-floor trial script packet for Devon Brooks and Nadia Patel and later texts Julian at 11:48 PM about two lines on page 42.",
                },
            ],
        },
        "screenplay_beat": {"script": script266},
        "player_handoff": {
            "active_dilemma": "Diane Kessler left rattled over Alistair Finch's independence, tonight brings Daniel's tempting 11:48 PM text asking Julian's private opinion on page 42, and tomorrow at 10:30 AM the ensemble convenes to lock the blind-floor trial rules.",
            "prompt": "Advance to Tuesday morning, March 7, 2028 at 10:30 AM EST on St. Mark's Sitka spruce stage as Daniel admits his midnight text, Hannah snaps sharp, and Julian plants the formal Row Four Silence Bar.",
        },
    }

    # =========================================================================
    # BEAT 267: Tue Mar 7, 2028 - 15:30:00Z (+23h30m; 10:30 AM EST / 3:30 PM GMT)
    # St. Mark Mainstage (Sitka spruce over Beat 1 white spike tape).
    # All five leads, Daniel, Claire, and Greg Okafor lock the live blind-floor
    # directing trials for The Open House (pages 40-51): Devon Brooks tomorrow
    # Wed Mar 8 at 10 AM (Charter Anniversary!), Nadia Patel Thu Mar 9 at 10 AM,
    # open ensemble ballot Sat Mar 11!
    # FRICTION (someone_behaves_badly): Daniel admits sheepishly he texted Julian
    # at 11:48 PM last night asking about Devon cutting two lines on page 42;
    # Hannah Doyle snaps razor-sharp that ANY midnight sidebar breaks succession!
    # Julian turns his screen straight to Greg & Hannah showing ZERO reply sent,
    # and plants NEW TRIGGER #2: trg_open_house_peer_director_trial_window
    # (The Row Four Silence Bar - zero verbal notes, zero midnight texts, zero
    # debrief steering; one breach forfeits Julian's Co-Op voting seat on The
    # Open House automatically!).
    # =========================================================================
    p267 = (
        "Twenty-three hours and thirty minutes later on Tuesday morning, March 7, at ten-thirty AM EST on St. Mark's Sitka spruce deck "
        "over Beat One's worn white spike tape, I stand beside Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, "
        "and Equity US deputy Greg Okafor to lock the rules for our two blind-floor directing trials on pages forty through fifty-one of The Open House, "
        "Devon Brooks tomorrow morning right after our Co-Op Charter one-year anniversary check and Nadia Patel Thursday morning, ahead of Saturday's open ballot. "
        "When Daniel admits sheepishly aloud that old habit got the better of him at eleven-forty-eight last night and he texted me privately asking "
        "whether Devon's two-line cut on page forty-two was dead weight, and Hannah Doyle explodes across the spruce warning that one midnight text "
        "between playwright and founder poisons the entire succession, I lift my unlocked phone screen straight toward Greg, Hannah, and Claire "
        "showing zero reply sent and plant our iron Row Four Silence Bar straight into Equity US ink: "
        "\"Check the timestamp yourself, Hannah and Greg: Daniel's eleven-forty-eight text sits untouched with zero reply, zero read-receipt games, "
        "and zero midnight coaching. Thank you for admitting you sent it in daylight instead of hiding it, Daniel; sixteen months of building plays "
        "together makes old habits loud, which is why Naomi Delgado warned me Saturday that good intentions are not enough. "
        "Stamp our Open House Blind-Floor Trial and Row Four Silence Bar into Equity US minutes right now, Greg: across Devon Brooks's Wednesday trial, "
        "Nadia Patel's Thursday trial, and straight through Saturday's open ensemble ballot, I am barred completely from verbal notes, midnight texts, "
        "hallway sidebars, or debrief steering. One single covert nudge forfeits my Co-Op voting seat on The Open House automatically and permanently. "
        "Put both directors on the exact same twelve yellow pages and let the floor speak.\""
    )

    script267 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - MORNING",
        "",
        "10:30 AM EST / 3:30 PM GMT. Twelve clipped yellow pages (40-51 of 'THE OPEN HOUSE') sit on Claire's lectern over Ewan's Sitka spruce. Julian, Simone, Imogen, Rafael, Hannah, Callum, Daniel, Claire, and Greg circle Beat 1's white spike tape.",
        "",
        "CLAIRE",
        "Blind-floor trial schedule confirmed clean: identical twelve-page kitchen scene, pages forty through fifty-one, zero pre-trial briefing. Devon Brooks runs tomorrow Wednesday March eighth at ten-fifteen right after our Charter one-year check; Nadia Patel runs Thursday at ten AM sharp; open ballot Saturday morning.",
        "",
        "Daniel rubs the back of his neck beneath his glasses, glancing reluctantly from Hannah straight to Greg Okafor.",
        "",
        "DANIEL",
        "Wait a second before you stamp that sheet, Greg; owe everybody a clean confession. At eleven-forty-eight last night I texted Julian asking whether two lines Devon flagged on page forty-two really were dead weight. Old habit. Did not think until I hit send.",
        "",
        "Hannah spins sharp on her heel across the spruce, voice cutting like cold wire.",
        "",
        "HANNAH",
        "Eleven-forty-eight at night?! Are you out of your mind, Daniel?! One back-channel text between playwright and founder turns our entire succession into polite theatre! What did you text him back, Julian?!",
        "",
        "Julian holds his unlocked phone screen calmly out toward Hannah, Greg, and Claire: Daniel's 11:48 PM bubble sitting completely unanswered.",
        "",
        "GREG",
        "Verified on screen at ten-thirty-four AM: zero reply sent, zero calls logged. Clean boundary held by the founder, Hannah.",
        "",
        "JULIAN",
        f"""Check the timestamp yourself, Hannah and Greg: Daniel's eleven-forty-eight text sits untouched with zero reply, zero read-receipt games, and zero midnight coaching. Thank you for admitting you sent it in daylight instead of hiding it, Daniel; sixteen months of building plays together makes old habits loud, which is why Naomi Delgado warned me Saturday that good intentions are not enough. Stamp our Open House Blind-Floor Trial and Row Four Silence Bar into Equity US minutes right now, Greg: across Devon Brooks's Wednesday trial, Nadia Patel's Thursday trial, and straight through Saturday's open ensemble ballot, I am barred completely from verbal notes, midnight texts, hallway sidebars, or debrief steering. One single covert nudge forfeits my Co-Op voting seat on The Open House automatically and permanently. Put both directors on the exact same twelve yellow pages and let the floor speak. {sc("N", "rule_or_effect", "trg_open_house_peer_director_trial_window", 75, {"name": "The Open House Blind-Floor Director Trial & Row Four Silence Bar", "activation_status": "active", "condition": "Governs Devon Brooks's Wed Mar 8 and Nadia Patel's Thu Mar 9 live blind-floor directing trials on pages 40-51 of The Open House through Saturday Mar 11's open ensemble ballot: enforces an absolute Row Four Silence Bar forbidding Julian Kaczmarek from any verbal note, midnight text reply, eye-signal, hallway sidebar, or debrief steering, with automatic permanent forfeiture of his Co-Op voting seat on The Open House upon a single breach.", "exceptions": ["Formal physical stage safety hold invoked by Production Stage Manager Claire"], "hard_invariants": ["Guarantees the ensemble elects The Open House's peer director wholly free of founder coercion or lineage favoritism"], "intensity_driver": "daniel_midnight_text_confession_and_two_finalist_blind_trials", "cooldown_or_timer_hours": 102.0}, "Julian and Greg planted the Row Four Silence Bar governing both blind-floor trials and Saturday's open ballot", trigger_id="trg_open_house_peer_director_trial_window", targets=["pc_julian", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_devon_brooks", "npc_nadia_patel", "npc_claire", "npc_greg"])}""",
        "",
        "Hannah exhales slowly, the fierce flash in her blue eyes easing into dry, unmistakable respect.",
        "",
        "HANNAH",
        "Fair play, Julian; you actually left him on read and bolted the lock yourself. Keep your thumbs off your phone tonight, Daniel!",
        "",
        "SIMONE",
        "Tomorrow marks one exact year since we signed the Co-Op Charter, everybody. Ten AM sharp, then Devon Brooks takes the wood.",
    ])

    beat267 = {
        "turn_metadata": {
            "beat_id": 267,
            "scene_title": "The Row Four Silence Bar",
            "location_id": "loc_st_mark_stage",
            "in_world_timestamp": "2028-03-07T15:30:00Z",
            "in_world_day_label": "Tuesday, Mar 7, 2028 - 10:30 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "23 hours 30 minutes",
            "calendar_check": "Advances monotonically +23h30m from Beat 266 (2028-03-06T16:00:00Z) to Tue Mar 7, 2028 15:30:00Z (10:30 AM EST / 3:30 PM GMT).",
            "why_cut_here": "Cuts cleanly after Julian proves he never replied to Daniel's 11:48 PM text and plants trg_open_house_peer_director_trial_window (the iron Row Four Silence Bar) governing both trials and Saturday's ballot.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah and the ensemble want airtight assurance that founder-playwright habit will not taint the blind trials, and Julian wants to prove his self-restraint under enforceable Equity teeth",
                    "what_if_they_fail": "Secret midnight back-channels discredit the entire succession crucible before Devon or Nadia even steps onstage",
                    "why_now": "Twenty-four hours before Trial One opens on Beat 126's exact one-year Co-Op Charter anniversary",
                },
                "value_charge_flip": "succession_trust: jarred_by_midnight_habit -> bolted_by_iron_silence_bar",
                "active_opposition_and_clock": "Habitual founder-playwright dependency + Wed Mar 8 Trial One & Charter Anniversary + Thu Mar 9 Trial Two + Sat Mar 11 Ballot",
                "someone_behaves_badly": "Daniel lapses into old habit by texting Julian at 11:48 PM about Devon's page-42 cuts, triggering an instant, razor-sharp public blast from Hannah Doyle.",
            },
            "core_problem": "Even after bad faith dies, honest sixteen-month creative intimacy between a playwright and founder can quietly subvert peer succession unless formally walled off.",
            "pressure_and_dilemma": "Bind himself legally to complete Row Four silence through Saturday's ballot at the cost of his voting seat if he slips once.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Simone watches Julian turn his unanswered screen outward cleanly; Grove Street waits tonight."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Exact 1-year anniversary arrives tomorrow at 10:00 AM EST / 3:00 PM GMT."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "active_latent", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads will perform identical 12-page blind trials under Devon and Nadia."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Alistair Finch's West 45th Street preview opened strong last night while St. Mark preps its own first Homecoming preview."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Operationalized cleanly into trg_open_house_peer_director_trial_window following Daniel's midnight text confession."},
                {"trigger_id": "trg_broadway_five_lead_tony_eligibility_gate", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "npc_helen_brennan", "npc_diane_kessler"], "interaction_or_collision": "Day 7 of 21-day gate; Diane Kessler working behind the scenes with Helen Brennan and West 45th Street."},
                {"trigger_id": "trg_open_house_peer_director_trial_window", "status": "firing", "targets": ["pc_julian", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_devon_brooks", "npc_nadia_patel", "npc_claire", "npc_greg"], "interaction_or_collision": "Planted live in Equity US minutes enforcing absolute Row Four silence through Saturday's open ballot."},
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Daniel texted Julian at 11:48 PM about page 42", "Julian sent zero reply and voluntarily locked the Row Four Silence Bar into Equity US ink"],
                    "falsely_believes": ["Sitting muted in Row Four will feel relatively routine for Julian after Edinburgh and South Bank tech"],
                    "hides": ["Genuine sharp pride watching Julian police himself before she even finished shouting"],
                    "must_not_know": ["How fiercely Devon Brooks challenging Simone directly onstage tomorrow will test Julian's silent restraint"],
                    "nested_tom": ["Hannah believes Daniel will actually respect the Silence Bar now that she called him out in public"],
                },
                "npc_daniel": {
                    "knows": ["Julian never answered his 11:48 PM text", "Both Devon and Nadia receive the exact same 12-page packet (pages 40-51)"],
                    "falsely_believes": ["Both directors will ask his permission before rearranging his stage rhythms"],
                    "hides": ["Sheepish gratitude that Julian did not humiliate him over the midnight text"],
                    "must_not_know": ["That Devon Brooks is going to shove Callum's chair two feet off-axis tomorrow morning within five minutes"],
                    "nested_tom": ["Daniel believes Hannah's sharp blast reminded the whole room how serious Saturday's ballot actually is"],
                },
            },
            "cause_and_effect": "Beat 265 saw Naomi warn Julian to police subtle succession reflexes -> Because Daniel lapses into an 11:48 PM text and Julian leaves it unanswered while planting trg_open_house_peer_director_trial_window, both live blind trials enter Equity US record under an iron Row Four Silence Bar -> Irreversible consequence: Julian enters tomorrow's Charter Anniversary and Trial One legally bound to total silence.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Hides the midnight text and pretends he never doubted Devon's notes.",
                    "original_chosen_reaction": "Confesses the 11:48 PM text sheepishly in daylight right before Greg stamps the sheet, taking Hannah's sharp volley honestly.",
                    "new_light_reframe": "Shows authentic human fallibility and earned trust across five seasons.",
                    "voice_fingerprint_check": "Wry, reluctant, ink-and-habit candor belongs solely to Daniel.",
                },
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Smiles indulgently at Daniel's late-night friendship with Julian.",
                    "original_chosen_reaction": "Turns sharp on her heel and demands Julian's screen right in front of Equity US before softening into crisp respect.",
                    "new_light_reframe": "Keeps real peer accountability razor-sharp so the Co-Op never turns cozy.",
                    "voice_fingerprint_check": "Instant, unsentimental Dublin-Chelsea fire belongs uniquely to Hannah Doyle.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, steadying pride realizing he did not even feel tempted to tap back a clever reply at 11:48 PM.",
                    "whole_life_pressure": "Eve of Beat 126's one-year Charter Anniversary and Devon Brooks taking Beat 1's white spike tape tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Twelve fresh yellow pages clipped cleanly atop Claire's lectern.",
                        "hearing": "Hannah's fierce challenge cooling cleanly into dry respect.",
                        "touch_and_kinesthetics": "Cool glass of his unanswered phone slipping cleanly back into his pocket.",
                        "smell": "Sitka spruce and faint Manhattan rain.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 48 unplugging the XLR god-mic cable cleanly in front of Martha and locking it in Claire's flight case."],
                    "emotions": {"surface_emotion": "austere_self_governed_clarity", "hidden_underlying_emotion": "quiet_vulnerability_facing_tomorrow_morning_muted_in_row_four"},
                    "needs": ["Honor the Row Four Silence Bar completely and meet Simone unarmored on Grove Street tonight"],
                    "intentions": "Go home to Grove Street tonight and speak plainly before tomorrow's Charter Anniversary.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Tender, sharp awareness of how quiet Julian looked locking away his own voice right before watching another man direct her tomorrow.",
                    "whole_life_pressure": "Memorizing pages 40-51 of The Open House cleanly while preparing for Homecoming Preview Week One.",
                    "sensory_perceptions": {
                        "sight": "Julian's dark eyes calm above the unanswered phone screen.",
                        "hearing": "Greg's pen scratching firmly across the Row Four Silence Bar.",
                        "touch_and_kinesthetics": "Warm yellow script pages tucked steady beneath her arm.",
                        "smell": "Pine boards and winter air.",
                        "taste": "Warm tea.",
                    },
                    "triggered_memories": ["Beat 260 on Leap Night when Julian admitted his hands ached reading Daniel's pages."],
                    "emotions": {"surface_emotion": "collected_ensemble_steadiness", "hidden_underlying_emotion": "deep_love_wanting_to_hold_him_unarmored_tonight"},
                    "needs": ["Give Julian one wholly unarmored Grove Street night before Devon Brooks takes the stage tomorrow"],
                    "intentions": "Leave all twelve yellow pages at St. Mark tonight so Grove Street stays pure sanctuary.",
                    "internal_monologue": "He bolted the silence bar onto himself without waiting for Hannah to ask. Tonight those twelve yellow pages stay locked at Forty-Fourth Street.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Cool, calculating satisfaction after Cortlandt's Monday preview drew roaring buzz while Diane Kessler rang his private line twice in icy fury.",
                    "whole_life_pressure": "Weighing Diane Kessler's newly emailed 32-theatre Commercial Streaming Lockout Pledge on his Manhattan hotel desk.",
                    "sensory_perceptions": {"sight": "Cortlandt's 95% preview wrap lying straight beside Diane Kessler's unsigned Broadway League Lockout Pledge.", "hearing": "Midtown night rain tapping hotel glass.", "touch_and_kinesthetics": "Heavy gold fountain pen resting capped beside the pledge.", "smell": "Cedar and dry Scotch.", "taste": "Single malt."},
                    "triggered_memories": ["Beat 252 telling Julian on the Strand steps that New York next spring would be awfully lively."],
                    "emotions": {"surface_emotion": "urbane_predatory_calm", "hidden_underlying_emotion": "amused_pleasure_holding_the_casting_vote_between_league_and_julian"},
                    "needs": ["Keep his Lockout Pledge unsigned until he sees whether St. Mark's five leads crack under Monday's Tony hearing"],
                    "intentions": "Keep Diane Kessler waiting while watching Cortlandt's box office climb toward 96%.",
                    "internal_monologue": "Diane wants my ink on a thirty-two-theatre streaming lockout by Monday because Julian told her I rejected Victor Chen. Why rush when holding an unsigned page makes both sides sweat?",
                    "offscreen_activity": "Reads Diane Kessler's 32-theatre Commercial Streaming Lockout Pledge in his Manhattan suite and deliberately leaves it unsigned.",
                },
            ],
        },
        "screenplay_beat": {"script": script267},
        "player_handoff": {
            "active_dilemma": "Tomorrow morning marks the exact one-year anniversary of Beat 126's Transatlantic Co-Op Charter AND Trial One as Devon Brooks steps onto Beat 1's white spike tape while Julian sits legally muted in Row Four.",
            "prompt": "Advance to Tuesday night, March 7, 2028 at 10:20 PM EST on Grove Street under trg_offstage_parity_vow before tomorrow's Charter Anniversary and blind-floor trials begin.",
        },
    }

    # =========================================================================
    # BEAT 268: Wed Mar 8, 2028 - 03:20:00Z (+11h50m; Tue Mar 7, 2028 10:20 PM EST)
    # Simone's West Village Walk-Up, Grove Street.
    # EARNED CONSENTING ADULT INTIMACY #2 (50% non-graphic soft-erotic / 50% FADE TO BLACK)
    # under trg_offstage_parity_vow!
    # Eve of Beat 126's exact 1-year Co-Op Charter Anniversary (Mar 8, 2027 -> Mar 8, 2028)
    # AND 12 hours before Devon Brooks steps onto Beat 1's white spike tape to direct
    # Simone and the ensemble while Julian sits muted under the Row Four Silence Bar.
    # Both phones dark beside Beat 64's brass key in the stoneware dish.
    # Julian speaks the deepest Season 1->5 psychological truth: facing Lindholm or
    # Cavendish was simpler than sitting muted tomorrow morning and discovering who he
    # is worth loving when nobody needs him at the center of the floor.
    # =========================================================================
    p268 = (
        "Eleven hours and fifty minutes later on Tuesday night, March 7, at ten-twenty PM EST inside Simone's quiet fourth-floor Grove Street walk-up, "
        "twelve hours before our Co-Op Charter's exact one-year anniversary and Devon Brooks stepping onto Beat One's white spike tape while I sit legally "
        "muted under the Row Four Silence Bar, I set both powered-off phones cleanly beside Beat Sixty-Four's brass key in the stoneware dish "
        "under one low amber lamp. Crossing worn oak floorboards toward the tall window where Simone waits in a soft ivory silk slip dress "
        "with her dark hair unpinned across her shoulder, I let the deepest Season One through Five armor drop completely away under our Offstage Parity Rule: "
        "\"Both phones dark beside Beat Sixty-Four's key, zero scripts past that deadbolt, and one full year tomorrow since we signed our Charter in Sloane Square. "
        "Take the deepest truth left in my chest before I kiss you, Simone: fighting Arthur Lindholm, Alistair Finch, and Martin Cavendish was strangely simple "
        "because a battle always tells a man where to stand. Sitting muted in Row Four tomorrow watching Devon Brooks direct you on Beat One's white spike tape "
        "strips away the last disguise I ever wore: finding out whether I am still someone worth loving when nobody in the room needs me at the center of the floor. "
        "Step out of that window light and stay close to me all night.\""
    )

    script268 = "\n".join([
        "INT. SIMONE'S GROVE STREET WALK-UP - NIGHT",
        "",
        "10:20 PM EST / 3:20 AM GMT (Wed Mar 8). Cold March rain beads tall West Village panes. One amber lamp warms Beat 64's brass key in the stoneware dish beside two dark phones. Simone turns from the sill in a soft ivory silk slip dress.",
        "",
        "JULIAN",
        f"""Both phones dark beside Beat Sixty-Four's key, zero scripts past that deadbolt, and one full year tomorrow since we signed our Charter in Sloane Square. Take the deepest truth left in my chest before I kiss you, Simone: fighting Arthur Lindholm, Alistair Finch, and Martin Cavendish was strangely simple because a battle always tells a man where to stand. Sitting muted in Row Four tomorrow watching Devon Brooks direct you on Beat One's white spike tape strips away the last disguise I ever wore: finding out whether I am still someone worth loving when nobody in the room needs me at the center of the floor. Step out of that window light and stay close to me all night. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_simone_apartment", "emotional": "austere_self_governed_clarity -> completely_unarmored_eve_of_trial_honesty"}, "Julian voiced his deepest Season 1-to-5 identity vulnerability cleanly under trg_offstage_parity_vow")}""",
        "",
        "Simone crosses the warm oak floorboards straight into his reach, dark eyes luminous as both warm palms rest gently along his cheekbones.",
        "",
        "SIMONE",
        f"""Look straight at me and hear the answer you never have to test again, Julian: I did not fall in love with the man standing at the center of the floor holding brass! I fell in love with the man who left Daniel's midnight text unanswered, locked his own microphone away, and walked into my kitchen telling the whole unadorned truth. Nobody in New York needs you to be indispensable to belong right here beside me. Kiss me slow. {sc("M", "person_or_agent", "npc_simone", 25, {"location": "loc_simone_apartment", "emotional": "luminous_grove_street_intimacy -> fierce_unhurried_devotion"}, "Simone answered Julian's deepest founder vulnerability with luminous consensual adult closeness")}""",
        "",
        "Her lips part warm beneath his deep, unhurried kiss as Julian's palms glide gently down smooth ivory silk along her waist and lower back, drawing her flush against his chest.",
        "",
        "SIMONE",
        "Stay slow right here, Julian. Let me feel your mouth warm along my neck and your hands steady on me while March rain taps the glass. Zero hurry tonight.",
        "",
        "His lips trace softly from the corner of her mouth along her heated jaw to the quiet pulse below her ear and across her smooth collarbone. Her fingertips slip open the buttons of his dark linen shirt, gliding warm over his chest as unhurried breath mingles close in the amber hush.",
        "",
        "SIMONE",
        "Right there. Keep your mouth warm along my throat and leave every trial and rulebook outside on Grove Street until sunrise wakes up. Come inside with me now.",
        "",
        "Warm palms ease the slender ivory silk strap softly off her shoulder, skin meeting heated skin without rush as she kisses him deep once more beside the bedroom arch and clicks the amber lamp dark.",
        "",
        "FADE TO BLACK.",
    ])

    beat268 = {
        "turn_metadata": {
            "beat_id": 268,
            "scene_title": "Grove Street Before the Charter Anniversary",
            "location_id": "loc_simone_apartment",
            "in_world_timestamp": "2028-03-08T03:20:00Z",
            "in_world_day_label": "Tuesday, Mar 7, 2028 - 10:20 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 50 minutes",
            "calendar_check": "Advances monotonically +11h50m from Beat 267 (2028-03-07T15:30:00Z) to 2028-03-08T03:20:00Z (Tue Mar 7, 2028 10:20 PM EST / Wed Mar 8 03:20 AM GMT).",
            "why_cut_here": "Executes crisp HBO fade-to-black after Julian names his deepest Season 1-5 identity wound under Beat 64's key and Simone anchors him cleanly ahead of Wednesday's Charter Anniversary and Trial One.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian needs to drop the last illusion of indispensability before tomorrow's Row Four Silence Bar, and Simone wants to show him unequivocally that he is loved without armor",
                    "what_if_they_fail": "Julian walks into Trial One secretly aching to prove he is still needed onstage",
                    "why_now": "Twelve hours before the Co-Op Charter's exact 1-year anniversary and Devon Brooks's live blind-floor trial",
                },
                "value_charge_flip": "self_worth: fear_of_obsolescence -> grounded_unconditional_parity",
                "active_opposition_and_clock": "Wed Mar 8 10:00 AM Charter Anniversary + Devon Brooks Trial One + Thu Mar 9 Nadia Patel Trial Two",
                "someone_behaves_badly": None,
            },
            "core_problem": "After five seasons of fighting external titans, Julian's final inner dragon is believing he only earns love by standing indispensable at the center of the floor.",
            "pressure_and_dilemma": "Risk total emotional nakedness under Offstage Parity right before surrendering his directing floor to another artist tomorrow morning.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "firing", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Fires cleanly at its deepest Season 5 emotional peak: zero armor, full consenting adult warmth."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Exact 1-year anniversary dawns in seven hours; locked outside the Grove Street deadbolt tonight."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Off-hours Grove Street sanctuary."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Both phones powered dark until Wednesday morning."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Julian confronts the deepest psychological cost of founder exit cleanly offstage."},
                {"trigger_id": "trg_broadway_five_lead_tony_eligibility_gate", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "npc_helen_brennan", "npc_diane_kessler"], "interaction_or_collision": "Day 7 complete; resumes Wednesday morning."},
                {"trigger_id": "trg_open_house_peer_director_trial_window", "status": "suppressed_by_context", "targets": ["pc_julian", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_devon_brooks", "npc_nadia_patel", "npc_claire", "npc_greg"], "interaction_or_collision": "Zero trial talk or script pages inside Grove Street; Row Four Silence Bar activates at 10:15 AM tomorrow."},
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": ["Julian's deepest remaining fear is whether he is worth loving when nobody needs him at the center of the floor", "Zero scripts crossed the Grove Street deadbolt tonight"],
                    "falsely_believes": ["Tomorrow's Trial One with Devon Brooks will feel smoothly collaborative onstage"],
                    "hides": ["Fierce tenderness knowing she is about to step onstage tomorrow morning free of needing to protect Julian's ego"],
                    "must_not_know": ["That Devon Brooks will sharply call her out onstage tomorrow the instant she glances toward Row Four"],
                    "nested_tom": ["Simone believes Julian speaking that truth tonight finally retired the last ghost of Beat 1's brass lighter"],
                },
            },
            "cause_and_effect": "Beat 267 bolted the Row Four Silence Bar -> Because Julian confronts his deepest fear of obsolescence cleanly under Beat 64's key and Simone anchors him in unarmored parity, he enters tomorrow's Charter Anniversary and Trial One emotionally whole -> Irreversible consequence: Julian is spiritually braced for Devon Brooks's blistering Trial One.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Promises Julian that no other director could ever match him.",
                    "original_chosen_reaction": "Cuts cleanly past indispensability, naming the exact concrete acts of restraint she loves him for and drawing him into unhurried closeness.",
                    "new_light_reframe": "Pays off five seasons of Beat 1->268 character evolution cleanly inside an intimate HBO sequence.",
                    "voice_fingerprint_check": "Luminous, direct, unsentimental adult warmth belongs solely to Simone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet liberation releasing the last trace of Beat 1's need to command a room to prove worth.",
                    "whole_life_pressure": "10:00 AM Charter 1-Year Anniversary check and 10:15 AM Trial One tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Beat 64's ordinary brass key gleaming softly inside the stoneware dish.",
                        "hearing": "March rain brushing West Village glass and Simone's steady voice.",
                        "touch_and_kinesthetics": "Warm silk gliding softly beneath steady hands.",
                        "smell": "Clean linen, rain, and cedar.",
                        "taste": "Warm lips in low amber light.",
                    },
                    "triggered_memories": ["Beat 1 clicking tarnished brass on white spike tape because he feared losing the room."],
                    "emotions": {"surface_emotion": "completely_unarmored_eve_of_trial_honesty", "hidden_underlying_emotion": "deep_settled_peace"},
                    "needs": ["Hold Simone close through March rain ahead of Wednesday morning"],
                    "intentions": "Switch the world off completely until dawn.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Profound stillness realizing Julian finally crossed the final internal threshold he started walking sixteen months ago.",
                    "whole_life_pressure": "Running Trial One live under Devon Brooks tomorrow at 10:15 AM.",
                    "sensory_perceptions": {
                        "sight": "Julian's eyes completely unguarded in soft amber glow.",
                        "hearing": "Quiet March rain on fire-escape iron.",
                        "touch_and_kinesthetics": "Warm mouth tracing slowly down her jaw and smooth collarbone.",
                        "smell": "Warm cotton and night rain.",
                        "taste": "Unhurried breath.",
                    },
                    "triggered_memories": ["Beat 13 demanding zero director armor inside an apartment door."],
                    "emotions": {"surface_emotion": "fierce_unhurried_devotion", "hidden_underlying_emotion": "radiant_certainty_in_their_shared_future"},
                    "needs": ["Anchor Julian cleanly inside their Grove Street quiet before morning"],
                    "intentions": "Draw him past the bedroom arch and click the lamp dark.",
                    "internal_monologue": "He named the very last ghost out loud and laid it down beside my brass key. Whatever Devon and Nadia do on that spruce tomorrow, we already won the hardest room.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_devon_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Electric kinetic focus plotting tomorrow's 10:15 AM blind trial in Fort Greene.",
                    "whole_life_pressure": "Catching the 8:45 AM C-train into Midtown tomorrow morning.",
                    "sensory_perceptions": {"sight": "Pages 40-51 of The Open House taped flat across his kitchen wall.", "hearing": "March rain ticking on Brooklyn glass.", "touch_and_kinesthetics": "Blue marker uncapped between quick fingers.", "smell": "Fresh ink and cold rain.", "taste": "Mint tea."},
                    "triggered_memories": ["Seeing Julian's silent Row Four discipline Friday morning."],
                    "emotions": {"surface_emotion": "sharp_creative_fire", "hidden_underlying_emotion": "determined_resolve_to_break_the_casts_row_four_reflex_live"},
                    "needs": ["Wake the entire room up in forty-five live minutes tomorrow morning"],
                    "intentions": "Shove Callum's chair off-axis immediately and refuse to let even Simone glance toward Row Four.",
                    "internal_monologue": "If Simone glances once toward Row Four tomorrow morning, I stop the room dead and break that reflex in public. That is the only way this play becomes theirs.",
                    "offscreen_activity": "Maps kinetic overlapping beats across pages 40-51 in Fort Greene ahead of Wednesday's 10:15 AM Trial One.",
                },
            ],
        },
        "screenplay_beat": {"script": script268},
        "player_handoff": {
            "active_dilemma": "Tomorrow morning at 10:00 AM marks the exact one-year anniversary of Beat 126's Transatlantic Co-Op Guild Charter, immediately followed by Devon Brooks taking Beat 1's white spike tape while Julian sits legally muted under the Row Four Silence Bar.",
            "prompt": "Cut past the fade-to-black to Wednesday morning, March 8, 2028 at 10:00 AM EST on St. Mark's stage for the Charter's one-year renewal check and Trial One under Devon Brooks.",
        },
    }

    return [(p265, beat265), (p266, beat266), (p267, beat267), (p268, beat268)]


def build_chunk_19_part_d() -> list[tuple[str, dict[str, Any]]]:
    """Beats 269-272: One Year of Open Ink & Trial One; Trial Two: Nadia Patel on White Spike Tape; The Open Ballot & The Empty Chair; Season 5 Act I Cliffhanger: Forty-Fourth vs. Forty-Fifth."""

    # =========================================================================
    # BEAT 269: Wed Mar 8, 2028 - 15:00:00Z (+11h40m; 10:00 AM EST / 3:00 PM GMT)
    # EXACT ONE-YEAR ANNIVERSARY OF BEAT 126'S TRANSATLANTIC CO-OP GUILD CHARTER!
    # St. Mark Mainstage (Sitka spruce over Beat 1 white spike tape).
    # FADE IN. Tessa Byrne, Sir Malcolm Aldridge, and Gareth Price join briefly
    # from Royal Court to certify Year One of the Charter completed spotless
    # (Schedule B intact, zero unpaid payroll, renewed into Year Two!).
    # Julian speaks cleanly ONLY at 10:00 AM to countersign Year Two before
    # Claire activates the Row Four Silence Bar at 10:15 AM and Devon Brooks
    # launches Trial One on pages 40-51 of The Open House!
    # FRICTION (someone_behaves_badly): Devon shoves Callum's chair two feet
    # off-axis, drives Rafael & Imogen into blistering overlapping fire, and
    # cuts sharply across Simone the instant she glances once toward Row Four:
    # "Stop checking Row Four, Simone! He is not directing this play!"
    # Julian stays completely silent and motionless in Row Four!
    # =========================================================================
    p269 = (
        "Cutting eleven hours and forty minutes past the fade-to-black into bright Wednesday morning, March 8, 2028 at ten o'clock EST, "
        "one exact year to the day since we signed our Transatlantic Co-Op Guild Charter in Sloane Square, I stand briefly beside Claire's lectern "
        "on Ewan MacAllister's Sitka spruce as Tessa Byrne, Sir Malcolm Aldridge, and Gareth Price appear live on screen from London beside Greg Okafor "
        "to certify Year One completed spotless with Schedule B intact, zero missed payroll, and Year Two renewed in daylight. "
        "Signing the Year Two renewal sheet cleanly right before Claire activates the Row Four Silence Bar at ten-fifteen sharp for Trial One "
        "under Devon Brooks, I speak my only words of the morning before taking my completely muted seat in Row Four: "
        "\"One full year since March eighth twenty-twenty-seven, Sir Malcolm, Tessa, and Gareth: open books across two oceans, zero billionaire buyouts, "
        "Schedule B intact, and Year Two of our Transatlantic Co-Op Guild Charter renewed cleanly in broad daylight. "
        "Now kill the monitor, Claire, and stamp my Row Four Silence Bar active at ten-fifteen sharp: zero notes, zero gestures, zero words from me "
        "until Saturday's ballot closes. The white spike tape and Daniel's twelve yellow pages belong completely to Devon Brooks and the five of you.\""
    )

    script269 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - MORNING",
        "",
        "FADE IN.",
        "",
        "10:00 AM EST / 3:00 PM GMT. Exact 1-year anniversary of Beat 126's Co-Op Charter. Sir Malcolm Aldridge, Tessa Byrne, and Gareth Price appear crisp on monitor from Royal Court as Julian signs beside Greg Okafor before Devon Brooks waits offstage with the cast.",
        "",
        "SIR MALCOLM (ON SCREEN)",
        f"""March eighth, twenty-twenty-eight: Year One of our Transatlantic Co-Op Guild Charter audited spotless! Schedule B zero-cross-subsidy walls held through the Court of Appeal, zero cast payroll ever lapsed, and Royal Court hereby renews Year Two cleanly! {sc("W", "group_or_faction", "grp_production_equity", 25, {"cohesion": "transatlantic_coop_guild_charter_renewed_spotless_into_year_two"}, "Both London and New York certified Year One of Beat 126's Co-Op Charter spotless on its exact 1-year anniversary")}""",
        "",
        "JULIAN",
        f"""One full year since March eighth twenty-twenty-seven, Sir Malcolm, Tessa, and Gareth: open books across two oceans, zero billionaire buyouts, Schedule B intact, and Year Two of our Transatlantic Co-Op Guild Charter renewed cleanly in broad daylight. Now kill the monitor, Claire, and stamp my Row Four Silence Bar active at ten-fifteen sharp: zero notes, zero gestures, zero words from me until Saturday's ballot closes. The white spike tape and Daniel's twelve yellow pages belong completely to Devon Brooks and the five of you. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_st_mark_stage", "emotional": "completely_unarmored_eve_of_trial_honesty -> absolute_row_four_stillness"}, "Julian renewed Year Two of the Charter and stepped cleanly into complete Row Four silence for Trial One")}""",
        "",
        "The monitor goes dark. Julian takes Row Four completely silent, hands flat on his knees. Claire clicks her stopwatch as Devon Brooks strides onto Ewan's spruce and shoves Callum's felt-padded chair two full feet off-axis.",
        "",
        "DEVON",
        f"""Ten-fifteen, clock running! Toss the museum stillness, everybody! Callum, angle that chair off center so nobody has a clean sightline! Rafael, hit Imogen's syllable BEFORE she finishes 'kitchen'! Drive page forty-two like the house is actually flooding! Go! {sc("M", "person_or_agent", "npc_devon_brooks", 25, {"location": "loc_st_mark_stage", "emotional": "sharp_creative_fire -> blistering_kinetic_command"}, "Devon Brooks dismantled Julian's stillness blocking immediately during Trial One")}""",
        "",
        "Rafael and Imogen tear into rapid-fire overlapping dialogue across the displaced chair. Mid-turn, Simone hesitates half a beat, eyes flicking involuntarily toward Row Four. Devon claps once sharply, stopping the floor cold.",
        "",
        "DEVON",
        "Stop! Freeze right there, Simone! You just glanced down at Row Four checking whether the old rhythm still worked! Stop checking Row Four, Simone! He is NOT directing this play! Look at Rafael's mouth, cut across his breath, and own the messy noise yourself! Again!",
        "",
        "Simone exhales one startled, bright laugh, shoulders dropping loose as she throws the next line dead across Rafael's shoulder with ferocious new speed. In Row Four, Julian sits wholly motionless, zero flicker, zero sound.",
        "",
        "DANIEL",
        "My God, Claire... Simone did not pause once, and page forty-two just caught fire like dry timber!",
        "",
        "CLAIRE",
        "Eleven o'clock sharp! Trial One complete, zero Row Four Silence Bar infractions logged! Nadia Patel takes the exact same twelve pages tomorrow morning at ten!",
    ])

    beat269 = {
        "turn_metadata": {
            "beat_id": 269,
            "scene_title": "One Year of Open Ink & Trial One",
            "location_id": "loc_st_mark_stage",
            "in_world_timestamp": "2028-03-08T15:00:00Z",
            "in_world_day_label": "Wednesday, Mar 8, 2028 - 10:00 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 40 minutes",
            "calendar_check": "Advances monotonically +11h40m from Beat 268 (2028-03-08T03:20:00Z) to Wed Mar 8, 2028 15:00:00Z (10:00 AM EST / 3:00 PM GMT) - exact 1-year anniversary of Beat 126's Transatlantic Co-Op Guild Charter (Mar 8, 2027).",
            "why_cut_here": "Cuts cleanly as Trial One ends with Simone electrified by Devon breaking her Row Four reflex while Julian passes the hardest test of his Silence Bar without moving a millimeter.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Devon Brooks wants to break the cast's unconscious Row Four reflex live onstage, while Julian must honor total silence watching another director unlock Simone in an entirely new way",
                    "what_if_they_fail": "Julian reacts from Row Four forfeiting his voting seat, OR the cast stays trapped in museum deference to his past style",
                    "why_now": "Exact 1-year Charter anniversary Wed Mar 8 launching Trial One under the Row Four Silence Bar",
                },
                "value_charge_flip": "row_four_gravity: lingering_reflex_on_simone -> shattered_cleanly_in_daylight",
                "active_opposition_and_clock": "Devon Brooks's fearless kinetic disruption + Row Four Silence Bar + Thu Mar 9 Trial Two under Nadia Patel",
                "someone_behaves_badly": "Devon Brooks claps sharply mid-scene and bluntly calls Simone out in front of the entire auditorium for glancing instinctively toward Row Four.",
            },
            "core_problem": "Even a deeply sovereign ensemble retains invisible muscle memory toward its founder until an outside director breaks that line live onstage.",
            "pressure_and_dilemma": "Sit wholly motionless watching another director ignite your partner and your playwright in an aesthetic opposite to your own without asserting a syllable of ownership.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Last night's Grove Street candor lets Julian watch Simone ignite under Devon with zero personal jealousy."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Exact 1-year anniversary (Mar 8, 2027 -> Mar 8, 2028): certified spotless by Sir Malcolm and renewed into Year Two."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads run Trial One together; Simone discovers a totally fresh kinetic pulse."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "March 8 anniversary open-ledger press push runs alongside Homecoming Preview Week One."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Devon shatters Row Four's lingering shadow live onstage while Julian stays completely still."},
                {"trigger_id": "trg_broadway_five_lead_tony_eligibility_gate", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "npc_helen_brennan", "npc_diane_kessler"], "interaction_or_collision": "Day 8 of 21-day gate; Helen Brennan preparing an accelerated hearing notice offscreen."},
                {"trigger_id": "trg_open_house_peer_director_trial_window", "status": "firing", "targets": ["pc_julian", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_devon_brooks", "npc_nadia_patel", "npc_claire", "npc_greg"], "interaction_or_collision": "Trial One completes spotless with zero Row Four Silence Bar violations."},
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": ["She instinctively glanced toward Row Four without even realizing it until Devon caught her live", "Breaking that reflex unlocked an electric new gear in Act One", "Julian did not twitch once in Row Four"],
                    "falsely_believes": ["Everyone else onstage felt the exact same decisive pull toward Devon Brooks"],
                    "hides": ["Startled realization that she might actually vote for Devon Brooks Saturday precisely because he broke her Row Four reflex"],
                    "must_not_know": ["How devastatingly Nadia Patel will balance noise and four-second silence tomorrow morning"],
                    "nested_tom": ["Simone believes Julian sitting wholly motionless while Devon shouted at her proves his Grove Street words last night were 100% real"],
                },
                "npc_devon_brooks": {
                    "knows": ["Calling out Simone's Row Four reflex broke the whole scene open", "Daniel and Rafael were visibly electrified", "Julian held absolute silence without a single gesture"],
                    "falsely_believes": ["Nadia Patel will run a noticeably quieter, safer trial tomorrow morning"],
                    "hides": ["Genuine startled respect for Julian Kaczmarek's iron stillness in Row Four"],
                    "must_not_know": ["That Nadia Patel is about to lock Hannah, Imogen, and Callum's three votes tomorrow morning"],
                    "nested_tom": ["Devon believes he just won Simone, Rafael, and Daniel cleanly"],
                },
            },
            "cause_and_effect": "Beat 268 grounded Julian emotionally on Grove Street -> Because Year Two of the Charter renews spotless and Devon Brooks shatters Simone's unconscious Row Four reflex live during Trial One while Julian stays totally motionless, Simone, Rafael, and Daniel are deeply hooked by Devon's vision -> Irreversible consequence: Nadia Patel walks into Trial Two tomorrow facing an electrified room.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_devon_brooks",
                    "obvious_cliche_reaction": "Politely lets Simone's glance toward Row Four slide to avoid embarrassing the star.",
                    "original_chosen_reaction": "Claps once sharply and stops the scene dead to call out Simone's unconscious Row Four glance in front of the whole house.",
                    "new_light_reframe": "Transforms Devon's boldness into the exact psychological reason Simone eventually casts her vote for him on Saturday.",
                    "voice_fingerprint_check": "Fearless, rapid-fire Brooklyn rehearsal-room bluntness belongs solely to Devon Brooks.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "One fleeting flash of pure electric thrill - not jealousy - watching Simone catch fire without needing a single cue from him.",
                    "whole_life_pressure": "Trial Two under Nadia Patel opens tomorrow at 10:00 AM.",
                    "sensory_perceptions": {
                        "sight": "Callum's sideways chair angled off-axis and Simone laughing bright mid-scene.",
                        "hearing": "Devon's sharp clap slicing through overlapping kitchen dialogue.",
                        "touch_and_kinesthetics": "Open palms resting flat and calm atop wool trousers in Row Four.",
                        "smell": "Sitka spruce and morning coffee.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 118 when Callum turned that same chair sideways in Chelsea and unlocked Winter Quarters."],
                    "emotions": {"surface_emotion": "absolute_row_four_stillness", "hidden_underlying_emotion": "quiet_exhilaration_watching_simone_break_free_of_his_shadow"},
                    "needs": ["Hold identical absolute silence through Nadia Patel's Trial Two tomorrow"],
                    "intentions": "Walk cleanly out the stage door without speaking a single debrief note to anyone.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Jolt of pure artistic awakening realizing she had carried an invisible Row Four tether without knowing it.",
                    "whole_life_pressure": "Evening Homecoming preview curtain at 8:00 PM tonight.",
                    "sensory_perceptions": {
                        "sight": "Julian sitting rock-still in Row Four with zero defensiveness on his face.",
                        "hearing": "Daniel's breathless laugh from the apron as page forty-two erupts.",
                        "touch_and_kinesthetics": "Warm adrenaline rushing through her shoulders as she steps past Rafael's shoulder.",
                        "smell": "Fresh spruce and warm stage lights.",
                        "taste": "Bright crisp breath.",
                    },
                    "triggered_memories": ["Beat 8 telling Daniel she never wanted to be rescued or steered onstage."],
                    "emotions": {"surface_emotion": "electrified_discovery", "hidden_underlying_emotion": "fierce_clarity_about_why_devon_matters_for_this_company"},
                    "needs": ["Give Nadia Patel the exact same open floor tomorrow morning before deciding Saturday"],
                    "intentions": "Rest her voice before tonight's Homecoming preview and test Nadia's kitchen split tomorrow at 10:00 AM.",
                    "internal_monologue": "I actually glanced at Row Four without even realizing I did it, and Devon snapped that wire in two seconds flat. Tomorrow Nadia gets my whole heart too, and then Saturday is going to be brutal.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helen_brennan",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp administrative urgency accelerating St. Mark's joint eligibility hearing to Monday March 13 under pressure from Diane Kessler and the Broadway League.",
                    "whole_life_pressure": "Thirty-six spring shows demanding final March eligibility clarity.",
                    "sensory_perceptions": {"sight": "Formal Monday March 13 Joint Hearing Summons printing warm off her Midtown desk.", "hearing": "Diane Kessler's crisp voice finishing a brief confirmation call.", "touch_and_kinesthetics": "Silver pen signing the expedited docket sheet.", "smell": "Ink and lemon tea.", "taste": "Warm tea."},
                    "triggered_memories": ["Reading Claire's remarkably tight 4-minute stage-time parity sheets from Beat 261."],
                    "emotions": {"surface_emotion": "austere_procedural_command", "hidden_underlying_emotion": "genuine_curiosity_seeing_how_five_equals_hold_under_audit"},
                    "needs": ["Serve St. Mark official notice tomorrow morning for Monday's accelerated joint hearing"],
                    "intentions": "Transmit the Monday March 13 Joint Hearing Summons to Martha Rosen and Greg Okafor tomorrow at 10:45 AM.",
                    "internal_monologue": "Diane Kessler wants this resolved before Broadway previews finish week one. Monday March thirteenth settles whether five equal leads survive our rulebook.",
                    "offscreen_activity": "Signs an expedited Joint Tony Eligibility & Broadway League Hearing notice set for Monday, March 13, 2028.",
                },
            ],
        },
        "screenplay_beat": {"script": script269},
        "player_handoff": {
            "active_dilemma": "Trial One under Devon Brooks electrified Simone, Rafael, and Daniel while Julian held absolute Row Four silence; tomorrow at 10:00 AM Nadia Patel steps onto the exact same twelve yellow pages.",
            "prompt": "Advance to Thursday morning, March 9, 2028 at 10:00 AM EST on St. Mark's stage as Nadia Patel launches Trial Two and twin shocks hit Claire's desk the moment the clock ends.",
        },
    }

    # =========================================================================
    # BEAT 270: Thu Mar 9, 2028 - 15:00:00Z (+24h00m; 10:00 AM EST / 3:00 PM GMT)
    # St. Mark Mainstage (Sitka spruce over Beat 1 white spike tape).
    # Julian speaks briefly ONLY at 10:00 AM before Trial Two begins to confirm
    # zero overnight Silence Bar breaches, then sits completely muted in Row Four.
    # Trial Two: NADIA PATEL (26) takes the exact same 12 yellow pages (40-51).
    # She splits the kitchen physically: Simone & Hannah collide fast along the
    # table edge while Imogen & Callum glide Callum's chair dead still for four
    # sudden, devastating seconds ONLY after the noise shatters!
    # Hannah, Imogen, and Callum light up completely; Daniel stares stunned!
    # The exact moment Claire calls Trial Two complete (zero Row Four infractions
    # across BOTH trials!), two shocks hit Claire's desk simultaneously:
    # (1) Alistair Finch caught wind of Nadia's St. Mark trial and summoned her
    #     back across Shubert Alley to Cortlandt Theatre at 12:30 PM;
    # (2) Helen Brennan accelerated the joint Tony Eligibility & Broadway League
    #     Hearing by eleven days straight to MONDAY MARCH 13!
    # =========================================================================
    p270 = (
        "Twenty-four hours later on Thursday morning, March 9, at ten o'clock EST back on St. Mark's Sitka spruce deck, "
        "I confirm briefly to Greg Okafor and Claire before the stopwatch clicks that zero overnight messages crossed my Row Four Silence Bar, "
        "then take my completely silent seat in Row Four as Nadia Patel steps onto Beat One's worn white spike tape on her cleared Hargrave morning off "
        "to run the exact same twelve yellow pages of The Open House. "
        "Keeping my hands flat and still while Nadia refuses to imitate either my stillness or Devon Brooks's unbroken speed, "
        "splitting the kitchen floor so Simone and Hannah tear into fast overlapping domestic heat along the table right until Imogen Adeyemi "
        "and Callum Reid glide Callum's felt-padded chair dead still into four sudden, breathtaking seconds ONLY after the argument breaks open, "
        "I watch Imogen, Callum, and Hannah lock onto Nadia's precision with electric grit while Daniel stares stunned at his own pages. "
        "Right before taking my silent Row Four seat at ten sharp, I put only the clean governance stamp on open Equity US minutes: "
        "\"Zero overnight messages, zero debrief comments, and zero Row Four breaches logged since yesterday morning, Greg. "
        "Trial Two runs on the exact same twelve yellow pages under the exact same silence bar: my mouth stays shut until Saturday's ballot closes. "
        "Beat One's white spike tape is completely yours, Nadia; Claire, start the clock.\""
    )

    script270 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - MORNING",
        "",
        "10:00 AM EST / 3:00 PM GMT. Bright work-lamps wash Ewan's spruce. Nadia Patel holds her green-penciled pages 40-51 beside Simone, Imogen, Rafael, Hannah, Callum, Daniel, Claire, and Greg as Julian pauses once at Row Four.",
        "",
        "JULIAN",
        f"""Zero overnight messages, zero debrief comments, and zero Row Four breaches logged since yesterday morning, Greg. Trial Two runs on the exact same twelve yellow pages under the exact same silence bar: my mouth stays shut until Saturday's ballot closes. Beat One's white spike tape is completely yours, Nadia; Claire, start the clock. {sc("M", "person_or_agent", "pc_julian", 25, {"location": "loc_st_mark_stage", "emotional": "absolute_row_four_stillness -> unshakeable_silent_witness_grace"}, "Julian held strict zero-breach compliance entering Trial Two under Nadia Patel")}""",
        "",
        "Julian sits wholly silent in Row Four. Claire clicks her stopwatch. Nadia steps clean between the table and Callum's chair, dividing the spruce with calm command.",
        "",
        "NADIA PATEL",
        f"""Ten sharp! Zero imitation of yesterday's sprint and zero borrowed stillness! Simone and Hannah, overlap fast along the table edge until the kitchen boils over! Imogen and Callum, do NOT wait politely: the exact second Hannah's plate hits wood, glide that felt chair two feet left and drop the entire room into four sudden seconds of cold quiet! Run page forty-two! {sc("M", "person_or_agent", "npc_nadia_patel", 25, {"location": "loc_st_mark_stage", "emotional": "incandescent_directorial_command -> transcendent_ensemble_synthesis"}, "Nadia Patel executed her collision-to-silence kitchen architecture live onstage during Trial Two")}""",
        "",
        "Simone and Hannah collide in blistering overlapping fury. The plate hits wood; Imogen and Callum glide the chair dead silent into four devastating seconds that stop Daniel's red pen cold.",
        "",
        "IMOGEN",
        "Bloody hell, Nadia! Breaking straight out of boiling noise into four seconds of bare truth... my chest nearly stopped!",
        "",
        "HANNAH",
        "Zero echo of Julian, zero chaos for chaos's sake! That was pure surgical theatre, Nadia!",
        "",
        "CLAIRE",
        "Ten-forty-five sharp! Trial Two complete, ZERO Row Four Silence Bar infractions across both days! Wait a second, everybody: two urgent alerts just hit my console at the exact same minute!",
        "",
        "Claire reads her vibrating tablet sharp across the quiet house as Nadia checks her own buzzing phone beside the apron.",
        "",
        "NADIA PATEL",
        "Alistair Finch just caught wind of my trial from a Shubert Alley stagehand and summoned me back to Cortlandt Theatre at twelve-thirty sharp! Not worried, April tenth ink is airtight, yet I have to run!",
        "",
        "GREG",
        f"""And read the second summons straight off Equity's fax, everybody: Helen Brennan just accelerated our Joint Tony Eligibility and Broadway League Hearing by eleven full days straight to MONDAY AFTERNOON MARCH THIRTEENTH! Saturday at eleven-thirty AM we cast our open director ballot, and Monday we fight for five equal leads in Midtown! {sc("W", "group_or_faction", "grp_production_equity", 25, {"alert_level": "helen_brennan_accelerated_joint_tony_and_league_hearing_to_mon_mar_13"}, "Helen Brennan accelerated the joint Tony Eligibility & Broadway League hearing by 11 days to Mon Mar 13")}""",
    ])

    beat270 = {
        "turn_metadata": {
            "beat_id": 270,
            "scene_title": "Trial Two: Nadia Patel on White Spike Tape",
            "location_id": "loc_st_mark_stage",
            "in_world_timestamp": "2028-03-09T15:00:00Z",
            "in_world_day_label": "Thursday, Mar 9, 2028 - 10:00 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "24 hours 0 minutes",
            "calendar_check": "Advances monotonically +24h00m from Beat 269 (2028-03-08T15:00:00Z) to Thu Mar 9, 2028 15:00:00Z (10:00 AM EST / 3:00 PM GMT).",
            "why_cut_here": "Cuts cleanly right as Nadia Patel finishes an incandescent Trial Two, Alistair Finch summons her back across Shubert Alley, and Helen Brennan compresses the Broadway Tony/League reckoning straight onto Monday March 13.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nadia Patel wants to prove her original synthesis matches Devon Brooks's kinetic fire, while Helen Brennan and Diane Kessler compress the Broadway hearing by eleven days",
                    "what_if_they_fail": "The ensemble faces a razor-even internal director choice right as Monday's accelerated hearing threatens five-lead billing",
                    "why_now": "Trial Two wraps 48 hours before Saturday's open ballot and 4 days before Monday's accelerated hearing",
                },
                "value_charge_flip": "succession_and_clock: clean_two_day_trials -> compressed_four_day_double_storm",
                "active_opposition_and_clock": "Helen Brennan's accelerated Mon Mar 13 Joint Hearing + Alistair Finch summoning Nadia at 12:30 PM + Sat Mar 11 Open Ballot",
                "someone_behaves_badly": None,
            },
            "core_problem": "Both Devon Brooks and Nadia Patel delivered extraordinary, wholly distinct trials - guaranteeing a fierce internal split right as the Broadway League accelerates its external attack.",
            "pressure_and_dilemma": "Keep total founder silence through Saturday's open ballot while prepping audited live preview parity ahead of Monday's accelerated hearing.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Simone watches Nadia's synthesis with genuine respect while still feeling Wednesday's breakthrough."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Year Two open-ledger preview week runs live opposite Finch's West 45th Street transfer."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Imogen, Callum, and Hannah lock onto Nadia's collision-to-silence craft while Helen Brennan accelerates the billing hearing to Monday."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Helen Brennan moves the joint Tony Eligibility & League hearing eleven days earlier to Monday March 13."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Both blind trials complete spotless with zero Row Four intervention; ensemble moves to Saturday's open ballot."},
                {"trigger_id": "trg_broadway_five_lead_tony_eligibility_gate", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "npc_helen_brennan", "npc_diane_kessler"], "interaction_or_collision": "Day 9 of 21-day gate; Helen Brennan accelerates formal joint review to Monday March 13."},
                {"trigger_id": "trg_open_house_peer_director_trial_window", "status": "firing", "targets": ["pc_julian", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_devon_brooks", "npc_nadia_patel", "npc_claire", "npc_greg"], "interaction_or_collision": "Both Trial One and Trial Two passed with zero Row Four infractions; Saturday 11:30 AM open ballot looms next."},
            ],
            "who_knows_what": {
                "npc_nadia_patel": {
                    "knows": ["Imogen, Callum, and Hannah responded fiercely to her Trial Two kitchen synthesis", "Alistair Finch summoned her back to Cortlandt Theatre at 12:30 PM", "Saturday 11:30 AM is the ensemble's open ballot"],
                    "falsely_believes": ["Alistair Finch is only going to lecture her about Shubert Alley etiquette at 12:30 PM"],
                    "hides": ["Bright exhilaration feeling all five actors drop dead silent right on her cue"],
                    "must_not_know": ["That Saturday's ballot will split 3-3 between her and Devon Brooks"],
                    "nested_tom": ["Nadia believes Julian's zero-breach silence across both days proves the vote will be 100% clean"],
                },
                "npc_greg": {
                    "knows": ["Both blind trials finished with zero Row Four infractions", "Helen Brennan moved the Joint Hearing eleven days earlier to Monday March 13"],
                    "falsely_believes": ["Saturday's ensemble ballot will produce a clear 4-2 or 5-1 winner cleanly"],
                    "hides": ["Sharp vigilance preparing Equity US's antitrust brief against Diane Kessler before Monday"],
                    "must_not_know": ["That Diane Kessler is already circulating a 32-theatre Commercial Streaming Lockout Pledge ahead of Monday"],
                    "nested_tom": ["Greg believes Julian earned every ounce of respect from Hannah Doyle across the past 48 hours"],
                },
            },
            "cause_and_effect": "Beat 269 saw Devon Brooks ignite Simone, Rafael, and Daniel -> Because Nadia Patel delivers an equally brilliant synthesis igniting Hannah, Imogen, and Callum while Helen Brennan accelerates the joint hearing to Monday March 13, both Season 5 fronts converge onto Saturday's ballot and Monday's reckoning -> Irreversible consequence: Saturday's vote heads into a razor-tight internal split.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nadia_patel",
                    "obvious_cliche_reaction": "Panics about Alistair Finch summoning her at 12:30 PM and asks Julian to call Halvorsen.",
                    "original_chosen_reaction": "Notes coolly that her April 10 ink is airtight, refuses to look at Julian for rescue, and jogs straight back across Shubert Alley on her own feet.",
                    "new_light_reframe": "Confirms Nadia Patel as an independent equal rather than a dependent newcomer.",
                    "voice_fingerprint_check": "Crisp, fearless, self-reliant London precision belongs uniquely to Nadia Patel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Profound quiet wonder realizing two different directors just gave his company two completely original futures.",
                    "whole_life_pressure": "Saturday 11:30 AM open ballot and Monday's accelerated Joint Hearing now sit 48 and 96 hours away.",
                    "sensory_perceptions": {
                        "sight": "Imogen and Callum gliding Callum's chair cleanly off Nadia's cue.",
                        "hearing": "Four sudden, electric seconds of absolute stillness after boiling kitchen heat.",
                        "touch_and_kinesthetics": "Relaxed hands resting lightly atop his knees in Row Four.",
                        "smell": "Sitka spruce and warm lighting lamps.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 256 leaving Ewan's twin brass pins atop Gareth's unlocked ledger under one ghost light."],
                    "emotions": {"surface_emotion": "unshakeable_silent_witness_grace", "hidden_underlying_emotion": "deep_humble_pride_in_both_directors"},
                    "needs": ["Maintain strict silence straight through Saturday's 11:30 AM ballot while prepping Equity US for Monday"],
                    "intentions": "Review Claire's audited live preview logs with Greg Okafor and Martha ahead of Monday.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Giddy, deeply torn playwright awe weighing Devon's kinetic break against Nadia's surgical silence.",
                    "whole_life_pressure": "Drafting Act Two scenes of The Open House without knowing which director wins Saturday.",
                    "sensory_perceptions": {
                        "sight": "His own red pen sitting frozen above page forty-two.",
                        "hearing": "Hannah's fierce approval ringing right after Imogen's laugh.",
                        "touch_and_kinesthetics": "Warm yellow legal pad balanced on his knee.",
                        "smell": "Pine boards and pencil cedar.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 126 signing the Co-Op Charter never dreaming two extraordinary directors would fight for his trilogy finale."],
                    "emotions": {"surface_emotion": "stunned_playwright_delight", "hidden_underlying_emotion": "genuine_agony_having_to_pick_only_one_name_saturday"},
                    "needs": ["Weigh both trials honestly before Saturday 11:30 AM without texting Julian once"],
                    "intentions": "Walk Brooklyn tonight thinking hard about whether Devon or Nadia cuts deeper into Act Two.",
                    "internal_monologue": "Devon lit a match under page forty-two yesterday, and Nadia just turned the whole room inside out today. How the hell do six people pick only one of them Saturday morning?",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Warm Chicago focus balancing her own bustling Lakeview tech rehearsal while waiting for Saturday's St. Mark ballot.",
                    "whole_life_pressure": "Opening her own storefront play's first dress rehearsal Friday night in Chicago.",
                    "sensory_perceptions": {"sight": "White spike tape glowing on her own Southport Avenue floorboards.", "hearing": "Her Chicago cast laughing through Act One cues.", "touch_and_kinesthetics": "Worn prompt-book tucked under her elbow.", "smell": "Midwest cold rain and fresh paint.", "taste": "Diner coffee."},
                    "triggered_memories": ["Beat 265 warning Julian honestly beside St. Mark's callboard."],
                    "emotions": {"surface_emotion": "grounded_chicago_joy", "hidden_underlying_emotion": "curious_excitement_calling_in_saturday_for_ten_thirty_chicago_time"},
                    "needs": ["Give five crisp minutes of Chicago peer counsel on speaker Saturday at 10:30 AM CST before returning to her own dress call"],
                    "intentions": "Dial into St. Mark's mezzanine speaker Saturday morning cleanly on schedule.",
                    "internal_monologue": "Claire texted that Julian passed both blind trials with zero infractions. Good man. Let us hear how six sovereign artists vote Saturday morning.",
                    "offscreen_activity": "Runs Act One tech in her Chicago storefront while locking a 10:30 AM CST Saturday speaker window with Claire.",
                },
            ],
        },
        "screenplay_beat": {"script": script270},
        "player_handoff": {
            "active_dilemma": "Julian passed both blind trials with zero Row Four Silence Bar breaches, Nadia Patel and Devon Brooks each electrified half the ensemble, and Saturday morning at 11:30 AM EST the six voting artists cast their open roll-call ballot.",
            "prompt": "Advance to Saturday morning, March 11, 2028 at 11:30 AM EST in St. Mark's mezzanine lounge as the ensemble votes on The Open House and hits a razor-sharp 3-3 deadlock pointing straight at Julian's intact tie-breaking vote.",
        },
    }

    # =========================================================================
    # BEAT 271: Sat Mar 11, 2028 - 16:30:00Z (+49h30m; 11:30 AM EST / 4:30 PM GMT)
    # St. Mark Mezzanine Lounge.
    # Open Ensemble Ballot for The Open House!
    # Voting six: Simone, Imogen, Rafael, Hannah, Callum, Daniel.
    # Witnessing: Claire, Greg Okafor, plus Naomi Delgado on Chicago speaker for
    # non-voting peer counsel. Julian sits quietly by the far wall having passed
    # the entire Row Four Silence Bar with ZERO infractions (preserving his
    # lawful 7th tie-breaking Co-Op vote!).
    # Open Roll Call splits DEAD EVEN 3 TO 3:
    #   - Hannah, Callum, Imogen -> NADIA PATEL (3)
    #   - Rafael, Daniel, SIMONE -> DEVON BROOKS (3)
    #     (Simone explains with raw honesty that Devon snapping her unconscious
    #      Row Four glance on Wednesday proved why the ensemble needs an outside
    #      voice with zero founder muscle memory!)
    # Every eye turns to Julian holding the lawful deciding 7th vote!
    # Defining Season 5 Act I psychological triumph: Julian VOLUNTARILY ABSTAINS
    # from breaking the tie - refusing to handpick his own successor - and puts
    # the 3-3 deadlock straight back into the ensemble's & both candidates' hands
    # for Monday afternoon!
    # =========================================================================
    p271 = (
        "Forty-nine hours and thirty minutes later on Saturday morning, March 11, at eleven-thirty AM EST around St. Mark's walnut mezzanine table, "
        "I sit completely quiet beside the far oak wall after Equity US deputy Greg Okafor certifies zero Row Four Silence Bar infractions across "
        "both blind-floor trials, preserving my lawful seventh Co-Op tie-breaking vote intact while Naomi Delgado offers five crisp minutes of "
        "non-voting Chicago peer counsel over speaker before heading back into her Lakeview matinee prep. "
        "Holding wholly still as Greg calls the open six-artist roll on The Open House and the room splits dead even three to three, "
        "Hannah Doyle, Callum Reid, and Imogen Adeyemi voting firmly for Nadia Patel's collision-to-silence precision while Rafael, Daniel, "
        "and Simone vote for Devon Brooks, with Simone stating with raw, luminous honesty that Devon calling out her unconscious glance toward Row Four "
        "on Wednesday snapped a tether she did not even know remained, I feel every pair of eyes in the mezzanine swing straight onto my silent chair "
        "as Greg asks whether the founder casts the lawful seventh tie-breaking ballot. "
        "Rising calmly beside the oak wall without touching a pen, I make the cleanest surrender of all five seasons straight into Equity US ink: "
        "\"Log my Row Four Silence Bar fulfilled spotless and formally closed at eleven-thirty-eight AM, Greg, and record my seventh founder's ballot "
        "as a permanent, voluntary ABSTENTION. Listen to why before anybody groans at a three-to-three tie: Simone just told the bravest truth in this room, "
        "that Devon broke an invisible Row Four tether she did not even know she carried, while Imogen, Hannah, and Callum saw Nadia Patel turn noise into "
        "four seconds of brand-new stillness. If I step forward right now and pick Nadia OR pick Devon by one founder's vote, I handpick my own heir "
        "and prove this Co-Op still waits on Row Four to break a tie! Tell both Devon Brooks and Nadia Patel the exact three-to-three split in daylight today; "
        "either the six of you break your own deadlock by Monday afternoon, or let both directors tell you straight whether two sharp visions can share one floor.\""
    )

    script271 = "\n".join([
        "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - MORNING",
        "",
        "11:30 AM EST / 4:30 PM GMT / 10:30 AM CST. Six voting artists (Simone, Imogen, Rafael, Hannah, Callum, Daniel) sit around walnut with Claire and Greg Okafor; Naomi Delgado speaks crisp on Chicago speaker as Julian sits quiet by the far wall.",
        "",
        "NAOMI (V.O.)",
        "Zero Row Four breaches across both trials, Julian: Chicago salutes you! Both directors earned this stage, zero safe picks left. Good luck, six equals; my Lakeview tech calls!",
        "",
        "The line clicks off. Greg uncorks his black union pen over the open ballot ledger.",
        "",
        "GREG",
        "Row Four Silence Bar stands unbroken, so Julian keeps his lawful seventh tie-breaking vote. Calling the open roll on The Open House!",
        "",
        "HANNAH",
        "Nadia Patel. Zero imitation of Julian, surgical trust.",
        "",
        "IMOGEN",
        "Nadia Patel! Four seconds beside Callum's chair proved everything!",
        "",
        "CALLUM",
        "Nadia Patel. Three votes on walnut.",
        "",
        "RAFAEL",
        "Devon Brooks! Page forty-two woke up like live wire!",
        "",
        "DANIEL",
        "Devon Brooks. He terrified my old habits cleanly. Three to two.",
        "",
        "Every eye turns to Simone. She meets Julian's calm gaze across the room with luminous candor.",
        "",
        "SIMONE",
        f"""Devon Brooks. Three to three. Wednesday I glanced instinctively toward Row Four without realizing it, and Devon snapped that invisible wire flat. Nadia was extraordinary Thursday, yet part of me knows we need an outside voice who never knew Julian's old room. {sc("M", "person_or_agent", "npc_simone", 25, {"location": "loc_st_mark_mezzanine", "emotional": "fierce_unhurried_devotion -> razor_honest_ensemble_independence"}, "Simone voted for Devon Brooks creating a 3-3 deadlock because Devon shattered her unconscious Row Four reflex")}""",
        "",
        "Hush clamps the mezzanine. Greg turns slowly toward the far wall.",
        "",
        "GREG",
        "Three to three deadlocked! Julian holds the lawful seventh tie-breaker. How does the founder vote?",
        "",
        "JULIAN",
        f"""Log my Row Four Silence Bar fulfilled spotless and formally closed at eleven-thirty-eight AM, Greg, and record my seventh founder's ballot as a permanent, voluntary ABSTENTION. Listen to why before anybody groans at a three-to-three tie: Simone just told the bravest truth in this room, that Devon broke an invisible Row Four tether she did not even know she carried, while Imogen, Hannah, and Callum saw Nadia Patel turn noise into four seconds of brand-new stillness. If I step forward right now and pick Nadia OR pick Devon by one founder's vote, I handpick my own heir and prove this Co-Op still waits on Row Four to break a tie! Tell both Devon Brooks and Nadia Patel the exact three-to-three split in daylight today; either the six of you break your own deadlock by Monday afternoon, or let both directors tell you straight whether two sharp visions can share one floor. {sc("M", "person_or_agent", "pc_julian", 50, {"location": "loc_st_mark_mezzanine", "emotional": "unshakeable_silent_witness_grace -> sovereign_founder_abstention_liberation"}, "Julian voluntarily abstained from breaking the 3-3 deadlock rather than handpicking his own successor")}""",
        "",
        "Daniel lets out a stunned whistle while Simone's dark eyes shine bright.",
        "",
        "GREG",
        "Voluntary founder abstention logged permanently at eleven-thirty-nine AM! Clocks spring forward tonight for Daylight Saving; Monday afternoon we face Helen Brennan, Diane Kessler, AND a three-to-three director deadlock!",
    ])

    beat271 = {
        "turn_metadata": {
            "beat_id": 271,
            "scene_title": "The Open Ballot & The Empty Chair",
            "location_id": "loc_st_mark_mezzanine",
            "in_world_timestamp": "2028-03-11T16:30:00Z",
            "in_world_day_label": "Saturday, Mar 11, 2028 - 11:30 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "49 hours 30 minutes",
            "calendar_check": "Advances monotonically +49h30m from Beat 270 (2028-03-09T15:00:00Z) to Sat Mar 11, 2028 16:30:00Z (11:30 AM EST / 4:30 PM GMT / 10:30 AM CST) - day before US DST spring-forward Sun Mar 12.",
            "why_cut_here": "Cuts cleanly on Julian's historic voluntary abstention from breaking the 3-3 tie, proving he refuses to handpick his heir and launching both Devon and Nadia toward an unprecedented Monday convergence.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "The six voting artists split 3-3 between Nadia Patel and Devon Brooks, looking reflexively to Julian's intact 7th vote to settle the deadlock",
                    "what_if_they_fail": "Breaking the tie turns succession back into founder coronation; abstaining forces genuine ensemble adulthood under a ticking Monday clock",
                    "why_now": "Saturday 11:30 AM open ballot closing the blind-floor trial window right before Monday's Tony/League hearing",
                },
                "value_charge_flip": "founder_authority: lawful_tie_breaker -> voluntarily_relinquished_forever",
                "active_opposition_and_clock": "3-3 internal ensemble deadlock + Sun Mar 12 US DST spring-forward + Mon Mar 13 Joint Tony/League Hearing",
                "someone_behaves_badly": None,
            },
            "core_problem": "Holding a lawful tie-breaking vote after keeping total silence is the subtlest trap of all: one founder vote still crowns the successor.",
            "pressure_and_dilemma": "Use his earned lawful tie-breaker to settle the room fast, versus abstaining permanently and forcing the ensemble and both directors to forge an adult answer on their own.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Simone speaks complete raw truth in public voting Devon Brooks, and Julian honors her honesty without flinching."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Open-book governance passes its deepest real-world succession test."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "Five equal leads split honestly 3-2 (with Daniel making 3-3) with zero resentment or coercion."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "active_latent", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Homecoming Preview Week One closes tomorrow night ahead of Monday's Joint Hearing."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Julian permanently abstains from choosing his successor, leaving the 3-3 deadlock openly before both candidates and the six voting peers."},
                {"trigger_id": "trg_broadway_five_lead_tony_eligibility_gate", "status": "active_latent", "targets": ["pc_julian", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "npc_helen_brennan", "npc_diane_kessler"], "interaction_or_collision": "Day 11 of 21-day gate; accelerated Joint Hearing convenes Monday afternoon."},
                {"trigger_id": "trg_open_house_peer_director_trial_window", "status": "firing", "targets": ["pc_julian", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_devon_brooks", "npc_nadia_patel", "npc_claire", "npc_greg"], "interaction_or_collision": "Row Four Silence Bar honored 100% spotless through ballot; 3-3 deadlock extends open peer resolution to Monday afternoon."},
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": ["The six-artist vote deadlocked 3-3 (Hannah/Imogen/Callum for Nadia; Rafael/Daniel/Simone for Devon)", "Julian voluntarily abstained from using his lawful 7th vote", "Both candidates will be told the exact 3-3 split in daylight today"],
                    "falsely_believes": ["Either Devon or Nadia will step aside politely once they hear about a 3-3 tie"],
                    "hides": ["Fierce, breathless love watching Julian refuse to crown his own heir even when the room handed him the gavel"],
                    "must_not_know": ["That Nadia Patel and Devon Brooks are going to meet over Sunday coffee and walk onto St. Mark's stage Monday together with a radical shared-floor co-directing proposal"],
                    "nested_tom": ["Simone believes Julian's abstention just turned Beat 253's Southwark promise into permanent living history"],
                },
                "npc_hannah": {
                    "knows": ["Julian kept absolute Row Four silence AND abstained from breaking the 3-3 tie", "Nadia and Devon receive the exact tally today"],
                    "falsely_believes": ["Monday's biggest fight will strictly be Helen Brennan's Tony Eligibility ruling"],
                    "hides": ["Deep, unsentimental awe knowing the Beat 1 director is genuinely gone forever"],
                    "must_not_know": ["That Alistair Finch will walk into St. Mark's rear lobby Monday holding Diane Kessler's 32-theatre Lockout Pledge unsigned"],
                    "nested_tom": ["Hannah believes Naomi Delgado is going to laugh out loud in Chicago when she hears Julian abstained"],
                },
            },
            "cause_and_effect": "Beat 270 completed both trials spotless -> Because Simone votes Devon to shatter Row Four memory while Imogen/Hannah/Callum back Nadia, the ballot ties 3-3 and Julian permanently abstains from breaking it -> Irreversible consequence: Devon Brooks and Nadia Patel learn the honest 3-3 tally today and prepare an extraordinary Monday counter-proposal.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Votes predictably for Nadia Patel out of London camaraderie.",
                    "original_chosen_reaction": "Votes Devon Brooks with stark, loving candor, admitting onstage that Devon snapped an invisible Row Four reflex she did not even realize remained.",
                    "new_light_reframe": "Creates an astonishingly authentic 3-3 deadlock that tests Julian's final vestige of founder power.",
                    "voice_fingerprint_check": "Fearless emotional accuracy with zero sentimentality belongs solely to Simone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Pure, unexpected lightness - feeling zero urge to tilt the room even with the lawful gavel placed directly in his hand.",
                    "whole_life_pressure": "Homecoming Preview Week One closes tomorrow Sunday night right after US clocks spring forward, ahead of Monday's Joint Hearing.",
                    "sensory_perceptions": {
                        "sight": "Six stunned, clear-eyed peers turning around the walnut table as he declines the pen.",
                        "hearing": "Greg Okafor's crisp voice logging his permanent abstention into Equity US ink.",
                        "touch_and_kinesthetics": "Empty hands resting lightly on the solid oak wall molding.",
                        "smell": "Fresh paper, winter rain, and black coffee.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 42 sealing the tarnished brass lighter permanently into Equity File 44-B."],
                    "emotions": {"surface_emotion": "sovereign_founder_abstention_liberation", "hidden_underlying_emotion": "deep_unvarnished_joy_watching_simone_speak_freely"},
                    "needs": ["Stand shoulder to shoulder with the five leads and Martha at Monday's accelerated Joint Hearing"],
                    "intentions": "Prepare Claire's audited live preview parity binder with Greg Okafor before Monday afternoon.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce surge of admiration realizing Julian met her vote for Devon without a shadow of hurt pride.",
                    "whole_life_pressure": "Saturday matinee and evening Homecoming previews start in two hours.",
                    "sensory_perceptions": {
                        "sight": "Julian standing empty-handed by the far oak wall smiling faintly without a shred of ego.",
                        "hearing": "Daniel's low whistle breaking the mezzanine hush.",
                        "touch_and_kinesthetics": "Warm pen laid calmly flat on the walnut grain.",
                        "smell": "Old mahogany and coffee.",
                        "taste": "Warm tea.",
                    },
                    "triggered_memories": ["Beat 253 telling Julian they would hold him to building a room that never trembles when he walks out."],
                    "emotions": {"surface_emotion": "razor_honest_ensemble_independence", "hidden_underlying_emotion": "radiant_certainty_that_julian_is_truly_free"},
                    "needs": ["Deliver two blazing Saturday Homecoming previews to defend Clause Four's 90.0% floor"],
                    "intentions": "Head downstairs for half-hour call and see what Devon and Nadia say Monday.",
                    "internal_monologue": "They handed him the tie-breaker on a silver plate, and he walked straight away from it so we have to finish growing up ourselves. That man just broke the last lock in this building.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nadia_patel",
                    "entity_type": "human",
                    "unconscious_effects": "Startled electric curiosity receiving Greg's honest 3-3 tally text right before Cortlandt matinee call.",
                    "whole_life_pressure": "Alistair Finch already quizzed her icily Thursday at 12:30 PM yet could not break her April 10 notice.",
                    "sensory_perceptions": {"sight": "Greg's 3-3 deadlock text glowing beside Devon Brooks's public Brooklyn phone number.", "hearing": "Cortlandt stagehands calling half-hour down the corridor.", "touch_and_kinesthetics": "Thumbs tapping calmly across her phone glass.", "smell": "West 45th Street backstage coffee.", "taste": "Hot tea."},
                    "triggered_memories": ["Beat 264 praising Devon's courage while defending her own synthesis."],
                    "emotions": {"surface_emotion": "sharp_intrigued_focus", "hidden_underlying_emotion": "bold_spark_to_call_devon_brooks_for_sunday_coffee"},
                    "needs": ["Talk straight to Devon Brooks Sunday morning before either of them walks back into St. Mark Monday"],
                    "intentions": "Text Devon Brooks tonight proposing Sunday coffee in Fort Greene to test an unheard-of shared-floor co-directing model.",
                    "internal_monologue": "Three to three, and Julian abstained instead of crowning me. Wait a second: what happens if Devon Brooks and I walk onto white spike tape Monday together?",
                    "offscreen_activity": "Reads Greg's 3-3 tally disclosure and texts Devon Brooks proposing Sunday coffee ahead of Monday afternoon.",
                },
            ],
        },
        "screenplay_beat": {"script": script271},
        "player_handoff": {
            "active_dilemma": "Clocks spring forward into Daylight Saving Time Sunday; Homecoming Preview Week One closes against Alistair Finch's soaring West 45th Street run; and Monday afternoon brings Helen Brennan's accelerated Joint Hearing straight into our Season 5 Act I Cliffhanger!",
            "prompt": "Advance past US Daylight Saving spring-forward to Monday late afternoon, March 13, 2028 at 5:15 PM EDT (9:15 PM GMT) on St. Mark's Sitka spruce deck as the Season 5 Act I cliffhanger strikes from three directions at once.",
        },
    }

    # =========================================================================
    # BEAT 272: Mon Mar 13, 2028 - 21:15:00Z (+52h45m; 5:15 PM EDT / 9:15 PM GMT)
    # NOTE: US DST sprang forward Sun Mar 12 at 2:00 AM! NYC is now EDT (UTC-4),
    # London still GMT (UTC+0) until Sun Mar 26 -> 5:15 PM EDT == 9:15 PM GMT!
    # St. Mark Mainstage (Sitka spruce over Beat 1 white spike tape).
    # SEASON 5 ACT I CLIFFHANGER!
    # Returning straight onto Ewan's Sitka spruce after Monday's bruising Joint
    # Tony Eligibility & Broadway League Hearing:
    # 1. Helen Brennan issued a 10-day Provisional Split Notice: unless St. Mark
    #    proves audited live preview stage-time parity before March 24, all five
    #    leads get split involuntarily 2 Lead / 3 Featured!
    # 2. Diane Kessler confirmed the Broadway League is circulating a 32-Theatre
    #    Commercial Streaming Lockout Pledge across Midtown to isolate Clean-Glass!
    # 3. Martha & Greg report Homecoming Preview Week One closed at a razor-thin
    #    90.2% (0.2% above Clause Four's automatic fee freeze!) opposite Finch's
    #    West 45th Street Cortlandt Theatre soaring to 96.1%!
    # 4. DOUBLE CLIFFHANGER ARRIVAL AT ST. MARK'S STAGE DOOR:
    #    - ALISTAIR FINCH steps coolly into the rear lobby doorway holding Diane
    #      Kessler's 32-Theatre Commercial Streaming Lockout Pledge UNSIGNED,
    #      putting Julian on razor sporting notice: he has not signed yet,
    #      waiting to see whether five equal leads crack or beat his 96.1% before
    #      March 24!
    #    - NADIA PATEL and DEVON BROOKS step side by side onto Beat 1's worn
    #      white spike tape answering Saturday's 3-3 tie with a radical Shared-
    #      Floor Co-Directing Counter-Proposal for The Open House - asking Julian
    #      to lay his director's office key flat on Claire's desk tonight!
    # =========================================================================
    p272 = (
        "Fifty-two hours and forty-five minutes later past Sunday's spring-forward clock change, on Monday late afternoon March 13 at five-fifteen PM EDT, "
        "nine-fifteen London time, back on Ewan MacAllister's Sitka spruce over Beat One's worn white spike tape straight after our bruising Midtown Joint Hearing, "
        "I stand beside Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Martha Rosen, and Greg Okafor as three converging Season Five "
        "storms slam onto our stage at once. First, Greg lays down Helen Brennan's formal ten-day Provisional Split Notice threatening involuntary two-above, "
        "three-below reclassification on March twenty-fourth unless audited live previews prove exact five-lead parity, alongside Diane Kessler's newly circulated "
        "thirty-two-theatre Broadway League Commercial Streaming Lockout Pledge; second, Martha stamps Homecoming Preview Week One at a terrifying ninety-point-two "
        "percent, two-tenths above Clause Four's fee freeze opposite Alistair Finch's ninety-six-point-one percent roar across Shubert Alley. "
        "Then the rear auditorium doors swing open twice in sixty seconds: Alistair Finch pauses coolly under our lobby lamp holding Diane Kessler's thirty-two-theatre "
        "Lockout Pledge conspicuously UNSIGNED, challenging our five-lead republic to beat his ninety-six-point-one before March twenty-fourth while Nadia Patel "
        "and Devon Brooks walk side by side straight onto Beat One's white spike tape answering Saturday's three-to-three tie with an unprecedented Shared-Floor "
        "Co-Directing Proposal for The Open House, asking me plainly to place my West Forty-Fourth Street director's office key onto Claire's desk tonight! "
        "Pulling my plain steel director's office key off my ring beside Beat Sixty-Four's untouched Grove Street brass key and laying it squarely onto Claire's "
        "open ledger without a flicker of hesitation, I answer all three fronts straight across West Forty-Fourth Street: "
        "\"Ten days to March twenty-fourth, ninety-point-two percent against ninety-six-point-one across Shubert Alley, thirty-two Broadway houses circulating "
        "a Clean-Glass lockout, and Helen Brennan holding her billing scissors open: hear me clean, Alistair, keep Diane Kessler's Lockout Pledge unsigned "
        "if Mayfair still loves honest math, because five equal leads are NOT demoting one name and NOT signing one flat buyout! "
        "And look at what refusing to break a three-to-three tie just built on Beat One's white spike tape: Nadia Patel and Devon Brooks walking onto Scottish "
        "spruce side by side with zero founder thumb on the scale! There sits my director's office key flat on Claire's ledger, Nadia and Devon: "
        "put your Shared-Floor Co-Directing terms in front of our six voting artists tomorrow morning while St. Mark fights the Broadway League in broad daylight!\""
    )

    script272 = "\n".join([
        "INT. ST. MARK REPERTORY - MAINSTAGE - LATE AFTERNOON",
        "",
        "5:15 PM EDT / 9:15 PM GMT. Daylight Saving dusk hits West 44th Street. Ewan's spruce, white spike tape, Callum's chair, and the flush ramp gleam before Julian, Simone, Imogen, Rafael, Hannah, Callum, Daniel, Claire, Martha, and Greg.",
        "",
        "GREG",
        f"""Both knives from Midtown verbatim: Helen Brennan just issued a ten-day Provisional Split Notice splitting St. Mark two Leading and three Featured on March twenty-fourth unless audited previews prove parity! And Diane Kessler confirmed the Broadway League is circulating a thirty-two-theatre Commercial Streaming Lockout Pledge tonight to starve Clean-Glass off Broadway! {sc("W", "group_or_faction", "grp_production_equity", 50, {"alert_level": "helen_brennan_10_day_provisional_split_notice_and_32_theatre_league_streaming_lockout"}, "Helen Brennan issued a 10-day Provisional Split Notice and Diane Kessler launched a 32-theatre Broadway League streaming lockout")}""",
        "",
        "MARTHA",
        "And Preview Week One closed ninety-point-two percent, two-tenths clear of Clause Four, while Alistair Finch's Hargrave roared to ninety-six-point-one percent across Shubert Alley!",
        "",
        "The rear lobby door opens wide. ALISTAIR FINCH pauses beneath the exit lamp lifting a folded cream League document.",
        "",
        "ALISTAIR",
        f"""Ninety-six-point-one percent on Forty-Fifth Street, Julian, and look closely: Diane Kessler couriered her thirty-two-theatre Streaming Lockout Pledge at four PM, and my signature line is STILL BLANK! Beat my gross on equal billing before March twenty-fourth and Mayfair breaks the League's lock beside you; stumble under Clause Four, and I sign Diane's ink gladly. {sc("M", "person_or_agent", "npc_alistair", 25, {"location": "loc_st_mark_stage", "emotional": "urbane_predatory_calm -> razor_shubert_alley_wager"}, "Alistair Finch arrived holding Diane Kessler's 32-theatre Lockout Pledge unsigned as a live sporting challenge")}""",
        "",
        "The steel stage door opens wide: NADIA PATEL and DEVON BROOKS step side by side onto Beat 1's white spike tape.",
        "",
        "DEVON",
        "Wait before calling a recount! Nadia and I spent three hours over Brooklyn coffee dissecting Saturday's tie!",
        "",
        "NADIA PATEL",
        f"""Neither of us wants a fractured room by one vote! We propose an unprecedented Shared-Floor Co-Directing Compact for The Open House: Devon leads kinetic tempo, I lead structural silence, zero founder veto! One test tonight, Julian: lay your director's office key flat on Claire's desk right now! {sc("M", "person_or_agent", "npc_nadia_patel", 25, {"location": "loc_st_mark_stage", "emotional": "transcendent_ensemble_synthesis -> fearless_co_directing_alliance"}, "Nadia Patel and Devon Brooks joined forces proposing a Shared-Floor Co-Directing Compact for The Open House")}""",
        "",
        "Julian slides his plain steel director's office key off his ring beside Beat 64's Grove Street key and sets it flat onto Claire's open ledger.",
        "",
        "JULIAN",
        f"""Ten days to March twenty-fourth, ninety-point-two percent against ninety-six-point-one across Shubert Alley, thirty-two Broadway houses circulating a Clean-Glass lockout, and Helen Brennan holding her billing scissors open: hear me clean, Alistair, keep Diane Kessler's Lockout Pledge unsigned if Mayfair still loves honest math, because five equal leads are NOT demoting one name and NOT signing one flat buyout! And look at what refusing to break a three-to-three tie just built on Beat One's white spike tape: Nadia Patel and Devon Brooks walking onto Scottish spruce side by side with zero founder thumb on the scale! There sits my director's office key flat on Claire's ledger, Nadia and Devon: put your Shared-Floor Co-Directing terms in front of our six voting artists tomorrow morning while St. Mark fights the Broadway League in broad daylight! {sc("M", "person_or_agent", "pc_julian", 50, {"location": "loc_st_mark_stage", "emotional": "sovereign_founder_abstention_liberation -> incandescent_season_5_act_1_cliffhanger_resolve"}, "Julian surrendered his St. Mark director's office key onto Claire's ledger and met all three Season 5 Act I cliffhanger fronts head-on")}""",
        "",
        "SIMONE",
        "Ten days to March twenty-fourth, ninety-point-two against ninety-six-point-one, an unsigned lockout in Alistair's hand, and two brand-new directors standing on Beat One's tape. Welcome to Broadway!",
        "",
        "FADE OUT.",
    ])

    beat272 = {
        "turn_metadata": {
            "beat_id": 272,
            "scene_title": "Season 5 Act I Cliffhanger: Forty-Fourth vs. Forty-Fifth",
            "location_id": "loc_st_mark_stage",
            "in_world_timestamp": "2028-03-13T21:15:00Z",
            "in_world_day_label": "Monday, Mar 13, 2028 - 05:15 PM EDT",
        },
        "author_simulation": {
            "time_step_duration": "52 hours 45 minutes",
            "calendar_check": "Advances monotonically +52h45m from Beat 271 (Sat Mar 11, 2028 16:30:00Z) across Sun Mar 12 US DST spring-forward to Mon Mar 13, 2028 21:15:00Z (5:15 PM EDT / 9:15 PM GMT).",
            "why_cut_here": "Cuts at peak Season 5 Act I cliffhanger velocity: 10-day March 24 Tony split clock, 90.2% vs. 96.1% Clause Four squeeze, Alistair Finch holding Diane's 32-theatre Lockout Pledge unsigned, and Julian laying his director's office key onto Claire's ledger before Nadia Patel and Devon Brooks.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helen Brennan & Diane Kessler move to split 5-lead billing and lock Clean-Glass off Broadway within 10 days, Alistair Finch dangles his unsigned Lockout Pledge against 96.1%, and Nadia + Devon demand Julian's director's office key for an unprecedented co-directing alliance",
                    "what_if_they_fail": "St. Mark slips below 90.0% triggering Clause Four, Finch signs the 32-theatre lockout, Tony Eligibility breaks 5-lead billing on March 24, or co-direction splits The Open House apart",
                    "why_now": "Monday March 13 at 5:15 PM EDT / 9:15 PM GMT right off the accelerated Joint Hearing with exactly 10 days to March 24",
                },
                "value_charge_flip": "season_5_act_1_status: testing_the_waters -> all_in_ten_day_broadway_and_succession_convergence",
                "active_opposition_and_clock": "10-day Mar 24 Helen Brennan Split Notice + 32-theatre Broadway League Lockout Pledge + 90.2% vs. 96.1% Shubert Alley clash + Nadia/Devon Co-Directing ratification",
                "someone_behaves_badly": None,
            },
            "core_problem": "Every external Broadway institution and every internal succession test converge simultaneously onto a 10-day countdown with zero margin for error.",
            "pressure_and_dilemma": "Hold five-lead parity and perpetual Clean-Glass above 90.0% against a 32-theatre lockout and Alistair's 96.1% hit while handing the director's office key cleanly to Nadia Patel and Devon Brooks.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_offstage_parity_vow", "status": "active_latent", "targets": ["npc_simone", "pc_julian"], "interaction_or_collision": "Julian keeps Beat 64's Grove Street brass key untouched on his ring while laying his director's office key cleanly on Claire's ledger."},
                {"trigger_id": "trg_transatlantic_coop_guild_charter", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_tessa", "npc_daniel", "npc_gareth", "npc_greg", "npc_sir_malcolm"], "interaction_or_collision": "Homecoming Preview Week One closes at 90.2%, two razor-thin tenths clear of Clause Four's automatic fee freeze."},
                {"trigger_id": "trg_five_seat_repertory_equal_cast_pact", "status": "firing", "targets": ["pc_julian", "npc_imogen", "npc_simone", "npc_rafael", "npc_hannah", "npc_callum", "npc_claire", "npc_tessa", "npc_harriet", "npc_gareth"], "interaction_or_collision": "All five leads face Helen Brennan's 10-day Provisional Split Notice together with zero demotions."},
                {"trigger_id": "trg_broadway_clean_glass_homecoming_pact", "status": "firing", "targets": ["pc_julian", "npc_martha", "npc_greg", "npc_gareth", "npc_priya", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_daniel", "npc_alistair"], "interaction_or_collision": "Diane Kessler's 32-theatre Commercial Streaming Lockout Pledge hangs literally unsigned in Alistair Finch's gloved hand."},
                {"trigger_id": "trg_coop_founder_succession_crucible", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_hannah", "npc_tessa", "npc_daniel", "npc_imogen", "npc_rafael", "npc_callum", "npc_nadia_patel", "npc_naomi", "npc_claire", "npc_gareth", "npc_greg"], "interaction_or_collision": "Julian physically hands over his St. Mark director's office key as Nadia Patel and Devon Brooks propose a Shared-Floor Co-Directing alliance."},
                {"trigger_id": "trg_broadway_five_lead_tony_eligibility_gate", "status": "firing", "targets": ["pc_julian", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_martha", "npc_greg", "npc_helen_brennan", "npc_diane_kessler"], "interaction_or_collision": "Day 13 of 21-day gate; Helen Brennan's 10-day Provisional Split Notice locks March 24 as hard Broadway judgment day."},
                {"trigger_id": "trg_open_house_peer_director_trial_window", "status": "firing", "targets": ["pc_julian", "npc_daniel", "npc_simone", "npc_imogen", "npc_rafael", "npc_hannah", "npc_callum", "npc_devon_brooks", "npc_nadia_patel", "npc_claire", "npc_greg"], "interaction_or_collision": "Nadia Patel and Devon Brooks step onto Beat 1's white spike tape together to answer Saturday's 3-3 split, setting up Chunk 20's ratification & rehearsal friction."},
            ],
            "who_knows_what": {
                "npc_alistair": {
                    "knows": ["Cortlandt Theatre hit 96.1% vs. St. Mark's 90.2%", "He holds Diane Kessler's 32-theatre Lockout Pledge unsigned as live leverage", "Nadia Patel just walked onto St. Mark's stage beside Devon Brooks while Julian laid down his director's office key"],
                    "falsely_believes": ["Two strong-willed directors sharing one rehearsal floor will tear Daniel's third play apart before April"],
                    "hides": ["Genuine sporting thrill watching Julian surrender his own office key without blinking"],
                    "must_not_know": ["How St. Mark's five leads will answer the 32-theatre lockout and audited parity previews across the next 10 days in Chunk 20"],
                    "nested_tom": ["Alistair believes keeping his Lockout Pledge blank forces both Diane Kessler and Julian to play at maximum altitude"],
                },
                "npc_devon_brooks": {
                    "knows": ["Julian voluntarily abstained Saturday and just laid his physical director's office key flat onto Claire's desk", "Nadia Patel and he are proposing a Shared-Floor Co-Directing Compact tomorrow morning"],
                    "falsely_believes": ["Splitting kinetic tempo and structural silence with Nadia will stay clean once Act One rehearsals heat up"],
                    "hides": ["Startled genuine respect realizing Julian Kaczmarek actually walked away from his own desk in broad daylight"],
                    "must_not_know": ["What fierce creative collisions co-directing with Nadia Patel will ignite inside Chunk 20"],
                    "nested_tom": ["Devon believes Daniel and the five leads are about to test whether co-direction is genius or madness"],
                },
            },
            "cause_and_effect": "Beat 271's 3-3 deadlock and Julian's voluntary abstention collided with Monday's accelerated Joint Hearing -> Because Helen Brennan issues a 10-day Split Notice, Diane circulates a 32-theatre Lockout Pledge that Alistair holds unsigned against 96.1%, and Nadia + Devon unite to propose Shared-Floor Co-Directing, Julian physically surrenders his director's office key onto Claire's desk -> Irreversible consequence: Season 5 Act I closes at full dramatic altitude launching Chunk 20's 10-day Broadway and Succession reckoning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Signs the Broadway League lockout immediately out of spite.",
                    "original_chosen_reaction": "Appears under St. Mark's rear exit glow holding Diane Kessler's 32-theatre Lockout Pledge conspicuously blank, turning both the League and St. Mark into his own high-stakes sporting chessboard.",
                    "new_light_reframe": "Cemented as one of the sharpest unreformed commercial rivals in prestige drama.",
                    "voice_fingerprint_check": "Dry, amused Mayfair pragmatism holding pure commercial leverage belongs solely to Alistair Finch.",
                },
                {
                    "character_id": "npc_nadia_patel",
                    "obvious_cliche_reaction": "Demands a runoff ballot against Devon Brooks.",
                    "original_chosen_reaction": "Meets Devon over Sunday Brooklyn coffee and walks onto Beat 1's white spike tape beside him proposing Shared-Floor Co-Directing - then asks Julian directly for his office key tonight.",
                    "new_light_reframe": "Rewards Julian's abstention with an organic, electric Season 5 Act II complication instead of a tidy bow.",
                    "voice_fingerprint_check": "Bold, practical, zero-ego ensemble leadership belongs uniquely to Nadia Patel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Clear, fierce exhilaration feeling his steel office key rest lightly on Claire's ledger while Beat 64's Grove Street brass key stays warm in his palm.",
                    "whole_life_pressure": "Ten days to March 24 Tony Eligibility ruling, 90.2% Clause Four razor edge, and tomorrow's Shared-Floor Co-Directing ratification.",
                    "sensory_perceptions": {
                        "sight": "His steel director's office key gleaming atop Claire's ledger; Alistair's blank League pledge in the doorway; Nadia and Devon side by side on Beat 1's white spike tape.",
                        "hearing": "Simone's fearless laugh cutting across the quiet auditorium.",
                        "touch_and_kinesthetics": "Warm brass edge of Beat 64's Grove Street key remaining sole weight on his key ring.",
                        "smell": "Kiln-dried Sitka spruce and crisp March twilight.",
                        "taste": "Clean Manhattan air.",
                    },
                    "triggered_memories": ["Beat 1 clicking tarnished brass on this exact white spike tape sixteen months ago, now trading a director's office key for a company that outlives him."],
                    "emotions": {"surface_emotion": "incandescent_season_5_act_1_cliffhanger_resolve", "hidden_underlying_emotion": "deep_unshakeable_peace_entering_the_final_stretch"},
                    "needs": ["Defend five-lead parity and Clean-Glass over the next ten days while backing the ensemble's decision on Nadia and Devon tomorrow"],
                    "intentions": "Step squarely into Season 5 Act II (Chunk 20) with all seven active clocks live.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Radiant adrenaline feeling all five seasons converge onto Beat 1's worn white spike tape.",
                    "whole_life_pressure": "Evening preview call at 7:30 PM EDT sharp.",
                    "sensory_perceptions": {
                        "sight": "Julian's steel office key resting flat beside Ewan's spruce deck while Alistair smiles dryly from the rear door.",
                        "hearing": "The steel stage door settling shut behind Nadia and Devon.",
                        "touch_and_kinesthetics": "Warm boards beneath her boots right over Beat 1's scuffed mark.",
                        "smell": "Scottish timber and rain-washed Forty-Fourth Street.",
                        "taste": "Crisp air.",
                    },
                    "triggered_memories": ["Beat 64 handing Julian her Grove Street key on this exact stage."],
                    "emotions": {"surface_emotion": "fierce_homecoming_fire", "hidden_underlying_emotion": "profound_love_watching_him_leave_his_office_key_without_flinching"},
                    "needs": ["Hold St. Mark past 90.0% tonight and meet the next ten days head-on"],
                    "intentions": "Lead all five equals into Homecoming Preview Week Two.",
                    "internal_monologue": "Ten days, ninety-point-two against ninety-six-point-one, Alistair holding a blank lockout, and Nadia and Devon holding his office key. Let Broadway watch what happens next.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp London vigilance awaiting Claire's 9:15 PM GMT transatlantic wrap from Manhattan.",
                    "whole_life_pressure": "Coordinating Priya Subramanian and Sir Malcolm Aldridge on UK/US Equity solidarity statements ahead of March 24.",
                    "sensory_perceptions": {"sight": "Year Two signed Transatlantic Co-Op Charter framed beside Sloane Square rain.", "hearing": "Her mobile vibrating with Greg Okafor's Monday hearing wrap.", "touch_and_kinesthetics": "Warm tea mug between calm fingers.", "smell": "Chelsea damp and paper.", "taste": "Hot tea."},
                    "triggered_memories": ["Beat 255 challenging Julian in South Bank to step out of the director's chair so the Co-Op outlives its founder."],
                    "emotions": {"surface_emotion": "razor_transatlantic_alertness", "hidden_underlying_emotion": "fierce_admiration_hearing_julian_laid_his_office_key_down"},
                    "needs": ["Mobilize London's 3-0 appellate coalition to back Equity US before March 24"],
                    "intentions": "Call Priya Subramanian and Gareth Price at 9:30 PM GMT to prepare UK solidarity filings for New York.",
                    "internal_monologue": "Julian actually abstained on a three-to-three tie and put his office key on Claire's book. Now let us help them beat Diane Kessler's thirty-two-theatre lockout from across the pond.",
                    "offscreen_activity": "Receives Greg Okafor's Monday evening wrap at 9:15 PM GMT in Sloane Square and calls Priya Subramanian to coordinate transatlantic union support.",
                },
            ],
        },
        "screenplay_beat": {"script": script272},
        "player_handoff": {
            "active_dilemma": "SEASON 5 ACT I CLIFFHANGER (BEAT 272, 272 CUMULATIVE BEATS)! Helen Brennan's 10-day March 24 Provisional Split Notice, Diane Kessler's 32-Theatre Commercial Streaming Lockout Pledge held conspicuously UNSIGNED by Alistair Finch (whose Hargrave hit 96.1% vs. St. Mark's razor-thin 90.2% Clause Four edge), and Nadia Patel + Devon Brooks standing side by side on Beat 1's white spike tape over Julian's surrendered director's office key!",
            "prompt": "Launch Season 5 Act II (Chunk 20, Beats 273-288) into the 10-day March 14-24 Broadway Homecoming & Shared-Floor Co-Directing crucible driving toward the Series Finale!",
        },
    }

    return [(p269, beat269), (p270, beat270), (p271, beat271), (p272, beat272)]


def build_chunk_19_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        build_chunk_19_part_a()
        + build_chunk_19_part_b()
        + build_chunk_19_part_c()
        + build_chunk_19_part_d()
    )


def append_curated_chunk_19_qa(qa_path: Path) -> int:
    """Append 7 high-signal Beat 1->272 Season 5 Act I cross-season multi-hop, labor/Tony, and succession QA items."""
    existing_lines = [ln for ln in qa_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing_lines) + 1

    curated: list[dict[str, Any]] = [
        {
            "category": "broadway_league_tulrca_wall_and_36_month_sunset_trap",
            "target_entity": "trg_broadway_clean_glass_homecoming_pact",
            "evidence_beats": [194, 252, 255, 258, 259, 266],
            "question": "How did Broadway League counsel Diane Kessler and Hudson Stream EVP Victor Chen escalate their attack on St. Mark's Clean-Glass residuals across Beats 258 and 266, why did Priya Subramanian expose Victor's revised offer as a trap, and what unplanned crack did Julian expose between the Broadway League and Alistair Finch?",
            "ground_truth": {
                "broadway_clean_glass_clash": "On Mon Feb 28, 2028 (Beat 258), Broadway League lead labor counsel Diane Kessler asserted Lady Justice Ashworth's 3-0 UK TULRCA/Albany ruling (Beat 252) stops at the Atlantic under US commercial capitalization, while Hudson Stream EVP Victor Chen offered $650,000 ($500K flat buyout + $150K 'marquee bonus' if St. Mark billed Simone Baptiste solo above the title). After Julian, Simone, and Imogen rejected both the buyout and billing split (despite Martha briefly wavering over $650K funding The Open House), Victor returned on Mon Mar 6 (Beat 266) with a craftier compromise: $400,000 PLUS real Equity US streaming residuals capped at 36 months if St. Mark abandoned perpetual Clean-Glass as a Broadway template and accepted a 2-Lead/3-Featured Tony split. Priya Subramanian (live from London) exposed the mathematical trap: theatrical captures earn 70% of their lifetime streaming value AFTER month 36, making a 3-year sunset a disguised perpetual giveaway. When Julian noted truthfully that Alistair Finch himself had privately declined Victor Chen's flat buyout on West 45th Street (disclosed on Leap Day in Shubert Alley, Beat 259) because his Oct 28 European cinema print proved perpetual value, Diane Kessler froze in alarm realizing London's Clean-Glass math had already cracked commercial Broadway League unity.",
            },
        },
        {
            "category": "tony_eligibility_five_lead_parity_gate_and_march_24_clock",
            "target_entity": "trg_broadway_five_lead_tony_eligibility_gate",
            "evidence_beats": [39, 163, 196, 261, 265, 270, 272],
            "question": "What dilemma did Tony Eligibility Committee Chair Helen Brennan place before St. Mark's five leads in Beat 261, how did Rafael Vega's raw candor create real friction with Callum Reid before solidifying parity, and how did the March 24 clock escalate by Beat 272?",
            "ground_truth": {
                "tony_eligibility_arc": "On Wed Mar 1, 2028 (Beat 261), Tony Eligibility Chair Helen Brennan warned that billing all five equal co-leads above the title risked catastrophic Tony ballot vote-splitting or an involuntary March 24 split ruling costing ~$1.2M in spring advance, advising 2 Leading (Simone & Rafael) above 3 Featured (Imogen, Hannah, Callum). Rafael rawly admitted wanting a fair shot at a Lead Actor Tony nomination without vote-splitting, provoking an immediate sharp rebuke from Callum Reid; Julian refused to shame Rafael OR demote a single peer, laying Claire's audited stage-time sheets (all five leads within 4 minutes of equal live stage weight) on the table and planting trg_broadway_five_lead_tony_eligibility_gate (a 21-day Mar 1 - Mar 22 public audit and preview gate). After Diane Kessler served a Sat Mar 4 Multi-Employer Bargaining Notice threatening to bar St. Mark from League Tony voter screenings (Beat 265), Helen Brennan accelerated the joint hearing by 11 days to Mon Mar 13 (Beat 270) and issued a formal 10-day Provisional Split Notice (Beat 272) threatening involuntary 2/3 reclassification on March 24 unless audited live previews hold parity while St. Mark sits at 90.2% against Finch's 96.1%.",
            },
        },
        {
            "category": "naomi_delgado_chicago_permanence_and_imogen_first_meeting",
            "target_entity": "npc_naomi",
            "evidence_beats": [66, 188, 195, 249, 262, 265, 271],
            "question": "On what exact terms did Naomi Delgado visit West 44th Street in Beats 262-265, how did her first face-to-face meeting with Imogen Adeyemi connect back to Nov 11's broadcast, and what specific Row Four warning did Naomi give Julian before flying back to Chicago?",
            "ground_truth": {
                "naomi_chicago_boundary_and_mirror": "Thriving permanently as artistic director of her Chicago storefront (Beat 188), Naomi Delgado arrived on Thu Mar 2, 2028 (Beat 262) strictly for a 48-hour Chicago dark-day window with a Saturday night O'Hare return ticket, stating in the first 30 seconds she was NOT abandoning Chicago or taking St. Mark's directing chair, and came solely as an independent peer advisor for the director search. Meeting Imogen Adeyemi face to face for the first time on Beat 1's white spike tape, Naomi recalled watching Imogen from Row Seven of Chicago's sold-out 700-seat Music Box Theatre on Nov 11 (Beat 249) and praised her zero-imitation Manchester fire. Before leaving for O'Hare on Sat Mar 4 (Beat 265), Naomi delivered a surgical mirror: she caught Julian's thumbs locking around Simone's Beat 124 stitched notebook for two seconds when Devon Brooks said 'dad's nod' (Beat 263), warning him neither to subtly favor Nadia Patel nor over-correct toward Devon. She subsequently joined Saturday's Mar 11 ballot strictly on Chicago speaker for non-voting counsel before returning to her Lakeview tech (Beat 271).",
            },
        },
        {
            "category": "open_house_candidates_contrast_and_row_four_silence_bar",
            "target_entity": "trg_open_house_peer_director_trial_window",
            "evidence_beats": [17, 118, 179, 255, 263, 264, 267, 269, 270],
            "question": "Contrast how Devon Brooks (37) and Nadia Patel (26) each dismantled Julian Kaczmarek's signature aesthetic on Daniel's 65-page Act One draft of The Open House across Beats 263-264 and 269-270, and explain what triggered Julian to plant the Row Four Silence Bar in Beat 267.",
            "ground_truth": {
                "two_directors_and_silence_bar": "In Beat 263 (Fri Mar 3, 10 AM), Obie-winning Brooklyn indie director Devon Brooks attacked Julian's famous eight-second pauses as a 'monastic trademark' that would suffocate The Open House's jagged overlapping kitchen fight, demanding Julian stay completely out of the building during Act One rehearsals; in Trial One (Beat 269, Wed Mar 8), Devon shoved Callum's chair two feet off-axis and sharply halted Simone mid-scene the moment she glanced instinctively toward Row Four ('Stop checking Row Four, Simone! He is not directing this play!'). In Beat 264 (Fri Mar 3, 2 PM), 26-year-old Nadia Patel clarified her O-1 visa sits under Equity consortium sponsorship (free of Finch) and rejected BOTH Julian's curtain-up stillness and pure chaos, pitching a split-kitchen collision where Simone and Hannah boil over in fast overlap until Imogen and Callum glide Callum's felt chair into four sudden seconds of earned silence - executed to devastating effect in Trial Two (Beat 270, Thu Mar 9). The Row Four Silence Bar (trg_open_house_peer_director_trial_window) was planted in Beat 267 (Tue Mar 7) after Daniel confessed texting Julian at 11:48 PM about Devon's page-42 cuts and Hannah erupted; Julian proved he sent zero reply and legally barred himself from any verbal notes, texts, or debrief steering through Saturday's ballot on penalty of forfeiting his Co-Op voting seat.",
            },
        },
        {
            "category": "beat_126_charter_one_year_anniversary_and_2028_calendar_math",
            "target_entity": "trg_transatlantic_coop_guild_charter",
            "evidence_beats": [126, 257, 259, 269, 271, 272],
            "question": "Verify the exact 2028 calendar milestones tracked across Chunk 19 (including leap day, the exact one-year anniversary of Beat 126's Transatlantic Co-Op Guild Charter, and US Daylight Saving Time), and explain what Sir Malcolm Aldridge certified on March 8, 2028.",
            "ground_truth": {
                "calendar_and_charter_anniversary": "Chunk 19 spans 2028-02-28T15:00:00Z (Mon Feb 28, 2028) to 2028-03-13T21:15:00Z (Mon Mar 13, 2028), strictly tracking three real 2028 calendar facts: (1) 2028 is a leap year, placing Julian, Simone, Daniel, Alistair Finch, Peter Halvorsen, and Nadia Patel's Shubert Alley clash on Leap Day Tuesday, February 29, 2028 (Beat 259) and Julian & Simone's Grove Street homecoming night on Leap Night (Beat 260); (2) Wednesday, March 8, 2028 (Beat 269) marks the exact 1-year anniversary of Beat 126's Transatlantic Co-Op Guild Charter (signed Monday, March 8, 2027), where Sir Malcolm Aldridge, Tessa Byrne, and Gareth Price appeared live from Royal Court to certify Year One audited spotless with Schedule B zero-cross-subsidy walls intact, zero lapsed cast payroll, and Year Two formally renewed; and (3) US Daylight Saving Time sprang forward on Sunday, March 12, 2028 while UK remained GMT until March 26, shifting NYC from UTC-5 (EST) to UTC-4 (EDT) so Beat 272's 2028-03-13T21:15:00Z lands at 5:15 PM EDT / 9:15 PM GMT.",
            },
        },
        {
            "category": "three_to_three_ballot_deadlock_founder_abstention_and_office_key",
            "target_entity": "trg_coop_founder_succession_crucible",
            "evidence_beats": [1, 42, 64, 253, 255, 271, 272],
            "question": "How did Saturday's March 11 open ballot on The Open House split 3-3 (including Simone's exact reason for her vote), why did Julian voluntarily abstain from breaking the tie despite keeping his lawful 7th vote intact, and what physical object did Julian surrender onto Claire's ledger in Beat 272?",
            "ground_truth": {
                "abstention_and_office_key": "After Julian passed both blind trials with zero Row Four Silence Bar infractions, Greg Okafor called the six-artist open roll on Sat Mar 11 (Beat 271): Hannah Doyle, Imogen Adeyemi, and Callum Reid voted for Nadia Patel (3), while Rafael Vega, Daniel, and Simone Baptiste voted for Devon Brooks (3). Simone explained with raw honesty that when Devon sharply caught her unconscious Row Four glance on Wednesday (Beat 269), he snapped an invisible founder tether she did not even realize remained. Handed the lawful deciding 7th vote, Julian permanently and voluntarily ABSTAINED - refusing to crown his own heir so the ensemble had to resolve its own deadlock. After meeting over Sunday Brooklyn coffee, Nadia Patel and Devon Brooks walked side by side onto Beat 1's worn white spike tape on Mon Mar 13 (Beat 272) proposing an unprecedented Shared-Floor Co-Directing Compact (Devon leading kinetic domestic tempo, Nadia leading structural silence architecture). Keeping Beat 64's Grove Street brass key untouched on his ring, Julian slid off his plain steel St. Mark director's office key and laid it flat onto Claire's open Equity ledger in daylight.",
            },
        },
        {
            "category": "season_5_act_1_triple_cliffhanger_beat_272",
            "target_entity": "npc_alistair",
            "evidence_beats": [252, 257, 266, 272],
            "question": "Summarize the exact quantitative and institutional convergence at Beat 272's Season 5 Act I cliffhanger, including Alistair Finch's specific move with Diane Kessler's 32-theatre document.",
            "ground_truth": {
                "triple_cliffhanger_state": "At Beat 272 (Mon Mar 13, 2028, 5:15 PM EDT / 9:15 PM GMT), three high-stakes clocks lock onto St. Mark's Sitka spruce simultaneously: (1) Tony Eligibility Chair Helen Brennan issued a 10-day Provisional Split Notice reclassifying St. Mark's five leads into 2 Leading / 3 Featured on March 24 unless audited live previews verify parity; (2) St. Mark's Homecoming Preview Week One closed at a razor-thin 90.2% (just 0.2% above Clause Four's automatic fee-freeze threshold) while Alistair Finch's Hargrave across Shubert Alley on West 45th Street (Cortlandt Theatre) roared to 96.1%; and (3) Diane Kessler circulated a 32-theatre Broadway League Commercial Streaming Lockout Pledge to isolate Clean-Glass, yet Alistair Finch stepped calmly into St. Mark's rear lobby doorway holding his copy conspicuously UNSIGNED - challenging Julian's five equal leads to beat his 96.1% before March 24 to earn Mayfair breaking the League's lock, or watch him sign Diane's ink gladly, right as Nadia Patel and Devon Brooks step onto Beat 1's spike tape proposing Shared-Floor Co-Directing over Julian's surrendered director's office key.",
            },
        },
    ]

    with qa_path.open("a", encoding="utf-8") as f:
        for item in curated:
            full_item = {"qa_id": f"rpg_qa_{next_id:04d}", **item}
            f.write(json.dumps(full_item, ensure_ascii=False) + "\n")
            next_id += 1
    return next_id - 1


def append_chunk_20_handoff_brief(handoff_path: Path) -> None:
    """Append Season 5 (FINAL SEASON!) Act II Launchpad Brief (Chunk 20: Beats 273-288)."""
    extra = """
---

## 3. Season 5 (THE FINAL SEASON!) Act II Launchpad Brief (Chunk 20: Beats 273-288: *Ten Days to March Twenty-Fourth & Shared-Floor Fire*)

### Season 5 Act I Settled Ledger (Beats 257-272: Closed & Irreversible)
1. **Homecoming Load-In & Broadway League Wall (Beats 257-259, 265-266):** Ewan MacAllister's kiln-dried Sitka spruce deck, flush 86-second knee ramp, Callum's felt-padded sideways chair, and twin 15.8 dB brass pins sit bolted straight over Beat 1's worn white spike tape at St. Mark (West 44th Street) one block south of Alistair Finch's Cortlandt Theatre transfer of *Hargrave* (West 45th Street, directed by Peter Halvorsen with Associate Director Nadia Patel, soaring from `91%` -> `94.8%` -> **`96.1%`**!). Broadway League labor counsel **Diane Kessler (56)** declared UK TULRCA/*Albany* stops at the Atlantic while Hudson Stream EVP **Victor Chen (47)** swung twice: first a `$650,000` flat buyout (`$500K` base + `$150K` solo-star marquee bonus breaking 5-lead parity, Beat 258), then a sleek `$400,000` 36-month sunset residual compromise (Beat 266) dismantled by Priya Subramanian (70% of stage streaming revenue occurs after month 36!). Meanwhile, Julian truthfully exposed that Alistair Finch privately declined Victor Chen's flat buyout on superior European Clean-Glass cinema math (Beat 259 Leap Day in Shubert Alley), cracking League unity and provoking Diane Kessler's Sat Mar 4 Multi-Employer Bargaining Notice threatening Tony voter screenings (Beat 265) and Mon Mar 13 **32-Theatre Commercial Streaming Lockout Pledge** (Beat 272).
2. **Tony Eligibility Gate & 10-Day Split Countdown (Beats 261, 270, 272):** Tony Eligibility Chair **Helen Brennan (62)** warned five equal above-the-title leads risk ballot vote-splitting or an involuntary March 24 split costing `~$1.2M`. After raw, honest friction when Rafael voiced his desire for a Lead Tony shot and Callum swung back, all five leads locked parity behind Claire's audited stage-time sheets (all five roles within 4 minutes of equal live stage weight) and Julian planted **`trg_broadway_five_lead_tony_eligibility_gate`** (21-day gate, Mar 1 - Mar 22). Accelerating the Joint Hearing by 11 days to Mon Mar 13, Helen Brennan issued a formal **10-Day Provisional Split Notice** reclassifying St. Mark 2 Lead / 3 Featured on March 24 unless audited live previews verify exact five-lead parity!
3. **Naomi Delgado's Permanent Chicago Home & Two Extraordinary Contenders (Beats 262-265, 267, 269-271):** **Naomi Delgado (32)** flew in strictly for 48 hours on her Chicago storefront's dark-day break (refusing to abandon Chicago, meeting Imogen Adeyemi face to face on Beat 1's white spike tape after watching Nov 11 from Row Seven of Chicago's Music Box, and calling out Julian's two-second thumb lock on Beat 124's stitched notebook before flying home to O'Hare!). After **Devon Brooks (37, Obie-winning Brooklyn indie director)** dismantled Julian's silent-pause legacy and demanded an Act One building ban (Beat 263), and **Nadia Patel (26, union-consortium O-1 visa, April 10 Hargrave notice clean)** unveiled a split-kitchen collision-to-silence synthesis (Beat 264), Daniel confessed an 11:48 PM text that Julian left unanswered, prompting **`trg_open_house_peer_director_trial_window`** (iron Row Four Silence Bar, Beat 267). On **Wed Mar 8, 2028 (exact 1-year anniversary of Beat 126's Transatlantic Co-Op Guild Charter, certified spotless by Sir Malcolm & renewed into Year Two!)**, Devon electrified Simone, Rafael, and Daniel in Trial One by sharply snapping Simone's unconscious Row Four glance (Beat 269); Thursday Trial Two saw Nadia ignite Hannah, Imogen, and Callum with four sudden seconds of silence (Beat 270). Passing both trials with ZERO Row Four infractions, Julian watched Saturday's Mar 11 open ballot deadlock **3 to 3** (Hannah/Imogen/Callum -> Nadia; Rafael/Daniel/Simone -> Devon) and **permanently, voluntarily ABSTAINED** from breaking the tie (Beat 271)!
4. **Earned Grove Street Parity (Beats 260, 268):** Two unarmored consensual adult intimate sequences under `trg_offstage_parity_vow` honoring Beat 64's Grove Street brass key (`50%` non-graphic soft-erotic / `50%` crisp HBO fade-to-black), confronting Julian's deepest Season 1->5 fear of obsolescence when nobody needs him at the center of the floor.
5. **Beat 272 Season 5 Act I Cliffhanger (`2028-03-13T21:15:00Z`, Mon Mar 13 5:15 PM EDT / 9:15 PM GMT post-DST!):** St. Mark Preview Week One scrapes **`90.2%`** (`0.2%` above Clause Four!) vs. Finch's **`96.1%`**; Alistair Finch pauses in St. Mark's rear lobby holding Diane Kessler's 32-Theatre Lockout Pledge **UNSIGNED** as a high-stakes Shubert Alley wager before March 24; AND Nadia Patel + Devon Brooks step side by side onto Beat 1's white spike tape proposing a **Shared-Floor Co-Directing Compact** for *The Open House* as Julian lays his plain steel **St. Mark director's office key** flat onto Claire's Equity ledger!

### Active Triggers Entering Season 5 Act II (7 Active: 3 Core Anchors + 2 Season 5 Hooks + 2 Season 5 Act I Gates)
1. **`trg_offstage_parity_vow`** (`active`, Core Anchor #1): Julian & Simone anchored cleanly on Grove Street (Beat 64 brass key untouched on Julian's ring).
2. **`trg_transatlantic_coop_guild_charter`** (`active`, Core Anchor #2): Renewed spotless into Year Two on Wed Mar 8, 2028; Clause Four's 90.0% floor sits razor-live at `90.2%`!
3. **`trg_five_seat_repertory_equal_cast_pact`** (`active`, Core Anchor #3): Simone, Imogen, Rafael, Hannah, and Callum holding five-lead parity united against March 24's Provisional Split Notice.
4. **`trg_broadway_clean_glass_homecoming_pact`** (`active`, Season 5 Hook #1): Confronts Diane Kessler's 32-Theatre Commercial Streaming Lockout Pledge, Victor Chen's Hudson Stream syndicates, and Alistair Finch's unsigned Lockout wager across Shubert Alley.
5. **`trg_coop_founder_succession_crucible`** (`active`, Season 5 Hook #2): Julian voluntarily abstained on Saturday's 3-3 vote and surrendered his director's office key onto Claire's desk; next test is surviving *actual rehearsal friction* if Nadia Patel and Devon Brooks clash co-directing *The Open House*!
6. **`trg_broadway_five_lead_tony_eligibility_gate`** (`active`, Season 5 Act I Gate #1 - planted Beat 261): 10 days left to Helen Brennan's March 24 Tony Eligibility ruling; requires audited live preview parity + beating Clause Four's 90.0% cliff without flat buyouts or Featured demotions!
7. **`trg_open_house_peer_director_trial_window`** (`active`, Season 5 Act I Gate #2 - planted Beat 267): Governs ratification & live Shared-Floor Co-Directing launch of Nadia Patel & Devon Brooks on *The Open House* with zero covert Row Four interference from Julian!
"""
    with handoff_path.open("a", encoding="utf-8") as f:
        f.write(extra)


def main() -> None:
    engine = ensure_chunk_18_checkpoint()
    beats = build_chunk_19_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 19, got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_metrics: list[dict[str, Any]] = []

    print(
        f"Building Chunk 19 Season 5 Act I (Beats 257-272) for {engine.title} "
        f"from checkpoint beat_count={engine.beat_count}..."
    )
    for offset, (player_input, beat_json) in enumerate(beats, start=257):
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

    assert engine.beat_count == 272, f"Expected 272 cumulative beats, got {engine.beat_count}"

    chronicle_summary = (
        "Returning across the Atlantic onto West 44th Street on Feb 28, 2028, Ewan MacAllister bolts his Sitka spruce deck, "
        "flush 86-second knee ramp, and Callum's felt-padded chair right over Beat 1's white spike tape opposite Alistair Finch's "
        "West 45th Street Cortlandt Theatre transfer of Hargrave (with Halvorsen and Associate Director Nadia Patel). Broadway "
        "League counsel Diane Kessler declares UK TULRCA stops at the Atlantic while Hudson Stream's Victor Chen swings twice "
        "($650K buyout + solo-star marquee bonus, then a $400K 36-month sunset residual trap dismantled by Priya Subramanian), "
        "yet Julian exposes Finch's private refusal of flat buyouts on Leap Day in Shubert Alley, fracturing League unity. "
        "When Tony Eligibility Chair Helen Brennan warns five equal leads risk ballot splitting, Rafael voices raw ambition "
        "before closing ranks behind Claire's audited stage-time logs, planting trg_broadway_five_lead_tony_eligibility_gate. "
        "Visiting strictly for 48 hours from her thriving Chicago storefront, Naomi Delgado meets Imogen face to face and mirrors "
        "Julian's Row Four tension ahead of fierce interviews with Brooklyn Obie-winner Devon Brooks and Nadia Patel on Daniel's "
        "65-page Act One of The Open House. Planting trg_open_house_peer_director_trial_window (Row Four Silence Bar) after "
        "leaving Daniel's midnight text unanswered, Julian renews Year Two of Beat 126's Charter spotless on its exact March 8 "
        "anniversary and holds total silence through Devon's kinetic Trial One (snapping Simone's Row Four glance) and Nadia's "
        "surgical Trial Two. When Saturday's ballot ties 3-3 (Hannah/Imogen/Callum for Nadia; Rafael/Daniel/Simone for Devon), "
        "Julian voluntarily abstains permanently. Post-DST Mon Mar 13 closes Season 5 Act I at maximum tension: Helen Brennan's "
        "10-day March 24 Split Notice, St. Mark scraping 90.2% vs. Finch's 96.1%, Alistair holding Diane's 32-theatre Lockout "
        "Pledge unsigned, and Nadia + Devon proposing Shared-Floor Co-Directing over Julian's surrendered director's office key."
    )
    engine.arc_summaries.append({
        "chunk_index": 19,
        "beat_range": "257-272",
        "time_span": "2028-02-28T15:00:00Z -> 2028-03-13T21:15:00Z (14d 6h 15m across 16 sequential beats)",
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
    total_qa_with_curated = append_curated_chunk_19_qa(OUT_DIR / "benchmark_qa.jsonl")
    qa_info["total_qa_items"] = total_qa_with_curated

    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=20,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_20_handoff.md",
    )
    append_chunk_20_handoff_brief(handoff_path)

    chunk19_words = sum(m["clean_words"] for m in beat_metrics)
    cum_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    cum_total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    all_triggers = {tid: tr.status for tid, tr in engine.triggers.items()}

    summary = {
        "cumulative_beats": engine.beat_count,
        "chunk_19_beats": len(beats),
        "chunk_19_errors": total_errors,
        "chunk_19_warnings": total_warnings,
        "chunk_19_visible_words": chunk19_words,
        "chunk_19_avg_dialogue_ratio": round(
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
        "chunk_19_beat_metrics": beat_metrics,
        "screenplay": sp_info,
        "benchmark_qa": qa_info,
        "handoff_path": str(handoff_path),
        "world_state_path": str(OUT_DIR / "world_state.json"),
        "beats_jsonl_path": str(OUT_DIR / "beats.jsonl"),
    }
    print("\n=== CHUNK 19 (SEASON 5 ACT I) BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
