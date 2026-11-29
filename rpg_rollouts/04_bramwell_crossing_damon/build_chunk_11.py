"""Build Chunk 11 -- Season 3 Act I: The Nassau Emissary & The Charleston Schism (Beats 129-144)
for Bramwell Crossing: The Red Vervain.

Starts reproducibly from the verified Chunk 10 Season 2 Finale checkpoint
(`beat_count == 128` via `RPGStateEngine.load_checkpoint(OUT_DIR)` --
automatically rebuilding Chunk 10 if needed), advances 16 sequential beats
(Beats 129-144) from Tuesday, Dec 22, 2026 (9:15 AM) through Saturday, Dec 26, 2026 (7:15 PM),
validates every beat with zero errors, zero warnings, 350-500 visible screenplay words,
and >=0.80 dialogue ratio, folds world/mind/narrative state deterministically, preserves all
5 enduring/Season 3 opening triggers while planting 2 new intricate Atlantic/Charleston triggers
and colliding active triggers live, appends a ~140-word Chunk 11 chronicle summary to
`engine.arc_summaries`, and exports:
  - world_state.json (144 cumulative beats)
  - beats.jsonl (144 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 144 beats, zero em-dashes)
  - benchmark_qa.jsonl (cumulative auto + Chunk 6/7/8/9/10/11 cross-season QA items)
  - chunk_12_handoff.md (Season 3 Act II handoff brief for Beats 145-160)
"""

from __future__ import annotations

import json
import re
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

OUT_DIR = REPO_ROOT / "rpg_rollouts/04_bramwell_crossing_damon"


def sc(
    layer: str,
    entity_type: str,
    entity_id: str,
    magnitude: int,
    changes: dict[str, Any],
    cause: str,
    **extra: Any,
) -> str:
    """Format a guaranteed-valid inline state_change JSON object."""
    payload: dict[str, Any] = {
        "layer": layer,
        "entity_type": entity_type,
        "entity_id": entity_id,
        "magnitude": magnitude,
        "changes": changes,
        "cause": cause,
    }
    payload.update(extra)
    return json.dumps({"state_change": payload}, ensure_ascii=False)


def _build_chunk_11_part1() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 129-132 (The Coral-Lime Seal, Asset Tag Four-Oh-Nine, The Honest Confession Weaponized, Charred Glass and Pour Number Three)."""

    # =========================================================================
    # BEAT 129: The Coral-Lime Seal (Tuesday, Dec 22, 2026 | 9:15 AM)
    # =========================================================================
    move_129 = (
        "Two weeks after our snowy Tuesday night on the Founders' Archive steps, I walk "
        "unhurriedly up the salted limestone stairs beside unshielded Clara at nine-fifteen "
        "Tuesday morning while orange watershed stakes gleam bright along the distant three "
        "hundred twelve municipal timber acres and newly permanent Sheriff Cole Harlan waves "
        "from his Main Street patrol cruiser. Watching a mirror-black diplomatic sedan with "
        "Maryland consular plates brake silently at the curb sixteen days ahead of Bayshore "
        "Maritime Holdings' thirty-day ultimatum, I slip both hands calmly into my wool coat "
        "pockets with zero compulsion as a poised forty-six-year-old woman carrying a brushed "
        "brass pastille tin steps cleanly into the sleet toward Clara's padlock."
    )
    beat_129 = {
        "turn_metadata": {
            "beat_id": 129,
            "scene_title": "The Coral-Lime Seal",
            "location_id": "loc_founders_archive_steps",
            "in_world_timestamp": "2026-12-22T09:15:00Z",
            "in_world_day_label": "Tuesday, Dec 22, 2026 | 9:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "13 days 10 hours 30 minutes",
            "calendar_check": "Advances monotonically +13d 10h 30m from Tuesday 2026-12-08T22:45:00Z (Beat 128) to Tuesday 2026-12-22T09:15:00Z; grounded on Beat 1's Founders' Archive limestone steps.",
            "why_cut_here": "Opens Season 3 Act I directly on Beat 1's iconic steps, confirming every permanent Season 1-2 cost (312 municipal acres, $450K conservation endowment, Sheriff Harlan's permanent badge, Clerk Hollis's clean ledger) before Bayshore Maritime Holdings' Nassau emissary Celeste Bain arrives sixteen days early with a coral-lime wax demand.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Celeste Bain wants immediate physical inspection of the Fourth Seal box's underside brass plate under Bayshore's 1864 Nassau Ledger IV claim before Christmas; Clara and Sheriff Harlan want every county and federal custody boundary respected.",
                    "what_if_they_fail": "Refusing lawful diplomatic inspection hands Bayshore default admiralty leverage in Baltimore; yielding without Registry witnesses risks exposing Vault One.",
                    "why_now": "Bayshore bypassed its own 30-day window by sixteen days specifically to catch Bramwell Crossing and Baltimore off-balance before Christmas Eve.",
                },
                "value_charge_flip": "winter_sanctuary_peace: settled -> abruptly_contested_from_offshore",
                "active_opposition_and_clock": "Celeste Bain (Bayshore Maritime Holdings, Nassau) arriving 16 days early; 46 days left on Charleston's 60-day Palmetto schism ultimatum.",
                "someone_behaves_badly": "Celeste Bain deliberately taps her brushed brass vervain pastille tin right beside Clara's unshielded collarbone, politely mocking Bramwell's faith in unguarded thresholds.",
            },
            "core_problem": "Bramwell Crossing survived domestic clearinghouse law cleanly, yet offshore maritime admiralty claims from 1864 Nassau operate outside Virginia county comfort.",
            "pressure_and_dilemma": "Turn Bain away on the steps and invite an emergency federal admiralty writ; open Vault One today and let Nassau's sharpest escrow lawyer inspect the box up close.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "firing",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Celeste Bain arrives openly vervain-shielded with Bahamian bitter-leaf pastilles while Clara stands unshielded by free choice.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Damian keeps hands pocketed with zero compulsion against Bain, Clerk Hollis, or Sheriff Harlan.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Bramwell's ratified permanent charter, 312 ceded acres, and $450,000 public conservation endowment stand untouched under county seal.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Bain notes smoothly that Charleston's Wharf 14 docket is already drawing transatlantic interest.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Bayshore Maritime Holdings' transatlantic emissary arrives sixteen days ahead of the 30-day window presenting a coral-lime B.M.H. Nassau Ledger IV inspection demand.",
                },
            ],
            "who_knows_what": {
                "npc_celeste_bain": {
                    "knows": [
                        "Bayshore Maritime Holdings underwrote Horace Whitaker's 1864 Chesapeake brokerages through Nassau Ledger IV",
                        "Clara Reid keeps her grandmother's brass locket locked in Vault Two and stands unshielded by choice",
                        "Eleanor Marsh and Julian Brooks just reached Bramwell Crossing twenty minutes ago via Route 29",
                    ],
                    "falsely_believes": [
                        "Clara's unshielded parity with Damian masks subtle long-term leverage that will fracture once offshore admiralty pressure lands"
                    ],
                    "hides": [
                        "She carries a polarized coral-lime optical filter designed to expose a hidden Charleston Wharf 14 sub-line under County Asset Tag 409",
                        "She also carries a copy of Halvorsen Manor's Beat 121 Nathaniel Hargrave admission ready to serve as an admiralty breach notice",
                    ],
                    "must_not_know": [
                        "Whether Vivienne Hargrave still possesses Thomas Hargrave's surviving 1864 Alderbrook foundry pour-book"
                    ],
                    "nested_tom": [
                        "Bain believes Eleanor Marsh thinks Nassau is merely fishing for a quiet cash settlement rather than asserting senior admiralty oversight"
                    ],
                },
                "npc_deputy_harlan": {
                    "knows": [
                        "County commissioners dropped his Acting prefix eight days ago; he is now permanently Sheriff Cole Harlan",
                        "Mayor Odom's waterworks crew completed winter retention staking across the 312 acres using the $450,000 conservation endowment",
                    ],
                    "falsely_believes": [
                        "Bayshore's diplomatic sedan is simply an out-of-state historical banking inquiry"
                    ],
                    "hides": [
                        "Quiet county vigilance logging diplomatic plates cleanly onto Channel One without flinching"
                    ],
                    "must_not_know": [
                        "Supernatural nature of Damian Halvorsen or hereditary vervain protocols"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Vault One holds the Fourth Seal box under dual Baltimore-Bramwell custody and Vault Two holds her brass locket plus Vivienne's dormant seed vial",
                        "Eleanor Marsh and Chief Conservation Chemist Julian Brooks are already en route to the Archive for an eleven-thirty winter check",
                    ],
                    "falsely_believes": [
                        "Bayshore's emissary was still two weeks away across the Atlantic"
                    ],
                    "hides": [
                        "Razor alertness noticing how Bain looked straight at her bare throat before introducing herself"
                    ],
                    "must_not_know": [
                        "That Bain already holds a certified transcript of the Beat 121 Nathaniel Hargrave restitution clause"
                    ],
                },
            },
            "cause_and_effect": "Beat 128 (Bramwell closed Season 2 in quiet snow with Bayshore's 30-day Nassau clock ticking) -> Because Bayshore dispatches Senior Maritime Escrow Counsel Celeste Bain sixteen days early straight to Beat 1's Archive steps -> Clara, Sheriff Harlan, and Clerk Hollis lock the inspection strictly into a dual-witnessed 11:30 AM Reading Room audit under Eleanor Marsh and Julian Brooks.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste_bain",
                    "obvious_cliche_reaction": "Deliver a theatrical villain monologue threatening to destroy Halvorsen Manor.",
                    "original_chosen_reaction": "Compliment the limestone steps with crisp Bahamian-Oxford courtesy, click open a brushed brass vervain pastille tin right in front of Damian, and present an immaculate admiralty inspection writ dated for eleven-thirty so Eleanor Marsh arrives on time.",
                    "new_light_reframe": "Establishes Bain immediately as an adult prestige-TV admiralty strategist far cooler and more dangerous than Grant Whitaker.",
                    "voice_fingerprint_check": "Crisp, transatlantic Bahamian-Oxford maritime-law precision.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Get rattled by Bain mentioning her unshielded throat and slam the Archive doors.",
                    "original_chosen_reaction": "Correct Bain's county-access protocol deadpan, echo Beat 1's calm composure on the exact same steps, and invite Bayshore inside strictly at eleven-thirty once Eleanor Marsh, Julian Brooks, and Clerk Hollis open the official ledger.",
                    "new_light_reframe": "Demonstrates Clara's Season 3 mastery of her own institutional ground.",
                    "voice_fingerprint_check": "Dry, anchored, unmistakably Clara Reid.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant heightened scent detection catching bitter dried vervain mixed with sea-salt cedar coming off Bain's small brass pastille tin.",
                    "whole_life_pressure": "Two quiet weeks of winter carpentry and morning coffee suddenly interrupted sixteen days ahead of schedule.",
                    "sensory_perceptions": {
                        "sight": "Black diplomatic sedan at the curb, orange municipal stakes bright on the distant ridge, and Celeste Bain's dark navy wool coat crisp against wet limestone.",
                        "hearing": "Sleet ticking softly off the copper awning, Harlan's cruiser radio humming low, and the crisp metallic click of Bain's brass tin.",
                        "touch_and_kinesthetics": "Warm wool lining around his quiet hands and cold winter sleet touching his cheekbones.",
                        "smell": "Crushed winter vervain, wet limestone, diesel exhaust, and faint sea-cedar wool.",
                        "taste": "Crisp sleet air and lingering morning coffee.",
                    },
                    "triggered_memories": [
                        "Standing on these exact limestone steps in Beat 1 October rain holding two bourbon glasses when Clara smelled of fresh crushed vervain."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, unhurried poise",
                        "hidden_underlying_emotion": "Sharp strategic respect recognizing a far subtler transatlantic adversary than Grant Whitaker",
                    },
                    "needs": ["Keep Vault One strictly inside dual-witness daylight procedure and measure what Bayshore really wants"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celeste_bain",
                    "entity_type": "human",
                    "unconscious_effects": "Twenty years of Nassau admiralty discipline keeping every gesture economical, polite, and legally airtight.",
                    "whole_life_pressure": "Overnight flight out of Lynden Pindling International into Dulles and a rental driver complaining about Blue Ridge sleet all morning.",
                    "sensory_perceptions": {
                        "sight": "Clara's calm unshielded collar, Damian's motionless hands in his coat pockets, and Sheriff Harlan's clean county badge.",
                        "hearing": "Clerk Hollis's wool boots scraping the vestibule threshold.",
                        "touch_and_kinesthetics": "Smooth brushed brass pastille tin cool inside her leather glove.",
                        "smell": "Cold Appalachian sleet and sharp herbal pastille oil.",
                        "taste": "Bitter vervain and faint bergamot.",
                    },
                    "triggered_memories": ["Reviewing Nassau Ledger IV's yellowed coral-lime folios in a Bay Street vault forty-eight hours ago."],
                    "emotions": {
                        "surface_emotion": "Polished transatlantic civility",
                        "hidden_underlying_emotion": "Cool fascination verifying firsthand that Clara Reid truly wears zero vervain beside a hundred-sixty-two-year-old Halvorsen",
                    },
                    "needs": ["Secure a lawful 11:30 AM physical audit of the Fourth Seal box underside under both county and Baltimore witnesses"],
                    "intentions": "Serve Bayshore's inspection writ cleanly and confirm she knows both Bramwell's history and Baltimore's timetable.",
                    "internal_monologue": "Not a shred of vervain on the archivist's collar, and not a flicker of theatrical temper from Damian Halvorsen. Grant Whitaker underestimated both of them badly. Good; admiralty law works much faster on intelligent people.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Immediate archival command snapping upright the moment an out-of-country lawyer steps onto Beat 1's steps.",
                    "whole_life_pressure": "Three boxes of winter school-endowment receipts waiting inside on her desk before Christmas Eve.",
                    "sensory_perceptions": {
                        "sight": "A coral-lime wax seal stamped crisply across Bain's cream admiralty courier folio.",
                        "hearing": "Sheriff Harlan stepping smoothly up beside the limestone balustrade.",
                        "touch_and_kinesthetics": "Cold brass vault keys solid inside her gloved fingers.",
                        "smell": "Wet stone, vervain pastille oil, and winter pine.",
                        "taste": "Clean cold air.",
                    },
                    "triggered_memories": ["Standing on these exact limestone stairs eight weeks ago smelling of dried bitter herbs while Damian bluffed the day of the week."],
                    "emotions": {
                        "surface_emotion": "Crisp, unruffled poise",
                        "hidden_underlying_emotion": "Alert defensive focus protecting Vault One and reading Bain's exact game",
                    },
                    "needs": ["Keep Bain outside Vault One until Eleanor Marsh, Julian Brooks, and Walter Hollis co-sign the chain of custody"],
                    "intentions": "Accept the writ cleanly and lock the physical plate audit for 11:30 AM in the Reading Room.",
                    "internal_monologue": "Sixteen days early, Bahamian coral-lime wax on cream paper, and a polite glance straight at my unshielded throat. She did her homework on all of us. Fine; let her read our county custody log at eleven-thirty with Eleanor Marsh sitting across the oak.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "New permanent-Sheriff calm reinforcing spotless public-record habits on Main Street.",
                    "whole_life_pressure": "Two new deputies still learning winter ice patrol along Route Six before holiday traffic peaks.",
                    "sensory_perceptions": {
                        "sight": "Diplomatic Maryland plates gleaming wet beneath the curb streetlamp.",
                        "hearing": "Channel One dispatch static humming softly on his collar.",
                        "touch_and_kinesthetics": "Heavy silver permanent Sheriff's star solid over his navy coat.",
                        "smell": "Road salt, cold sleet, and wool.",
                        "taste": "Plain diner black coffee.",
                    },
                    "triggered_memories": ["Swearing in permanently last Monday morning after Mayor Odom staked the east watershed."],
                    "emotions": {
                        "surface_emotion": "Steady small-town authority",
                        "hidden_underlying_emotion": "Dry amusement watching yet another polished out-of-town lawyer underestimate Bramwell County",
                    },
                    "needs": ["Verify Bain's credentials on Channel One and keep Main Street peaceful"],
                    "intentions": "Introduce himself cleanly as Sheriff Harlan and confirm official county security for the 11:30 AM audit.",
                    "internal_monologue": "Dropped the Acting prefix eight days ago, got two quiet weeks of winter patrol, and here comes a diplomatic sedan from the Bahamas before Christmas. Keep it polite, keep it logged, and nobody pushes Clara on county stone.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Alert institutional radar speeding down Route 29 beside Julian Brooks after receiving Bayshore's dawn Dulles landing notice.",
                    "whole_life_pressure": "Charleston's Victor Delacroix ignoring Baltimore's certified sixty-day ultimatum letters all week.",
                    "sensory_perceptions": {
                        "sight": "Sleet streaking the sedan windshield past Blue Ridge mile markers.",
                        "hearing": "Julian Brooks reviewing coral-lime chemical notes from the passenger seat.",
                        "touch_and_kinesthetics": "Leather wheel cold under gloved fingers.",
                        "smell": "Car heater warmth and damp wool.",
                        "taste": "Thermos black tea.",
                    },
                    "triggered_memories": ["Seeing B.M.H., Nassau Ledger Four glow blue-white under Clara's county UV lamp two weeks ago."],
                    "emotions": {
                        "surface_emotion": "Glacial Baltimore focus",
                        "hidden_underlying_emotion": "Controlled urgency reaching Bramwell before Celeste Bain opens her briefcase",
                    },
                    "needs": ["Reach Founders' Archive before 11:30 AM with Chief Conservation Chemist Julian Brooks"],
                    "intentions": "Co-sign dual custody of the Fourth Seal box so Bayshore inspects strictly on Registry terms.",
                    "internal_monologue": "Sixteen days early means Bayshore is not waiting for January formalities. Hold the table until eleven-thirty, Miss Reid; Julian and I are twenty minutes out.",
                    "offscreen_activity": "Drives south into Bramwell County with Chief Conservation Chemist Julian Brooks carrying Baltimore's dual-custody seal log and spectral reference plates.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. FOUNDERS' ARCHIVE STEPS - MORNING\n\n"
                "Cold sleet speckles Beat One's limestone stairs while bright orange municipal stakes line the distant timber ridge. SHERIFF COLE HARLAN steps from his cruiser beside Damian, unshielded CLARA, and CLERK WALTER HOLLIS as CELESTE BAIN, forty-six, exits a black diplomatic sedan holding a cream folio stamped in coral-lime wax. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_celeste_bain",
                    50,
                    {
                        "location": "founders_archive_steps",
                        "age": 46,
                        "role": "senior_maritime_escrow_counsel_bayshore_nassau",
                        "vervain_protected": True,
                        "emotional": "polished_transatlantic_command",
                    },
                    "Bayshore Maritime Holdings emissary Celeste Bain arrives sixteen days early on Beat 1's Founders' Archive steps bearing coral-lime Nassau Ledger IV credentials",
                )
                + "\n\n"
                "CELESTE BAIN\n"
                "Good morning, Miss Reid, Mr. Halvorsen. Celeste Bain, Senior Maritime Escrow Counsel for Bayshore Maritime Holdings of Nassau. Forgive arriving sixteen days ahead of our wire; Bahamian admiralty calendars grow dreadfully cramped after Boxing Day. And how refreshing to meet the one archivist on the Eastern Seaboard who leaves her grandmother's brass locket locked inside Vault Two.\n\n"
                "Bain taps a slim brushed-brass vervain pastille tin once against her gloved palm, smiling coolly at Damian. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_fifth_seal_nassau_provenance",
                    50,
                    {
                        "activation_status": "firing",
                        "intensity_level": "bain_arrived_16_days_early_demanding_brass_plate_audit",
                    },
                    "Bayshore emissary Celeste Bain triggers physical inspection phase of Nassau Ledger IV ahead of schedule",
                )
                + "\n\n"
                "CELESTE BAIN\n"
                "Habitual maritime prophylaxis, Mr. Halvorsen; Nassau counsel never crosses an Atlantic pier without bitter leaf in the pocket. Here is Bayshore's certified diplomatic inspection demand citing Nassau Ledger Four and our unredeemed eighteen sixty-four Sixth Counterpart Seal. I am here strictly for lawful daylight inspection of the Fourth Seal box's underside brass plate.\n\n"
                "SHERIFF COLE HARLAN adjusts his permanent silver star cleanly, stepping half a pace beside the brass handrail. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_deputy_harlan",
                    25,
                    {
                        "location": "founders_archive_steps",
                        "role": "sheriff_bramwell_county_permanent",
                        "emotional": "steady_permanent_sheriff_poise",
                    },
                    "Cole Harlan greets Bayshore's emissary in his newly permanent role as Sheriff of Bramwell County",
                )
                + "\n\n"
                "SHERIFF COLE HARLAN\n"
                "Welcome to Bramwell Crossing, Counselor. Sheriff Cole Harlan, permanent badge as of last Monday. County commissioners staked our three hundred twelve municipal timber acres last week using the new public conservation endowment, and every courthouse log runs spotless on Channel One. Your sedan plates are logged clean, and nobody walks past this padlock without county and Baltimore signatures.\n\n"
                "CLERK WALTER HOLLIS\n"
                "Precisely so, Sheriff. Four hundred fifty thousand public conservation dollars balanced to the penny in my annex ledger, Counselor, and Vault One remains strictly under dual Virginia and Chesapeake Registry lock.\n\n"
                "CLARA accepts Bain's coral-lime folio cleanly without flinching, echoing Beat One's dry poise on the wet granite.\n\n"
                "CLARA\n"
                "Tuesday morning, nine-fifteen sharp, Counselor Bain, and you clearly read every footnote of our December court transcript before boarding your plane. Chief Registrar Eleanor Marsh and Chief Conservation Chemist Julian Brooks arrive from Baltimore inside two hours. Check into the Blue Ridge Inn for hot tea, and meet us in my Reading Room at eleven-thirty sharp; we will inspect every millimeter of that brass plate under Bramwell County's own archival lamp."
            )
        },
        "player_handoff": {
            "active_dilemma": "Bayshore Maritime Holdings emissary Celeste Bain has arrived sixteen days early on Beat 1's Archive steps, openly vervain-shielded, knowing Clara is unshielded, and demanding physical inspection of the Fourth Seal box's underside brass plate at 11:30 AM.",
            "prompt": "Advance two hours and fifteen minutes to 11:30 AM inside Founders' Archive Reading Room alongside Clara, Henrik, Eleanor Marsh, Julian Brooks, Clerk Hollis, and Sheriff Harlan as Bramwell County's Asset Tag 409 UV lamp illuminates the brass underside plate for Celeste Bain.",
        },
    }

    # =========================================================================
    # BEAT 130: Asset Tag Four-Oh-Nine (Tuesday, Dec 22, 2026 | 11:30 AM)
    # =========================================================================
    move_130 = (
        "Two hours and fifteen minutes later at eleven-thirty Tuesday morning inside Founders' "
        "Archive Reading Room, I stand calmly beside Henrik near the tall arched windows while "
        "Clerk Walter Hollis wheels Bramwell County's certified archival ultraviolet lamp, "
        "County Asset Tag four-oh-nine, cleanly onto the oak evidence rail under Sheriff Cole "
        "Harlan's watchful eye. Keeping both hands visible and zero compulsion anywhere in the "
        "room as Eleanor Marsh and unshielded Clara jointly unlock the mahogany Fourth Seal "
        "box for Julian Brooks, I track Celeste Bain closely the moment she draws a small "
        "polarized Nassau optical filter from her leather portfolio."
    )
    beat_130 = {
        "turn_metadata": {
            "beat_id": 130,
            "scene_title": "Asset Tag Four-Oh-Nine",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2026-12-22T11:30:00Z",
            "in_world_day_label": "Tuesday, Dec 22, 2026 | 11:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 15 minutes",
            "calendar_check": "Advances monotonically +2h 15m from 2026-12-22T09:15:00Z to 2026-12-22T11:30:00Z; grounded inside Founders' Archive Reading Room.",
            "why_cut_here": "Delivers a crisp Beat 113/118 County Asset Tag 409 callback AND a Beat 15/84 forged brass locket callback simultaneously: Bain's polarized optical lens reveals a previously unseen sub-line beneath Nassau Ledger IV naming Charleston Wharf 14's Bottomry Bond VI and Thomas Hargrave's November 1864 Alloy Pour III — tying Evelyn Reid's brass locket directly to Nassau's Sixth Seal!",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Celeste Bain wants official dual-custody authentication of the hidden sub-line linking Nassau's Sixth Seal to Charleston Wharf 14 and Hargrave's 1864 foundry pour; Eleanor Marsh and Julian Brooks want to expose whether Bayshore's coral-lime overlay predates or postdates Horace Whitaker's waiver.",
                    "what_if_they_fail": "If Bain authenticates Bayshore's senior 1864 bottomry underwriting across all seven charters unchallenged, Nassau claims maritime standing above Baltimore's Registry.",
                    "why_now": "11:30 AM joint inspection with County Asset Tag 409 already live on the evidence cradle.",
                },
                "value_charge_flip": "plate_inspection: routine_verification -> hidden_charleston_hargrave_link_exposed",
                "active_opposition_and_clock": "Celeste Bain authenticating Nassau Ledger IV live; Charleston's 60-day schism clock ticking south.",
                "someone_behaves_badly": "Eleanor Marsh snaps coldly at Celeste Bain when Bain tries to position her lens without museum cotton gloves, asserting Chesapeake Registry protocol with glacial edge.",
            },
            "core_problem": "The underside brass plate holds more than Horace Whitaker's waiver — a secondary polarized sub-line binds Nassau's Bottomry Bond VI directly to Charleston Wharf 14 and Thomas Hargrave's November 1864 brass melt.",
            "pressure_and_dilemma": "Admitting the authentic coral-lime inscription validates Nassau's tie to all seven charters; denying Julian Brooks's chemistry ruins Bramwell's daylight credibility.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Eleanor Marsh and Celeste Bain both carry vervain shields while Clara stands unshielded beside the UV rail.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion exercised; Damian and Henrik watch cleanly in daylight parity.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Bain prepares to link the Beat 121 Nathaniel Hargrave admission directly to Bayshore's newly revealed Bottomry Bond VI inscription.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "The newly exposed sub-line explicitly names 'Wharf 14 Charleston', fusing Season 3's two Atlantic plotlines into a single 1864 ledger.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Julian Brooks authenticates the polarized coral-lime sub-line naming Alloy Pour III, Hargrave Foundry, Nov 1864.",
                },
            ],
            "who_knows_what": {
                "npc_julian_brooks": {
                    "knows": [
                        "Under County Asset Tag 409 plus Bain's polarized optical lens, a faint secondary coral-lime sub-line reads: 'Bottomry Bond VI, Wharf 14 Charleston, Alloy Pour III, Hargrave Foundry, Nov 1864'",
                        "Thomas Hargrave's November 1864 copper-antimony pour is the exact same alloy signature he measured on Clara's Vault Two brass locket back in Beat 69",
                    ],
                    "falsely_believes": [
                        "Bayshore's Sixth Counterpart Seal is necessarily still authentic 1864 foundry brass"
                    ],
                    "hides": [
                        "Intense scientific curiosity wanting to compare the spectral alloy profile of Bain's medallion against Evelyn's locket"
                    ],
                    "must_not_know": [
                        "That Bain's physical medallion in her travel case is actually a later reproduction containing trace electrolytic copper"
                    ],
                },
                "npc_eleanor_marsh": {
                    "knows": [
                        "Bayshore's coral-lime sub-line directly ties Charleston Wharf 14 to Nassau's 1864 maritime ledger",
                        "Celeste Bain did not fly up from Nassau solely to admire nineteenth-century varnish",
                    ],
                    "falsely_believes": [
                        "Bain will file her admiralty claim through Baltimore federal court in January"
                    ],
                    "hides": [
                        "Bristling anger watching offshore banking law reach straight onto her newly reinstated Registry desk"
                    ],
                    "must_not_know": [
                        "That Bain is about to serve a 14-day Sovereign Recoupment Notice at Halvorsen Manor this very afternoon using Beat 121's restitution signature"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "In November 1864 he commissioned Evelyn Reid's brass vervain locket from Thomas Hargrave's foundry — Alloy Pour III",
                        "His left silver-vervain shoulder scar aches coldly as old 1864 pieces lock into an Atlantic pattern he never knew existed",
                    ],
                    "falsely_believes": [
                        "Thomas Hargrave only cast Evelyn's locket and the Fourth Seal housing in that November pour"
                    ],
                    "hides": [
                        "Grim unease realizing someone in Nassau tracked Alderbrook's foundry pour before Nathaniel even died"
                    ],
                    "must_not_know": [
                        "What Thomas Hargrave recorded in his surviving floor-safe pour-book at Alderbrook Hall"
                    ],
                },
            },
            "cause_and_effect": "Beat 129 (Clara scheduled the 11:30 AM dual-witnessed inspection) -> Because Celeste Bain pairs a polarized optical lens with County Asset Tag 409 to expose a hidden 1864 coral-lime sub-line tying Nassau's Sixth Seal to Charleston Wharf 14 and Hargrave Foundry Alloy Pour III -> Both Atlantic hooks lock together and Bain requests a two-ten private service conference at Halvorsen Manor's library.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Gasp dramatically at the glowing hidden writing.",
                    "original_chosen_reaction": "Snap sharply at Bain to put on white cotton gloves before touching Registry space, let Julian Brooks dictate the exact wavelength reading like a lab clerk, and immediately spot Charleston Wharf 14 as Victor Delacroix's hidden backstop.",
                    "new_light_reframe": "Keeps prestige-TV procedural crispness and adult institutional friction front and center.",
                    "voice_fingerprint_check": "Glacial, exacting Baltimore Chief Registrar cadence.",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "obvious_cliche_reaction": "Over-explain supernatural lore.",
                    "original_chosen_reaction": "Stay strictly inside metallurgical and ink chemistry, immediately cross-referencing the November 1864 copper-antimony alloy signature straight back to Clara's Vault Two locket from Beat 69.",
                    "new_light_reframe": "Makes a concrete Season 1/2 prop callback mechanically decisive for Season 3.",
                    "voice_fingerprint_check": "Scholarly, excited yet disciplined conservation chemist voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Razor-sharp pattern matching linking Wharf 14 Charleston, Hargrave Foundry Pour Three, and Victor Delacroix's 4:10 AM flight.",
                    "whole_life_pressure": "Watching Henrik subtly roll his stiff scarred left shoulder under wool as 1864 widens past Virginia.",
                    "sensory_perceptions": {
                        "sight": "County Asset Tag 409's quartz violet cone illuminating faint turquoise-white sub-letters through Bain's dark polarized glass.",
                        "hearing": "Clerk Hollis scratching down the exact optical serial note and Eleanor Marsh snapping crisply about cotton gloves.",
                        "touch_and_kinesthetics": "Cool oak gallery rail beneath his fingertips.",
                        "smell": "Ozone from the warm UV lamp, old rag paper, and Bain's sharp vervain pastille oil.",
                        "taste": "Dry winter dust.",
                    },
                    "triggered_memories": [
                        "Hearing Judge Halstead read B.M.H., Nassau Ledger Four under this exact same county UV lamp two weeks ago in Beat 118."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, watchful calculation",
                        "hidden_underlying_emotion": "Protective resolve as Nassau's trail reaches straight toward Evelyn's locket and Alderbrook",
                    },
                    "needs": ["Hear what formal admiralty claim Bain intends to serve at 2:10 PM and check Vivienne's foundry ledger"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Chief Conservation Chemist pride making him double-check every optical angle before certifying a word.",
                    "whole_life_pressure": "Three unpacked lab crates sitting back in Baltimore while Marsh hauled him south before Christmas.",
                    "sensory_perceptions": {
                        "sight": "Glowing microscopic script blooming cleanly through the polarized filter beneath dark shellac.",
                        "hearing": "Henrik inhaling softly beside the tall arched window.",
                        "touch_and_kinesthetics": "Crisp white museum cotton gloves gripping the brass rim.",
                        "smell": "Warm quartz lamp glass and aged mahogany oil.",
                        "taste": "Mint gum.",
                    },
                    "triggered_memories": ["Running his handheld XRF probe over Clara's brass locket beside Halvorsen Manor's cornerstone in Beat 69."],
                    "emotions": {
                        "surface_emotion": "Controlled forensic precision",
                        "hidden_underlying_emotion": "Electric excitement connecting Hargrave Foundry Alloy Pour III across three separate 1864 artifacts",
                    },
                    "needs": ["Record the exact polarized inscription verbatim and compare it against his Vault Two locket alloy file"],
                    "intentions": "Read the hidden sub-line cleanly into the dual-custody log.",
                    "internal_monologue": "Bottomry Bond Six, Wharf Fourteen Charleston, Alloy Pour Three, Hargrave Foundry, November sixty-four. That is the exact seventy-one percent copper, trace-antimony melt from Clara's brass locket. Bayshore did not just buy paper in sixty-four; they were standing inside Thomas Hargrave's foundry.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce territorial discipline guarding her newly reinstated Chesapeake Registry authority.",
                    "whole_life_pressure": "Savannah and St. Michaels both awaiting Baltimore's legal reply to Delacroix's Charleston injunction.",
                    "sensory_perceptions": {
                        "sight": "Celeste Bain's unruffled smile beside the glowing violet table.",
                        "hearing": "Sheriff Harlan's steady footsteps outside the open reading-room archway.",
                        "touch_and_kinesthetics": "Cold leather folio tight under her forearm.",
                        "smell": "Vervain oil and warm archival bulbs.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Grant Whitaker's chilly parting warning in Beat 119 about who really holds the 1864 Sixth Seal offshore."],
                    "emotions": {
                        "surface_emotion": "Frosty administrative command",
                        "hidden_underlying_emotion": "Sharp dread seeing Charleston Wharf 14 and Nassau fused onto the exact same brass plate",
                    },
                    "needs": ["Keep Bain strictly inside documented procedure and stop offshore counsel from seizing the box"],
                    "intentions": "Challenge Bain's gloves and demand she state Bayshore's actual legal claim cleanly.",
                    "internal_monologue": "Wharf Fourteen Charleston stamped right under Nassau Ledger Four. No wonder Victor Delacroix ran at four-ten in the morning. Put on your gloves, Counselor Bain, and lay your real paper on the table.",
                },
                {
                    "character_id": "npc_celeste_bain",
                    "entity_type": "human",
                    "unconscious_effects": "Effortless boardroom composure enjoying Marsh's sharp institutional friction.",
                    "whole_life_pressure": "Admiralty courier dispatch waiting in Richmond to wire confirmation back to Bay Street by four o'clock.",
                    "sensory_perceptions": {
                        "sight": "Henrik Halvorsen's eyes snapping sharp at the words 'Alloy Pour Three'.",
                        "hearing": "Brooks dictating every letter crisply onto Clerk Hollis's ledger.",
                        "touch_and_kinesthetics": "Cool polarized optical glass sliding neatly back into velvet.",
                        "smell": "Aged mahogany and warm quartz.",
                        "taste": "Lingering bitter vervain pastille.",
                    },
                    "triggered_memories": ["Briefing Bayshore's Nassau board on Halvorsen Manor's newly public Beat 121 courtroom transcript."],
                    "emotions": {
                        "surface_emotion": "Immaculate, amused courtesy",
                        "hidden_underlying_emotion": "Quiet triumph seeing both Marsh and Henrik grasp the exact scale of Bayshore's reach",
                    },
                    "needs": ["Log the authenticated sub-line cleanly and move formal service to Halvorsen Manor's library at 2:10 PM"],
                    "intentions": "Accept Marsh's cotton gloves gracefully and announce that formal Nassau admiralty service happens at Halvorsen Manor at two-ten.",
                    "internal_monologue": "Authenticated under Bramwell's own county UV lamp by Baltimore's Chief Conservation Chemist. Nobody can call Nassau Ledger Four a forgery now. Next, we read their own December seventh confession back to them in their library.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Centuries-old protective vigilance stirring cleanly without slipping back into old secrecy.",
                    "whole_life_pressure": "Left shoulder silver scar stiffening in damp sleet.",
                    "sensory_perceptions": {
                        "sight": "The glowing words 'Hargrave Foundry, Nov 1864' reflected across Clara's steady eyes.",
                        "hearing": "Brooks tying the alloy directly to Evelyn Reid's brass locket.",
                        "touch_and_kinesthetics": "Warm wool pressing against his stiff scarred shoulder.",
                        "smell": "Ozone, paper dust, and winter cedar.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Paying Thomas Hargrave's foundry invoice in November 1864 to forge Evelyn Reid's protective locket."],
                    "emotions": {
                        "surface_emotion": "Granite steadiness",
                        "hidden_underlying_emotion": "Sober alarm realizing Nassau's Sixth Seal shares brass with Evelyn's locket",
                    },
                    "needs": ["Contact Vivienne Hargrave at Alderbrook Hall immediately after Bain leaves"],
                    "intentions": "Verify publicly that Alloy Pour Three was the exact melt that cast Clara's Vault Two locket.",
                    "internal_monologue": "Thomas Hargrave cast Evelyn's locket in November sixty-four from Pour Three, and two weeks later the Fourth Seal box carried Nassau's mark from the exact same crucible. Vivienne needs to see this before sundown.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Dogged rural-exile investigative stubbornness cross-checking Hannah Greer's Richmond proffer footnotes.",
                    "whole_life_pressure": "Leaking cast-iron office radiator clanking loudly in cold sleet.",
                    "sensory_perceptions": {
                        "sight": "Redacted federal proffer exhibit naming Bayshore Maritime Holdings beside Dominion Clearinghouse.",
                        "hearing": "Radiator pipes hammering beside his desk.",
                        "touch_and_kinesthetics": "Warm steel vervain thermos cup in his left hand.",
                        "smell": "Wet wool, old paper, and rusty steam.",
                        "taste": "Strong bitter vervain tea.",
                    },
                    "triggered_memories": ["Turning down Richmond's white-collar promotion two weeks ago so he could watch this exact road."],
                    "emotions": {
                        "surface_emotion": "Gruff methodical concentration",
                        "hidden_underlying_emotion": "Cold satisfaction spotting Bayshore's servicing link inside Greer's proffer",
                    },
                    "needs": ["Deliver Greer's unsealed servicing footnote straight to Halvorsen Manor's library before Bain arrives at 2:10 PM"],
                    "intentions": "Drive up Mill Creek Road with federal confirmation that Dominion was only Bayshore's onshore agent.",
                    "internal_monologue": "Hannah Greer sang like a canary at her Richmond proffer table, and line fourteen names Bayshore Maritime Holdings as Dominion's offshore master underwriter. Time to drive up the hill before Nassau's lawyer tries pulling rank.",
                    "offscreen_activity": "Prints Hannah Greer's federal proffer servicing footnote from his Blue Ridge field office and drives toward Halvorsen Manor ahead of the 2:10 PM meeting.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - MORNING\n\n"
                "CLERK WALTER HOLLIS rolls Bramwell County's hooded ultraviolet lamp, County Asset Tag four-oh-nine, onto the evidence rail beside SHERIFF COLE HARLAN. Unshielded CLARA and ELEANOR MARSH unlock the mahogany Fourth Seal box as JULIAN BROOKS flips it face-down under 365nm violet light while Damian and HENRIK watch from the window rail.\n\n"
                "CELESTE BAIN lifts a small dark polarized lens toward the glowing brass underside. Eleanor Marsh catches her wrist cleanly an inch above the cradle.\n\n"
                "ELEANOR MARSH\n"
                "Cotton museum gloves first, Counselor Bain, or this lid closes right now. You may carry a Bahamian admiralty passport, yet inside Bramwell County this brass plate sits under dual Chesapeake Registry and Virginia municipal seal. Hand the polarized filter to Chief Conservation Chemist Brooks.\n\n"
                "CELESTE BAIN\n"
                "Quite right, Registrar Marsh; admirable custodial backbone. Please hold the calcite polarizer forty degrees off your quartz cone, Mr. Brooks, directly beneath the words Nassau Ledger Four.\n\n"
                "JULIAN BROOKS positions Bain's polarized glass cleanly in white cotton gloves. Crisp turquoise-white micro-script blooms beneath dark oxidized varnish. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_julian_brooks",
                    50,
                    {
                        "location": "founders_archive_reading_room",
                        "knowledge_gained": "polarized_uv_reveals_bottomry_bond_vi_wharf_14_charleston_alloy_pour_iii_hargrave_nov_1864",
                    },
                    "Julian Brooks authenticates the hidden polarized coral-lime sub-line under County Asset Tag 409 tying Nassau Ledger IV to Charleston Wharf 14 and Hargrave Foundry Alloy Pour III",
                )
                + "\n\n"
                "JULIAN BROOKS\n"
                "Remarkable optics, Counselor, and unmistakably authentic eighteen sixty-four coral-lime mordant laid minutes after Horace Whitaker signed. Clerk Hollis, enter verbatim: 'Bottomry Bond Six, Wharf Fourteen Charleston, Alloy Pour Three, Hargrave Foundry, November eighteen sixty-four.' Wait. Clara, Alloy Pour Three is the exact seventy-one percent copper, trace-antimony melt I measured off your Vault Two brass locket beside Halvorsen Manor's cornerstone last month!\n\n"
                "HENRIK shifts beside his stiff scarred shoulder, eyes locking dead onto the glowing plate. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_henrik",
                    25,
                    {
                        "location": "founders_archive_reading_room",
                        "knowledge_gained": "nassau_sixth_seal_shares_nov_1864_hargrave_alloy_pour_iii_with_evelyn_locket",
                    },
                    "Henrik realizes Bayshore's 1864 Sixth Counterpart Seal was cast from the exact same November 1864 Alderbrook foundry melt as Evelyn Reid's brass locket",
                )
                + "\n\n"
                "HENRIK\n"
                "I commissioned Evelyn Reid's brass locket from Thomas Hargrave's foundry in November sixty-four, Registrar. Nobody told me a third brass casting came out of that exact crucible for Charleston or Nassau.\n\n"
                "ELEANOR MARSH\n"
                "Wharf Fourteen Charleston etched straight beneath Nassau Ledger Four, Julian. That explains why Victor Delacroix fled the Blue Ridge Inn at four-ten in the morning and padlocked his own dock under a South Carolina injunction. State Bayshore's actual legal claim right now, Counselor Bain.\n\n"
                "CELESTE BAIN slips her polarized glass neatly back into dark velvet, offering Marsh and Clara an unhurried, razor-bright nod.\n\n"
                "CELESTE BAIN\n"
                "With pleasure, Registrar, though not over municipal library tables. Formal admiralty service belongs on the signatory estate's own ground. Two-ten sharp inside Halvorsen Manor's library, Mr. Halvorsen, with Miss Reid and your brother present; I have a rather pointed nineteenth-century footnote to read beside your December seventh court transcript."
            )
        },
        "player_handoff": {
            "active_dilemma": "Under County Asset Tag 409 and Bain's polarized lens, Julian Brooks authenticated a hidden 1864 coral-lime sub-line tying Nassau's Bottomry Bond VI directly to Charleston Wharf 14 AND Thomas Hargrave's November 1864 Alloy Pour III (the exact brass melt that cast Evelyn Reid's locket). Bain has summoned everyone to Halvorsen Manor's library at 2:10 PM for formal admiralty service.",
            "prompt": "Advance two hours and forty minutes to 2:10 PM inside Halvorsen Manor's firelit library alongside Clara, Henrik, Eleanor Marsh, and arriving Investigator Martin Galloway as Celeste Bain delivers Bayshore Maritime Holdings' formal admiralty notice.",
        },
    }

    # =========================================================================
    # BEAT 131: The Honest Confession Weaponized (Tuesday, Dec 22, 2026 | 2:10 PM)
    # =========================================================================
    move_131 = (
        "Two hours and forty minutes later at two-ten Tuesday afternoon inside Halvorsen Manor's "
        "firelit library overlooking our snow-dusted white-oak west portico and the staked three "
        "hundred twelve municipal acres below, I set plain hot black tea cleanly on the mahogany "
        "table without offering bourbon or charm as Henrik, unshielded Clara, and Eleanor Marsh "
        "sit opposite Celeste Bain. Turning calmly when rural-exile Investigator Martin Galloway "
        "steps in out of the sleet slapping Hannah Greer's freshly unsealed Richmond proffer "
        "sheet beside Bain's cream admiralty ribbon, I meet Bain's cool gaze levelly and invite "
        "her to read whatever nineteenth-century footnote she flew up from Nassau to serve."
    )
    beat_131 = {
        "turn_metadata": {
            "beat_id": 131,
            "scene_title": "The Honest Confession Weaponized",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2026-12-22T14:10:00Z",
            "in_world_day_label": "Tuesday, Dec 22, 2026 | 2:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 40 minutes",
            "calendar_check": "Advances monotonically +2h 40m from 2026-12-22T11:30:00Z to 2026-12-22T14:10:00Z; grounded inside Halvorsen Manor's library.",
            "why_cut_here": "Delivers Season 3 Act I's sharpest *Succession*-grade legal gut-punch AND plants Trigger #1 (`trg_nassau_sixth_seal_admiralty_lien`): Galloway exposes Hannah Greer's proffer naming Bayshore as Dominion's offshore master underwriter, and Celeste Bain counters by weaponizing Damian and Henrik's OWN Beat 121 honest written admission of Nathaniel Hargrave's December 1864 drowning as a recorded blood-breach activating Bayshore's 14-day Sovereign Admiralty Recoupment Notice (expiring Jan 5, 2027) unless 1864 redemption wax or fraud proof surfaces from Charleston Wharf 14!",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Celeste Bain wants to place all seven Seaboard charters under Bayshore's 14-day admiralty recoupment clock using Halvorsen Manor's own Beat 121 confession; Clara, Henrik, and Marsh want to protect Bramwell's ratified charter without repudiating their own 1864 honesty.",
                    "what_if_they_fail": "If neither 1864 Nassau satisfaction wax nor proof of Horace Whitaker's 1864 Nassau collusion surfaces from Charleston Wharf 14 before January 5, Bayshore petitions federal admiralty foreclosure across the entire Seaboard registry.",
                    "why_now": "2:10 PM formal service triggers the 14-day (336-hour) statutory recoupment clock running straight through New Year's to Tuesday, January 5, 2027.",
                },
                "value_charge_flip": "beat_121_honest_restitution: moral_triumph -> weaponized_admiralty_trigger",
                "active_opposition_and_clock": "NEW 14-day (336h) Nassau Sixth Seal Admiralty Recoupment Window expiring Tuesday, Jan 5, 2027; Galloway's Richmond proffer proving Bayshore sat behind Dominion.",
                "someone_behaves_badly": "Investigator Galloway bluntly interrupts Bain's polished Bahamian courtesy to drop Hannah Greer's federal proffer straight onto her cream admiralty seal, refusing to treat an offshore underwriter like polite royalty.",
            },
            "core_problem": "The exact blunt honesty Damian and Henrik counter-initialed in Beat 121 to make peace with Vivienne Hargrave has been turned into an offshore admiralty scalpel threatening all seven coastal houses.",
            "pressure_and_dilemma": "Recanting Nathaniel Hargrave's 1864 admission destroys Clara's and Vivienne's trust; standing by it leaves only fourteen days to pull 1864 proof out of Victor Delacroix's padlocked Charleston wharf.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Galloway, Marsh, and Bain are all vervain-shielded; Clara sits wholly unshielded beside Damian.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Collides directly with Bain's service: Damian honors zero compulsion even as his own Beat 121 candor gets weaponized in his own library.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Bain concedes Bramwell's 312 waterworks acres and $450,000 conservation endowment remain untouchable under Virginia law, yet targets the overarching Seaboard charter bond through Beat 121's recorded admission.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Bain's explicit recoupment cure requires producing Charleston Wharf 14's 1864 harbor ledger—directly colliding with Delacroix's South Carolina lockout injunction.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Escalates directly into the newly planted `trg_nassau_sixth_seal_admiralty_lien` 14-day Sovereign Recoupment Notice.",
                },
            ],
            "who_knows_what": {
                "npc_investigator_galloway": {
                    "knows": [
                        "Hannah Greer's Richmond federal proffer explicitly named Bayshore Maritime Holdings of Nassau as the offshore master underwriter behind Dominion Clearinghouse's Virginia desk",
                        "Grant Whitaker remains denied bail in Richmond",
                    ],
                    "falsely_believes": [
                        "Federal prosecutors can freeze Bayshore's admiralty claim quickly under RICO conspiracy rules"
                    ],
                    "hides": [
                        "Stubborn mountain-exile satisfaction rattling a Bay Street lawyer on Halvorsen Manor's rug"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik"
                    ],
                },
                "npc_celeste_bain": {
                    "knows": [
                        "Damian and Henrik counter-initialed Vivienne Hargrave's blunt Clause One language admitting unlawful compulsion caused Nathaniel Hargrave's December 1864 drowning",
                        "Under Bayshore's unredeemed December 21, 1864 Bottomry Bond VI, a recorded signatory admission of 1864 compulsion activates a 14-day Sovereign Recoupment Notice expiring January 5, 2027",
                        "She deliberately left the statutory cure pointing straight at Charleston Wharf 14's 1864 harbor log",
                    ],
                    "falsely_believes": [
                        "Halvorsen Manor and Eleanor Marsh cannot pry Wharf 14 open inside fourteen days while Victor Delacroix locks South Carolina chancery"
                    ],
                    "hides": [
                        "That Bayshore's senior partners are already quietly negotiating to buy out Delacroix's $14M Wharf 14 debt behind the scenes"
                    ],
                    "must_not_know": [
                        "That Vivienne Hargrave kept Thomas Hargrave's surviving November 1864 Pour Three foundry book in Alderbrook's floor safe"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Bain cannot touch Bramwell's 312 waterworks acres, $450,000 conservation endowment, or Vault One's physical custody before January 5",
                        "The only clean legal cure runs through Thomas Hargrave's November 1864 Pour Three records at Alderbrook Hall and Charleston Wharf 14's 1864 harbor ledger",
                    ],
                    "falsely_believes": [
                        "None; she sees Bain's offshore pincer with icy clarity"
                    ],
                    "hides": [
                        "Fierce protective pride refusing to let Damian regret a single syllable of Beat 121's honest admission"
                    ],
                    "must_not_know": [
                        "Whether Victor Delacroix has already cut a secret side-deal with Bayshore"
                    ],
                },
            },
            "cause_and_effect": "Beat 130 (County Asset Tag 409 verified Bottomry Bond VI naming Charleston Wharf 14 and Hargrave Foundry Alloy Pour III) -> Because Celeste Bain serves a formal 14-day Nassau Admiralty Recoupment Notice weaponizing Damian and Henrik's own Beat 121 Nathaniel Hargrave admission while Galloway exposes Bayshore inside Hannah Greer's Richmond proffer -> `trg_nassau_sixth_seal_admiralty_lien` activates (deadline Jan 5, 2027) and Damian, Clara, and Henrik must drive east to Vivienne Hargrave's charred Alderbrook conservatory immediately.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste_bain",
                    "obvious_cliche_reaction": "Deny knowing Grant Whitaker and storm out when Galloway shows Greer's proffer.",
                    "original_chosen_reaction": "Acknowledge Dominion calmly as a terminated onshore servicing agent, refuse to flinch at Greer's proffer, and calmly read back Damian and Henrik's own Beat 121 signed confession as the exact breach clause activating Bayshore's 14-day Sovereign Recoupment Notice.",
                    "new_light_reframe": "Makes Season 2's bravest moral act (Beat 121's unvarnished restitution) carry genuine Season 3 strategic peril — prestige-TV continuity at its finest.",
                    "voice_fingerprint_check": "Velvet-edged, devastatingly logical admiralty counsel cadence.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Stand silently in the background while lawyers talk.",
                    "original_chosen_reaction": "Cut right across Bain's polite introduction to slap Hannah Greer's Richmond proffer onto her cream seal and remind Nassau that Virginia state felony files do not bow to Bahamian ribbons.",
                    "new_light_reframe": "Honors Galloway's chosen Blue Ridge exile integrity from Beat 122/127.",
                    "voice_fingerprint_check": "Gruff, incorruptible state-investigator realism.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant wry sting hearing his own proudest honest signature from Beat 121 turned into an offshore admiralty weapon—without a flicker of regret for signing it.",
                    "whole_life_pressure": "Fourteen days through Christmas and New Year's to break a transatlantic trap without touching a single coerced mind.",
                    "sensory_perceptions": {
                        "sight": "Bain's cream admiralty writ resting beside Galloway's highlighted Richmond proffer sheet on the mahogany table.",
                        "hearing": "Oak logs popping softly in the stone hearth and Galloway's flat Virginia drawl slicing across Bain's Oxford cadence.",
                        "touch_and_kinesthetics": "Warm porcelain teacup steady against his palm.",
                        "smell": "Woodsmoke, hot black tea, wet wool, and bitter vervain oil.",
                        "taste": "Plain strong tea.",
                    },
                    "triggered_memories": [
                        "Counter-initialing Vivienne Hargrave's blunt margin edit in Beat 121 without hesitating half a second."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, unruffled steel",
                        "hidden_underlying_emotion": "Quiet determination to beat Bayshore on primary 1864 facts without ever taking back his word to Vivienne",
                    },
                    "needs": ["Get east to Alderbrook Hall before dark to inspect Thomas Hargrave's November 1864 foundry pour-book"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Deep rural-exile distaste for offshore financiers who buy local brokers and walk away clean.",
                    "whole_life_pressure": "Sleet freezing on his wiper blades and a stack of Whitaker grand jury subpoenas waiting back in his leaking office.",
                    "sensory_perceptions": {
                        "sight": "Celeste Bain's unblinking composure over Greer's federal proffer page.",
                        "hearing": "Clara's fountain pen clicking once as she notes January fifth.",
                        "touch_and_kinesthetics": "Cold damp coat sleeves over his stiff right knee.",
                        "smell": "Oak smoke and damp leather.",
                        "taste": "Bitter vervain from his thermos.",
                    },
                    "triggered_memories": ["Watching Grant Whitaker leave Hearing Room One in steel cuffs two weeks ago."],
                    "emotions": {
                        "surface_emotion": "Blunt, combative grit",
                        "hidden_underlying_emotion": "Sober realization that Bahamian admiralty counsel is far tougher to indict than a Richmond banker",
                    },
                    "needs": ["Put Greer's proffer on the table and verify Bain's legal boundaries inside Virginia"],
                    "intentions": "Expose Bayshore's tie to Dominion immediately and verify Bramwell's municipal assets stay untouched.",
                    "internal_monologue": "Dominion was just Bayshore's onshore middleman, and now Nassau sends a lawyer smooth enough to turn a voluntary restitution signature into an admiralty foreclosure hook. Fourteen days to January fifth; let us see what else Greer remembers once I call Richmond.",
                },
                {
                    "character_id": "npc_celeste_bain",
                    "entity_type": "human",
                    "unconscious_effects": "Razor legal precision turning every objection straight back into admiralty statute.",
                    "whole_life_pressure": "Evening train to Richmond and onward coastal flight to Charleston tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "The snow-covered 312 municipal acres through the tall library window and Henrik's steady granite posture.",
                        "hearing": "Eleanor Marsh inhaling sharply when Clause One is read aloud.",
                        "touch_and_kinesthetics": "Crisp cream bond linen under gloved fingertips.",
                        "smell": "Applewood smoke and black tea.",
                        "taste": "Clean warm air.",
                    },
                    "triggered_memories": ["Drafting the recoupment notice after reading Thomas Okafor's Cape May ratification summary."],
                    "emotions": {
                        "surface_emotion": "Polished, unsentimental poise",
                        "hidden_underlying_emotion": "Genuine intellectual respect watching neither Halvorsen nor Clara flinch at the trap",
                    },
                    "needs": ["Complete lawful service of the 14-day Sovereign Recoupment Notice and depart for Charleston"],
                    "intentions": "State the exact terms, exceptions, and January 5 deadline cleanly without losing composure.",
                    "internal_monologue": "Watch their faces—not one of them even considers disavowing Nathaniel Hargrave's confession. Admirable people, truly. Which means they have fourteen winter days to pry an eighteen sixty-four redemption ledger out of Victor Delacroix's locked wharf.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce archival precision dissecting every exception clause before Bain even closes her folder.",
                    "whole_life_pressure": "Vault One and Vault Two both locked safe behind Hollis while winter dusk closes in.",
                    "sensory_perceptions": {
                        "sight": "Her own neat December seventh signature photocopied cleanly inside Bain's admiralty brief.",
                        "hearing": "Henrik speaking quietly beside her chair.",
                        "touch_and_kinesthetics": "Warm mahogany desk edge beneath her steady unshielded palm.",
                        "smell": "Hearth oak and black tea.",
                        "taste": "Warm tea.",
                    },
                    "triggered_memories": ["Standing beside Vivienne Hargrave in Beat 121 watching both brothers counter-initial the blunt truth."],
                    "emotions": {
                        "surface_emotion": "Ice-clear strategic calm",
                        "hidden_underlying_emotion": "Quiet fury at Bain trying to punish honesty, tempered by instant tactical focus on Alderbrook and Wharf 14",
                    },
                    "needs": ["Lock down Bain's statutory exceptions on the record and drive straight to Vivienne Hargrave at Alderbrook"],
                    "intentions": "Confirm Bramwell's 312 acres, $450K endowment, and Vault One stay untouchable, then name the exact cure.",
                    "internal_monologue": "She just gave us our own blueprint by statute: produce the eighteen sixty-four Charleston Wharf Fourteen redemption wax or prove Nassau colluded with Horace Whitaker in December sixty-four. First stop before dark is Alderbrook Hall.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Full Chesapeake Registry command rallying instantly to defend all seven charters.",
                    "whole_life_pressure": "Annapolis and Savannah trustees demanding daily updates on Charleston's schism.",
                    "sensory_perceptions": {
                        "sight": "Bain's Bahamian admiralty stamp gleaming under the brass lamp.",
                        "hearing": "Galloway muttering dryly about offshore wire trails.",
                        "touch_and_kinesthetics": "Firm grip around her leather portfolio.",
                        "smell": "Cedar firelight and wet sleet.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Holding all seven Eastern Seaboard covenants intact through decades of political storms."],
                    "emotions": {
                        "surface_emotion": "Glacial defiance",
                        "hidden_underlying_emotion": "Grim awareness that Bayshore and Delacroix now form a twin pincer around Charleston",
                    },
                    "needs": ["Coordinate directly with Clara, Vivienne, and Julian Brooks before heading south to Charleston"],
                    "intentions": "Put Baltimore's formal protest on the record and align with Bramwell on breaking Wharf 14's lockout.",
                    "internal_monologue": "Fourteen days through Christmas to beat a Bahamian admiralty lien AND stop Charleston from fracturing the Seaboard. Fine. Baltimore has survived harder winters than this.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - AFTERNOON\n\n"
                "Oak logs snap warm in the hearth overlooking the staked municipal acres. Before CELESTE BAIN opens her cream ribboned folder opposite Damian, unshielded CLARA, HENRIK, and ELEANOR MARSH, INVESTIGATOR GALLOWAY steps straight in from the sleet and slaps a highlighted Richmond federal proffer page squarely onto her seal.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Save the polite Bahamian weather report, Counselor. Hannah Greer cut her federal proffer in Richmond yesterday afternoon while Grant Whitaker sits denied bail, and line fourteen names Bayshore Maritime Holdings of Nassau as the offshore master underwriter behind Dominion Clearinghouse's Virginia desk. Virginia felony arson files do not fold for diplomatic stationery.\n\n"
                "CELESTE BAIN does not blink once, resting two neat gloved fingers atop Greer's proffer page with velvet composure.\n\n"
                "CELESTE BAIN\n"
                "Dominion Clearinghouse was an onshore servicing agent terminated the morning Mr. Whitaker was cuffed, Investigator; Bayshore neither funded nor approved kerosene in Goochland. What Bayshore DOES hold is an unredeemed December twenty-first, eighteen sixty-four Admiralty Bottomry Bond underwriting all seven Chesapeake charters. And two weeks ago inside Founders' Archive, Damian and Henrik Halvorsen voluntarily counter-initialed plain English on the permanent record admitting unlawful compulsion caused Nathaniel Hargrave's drowning in December eighteen sixty-four.\n\n"
                "Bain slides the embossed cream recoupment notice cleanly across the mahogany toward Marsh and Clara. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_nassau_sixth_seal_admiralty_lien",
                    75,
                    {
                        "name": "Bayshore Sixth Seal Admiralty Recoupment Notice (14-Day Escrowed Inspection)",
                        "activation_status": "active",
                        "condition": "Served formally by Celeste Bain upon verifying B.M.H., Nassau Ledger IV under County Asset Tag 409: Bayshore invokes its unredeemed Dec 21, 1864 Nassau Admiralty Bottomry Bond claiming Beat 121's signed Nathaniel Hargrave admission triggers a 14-day Sovereign Recoupment Window (expiring Jan 5, 2027) unless Bramwell and Baltimore produce either 1864 Nassau redemption wax from Charleston Wharf 14 or proof Horace Whitaker and Bayshore colluded in the Dec 1864 diversion.",
                        "exceptions": [
                            "Cannot touch Bramwell Crossing's permanently deeded 312 municipal waterworks acres or Halvorsen Manor's irreversible $450,000 public conservation endowment",
                            "Automatically pauses if Charleston Wharf 14's 1864 harbor ledger is produced intact under dual Baltimore-Charleston judicial seal before January 5",
                        ],
                        "hard_invariants": [
                            "Celeste Bain remains strictly vervain-shielded and protected by Bahamian diplomatic-admiralty courier status; zero Halvorsen compulsion permitted",
                            "Vault One retains physical custody of the Fourth Seal box inside Virginia unless a federal admiralty bench rules default after January 5",
                        ],
                        "intensity_driver": "beat_121_honest_admission_weaponized_14_day_jan_5_clock_live",
                        "cooldown_or_timer_hours": 336.0,
                        "targets": [
                            "pc_damian",
                            "npc_clara",
                            "npc_henrik",
                            "npc_eleanor_marsh",
                            "npc_vivienne_hargrave",
                            "npc_celeste_bain",
                        ],
                    },
                    "Celeste Bain serves Bayshore Maritime Holdings' 14-day Sovereign Recoupment Notice weaponizing Beat 121's Nathaniel Hargrave restitution admission",
                )
                + "\n\n"
                "CELESTE BAIN\n"
                "Your own admirable honesty triggered our default recoupment clause, gentlemen. Rest easy, Investigator: Bramwell's three hundred twelve waterworks acres, your four hundred fifty thousand public conservation dollars, and Vault One's physical custody remain strictly untouched until Tuesday, January fifth. Produce either eighteen sixty-four Nassau satisfaction wax off Charleston Wharf Fourteen's harbor ledger or proof of eighteen sixty-four Nassau collusion before January fifth, or Bayshore claims senior admiralty title over all seven charters.\n\n"
                "CLARA lifts the cream notice calmly, wholly unshielded and razor-clear.\n\n"
                "CLARA\n"
                "Not one word of our December seventh admission gets walked back, Counselor, and we accept your statutory cure on the nose. Safe travels south; we meet you on Charleston's docks before January fifth.\n\n"
                "Bain bows politely and withdraws through the hall doors. ELEANOR MARSH turns briskly to Henrik.\n\n"
                "ELEANOR MARSH\n"
                "Fourteen days through Christmas to crack Victor Delacroix's Charleston padlock AND trace Alloy Pour Three. Drive east to Alderbrook Hall right now; if Thomas Hargrave kept a November eighteen sixty-four foundry pour-book, Vivienne Hargrave is our first key."
            )
        },
        "player_handoff": {
            "active_dilemma": "Celeste Bain has formally served `trg_nassau_sixth_seal_admiralty_lien` (14-day clock expiring Tuesday, Jan 5, 2027), weaponizing Damian and Henrik's Beat 121 honest Nathaniel Hargrave admission while conceding Bramwell's 312 acres, $450K endowment, and Vault One stay untouchable until default. The legal cure points straight to Thomas Hargrave's November 1864 Alloy Pour III and Charleston Wharf 14.",
            "prompt": "Drive three hours and ten minutes east to Goochland County at 5:20 PM dusk to meet Dr. Vivienne Hargrave beside Alderbrook Hall's charred east glasshouse ruins and inspect Thomas Hargrave's surviving 1864 foundry pour-book.",
        },
    }

    # =========================================================================
    # BEAT 132: Charred Glass and Pour Number Three (Tuesday, Dec 22, 2026 | 5:20 PM)
    # =========================================================================
    move_132 = (
        "Three hours and ten minutes later at five-twenty Tuesday dusk beside Alderbrook Hall's "
        "charred east glasshouse ruins overlooking the dark James River, I step out of the sedan "
        "beside unshielded Clara and Henrik without offering carpentry advice or a single dollar "
        "of charity as Dr. Vivienne Hargrave stacks scorched cast-iron sash ribs beside newly "
        "poured stone footings in heavy canvas work gloves. Greeting her cleanly on equal ground "
        "as snow flurries drift through the blackened rafters, I lay Julian Brooks's polarized "
        "ultraviolet printout naming Hargrave Foundry Alloy Pour Three straight onto her clean "
        "timber sawhorse."
    )
    beat_132 = {
        "turn_metadata": {
            "beat_id": 132,
            "scene_title": "Charred Glass and Pour Number Three",
            "location_id": "loc_alderbrook_hall_conservatory_ruins",
            "in_world_timestamp": "2026-12-22T17:20:00Z",
            "in_world_day_label": "Tuesday, Dec 22, 2026 | 5:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 10 minutes",
            "calendar_check": "Advances monotonically +3h 10m from 2026-12-22T14:10:00Z to 2026-12-22T17:20:00Z; grounded at Alderbrook Hall's charred east conservatory ruins in Goochland County.",
            "why_cut_here": "Honors Vivienne's permanent Season 2 costs (clearing her own charred glasshouse, paying her first lawful 5-year restructured installment on Edmund's 2019 debt) while delivering a huge Beat 15/84 forged-locket callback: Thomas Hargrave's surviving 1864 foundry pour-book proves Alloy Pour III cast Evelyn's locket, the Fourth Seal box plate, AND a Sixth Counterpart Medallion shipped to Charleston Wharf 14 on Dec 21, 1864 — two days AFTER Nathaniel drowned — proving Bayshore's agent was already waiting in Charleston!",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian, Clara, and Henrik want Thomas Hargrave's surviving November 1864 foundry ledger to uncover what Bayshore ordered from Pour Three; Vivienne wants unvarnished facts proving why Nassau is dragging her uncle's name back into admiralty court.",
                    "what_if_they_fail": "Without Pour Three's shipping ledger, they enter Charleston blind to whether Bayshore's Sixth Seal predates or follows Nathaniel's death.",
                    "why_now": "5:20 PM dusk, 14 days to Jan 5, and Vivienne refuses to let Bayshore turn Nathaniel's 1864 death into an offshore real-estate tool.",
                },
                "value_charge_flip": "nassau_bottomry_bond: unassailable_1864_claim -> suspicious_dec_21_timing_exposed",
                "active_opposition_and_clock": "14-day Nassau recoupment clock (Jan 5); 46 days left on Charleston's schism; Vivienne's own real financial strain rebuilding Alderbrook.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Bayshore claims its December 21, 1864 Bottomry Bond was innocent maritime underwriting, yet Thomas Hargrave's own foundry pour-book reveals the Sixth Brass Medallion was cast in November alongside Evelyn Reid's locket and dispatched straight to Charleston Wharf 14 forty-eight hours after Nathaniel drowned.",
            "pressure_and_dilemma": "Joining the Charleston expedition pulls Vivienne away from her winter glasshouse footings right after her first restructured principal payment; staying behind lets Nassau weaponize Nathaniel's restitution clause unchecked.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Vivienne stays vervain-steeped from her surviving western propagation beds while Clara stands wholly unshielded beside Damian.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion; total transparency and adult parity with Vivienne Hargrave.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Vivienne hears how Celeste Bain weaponized the exact Beat 121 Nathaniel Hargrave wording she demanded, galvanizing her uncoerced alliance.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Thomas Hargrave's pour-book names Charleston Wharf 14 as the exact December 21, 1864 destination for the Sixth Brass Medallion.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Pour Three links Evelyn Reid's forged brass locket, the Fourth Seal underside plate, and Bayshore's Sixth Counterpart Medallion to the exact same copper-antimony crucible.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "Vivienne commits to boarding tomorrow's Richmond train south to Charleston with Thomas Hargrave's Pour Three foundry ledger to inspect Bayshore's medallion personally.",
                },
            ],
            "who_knows_what": {
                "npc_vivienne_hargrave": {
                    "knows": [
                        "She just wired her first lawful restructured principal installment on Edmund's 2019 note and poured new stone footings under Alderbrook's charred east wing herself",
                        "Thomas Hargrave's surviving 1864 foundry pour-book proves Alloy Pour Three (Nov 1864) produced exactly three brass items: Evelyn Reid's locket, the Fourth Seal underside plate, and a Sixth Counterpart Medallion ordered by Horace Whitaker's Nassau associate",
                        "The Sixth Medallion sailed south to Charleston Wharf 14 on December 21, 1864, forty-eight hours after Nathaniel drowned",
                    ],
                    "falsely_believes": [
                        "Bayshore's physical Sixth Medallion is still the genuine November 1864 casting from Thomas Hargrave's crucible"
                    ],
                    "hides": [
                        "White-hot Tidewater anger that an offshore lawyer dared twist Nathaniel's honest December seventh restitution clause into a foreclosure tool"
                    ],
                    "must_not_know": [
                        "That Celeste Bain's medallion carries trace 20th-century electrolytic copper"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Evelyn's brass locket, the Fourth Seal plate, and Bayshore's Sixth Medallion came from the exact same November 1864 crucible",
                        "Vivienne will join them in Charleston by train tomorrow carrying the original foundry pour-book",
                    ],
                    "falsely_believes": [
                        "None; the 1864 metallurgy chain is crystal clear"
                    ],
                    "hides": [
                        "Warm admiration seeing Vivienne's soot-streaked gloves and steady rebuilt footings"
                    ],
                    "must_not_know": [
                        "That Victor Delacroix already moved up his Southern Seaboard Schism vote inside Charleston"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Horace Whitaker's Nassau associate was commissioning brass in Alderbrook's foundry weeks BEFORE December 19, 1864",
                        "Vivienne respects them as equals without a trace of old resentment",
                    ],
                    "falsely_believes": [
                        "None"
                    ],
                    "hides": [
                        "Quiet awe realizing Evelyn Reid's locket and Nassau's Sixth Seal share the same furnace"
                    ],
                    "must_not_know": [
                        "Whether the original 1864 medallion is still hidden inside Charleston Wharf 14"
                    ],
                },
            },
            "cause_and_effect": "Beat 131 (Celeste Bain weaponized Beat 121's Nathaniel Hargrave admission into a 14-day Nassau recoupment notice) -> Because Vivienne opens Thomas Hargrave's surviving 1864 foundry pour-book beside her charred east glasshouse footings, proving Alloy Pour Three cast Evelyn's locket, the Fourth Seal plate, and Bayshore's Sixth Medallion shipped to Charleston Wharf 14 on Dec 21, 1864 -> Vivienne joins the Charleston counter-offensive with primary foundry proof while Damian, Clara, and Henrik rush back to Isabel's Chronicle pressroom for Charleston intelligence.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Curse Damian again for dragging more trouble onto Alderbrook Hall.",
                    "original_chosen_reaction": "Dust mortar off her heavy canvas gloves, note dryly that she just mailed her first five-year restructured payment without a dime of Halvorsen money, then pull Thomas Hargrave's scorched foundry pour-book from her floor safe and turn cold fury squarely onto Bayshore for weaponizing Nathaniel's honest restitution.",
                    "new_light_reframe": "Shows genuine earned adult solidarity between Vivienne, Clara, Henrik, and Damian without erasing a single permanent cost.",
                    "voice_fingerprint_check": "Crisp, unsentimental Cambridge-Tidewater botanist cadence.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Offer again to pay for her east conservatory glass.",
                    "original_chosen_reaction": "Respect Vivienne's boundary completely by admiring the level mortar line on her newly poured stone footings as one craftsman to another, then focus straight onto the December twenty-first shipping date.",
                    "new_light_reframe": "Pays off Henrik's Beat 123 handshake with subtle adult grace.",
                    "voice_fingerprint_check": "Quiet, observant carpenter-historian tone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet pride seeing Alderbrook's new stone footings poured clean by Vivienne's own hands—and instant forensic alertness at the December 21 shipping date.",
                    "whole_life_pressure": "Three-hour dark drive back west to Bramwell before Isabel locks her evening Atlantic desk.",
                    "sensory_perceptions": {
                        "sight": "Blackened 1859 cast-iron ribs stacked neatly beside pale fresh concrete footings and light snow drifting over the James River.",
                        "hearing": "Canvas gloves slapping mortar dust off tweed and yellowed vellum pages rustling in river wind.",
                        "touch_and_kinesthetics": "Cold timber sawhorse smooth beneath his fingers.",
                        "smell": "Wet charcoal, cured lime cement, river mist, and sharp vervain leaf from Vivienne's western cold frames.",
                        "taste": "Cold damp twilight.",
                    },
                    "triggered_memories": [
                        "Shaking hands with Vivienne on his own rebuilt white-oak porch two weeks ago when she promised to glaze her glasshouse over eighteen honest months."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, anchored calm",
                        "hidden_underlying_emotion": "Genuine respect realizing Vivienne is now a formidable independent ally nobody in Nassau expected",
                    },
                    "needs": ["Copy Thomas Hargrave's Pour Three foundry entry and check Isabel's Charleston intelligence tonight"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce Tidewater stewardship defending both her rebuilt footings and Nathaniel Hargrave's dignity.",
                    "whole_life_pressure": "First five-year restructured commercial principal check cleared Monday morning and winter tarp clips still needed over the west boiler.",
                    "sensory_perceptions": {
                        "sight": "Brooks's polarized UV print matching Thomas Hargrave's exact copperplate ledger hand.",
                        "hearing": "James River current moving dark below the bluff.",
                        "touch_and_kinesthetics": "Chapped knuckles warm once she pulls off her heavy mortar gloves.",
                        "smell": "Charred cypress, cold wet stone, and bitter vervain sap.",
                        "taste": "Crisp river wind.",
                    },
                    "triggered_memories": ["Demanding blunt plain English for Nathaniel Hargrave in Beat 121 inside Founders' Archive."],
                    "emotions": {
                        "surface_emotion": "Glacial Tidewater command",
                        "hidden_underlying_emotion": "Incandescent anger at Celeste Bain trying to turn Nathaniel's hard-won truth into an offshore foreclosure lever",
                    },
                    "needs": ["Show Clara and Henrik the exact Pour Three ledger entry and catch tomorrow's Richmond train south to Charleston"],
                    "intentions": "Expose the December 21, 1864 Charleston Wharf 14 shipment and join the Charleston counter-offensive.",
                    "internal_monologue": "A Bahamian escrow lawyer read the exact plain-English clause I forced Henrik and Damian to sign for Nathaniel, and used it to serve a fourteen-day admiralty lien. Celeste Bain just made a very expensive mistake dragging Alderbrook Hall's foundry into her ledger.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Archival adrenaline surging as Beat 15's brass locket connects directly to Nassau's Sixth Seal.",
                    "whole_life_pressure": "Three-hour winter drive back to Bramwell plus packing for Charleston tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Thomas Hargrave's crisp November 1864 ink entry listing three items under Alloy Pour Three.",
                        "hearing": "Henrik complimenting Vivienne's level stone footings.",
                        "touch_and_kinesthetics": "Warm brass flashlight steady in her gloved hand.",
                        "smell": "Wet soot, cold river air, and old calfskin binding.",
                        "taste": "Crisp winter mist.",
                    },
                    "triggered_memories": ["Inspecting Thomas Hargrave's burin chisel mark inside her locket hinge beside Vivienne in Beat 84."],
                    "emotions": {
                        "surface_emotion": "Sharp, luminous clarity",
                        "hidden_underlying_emotion": "Deep gratitude seeing Vivienne stand shoulder-to-shoulder as an uncoerced equal",
                    },
                    "needs": ["Photograph Pour Three cleanly and coordinate Vivienne's Richmond train arrival in Charleston"],
                    "intentions": "Connect the December 21 shipping date straight to Bain's Bottomry Bond VI fraud exception.",
                    "internal_monologue": "Ordered in November BEFORE Nathaniel drowned, cast in the exact same furnace as Evelyn's locket, and shipped straight to Charleston Wharf Fourteen forty-eight hours after the ferry hawser snapped. Bayshore was waiting on that death before the river even froze.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet craftsman's respect watching Vivienne clear her own burnt east wing without bitterness.",
                    "whole_life_pressure": "Left shoulder scar pulsing gently in river damp.",
                    "sensory_perceptions": {
                        "sight": "True level concrete footings laid clean beside stacked blackened iron arches.",
                        "hearing": "Vivienne's crisp Tidewater voice reading December twenty-first aloud.",
                        "touch_and_kinesthetics": "Cold wool coat buttoned high over his scarred shoulder.",
                        "smell": "Wet mortar, charred wood, and winter mist.",
                        "taste": "River cold.",
                    },
                    "triggered_memories": ["Handing Thomas Hargrave's foundry invoice to Clara back in Beat 67."],
                    "emotions": {
                        "surface_emotion": "Quiet, grounded steadiness",
                        "hidden_underlying_emotion": "Grim resolve realizing someone in Nassau orchestrated 1864 far deeper than either brother ever knew",
                    },
                    "needs": ["Verify the exact foundry burin hallmark on Pour Three so they can recognize the true Sixth Seal in Charleston"],
                    "intentions": "Respect Vivienne's work cleanly and verify her foundry alloy mark for Charleston.",
                    "internal_monologue": "Level stone footings poured in December cold, zero charity asked or accepted, and Thomas Hargrave's pour-book still intact. Celeste Bain thinks she holds all the nineteenth-century cards; she never checked Alderbrook's floor safe.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. ALDERBROOK HALL CONSERVATORY RUINS - DUSK\n\n"
                "Light snow drifts through blackened 1859 iron ribs onto fresh pale concrete footings. VIVIENNE HARGRAVE strips off mortar-dusted canvas gloves beside Damian, unshielded CLARA, and HENRIK, opening Thomas Hargrave's scorched calfskin 1864 foundry pour-book cleanly beside Julian Brooks's ultraviolet print on a timber sawhorse.\n\n"
                "HENRIK\n"
                "Clean level lines on those new stone footings, Dr. Hargrave. Not a millimeter off plumb, even in Goochland frost.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Thank you, Henrik; my first lawful five-year restructured payment cleared Monday morning, my east footings cured cleanly, and I still owe Halvorsen Manor zero favors. Now read page nineteen before twilight quits, Miss Reid. That Bahamian escrow lawyer made a remarkable mistake weaponizing the exact Nathaniel Hargrave wording I insisted you counter-initial two weeks ago.\n\n"
                "Vivienne taps three crisp November 1864 copperplate lines under Clara's flashlight beam. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_vivienne_hargrave",
                    50,
                    {
                        "location": "alderbrook_hall_conservatory_ruins",
                        "emotional": "sovereign_earned_peace -> galvanized_equal_atlantic_ally",
                        "knowledge_gained": "celeste_bain_weaponized_beat_121_nathaniel_admission_and_pour_three_links_locket_to_nassau_sixth_seal",
                    },
                    "Vivienne Hargrave produces Thomas Hargrave's 1864 foundry pour-book linking Evelyn's locket, the Fourth Seal underside plate, and Bayshore's Sixth Medallion shipped to Charleston Wharf 14",
                )
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "Alloy Pour Three, November eleventh, eighteen sixty-four: seventy-one percent copper, trace Tidewater antimony. My great-great-grandfather poured exactly three brass pieces from that single furnace melt. Item one: Evelyn Reid's protective vervain locket for Henrik. Item two: the exterior underside plate of the mahogany Fourth Seal box. Item three: a Sixth Counterpart Brass Medallion ordered privately through Horace Whitaker's Nassau correspondent, bearing Thomas's private slanted-Roman foundry hallmark.\n\n"
                "CLARA leans sharp over the bottom margin entry, her eyes bright with sudden forensic clarity. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    25,
                    {
                        "location": "alderbrook_hall_conservatory_ruins",
                        "knowledge_gained": "pour_three_sixth_medallion_shipped_charleston_wharf_14_dec_21_1864",
                    },
                    "Clara reads Thomas Hargrave's December 21, 1864 Charleston Wharf 14 shipping dispatch for the Sixth Medallion",
                )
                + "\n\n"
                "CLARA\n"
                "Look at the dispatch date penciled right underneath item three, Damian: 'Dispatched south to Wharf Fourteen Charleston, December twenty-first, eighteen sixty-four.' Forty-eight hours AFTER Nathaniel drowned on the James River, yet commissioned five weeks BEFORE! That proves Horace Whitaker and Bayshore's Nassau agent were already waiting to lock down Charleston Wharf Fourteen before December nineteenth even happened!\n\n"
                "VIVIENNE HARGRAVE snaps the calfskin pour-book shut cleanly, tucking it firmly beneath her dark wool coat.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Exactly. And if Celeste Bain intends to flash my family's brass in Charleston claiming innocent nineteenth-century maritime underwriting, she can show it straight to my face. Drive back west tonight and see what Isabel Morales pulled out of South Carolina; I board tomorrow's morning train out of Richmond and meet you on Charleston's docks."
            )
        },
        "player_handoff": {
            "active_dilemma": "Thomas Hargrave's 1864 foundry pour-book proves Alloy Pour III cast Evelyn Reid's brass locket, the Fourth Seal box plate, AND Bayshore's Sixth Counterpart Medallion—shipped to Charleston Wharf 14 on Dec 21, 1864. Vivienne will meet them in Charleston by train tomorrow while Damian, Clara, and Henrik rush back to Bramwell Crossing to learn what Isabel Morales uncovered about Victor Delacroix's Southern Seaboard schism.",
            "prompt": "Drive two hours and fifty-five minutes back west to Bramwell Chronicle's glowing newsroom at 8:15 PM Tuesday night to hear what Isabel Morales's four-paper Atlantic bureau uncovered in Charleston.",
        },
    }

    return [
        (move_129, beat_129),
        (move_130, beat_130),
        (move_131, beat_131),
        (move_132, beat_132),
    ]


def _build_chunk_11_part2() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 133-136 (Press Room Without Favors, Salt Ahead Warmth Tonight, Leaving the County Seal, Lowcountry Fog and Palmetto Iron)."""

    # =========================================================================
    # BEAT 133: Press Room Without Favors (Tuesday, Dec 22, 2026 | 8:15 PM)
    # =========================================================================
    move_133 = (
        "Two hours and fifty-five minutes later at eight-fifteen Tuesday night inside the warm, "
        "ink-scented newsroom of the Bramwell Chronicle where Isabel Morales's four-paper "
        "Atlantic investigative bureau hums with late winter printers, I stand back calmly beside "
        "unshielded Clara and Henrik with both hands clear of her layout table. Listening without "
        "a hint of charm as Isabel reviews her forensic accountant's first audit sheet on our "
        "four-hundred-fifty-thousand-dollar conservation endowment, I ask her dryly what her "
        "Charleston stringer just wired up Route Twenty-Nine about Victor Delacroix's dock."
    )
    beat_133 = {
        "turn_metadata": {
            "beat_id": 133,
            "scene_title": "Press Room Without Favors",
            "location_id": "loc_bramwell_chronicle_newsroom",
            "in_world_timestamp": "2026-12-22T20:15:00Z",
            "in_world_day_label": "Tuesday, Dec 22, 2026 | 8:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 55 minutes",
            "calendar_check": "Advances monotonically +2h 55m from 2026-12-22T17:20:00Z to 2026-12-22T20:15:00Z; grounded inside Bramwell Chronicle's Atlantic bureau pressroom.",
            "why_cut_here": "Honors Isabel's unbought Season 2 four-paper Atlantic bureau status and real accountability ($450K conservation endowment audited clean with zero favors) while delivering crisp friction and naming our two key Charleston human actors (Graham Pinckney and unshielded Port Surveyor Simone Duval) ahead of tomorrow's drive south.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian, Clara, and Henrik want Isabel's verified Charleston intelligence on Wharf 14 before driving south at dawn; Isabel wants absolute editorial independence and refuses to act as Halvorsen Manor's advance scout.",
                    "what_if_they_fail": "Arriving in Charleston blind leaves Eleanor Marsh unable to split Victor Delacroix's local harbor trustees before his accelerated Southern Seaboard vote closes.",
                    "why_now": "8:15 PM Tuesday night; Isabel already booked her own independent press run south for Christmas Eve while Delacroix accelerates his coastal ballot.",
                },
                "value_charge_flip": "charleston_timeline: sixty_days_comfort -> accelerated_christmas_week_schism",
                "active_opposition_and_clock": "Victor Delacroix accelerating Charleston's Southern Seaboard schism vote; 14-day Jan 5 Nassau admiralty clock live.",
                "someone_behaves_badly": "Isabel cuts Henrik off flatly when he offers to share winter road logistics south, reminding both brothers coldly that she rides strictly on her four-paper bureau budget and prints Halvorsen Manor's own Beat 121 Nathaniel admission if it lands in public admiralty court.",
            },
            "core_problem": "Victor Delacroix is not waiting sixty days for Baltimore's Registry ultimatum; he has already accelerated a Christmas-week Southern Seaboard schism ballot while locking St. Michaels in his pocket and squeezing Savannah.",
            "pressure_and_dilemma": "Coordinate too closely with Isabel and she shuts the door on principle; let Delacroix frame Charleston's local trustees unchallenged and Savannah's nervous board flips before New Year's.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Isabel and Clara are both unshielded adults in the newsroom; Damian keeps complete voluntary restraint.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion exercised; Isabel's independent journalism remains explicitly exempt and respected.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Isabel's independent bureau accountant confirms Halvorsen Manor's $450,000 public conservation endowment cleared clean to the penny.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Isabel reveals Delacroix accelerated his Southern Seaboard ballot and identifies Senior Battery Trustee Graham Pinckney as the local fulcrum.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Isabel flags Port of Charleston Admiralty Surveyor Simone Duval, who logged 1864 Nassau blockade slips inside Wharf 14 right before Delacroix padlocked it.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "Isabel warns plainly that if Bayshore files Halvorsen Manor's Beat 121 Nathaniel admission onto public admiralty docket, her four Atlantic papers print every verified word.",
                },
            ],
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Her bureau's forensic accountant audited Halvorsen Manor's first $450,000 public conservation endowment tranche spotless to the penny",
                        "Victor Delacroix locked St. Michaels's Owen Gallagher behind closed doors and is pressuring Savannah's trustees into an accelerated Christmas-week coastal secession ballot",
                        "Senior Charleston Battery Trustee Graham Pinckney hates Delacroix's undisclosed $14M Palmetto note, and Port Surveyor Simone Duval catalogued 1864 Nassau blockade slips inside Wharf 14 right before Delacroix's padlock closed",
                    ],
                    "falsely_believes": [
                        "The Charleston-Nassau fight is strictly a multi-generational maritime banking and heritage trust power struggle"
                    ],
                    "hides": [
                        "Sharp professional respect for Clara's meticulous archival discipline, carefully kept separate from any warmth toward Damian"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian, Henrik, or hereditary vervain protocols"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Graham Pinckney and Port Surveyor Simone Duval are the exact two Charleston insiders who can open Wharf 14's 1864 harbor log cleanly",
                        "Isabel will drive south independently on her own press schedule and owe Halvorsen Manor nothing",
                    ],
                    "falsely_believes": [
                        "None; she writes both names cleanly onto her travel pad"
                    ],
                    "hides": [
                        "Quiet amusement watching Isabel keep Damian on a razor-short leash without blinking"
                    ],
                    "must_not_know": [
                        "That Bayshore already wired funds into Charleston Wharf 14's dock trust forty-eight hours ago"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Isabel will not accept logistical favors from Halvorsen Manor",
                        "Driving ten hours south tomorrow morning means leaving Bramwell's county seal behind before Christmas Eve",
                    ],
                    "falsely_believes": [
                        "None"
                    ],
                    "hides": [
                        "Dry respect for Isabel's incorruptible spine"
                    ],
                    "must_not_know": [
                        "How hostile Graham Pinckney will be toward northern visitors on Charleston's Battery"
                    ],
                },
            },
            "cause_and_effect": "Beat 132 (Vivienne proved Alloy Pour III shipped to Charleston Wharf 14 on Dec 21, 1864) -> Because Isabel Morales refuses Halvorsen travel favors while sharing her verified Charleston bureau intelligence naming accelerated schism timing, Battery Trustee Graham Pinckney, and Port Surveyor Simone Duval -> Damian, Clara, and Henrik lock in their dawn departure south after one last quiet winter night inside Halvorsen Manor.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Happily join the team road trip south to Charleston like a sidekick.",
                    "original_chosen_reaction": "Slap her accountant's clean audit of Halvorsen's $450,000 endowment onto the desk without smiling, refuse Henrik's travel offer flatly, warn them she will print Bayshore's admiralty filing against Halvorsen if it goes public, and hand Clara Graham Pinckney's and Simone Duval's names strictly as verified public-record leads.",
                    "new_light_reframe": "Preserves Isabel's *The Wire* / *Spotlight* journalistic integrity across all three seasons.",
                    "voice_fingerprint_check": "Brisk, flinty, fiercely unbought investigative bureau chief cadence.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Try to smooth over Isabel's sharp tone toward Henrik.",
                    "original_chosen_reaction": "Meet Isabel's boundary cleanly on equal terms, trade verified Alderbrook 1864 Pour Three public facts without begging for silence, and thank her crisply for Pinckney and Duval.",
                    "new_light_reframe": "Shows mutual adult respect between two formidable women who never blur their professional lines.",
                    "voice_fingerprint_check": "Crisp, direct Clara Reid poise.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Dry appreciation watching Isabel keep every single wall up after Creek Tavern—real earned respect rather than convenient compliance.",
                    "whole_life_pressure": "Ten-hour winter drive to South Carolina at dawn while keeping Clara safe four hundred miles past Bramwell's county seal.",
                    "sensory_perceptions": {
                        "sight": "Four Atlantic regional mastheads pinned beside Isabel's blinking wire desk and fresh green checkmarks across her endowment audit.",
                        "hearing": "Laser printers humming steadily and Isabel's ballpoint tapping hard against yellow legal paper.",
                        "touch_and_kinesthetics": "Warm brick wall solid behind his wool coat shoulders.",
                        "smell": "Fresh printer toner, strong burnt newsroom coffee, and sleet drying on wool.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": [
                        "Standing on the courthouse steps in Beat 60 hearing Isabel vow to keep a live notebook trained on Halvorsen Manor's gate forever."
                    ],
                    "emotions": {
                        "surface_emotion": "Mild, unhurried amusement",
                        "hidden_underlying_emotion": "Genuine respect for a reporter who cannot be bought or intimidated",
                    },
                    "needs": ["Note Graham Pinckney and Simone Duval cleanly and get Clara home out of the sleet before midnight"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Ironclad professional vigilance guarding her brand-new four-paper Atlantic bureau from a single whisper of conflict.",
                    "whole_life_pressure": "Her Richmond editor wants two thousand clean words on Palmetto Exchange Bank's offshore maritime links before New Year's Eve.",
                    "sensory_perceptions": {
                        "sight": "Henrik Halvorsen backing off cleanly half a pace when she refuses his road offer.",
                        "hearing": "The Charleston stringer's fax tray finishing another thick shipping-registry batch.",
                        "touch_and_kinesthetics": "Warm blue layout pencil balanced cleanly between ink-stained fingers.",
                        "smell": "Newsprint ink, toner, and cold radiator heat.",
                        "taste": "Bitter vending-machine espresso.",
                    },
                    "triggered_memories": ["Throwing Hannah Greer's Washington press fellowship card right back into her face on Main Street in Beat 83."],
                    "emotions": {
                        "surface_emotion": "Flinty, brisk authority",
                        "hidden_underlying_emotion": "Quiet investigative thrill sensing the biggest Atlantic banking story of her young career",
                    },
                    "needs": ["Keep clear separation from Halvorsen Manor while trading verifiable public leads with Clara"],
                    "intentions": "Audit Halvorsen's endowment clean, reject shared travel, and pass Pinckney's and Duval's verified public roles to Clara.",
                    "internal_monologue": "Their four hundred fifty thousand dollar conservation endowment checked out spotless down to the bank wire, which honestly annoyed my accountant a little. Still, zero favors. Let Clara look up Graham Pinckney and Simone Duval; I am driving south on my own mileage card to blow Palmetto Exchange Bank wide open.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp analytical focus locking Pinckney and Duval straight into Eleanor Marsh's sixty-day exception clause.",
                    "whole_life_pressure": "Leaving Walter Hollis a complete two-week Vault One and Vault Two winter checklist before seven AM tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Isabel's crisp blue handwriting circling 'Wharf 14 — S. Duval, Admiralty Surveyor'.",
                        "hearing": "Sleet tapping softly along Main Street storefront glass.",
                        "touch_and_kinesthetics": "Cool brass fountain pen rolling cleanly between her fingers.",
                        "smell": "Fresh ink, paper, and warm cedar off Damian's coat.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Standing side by side with Isabel on Courthouse Square refusing to blink."],
                    "emotions": {
                        "surface_emotion": "Crisp, practical gratitude",
                        "hidden_underlying_emotion": "Warm relief knowing an incorruptible journalist is watching Charleston's docks too",
                    },
                    "needs": ["Record both Charleston names cleanly and return home to pack for dawn"],
                    "intentions": "Confirm Pinckney's Battery role and Duval's 1864 customs index cleanly.",
                    "internal_monologue": "Graham Pinckney hates Victor Delacroix's fourteen-million-dollar Palmetto debt, and Port Surveyor Simone Duval already saw eighteen sixty-four Nassau blockade slips inside Wharf Fourteen before the padlock slammed. That is our doorway into Charleston.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Steady fraternal calm taking Isabel's sharp refusal without an ounce of wounded pride.",
                    "whole_life_pressure": "Stiff scarred shoulder plus ten hours of winter interstate driving ahead at sunrise.",
                    "sensory_perceptions": {
                        "sight": "Isabel's Atlantic syndicate map pinned across the corkboard from Baltimore to Savannah.",
                        "hearing": "Isabel setting down clear editorial boundaries without hesitation.",
                        "touch_and_kinesthetics": "Car keys cool inside his coat pocket.",
                        "smell": "Newsprint and damp wool.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Remembering Charleston's brick wharves in December 1864."],
                    "emotions": {
                        "surface_emotion": "Dry, courteous poise",
                        "hidden_underlying_emotion": "Genuine respect for Isabel's grit",
                    },
                    "needs": ["Respect Isabel's refusal cleanly and finalize dawn travel prep with Clara and Damian"],
                    "intentions": "Acknowledge Isabel's boundary with dry grace and confirm Eleanor Marsh is flying ahead to Charleston.",
                    "internal_monologue": "Not a shred of softness in Isabel Morales, and thank heaven for it. She will keep Victor Delacroix, Celeste Bain, and both of us honest down on that harbor.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. BRAMWELL CHRONICLE NEWSROOM - NIGHT\n\n"
                "Four Atlantic regional mastheads line the corkboard beside humming printers. ISABEL taps a green-stamped forensic accounting sheet flat on her layout desk opposite unshielded CLARA, HENRIK, and Damian.\n\n"
                "ISABEL\n"
                "Before anybody gets sentimental, my bureau accountant finished auditing the first tranche of Halvorsen Manor's four-hundred-fifty-thousand-dollar conservation endowment this afternoon. Clean to the penny, zero hidden liens, and no, you do not get a gold star for paying what you signed. Now hear what my Charleston stringer just pulled off South Carolina chancery filings.\n\n"
                "Isabel slides two curling harbor wire sheets across the blotter toward Clara, keeping cool distance from Damian. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_isabel",
                    25,
                    {
                        "location": "bramwell_chronicle_newsroom",
                        "knowledge_gained": "audited_450k_endowment_clean_and_identified_graham_pinckney_and_simone_duval_in_charleston",
                    },
                    "Isabel Morales confirms Halvorsen's $450K conservation endowment audited spotless and shares verified Charleston bureau leads naming Graham Pinckney and Simone Duval",
                )
                + "\n\n"
                "ISABEL\n"
                "Victor Delacroix is not waiting sixty days for Baltimore's ultimatum. He already locked St. Michaels's Owen Gallagher behind closed doors and pushed an accelerated Southern Seaboard secession vote onto Christmas week to rattle Savannah's nervous board before New Year's. Worse, my dock tipster says Delacroix's chancery padlock sealed Wharf Fourteen's nineteenth-century vault forty-eight hours ago.\n\n"
                "HENRIK\n"
                "We leave at sunrise tomorrow, Isabel. Since sleet is icing Route Twenty-Nine down through North Carolina, we can share highway updates south if your bureau sedan runs behind ours.\n\n"
                "ISABEL cuts Henrik off flatly without lifting her pencil from her yellow pad.\n\n"
                "ISABEL\n"
                "No convoy, Henrik, and zero shared itineraries. I drive south to Charleston strictly on my four-paper syndicate budget, I owe Halvorsen Manor nothing, and if Celeste Bain puts your December seventh Nathaniel Hargrave admission onto public federal admiralty docket, my front page prints every verified word. Clear?\n\n"
                "CLARA\n"
                "Crystal clear, Isabel; we would not want it any other way. Who inside Charleston still has eyes on Wharf Fourteen's vault?\n\n"
                "ISABEL circles two crisp lines in blue grease pencil and pushes the note cleanly to Clara.\n\n"
                "ISABEL\n"
                "Two verified public names. First: Graham Pinckney, fifty-nine, Senior Preservation Trustee on Charleston's Battery Board, furious over Delacroix hiding a fourteen-million-dollar Palmetto note from local trustees. Second: Simone Duval, thirty-seven, Port of Charleston Admiralty Surveyor, who indexed eighteen sixty-four Nassau blockade slips inside Wharf Fourteen three days before Delacroix slammed the iron door. Talk to them in daylight, Clara, because I am hunting Palmetto Exchange Bank's offshore wire trail all the way to the pier."
            )
        },
        "player_handoff": {
            "active_dilemma": "Isabel audited Halvorsen's $450K conservation endowment clean without offering favors, warned that Delacroix accelerated Charleston's Southern Seaboard schism vote into Christmas week, and gave Clara two decisive Charleston leads: Senior Battery Trustee Graham Pinckney and Port Surveyor Simone Duval.",
            "prompt": "Return to Halvorsen Manor's quiet upstairs bedroom at 10:40 PM Tuesday night before tomorrow's dawn departure south—sharing an unhurried, unshielded evening with Clara ahead of leaving Bramwell County's safe seal for hostile Charleston docks.",
        },
    }

    # =========================================================================
    # BEAT 134: Salt Ahead, Warmth Tonight (Tuesday, Dec 22, 2026 | 10:40 PM)
    # =========================================================================
    move_134 = (
        "Two hours and twenty-five minutes later at ten-forty Tuesday night upstairs in Halvorsen "
        "Manor's quiet firelit bedroom while winter sleet hushes against tall dark panes and "
        "Henrik banks the downstairs oak grate ahead of our seven-thirty dawn drive south, I set "
        "my travel coat neatly across the oak chair beside two packed leather bags. Crossing "
        "slowly to unshielded Clara beside the warm hearth with zero armor and zero deflection "
        "left between us, I slide one palm gently along her warm cheek and admit softly that "
        "watching Celeste Bain twist our honest December seventh signature into a fourteen-day "
        "admiralty blade almost made me miss the simpler days when enemies only brought silver darts."
    )
    beat_134 = {
        "turn_metadata": {
            "beat_id": 134,
            "scene_title": "Salt Ahead, Warmth Tonight",
            "location_id": "loc_halvorsen_manor_upstairs_bedroom",
            "in_world_timestamp": "2026-12-22T22:40:00Z",
            "in_world_day_label": "Tuesday, Dec 22, 2026 | 10:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 25 minutes",
            "calendar_check": "Advances monotonically +2h 25m from 2026-12-22T20:15:00Z to 2026-12-22T22:40:00Z; grounded inside Halvorsen Manor's upstairs bedroom.",
            "why_cut_here": "Delivers Consensual Adult Intimacy Sequence #1 honoring the binding 50% non-graphic soft-erotic literary prose / 50% crisp HBO fade-to-black rule while deepening Season 3's core free-will theme: tomorrow they cross four hundred miles outside Bramwell's county seal where Clause Four's county border no longer polices Damian—only their chosen bilateral covenant does.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian wants quiet honesty with Clara before stepping back into hostile coastal politics; Clara wants to anchor Damian in chosen restraint rather than letting Bain's legal ambush wake his old defensive cynicism.",
                    "what_if_they_fail": "Carrying bitterness about Beat 121's honest admission south into Charleston risks eroding Damian's hard-won discipline when an unshielded witness crosses his path outside Virginia.",
                    "why_now": "10:40 PM Tuesday night—their last quiet night inside Halvorsen Manor before ten hours of winter road toward Charleston's docks.",
                },
                "value_charge_flip": "cynical_sting: resurfacing -> anchored_in_unshielded_chosen_warmth",
                "active_opposition_and_clock": "14-day Nassau recoupment clock (Jan 5); Delacroix's accelerated Christmas-week schism vote awaiting ten hours south.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Honesty just carried a steep transatlantic price, and tomorrow they leave Bramwell's county boundary behind for Charleston's harbor.",
            "pressure_and_dilemma": "Cling to old defensive armor before stepping into Charleston, or stay open, unshielded, and anchored in chosen partnership.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara's brass locket stays locked inside Vault Two downtown; she stands wholly unshielded by free choice.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Clara reminds Damian warmly that their bilateral covenant and 'Close the ledger' travel with them past Bramwell's county line into South Carolina.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Halvorsen Manor stands secure and permanently ratified behind them while they travel south.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Charleston's accelerated harbor crisis waits past dawn.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Alloy Pour Three connects Evelyn's Vault Two locket directly to Charleston Wharf 14.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "Fourteen days remain until January 5; tonight belongs solely to chosen stillness before departure.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian felt the sharp irony of Beat 121's honest restitution signature being turned into Bain's legal hook, yet never once wished he had lied to Vivienne",
                        "Tomorrow they cross four hundred miles out of Virginia's county jurisdiction where only chosen free-will discipline binds him",
                    ],
                    "falsely_believes": [
                        "None; she meets him wholly clear-eyed and warm"
                    ],
                    "hides": [
                        "Deep quiet certainty touching his cheek and guiding his mouth down to hers"
                    ],
                    "must_not_know": [
                        "What morning bombshell Martin Galloway is about to bring to their kitchen door at 7:20 AM"
                    ],
                },
            },
            "cause_and_effect": "Beat 133 (Isabel's Charleston bureau gave them Graham Pinckney and Simone Duval ahead of dawn departure) -> Because Damian and unshielded Clara anchor their chosen restraint and mutual warmth in firelit intimacy before leaving Virginia's county seal -> Both wake grounded and unified for Beat 135's sharp morning departure and Galloway's wire warning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Deliver a saccharine pep talk ignoring the real sting of Bain's legal ambush.",
                    "original_chosen_reaction": "Laugh warmly at Damian's dry nostalgia for simpler dart rifles, name the exact reason Beat 121's honesty just won Vivienne Hargrave's floor safe for them, and initiate slow, unhurried adult intimacy with tender candor and zero armor before crisp fade-to-black.",
                    "new_light_reframe": "Balances non-graphic soft-erotic literary prose with grounded adult parity and HBO fade-to-black restraint.",
                    "voice_fingerprint_check": "Wry, tender, wholly sovereign Clara Reid cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep quiet grounding feeling Clara's warm unshielded palms settle against his collarbone after a brutal afternoon of transatlantic legal maneuvering.",
                    "whole_life_pressure": "Seven-thirty AM departure south into freezing mountain rain and fourteen days until January 5.",
                    "sensory_perceptions": {
                        "sight": "Amber oak firelight moving gently across dark walnut wainscot, packed leather satchels by the door, and Clara's luminous clear eyes smiling close.",
                        "hearing": "Winter sleet tapping soft against window glass and Clara's unhurried low murmur right beside his lips.",
                        "touch_and_kinesthetics": "Warm skin beneath soft knit wool, gentle fingertips threading into his dark hair, and steady unhurried heartbeat beneath his palm.",
                        "smell": "Applewood smoke, clean winter linen, and faint cedar warmth on her throat.",
                        "taste": "Warm lips and quiet stillness.",
                    },
                    "triggered_memories": [
                        "Realizing every hard honest step from Beat 12 to Beat 124 built something neither Richmond nor Nassau can price."
                    ],
                    "emotions": {
                        "surface_emotion": "Wry, devoted calm",
                        "hidden_underlying_emotion": "Deep unarmored stillness choosing this warmth above every century of hollow control",
                    },
                    "needs": ["Stay wholly present with Clara before morning sends them south to Charleston"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Effortless sovereign ease meeting Damian skin-to-skin with zero brass shield and zero hesitation.",
                    "whole_life_pressure": "Walter Hollis's winter archive checklist folded neatly inside her leather satchel for seven AM drop-off.",
                    "sensory_perceptions": {
                        "sight": "Hearthlight softening the sharp line of Damian's jaw as old guarded tension eases out of his shoulders.",
                        "hearing": "Soft crackle of oak coals and the quiet hush of freezing sleet outside.",
                        "touch_and_kinesthetics": "His steady palms resting warm along her waist and ribs while his mouth traces slow down her neck and collarbone.",
                        "smell": "Oak woodsmoke, crisp wool, and winter night air.",
                        "taste": "Warmth against her mouth.",
                    },
                    "triggered_memories": ["Standing beside him in Goochland and on Mill Creek Bridge knowing he chose free will when nobody could force him."],
                    "emotions": {
                        "surface_emotion": "Warm, teasing tenderness",
                        "hidden_underlying_emotion": "Fearless chosen devotion anchoring both of them before leaving Virginia",
                    },
                    "needs": ["Draw him close in unhurried warmth and remind him that Beat 121's honesty already paid them back at Alderbrook"],
                    "intentions": "Anchor his resolve with dry warmth and lead him slowly into the firelit linen before dawn.",
                    "internal_monologue": "Celeste Bain thinks weaponizing our December seventh truth breaks our footing; she has no idea that exact honesty just put Thomas Hargrave's foundry ledger in our hands. Leave Nassau outside in the sleet tonight, Damian. Come here.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT\n\n"
                "Sleet murmurs along dark glass while oak coals glow amber in the hearth beside two packed leather satchels. Unshielded CLARA leans softly into Damian's warm palm, her dark wool cardigan slipping easy off her collar as she smiles up at him with dry, luminous tenderness. "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    50,
                    {
                        "location": "halvorsen_manor_upstairs_bedroom",
                        "emotional": "permanent_sovereign_home_in_snow -> anchored_chosen_warmth_before_charleston",
                    },
                    "Damian sets aside frustration over Bain weaponizing Beat 121's honesty and meets unshielded Clara in unhurried, devoted restraint",
                )
                + "\n\n"
                "CLARA\n"
                "Honestly, Damian, nostalgic for silver darts already? Look at what that plain-English December seventh signature actually bought us three hours ago in Goochland: Vivienne Hargrave opened her floor safe and handed us Thomas Hargrave's Alloy Pour Three ledger on her own two feet. Celeste Bain only sees an admiralty clause; she cannot read people half as well as she reads maritime wax. Come closer.\n\n"
                "She lifts both warm hands smoothly to unbutton the top of his charcoal linen collar, drawing his mouth down to hers in a slow, lingering kiss rich with quiet heat and unhurried ease. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {
                        "location": "halvorsen_manor_upstairs_bedroom",
                        "emotional": "luminous_unsealed_sovereignty -> deeply_anchored_unshielded_intimacy",
                    },
                    "Unshielded Clara initiates unhurried, consensual gothic warmth affirming their bilateral covenant travels past Virginia's county seal",
                )
                + "\n\n"
                "CLARA\n"
                "Slow, Damian. Let your hands stay warm right along my waist and ribs while the knit slides off my shoulder. Tomorrow morning we drive four hundred miles past Bramwell's granite county marker into Charleston, where no county court watches your eyes except our own word. Feel how steady my pulse stays right underneath your lips.\n\n"
                "Warm firelight glides softly over her neck and collarbone as Damian's mouth traces unhurriedly from her lips along the curve of her jaw down to the warm hollow of her throat. Every caress lingers in patient restraint while her breath warms his cheek and her fingers thread gently into the dark hair at his nape.\n\n"
                "CLARA\n"
                "Right there. Stay wholly still against me while this fire settles low and the winter rain stays outside the shutters. No Bahamian lawyers, no harbor injunctions, no brass locket resting cold between us. Just warm skin, steady breath, your lips lingering gently along my throat, and two stubborn adults who chose every honest mile of this bed. Hold me close until sunrise.\n\n"
                "Her mouth finds his again in unhurried, deep warmth as firelight softens the curve of her shoulder and he draws her gently across the dark linen.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "After a grounded, unshielded night of chosen warmth inside Halvorsen Manor, morning arrives on Wednesday, Dec 23—ten hours of winter highway south to Charleston await.",
            "prompt": "Fast-forward eight hours and forty minutes across the fade-to-black to 7:20 AM Wednesday morning in Halvorsen Manor's sunlit kitchen for coffee with Clara and Henrik as Sheriff Cole Harlan and Investigator Martin Galloway arrive before departure.",
        },
    }

    # =========================================================================
    # BEAT 135: Leaving the County Seal (Wednesday, Dec 23, 2026 | 7:20 AM)
    # =========================================================================
    move_135 = (
        "Eight hours and forty minutes across the fade-to-black to seven-twenty crisp Wednesday "
        "morning inside Halvorsen Manor's frost-bright kitchen, I slice warm sourdough calmly "
        "beside unshielded Clara in my dark rolled-cuff sweater as she pours real dark roast "
        "coffee while Henrik folds our South Carolina highway atlas neatly beside his stiff "
        "scarred left shoulder. Stepping smoothly to unlatch the sunlit terrace door when "
        "Sheriff Cole Harlan's clean county cruiser crunches up the gravel directly ahead of "
        "Martin Galloway's salt-streaked blue state sedan, I hand both men hot stoneware mugs "
        "and ask Galloway dryly what kept him awake beside his leaking Blue Ridge radiator all night."
    )
    beat_135 = {
        "turn_metadata": {
            "beat_id": 135,
            "scene_title": "Leaving the County Seal",
            "location_id": "loc_halvorsen_manor_kitchen",
            "in_world_timestamp": "2026-12-23T07:20:00Z",
            "in_world_day_label": "Wednesday, Dec 23, 2026 | 7:20 AM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 40 minutes",
            "calendar_check": "Advances monotonically +8h 40m from 2026-12-22T22:40:00Z to 2026-12-23T07:20:00Z; grounded inside Halvorsen Manor's kitchen on Wednesday morning, Dec 23.",
            "why_cut_here": "Executes the crisp HBO morning-after cut straight out of Beat 134's fade-to-black into high-signal investigative urgency: Sheriff Harlan locks down Bramwell's Vault One, Vault Two (Clara's brass locket + Vivienne's dormant winter seed vial), and Clerk Hollis while away, AND rural-exile Investigator Galloway drops a chilling wire lead from Hannah Greer's Richmond proffer—a Bayshore Nassau-Cayman wire hit Charleston Wharf 14's dock trust forty-eight hours ago!",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Galloway wants Damian, Clara, and Henrik to know before crossing the South Carolina line that Bayshore and Victor Delacroix are NOT independent enemies; Harlan wants Bramwell's Vault One and Vault Two custody checklist signed cleanly before they leave.",
                    "what_if_they_fail": "Walking into Charleston assuming Victor Delacroix and Celeste Bain are hostile rivals walks Eleanor Marsh straight into a coordinated ambush.",
                    "why_now": "7:20 AM Wednesday morning—minutes before Damian, Clara, and Henrik depart ten hours south to Charleston.",
                },
                "value_charge_flip": "atlantic_rivals_assumption: separate_fronts -> secret_financial_collusion_revealed",
                "active_opposition_and_clock": "Bayshore Nassau-Cayman wire already landed in Charleston Wharf 14's dock trust 48 hours ago; Jan 5 Nassau recoupment clock and Christmas-week Charleston schism ticking.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Celeste Bain pretended yesterday that Bayshore was merely an impartial offshore admiralty creditor, yet federal proffer banking logs show a Bayshore Nassau-Cayman wire landed straight inside Charleston Wharf 14's dock trust forty-eight hours ago.",
            "pressure_and_dilemma": "Leave Bramwell protected under Harlan and Hollis while heading into a coordinated Charleston trap where both Delacroix and Nassau share money.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara's brass locket stays sealed inside Vault Two under Walter Hollis and Sheriff Harlan while she travels south wholly unshielded.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Clara heads south unshielded beside Damian with complete mutual parity.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Sheriff Harlan guarantees Bramwell's 312 waterworks acres, $450K conservation ledger, and Vault One stay spotless during their absence.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Galloway exposes a 48-hour-old Bayshore wire entering Charleston Wharf 14's dock trust—proving Delacroix's schism has Nassau cash behind it.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Connects Bayshore Maritime Holdings directly to Charleston's Wharf 14 dock account.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "13 days remaining on Bain's January 5 recoupment clock as they depart Virginia.",
                },
            ],
            "who_knows_what": {
                "npc_investigator_galloway": {
                    "knows": [
                        "Overnight Richmond federal clearing traces off Hannah Greer's proffer flagged a two-point-six-million-dollar bridge wire routed from Bayshore's Cayman-Nassau account straight into Charleston Wharf 14's private dock trust forty-eight hours ago",
                        "His rural Virginia state badge stops at the North Carolina border, so he cannot arrest Delacroix personally",
                    ],
                    "falsely_believes": [
                        "Bayshore is simply bankrolling Victor Delacroix's legal fees to stall Baltimore past January 5"
                    ],
                    "hides": [
                        "Gruff fatherly worry watching Clara head south into deep coastal water without a state cruiser behind her"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik"
                    ],
                },
                "npc_deputy_harlan": {
                    "knows": [
                        "Walter Hollis signed off Clara's winter Archive custody sheet covering Vault One's Fourth Seal box and Vault Two's locket and seed vial",
                        "Main Street and the 312 municipal watershed acres are locked solid while they travel south",
                    ],
                    "falsely_believes": [
                        "They will be back in Bramwell before New Year's Eve"
                    ],
                    "hides": [
                        "Quiet county pride holding the home fort clean"
                    ],
                    "must_not_know": [
                        "Supernatural elements behind Halvorsen Manor"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Bayshore wired $2.6M into Wharf 14's dock trust forty-eight hours ago—meaning Bain and Delacroix are financially entangled",
                        "Vault One, Vault Two, and Halvorsen Manor are in rock-steady county hands under Harlan and Hollis",
                    ],
                    "falsely_believes": [
                        "None"
                    ],
                    "hides": [
                        "Quiet morning glow wearing Damian's rolled dark sweater before slipping into her winter travel coat"
                    ],
                    "must_not_know": [
                        "Whether Graham Pinckney knows about the 48-hour Bayshore bridge wire"
                    ],
                },
            },
            "cause_and_effect": "Beat 134 (Damian and Clara anchored their chosen covenant before leaving Virginia) -> Because Galloway arrives at 7:20 AM revealing a $2.6M Bayshore Nassau-Cayman bridge wire hit Charleston Wharf 14's dock trust forty-eight hours ago while Sheriff Harlan secures Bramwell's vaults -> Damian, Clara, and Henrik drive ten hours south knowing Bain and Delacroix share offshore money.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Offer to break jurisdiction and illegally come along to Charleston with his gun.",
                    "original_chosen_reaction": "Stay squarely inside his grounded rural-exile ethics: hand them the verified federal wire number on a scrap of yellow legal pad, remind Damian dryly that his Virginia badge stops at the state line, and promise to hold the Richmond proffer fire hot from his clanking radiator desk.",
                    "new_light_reframe": "Honors *The Wire* institutional realism and keeps Galloway's Season 2 exile choice meaningful.",
                    "voice_fingerprint_check": "Dry, grounded, unsentimental Martin Galloway cadence.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Seem flustered being caught wearing Damian's sweater in front of Sheriff Harlan.",
                    "original_chosen_reaction": "Pour Harlan and Galloway fresh dark coffee with effortless morning-after poise in Damian's rolled knit cuffs, hand Harlan her crisp Archive winter checklist, and immediately connect the $2.6M bridge wire to Isabel's Charleston hunt.",
                    "new_light_reframe": "Mirrors Beat 13 and Beat 125's signature Clara morning-after confidence.",
                    "voice_fingerprint_check": "Warm, crisp, unruffled Clara Reid voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet domestic warmth cutting cleanly into razor strategic focus the second Galloway names Bayshore's $2.6M Wharf 14 bridge wire.",
                    "whole_life_pressure": "Ten-hour interstate run south to Charleston Harbor before dusk fog settles.",
                    "sensory_perceptions": {
                        "sight": "Crisp frost sparkling over white oak outside, Clara's rolled dark knit sleeves warming her stoneware mug, and Galloway's yellow legal slip.",
                        "hearing": "Coffee pouring steady, Henrik zipping a canvas road bag, and Harlan's radio murmured low on his hip.",
                        "touch_and_kinesthetics": "Warm sourdough crust and cool marble island edge.",
                        "smell": "Fresh dark roast coffee, toasted bread, and cold pine air from the open terrace door.",
                        "taste": "Rich black coffee.",
                    },
                    "triggered_memories": [
                        "Waking up to crisp morning light beside Clara in Beat 13 and Beat 125 right before the next storm broke."
                    ],
                    "emotions": {
                        "surface_emotion": "Easy, razor-alert calm",
                        "hidden_underlying_emotion": "Quiet gratitude for honest allies guarding Bramwell Crossing while they head south",
                    },
                    "needs": ["Pocket Galloway's wire routing reference cleanly and hit the highway south with Clara and Henrik"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Exile-desk stubbornness refusing to let an offshore banker slip past his watch without leaving a paper trail.",
                    "whole_life_pressure": "Three hours of sleep and a federal grand jury subpoena call on Grant Whitaker scheduled for ten AM.",
                    "sensory_perceptions": {
                        "sight": "Clara completely relaxed and unshielded pouring decent coffee while Henrik secures the manor locks.",
                        "hearing": "Harlan confirming county patrol rotations on Main Street.",
                        "touch_and_kinesthetics": "Warm stoneware mug thawing stiff winter knuckles.",
                        "smell": "Fresh coffee and toasted sourdough.",
                        "taste": "Strong black roast.",
                    },
                    "triggered_memories": ["Turning down Richmond's white-collar desk in Beat 122 so he could keep watching clean."],
                    "emotions": {
                        "surface_emotion": "Gruff, dry vigilance",
                        "hidden_underlying_emotion": "Steady respect for how cleanly Bramwell Crossing now stands on its own feet",
                    },
                    "needs": ["Hand Clara the Bayshore-to-Wharf 14 bridge wire reference and remind Damian his Virginia authority stays north of the line"],
                    "intentions": "Deliver the $2.6M bridge wire intelligence bluntly before they roll down Mill Creek Road.",
                    "internal_monologue": "Two point six million wired from Bayshore's Cayman-Nassau clearing hub straight into Charleston Wharf Fourteen's dock trust forty-eight hours ago. Celeste Bain and Victor Delacroix are playing a two-man shell game, and Isabel Morales is going to love this routing number.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "Full-Sheriff pride keeping Bramwell Crossing buttoned tight.",
                    "whole_life_pressure": "Christmas Eve traffic patrol roster waiting back at the county desk.",
                    "sensory_perceptions": {
                        "sight": "Clara's neatly tabbed Vault One and Vault Two custody checklist signed beside Clerk Hollis's stamp.",
                        "hearing": "Galloway laying down his yellow routing slip on marble.",
                        "touch_and_kinesthetics": "Warm mug in gloved palm.",
                        "smell": "Fresh coffee and frost air.",
                        "taste": "Good dark roast.",
                    },
                    "triggered_memories": ["Standing on Old Mill Creek Bridge two weeks ago when county commissioners dropped the Acting prefix."],
                    "emotions": {
                        "surface_emotion": "Calm, dependable ease",
                        "hidden_underlying_emotion": "Genuine small-town warmth wishing them safe roads south",
                    },
                    "needs": ["Collect Clara's custody checklist and reassure them Vault One and Vault Two stay guarded"],
                    "intentions": "Confirm Hollis has both vault seals logged and keep Main Street rock steady.",
                    "internal_monologue": "Vault One holds the Charter and Fourth Seal box, Vault Two holds Clara's locket and Dr. Hargrave's winter seeds, and my deputies run twenty-minute passes past Main Street. Go handle Charleston clean.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Morning-after clarity snapping seamlessly into sharp investigative command.",
                    "whole_life_pressure": "Grabbing her wool trousers and coat upstairs inside three minutes so they beat Richmond highway traffic.",
                    "sensory_perceptions": {
                        "sight": "Galloway's clipped handwriting: '$2.6M B.M.H. Nassau-Cayman -> Wharf 14 Dock Trust, Dec 21'.",
                        "hearing": "Henrik checking tire chains in the mudroom.",
                        "touch_and_kinesthetics": "Soft warm cuffs of Damian's dark sweater folded cleanly back from her wrists.",
                        "smell": "Dark coffee and crisp frost.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Waking up in Damian's linen shirt on Sunday morning in Beat 13 right before Arthur Penn tried locking the vault."],
                    "emotions": {
                        "surface_emotion": "Warm, luminous poise",
                        "hidden_underlying_emotion": "Sharp strategic exhilaration seeing Bayshore's hidden hand on Charleston's dock",
                    },
                    "needs": ["Verify Vault Two stays locked under Hollis and Harlan and carry Galloway's wire clue south to Eleanor Marsh and Isabel"],
                    "intentions": "Thank Harlan and Galloway cleanly and connect the $2.6M wire to Celeste Bain's arrival.",
                    "internal_monologue": "Two point six million from Nassau straight into Wharf Fourteen forty-eight hours before Celeste Bain landed on my steps. So much for Bayshore's impartial maritime neutrality. Give me three minutes to pull my coat on; Charleston is going to be very interesting.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR KITCHEN - MORNING\n\n"
                "Bright winter frost glitters across glass panes. Unshielded CLARA, relaxed in Damian's rolled-cuff dark knit sweater, pours fresh coffee beside HENRIK's folded South Carolina highway atlas as SHERIFF COLE HARLAN and INVESTIGATOR GALLOWAY step in off the terrace.\n\n"
                "SHERIFF COLE HARLAN\n"
                "Good morning, Clara, gentlemen; thank you for decent coffee. Clerk Hollis countersigned your winter custody checklist at six-forty-five sharp. Vault One holds the ratified Charter and the mahogany Fourth Seal box, Vault Two holds your retired brass locket and Dr. Hargrave's dormant seed vial, and my deputies are running twenty-minute checks past the archive and your three hundred twelve watershed acres until you return.\n\n"
                "CLARA slides a crisp mug toward Galloway, smiling warmly across the marble island. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_clara",
                    25,
                    {
                        "location": "halvorsen_manor_kitchen",
                        "clothing_appearance": "damian_dark_knit_sweater_rolled_cuffs_no_locket",
                        "emotional": "deeply_anchored_unshielded_intimacy -> clear_morning_strategic_poise",
                    },
                    "Unshielded Clara transitions calmly from morning-after ease into Charleston departure readiness",
                )
                + "\n\n"
                "CLARA\n"
                "Thank you, Cole; tell Walter not to let anyone touch County Asset Tag four-oh-nine while I am south. Now Martin, you did not drive up Mill Creek Road at seven-twenty in freezing frost just to inspect my toast.\n\n"
                "INVESTIGATOR GALLOWAY sets a crisp folded yellow legal slip squarely beside Damian's coffee mug, gruff and unsentimental. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_investigator_galloway",
                    50,
                    {
                        "location": "halvorsen_manor_kitchen",
                        "knowledge_gained": "greer_proffer_flagged_2_6m_bayshore_nassau_wire_into_charleston_wharf_14_dock_trust",
                    },
                    "Investigator Galloway delivers Richmond proffer clearing data showing Bayshore wired $2.6M straight into Charleston Wharf 14's dock trust forty-eight hours ago",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Stayed up beside my clanking Blue Ridge radiator cross-checking Hannah Greer's Richmond proffer bank appendices. Forty-eight hours ago, the exact morning Celeste Bain boarded her Nassau flight, a Bayshore Cayman-Nassau clearing shell wired two point six million dollars straight into Charleston Wharf Fourteen's private dock trust. Do not walk onto South Carolina piers assuming Victor Delacroix and Celeste Bain are fighting separate wars.\n\n"
                "HENRIK straightens beside his canvas road bag, rolling his stiff scarred left shoulder once under gray wool.\n\n"
                "HENRIK\n"
                "Two point six million into Wharf Fourteen forty-eight hours before Bain arrived on our steps. That explains why Delacroix padlocked his own warehouse before Baltimore's letters even arrived. You coming south with us, Martin?\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "My Virginia exile badge stops dead at the North Carolina state line, Henrik, and Grant Whitaker's grand jury calls at ten sharp. Pass that routing reference to Eleanor Marsh and Isabel Morales on clean ground, and remember one thing four hundred miles past Bramwell's stone: keep your hands just as clean in Charleston as you kept them here.\n\n"
                "CLARA\n"
                "Give me three minutes to change into wool trousers, gentlemen. Eleanor Marsh and Savannah's Lydia Brennan are waiting on Charleston's Battery at five-fifteen sharp."
            )
        },
        "player_handoff": {
            "active_dilemma": "With Bramwell Crossing's Vault One, Vault Two, and 312 municipal acres locked solid under Sheriff Harlan and Clerk Hollis, Galloway revealed a $2.6M Bayshore Nassau-Cayman wire landed in Charleston Wharf 14's dock trust 48 hours ago—exposing secret financial ties between Celeste Bain and Victor Delacroix.",
            "prompt": "Fast-forward nine hours and fifty-five minutes south to 5:15 PM dusk along Charleston's fog-draped Battery promenade to meet Eleanor Marsh, Savannah's Lydia Brennan, and Senior Charleston Battery Preservation Trustee Graham Pinckney.",
        },
    }

    # =========================================================================
    # BEAT 136: Lowcountry Fog and Palmetto Iron (Wednesday, Dec 23, 2026 | 5:15 PM)
    # =========================================================================
    move_136 = (
        "Nine hours and fifty-five minutes later at five-fifteen Wednesday dusk along Charleston's "
        "fog-draped Battery promenade where salt air curls past black wrought-iron seawall rails "
        "and centuries-old live oaks, I step unhurriedly off the brick walk beside unshielded Clara "
        "and Henrik with both hands tucked calm inside my dark wool coat and zero compulsion. "
        "Catching the sharp herbal sting of hereditary vervain rising off Eleanor Marsh, Savannah's "
        "Lydia Brennan, and a silver-haired fifty-nine-year-old Charleston patrician leaning over "
        "a rolled harbor map, I greet Senior Battery Trustee Graham Pinckney cleanly without "
        "offering a handshake he has not yet chosen to take."
    )
    beat_136 = {
        "turn_metadata": {
            "beat_id": 136,
            "scene_title": "Lowcountry Fog and Palmetto Iron",
            "location_id": "loc_charleston_battery_promenade",
            "in_world_timestamp": "2026-12-23T17:15:00Z",
            "in_world_day_label": "Wednesday, Dec 23, 2026 | 5:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 55 minutes",
            "calendar_check": "Advances monotonically +9h 55m from 2026-12-23T07:20:00Z to 2026-12-23T17:15:00Z; grounded along Charleston's Battery promenade overlooking Charleston Harbor.",
            "why_cut_here": "Launches the Charleston half of Season 3 Act I with razor-sharp Lowcountry prestige-TV friction: introduces Senior Battery Preservation Trustee Graham Pinckney (59), who loathes Victor Delacroix's secret $14M debt yet frostily resents BOTH Baltimore interference and two Virginia immortals walking Charleston's seawall—while Lydia Brennan warns Savannah's board gave her only 72 hours before considering Delacroix's schism!",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Eleanor Marsh, Clara, and Lydia Brennan want Graham Pinckney to invoke Charleston's local Battery trustees against Victor Delacroix before Savannah's 72-hour board clock breaks; Pinckney wants hard verified Charleston proof rather than Northern lectures or Halvorsen charm.",
                    "what_if_they_fail": "If Pinckney refuses to open Wharf 14's 1864 vault via local trustee power, Delacroix swings Savannah and St. Michaels into a rival Southern Seaboard covenant and starves Bramwell past January 5.",
                    "why_now": "5:15 PM dusk on Dec 23; Delacroix is already waiting down at Wharf 14's apron at eight o'clock to post his South Carolina Chancery lockout writ.",
                },
                "value_charge_flip": "charleston_ally_hope: assumed_friend -> proud_skeptical_gatekeeper",
                "active_opposition_and_clock": "Savannah's 72-hour trustee impatience; Delacroix's South Carolina Chancery padlock on Wharf 14; 13 days left to Jan 5 Nassau recoupment.",
                "someone_behaves_badly": "Graham Pinckney refuses to acknowledge Damian's polite greeting directly, telling Eleanor Marsh dryly that bringing two century-old Virginia immortals onto Charleston's seawall is a peculiar way to ask Lowcountry trustees for cooperation.",
            },
            "core_problem": "Graham Pinckney despises Victor Delacroix's secret $14M refinancing, yet Charleston aristocratic pride makes him deeply suspicious of Baltimore's Registry AND openly hostile to Halvorsen presence on Lowcountry docks.",
            "pressure_and_dilemma": "Push Pinckney too hard and he closes ranks with Charleston out of local pride; move too slowly and Savannah's board flips to Delacroix inside 72 hours.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Pinckney, Brennan, and Marsh are all vervain-steeped coastal custodians; Clara stands unshielded by free choice.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Damian accepts Pinckney's cold slight calmly with hands pocketed and zero compulsion.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Lydia Brennan vouches dryly for Bramwell's 312 ceded acres and $450K conservation endowment while pressing for hard Charleston evidence.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Graham Pinckney directly activates the exception pathway: Charleston trustees can remove Delacroix voluntarily ONLY on verified uncoerced Charleston proof.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Pinckney confirms Wharf 14's iron vault holds Charleston's 1864 Nassau Blockade Ledger and that Port Surveyor Simone Duval logged certified carbon copies before Delacroix locked it.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "Clara hands Pinckney Galloway's $2.6M Bayshore-to-Wharf 14 bridge wire reference, jolting Pinckney's pride.",
                },
            ],
            "who_knows_what": {
                "npc_graham_pinckney": {
                    "knows": [
                        "Victor Delacroix lied to Charleston's Battery Board about a $14M Palmetto Exchange Bank note on Wharf 14",
                        "Port Surveyor Simone Duval indexed 1864 Nassau blockade slips inside Wharf 14's vault before Delacroix obtained a South Carolina Chancery padlock",
                        "Clara just told him Richmond federal traces logged a $2.6M Bayshore Nassau wire hitting Wharf 14's dock trust forty-eight hours ago",
                    ],
                    "falsely_believes": [
                        "Eleanor Marsh secretly wants to place Charleston Harbor under permanent Baltimore receivership"
                    ],
                    "hides": [
                        "Fierce Lowcountry alarm hearing Nassau wired $2.6M straight into his harbor's dock trust without Battery Board knowledge"
                    ],
                    "must_not_know": [
                        "That Celeste Bain is already flying into Charleston to file a South Carolina Admiralty appearance alongside Delacroix tonight"
                    ],
                },
                "npc_lydia_brennan": {
                    "knows": [
                        "Savannah's preservation board gave her strictly 72 hours before demanding she entertain Delacroix's rival Southern Seaboard compact",
                        "She personally verified Halvorsen Manor's restraint and load-bearing integrity back in Bramwell",
                    ],
                    "falsely_believes": [
                        "None; she reads both Pinckney's pride and Savannah's politics clinically"
                    ],
                    "hides": [
                        "Quiet impatience wanting Charleston's old patricians to stop lecturing and pull hard paper"
                    ],
                    "must_not_know": [
                        "That Celeste Bain's Brass Medallion is a 1920s reproduction"
                    ],
                },
                "npc_eleanor_marsh": {
                    "knows": [
                        "Julian Brooks is already inspecting archival chemistry records in Baltimore and flying south tomorrow morning alongside Vivienne Hargrave's train",
                        "Delacroix called an eight o'clock harbor boundary notice right on Wharf 14's apron tonight",
                    ],
                    "falsely_believes": [
                        "None"
                    ],
                    "hides": [
                        "Controlled steel keeping her temper flat under Pinckney's barbed Lowcountry jabs"
                    ],
                    "must_not_know": [
                        "How quickly Delacroix will formally schedule his 72-hour Southern Seaboard Schism ratification ballot tonight"
                    ],
                },
            },
            "cause_and_effect": "Beat 135 (Galloway's $2.6M Bayshore-to-Wharf 14 wire sent them south) -> Because Graham Pinckney resists Northern and Halvorsen presence until Clara lays Galloway's $2.6M Nassau bridge wire and Thomas Hargrave's Pour Three ship log across his harbor map -> Pinckney agrees to confront Victor Delacroix beside them at Wharf 14's apron at 8:10 PM tonight while pointing Clara straight toward Port Surveyor Simone Duval tomorrow morning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_graham_pinckney",
                    "obvious_cliche_reaction": "Immediately welcome the protagonists as heroes fighting Delacroix.",
                    "original_chosen_reaction": "Ignore Damian's greeting outright, chide Eleanor Marsh with acid Lowcountry politeness for parading two Virginia immortals along the Battery seawall, and only shift from frost to razor attention when Clara drops Galloway's verified $2.6M Nassau-to-Wharf-14 bridge wire.",
                    "new_light_reframe": "Creates an unforgettable, three-dimensional *Succession*-grade Charleston trustee whose alliance must be earned strictly on proof.",
                    "voice_fingerprint_check": "Dry, patrician, salt-air Lowcountry cadence.",
                },
                {
                    "character_id": "npc_lydia_brennan",
                    "obvious_cliche_reaction": "Stay silent while Marsh and Pinckney argue.",
                    "original_chosen_reaction": "Cut cleanly across Pinckney's Battery nostalgia with structural-architect bluntness, telling him Savannah's trustees gave her seventy-two hours and Charleston's pride will not save Wharf Fourteen from Nassau money.",
                    "new_light_reframe": "Maintains Lydia Brennan's Season 2 voice fingerprint cleanly into Season 3.",
                    "voice_fingerprint_check": "Crisp, load-bearing Savannah preservation architect tone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Dry amusement feeling old Charleston's frost wash past his coat without stirring a drop of old temper.",
                    "whole_life_pressure": "Ten hours behind the wheel down Interstate 95 and dusk salt fog dampening his collar.",
                    "sensory_perceptions": {
                        "sight": "Fort Sumter fading into gray winter fog across Charleston Harbor, black iron seawall rails, and Graham Pinckney's tailored tweed collar.",
                        "hearing": "Harbor buoy bells ringing faint across cold water and salt wind rattling palmetto fronds.",
                        "touch_and_kinesthetics": "Damp sea chill brushing his hands tucked deep in wool pockets.",
                        "smell": "Low-tide marsh brine, wet palmetto, and sharp hereditary vervain rising off all three coastal custodians.",
                        "taste": "Salt mist.",
                    },
                    "triggered_memories": [
                        "Listening to Margaret Fenwick call him a mountain romance before Annapolis swung behind Bramwell on pure verified ink."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, unhurried poise",
                        "hidden_underlying_emotion": "Sharp strategic read knowing Pinckney's Lowcountry pride is the exact lever that breaks Delacroix once Nassau's wire hits home",
                    },
                    "needs": ["Let Clara and Eleanor anchor Pinckney on hard facts and prepare for Wharf 14 at 8:10 PM"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "entity_type": "human",
                    "unconscious_effects": "Three centuries of Charleston Battery pride bristling simultaneously at Baltimore bureaucrats, Virginia immortals, and Victor Delacroix's sloppy debt.",
                    "whole_life_pressure": "His wife expects him home for St. Philip's Christmas Eve choir rehearsal tomorrow evening.",
                    "sensory_perceptions": {
                        "sight": "Clara's calm unshielded face holding his stare without shrinking half an inch.",
                        "hearing": "Harbor ferry horns groaning through gray twilight fog.",
                        "touch_and_kinesthetics": "Heavy silver-headed walking cane cool under his leather glove.",
                        "smell": "Salt marsh, damp brick, and bitter vervain steeped in his pocket flask.",
                        "taste": "Briny mist.",
                    },
                    "triggered_memories": ["Reading Isabel's Sunday Extra naming Palmetto Exchange Bank while Victor Delacroix sat silent at Battery committee breakfast."],
                    "emotions": {
                        "surface_emotion": "Acid, patrician skepticism",
                        "hidden_underlying_emotion": "Sudden cold alarm hearing a $2.6M Nassau wire hit Wharf 14's dock trust behind the Battery Board's back",
                    },
                    "needs": ["Verify whether Victor Delacroix actually took offshore Bahamian money behind Charleston's trustees"],
                    "intentions": "Keep Marsh and Halvorsen at arm's length while demanding verified Charleston proof via Port Surveyor Simone Duval.",
                    "internal_monologue": "Eleanor Marsh parades two Halvorsens down my Battery seawall expecting Charleston to bow to Baltimore. Yet two point six million wired straight from Nassau into Wharf Fourteen's dock trust forty-eight hours ago? If Victor sold our harbor to Bay Street, I will rip his padlock off myself.",
                },
                {
                    "character_id": "npc_lydia_brennan",
                    "entity_type": "human",
                    "unconscious_effects": "Architectural precision cutting straight past regional etiquette to structural survival.",
                    "whole_life_pressure": "Three Savannah board members phoning her every four hours asking whether Baltimore can hold the coast.",
                    "sensory_perceptions": {
                        "sight": "Pinckney's gloved fingers tightening slightly on his rolled harbor chart at the figure $2.6M.",
                        "hearing": "Damp waves slapping stone steps below the seawall.",
                        "touch_and_kinesthetics": "Salt fog chilling her wool cuffs.",
                        "smell": "Brine and wet oak bark.",
                        "taste": "Crisp coastal mist.",
                    },
                    "triggered_memories": ["Watching Halvorsen Manor wire $1.8M zero-lien surety onto Magistrate Fletcher's bench back in Beat 107."],
                    "emotions": {
                        "surface_emotion": "Clinical, brisk realism",
                        "hidden_underlying_emotion": "Quiet urgency hoping Pinckney moves before Savannah's 72-hour patience runs dry",
                    },
                    "needs": ["Force Pinckney to see that Savannah cannot wait sixty days for Charleston politeness"],
                    "intentions": "Put Savannah's 72-hour board pressure straight on the seawall rail beside Clara's wire proof.",
                    "internal_monologue": "Skip the polite Lowcountry genealogy, Graham. My Savannah trustees gave me seventy-two hours before they listen to Victor Delacroix, and these two Virginians already proved their weight in Bramwell.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned institutional endurance absorbing regional friction without yielding a single statutory inch.",
                    "whole_life_pressure": "Coordinating Julian Brooks's Baltimore chemistry cross-check and Vivienne Hargrave's morning train arrival.",
                    "sensory_perceptions": {
                        "sight": "Charleston's distant brick harbor wharves glowing pale yellow in mist.",
                        "hearing": "Clara calmly laying Galloway's yellow wire reference flat on the stone seawall.",
                        "touch_and_kinesthetics": "Cold salt spray beading across her charcoal wool lapels.",
                        "smell": "Sea air and vervain.",
                        "taste": "Salt fog.",
                    },
                    "triggered_memories": ["Standing on Founders' Archive steps watching Clara win hostile rooms purely with clean paper."],
                    "emotions": {
                        "surface_emotion": "Glacial diplomatic poise",
                        "hidden_underlying_emotion": "Grim anticipation ahead of confronting Victor Delacroix on his own dock at eight-ten",
                    },
                    "needs": ["Keep Pinckney engaged without letting him feel colonized by Baltimore"],
                    "intentions": "Invite Pinckney to witness Delacroix's 8:10 PM Wharf 14 lockout personally so Charleston sees who is really locking the door.",
                    "internal_monologue": "Let Graham Pinckney bristle at me all evening if he likes; the instant he sees Victor Delacroix lock a fellow Battery trustee out of Wharf Fourteen beside Bahamian counsel, Charleston's own pride will do half our work.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unflappable archival calm letting hard numbers disarm patrician hostility.",
                    "whole_life_pressure": "Ten hours of highway travel behind her and Port Surveyor Simone Duval's Custom House window opening at ten tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Pinckney's eyebrows rising fractionally at Galloway's $2.6M Nassau bridge wire.",
                        "hearing": "Henrik standing steady and quiet half a step behind her shoulder.",
                        "touch_and_kinesthetics": "Salt dampness curling strands of hair beside her warm wool scarf.",
                        "smell": "Marsh brine, wet iron, and faint cedar from Damian's sleeve.",
                        "taste": "Salt mist.",
                    },
                    "triggered_memories": ["Facing Senator Margaret Fenwick's initial ice in Beat 103 and winning her vote with one laminated sheet."],
                    "emotions": {
                        "surface_emotion": "Crisp, courteous steel",
                        "hidden_underlying_emotion": "Quiet confidence knowing Pinckney just took the hook on honest Charleston pride",
                    },
                    "needs": ["Secure Pinckney's attendance at Wharf 14 tonight and his backing to meet Simone Duval tomorrow morning"],
                    "intentions": "Lay out Galloway's $2.6M Nassau bridge wire and Thomas Hargrave's Pour Three ship date without raising her voice.",
                    "internal_monologue": "Never argue manners with a Charleston patrician; just hand him proof someone wired Bahamian money into his own wharf behind his back. Now watch Graham Pinckney turn.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. CHARLESTON BATTERY PROMENADE - DUSK\n\n"
                "Salt fog rolls past black wrought-iron seawall rails and live oaks. GRAHAM PINCKNEY, fifty-nine, leans his silver-headed cane beside a rolled harbor map opposite ELEANOR MARSH and Savannah's LYDIA BRENNAN as Damian, unshielded CLARA, and HENRIK step up cleanly with empty hands. Pinckney skips Damian's quiet nod entirely, addressing Marsh with acid Lowcountry polish. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_graham_pinckney",
                    50,
                    {
                        "location": "charleston_battery_promenade",
                        "age": 59,
                        "role": "senior_harbor_preservation_trustee_charleston_battery",
                        "vervain_protected": True,
                        "emotional": "acid_lowcountry_skepticism",
                    },
                    "Senior Charleston Battery Preservation Trustee Graham Pinckney meets Eleanor Marsh, Lydia Brennan, and the Bramwell party with frosty Lowcountry resistance",
                )
                + "\n\n"
                "GRAHAM PINCKNEY\n"
                "A peculiar way to invite Charleston cooperation, Eleanor: parading two Virginia Halvorsens down our Battery seawall beside an unshielded county archivist. Yes, Victor Delacroix hid a fourteen-million-dollar Palmetto refinancing note from my fellow trustees, and I intend to skin him for it inside our own committee. That does not mean Charleston Harbor submits to Baltimore receivership or northern immortals.\n\n"
                "LYDIA BRENNAN cuts squarely across Pinckney's patrician chill, brisk and unsentimental.\n\n"
                "LYDIA BRENNAN\n"
                "Drop the eighteen sixty-one pride for thirty seconds, Graham. My Savannah board gave me seventy-two hours before they entertain Victor's rival Southern Seaboard compact, and I watched these two brothers put three hundred twelve timber acres and four hundred fifty thousand conservation dollars onto public ledgers without coercing a soul. Show him the Richmond clearing slip, Clara.\n\n"
                "CLARA sets Investigator Galloway's yellow wire note cleanly beside Pinckney's rolled harbor chart, utterly unruffled.\n\n"
                "CLARA\n"
                "Forty-eight hours ago, Mr. Pinckney, Virginia federal proffer logs tracked two point six million dollars wired from Bayshore Maritime Holdings of Nassau straight into Charleston Wharf Fourteen's private dock trust. The same Bayshore house that just served a fourteen-day admiralty recoupment notice over an eighteen sixty-four Brass Medallion dispatched from Alderbrook Foundry to Wharf Fourteen on December twenty-first, eighteen sixty-four.\n\n"
                "Pinckney's gloved hand freezes over his harbor chart, frost shifting sharply to cold Lowcountry anger. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_graham_pinckney",
                    25,
                    {
                        "emotional": "acid_lowcountry_skepticism -> alarmed_harbor_territorial_steel",
                        "knowledge_gained": "bayshore_nassau_wired_2_6m_into_wharf_14_dock_trust_48h_ago",
                    },
                    "Graham Pinckney learns Bayshore Maritime Holdings wired $2.6M into Charleston Wharf 14's dock trust behind the Battery Board's back",
                )
                + "\n\n"
                "GRAHAM PINCKNEY\n"
                "Two point six million from Bay Street straight into Wharf Fourteen's dock account without a single Battery Board signature? My quarrel with Victor stays strictly Charleston business, Miss Reid, yet nobody pawns our eighteen sixty-four harbor vault to Nassau under my nose. Port Surveyor Simone Duval logged certified carbon copies of our eighteen sixty-four Nassau blockade ledger before Victor padlocked the warehouse.\n\n"
                "ELEANOR MARSH\n"
                "Then walk down to Wharf Fourteen's apron with us at eight-ten tonight, Graham. Victor summoned Baltimore to witness his South Carolina Chancery lockout writ in person; let Charleston's senior trustee watch who else shows up behind his padlock."
            )
        },
        "player_handoff": {
            "active_dilemma": "Charleston Battery Trustee Graham Pinckney bristled at Northern and Halvorsen interference until Clara handed him Galloway's $2.6M Bayshore-to-Wharf-14 wire lead; now Pinckney agrees to confront Victor Delacroix at Wharf 14's apron at 8:10 PM while pointing them toward Port Surveyor Simone Duval's 1864 carbon book.",
            "prompt": "Walk down to Charleston Wharf 14's foggy brick apron at 8:10 PM Wednesday night alongside Clara, Henrik, Eleanor Marsh, Lydia Brennan, and Graham Pinckney as Victor Delacroix posts his South Carolina Chancery lockout writ.",
        },
    }

    return [
        (move_133, beat_133),
        (move_134, beat_134),
        (move_135, beat_135),
        (move_136, beat_136),
    ]


def _build_chunk_11_part3() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 137-140 (The Padlock on Wharf Fourteen, The Surveyor's Carbon Book, Out of County Not Out of Word, Oysters Vervain and Admiralty Law)."""

    # =========================================================================
    # BEAT 137: The Padlock on Wharf Fourteen (Wednesday, Dec 23, 2026 | 8:10 PM)
    # =========================================================================
    move_137 = (
        "Two hours and fifty-five minutes later at eight-ten Wednesday night on the foggy brick "
        "apron outside Charleston Wharf Fourteen while harbor foghorns boom across dark pilings, "
        "I stand quietly beside Henrik and unshielded Clara with open hands and zero compulsion "
        "behind Eleanor Marsh, Savannah's Lydia Brennan, and Senior Battery Trustee Graham Pinckney. "
        "Watching Victor Delacroix stride into the amber warehouse lamp glare flanked by two armed "
        "South Carolina private harbor deputies slapping a stamped Chancery Lockout Writ onto the "
        "padlocked iron vault gate, I keep my voice level and ask Delacroix calmly whose Bahamian "
        "wire paid for his new Christmas padlock."
    )
    beat_137 = {
        "turn_metadata": {
            "beat_id": 137,
            "scene_title": "The Padlock on Wharf Fourteen",
            "location_id": "loc_charleston_wharf_14_apron",
            "in_world_timestamp": "2026-12-23T20:10:00Z",
            "in_world_day_label": "Wednesday, Dec 23, 2026 | 8:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 55 minutes",
            "calendar_check": "Advances monotonically +2h 55m from 2026-12-23T17:15:00Z to 2026-12-23T20:10:00Z; grounded on Charleston Wharf 14's brick apron.",
            "why_cut_here": "Plants Season 3 Act I's SECOND intricate conditional trigger (`trg_charleston_wharf14_harbor_quarantine` — 72-hour Charleston Battery Trustee Quorum & Wharf 14 Lockout Protocol) while colliding it directly with `trg_palmetto_charleston_schism_ledger` and `trg_nassau_sixth_seal_admiralty_lien`: Delacroix calls his 72-hour Southern Seaboard Schism Vote (Dec 26 at 8:00 PM) and reveals Celeste Bain filed a South Carolina Admiralty appearance, forcing Pinckney to set exact two-proof, zero-compulsion terms for Section Seven Harbor Receivership.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Victor Delacroix wants to lock Baltimore and Graham Pinckney out of Wharf 14's 1864 vault until his 72-hour Southern Seaboard Schism ballot passes Dec 26 at 8:00 PM; Pinckney and Marsh want lawful local trustee authority to strip Delacroix's padlock before the vote.",
                    "what_if_they_fail": "If Wharf 14 stays locked past 8:00 PM Saturday Dec 26, Charleston and St. Michaels ratify a rival Southern Seaboard covenant and Savannah's nervous board breaks from Baltimore.",
                    "why_now": "8:10 PM Wednesday Dec 23—exact 72-hour countdown to Saturday Dec 26, 8:00 PM.",
                },
                "value_charge_flip": "charleston_schism_window: sixty_days_maritime_audit -> compressed_72_hour_battery_ballot",
                "active_opposition_and_clock": "NEW 72-hour Charleston Battery Quorum & Wharf 14 Lockout clock (expiring Saturday, Dec 26 at 8:00 PM); Celeste Bain's South Carolina Admiralty Notice of Appearance; armed private harbor deputies guarding Wharf 14.",
                "someone_behaves_badly": "Victor Delacroix mocks Graham Pinckney publicly in front of armed deputies as an antiquarian relic who reads harbor bylaws while real maritime lawyers protect Charleston's equity.",
            },
            "core_problem": "Victor Delacroix locked Charleston's 1864 Nassau Blockade Ledger behind a South Carolina Chancery padlock and compressed Baltimore's 60-day ultimatum into a 72-hour Christmas-week Southern Seaboard Schism vote backed by Bayshore's admiralty filing.",
            "pressure_and_dilemma": "Forcing the padlock illegally triggers armed deputies and confirms Delacroix's Northern-aggression story; winning Pinckney's Section Seven Receivership requires two airtight uncoerced Charleston proofs inside 72 hours with zero compulsion.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Delacroix, Pinckney, Brennan, and Marsh all stand vervain-shielded in the salt fog while Clara remains unshielded beside Damian.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Pinckney's newly established Section Seven terms mirror Clara's covenant explicitly: any Halvorsen coercion on Simone Duval or any Charleston witness voids Battery trustee support immediately.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Zero Halvorsen compulsion permitted on any South Carolina dock official or harbor witness.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Delacroix escalates Charleston's 60-day dispute into a hard 72-hour Southern Seaboard Schism Ratification Ballot voting Dec 26 at 8:00 PM.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Celeste Bain's South Carolina Admiralty Notice of Appearance links Nassau Ledger IV straight to Wharf 14's locked vault.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "If Wharf 14 stays locked past Dec 26, Bramwell loses its cleanest chance to pull 1864 Nassau satisfaction wax before Jan 5.",
                },
            ],
            "who_knows_what": {
                "npc_victor_delacroix": {
                    "knows": [
                        "South Carolina Chancery granted his emergency Wharf 14 warehouse lockout order against outside Registry inspection",
                        "St. Michaels's Owen Gallagher is already committed to voting Yes on his Saturday 8:00 PM Southern Seaboard Schism Ballot",
                        "Celeste Bain arrived in Charleston and filed a Bahamian Admiralty Notice of Appearance preserving Bayshore's interest in Wharf 14",
                    ],
                    "falsely_believes": [
                        "Nobody outside his dock counsel knows about the 48-hour-old $2.6M Bayshore Nassau-Cayman bridge wire"
                    ],
                    "hides": [
                        "A sharp flicker of panic when Damian asks calmly whose Bahamian wire paid for his padlock"
                    ],
                    "must_not_know": [
                        "That Port Surveyor Simone Duval already copied Wharf 14's 1864 Nassau blockade entries into her personal Custom House carbon book"
                    ],
                },
                "npc_graham_pinckney": {
                    "knows": [
                        "Delacroix flinched fractionally at Damian's mention of a Bahamian wire",
                        "Under Battery Charter Section Seven, he can convene Charleston's local trustees to strip Delacroix's padlock voluntarily ONLY with two independent uncoerced proofs: Simone Duval's 1864 Nassau blockade manifest and Isabel Morales's verified Palmetto-Bayshore wire ledger",
                    ],
                    "falsely_believes": [
                        "Delacroix would never physically loot Wharf 14's 1864 iron vault before Saturday night's ballot"
                    ],
                    "hides": [
                        "Furious insulted pride vowing to remove Delacroix cleanly by Charleston's own bylaws"
                    ],
                    "must_not_know": [
                        "That Celeste Bain is already quietly offering Delacroix a $14M debt extinguishment escape hatch"
                    ],
                },
                "npc_lydia_brennan": {
                    "knows": [
                        "Saturday Dec 26 at 8:00 PM is now the hard tipping point for Savannah's preservation board too",
                        "Any trace of Halvorsen mind coercion in Charleston hands Delacroix Savannah's vote instantly",
                    ],
                    "falsely_believes": [
                        "None"
                    ],
                    "hides": [
                        "Taut strategic urgency keeping her own Savannah trustees on the phone hourly"
                    ],
                    "must_not_know": [
                        "That Bayshore's physical Brass Medallion is a 1920s reproduction"
                    ],
                },
            },
            "cause_and_effect": "Beat 136 (Pinckney agreed to witness Delacroix's Wharf 14 lockout) -> Because Delacroix insults Pinckney, reveals Bain's South Carolina Admiralty Notice, and sets a 72-hour Southern Seaboard Schism Ballot for Saturday Dec 26 at 8:00 PM -> Pinckney invokes `trg_charleston_wharf14_harbor_quarantine`, demanding two uncoerced Charleston proofs (Simone Duval's 1864 carbon manifest + Isabel's Palmetto-Bayshore wire ledger) with strict zero-compulsion discipline before Saturday night.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_victor_delacroix",
                    "obvious_cliche_reaction": "Threaten violence with armed deputies immediately.",
                    "original_chosen_reaction": "Stay impeccably buttoned inside South Carolina Chancery law, needle Graham Pinckney's pride with icy Lowcountry condescension, and calmly announce that Bayshore Maritime Holdings already entered a formal admiralty appearance protecting Wharf 14 from Northern meddling.",
                    "new_light_reframe": "Turns Wharf 14 into an authentic legal-maritime siege rather than a cheap dockyard brawl.",
                    "voice_fingerprint_check": "Silky, patrician, ruthlessly legalistic Victor Delacroix cadence.",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "obvious_cliche_reaction": "Fold under Delacroix's chancery writ or instantly surrender authority to Eleanor Marsh.",
                    "original_chosen_reaction": "Stand frostily upright after Delacroix retreats behind the iron gate, tell Marsh bluntly that Baltimore still gets zero control of Charleston Harbor, and lay down his own razor-strict Section Seven Harbor Receivership terms requiring two independent uncoerced Charleston proofs and zero Halvorsen coercion.",
                    "new_light_reframe": "Makes Pinckney's conditional trigger (`trg_charleston_wharf14_harbor_quarantine`) organically rooted in character pride and law.",
                    "voice_fingerprint_check": "Crisp, proud, unbought Charleston trustee tone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant hunter's read catching the microscopic half-second Delacroix's fingers froze on his brass key ring at the mention of a Bahamian wire.",
                    "whole_life_pressure": "Seventy-two hours across Christmas Eve and Christmas Day to break a locked harbor vault without bending a single mind.",
                    "sensory_perceptions": {
                        "sight": "Amber warehouse sodium lamps glowing on wet nineteenth-century brick, heavy steel chancery chains across Wharf 14's iron door, and Delacroix's immaculate overcoat.",
                        "hearing": "Dark harbor water lapping wooden pilings, distant foghorns, and Pinckney's silver cane clicking once on damp cobbles.",
                        "touch_and_kinesthetics": "Cold salt drizzle collecting on his wool lapels while his hands stay visibly empty.",
                        "smell": "Creosote timber, salt fog, gun oil from private harbor deputies, and sharp vervain.",
                        "taste": "Cold harbor brine.",
                    },
                    "triggered_memories": [
                        "Facing Sheriff Martha's armed boxwood trap in Beat 10 and winning cleanly by letting procedure expose arrogance."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, razor-calm irony",
                        "hidden_underlying_emotion": "Focused satisfaction seeing Delacroix's slip confirm Galloway's $2.6M Nassau wire straight in front of Pinckney",
                    },
                    "needs": ["Meet unshielded Port Surveyor Simone Duval at the Custom House tomorrow morning at 10:25 AM without crossing a single boundary"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_victor_delacroix",
                    "entity_type": "human",
                    "unconscious_effects": "Cornered patrician fury masked behind silky Charleston legal authority after his Beat 117 federal courtroom humiliation.",
                    "whole_life_pressure": "Palmetto Exchange Bank's offshore debt covenants accelerating unless Bayshore's buyout closes cleanly.",
                    "sensory_perceptions": {
                        "sight": "Clara Reid standing calm and unshielded beside two Virginia Halvorsens right on his brick dock.",
                        "hearing": "Damian's smooth question about Bahamian money slicing straight through the fog.",
                        "touch_and_kinesthetics": "Heavy iron padlock cold inside his leather glove.",
                        "smell": "Wet brick, creosote, and sea fog.",
                        "taste": "Dry winter brine.",
                    },
                    "triggered_memories": ["Judge Miriam Osei forcing him to admit Wharf 14's $14M note under federal perjury oath in Beat 117."],
                    "emotions": {
                        "surface_emotion": "Silky, contemptuous poise",
                        "hidden_underlying_emotion": "Cold alarm wondering how on earth Halvorsen already knew about Bayshore's 48-hour dock wire",
                    },
                    "needs": ["Keep Wharf 14 sealed until Saturday's 8:00 PM schism vote and shut down Port Surveyor Simone Duval before she talks"],
                    "intentions": "Post the Chancery writ, call the 72-hour Southern Seaboard Schism Ballot, and remind Pinckney that Bayshore entered an admiralty appearance.",
                    "internal_monologue": "How did Damian Halvorsen learn about Nassau's forty-eight-hour bridge wire already? Never mind; Chancery iron holds until Saturday at eight, and tomorrow morning my port-board attorneys put a quiet muzzle straight over Simone Duval's license.",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "entity_type": "human",
                    "unconscious_effects": "Bristling Lowcountry honor finally snapping into decisive legal action after Delacroix mocks him before hired dock guards.",
                    "whole_life_pressure": "Rallying three conservative Battery trustees on Christmas Day without letting Baltimore claim Charleston's charter.",
                    "sensory_perceptions": {
                        "sight": "Victor Delacroix's jaw pausing a half-beat at the mention of Nassau money.",
                        "hearing": "Harbor deputies rattling steel chain links along Wharf 14's iron door.",
                        "touch_and_kinesthetics": "Cold damp brick beneath his leather soles.",
                        "smell": "Salt fog and creosote.",
                        "taste": "Harbor mist.",
                    },
                    "triggered_memories": ["Sitting beside Victor's father forty years ago swearing Charleston's wharves would never answer to offshore lenders."],
                    "emotions": {
                        "surface_emotion": "Frosty, unyielding command",
                        "hidden_underlying_emotion": "Steely rage at Delacroix selling Wharf 14 behind the Battery Board's back",
                    },
                    "needs": ["Secure two uncoerced Charleston proofs inside 72 hours so he can invoke Section Seven Harbor Receivership cleanly"],
                    "intentions": "Set his strict Section Seven terms directly to Marsh, Brennan, Clara, and Damian.",
                    "internal_monologue": "Victor flinched at the word Nassau. That tells me everything. Give me Simone Duval's eighteen sixty-four customs manifest and Isabel Morales's verified Palmetto-Bayshore wire before Saturday at eight, with zero Halvorsen parlor tricks anywhere in this city, and I strip Victor's padlock by Charleston's own hand.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Cool veteran strategist spotting the exact opening inside Pinckney's wounded local pride.",
                    "whole_life_pressure": "Keeping Annapolis and Wilmington informed while seventy-two hours tick over Christmas.",
                    "sensory_perceptions": {
                        "sight": "Celeste Bain's embossed Bahamian Admiralty Notice stapled right next to South Carolina's chancery seal.",
                        "hearing": "Lydia Brennan noting Saturday eight o'clock aloud.",
                        "touch_and_kinesthetics": "Damp mist chilling her leather portfolio.",
                        "smell": "Salt marsh and wet iron.",
                        "taste": "Harbor air.",
                    },
                    "triggered_memories": ["Closing Bramwell's 4-2 Seaboard Quorum cleanly in Beat 110 through verified paper."],
                    "emotions": {
                        "surface_emotion": "Crisp institutional steadiness",
                        "hidden_underlying_emotion": "Sharp calculation aligning with Pinckney's local Section Seven writ",
                    },
                    "needs": ["Accept Pinckney's local Charleston sovereignty so he becomes the blade that removes Delacroix"],
                    "intentions": "Guarantee Baltimore stands behind Section Seven Harbor Receivership without touching Charleston's autonomy.",
                    "internal_monologue": "Give Graham Pinckney full local credit for saving Charleston's own house, and Baltimore keeps the entire Seaboard intact. Tomorrow morning Clara meets Simone Duval at the Custom House.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Razor clarity locking the exact 72-hour clock onto her mental ledger alongside January 5.",
                    "whole_life_pressure": "Coordinating tomorrow's 10:25 AM Custom House meeting with Simone Duval plus Vivienne Hargrave's train arrival from Richmond.",
                    "sensory_perceptions": {
                        "sight": "Wet cobbles shining under Wharf 14's amber dock lamps.",
                        "hearing": "Delacroix's boots retreating cleanly behind the iron gate.",
                        "touch_and_kinesthetics": "Cold harbor wind against her unshielded throat.",
                        "smell": "Brine, wet brick, and creosote.",
                        "taste": "Salt drizzle.",
                    },
                    "triggered_memories": ["Standing beside Damian outside Old Mill Creek Bridge knowing clean uncoerced law always outlasts arrogance."],
                    "emotions": {
                        "surface_emotion": "Clear, steady resolve",
                        "hidden_underlying_emotion": "Quiet alertness knowing Simone Duval is an unshielded human witness whom Delacroix will target next",
                    },
                    "needs": ["Reach Simone Duval at the Old Custom House tomorrow morning before Delacroix's attorneys intimidate her"],
                    "intentions": "Confirm Pinckney's two-proof, zero-compulsion terms cleanly and lock tomorrow's 10:25 AM Custom House run.",
                    "internal_monologue": "Seventy-two hours, two uncoerced proofs, zero Halvorsen compulsion anywhere in Charleston. And if Victor flinched at the word Nassau, his harbor lawyers are going to move on Simone Duval by sunrise. We meet her at the Custom House at ten-twenty-five sharp.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. CHARLESTON WHARF 14 APRON - NIGHT\n\n"
                "Salt fog wraps amber dock lamps. VICTOR DELACROIX steps beside two armed private harbor deputies chaining Wharf 14's iron warehouse gate opposite ELEANOR MARSH, LYDIA BRENNAN, GRAHAM PINCKNEY, unshielded CLARA, HENRIK, and Damian. Delacroix's gloved fingers freeze half a heartbeat at Damian's quiet mention of a Bahamian wire, before silky Lowcountry poise snaps back.\n\n"
                "VICTOR DELACROIX\n"
                "Spare my deputies Virginia gossip, Mr. Halvorsen. Read the two seals bolted onto this iron gate, Eleanor: South Carolina Chancery Lockout Writ four-eleven, AND Bayshore Maritime Holdings' formal Admiralty Notice of Appearance filed by Counselor Celeste Bain before dusk. Baltimore's sixty-day ultimatum is academic; St. Michaels and Charleston hereby call a seventy-two-hour Southern Seaboard Schism Ratification Ballot for Saturday, December twenty-sixth at eight PM sharp. Do enjoy antique bylaws on the seawall, Graham, while real attorneys protect Charleston's equity.\n\n"
                "Delacroix retreats smoothly behind the chained iron gate with his armed guards. GRAHAM PINCKNEY taps his silver cane once against wet cobbles, Lowcountry fury freezing into crystalline legal precision. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_charleston_wharf14_harbor_quarantine",
                    75,
                    {
                        "name": "Charleston Battery Harbor Trustee Quorum & Wharf 14 Lockout Protocol",
                        "activation_status": "active",
                        "condition": "Triggered by Victor Delacroix's South Carolina Chancery Lockout Writ and accelerated 72-hour Southern Seaboard Schism Ballot (voting Dec 26 at 8:00 PM): Senior Battery Trustee Graham Pinckney can invoke Section Seven Harbor Receivership to strip Delacroix's Wharf 14 padlock voluntarily without Northern preemption ONLY if presented with two independent uncoerced proofs before Saturday 8:00 PM: Port Surveyor Simone Duval's 1864 Nassau blockade manifest and Isabel Morales's verified Palmetto-Bayshore offshore ledger.",
                        "exceptions": [
                            "Automatically voids if any Halvorsen uses mental compulsion on Simone Duval, Graham Pinckney, or any Charleston harbor witness, forfeiting Savannah's Lydia Brennan immediately",
                            "Does not silence Isabel Morales's Atlantic bureau publication clock",
                        ],
                        "hard_invariants": [
                            "All Charleston Battery trustees and Savannah's Lydia Brennan remain vervain-steeped; Simone Duval is unshielded and strictly protected under trg_hearth_threshold_covenant and Clause Four discipline",
                            "Wharf 14's 1864 iron vault door opens solely under South Carolina judicial clerk witness or majority Battery trustee writ",
                        ],
                        "intensity_driver": "72_hour_charleston_schism_countdown_section_seven_two_proof_rule_active",
                        "cooldown_or_timer_hours": 72.0,
                        "targets": [
                            "pc_damian",
                            "npc_clara",
                            "npc_graham_pinckney",
                            "npc_victor_delacroix",
                            "npc_lydia_brennan",
                            "npc_simone_duval",
                        ],
                    },
                    "Graham Pinckney invokes Charleston Battery Section Seven two-proof zero-compulsion terms against Victor Delacroix's 72-hour Southern Seaboard Schism Ballot",
                )
                + "\n\n"
                "GRAHAM PINCKNEY\n"
                "Victor flinched at the word Nassau, Eleanor, right in front of his own guards. Hear my exact Battery Charter Section Seven terms cleanly: Baltimore still gets zero permanent guardianship over Charleston Harbor. Bring me two independent, wholly uncoerced proofs before eight PM Saturday, Port Surveyor Simone Duval's eighteen sixty-four Nassau blockade manifest and Miss Morales's verified Palmetto-to-Bayshore wire ledger, and I convene my fellow Charleston trustees to strip Victor's padlock myself.\n\n"
                "ELEANOR MARSH\n"
                "Agreed cleanly, Graham. Baltimore guarantees full local Charleston sovereignty over Wharf Fourteen the instant your own Battery trustees reclaim those keys.\n\n"
                "LYDIA BRENNAN\n"
                "And understand the tripwire attached to Graham's terms, Damian Halvorsen: Simone Duval is an unshielded port surveyor, not a vervain-steeped custodian. One whispered mind trick anywhere inside Charleston Harbor voids Graham's quorum instantly and hands Savannah's board straight to Victor Delacroix.\n\n"
                "CLARA\n"
                "Zero forced minds inside Virginia, and zero forced minds four hundred miles south of it, Miss Brennan. Ten-twenty-five sharp tomorrow morning at the Old Custom House annex; Damian and I meet Simone Duval in plain daylight before Victor's lawyers reach her desk, and we bring Graham Pinckney clean Charleston paper he can sign without flinching."
            )
        },
        "player_handoff": {
            "active_dilemma": "Delacroix sealed Wharf 14 behind South Carolina Chancery iron and Celeste Bain's Admiralty Notice, compressing the schism into a 72-hour ballot ending Saturday, Dec 26 at 8:00 PM. Graham Pinckney planted `trg_charleston_wharf14_harbor_quarantine`, promising Section Seven local trustee receivership ONLY for two uncoerced Charleston proofs—starting with unshielded Port Surveyor Simone Duval tomorrow morning.",
            "prompt": "Fast-forward fourteen hours and fifteen minutes to 10:25 AM Christmas Eve morning inside Charleston's sunlit Old Custom House maritime annex beside unshielded Clara to meet Port of Charleston Admiralty Surveyor Simone Duval.",
        },
    }

    # =========================================================================
    # BEAT 138: The Surveyor's Carbon Book (Thursday, Dec 24, 2026 | 10:25 AM)
    # =========================================================================
    move_138 = (
        "Fourteen hours and fifteen minutes later at ten-twenty-five Christmas Eve morning inside "
        "Charleston's sunlit Old Custom House maritime annex overlooking quiet harbor cranes, I "
        "keep both hands open beside my coat pockets with zero compulsion as unshielded Clara "
        "introduces us to Port of Charleston Admiralty Surveyor Simone Duval across a broad cedar "
        "drafting table. Catching zero trace of bitter vervain anywhere around the sharp thirty-seven-"
        "year-old surveyor as she unlatches a canvas-bound 1864 cotton-rag carbon index, I step "
        "quietly clear of her sightline so she deals squarely with Clara, until heavy leather heels "
        "echo rapidly up the marble corridor outside."
    )
    beat_138 = {
        "turn_metadata": {
            "beat_id": 138,
            "scene_title": "The Surveyor's Carbon Book",
            "location_id": "loc_charleston_custom_house_annex",
            "in_world_timestamp": "2026-12-24T10:25:00Z",
            "in_world_day_label": "Thursday, Dec 24, 2026 | 10:25 AM",
        },
        "author_simulation": {
            "time_step_duration": "14 hours 15 minutes",
            "calendar_check": "Advances monotonically +14h 15m from 2026-12-23T20:10:00Z to 2026-12-24T10:25:00Z; grounded inside Charleston's Old Custom House maritime annex on Christmas Eve morning.",
            "why_cut_here": "Introduces unshielded Port Surveyor Simone Duval (37), drops the massive 1864 Nassau proof (Bayshore's Dec 21, 1864 brigantine delivered Hargrave's Alloy Pour III Sixth Medallion AND signed a Cotton-Sterling Redemption Receipt paying off Bottomry Bond VI IN FULL in 1864!), and immediately cuts on a sharp institutional ambush as Delacroix's harbor-board counsel arrives holding a retaliatory Port License Suspension Notice aimed straight at Duval's livelihood.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara and Damian want Simone Duval's sworn affidavit certifying her 1864 Wharf 14 customs carbon index for Graham Pinckney; Delacroix's port-board counsel wants to terrify Duval into burying her carbon book by threatening her state surveyor commission on Christmas Eve.",
                    "what_if_they_fail": "If Duval folds under retaliatory license suspension and refuses to sign Pinckney's affidavit, Section Seven Harbor Receivership fails and Wharf 14's original Redemption Wax stays locked past Saturday 8:00 PM.",
                    "why_now": "10:25 AM Christmas Eve—57 hours left until Delacroix's Saturday 8:00 PM Southern Seaboard Schism Ballot.",
                },
                "value_charge_flip": "nassau_bond_silver_bullet: discovered_clean -> witness_ambushed_by_license_threat",
                "active_opposition_and_clock": "57h 35m to Saturday 8:00 PM Schism Ballot; Delacroix's harbor-board counsel serving a retaliatory Port License Suspension Notice on unshielded Simone Duval.",
                "someone_behaves_badly": "Harbor-board counsel Brenton Hayes bursts into the open Custom House drafting room on Christmas Eve without knocking, dropping an intimidating retaliatory license suspension notice straight across Duval's 1864 customs index.",
            },
            "core_problem": "Simone Duval's 1864 carbon book proves Bayshore Maritime Holdings' Bottomry Bond VI was already paid off in December 1864 cotton sterling—making Celeste Bain's January 5 lien legally dead if Wharf 14's original wax ledger surfaces—yet Delacroix's attorneys immediately threaten Duval's livelihood to silence her.",
            "pressure_and_dilemma": "Watch an honest unshielded witness fold under corporate intimidation, or find a clean uncoerced shield before she walks away in the pier alley outside.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Simone Duval carries zero vervain—she is completely unshielded, making Damian's voluntary restraint decisive.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Damian keeps eyes and hands strictly clean inside the Custom House even as Delacroix's lawyer bullies an unshielded witness.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Clause Four discipline upheld voluntarily 400 miles south of Bramwell County.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Delacroix deploys port-board legal retaliation to keep Wharf 14's 1864 redemption receipt off Pinckney's desk.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Duval's 1864 Customs Carbon Book proves Bayshore's brigantine docked Dec 21, 1864 with Hargrave's Alloy Pour III Sixth Medallion AND a Cotton-Sterling Receipt of Redemption.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "If the original wax Redemption Receipt inside Wharf 14's vault survives, Celeste Bain's entire Jan 5 Sovereign Recoupment Notice collapses on proof of 1864 satisfaction.",
                },
                {
                    "trigger_id": "trg_charleston_wharf14_harbor_quarantine",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_graham_pinckney", "npc_victor_delacroix", "npc_lydia_brennan", "npc_simone_duval"],
                    "interaction_or_collision": "Proof #1 of Pinckney's two-proof requirement sits inches from Duval's fountain pen when Delacroix's harbor-board lawyer interrupts.",
                },
            ],
            "who_knows_what": {
                "npc_simone_duval": {
                    "knows": [
                        "Three days before Delacroix padlocked Wharf 14, she indexed an 1864 Charleston customs ledger proving Bayshore's brigantine arrived Dec 21, 1864 carrying Hargrave's Alloy Pour III Sixth Brass Medallion AND a signed Receipt of Redemption settling Bottomry Bond VI in cotton sterling",
                        "Harbor-board counsel Brenton Hayes just slapped an administrative Port License Suspension Notice on her desk threatening her entire career and mortgage if she signs an outside affidavit",
                    ],
                    "falsely_believes": [
                        "Nobody in Charleston has enough press or institutional muscle to protect a working port surveyor against Victor Delacroix's dock board"
                    ],
                    "hides": [
                        "Sudden genuine panic calculating her January mortgage payment and twelve years of admiralty accreditation"
                    ],
                    "must_not_know": [
                        "Anything supernatural about Damian Halvorsen"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Bayshore's 1864 Bottomry Bond VI was ALREADY REDEEMED in cotton sterling on December 21, 1864—meaning Celeste Bain's Jan 5 recoupment claim is built on a satisfied bond",
                        "Vivienne Hargrave's Richmond train just pulled into North Charleston twenty minutes ago, and Isabel Morales is already in town running Palmetto wire leads",
                    ],
                    "falsely_believes": [
                        "None; she spots Delacroix's retaliatory intimidation tactic immediately"
                    ],
                    "hides": [
                        "Sharp protective urgency knowing she must follow Duval out to the pier alley before panic makes her lock her carbon book away"
                    ],
                    "must_not_know": [
                        "That Bayshore's physical Brass Medallion in Bain's briefcase is actually a 1920s reproduction"
                    ],
                },
            },
            "cause_and_effect": "Beat 137 (Pinckney demanded Simone Duval's uncoerced 1864 manifest as Proof #1) -> Because Duval reveals Wharf 14's Dec 21, 1864 Cotton-Sterling Receipt of Redemption just as Delacroix's port-board lawyer storms in serving a retaliatory Port License Suspension Notice -> Duval bolts shaken toward the harbor pier alley, setting up Beat 139's unshielded free-will crucible.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone_duval",
                    "obvious_cliche_reaction": "Defiantly tear up the suspension notice on the spot like an action-movie sidekick.",
                    "original_chosen_reaction": "Go genuinely pale at the real-world cost of losing twelve years of state surveyor accreditation and her house payment on Christmas Eve, snap her 1864 carbon index shut, and tell Clara flatly she cannot light her career on fire for Virginia strangers.",
                    "new_light_reframe": "Makes Simone Duval a real, grounded adult with mundane life stakes (*The Wire* realism) and creates an authentic temptation for Damian in Beat 139.",
                    "voice_fingerprint_check": "Practical, clipped, working maritime-surveyor cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old reflexive predator-strategist instinct waking silently at the sight of an unshielded witness cornered by a petty corporate bully—and instantly held down cold by chosen discipline.",
                    "whole_life_pressure": "Knowing four seconds of eye contact would solve Duval's fear effortlessly four hundred miles past Virginia's seal, and refusing to touch it.",
                    "sensory_perceptions": {
                        "sight": "Sunlit Custom House drafting maps, faded 1864 cotton-rag ink lines, and Hayes's stiff cream suspension letter sliding across Duval's carbon book.",
                        "hearing": "Harbor crane bells clanging faintly through glass and Hayes's clipped Charleston drawl.",
                        "touch_and_kinesthetics": "Warm cedar drafting rail under his still fingertips.",
                        "smell": "Old blueprint linen, sea air, ink, and zero trace of vervain anywhere in the room.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": [
                        "Looking across an espresso cup at unshielded Julian Brooks in Goochland in Beat 74 and dropping his gaze to the table."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, watchful restraint",
                        "hidden_underlying_emotion": "Cold disgust at Delacroix bullying an honest working surveyor",
                    },
                    "needs": ["Follow Duval outside without intimidating her and bring real human armor (Isabel + Vivienne) to her side"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone_duval",
                    "entity_type": "human",
                    "unconscious_effects": "Twelve years of working-class maritime pride colliding head-on with raw economic fear over her state port license.",
                    "whole_life_pressure": "Her January mortgage draft clears in eight days and her mother's Charleston hospital bills depend on her surveyor commission.",
                    "sensory_perceptions": {
                        "sight": "Brenton Hayes's stamped Port Commission seal sitting squarely over her 1864 cotton-sterling entry.",
                        "hearing": "Clara speaking quietly without rushing her.",
                        "touch_and_kinesthetics": "Cool brass clasp snapping her carbon index shut.",
                        "smell": "Old cotton rag paper, cedar, and Hayes's expensive cologne.",
                        "taste": "Dry salt air.",
                    },
                    "triggered_memories": ["Watching another young port inspector get blacklisted off Charleston docks in 2021 for questioning wharf dredging invoices."],
                    "emotions": {
                        "surface_emotion": "Clipped, defensive briskness",
                        "hidden_underlying_emotion": "Genuine dread realizing Delacroix just aimed straight at her mortgage",
                    },
                    "needs": ["Get out of this corridor before Hayes calls port security and protect her livelihood"],
                    "intentions": "Pack her carbon book and walk out to the pier alley to clear her head.",
                    "internal_monologue": "December twenty-first, eighteen sixty-four: paid in full in cotton sterling, red wax redemption receipt locked inside Wharf Fourteen. And the second I open my index, Victor Delacroix's dock lawyer drops a port-license suspension across my desk. I have a mortgage clearing January second; I cannot fight billionaires naked.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Immediate empathetic clarity understanding Duval's real mortgage stakes rather than scolding her for hesitating.",
                    "whole_life_pressure": "Texting Vivienne Hargrave and Isabel Morales quietly under the table to meet at the pier alley outside in three hours.",
                    "sensory_perceptions": {
                        "sight": "Duval's crisp Dec 21, 1864 cotton-sterling satisfaction entry before the canvas cover snaps shut.",
                        "hearing": "Hayes's smug footsteps retreating down the marble hall.",
                        "touch_and_kinesthetics": "Phone vibrating softly with Vivienne's 'Richmond train docked' text inside her wool coat pocket.",
                        "smell": "Cedar drafting wood and harbor breeze.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Facing Mayor Genevieve Odom's very real payroll panic back in Beat 48 and solving it with real substance."],
                    "emotions": {
                        "surface_emotion": "Calm, grounded sympathy",
                        "hidden_underlying_emotion": "Electric excitement knowing Bayshore's 1864 Bottomry Bond was already paid off in full",
                    },
                    "needs": ["Give Simone Duval breathing room and bring Isabel's press shield plus Vivienne's conservation backing to the pier alley"],
                    "intentions": "Respect Duval's fear openly and ask only for ten minutes on the pier walk at 1:45 PM with Isabel and Vivienne.",
                    "internal_monologue": "Bayshore's Bottomry Bond Six was paid off in cotton sterling in December sixty-four! That kills Celeste Bain's January fifth lien stone dead once Wharf Fourteen opens. Do not push Simone now; bring her real protection at one-forty-five.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. CHARLESTON OLD CUSTOM HOUSE ANNEX - MORNING\n\n"
                "Christmas Eve sun slants across cedar drafting tables. SIMONE DUVAL, thirty-seven, sharp and wholly unshielded, flips open a canvas-bound 1864 cotton-rag carbon book opposite unshielded CLARA while Damian stands quietly clear by the harbor window. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_simone_duval",
                    50,
                    {
                        "location": "charleston_custom_house_annex",
                        "age": 37,
                        "role": "port_of_charleston_admiralty_surveyor",
                        "vervain_protected": False,
                        "emotional": "focused_professional_candor",
                    },
                    "Unshielded Port of Charleston Admiralty Surveyor Simone Duval shares her 1864 customs carbon index revealing Bayshore's Bottomry Bond VI was redeemed in cotton sterling",
                )
                + "\n\n"
                "SIMONE DUVAL\n"
                "Graham Pinckney said you were the Virginia archivist who beat Richmond without faking a single stamp, Miss Reid. Look right here at line forty-eight, copied straight off Wharf Fourteen's iron vault register three days before Victor Delacroix chained the door. December twenty-first, eighteen sixty-four: Bayshore Maritime Holdings brigantine docked from Nassau delivering Hargrave Foundry Alloy Pour Three Sixth Brass Medallion AND executing a full Cotton-Sterling Receipt of Redemption satisfying Bottomry Bond Six in full! If that original crimson wax receipt still sits inside Wharf Fourteen's vault, Nassau's entire eighteen sixty-four lien was paid off a hundred sixty-two years ago.\n\n"
                "CLARA\n"
                "Paid off in full in December sixty-four! Miss Duval, if you certify that carbon index under oath for Graham Pinckney, Charleston's local trustees can strip Delacroix's padlock cleanly before Saturday night!\n\n"
                "Heavy leather heels echo sharply down the marble corridor. BRENTON HAYES, forty-eight, Victor Delacroix's dock-board attorney, steps straight into the open doorway and drops a crimson-stamped administrative letter squarely across Duval's 1864 carbon page.\n\n"
                "BRENTON HAYES\n"
                "Merry Christmas Eve, Miss Duval. Emergency Port Authority Administrative Suspension Warning, citing unauthorized disclosure of restricted historic wharf manifests. Sign one outside affidavit for Baltimore or Virginia tourists today, and your twelve-year South Carolina admiralty surveyor commission freezes Monday morning pending an eighteen-month ethics review. Good morning, Miss Reid.\n\n"
                "Hayes turns briskly back down the marble hall. Duval stares two silent seconds at the port seal, snaps her canvas carbon book shut, and buckles her leather satchel with clipped, practical dread. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_simone_duval",
                    50,
                    {
                        "emotional": "focused_professional_candor -> cornered_livelihood_fear",
                        "knowledge_gained": "delacroix_harbor_board_threatened_18_month_surveyor_license_suspension",
                    },
                    "Delacroix's harbor-board lawyer intimidates unshielded Simone Duval with a retaliatory port surveyor license suspension",
                )
                + "\n\n"
                "SIMONE DUVAL\n"
                "I am sorry, Miss Reid. Truly. My January mortgage clears in eight days, I spent twelve years earning my state surveyor seal, and I watched Victor's dock board bury another inspector three winters ago for asking polite questions. You have your truth off my desk; do not ask me to burn my whole career down naked on Christmas Eve.\n\n"
                "CLARA\n"
                "Do not sign a word out of pressure, Miss Duval. Take three hours in the sea air, and meet me on the public pier walk behind the market at one-forty-five. I am bringing two women who know exactly how to keep Victor Delacroix's lawyers off honest backs."
            )
        },
        "player_handoff": {
            "active_dilemma": "Unshielded Port Surveyor Simone Duval just revealed that Bayshore's 1864 Bottomry Bond VI was ALREADY PAID OFF in cotton sterling on Dec 21, 1864—killing Celeste Bain's Jan 5 lien if Wharf 14 opens—yet Delacroix's harbor-board lawyer ambushed her with a retaliatory license suspension threat. At 1:45 PM she waits rattled and unshielded in the pier alley, 400 miles outside Virginia's county seal.",
            "prompt": "Meet rattled, unshielded Simone Duval in the drizzling Charleston harbor pier alley at 1:45 PM Christmas Eve alongside Clara, newly arrived Vivienne Hargrave, and Isabel Morales—resisting every effortless four-second compulsion shortcut and winning her sworn affidavit strictly through honest daylight protection.",
        },
    }

    # =========================================================================
    # BEAT 139: Out of County, Not Out of Word (Thursday, Dec 24, 2026 | 1:45 PM)
    # =========================================================================
    move_139 = (
        "Three hours and twenty minutes later at one-forty-five Christmas Eve afternoon along "
        "the drizzling brick pier alley behind Charleston's market, I step quietly beside "
        "unshielded Simone Duval two feet from her trembling hands, four hundred miles outside "
        "Bramwell County's statutory Clause Four seal where a single four-second compulsion would "
        "stiffen her spine effortlessly without a soul in Virginia ever knowing. Deliberately "
        "dropping my eyes down to the wet cobbles with both hands tucked empty in my coat in "
        "complete fidelity to Clara's covenant, I step cleanly aside so Clara, newly arrived Dr. "
        "Vivienne Hargrave carrying Thomas Hargrave's 1864 pour-book, and Isabel Morales holding "
        "her glowing Atlantic bureau phone can lay real daylight protection straight in front of her."
    )
    beat_139 = {
        "turn_metadata": {
            "beat_id": 139,
            "scene_title": "Out of County, Not Out of Word",
            "location_id": "loc_charleston_harbor_pier_alley",
            "in_world_timestamp": "2026-12-24T13:45:00Z",
            "in_world_day_label": "Thursday, Dec 24, 2026 | 1:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 20 minutes",
            "calendar_check": "Advances monotonically +3h 20m from 2026-12-24T10:25:00Z to 2026-12-24T13:45:00Z; grounded along Charleston's harbor pier alley on Christmas Eve afternoon.",
            "why_cut_here": "Delivers Season 3 Act I's decisive multi-trigger free-will crucible (`trg_hearth_threshold_covenant` x `trg_charleston_wharf14_harbor_quarantine` x `trg_1864_sanctuary_reciprocity_seal`): 400 miles outside Virginia's county Clause Four jurisdiction, Damian refuses an easy four-second compulsion on an unshielded witness and lets Clara, Vivienne (offering real conservation consulting security via the public endowment), and Isabel (putting Hayes's retaliatory license squeeze straight onto her 4-paper Atlantic press wire) earn Simone Duval's uncoerced sworn affidavit cleanly!",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara, Vivienne, and Isabel want to give Simone Duval concrete, real-world institutional protection so she can certify her 1864 carbon book freely; Duval wants proof she will not be left financially ruined if Delacroix's dock board retaliates.",
                    "what_if_they_fail": "Without Duval's sworn affidavit, Proof #1 of `trg_charleston_wharf14_harbor_quarantine` fails and Wharf 14 stays padlocked past Saturday night.",
                    "why_now": "1:45 PM Christmas Eve—54 hours left before Saturday's 8:00 PM schism ballot, and Celeste Bain invited them to Mills House parlor at 6:30 PM tonight.",
                },
                "value_charge_flip": "proof_one_affidavit: intimidated_dead -> earned_clean_without_compulsion",
                "active_opposition_and_clock": "54h 15m to Saturday 8:00 PM Schism Ballot; Delacroix's retaliatory Port License Suspension threat; 12 days to Jan 5 Nassau recoupment.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Four hundred miles outside Virginia's legal county seal, an unshielded witness's fear could be erased in four seconds by compulsion—or met honorably through concrete human solidarity, press sunlight, and public craft.",
            "pressure_and_dilemma": "Take the invisible out-of-state shortcut (and silently betray Clara's trust plus Pinckney's zero-compulsion rule), or invest real daylight institutional backing so Simone Duval chooses courage freely.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Simone Duval and Isabel are both unshielded; Vivienne carries Tidewater vervain; Damian voluntarily declines every shortcut.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Tested 400 miles outside Bramwell County where only chosen devotion holds—Damian honors zero compulsion completely without Clara even needing to speak 'Close the ledger'.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Bramwell-Tidewater's $450,000 public conservation endowment directly provides an honest maritime-masonry consulting retainer backing Duval if Charleston's dock board retaliates.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Isabel puts Hayes's retaliatory port-license threat onto her Atlantic press wire, blunting Delacroix's intimidation.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Vivienne lays Thomas Hargrave's Nov 1864 Pour Three foundry book right beside Duval's Dec 21, 1864 customs entry—locking both halves of the 1864 chain together.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "Duval's sworn affidavit certifying 1864 cotton-sterling redemption directly threatens Celeste Bain's Jan 5 lien.",
                },
                {
                    "trigger_id": "trg_charleston_wharf14_harbor_quarantine",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_graham_pinckney", "npc_victor_delacroix", "npc_lydia_brennan", "npc_simone_duval"],
                    "interaction_or_collision": "Proof #1 (Simone Duval's sworn 1864 Nassau blockade affidavit) is secured cleanly and uncoerced, leaving Proof #2 (Isabel's Palmetto-Bayshore offshore ledger) to flip Graham Pinckney.",
                },
            ],
            "who_knows_what": {
                "npc_simone_duval": {
                    "knows": [
                        "Isabel Morales's four-paper Atlantic syndicate already called Port Authority counsel on the record asking why Hayes threatened a state surveyor over an 1864 customs index, freezing Hayes's suspension cold",
                        "Dr. Vivienne Hargrave's Bramwell-Tidewater Botanical & Archival Conservation Endowment offered her a lawful paid historic-masonry consulting contract if Charleston's board ever retaliates",
                        "Thomas Hargrave's 1864 Pour Three foundry book matches her Dec 21 customs entry to the letter",
                    ],
                    "falsely_believes": [
                        "Damian Halvorsen is simply a quiet, intensely disciplined Virginia landowner backing Clara's archival work"
                    ],
                    "hides": [
                        "Deep steady relief signing her sworn affidavit upright without bowing to Victor Delacroix"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian Halvorsen"
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "She arrived off the Richmond train with Thomas Hargrave's surviving 1864 Pour Three foundry ledger intact",
                        "Matching Pour Three straight to Simone Duval's Dec 21, 1864 Cotton-Sterling Receipt proves Bayshore's Jan 5 recoupment claim is built on a satisfied 1864 bond",
                    ],
                    "falsely_believes": [
                        "Celeste Bain will fold once confronted with Thomas Hargrave's Pour Three ledger tonight at 6:30 PM"
                    ],
                    "hides": [
                        "Quiet satisfaction seeing the $450,000 public conservation endowment she demanded in Beat 114 immediately protecting an honest working surveyor in Charleston"
                    ],
                    "must_not_know": [
                        "That Bain's physical Brass Medallion carries trace 20th-century electrolytic copper"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Her bureau just forced Port Authority legal counsel onto the record regarding Hayes's Christmas Eve threat",
                        "She is hours away from cracking Palmetto Exchange Bank's offshore wire registry connecting Victor Delacroix's $14M Wharf 14 note straight to Bayshore Maritime Holdings",
                    ],
                    "falsely_believes": [
                        "None; she is completely locked into her Charleston wire hunt"
                    ],
                    "hides": [
                        "Grudging silent respect seeing Damian drop his eyes cleanly away from an unshielded frightened woman in South Carolina"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind coastal vervain protocols"
                    ],
                },
            },
            "cause_and_effect": "Beat 138 (Hayes threatened Duval's port surveyor license over her 1864 carbon book) -> Because Damian refuses out-of-state compulsion while Isabel puts Hayes's retaliation onto her four-paper Atlantic press wire and Vivienne backs Duval with a public conservation consulting contract plus Thomas Hargrave's Pour Three ledger -> Simone Duval signs Proof #1 voluntarily, leaving only Isabel's Palmetto-Bayshore wire ledger to unlock Graham Pinckney's Section Seven writ.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Offer Duval a personal hush-money check from Alderbrook.",
                    "original_chosen_reaction": "Point straight to the permanent public Bramwell-Tidewater Conservation Endowment established in Beat 114/120—offering a completely lawful, transparent historic coastal-masonry survey contract while matching Thomas Hargrave's 1864 Pour Three ledger beside Duval's customs page.",
                    "new_light_reframe": "Pays off Season 2's permanent $450,000 public conservation cost directly as a living Season 3 shield!",
                    "voice_fingerprint_check": "Practical, principled Vivienne Hargrave cadence.",
                },
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Act friendly with Damian for stepping back.",
                    "original_chosen_reaction": "Keep her boundary razor-crisp ('I did not call Port Authority counsel for Halvorsen Manor, Damian; I called because dock lawyers do not bully public surveyors on my beat'), while handing Duval concrete press armor and promising her Palmetto-Bayshore wire proof by Christmas morning.",
                    "new_light_reframe": "Preserves Isabel's incorruptible independent voice while delivering decisive plot momentum.",
                    "voice_fingerprint_check": "Sharp, unsentimental four-paper bureau chief tone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet steadiness realizing the four-second compulsion temptation passed without even tugging at his wrist—this discipline is finally bone-deep, not merely county law.",
                    "whole_life_pressure": "Celeste Bain's 6:30 PM Christmas Eve tea invitation at Mills House looming five hours ahead.",
                    "sensory_perceptions": {
                        "sight": "Wet Charleston cobbles shining beneath salt drizzle, Vivienne's calfskin pour-book aligned cleanly beside Duval's carbon sheet, and Clara's bright approving glance.",
                        "hearing": "Seagulls crying past market eaves and Duval's fountain pen scratching firmly across sworn affidavit linen.",
                        "touch_and_kinesthetics": "Hands calm and warm inside dry wool pockets.",
                        "smell": "Salt rain, damp oyster shells, old paper, and Vivienne's subtle Tidewater vervain.",
                        "taste": "Clean coastal drizzle.",
                    },
                    "triggered_memories": [
                        "Realizing the $450,000 public conservation endowment Vivienne demanded at 2:10 AM in Beat 114 just saved an honest surveyor in South Carolina."
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet, grounded calm",
                        "hidden_underlying_emotion": "Warm unspoken pride watching honest human institutions outmuscle corporate fear without a shred of magic",
                    },
                    "needs": ["Get Duval's signed affidavit safely to Clara and prepare to face Celeste Bain at Mills House at 6:30 PM"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone_duval",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine working-class dignity snapping back straight the instant press sunlight and lawful consulting armor neutralize Hayes's threat.",
                    "whole_life_pressure": "Her mortgage and license now publicly shielded behind an Atlantic press wire and a Virginia-Tidewater conservation contract.",
                    "sensory_perceptions": {
                        "sight": "Thomas Hargrave's matching Nov 1864 Pour Three entry proving her customs log is historic gold.",
                        "hearing": "Isabel calmly quoting Port Authority legal counsel's sudden backpedal.",
                        "touch_and_kinesthetics": "Warm fountain pen steady in her hand beneath the brick archway.",
                        "smell": "Rain-wet brick and sea air.",
                        "taste": "Salt drizzle.",
                    },
                    "triggered_memories": ["Swearing her original South Carolina surveyor oath twelve years ago."],
                    "emotions": {
                        "surface_emotion": "Dry, relieved grit",
                        "hidden_underlying_emotion": "Fierce satisfaction turning the tables cleanly on Brenton Hayes",
                    },
                    "needs": ["Sign her sworn affidavit certifying line forty-eight cleanly and get it onto Graham Pinckney's desk"],
                    "intentions": "Execute Proof #1 voluntarily and note she will meet Pinckney personally tomorrow afternoon.",
                    "internal_monologue": "Port Authority counsel already backed off the second Miss Morales put four Atlantic newspapers on the line, and Dr. Hargrave backed my mortgage with an honest conservation survey contract. Hand me that pen, Miss Reid; Victor Delacroix does not own Charleston's history.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp Tidewater pride watching her public conservation endowment do genuine load-bearing civic work.",
                    "whole_life_pressure": "Slightly stiff shoulders from five hours on the morning coastal train from Richmond.",
                    "sensory_perceptions": {
                        "sight": "Duval's clear signature drying beside line forty-eight's certified photostat.",
                        "hearing": "Rain drumming softly along market tin awnings.",
                        "touch_and_kinesthetics": "Scorched leather foundry book dry inside her dark coat.",
                        "smell": "Salt drizzle and faint Alderbrook woodsmoke clinging to her wool.",
                        "taste": "Clean sea rain.",
                    },
                    "triggered_memories": ["Demanding that $450,000 permanent public endowment at 2:10 AM in Halvorsen Manor's library."],
                    "emotions": {
                        "surface_emotion": "Composed, unsentimental precision",
                        "hidden_underlying_emotion": "Deep quiet vindication seeing Bayshore's 1864 redemption proof in ink",
                    },
                    "needs": ["Face Celeste Bain tonight at 6:30 PM carrying Thomas Hargrave's foundry ledger"],
                    "intentions": "Anchor Duval cleanly with real conservation backing and prepare to inspect Bain's Brass Medallion tonight.",
                    "internal_monologue": "Paid in full in December sixty-four, matched straight to Thomas Hargrave's Alloy Pour Three. Tonight at six-thirty I want Celeste Bain to put that Brass Medallion right under my eyes.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Razor journalistic satisfaction watching corporate intimidation melt under a single on-the-record phone call.",
                    "whole_life_pressure": "Finalizing her offshore Cayman-Nassau wire corroboration linking Palmetto Exchange Bank straight to Bayshore before Christmas morning.",
                    "sensory_perceptions": {
                        "sight": "Damian standing quietly back with eyes on wet brick while the women settle business cleanly.",
                        "hearing": "Duval signing without a tremor.",
                        "touch_and_kinesthetics": "Warm cell phone tucked smoothly into her rainproof trench pocket.",
                        "smell": "Rain and harbor salt.",
                        "taste": "Strong Charleston diner coffee.",
                    },
                    "triggered_memories": ["Watching Catherine Caldwell's threats collapse under broadcast lights in Bramwell Town Hall."],
                    "emotions": {
                        "surface_emotion": "Brisk, unbought command",
                        "hidden_underlying_emotion": "Quiet admiration seeing Clara and Vivienne build real human armor",
                    },
                    "needs": ["Get back to her Charleston hotel desk and finish verifying Palmetto's $14M Nassau beneficiary wire by Christmas morning"],
                    "intentions": "Deliver her press-wire report bluntly, keep zero favors owed to Damian, and promise verified wire copy by 7:45 AM tomorrow.",
                    "internal_monologue": "Brenton Hayes folded in ninety seconds the instant four Atlantic editors asked for comment. One down. Now give me until seven-forty-five Christmas morning to pin Bayshore Maritime Holdings directly onto Palmetto Exchange Bank's fourteen-million-dollar Wharf Fourteen note.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Warm quiet pride seeing Damian drop his eyes cleanly away from an unshielded witness four hundred miles past Virginia's county line.",
                    "whole_life_pressure": "Six-thirty PM parlor conference with Celeste Bain and Eleanor Marsh four hours ahead.",
                    "sensory_perceptions": {
                        "sight": "Duval's crisp sworn affidavit sliding cleanly into her waterproof archival sleeve.",
                        "hearing": "Isabel refusing Damian's thanks before he even speaks.",
                        "touch_and_kinesthetics": "Cool rain beading softly across her unshielded collar.",
                        "smell": "Sea rain and wet brick.",
                        "taste": "Clean drizzle.",
                    },
                    "triggered_memories": ["Promising Lydia Brennan last night that zero minds get forced four hundred miles south of Virginia."],
                    "emotions": {
                        "surface_emotion": "Luminous, practical steadiness",
                        "hidden_underlying_emotion": "Deep unspoken love watching Damian honor their covenant completely out of county",
                    },
                    "needs": ["Secure Proof #1 safely and prepare with Vivienne and Eleanor for Celeste Bain at 6:30 PM"],
                    "intentions": "Accept Duval's sworn affidavit with warm gratitude and confirm Isabel's Christmas morning deadline.",
                    "internal_monologue": "Four hundred miles past Bramwell's stone, completely unshielded witness standing two feet away, and Damian did not even lift his chin. Proof one is locked clean. Now let us go see what Celeste Bain brought to Mills House parlor.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. CHARLESTON HARBOR PIER ALLEY - AFTERNOON\n\n"
                "Salt drizzle slicks brick cobbles under a quiet market arch. Damian keeps his gaze dropped cleanly to wet stone two feet from unshielded SIMONE DUVAL with hands empty, stepping back as CLARA, newly arrived VIVIENNE HARGRAVE, and ISABEL gather calmly around a sheltered iron table.\n\n"
                "ISABEL\n"
                "Relax, Miss Duval, and do not thank Damian Halvorsen; I am not here for Virginia favors. Ten minutes ago my four-paper Atlantic bureau phoned South Carolina Port Authority legal counsel on the record asking why Brenton Hayes threatened a state surveyor on Christmas Eve over an eighteen sixty-four customs index. Port counsel disavowed Hayes's suspension warning in ninety seconds flat and emailed me a written retraction.\n\n"
                "VIVIENNE HARGRAVE sets Thomas Hargrave's scorched 1864 foundry pour-book cleanly beside Duval's carbon sheet.\n\n"
                "VIVIENNE HARGRAVE\n"
                "And because press retractions do not always pay January mortgages, Miss Duval, read this draft consulting agreement from the permanent public Bramwell-Tidewater Botanical and Archival Conservation Endowment. If Charleston's dock board ever touches your state seal, our public trust retains you immediately for an eighteen-month historic coastal-masonry survey at full professional rate. Now compare Thomas Hargrave's November eighteen sixty-four Alloy Pour Three entry beside your December twenty-first customs log.\n\n"
                "SIMONE DUVAL studies both nineteenth-century entries side by side, her posture straightening cleanly as she uncaps her fountain pen and signs Clara's sworn affidavit without hesitation. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_simone_duval",
                    50,
                    {
                        "location": "charleston_harbor_pier_alley",
                        "emotional": "cornered_livelihood_fear -> steady_uncoerced_resolve",
                        "knowledge_gained": "signed_uncoerced_1864_redemption_affidavit_backed_by_atlantic_press_and_conservation_endowment",
                    },
                    "Unshielded Simone Duval signs Proof #1 voluntarily after Damian refuses out-of-state compulsion and Isabel plus Vivienne provide real daylight protection",
                )
                + "\n\n"
                "SIMONE DUVAL\n"
                "Exact match down to the Hargrave foundry hallmark and the December twenty-first brigantine manifest. There is your sworn affidavit, Miss Reid, signed clear-headed and wholly unforced, and I will look Graham Pinckney in the eye tomorrow afternoon myself. Nobody bullies a Charleston surveyor behind closed iron.\n\n"
                "CLARA seals the sworn affidavit inside her waterproof sleeve, glancing once with quiet luminous warmth toward Damian.\n\n"
                "CLARA\n"
                "Proof one locked clean without a single shortcut, four hundred miles past Bramwell's county stone. Isabel, any update on Proof two?\n\n"
                "ISABEL\n"
                "My offshore registry wire clears from Nassau by seven-forty-five Christmas morning, Clara; if Palmetto Exchange Bank's fourteen-million-dollar Wharf Fourteen note traces straight to Bayshore Maritime Holdings, I bring verified printouts straight to your loft door. Tonight, watch your backs with Celeste Bain at six-thirty."
            )
        },
        "player_handoff": {
            "active_dilemma": "Damian honored zero compulsion four hundred miles outside Virginia's county seal; backed by Isabel's four-paper press wire and Vivienne's public conservation consulting contract, unshielded Simone Duval voluntarily signed Proof #1 certifying Bayshore's 1864 Bottomry Bond VI was redeemed in cotton sterling. At 6:30 PM, Celeste Bain awaits them inside Charleston's Mills House parlor.",
            "prompt": "Advance four hours and forty-five minutes to 6:30 PM Christmas Eve dusk inside Charleston's oak-paneled Mills House parlor alongside Clara, Eleanor Marsh, and Vivienne Hargrave to inspect Celeste Bain's physical Sixth Counterpart Brass Medallion and hear Bayshore's unexpected strategic bargain.",
        },
    }

    # =========================================================================
    # BEAT 140: Oysters, Vervain, and Admiralty Law (Thursday, Dec 24, 2026 | 6:30 PM)
    # =========================================================================
    move_140 = (
        "Four hours and forty-five minutes later at six-thirty Christmas Eve dusk inside an oak-"
        "paneled private parlor off Charleston's Mills House while church bells chime softly "
        "through harbor rain outside, I take my seat calmly beside unshielded Clara, Eleanor "
        "Marsh, and Vivienne Hargrave opposite Celeste Bain with both hands visible on the green "
        "baize table and zero compulsion. Watching Bain set her brushed brass vervain pastille "
        "tin aside and place a heavy, burnished nineteenth-century Brass Medallion squarely under "
        "the warm parlor lamp, I meet her cool gaze levelly and ask why Bayshore Maritime Holdings "
        "invited us for Christmas Eve tea instead of waiting on Victor Delacroix's dock."
    )
    beat_140 = {
        "turn_metadata": {
            "beat_id": 140,
            "scene_title": "Oysters, Vervain, and Admiralty Law",
            "location_id": "loc_charleston_mills_house_parlor",
            "in_world_timestamp": "2026-12-24T18:30:00Z",
            "in_world_day_label": "Thursday, Dec 24, 2026 | 6:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 45 minutes",
            "calendar_check": "Advances monotonically +4h 45m from 2026-12-24T13:45:00Z to 2026-12-24T18:30:00Z; grounded inside a private parlor off Charleston's Mills House on Christmas Eve dusk.",
            "why_cut_here": "Elevates Celeste Bain into the sharpest adult prestige-TV adversary in the entire series: she reveals zero sentimental loyalty to Victor Delacroix, lays a burnished Brass Medallion carrying Thomas Hargrave's slanted-Roman Alloy Pour III hallmark onto green baize (where Vivienne clocks a microscopic gleam anomaly for Julian Brooks to test!), and offers a chillingly tempting *Succession* grand bargain—grant Bayshore a permanent senior Nassau Admiralty Oversight Seat over all seven Seaboard charters, and Bain personally crushes Delacroix's schism before New Year's, hands Wharf 14 back to Pinckney, and drops her January 5 lien on Halvorsen Manor!",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Celeste Bain wants Eleanor Marsh and Bramwell Crossing to concede a permanent Nassau Admiralty Oversight Seat over all seven Seaboard covenants in exchange for cleanly eliminating Victor Delacroix and the Jan 5 lien; Damian, Clara, Marsh, and Vivienne refuse to trade human civic sovereignty for a gilded offshore leash.",
                    "what_if_they_fail": "Rejecting Bain's civilized offer forces Bayshore to pivot ruthlessly straight onto Victor Delacroix's side before Saturday's 8:00 PM schism ballot.",
                    "why_now": "6:30 PM Christmas Eve—49.5 hours before Saturday 8:00 PM; Bain offers the easiest possible off-ramp before playing rough.",
                },
                "value_charge_flip": "nassau_adversary: hostile_creditor -> chillingly_reasonable_hegemon_spurned",
                "active_opposition_and_clock": "49h 30m to Saturday Dec 26 8:00 PM Schism Ballot; 12 days to Jan 5 Nassau recoupment; Bain's counter-move now unleashed.",
                "someone_behaves_badly": "Celeste Bain casually dismisses Victor Delacroix as 'a provincial lawyer who borrowed fourteen million dollars he could not service', proving Bayshore views every local human ally strictly as expendable balance-sheet leverage.",
            },
            "core_problem": "Bayshore Maritime Holdings is willing to destroy Victor Delacroix for them tonight for free—if only Eleanor Marsh and Bramwell Crossing trade seven charters' civic independence for an offshore admiralty veto.",
            "pressure_and_dilemma": "Accept Bain's clean settlement and save Charleston overnight while surrendering the Eastern Seaboard to offshore sovereign capital forever; reject it and force Bayshore straight into Delacroix's open arms before Saturday night.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Bain, Marsh, and Vivienne are all vervain-shielded; Clara sits wholly unshielded beside Damian.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Damian and Clara stand unified in rejecting gilded offshore shortcuts just as cleanly as supernatural ones.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Bain's proposed Nassau Admiralty Oversight Seat would quietly hollow out human local reciprocity under Clause Four in favor of offshore capital veto.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Bain confirms she can extinguish Delacroix's $14M Palmetto debt overnight—and warns cleanly that rejecting her offer leaves Bayshore backing Delacroix instead.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Vivienne inspects Bain's burnished Sixth Brass Medallion up close, clocking an overly uniform rim luster and discretely noting its exact cast weight for Julian Brooks's portable XRF check.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "Clara confronts Bain directly with Simone Duval's 1864 Cotton-Sterling Redemption entry—causing Bain's polite smile to tighten by one millimeter before she insists only Wharf 14's original crimson wax satisfies admiralty law.",
                },
                {
                    "trigger_id": "trg_charleston_wharf14_harbor_quarantine",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_graham_pinckney", "npc_victor_delacroix", "npc_lydia_brennan", "npc_simone_duval"],
                    "interaction_or_collision": "Bain realizes Clara knows the original 1864 Redemption Wax sits inside Wharf 14's iron vault—setting in motion her hidden Act I climax heist!",
                },
            ],
            "who_knows_what": {
                "npc_celeste_bain": {
                    "knows": [
                        "Eleanor Marsh, Vivienne Hargrave, Clara, and Damian just rejected Bayshore's civilized offer of a Nassau Admiralty Oversight Seat",
                        "Clara just revealed they hold Port Surveyor Simone Duval's certified 1864 carbon index pointing straight at an original Cotton-Sterling Receipt of Redemption locked inside Wharf 14's iron vault",
                    ],
                    "falsely_believes": [
                        "Nobody noticed the microscopic alloy-luster discrepancy on her burnished 1920s reproduction Brass Medallion"
                    ],
                    "hides": [
                        "Cold immediate pivot: if the original 1864 Redemption Wax AND the true Pour Three Sixth Medallion still sit inside Wharf 14's iron vault, she must cut a $14M extinguishment deal with Victor Delacroix and empty Wharf 14 before Pinckney's trustees open the door!"
                    ],
                    "must_not_know": [
                        "That Vivienne Hargrave already clocked the rim patina anomaly and snapped a macro close-up for Julian Brooks's spectral analyzer"
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Bain's Brass Medallion bears Thomas Hargrave's slanted-Roman hallmark, YET its smooth bright copper-gold rim lacks the uneven sand-cast antimony pitting of November 1864 Alderbrook foundry work (matching Evelyn's Vault Two locket)",
                        "Julian Brooks lands in Charleston tomorrow morning and can run spectral reflectance off her macro shots and alloy standards",
                    ],
                    "falsely_believes": [
                        "Bain might simply have had the 1864 medallion aggressively restored"
                    ],
                    "hides": [
                        "Sharp metallurgist's suspicion keeping her voice smooth while snapping two clean macro frames under the lamp"
                    ],
                    "must_not_know": [
                        "That Bain's medallion is an outright 1920s electrolytic-copper reproduction masking the fact that the true 1864 casting never left Wharf 14"
                    ],
                },
                "npc_eleanor_marsh": {
                    "knows": [
                        "Bayshore is willing to sacrifice Victor Delacroix instantly in exchange for a permanent offshore oversight veto over all seven Seaboard charters",
                        "Refusing Bain means Saturday night's Charleston vote just turned into an all-out Nassau-Delacroix alliance",
                    ],
                    "falsely_believes": [
                        "Bain will fight strictly through admiralty courts until January 5"
                    ],
                    "hides": [
                        "Quiet fierce pride seeing Bramwell refuse a gilded leash without blinking"
                    ],
                    "must_not_know": [
                        "That Bain is already preparing a harbor diesel launch to pull Wharf 14's original 1864 ledger straight out into international waters"
                    ],
                },
            },
            "cause_and_effect": "Beat 139 (Duval signed Proof #1 certifying 1864 cotton-sterling redemption) -> Because Celeste Bain offers to crush Delacroix in exchange for a permanent Nassau Oversight Seat and gets rejected flatly while Clara reveals Duval's 1864 Redemption entry and Vivienne catches a suspicious patina gleam on Bain's Brass Medallion -> Bain silently pivots toward cutting a $14M exit deal with Delacroix to raid Wharf 14 before Pinckney's trustees open it, while Vivienne sends her macro frames straight to Julian Brooks.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste_bain",
                    "obvious_cliche_reaction": "Growl angrily when they reject her deal and swear revenge.",
                    "original_chosen_reaction": "Sip cold Darjeeling without raising her voice a decibel, agree pleasantly that principles are charming luxuries, note coolly that an unverified customs carbon copy is not original 1864 crimson wax, and depart with immaculate courtesy—leaving a chilling chill in the parlor.",
                    "new_light_reframe": "Makes Bain genuinely terrifying in the *Succession* / *The Crown* register of polite ruthless capital.",
                    "voice_fingerprint_check": "Unflappable Bahamian-Oxford admiralty precision.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Shout 'That's a fake!' across the tea table prematurely.",
                    "original_chosen_reaction": "Keep her voice bone-dry while leaning in to study Thomas Hargrave's slanted-Roman hallmark, quietly notice the oddly uniform rim luster that doesn't match 1864 sand-cast antimony brass, and wait until Julian Brooks runs chemistry before making an accusation.",
                    "new_light_reframe": "Honors Vivienne's rigorous Cambridge scientific discipline.",
                    "voice_fingerprint_check": "Dry, exacting scientist's restraint.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp recognition spotting the exact parallel between Grant Whitaker's $12M Geneva trust offer and Bain's civilized Nassau Oversight Seat—same gilded cage, sharper tailor.",
                    "whole_life_pressure": "Forty-nine hours left on Charleston's clock and Christmas Eve rain thickening outside the shutters.",
                    "sensory_perceptions": {
                        "sight": "Heavy burnished brass gleaming bright on green baize beneath a shaded parlor lamp, and Bain's crisp smile tightening by one millimeter at the words 'Cotton-Sterling Receipt of Redemption'.",
                        "hearing": "St. Michael's Christmas Eve chimes echoing soft across wet slate roofs.",
                        "touch_and_kinesthetics": "Warm green baize cloth cool beneath his open forearms.",
                        "smell": "Darjeeling tea, damp oak paneling, harbor rain, and Bain's sharp vervain pastille oil.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": [
                        "Sitting across from Grant Whitaker at the Blue Ridge Inn in Beat 86 turning down twelve million tax-free in Geneva."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, razor-cool composure",
                        "hidden_underlying_emotion": "Cold alertness reading that microscopic flicker in Bain's eye when Clara named Wharf 14's original 1864 wax",
                    },
                    "needs": ["Get Clara and Vivienne cleanly back to Church Street and feed Vivienne's medallion photos straight to Julian Brooks"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celeste_bain",
                    "entity_type": "human",
                    "unconscious_effects": "Instant boardroom recalibration the second Clara mentions Simone Duval's 1864 Cotton-Sterling Receipt of Redemption.",
                    "whole_life_pressure": "Bayshore's Nassau motor launch clearing Charleston outer harbor customs tonight for a Boxing Day departure.",
                    "sensory_perceptions": {
                        "sight": "Vivienne Hargrave inspecting her burnished Brass Medallion closely under the parlor lamp.",
                        "hearing": "Eleanor Marsh rejecting Bayshore's Oversight Seat with flat Baltimore frost.",
                        "touch_and_kinesthetics": "Cool porcelain saucer balanced neatly in her gloved left hand.",
                        "smell": "Darjeeling steam and wet oak.",
                        "taste": "Dry tea and faint bitter vervain.",
                    },
                    "triggered_memories": ["Being warned by Bayshore's managing director in Nassau never to let Wharf 14's original 1864 iron box reach an open American bench."],
                    "emotions": {
                        "surface_emotion": "Immaculate, amused civility",
                        "hidden_underlying_emotion": "Urgent operational pivot realizing she must buy Victor Delacroix out tonight and lift Wharf 14's real 1864 wax before Saturday",
                    },
                    "needs": ["Withdraw gracefully without tipping her hand and meet Victor Delacroix privately before midnight"],
                    "intentions": "Make the civilized grand bargain, absorb their rejection cleanly, and warn them Bayshore never leaves a harbor without a counterparty.",
                    "internal_monologue": "They found Port Surveyor Duval's customs carbon index. That means they know Bottomry Bond Six was satisfied in cotton sterling in December sixty-four. Charming people, truly—and now I have to pay Victor Delacroix's fourteen million tonight and pull the real iron ledger straight onto my launch before Pinckney opens that door.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Foundry-heir botanical-metallurgical precision flagging an odd smoothness around the medallion's bevel.",
                    "whole_life_pressure": "Julian Brooks flying in at dawn so she can run real spectral alloy math instead of guessing.",
                    "sensory_perceptions": {
                        "sight": "Slanted Roman eleven chisel stroke copied neatly, yet the copper-gold rim gleaming too uniform for sand-cast 1864 antimony brass.",
                        "hearing": "Bain brushing Victor Delacroix aside like cheap scrap paper.",
                        "touch_and_kinesthetics": "Dry cool mahogany armrest beneath her wrist.",
                        "smell": "Darjeeling tea and harbor rain.",
                        "taste": "Crisp air.",
                    },
                    "triggered_memories": ["Inspecting the rough hand-cast antimony grain inside Clara's Vault Two brass locket under a 10x loupe in Beat 84."],
                    "emotions": {
                        "surface_emotion": "Dry, glacial focus",
                        "hidden_underlying_emotion": "Sharp scientific suspicion wanting Julian Brooks's spectrometer on this medallion immediately",
                    },
                    "needs": ["Keep her suspicion quiet until Brooks runs spectral verification tomorrow morning"],
                    "intentions": "Reject Bain's offshore oversight leash cleanly and quietly capture macro reference details of the rim luster.",
                    "internal_monologue": "Thomas Hargrave's eighteen sixty-four sand-cast antimony brass leaves microscopic slag pitting along every chamfer—I saw it under Clara's loupe on Evelyn's locket. This rim shines far too smooth and bright. Say nothing tonight; hand my close-ups to Julian Brooks at dawn.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Unbending institutional backbone forged across twenty-two years defending seven independent coastal sanctuaries.",
                    "whole_life_pressure": "Knowing rejection just handed Bayshore every reason to back Delacroix's schism.",
                    "sensory_perceptions": {
                        "sight": "Bain's velvet case snapping shut cleanly over the burnished medallion.",
                        "hearing": "Church bells ringing seven slow Christmas Eve notes outside.",
                        "touch_and_kinesthetics": "Cold leather chair arms beneath her palms.",
                        "smell": "Rain and tea.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Swearing her first oath as Baltimore Registrar never to sell a charter seat to private capital."],
                    "emotions": {
                        "surface_emotion": "Ice-clear appellate dignity",
                        "hidden_underlying_emotion": "Grim readiness for forty-eight brutal hours before Saturday's ballot",
                    },
                    "needs": ["Reject Bain's oversight seat decisively so Nassau knows Baltimore cannot be bought"],
                    "intentions": "Turn down Bayshore's bargain flatly and hold firm on Wharf 14's original 1864 records.",
                    "internal_monologue": "A permanent offshore veto over all seven Chesapeake charters in exchange for cleaning up Victor Delacroix? Give her an inch and Bayshore owns the whole coast by summer. No.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Razor observational acuity catching Bain's microscopic stillness at the mention of Cotton-Sterling Redemption.",
                    "whole_life_pressure": "Waiting for Isabel's 7:45 AM Christmas morning offshore wire confirmation.",
                    "sensory_perceptions": {
                        "sight": "Bain's manicured left thumb pausing one fraction of a second on her porcelain saucer when Clara names December twenty-first.",
                        "hearing": "Vivienne's crisp dry tone matching Marsh's refusal.",
                        "touch_and_kinesthetics": "Warm sleeve of Damian's wool coat steady right beside her shoulder.",
                        "smell": "Darjeeling, damp oak, and harbor rain.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Catching Grant Whitaker's velvet-lining slip at the Blue Ridge Inn in Beat 86."],
                    "emotions": {
                        "surface_emotion": "Crisp archival poise",
                        "hidden_underlying_emotion": "Sharp triumph knowing they just hit Bayshore's exposed nerve",
                    },
                    "needs": ["Put Duval's 1864 Redemption entry on the table to measure Bain's reaction and read her next move"],
                    "intentions": "Reject Bain's gilded leash cleanly and cite Simone Duval's Dec 21, 1864 Cotton-Sterling Receipt straight to Bain's face.",
                    "internal_monologue": "There it was—one millimeter of stillness on her porcelain saucer when I said Cotton-Sterling Receipt of Redemption. She knows the original wax inside Wharf Fourteen kills her lien dead.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. CHARLESTON MILLS HOUSE PARLOR - DUSK\n\n"
                "Christmas Eve chimes drift through harbor rain past oak shutters. CELESTE BAIN sets a heavy burnished Brass Medallion onto green baize beneath a warm parlor lamp opposite Damian, unshielded CLARA, ELEANOR MARSH, and VIVIENNE HARGRAVE.\n\n"
                "CELESTE BAIN\n"
                "Why invite you for Darjeeling instead of waiting beside Victor Delacroix? Because Victor is a provincial lawyer who mortgaged Wharf Fourteen for fourteen million dollars he cannot service, and Bayshore Maritime Holdings harbors zero sentiment for sloppy debtors. Grant Bayshore one permanent senior Nassau Admiralty Oversight Seat over all seven Chesapeake charters tonight, Registrar Marsh, and before New Year's I personally extinguish Victor's schism, hand Wharf Fourteen cleanly back to Graham Pinckney, and tear up our January fifth recoupment notice on Halvorsen Manor.\n\n"
                "VIVIENNE HARGRAVE leans close over the burnished medallion without touching it, studying the gleaming copper-gold chamfer with sudden quiet stillness. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_vivienne_hargrave",
                    25,
                    {
                        "location": "charleston_mills_house_parlor",
                        "knowledge_gained": "noticed_suspiciously_smooth_rim_luster_on_bain_medallion_unlike_1864_sand_cast_alloy_pour_iii",
                    },
                    "Vivienne Hargrave quietly clocks an anomalously smooth rim luster on Celeste Bain's Brass Medallion inconsistent with Thomas Hargrave's 1864 sand-cast antimony brass",
                )
                + "\n\n"
                "VIVIENNE HARGRAVE\n"
                "Thomas Hargrave's slanted-Roman hallmark, remarkably shiny for a hundred-sixty-two-year-old sand-cast antimony pour, Counselor. I spent twelve winters breeding winter vervain and clearing burnt iron in Goochland frost precisely so no clearing bank ever holds a mortgage over my house again; we are certainly not trading Richmond's leash for an offshore veto from Bay Street.\n\n"
                "ELEANOR MARSH\n"
                "Agreed flatly, Counselor Bain. The Chesapeake Registry answers to human civic reciprocity along this coast, never to private offshore oversight seats. Keep your bargain and take your medallion back to Nassau.\n\n"
                "CLARA rests her steady unshielded fingertips on the baize edge, watching Bain's gloved thumb.\n\n"
                "CLARA\n"
                "Especially since Port Surveyor Simone Duval just swore an uncoerced affidavit certifying Wharf Fourteen's December twenty-first, eighteen sixty-four customs index: Bayshore's Bottomry Bond Six was already satisfied in full in cotton sterling a hundred sixty-two years ago, leaving your entire January fifth recoupment notice standing on paid-off ground.\n\n"
                "Bain's gloved thumb pauses one razor-thin beat on her saucer before she snaps her velvet case cleanly shut over the medallion and rises with unruffled grace. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_celeste_bain",
                    50,
                    {
                        "location": "charleston_mills_house_parlor",
                        "emotional": "polished_transatlantic_command -> cold_operational_pivot",
                        "knowledge_gained": "clara_and_marsh_hold_simone_duval_1864_redemption_index_pointing_inside_wharf_14",
                    },
                    "Celeste Bain absorbs their rejection and realizes Wharf 14's original 1864 Redemption Wax must be extracted before Pinckney opens the vault",
                )
                + "\n\n"
                "CELESTE BAIN\n"
                "A charmingly spirited refusal, all four of you. Just remember admiralty law, Miss Reid: an index copy is not original crimson satisfaction wax. You have until Saturday at eight PM to hold Charleston inside Baltimore's Registry, because Bayshore never leaves a harbor without a counterparty. Merry Christmas Eve."
            )
        },
        "player_handoff": {
            "active_dilemma": "Damian, Clara, Eleanor Marsh, and Vivienne rejected Celeste Bain's gilded Nassau Oversight Seat, Vivienne clocked a suspicious alloy luster on Bain's Brass Medallion for Julian Brooks to test at dawn, and Clara's mention of the 1864 Cotton-Sterling Redemption pushed Bain into a cold operational pivot ahead of Saturday's 8:00 PM clock.",
            "prompt": "Return to your quiet brick carriage-house loft off Charleston's Church Street at 11:05 PM Christmas Eve night with unshielded Clara for an unhurried evening of warmth and mutual closeness before Christmas morning's press wire and Battery confrontation.",
        },
    }

    return [
        (move_137, beat_137),
        (move_138, beat_138),
        (move_139, beat_139),
        (move_140, beat_140),
    ]


def _build_chunk_11_part4() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 141-144 (Harbor Rain and Chosen Ground, Christmas Morning on the Battery, The Battery Quorum Turns, The Launch at Wharf Fourteen)."""

    # =========================================================================
    # BEAT 141: Harbor Rain and Chosen Ground (Thursday, Dec 24, 2026 | 11:05 PM)
    # =========================================================================
    move_141 = (
        "Four hours and thirty-five minutes later at eleven-oh-five Christmas Eve night inside "
        "our quiet lamplit brick carriage-house loft off Charleston's Church Street while harbor "
        "rain murmurs steady across slate tiles and Henrik plus Vivienne rest in the neighboring "
        "inn rooms across the courtyard, I turn the brass door bolt softly and set my damp wool "
        "coat aside. Crossing unhurriedly to unshielded Clara beside the tall shuttered windows "
        "with zero swagger and zero unfinished edges between us, I brush rain-chilled hair gently "
        "from her cheekbone and tell her quietly that Celeste Bain can keep every parlor on the "
        "Battery, because I would not trade a single honest inch of tonight for all seven harbors."
    )
    beat_141 = {
        "turn_metadata": {
            "beat_id": 141,
            "scene_title": "Harbor Rain and Chosen Ground",
            "location_id": "loc_charleston_carriage_house_loft",
            "in_world_timestamp": "2026-12-24T23:05:00Z",
            "in_world_day_label": "Thursday, Dec 24, 2026 | 11:05 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 35 minutes",
            "calendar_check": "Advances monotonically +4h 35m from 2026-12-24T18:30:00Z to 2026-12-24T23:05:00Z; grounded inside the Church Street carriage-house loft in Charleston on Christmas Eve night.",
            "why_cut_here": "Delivers Consensual Adult Intimacy Sequence #2 honoring 50% non-graphic soft-erotic literary prose / 50% crisp HBO fade-to-black while explicitly paying off Beat 139's out-of-county free-will triumph: Clara names what it meant watching Damian refuse an effortless four-second compulsion on unshielded Simone Duval four hundred miles outside Virginia's legal reach, grounding their mutual adult closeness before Christmas morning's explosive turn.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants Damian to know she saw every quiet choice he made in Beat 139's pier alley and Beat 140's parlor; Damian wants unhurried, wholly present closeness with the woman who anchors his free will.",
                    "what_if_they_fail": "None—this is the earned emotional still center before Act I's Boxing Day maritime storm.",
                    "why_now": "11:05 PM Christmas Eve night, nine hours before Isabel's wire alert and Julian Brooks's spectral bombshell shatter Christmas morning.",
                },
                "value_charge_flip": "out_of_county_doubt: silently_tested -> proven_unshakeable_in_chosen_closeness",
                "active_opposition_and_clock": "44h 55m to Saturday Dec 26 8:00 PM Schism Ballot; 11 days to Jan 5 Nassau recoupment.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Four hundred miles past Bramwell's granite boundary stone, every external county rule vanished—and Damian still chose restraint and parity over hollow control.",
            "pressure_and_dilemma": "None tonight; both adults choose unhurried warmth before Christmas morning's storm.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara stands wholly unshielded in warm loft lamplight with her brass locket resting safely four hundred miles north in Vault Two.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Clara affirms explicitly that Beat 139 proved their covenant lives inside Damian's chosen character, not merely Virginia court jurisdiction.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Zero compulsion exercised anywhere in Virginia or South Carolina.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Delacroix's harbor schism waits beyond the rain until Christmas morning.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Julian Brooks lands at dawn to inspect Vivienne's close-up medallion photos.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "Bain's January 5 deadline waits past Christmas rain.",
                },
                {
                    "trigger_id": "trg_charleston_wharf14_harbor_quarantine",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_graham_pinckney", "npc_victor_delacroix", "npc_lydia_brennan", "npc_simone_duval"],
                    "interaction_or_collision": "Proof #1 secured cleanly; Proof #2 arrives with Isabel at 7:45 AM Christmas morning.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian looked at frightened, unshielded Simone Duval two feet away in South Carolina and dropped his eyes without a flicker of hesitation",
                        "They refused Celeste Bain's gilded offshore leash together as equal partners",
                    ],
                    "falsely_believes": [
                        "None; she meets him in total unarmored stillness"
                    ],
                    "hides": [
                        "Deep overflowing tenderness pulling him close against the warm rain-lit shutters"
                    ],
                    "must_not_know": [
                        "That Celeste Bain is cutting a secret $14M buyout deal with Victor Delacroix right now across town"
                    ],
                },
            },
            "cause_and_effect": "Beat 140 (They refused Bain's offshore oversight leash cleanly) -> Because Clara honors Damian's out-of-county restraint in Beat 139 and meets him in unhurried, unshielded adult warmth fading cleanly to black -> Both enter Beat 142's Christmas morning press-wire and spectral-lab bombshell completely united.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Make a grand melodramatic vow ignoring the real Charleston storm outside.",
                    "original_chosen_reaction": "Name the exact two-second detail she watched in Beat 139's pier alley—Damian dropping his gaze cleanly away from unshielded Simone Duval four hundred miles past Bramwell's county stone—then guide his hands and mouth into slow, warm, non-graphic sensual closeness fading crisply to black.",
                    "new_light_reframe": "Anchors consensual gothic intimacy directly in character growth and earned free-will choice.",
                    "voice_fingerprint_check": "Warm, wry, unmistakable Clara Reid cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, profound stillness feeling coastal rain hush outside while Clara's warm palms frame his face without an ounce of fear or distance.",
                    "whole_life_pressure": "Isabel's 7:45 AM Christmas morning wire drop and Graham Pinckney's Battery meeting waiting past dawn.",
                    "sensory_perceptions": {
                        "sight": "Amber bedside lamplight glowing over old Charleston brick, damp rain gleaming through louvered shutters, and Clara's soft dark eyes smiling up at him.",
                        "hearing": "Harbor rain drumming gentle along slate eaves and Clara's warm breath right beside his mouth.",
                        "touch_and_kinesthetics": "Warm skin beneath soft knit slipping past her shoulder, steady fingertips curling gently into his nape, and calm unhurried closeness.",
                        "smell": "Clean coastal rain, warm brick hearth, and soft cedar warmth at her collarbone.",
                        "taste": "Warm lips and quiet ease.",
                    },
                    "triggered_memories": [
                        "Realizing four hundred miles from Virginia that he never once wanted his old careless control back."
                    ],
                    "emotions": {
                        "surface_emotion": "Tender, anchored stillness",
                        "hidden_underlying_emotion": "Complete quiet devotion honoring every honest mile that brought them to this room",
                    },
                    "needs": ["Hold Clara close in unhurried warmth before Christmas morning breaks"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Effortless unshielded warmth knowing her trust in Damian held four hundred miles beyond any Virginia court order.",
                    "whole_life_pressure": "Simone Duval's signed affidavit resting safely inside her waterproof archival sleeve on the writing table.",
                    "sensory_perceptions": {
                        "sight": "Lamplit brick shadows softening Damian's dark collar as he leans into her palm.",
                        "hearing": "Distant harbor bell tolling softly through Christmas Eve rain.",
                        "touch_and_kinesthetics": "His steady hands warming the curve of her waist and ribs while his lips trace gently along her jaw, neck, and collarbone.",
                        "smell": "Harbor rain, warm linen, and faint wool cedar.",
                        "taste": "Warmth against her lips.",
                    },
                    "triggered_memories": ["Watching Damian look down at wet Charleston cobbles in Beat 139 so Simone Duval could choose courage freely."],
                    "emotions": {
                        "surface_emotion": "Radiant, unhurried warmth",
                        "hidden_underlying_emotion": "Deep fearless love welcoming every inch of this chosen closeness",
                    },
                    "needs": ["Tell him plainly what Beat 139 meant and share a slow, unguarded Christmas Eve night together"],
                    "intentions": "Draw him close with tender candor and linger together in warm lamplight until sunrise.",
                    "internal_monologue": "Four hundred miles past Bramwell's county line, a panicked unshielded witness standing right in front of him, and he never even twitched toward the easy trick. Leave Celeste Bain and Charleston Harbor out in the rain tonight, Damian.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. CHARLESTON CARRIAGE HOUSE LOFT - NIGHT\n\n"
                "Christmas Eve rain murmurs across slate tiles outside tall louvered shutters while amber lamplight warms exposed Charleston brick. Unshielded CLARA leans softly into Damian's palm, resting both warm hands lightly against his dark linen collar. "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    50,
                    {
                        "location": "charleston_carriage_house_loft",
                        "emotional": "anchored_chosen_warmth_before_charleston -> deep_unshakeable_chosen_devotion",
                    },
                    "Damian meets unshielded Clara in unhurried Christmas Eve closeness after honoring free will 400 miles outside Virginia's county seal",
                )
                + "\n\n"
                "CLARA\n"
                "Do you know what I kept thinking about all evening inside that Mills House parlor, Damian? Not Celeste Bain's polished voice, and not her shiny brass medallion. I kept thinking about one-forty-five in that rainy pier alley. Four hundred miles past Bramwell's granite boundary stone, an unshielded woman panicking two feet from your sleeve, nobody in Virginia watching, and you dropped your eyes to the wet cobbles without hesitating half a second.\n\n"
                "She lifts onto her toes, her fingers sliding warmly into the dark hair at his nape as her mouth meets his in a slow, lingering kiss full of quiet heat and unhurried certainty. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {
                        "location": "charleston_carriage_house_loft",
                        "emotional": "clear_morning_strategic_poise -> radiant_unarmored_christmas_eve_intimacy",
                    },
                    "Unshielded Clara affirms Damian's out-of-county restraint and initiates unhurried, consensual gothic intimacy",
                )
                + "\n\n"
                "CLARA\n"
                "That was not county probation keeping your hands clean today, Damian; that was simply you. Slow down now. Keep your palms right there along my waist and ribs while this dark wool slips off my shoulder. Let your lips trace down the curve of my jaw to my neck while harbor rain washes every parlor lawyer out of this room.\n\n"
                "Amber lamplight glides softly across warm skin as Damian's mouth moves unhurriedly from her lips along her throat to the steady pulse above her collarbone, every caress patient and held in tender restraint while her breath warms his cheek and her palms curve gently down his back.\n\n"
                "CLARA\n"
                "Right there. Stay wholly close against me while the rain drums steady across the roof and Charleston's church bells fade out over the marsh. Zero brass lockets, zero offshore strings, zero clever wagers waiting on the bedside table. Nothing left between us except warm skin, steady breath, your lips lingering gently along my neck and collarbone, and two stubborn people who earned every quiet hour of tonight. Hold me right here until Christmas morning.\n\n"
                "Her lips find his again in slow, deep warmth as lamplight softens the line of her collarbone and he draws her gently across the linen.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "After a deeply anchored, unshielded Christmas Eve night in Charleston's carriage-house loft, Christmas morning arrives on Friday, Dec 25—and both Isabel Morales's offshore wire trace and Julian Brooks's medallion spectral check are about to land.",
            "prompt": "Fast-forward eight hours and forty minutes across the fade-to-black to 7:45 AM Christmas morning inside the sunlit Church Street carriage-house loft as Clara pours strong coastal coffee and Henrik brings Isabel Morales up from the courtyard right as Julian Brooks calls urgent.",
        },
    }

    # =========================================================================
    # BEAT 142: Christmas Morning on the Battery (Friday, Dec 25, 2026 | 7:45 AM)
    # =========================================================================
    move_142 = (
        "Eight hours and forty minutes across the fade-to-black to seven-forty-five Christmas "
        "morning inside our gray-lit Church Street carriage-house loft, I swing the louvered "
        "shutters open onto cool salt mist while unshielded Clara stands beside the marble "
        "counter in my charcoal linen button-down with the cuffs folded twice pouring strong "
        "coastal coffee. Stepping smoothly to unlatch the courtyard stairs when Henrik knocks "
        "cleanly ahead of a wind-flushed Isabel Morales clutching fresh Nassau wire sheets right "
        "as Julian Brooks's name lights up Clara's phone, I pour four warm mugs and ask Isabel "
        "dryly what she just wrapped for Victor Delacroix's Christmas stocking."
    )
    beat_142 = {
        "turn_metadata": {
            "beat_id": 142,
            "scene_title": "Christmas Morning on the Battery",
            "location_id": "loc_charleston_carriage_house_loft",
            "in_world_timestamp": "2026-12-25T07:45:00Z",
            "in_world_day_label": "Friday, Dec 25, 2026 | 7:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 40 minutes",
            "calendar_check": "Advances monotonically +8h 40m from 2026-12-24T23:05:00Z to 2026-12-25T07:45:00Z; grounded inside the Church Street loft on Christmas morning, Friday Dec 25.",
            "why_cut_here": "Cuts crisply out of Beat 141's fade-to-black straight into a twin Christmas morning breakthrough: Isabel delivers Proof #2 (verified Nassau registry filings proving Palmetto Exchange Bank's $14M Wharf 14 note is owned by Bayshore Maritime Holdings' offshore subsidiary—shattering Delacroix's 'independent Southern Seaboard' pitch!) AND newly landed Julian Brooks calls urgent over speakerphone alerting them he spotted an alarming metallurgical anomaly in Vivienne's Mills House photos of Bain's Brass Medallion!",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Isabel wants to verify dates cleanly before publishing her four-paper Palmetto-Bayshore expose; Clara, Henrik, and Damian want Proof #2 onto Graham Pinckney's Battery townhouse desk today before Saturday's 8:00 PM schism vote.",
                    "what_if_they_fail": "Delaying past today lets Delacroix finalize his Saturday ballot and gives Bain extra cover behind her questionable Brass Medallion.",
                    "why_now": "7:45 AM Christmas morning—36 hours and 15 minutes left before Saturday 8:00 PM.",
                },
                "value_charge_flip": "charleston_leverage: cornered -> twin_breakthroughs_in_hand",
                "active_opposition_and_clock": "36h 15m to Saturday Dec 26 8:00 PM Schism Ballot; 11 days to Jan 5 Nassau recoupment.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Victor Delacroix pitched St. Michaels and Savannah an 'independent Southern Seaboard charter' while secretly mortgaging Charleston Wharf 14 for $14M straight to Bayshore Maritime Holdings' own Nassau subsidiary—AND Celeste Bain's shiny Brass Medallion just failed Julian Brooks's initial spectral reflectance check!",
            "pressure_and_dilemma": "Convene Graham Pinckney's Battery townhouse quorum on Christmas afternoon with both uncoerced proofs AND Brooks's chemistry findings before Bain and Delacroix realize how exposed they are.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara remains wholly unshielded in Damian's charcoal button-down; Isabel is unshielded; zero compulsion anywhere.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Complete adult parity and zero compulsion maintained straight through Christmas morning.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Bramwell's permanent stewardship stands rock-steady north in Virginia.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Isabel's verified Nassau registry sheets expose Delacroix's $14M Wharf 14 indenture as Bayshore-owned—destroying his Southern independence narrative.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Julian Brooks flags a shocking trace-copper anomaly on Vivienne's close-up photographs of Celeste Bain's Brass Medallion.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "If Bain's physical medallion proves a later reproduction, Bayshore's physical standing on Bottomry Bond VI cracks wide open.",
                },
                {
                    "trigger_id": "trg_charleston_wharf14_harbor_quarantine",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_graham_pinckney", "npc_victor_delacroix", "npc_lydia_brennan", "npc_simone_duval"],
                    "interaction_or_collision": "Proof #2 (Isabel's verified Palmetto-Bayshore offshore ledger) just landed cleanly—giving Pinckney both required proofs for Section Seven Harbor Receivership!",
                },
            ],
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Bahamian corporate registry filings prove Palmetto Exchange Bank's offshore marine trust successor holding Victor Delacroix's $14M Wharf 14 mortgage is wholly owned by Bayshore Maritime Holdings of Nassau",
                        "She is publishing across all four Atlantic papers at noon tomorrow strictly on her own bureau authority",
                    ],
                    "falsely_believes": [
                        "Pinckney's Battery trustees will simply lock Delacroix out peacefully once they see her wire proof"
                    ],
                    "hides": [
                        "Electric investigative triumph knowing her Christmas morning scoop blows Charleston Harbor wide open"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik"
                    ],
                },
                "npc_julian_brooks": {
                    "knows": [
                        "Comparing Vivienne Hargrave's Mills House macro shots against his November XRF standards from Clara's Vault Two locket shows an unmistakable spectral copper anomaly around Bain's medallion rim",
                        "He is finishing quantitative verification with Vivienne before bringing his full lab printout to Graham Pinckney's townhouse at 3:10 PM",
                    ],
                    "falsely_believes": [
                        "None; his chemistry is airtight"
                    ],
                    "hides": [
                        "Stunned forensic excitement realizing Celeste Bain may be carrying a masterwork 1920s reproduction"
                    ],
                    "must_not_know": [
                        "That Bain and Delacroix are already planning to empty Wharf 14's vault before Pinckney's writ opens it"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Graham Pinckney agreed to convene an emergency Christmas afternoon session at his Battery townhouse at 3:10 PM sharp",
                        "Both uncoerced proofs required under Section Seven are now sitting on the marble counter",
                    ],
                    "falsely_believes": [
                        "None"
                    ],
                    "hides": [
                        "Quiet dry amusement noticing Clara relaxed in Damian's rolled charcoal button-down before stepping politely back to the coffee pot"
                    ],
                    "must_not_know": [
                        "That Celeste Bain already has a diesel launch cleared in Charleston outer harbor"
                    ],
                },
            },
            "cause_and_effect": "Beat 141 (Damian and Clara anchored their unshielded partnership on Christmas Eve) -> Because Isabel delivers Proof #2 exposing Bayshore's ownership of Delacroix's $14M Palmetto Wharf 14 mortgage AND Julian Brooks flags a copper anomaly on Bain's Brass Medallion -> Both Section Seven proofs converge on Graham Pinckney's Battery townhouse at 3:10 PM Christmas afternoon.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Tease Clara coyly about wearing Damian's shirt.",
                    "original_chosen_reaction": "Ignore domestic wardrobe completely with brisk newsroom laser focus, drop her certified Bahamian corporate registry printouts squarely beside Clara's coffee mug, and announce her four-paper Boxing Day noon publication clock without asking anyone's permission.",
                    "new_light_reframe": "Keeps Isabel razor-authentic and propels the Christmas morning pace like *The Wire*.",
                    "voice_fingerprint_check": "Crisp, brisk, wholly unbought Isabel Morales cadence.",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "obvious_cliche_reaction": "Blurts out an unverified wild guess over the phone.",
                    "original_chosen_reaction": "Speak like a disciplined Chief Conservation Chemist: flag the anomalous copper reflectance signature against Clara's Vault Two locket baseline and promise his verified spectral curve at Pinckney's townhouse at three-ten sharp.",
                    "new_light_reframe": "Builds taut anticipation for Beat 143's forensic reveal.",
                    "voice_fingerprint_check": "Methodical, crisp museum-chemist tone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seamless shift from Christmas morning quiet into razor tactical readiness as Proof #2 and Brooks's alloy warning hit simultaneously.",
                    "whole_life_pressure": "Thirty-six hours until Delacroix's Saturday 8:00 PM ballot and seven hours until Pinckney's Battery townhouse session.",
                    "sensory_perceptions": {
                        "sight": "Gray coastal light through open shutters, Clara composed in his rolled charcoal linen button-down beside steaming mugs, and Isabel's crisp Bahamian registry flowcharts.",
                        "hearing": "Courtyard palms rustling in salt mist and Brooks's brisk voice crackling clear over speakerphone.",
                        "touch_and_kinesthetics": "Warm ceramic mug steady in his hand.",
                        "smell": "Strong dark coastal coffee, damp brick, and crisp harbor air.",
                        "taste": "Rich black coffee.",
                    },
                    "triggered_memories": [
                        "Beat 13 and Beat 125 sunlit morning-after coffee turning cleanly into high-stakes action beside Clara."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, razor-alert poise",
                        "hidden_underlying_emotion": "Cold strategic focus realizing Bain's brass medallion might not even be genuine 1864 Pour Three",
                    },
                    "needs": ["Get both proofs plus Brooks's verified assay straight onto Graham Pinckney's Battery table at 3:10 PM"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Pure investigative rush holding ironclad Bahamian corporate-beneficiary filings on Christmas morning.",
                    "whole_life_pressure": "Four Atlantic managing editors waiting on her Boxing Day noon headline.",
                    "sensory_perceptions": {
                        "sight": "Clean highlighted Bahamian ownership lines linking Palmetto Exchange Bank's offshore trust straight to Bayshore Maritime Holdings.",
                        "hearing": "Brooks confirming a metallurgical anomaly on Bain's medallion over speaker.",
                        "touch_and_kinesthetics": "Warm coffee mug thawing rain-chilled fingers.",
                        "smell": "Strong coffee and damp Charleston plaster.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Breaking Piedmont Heritage's $40M bond story back in Season 1."],
                    "emotions": {
                        "surface_emotion": "Fierce, brisk command",
                        "hidden_underlying_emotion": "Electric pride knowing her four-paper Atlantic bureau just out-dug both Charleston and Baltimore",
                    },
                    "needs": ["Deliver certified copies for Pinckney's afternoon meeting and lock her Boxing Day noon press run"],
                    "intentions": "Present Proof #2 cleanly and warn everyone she publishes Boxing Day noon sharp regardless of coastal politics.",
                    "internal_monologue": "Victor Delacroix told St. Michaels and Savannah he was defending southern harbor independence while mortgaging Wharf Fourteen straight to Bayshore Maritime Holdings of Nassau for fourteen million dollars. Merry Christmas, Victor.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Effortless morning-after clarity clicking both Section Seven proofs and Brooks's copper anomaly straight into one clear line.",
                    "whole_life_pressure": "Getting dressed cleanly and gathering Simone Duval's affidavit before Pinckney's 3:10 PM Battery session.",
                    "sensory_perceptions": {
                        "sight": "Isabel's crisp corporate ownership tree naming Bayshore Maritime Holdings beside Wharf 14's $14M note.",
                        "hearing": "Henrik confirming Pinckney's 3:10 PM Battery townhouse quorum.",
                        "touch_and_kinesthetics": "Warm rolled cuffs of Damian's charcoal linen shirt soft around her wrists.",
                        "smell": "Coastal coffee and salt air.",
                        "taste": "Hot dark roast.",
                    },
                    "triggered_memories": ["Standing in Beat 135 and Beat 13 wearing Damian's cuffs while breaking an ambush before breakfast."],
                    "emotions": {
                        "surface_emotion": "Luminous, sharp composure",
                        "hidden_underlying_emotion": "Thrilled certainty seeing both Section Seven proofs locked clean without a single coerced mind",
                    },
                    "needs": ["Verify Brooks brings his complete spectral comparison to Pinckney's townhouse at 3:10 PM"],
                    "intentions": "Thank Isabel cleanly, coordinate Brooks on speaker, and confirm all allies converge on Pinckney's townhouse at 3:10 PM.",
                    "internal_monologue": "Proof one from Simone Duval, Proof two straight off Isabel's Nassau wire, AND Julian Brooks just caught a copper anomaly on Celeste Bain's shiny medallion. Graham Pinckney is going to strip Victor Delacroix's padlock by four o'clock.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Grounded fraternal calm orchestrating logistics quietly without fanfare.",
                    "whole_life_pressure": "Scarred left shoulder stiff from sleeping in damp coastal rain.",
                    "sensory_perceptions": {
                        "sight": "Isabel's highlighted Nassau subsidiary lines gleaming under gray shutter light.",
                        "hearing": "Julian Brooks warning them to wait for quantitative lab numbers at three-ten.",
                        "touch_and_kinesthetics": "Warm mug steadying chilled knuckles.",
                        "smell": "Coffee and rain-wet palmetto.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Watching Thomas Hargrave pour Alloy Pour Three in November 1864."],
                    "emotions": {
                        "surface_emotion": "Dry, steady poise",
                        "hidden_underlying_emotion": "Sharp suspicion wondering where the real 1864 Pour Three Sixth Seal sits if Bain's piece fails Brooks's check",
                    },
                    "needs": ["Get everyone to Graham Pinckney's Battery townhouse cleanly at 3:10 PM"],
                    "intentions": "Confirm Pinckney's 3:10 PM quorum and ask Brooks plainly what an alloy mismatch implies about Wharf 14's vault.",
                    "internal_monologue": "If Celeste Bain's medallion fails Julian's 1864 Pour Three baseline, then Nassau never even held the real casting—which means the genuine Sixth Seal is still sitting inside Wharf Fourteen's iron vault right next to that redemption wax.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. CHARLESTON CARRIAGE HOUSE LOFT - MORNING\n\n"
                "Gray Christmas morning mist drifts through open louvered shutters. Unshielded CLARA stands relaxed in Damian's rolled-cuff charcoal linen shirt pouring strong coastal coffee as HENRIK ushers in wind-flushed ISABEL clutching fresh Bahamian registry printouts right as JULIAN BROOKS rings live on speakerphone. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_clara",
                    25,
                    {
                        "location": "charleston_carriage_house_loft",
                        "clothing_appearance": "damian_charcoal_linen_shirt_rolled_cuffs_no_locket",
                        "emotional": "radiant_unarmored_christmas_eve_intimacy -> razor_christmas_morning_focus",
                    },
                    "Unshielded Clara transitions crisply out of Christmas Eve stillness into morning investigative breakthroughs",
                )
                + "\n\n"
                "ISABEL\n"
                "Merry Christmas, Clara, and skip the small talk; my four-paper Atlantic bureau just pulled certified Nassau corporate-beneficiary records clearing at six-thirty AM. Look right here: Palmetto Exchange Bank's offshore marine trust successor holding Victor Delacroix's fourteen-million-dollar Wharf Fourteen mortgage is wholly owned by Bayshore Maritime Holdings of Nassau. Victor pitched Savannah and St. Michaels an independent Southern Seaboard charter while mortgaging his own wharf straight to Bay Street. That goes live across four Atlantic front pages at noon tomorrow strictly on my press authority.\n\n"
                "HENRIK\n"
                "There is Proof two, Clara, completely uncoerced. Graham Pinckney just confirmed his Battery townhouse at three-ten sharp with Lydia Brennan, Eleanor Marsh, and Simone Duval attending. Julian, you are live on speaker; what did Vivienne's Mills House medallion frames show?\n\n"
                "JULIAN BROOKS (V.O.)\n"
                "Merry Christmas, everyone, and hold your hats. I landed at six, compared Vivienne's high-resolution lamp macro frames of Celeste Bain's burnished Brass Medallion directly against my verified November eighteen sixty-four XRF alloy standards off Clara's Vault Two locket, and caught an unmistakable bright copper reflectance anomaly along the beveled rim. I am finishing quantitative trace curves with Vivienne right now and bringing the full printout to Pinckney's townhouse at three-ten sharp.\n\n"
                "CLARA sets her coffee mug down beside Isabel's Bahamian corporate tree, eyes sparkling sharp. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_isabel",
                    50,
                    {
                        "location": "charleston_carriage_house_loft",
                        "knowledge_gained": "verified_palmetto_exchange_14m_wharf_14_mortgage_wholly_owned_by_bayshore_nassau",
                    },
                    "Isabel delivers Proof #2 proving Palmetto Exchange Bank's $14M Wharf 14 note belongs to Bayshore Maritime Holdings of Nassau",
                )
                + "\n\n"
                "CLARA\n"
                "Wait a minute, Julian. If Celeste Bain's shiny medallion does not match Thomas Hargrave's November eighteen sixty-four sand-cast antimony alloy, then where on earth is the real Alloy Pour Three Sixth Seal, and why did Bain's gloved thumb freeze last night the instant I named Simone Duval's customs index?\n\n"
                "HENRIK\n"
                "Right where Simone Duval's December twenty-first, eighteen sixty-four customs index logged it arriving, Clara: locked inside Wharf Fourteen's iron vault right beside the Cotton-Sterling Receipt of Redemption. Give me ten minutes to pull the car around and grab Vivienne from the rail station hotel; at three-ten we hand Graham Pinckney everything he needs to strip Victor's padlock before Saturday night."
            )
        },
        "player_handoff": {
            "active_dilemma": "Isabel just delivered Proof #2 exposing Bayshore Maritime Holdings as the hidden owner of Delacroix's $14M Wharf 14 Palmetto mortgage, AND Julian Brooks flagged a shocking copper-reflectance anomaly on Celeste Bain's Brass Medallion. Both uncoerced proofs converge on Graham Pinckney's Battery townhouse at 3:10 PM Christmas afternoon.",
            "prompt": "Advance seven hours and twenty-five minutes to 3:10 PM Christmas afternoon inside Graham Pinckney's antique-lined Charleston Battery townhouse alongside Clara, Henrik, Eleanor Marsh, Vivienne Hargrave, Lydia Brennan, Isabel Morales, uncoerced Simone Duval, and Julian Brooks to trigger Section Seven Harbor Receivership and hear Brooks's verified alloy verdict.",
        },
    }

    # =========================================================================
    # BEAT 143: The Battery Quorum Turns (Friday, Dec 25, 2026 | 3:10 PM)
    # =========================================================================
    move_143 = (
        "Seven hours and twenty-five minutes later at three-ten Christmas afternoon inside Graham "
        "Pinckney's antique-lined Charleston Battery townhouse twenty-nine hours before Victor "
        "Delacroix's Saturday eight o'clock schism ballot, I stand quietly by the tall fireplace "
        "mantel beside Henrik with both hands visible and zero compulsion while unshielded Clara, "
        "Eleanor Marsh, Lydia Brennan, Vivienne Hargrave, Isabel Morales, uncoerced Port Surveyor "
        "Simone Duval, and Julian Brooks ring Pinckney's long mahogany library table. Watching "
        "Pinckney set his tortoise-shell spectacles cleanly across Simone Duval's sworn affidavit "
        "and Isabel's Bahamian corporate filings, I wait without a hint of triumph as Charleston's "
        "senior trustee renders his local verdict."
    )
    beat_143 = {
        "turn_metadata": {
            "beat_id": 143,
            "scene_title": "The Battery Quorum Turns",
            "location_id": "loc_charleston_pinckney_townhouse",
            "in_world_timestamp": "2026-12-25T15:10:00Z",
            "in_world_day_label": "Friday, Dec 25, 2026 | 3:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 25 minutes",
            "calendar_check": "Advances monotonically +7h 25m from 2026-12-25T07:45:00Z to 2026-12-25T15:10:00Z; grounded inside Graham Pinckney's Charleston Battery townhouse on Christmas afternoon.",
            "why_cut_here": "Pays off `trg_charleston_wharf14_harbor_quarantine`'s exact two-proof zero-compulsion rule with prickly Lowcountry realism (Pinckney still refuses to get cozy with Virginia immortals, yet his honor snaps hard against Delacroix mortgaging Wharf 14 to Nassau!)—invoking Section Seven Harbor Receivership to open Wharf 14 tomorrow night at 7:00 PM (one hour before Delacroix's schism ballot) right as Julian Brooks drops the explosive forensic bombshell that Celeste Bain's Brass Medallion carries 0.4% modern electrolytic copper (a 1920s reproduction!), meaning the REAL 1864 Sixth Seal is still inside Wharf 14!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Eleanor Marsh, Lydia Brennan, Clara, and Vivienne want Graham Pinckney to sign Charleston's Section Seven Battery Trustee Writ opening Wharf 14 before Saturday's 8:00 PM ballot; Pinckney wants airtight local Charleston justification without handing Baltimore permanent control.",
                    "what_if_they_fail": "If Wharf 14 stays sealed until Saturday 8:00 PM, Delacroix fractures the coast and Bayshore buries the 1864 Redemption Wax forever.",
                    "why_now": "3:10 PM Christmas afternoon—28 hours and 50 minutes until Saturday 8:00 PM; signing the Section Seven Writ schedules lawful Charleston County deputy marshal entry for 7:00 PM tomorrow night.",
                },
                "value_charge_flip": "charleston_trustee_board: locked_out -> section_seven_writ_signed_plus_reproduction_bombshell",
                "active_opposition_and_clock": "28h 50m to Saturday 8:00 PM Schism Ballot; 27h 50m until 7:00 PM lawful vault opening; Bain's hidden pre-emptive counter-move already moving offscreen!",
                "someone_behaves_badly": "Graham Pinckney refuses to shake Damian's hand even after signing the Section Seven Writ, telling Damian dryly that removing Victor Delacroix does not make a Battery trustee fond of century-old Virginia immortals.",
            },
            "core_problem": "Pinckney's Section Seven Writ legally opens Wharf 14 tomorrow night at 7:00 PM—AND Julian Brooks just proved Celeste Bain's Brass Medallion is a 1920s electrolytic-copper reproduction, meaning the authentic 1864 Alloy Pour III Sixth Seal AND Cotton-Sterling Redemption Wax are sitting unprotected inside Wharf 14's vault right now while Delacroix still holds the key!",
            "pressure_and_dilemma": "Breaking Wharf 14's chancery padlock early without the County Deputy Marshal's 7:00 PM writ voids Section Seven legally; waiting twenty-seven hours gives Delacroix and Bain one terrifying final window.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Pinckney, Brennan, Marsh, and Vivienne stand vervain-steeped; Simone Duval, Isabel, Brooks, and Clara remain wholly unshielded and uncoerced.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero forced minds logged across both Virginia and South Carolina.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Lydia Brennan formally pledges Savannah's vote stays solidly with Baltimore once Pinckney signs Section Seven.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Pinckney formally triggers the local-trustee exception clause: Charleston's Battery Board moves to strip Delacroix's padlock cleanly tomorrow at 7:00 PM without Northern preemption.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Julian Brooks proves Celeste Bain's burnished medallion carries 0.4% modern electrolytic copper—a 1920s reproduction—meaning the genuine 1864 Sixth Seal never left Charleston Wharf 14!",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "Exposing Bain's reproduction medallion + opening Wharf 14's 1864 Redemption Wax tomorrow night at 7:00 PM threatens to annihilate Bayshore's January 5 recoupment claim.",
                },
                {
                    "trigger_id": "trg_charleston_wharf14_harbor_quarantine",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_graham_pinckney", "npc_victor_delacroix", "npc_lydia_brennan", "npc_simone_duval"],
                    "interaction_or_collision": "Both uncoerced proofs verified live before Pinckney and Lydia Brennan; Pinckney signs the emergency Section Seven Battery Trustee Writ opening Wharf 14 at 7:00 PM Saturday under County Deputy Marshal witness.",
                },
            ],
            "who_knows_what": {
                "npc_graham_pinckney": {
                    "knows": [
                        "Simone Duval voluntarily swore her 1864 Cotton-Sterling Redemption affidavit without a shred of Halvorsen coercion",
                        "Isabel Morales's certified Nassau filings prove Victor Delacroix mortgaged Charleston Wharf 14 for $14M directly to Bayshore Maritime Holdings' subsidiary",
                        "Under Battery Charter Section Seven, he and his majority trustees just signed the emergency writ opening Wharf 14's 1864 iron vault tomorrow Saturday at 7:00 PM under a Charleston County Deputy Marshal",
                    ],
                    "falsely_believes": [
                        "Delacroix's Chancery padlock guarantees Wharf 14's vault remains sealed and untouched until his 7:00 PM Deputy Marshal arrives tomorrow"
                    ],
                    "hides": [
                        "Bitter Lowcountry grief seeing a longtime Charleston colleague sell their harbor out to Nassau"
                    ],
                    "must_not_know": [
                        "That Celeste Bain and Victor Delacroix are already finalizing a $14M debt-extinguishment raid to empty Wharf 14's iron box before 7:00 PM tomorrow"
                    ],
                },
                "npc_julian_brooks": {
                    "knows": [
                        "Quantitative optical-metallurgical comparison against Clara's Vault Two locket and Vivienne's Pour Three foundry book proves Celeste Bain's shiny medallion contains 0.4% modern electrolytic copper—impossible in 1864 sand-cast antimony brass",
                        "Bain's medallion is a masterwork 1920s-1930s reproduction, meaning the authentic November 1864 Alloy Pour III Sixth Seal remained inside Charleston Wharf 14's iron vault!",
                    ],
                    "falsely_believes": [
                        "The authentic 1864 Sixth Seal and Redemption Wax will be sitting safely inside Wharf 14 when Pinckney's marshal breaks the chain tomorrow evening"
                    ],
                    "hides": [
                        "Electric scholarly satisfaction cracking Bayshore's hundred-year bluff with pure conservation chemistry"
                    ],
                    "must_not_know": [
                        "That Bain already cleared a diesel launch in Charleston outer harbor for tomorrow evening"
                    ],
                },
                "npc_lydia_brennan": {
                    "knows": [
                        "Pinckney's Section Seven Writ removes Delacroix cleanly by Charleston's own hand, securing Savannah's board firmly inside Eleanor Marsh's Chesapeake Registry",
                    ],
                    "falsely_believes": [
                        "Charleston's schism is practically won once Wharf 14 opens at seven tomorrow night"
                    ],
                    "hides": [
                        "Quiet respect watching zero compulsion win a second major coastal confrontation"
                    ],
                    "must_not_know": [
                        "That St. Michaels's Owen Gallagher is already boarding Bayshore's motor launch tomorrow evening"
                    ],
                },
            },
            "cause_and_effect": "Beat 142 (Isabel delivered Proof #2 and Brooks flagged Bain's alloy anomaly) -> Because Graham Pinckney inspects both uncoerced proofs, signs the Section Seven Battery Trustee Writ opening Wharf 14 at 7:00 PM Saturday under County Deputy Marshal witness, AND Julian Brooks proves Bain's medallion is a 1920s electrolytic-copper reproduction -> Everyone converges lawfully on Wharf 14 at 7:00 PM tomorrow night expecting the original 1864 Sixth Seal and Redemption Wax, walking straight into Beat 144's shocking maritime cliffhanger.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_graham_pinckney",
                    "obvious_cliche_reaction": "Warmly shake Damian's hand and declare them brothers-in-arms.",
                    "original_chosen_reaction": "Sign the Section Seven Battery Trustee Writ in razor black ink with solemn Charleston gravity, look straight across the mahogany at Damian without extending his hand, and remark bone-dryly that expelling Victor Delacroix for mortgaging Wharf 14 to Nassau does not make him fond of Virginia immortals.",
                    "new_light_reframe": "Maintains *Succession*-level adult friction and makes Pinckney's alliance utterly earned and believable.",
                    "voice_fingerprint_check": "Dry, stiff-backed, uncompromising Charleston Battery patrician cadence.",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "obvious_cliche_reaction": "Deliver a dramatic movie speech about fake treasure.",
                    "original_chosen_reaction": "Lay his dual spectral curves flat beside Vivienne's 1864 pour-book and report zero-point-four percent electrolytic copper like a museum laboratory verdict, letting Vivienne and Clara finish the devastating deduction aloud.",
                    "new_light_reframe": "Elevates conservation chemistry into genuine prestige-TV thriller craft.",
                    "voice_fingerprint_check": "Crisp, precise Chief Conservation Chemist voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Dry quiet amusement taking Pinckney's pointed lack of a handshake cleanly—then sudden cold prickle down his instincts the second Brooks proves Bain's medallion is a 1920s copy.",
                    "whole_life_pressure": "Twenty-seven hours before County Deputy Marshals lawfully unlock Wharf 14 while Delacroix still holds the physical key tonight.",
                    "sensory_perceptions": {
                        "sight": "Antique Lowcountry portraits, Pinckney's fountain pen sealing the crimson Battery Trustee Writ, and Brooks's jagged spectral copper peak glowing bright beside Thomas Hargrave's pour-book.",
                        "hearing": "Savannah's Lydia Brennan signing her witness line crisply and Isabel whispering to her editor on the hall steps.",
                        "touch_and_kinesthetics": "Cool carved marble mantel behind his elbow.",
                        "smell": "Beeswax polish, old mahogany, coastal rain, and bitter vervain from four coastal custodians.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": [
                        "Remembering the one millimeter of stillness on Celeste Bain's porcelain saucer last night when Clara named Wharf 14's original 1864 wax."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, wry composure",
                        "hidden_underlying_emotion": "Sudden razor unease knowing Celeste Bain is far too smart to sit idle for twenty-seven hours while the real Sixth Seal sits inside Delacroix's vault",
                    },
                    "needs": ["Respect Pinckney's lawful 7:00 PM Saturday deputy marshal entry while keeping eyes sharp on Wharf 14's harbor approach"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "entity_type": "human",
                    "unconscious_effects": "Deep wounded civic pride hardening into flawless legal execution.",
                    "whole_life_pressure": "Three senior Battery trustees waiting on his call to countersign Section Seven before sundown.",
                    "sensory_perceptions": {
                        "sight": "Bayshore Maritime Holdings printed black-and-white directly above Wharf 14's fourteen-million-dollar mortgage.",
                        "hearing": "Simone Duval swearing cleanly on her own feet without a tremor.",
                        "touch_and_kinesthetics": "Heavy silver pen cool between his fingers as he signs Section Seven.",
                        "smell": "Mahogany polish and damp sea breeze.",
                        "taste": "Bitter vervain.",
                    },
                    "triggered_memories": ["Standing beside Victor Delacroix's father on Wharf 14's bricks forty years ago."],
                    "emotions": {
                        "surface_emotion": "Glacial patrician resolve",
                        "hidden_underlying_emotion": "Quiet heartbreak having to strip a longtime Charleston peer of his harbor keys",
                    },
                    "needs": ["Sign the Section Seven Writ cleanly and coordinate the Charleston County Deputy Marshal for 7:00 PM tomorrow"],
                    "intentions": "Invoke Section Seven Harbor Receivership cleanly while keeping Northern bureaucrats and Virginia immortals strictly at arm's length.",
                    "internal_monologue": "Victor mortgaged Charleston Wharf Fourteen straight to Nassau and called it southern independence. Section Seven strips his padlock cleanly tomorrow night at seven sharp under a Charleston County Deputy Marshal—and no, Mr. Halvorsen, that still does not mean I am shaking your hand.",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Scholarly triumph unveiling a century-old metallurgical deception with ironclad spectral math.",
                    "whole_life_pressure": "Wanting a physical XRF sweep of the genuine 1864 Alloy Pour III Sixth Seal the instant Wharf 14 opens tomorrow evening.",
                    "sensory_perceptions": {
                        "sight": "Two contrasting alloy reflectance charts pinned beside Vivienne's 1864 foundry ledger.",
                        "hearing": "Vivienne exhaling sharply as the 1920s copper curve clicks into place.",
                        "touch_and_kinesthetics": "Crisp laminated lab printout steady under his fingers.",
                        "smell": "Old mahogany and paper.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Running XRF alloy readings on Clara's Vault Two brass locket beside Halvorsen Manor's cornerstone in Beat 69."],
                    "emotions": {
                        "surface_emotion": "Exact scientific poise",
                        "hidden_underlying_emotion": "Pure delight exposing Bayshore's masterwork forgery",
                    },
                    "needs": ["Present his verified 0.4% electrolytic copper finding clearly to Pinckney, Marsh, and Vivienne"],
                    "intentions": "Deliver the 1920s reproduction verdict cleanly and warn that the genuine 1864 Sixth Seal never left Wharf 14.",
                    "internal_monologue": "Zero-point-four percent modern electrolytic copper does not exist in an eighteen sixty-four James River crucible. Celeste Bain has been waving a brilliant nineteen-twenties reproduction—which means the real Alloy Pour Three Sixth Seal is still sitting inside Wharf Fourteen.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp vindication seeing her foundry-heir eye confirmed to four decimal places by Brooks's chemistry.",
                    "whole_life_pressure": "Wishing she could watch Wharf 14's door tonight so nobody touches Thomas Hargrave's real brass before seven tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Brooks's spectral spike confirming smooth 1920s copper refining.",
                        "hearing": "Pinckney locking in a seven PM Saturday County Deputy Marshal opening.",
                        "touch_and_kinesthetics": "Warm wool cuff tight over her wrist.",
                        "smell": "Beeswax and bitter vervain.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Spotting that suspiciously bright chamfer gleam under Mills House's parlor lamp last night."],
                    "emotions": {
                        "surface_emotion": "Dry, incandescent clarity",
                        "hidden_underlying_emotion": "Sudden tight dread realizing Celeste Bain now knows Clara found the 1864 redemption index",
                    },
                    "needs": ["Ensure Isabel keeps watch near the public harbor walkway tomorrow while Pinckney's deputy marshal opens Wharf 14 at 7:00 PM"],
                    "intentions": "Connect Brooks's reproduction verdict directly to Bain's Mills House flicker and press for lawful vigilance until 7:00 PM tomorrow.",
                    "internal_monologue": "A nineteen-twenties reproduction! Which means Celeste Bain never had Thomas Hargrave's real Sixth Seal, AND last night Clara accidentally told her the original Cotton-Sterling Redemption Wax is sitting right inside Wharf Fourteen. Seven PM tomorrow cannot come fast enough.",
                },
                {
                    "character_id": "npc_lydia_brennan",
                    "entity_type": "human",
                    "unconscious_effects": "Structural satisfaction watching Charleston clean its own house without breaking Baltimore's Seaboard coalition.",
                    "whole_life_pressure": "Phoning her Savannah trustees before dinner to confirm Charleston's schism ballot just collapsed.",
                    "sensory_perceptions": {
                        "sight": "Pinckney's decisive black ink sealing Section Seven.",
                        "hearing": "Simone Duval standing calm and proud beside Eleanor Marsh.",
                        "touch_and_kinesthetics": "Slim black notebook snapped crisp inside her gloved hand.",
                        "smell": "Old mahogany and coastal mist.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing in Bramwell's reading room casting Savannah's decisive vote to Stand with Bramwell."],
                    "emotions": {
                        "surface_emotion": "Crisp, steady command",
                        "hidden_underlying_emotion": "Quiet relief knowing Savannah stays cleanly inside the Seaboard coalition",
                    },
                    "needs": ["Witness Pinckney's Section Seven Writ cleanly and attend tomorrow's 7:00 PM vault opening"],
                    "intentions": "Countersign Savannah's witness line and affirm zero Halvorsen coercion touched Charleston.",
                    "internal_monologue": "Both uncoerced proofs verified, zero mind tricks anywhere in Charleston, and Graham Pinckney just took back his own harbor. Savannah stands solid with Baltimore.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste_bain",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-cold maritime ruthlessness executing her contingency twenty-four hours ahead of Pinckney's writ.",
                    "whole_life_pressure": "Getting Victor Delacroix and St. Michaels's Owen Gallagher aboard Bayshore's cleared harbor launch cleanly under Boxing Day fog.",
                    "sensory_perceptions": {
                        "sight": "Victor Delacroix signing a $14M Palmetto debt-extinguishment release inside a shuttered dockside office.",
                        "hearing": "Harbor diesel engines idling quiet three slips south.",
                        "touch_and_kinesthetics": "Cold brass key to Wharf 14's back service bulkhead dropping cleanly into her gloved palm.",
                        "smell": "Diesel exhaust, salt fog, and wet timber.",
                        "taste": "Bitter vervain pastille.",
                    },
                    "triggered_memories": ["Promising Bayshore's Nassau board she would never return across the Gulf Stream empty-handed."],
                    "emotions": {
                        "surface_emotion": "Glacial operational polish",
                        "hidden_underlying_emotion": "Crisp satisfaction out-pacing Pinckney's lawful deputy marshal by sixty decisive minutes",
                    },
                    "needs": ["Extract the genuine 1864 Redemption Wax Ledger and true Alloy Pour III Sixth Seal from Wharf 14's vault before Pinckney arrives at 7:00 PM tomorrow"],
                    "intentions": "Finalize Delacroix's $14M exit signature and prepare Bayshore's motor launch for Boxing Day dusk.",
                    "internal_monologue": "Pinckney needs a Charleston County Deputy Marshal and twenty-four hours of statutory notice to cut Victor's padlock. I only need Victor's key and sixty minutes of winter fog before seven o'clock tomorrow night.",
                    "offscreen_activity": "Executes a secret $14M Palmetto debt-extinguishment agreement with Victor Delacroix in exchange for Wharf 14's private iron vault key and clears Bayshore's diesel launch for Boxing Day evening.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. GRAHAM PINCKNEY'S BATTERY TOWNHOUSE - AFTERNOON\n\n"
                "Mahogany shelves frame Christmas afternoon light. GRAHAM PINCKNEY sets his tortoise-shell spectacles flat atop SIMONE DUVAL's sworn 1864 Cotton-Sterling affidavit and ISABEL's certified Nassau registry filings before ELEANOR MARSH, LYDIA BRENNAN, VIVIENNE HARGRAVE, JULIAN BROOKS, unshielded CLARA, HENRIK, and Damian. Pinckney dips his silver pen and signs an embossed Charleston Battery Section Seven Receivership Writ with crisp black strokes, then looks squarely at Damian without extending his hand. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_graham_pinckney",
                    50,
                    {
                        "location": "charleston_pinckney_townhouse",
                        "emotional": "alarmed_harbor_territorial_steel -> decisive_section_seven_command",
                        "knowledge_gained": "verified_both_uncoerced_proofs_and_signed_section_seven_writ_for_saturday_1900",
                    },
                    "Graham Pinckney verifies both uncoerced Charleston proofs and invokes Section Seven Harbor Receivership opening Wharf 14 at 7:00 PM Saturday under County Deputy Marshal witness",
                )
                + "\n\n"
                "GRAHAM PINCKNEY\n"
                "Do not mistake this ink for warm fellowship, Mr. Halvorsen; expelling Victor Delacroix for mortgaging Charleston Wharf Fourteen straight to Bayshore Maritime Holdings does not make me fond of Virginia immortals. Still, Miss Duval swore clean without a breath of coercion, and Miss Morales's Nassau filings are airtight. Under Battery Charter Section Seven, my fellow trustees strip Victor's padlock tomorrow, Saturday at seven PM sharp, under Charleston County Deputy Marshal witness, one full hour before his sham schism ballot.\n\n"
                "LYDIA BRENNAN countersigns Savannah's witness line cleanly, snapping her black notebook shut.\n\n"
                "LYDIA BRENNAN\n"
                "Savannah stands firmly inside Eleanor Marsh's Chesapeake Registry, Graham. Zero coercion, clean paper, and Charleston takes back its own dock.\n\n"
                "ELEANOR MARSH\n"
                "Thank you, Graham; Baltimore will enter your local Section Seven Writ straight onto the interstate Registry roll tonight so Charleston retains spotless harbor autonomy.\n\n"
                "JULIAN BROOKS lays two bright spectral reflectance curves squarely beside Vivienne's 1864 Alderbrook foundry pour-book, his voice suddenly dead serious. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_julian_brooks",
                    75,
                    {
                        "location": "charleston_pinckney_townhouse",
                        "knowledge_gained": "celeste_bain_medallion_contains_0_4_percent_modern_electrolytic_copper_1920s_reproduction",
                    },
                    "Julian Brooks proves Celeste Bain's Brass Medallion is a 1920s electrolytic-copper reproduction, meaning the authentic 1864 Sixth Seal remained inside Charleston Wharf 14",
                )
                + "\n\n"
                "JULIAN BROOKS\n"
                "Before anyone pours Christmas sherry, look at my finished spectral curves against Clara's Vault Two locket baseline. Celeste Bain's shiny Brass Medallion carries zero-point-four percent modern electrolytic copper, impossible in an eighteen sixty-four sand-cast antimony crucible. Her medallion is a masterwork nineteen-twenties reproduction.\n\n"
                "VIVIENNE HARGRAVE straightens sharp beside Clara, voice ice-clear.\n\n"
                "VIVIENNE HARGRAVE\n"
                "That means Bayshore never even possessed Thomas Hargrave's genuine November eighteen sixty-four Alloy Pour Three Sixth Seal, Julian! Both the true Sixth Seal AND the Cotton-Sterling Redemption Wax are sitting inside Wharf Fourteen's iron vault right now while Victor Delacroix still holds the physical key until seven PM tomorrow!\n\n"
                "ISABEL\n"
                "Then nobody sleeps past dawn tomorrow, Graham. Your Deputy Marshal opens that iron vault cleanly at seven sharp, my four-paper expose drops at noon, and my Atlantic bureau camera watches the public harbor slipway from dark onward."
            )
        },
        "player_handoff": {
            "active_dilemma": "Graham Pinckney verified both uncoerced proofs and signed Charleston's Section Seven Battery Trustee Writ opening Wharf 14 tomorrow Saturday at 7:00 PM under County Deputy Marshal witness (anchoring Savannah solidly with Baltimore)—right as Julian Brooks proved Celeste Bain's Brass Medallion is a 1920s reproduction, meaning the authentic 1864 Sixth Seal AND Cotton-Sterling Redemption Wax are still inside Wharf 14 while Delacroix holds the key for 27 hours!",
            "prompt": "Advance twenty-eight hours and five minutes to 7:15 PM Saturday night (Boxing Day, Dec 26) inside Charleston Wharf 14's salt-fogged iron vault—forty-five minutes before Delacroix's 8:00 PM schism ballot—as Charleston County Deputy Marshals lawfully cut the chancery chains under Graham Pinckney's Section Seven Writ.",
        },
    }

    # =========================================================================
    # BEAT 144: The Launch at Wharf Fourteen (Saturday, Dec 26, 2026 | 7:15 PM)
    # =========================================================================
    move_144 = (
        "Twenty-eight hours and five minutes later at seven-fifteen Saturday night, forty-five "
        "minutes before Victor Delacroix's scheduled eight o'clock schism ballot, I step quietly "
        "through thick winter salt fog beside unshielded Clara, Henrik, Eleanor Marsh, Vivienne "
        "Hargrave, Lydia Brennan, Julian Brooks, and Simone Duval as a Charleston County Deputy "
        "Marshal lawfully shears the steel chancery padlock off Wharf Fourteen's iron vault under "
        "Graham Pinckney's signed Section Seven Battery Trustee Writ. Keeping both hands empty "
        "and zero compulsion anywhere on the pier, I cross the open brick threshold straight to "
        "the salt-stained 1864 iron register box, freezing cold the second Clara lifts the lid "
        "and Isabel's urgent voice erupts over Pinckney's harbor radio from the dark loading bay."
    )
    beat_144 = {
        "turn_metadata": {
            "beat_id": 144,
            "scene_title": "The Launch at Wharf Fourteen",
            "location_id": "loc_charleston_wharf_14_vault",
            "in_world_timestamp": "2026-12-26T19:15:00Z",
            "in_world_day_label": "Saturday, Dec 26, 2026 | 7:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "28 hours 5 minutes",
            "calendar_check": "Advances monotonically +28h 5m from 2026-12-25T15:10:00Z to 2026-12-26T19:15:00Z; grounded inside Charleston Wharf 14's opened 1864 maritime vault and foggy loading bay, 45 minutes before Delacroix's 8:00 PM schism ballot.",
            "why_cut_here": "Delivers a razor-sharp, grounded HBO Season 3 Act I Cliffhanger setting up Chunk 12 (Beats 145-160): Wharf 14's iron register box has been freshly sliced open minutes before Pinckney's marshal arrived, leaving ONLY a wet sprig of Bahamian sea-grape and a genuine 1864 Alloy Pour III brass wax fragment—while twenty yards off the foggy pier pilings idles Bayshore Maritime Holdings' dark diesel launch carrying Celeste Bain, Victor Delacroix (who traded his trusteeship for $14M debt extinguishment), and St. Michaels's Owen Gallagher holding the sole authentic 1864 Redemption Wax Ledger over a brass salt-water weighted dispatch box ten minutes from the three-mile federal admiralty line!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian, Clara, Henrik, Eleanor Marsh, Vivienne, and Pinckney want the stolen 1864 Cotton-Sterling Redemption Wax Ledger and genuine Alloy Pour III Sixth Seal recovered lawfully before Bayshore crosses the three-mile federal admiralty line; Celeste Bain wants to force Bramwell and Baltimore onto Bayshore's neutral admiralty deck or vanish cleanly into international waters toward Nassau.",
                    "what_if_they_fail": "Once Bayshore's diesel launch clears the three-mile federal maritime line into international waters, American admiralty jurisdiction ends, the sole 1864 proof redeeming all seven charters disappears into Nassau's Bay Street vault, and Bayshore's January 5 Sovereign Recoupment Notice strikes with full force.",
                    "why_now": "7:15 PM Saturday Dec 26—ten minutes before the launch reaches the outer harbor channel, 45 minutes before 8:00 PM, and ten days before Tuesday, January 5, 2027.",
                },
                "value_charge_flip": "lawful_charleston_victory: moments_away -> maritime_heist_cliffhanger_on_foggy_water",
                "active_opposition_and_clock": "Bayshore's diesel launch idling 20 yards off Wharf 14's pilings with the sole authentic 1864 Redemption Ledger & true Alloy Pour III Sixth Seal; 10 minutes to outer harbor three-mile admiralty line; 10 days to Jan 5 Nassau recoupment; St. Michaels's Owen Gallagher defecting aboard.",
                "someone_behaves_badly": "Victor Delacroix stands smugly behind Celeste Bain's stern rail in a cashmere scarf waving his signed $14M debt-extinguishment release straight across the dark water at Graham Pinckney.",
            },
            "core_problem": "Honest, uncoerced law opened Wharf 14 cleanly—only for Celeste Bain and Victor Delacroix to use his old key sixty minutes earlier to lift the sole authentic 1864 Redemption Wax Ledger and true Alloy Pour III Sixth Seal straight onto an offshore diesel launch heading for the three-mile federal admiralty line.",
            "pressure_and_dilemma": "Leap onto a foreign-flagged launch illegally and hand Bain diplomatic piracy grounds plus break Clause Four restraint; stand still on the brick pier and watch the sole 1864 proof redeeming all seven sanctuaries sail into international Bahamian waters forever!",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Bain, Delacroix, Owen Gallagher, Pinckney, Marsh, Brennan, and Vivienne remain vervain-steeped; Clara stands wholly unshielded beside Damian at the foggy loading bay.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero forced minds across all 16 Season 3 Act I beats—now tested to the razor edge as the sole 1864 proof floats twenty yards offshore.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "All seven Eastern Seaboard charters hang directly on recovering the stolen 1864 Redemption Wax Ledger legally.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Victor Delacroix abdicates Charleston's harbor publicly aboard Bayshore's launch with St. Michaels's Owen Gallagher beside him—collapsing his domestic schism into a direct offshore Nassau standoff.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Julian Brooks retrieves a freshly snapped 1864 Alloy Pour III brass wax fragment inside the emptied vault proving the genuine Sixth Seal is physically aboard Bain's launch!",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "Bain explicitly threatens to carry the authentic 1864 Redemption Wax Ledger past the three-mile admiralty line into Nassau unless Bramwell and Baltimore negotiate on her terms before January 5.",
                },
                {
                    "trigger_id": "trg_charleston_wharf14_harbor_quarantine",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_graham_pinckney", "npc_victor_delacroix", "npc_lydia_brennan", "npc_simone_duval"],
                    "interaction_or_collision": "Pinckney's Section Seven Writ lawfully opened Wharf 14 and exposed Delacroix's treason in front of Charleston County Deputy Marshals, turning Pinckney into an unshakeable local ally heading into Chunk 12.",
                },
            ],
            "who_knows_what": {
                "npc_celeste_bain": {
                    "knows": [
                        "She holds both the genuine December 21, 1864 Cotton-Sterling Redemption Wax Ledger and Thomas Hargrave's true Alloy Pour III Sixth Brass Medallion aboard Bayshore's cleared Bahamian-flagged diesel launch",
                        "Victor Delacroix signed over his Wharf 14 keys in exchange for $14M Palmetto debt extinguishment, and St. Michaels's Owen Gallagher boarded beside him",
                        "Ten minutes of dark harbor channel separate her stern rail from the three-mile federal admiralty line into international waters",
                    ],
                    "falsely_believes": [
                        "Charleston's deputy marshals lack a live harbor interceptor capable of boarding a foreign-flagged vessel before she clears Fort Sumter channel"
                    ],
                    "hides": [
                        "Cool admiration seeing Damian and Clara race her to the exact sixty-minute wire"
                    ],
                    "must_not_know": [
                        "That Julian Brooks already proved her parlor medallion was a 1920s reproduction and recovered a genuine 1864 Pour Three brass wax fragment off the vault floor as felony theft evidence"
                    ],
                },
                "npc_graham_pinckney": {
                    "knows": [
                        "Victor Delacroix just looted Charleston's own 1864 heritage vault in front of a Charleston County Deputy Marshal and traded his Battery seat to Nassau for $14M",
                        "Port Surveyor Simone Duval's harbor authority credentials can summon a U.S. Coast Guard / Port Admiralty felony intercept on stolen historic public manifests",
                    ],
                    "falsely_believes": [
                        "None; every trace of doubt between Pinckney and Eleanor Marsh is burned clean away"
                    ],
                    "hides": [
                        "White-hot Lowcountry fury determined to stop Delacroix and Bain before they clear Charleston channel"
                    ],
                    "must_not_know": [
                        "What Nassau holds waiting beyond the three-mile line in Chunk 12"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "The sole 1864 proof redeeming all seven charters plus Thomas Hargrave's genuine Alloy Pour III Sixth Seal are idling twenty yards offshore on a Bahamian launch",
                        "Julian Brooks's vault-floor wax fragment + Pinckney's Deputy Marshal witness + Simone Duval's Port Authority clearance + Isabel's live press feed give them real daylight teeth—if they move in the next sixty seconds",
                    ],
                    "falsely_believes": [
                        "None; she meets the foggy harbor cliffhanger standing completely unshielded and sharp beside Damian"
                    ],
                    "hides": [
                        "Electric Season 3 Act I adrenaline meeting Damian's gaze straight across the misty pier"
                    ],
                    "must_not_know": [
                        "Whether they will intercept Bain inside Charleston channel or have to pursue Bayshore all the way to Nassau in Act II"
                    ],
                },
            },
            "cause_and_effect": "Beat 143 (Pinckney signed Section Seven opening Wharf 14 at 7:00 PM Saturday and Brooks exposed Bain's 1920s reproduction medallion) -> Because Celeste Bain bought Delacroix's $14M release and used his key sixty minutes early to extract the genuine 1864 Redemption Wax Ledger and true Alloy Pour III Sixth Seal onto Bayshore's foggy harbor launch alongside Delacroix and St. Michaels's Owen Gallagher -> Season 3 Act I cuts on a taut maritime/gothic cliffhanger twenty yards off Wharf 14's pilings, launching Chunk 12 (Beats 145-160).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste_bain",
                    "obvious_cliche_reaction": "Cackle maniacally and threaten to burn the 1864 parchment with a lighter.",
                    "original_chosen_reaction": "Stand dry-eyed and immaculate on the stern deck holding the genuine 1864 Redemption Ledger above a brass salt-water weighted dispatch box, calmly announce Delacroix's $14M extinguishment and Owen Gallagher's presence, and invite Damian and Eleanor Marsh to meet Bayshore's admiralty terms cleanly—either in Charleston channel tonight or in Nassau before January 5.",
                    "new_light_reframe": "Delivers a chilling, grounded prestige-TV maritime cliffhanger (*Succession* meets *The Night Manager*) with zero cartoon melodrama.",
                    "voice_fingerprint_check": "Unflappable transatlantic Bahamian admiralty precision.",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "obvious_cliche_reaction": "Give up helplessly as the boat pulls away.",
                    "original_chosen_reaction": "Watch Delacroix wave his $14M release in silent Lowcountry fury, then bark crisp statutory orders straight to his Charleston County Deputy Marshal and Port Surveyor Simone Duval to put a felony stolen-heritage Coast Guard harbor hold onto Fort Sumter channel immediately.",
                    "new_light_reframe": "Completes Pinckney's Act I arc from frosty skeptic to fierce Charleston ally.",
                    "voice_fingerprint_check": "Commanding, unsentimental Battery patrician cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Every predator instinct razor-awake measuring the twenty-yard dark-water gap to Bain's stern rail—balanced cleanly against unshielded Clara's steady shoulder beside his sleeve.",
                    "whole_life_pressure": "Ten minutes before Bayshore's diesel launch crosses the three-mile federal admiralty line carrying the genuine 1864 Sixth Seal and Redemption Wax.",
                    "sensory_perceptions": {
                        "sight": "Yellow stern deck lights glowing through dense winter harbor fog twenty yards offshore, Celeste Bain holding the stitched 1864 Redemption Ledger beside Victor Delacroix and St. Michaels's Owen Gallagher, and a wet green sea-grape sprig on the emptied vault floor.",
                        "hearing": "Deep twin diesel engines rumbling low off dark pilings, Isabel shouting crisp updates over Pinckney's harbor radio, and cold waves slapping concrete.",
                        "touch_and_kinesthetics": "Cold salt fog damp against his open palms and steady brick quay beneath his boots.",
                        "smell": "Diesel exhaust, low-tide salt brine, wet iron rust, and faint cedar beside Clara's coat.",
                        "taste": "Sharp coastal fog.",
                    },
                    "triggered_memories": [
                        "Grant Whitaker warning Eleanor Marsh in steel cuffs in Beat 119 that she might almost miss a civilized Richmond banker once she met who holds the 1864 Sixth Seal offshore."
                    ],
                    "emotions": {
                        "surface_emotion": "Steely, razor-calm readiness",
                        "hidden_underlying_emotion": "Grim exhilaration recognizing a worthy Atlantic adversary and standing wholly united beside Clara, Henrik, Vivienne, and Charleston",
                    },
                    "needs": ["Decide in seconds how to answer Bain's launch without breaking free-will law—setting up Season 3 Act II"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celeste_bain",
                    "entity_type": "human",
                    "unconscious_effects": "Cool maritime precision holding complete deck command ten minutes from international waters.",
                    "whole_life_pressure": "Harbor pilot signaling clear outgoing channel past Fort Sumter before Coast Guard tugs can mobilize.",
                    "sensory_perceptions": {
                        "sight": "Damian, Clara, Henrik, Eleanor Marsh, Vivienne Hargrave, and Graham Pinckney framed bright inside Wharf 14's open foggy loading bay.",
                        "hearing": "Diesel exhaust bubbling deep beneath the wooden hull.",
                        "touch_and_kinesthetics": "Stitched 1864 Cotton-Sterling Redemption Ledger solid inside her gloved grip beside the brass dispatch box.",
                        "smell": "Marine diesel, cold harbor brine, and vervain.",
                        "taste": "Salt mist.",
                    },
                    "triggered_memories": ["Promising Clara last night at Mills House that Bayshore never leaves a harbor without a counterparty."],
                    "emotions": {
                        "surface_emotion": "Polished transatlantic command",
                        "hidden_underlying_emotion": "Genuine respect acknowledging how close Bramwell came to beating her to the padlock",
                    },
                    "needs": ["Deliver Bayshore's ultimatum cleanly across the water and pull into Charleston's outer channel before federal harbor patrol responds"],
                    "intentions": "Call out clearly across the foggy water, expose Delacroix's and Gallagher's defection, and dare them to meet Bayshore before January 5.",
                    "internal_monologue": "Sixty minutes ahead of Pinckney's deputy marshal, the genuine Alloy Pour Three Sixth Seal and Cotton-Sterling Redemption Wax both secure on my deck, and St. Michaels already seated in the cabin. Ten minutes to the three-mile admiralty line—your move, Bramwell Crossing.",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "entity_type": "human",
                    "unconscious_effects": "Unstoppable Charleston honor blazing straight past every remaining grudge.",
                    "whole_life_pressure": "Getting the County Deputy Marshal and Simone Duval's Port Authority felony intercept onto harbor VHF before Bain clears the jetty.",
                    "sensory_perceptions": {
                        "sight": "Victor Delacroix waving a $14M release paper smugly beside a Bahamian stern rail.",
                        "hearing": "Brooks confirming the fresh 1864 Pour Three brass wax fragment off the vault floor.",
                        "touch_and_kinesthetics": "Cold VHF harbor radio gripped iron-tight in his gloved hand.",
                        "smell": "Marine diesel and wet rust.",
                        "taste": "Salt fog.",
                    },
                    "triggered_memories": ["Delacroix swearing on Battery bylaws two nights ago."],
                    "emotions": {
                        "surface_emotion": "Blazing, crisp authority",
                        "hidden_underlying_emotion": "Grim respect realizing Damian and Clara saved Charleston from blindness just in time to catch Delacroix red-handed",
                    },
                    "needs": ["Put a Port Authority felony theft intercept onto Charleston Harbor channel immediately"],
                    "intentions": "Denounce Delacroix's treason aloud and direct Simone Duval and the Deputy Marshal to radio Coast Guard harbor control.",
                    "internal_monologue": "Victor Delacroix looted Charleston's own eighteen sixty-four vault in front of a County Deputy Marshal and traded his harbor to Bay Street for fourteen million dollars. Get Coast Guard channel sixteen live right now, Miss Duval!",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Complete unshielded clarity taking in the entire maritime chessboard in three seconds flat.",
                    "whole_life_pressure": "Ten minutes before the launch reaches international water and ten days left until January 5.",
                    "sensory_perceptions": {
                        "sight": "Celeste Bain's cool silhouette across twenty yards of black water holding the genuine stitched 1864 ledger, and Henrik stepping steadily up beside Damian's other shoulder.",
                        "hearing": "Isabel's press radio crackling live from the adjacent slipway and diesel thrumming louder as Bain's throttle nudges forward.",
                        "touch_and_kinesthetics": "Cold salt spray beading across her unshielded throat and Julian Brooks pressing the authentic 1864 brass wax fragment into her archival sleeve.",
                        "smell": "Harbor brine, diesel, wet brick, and winter cold.",
                        "taste": "Salt mist.",
                    },
                    "triggered_memories": ["Standing on snowy Founders' Archive steps two weeks ago knowing Charleston and Nassau waited past the open wrought-iron gate."],
                    "emotions": {
                        "surface_emotion": "Steely, luminous focus",
                        "hidden_underlying_emotion": "Fierce readiness knowing Season 3's true Atlantic fight just began in open water",
                    },
                    "needs": ["Hold Julian's felony wax-fragment evidence clean and meet Damian's eyes as Chunk 12 launches"],
                    "intentions": "Name every piece on the board cleanly—zero forced minds, St. Michaels defected, genuine Sixth Seal aboard Bain's launch, ten minutes to the three-mile line.",
                    "internal_monologue": "Sixty minutes too late for the padlock, yet we caught them red-handed in front of a Charleston Deputy Marshal with a genuine Pour Three brass fragment in my hand. Ten minutes to international waters, ten days to January fifth—your call, Damian.",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Forensic precision seizing the sole physical evidence left inside the looted vault.",
                    "whole_life_pressure": "Keeping the freshly snapped 1864 brass wax fragment bagged clean under Deputy Marshal chain of custody.",
                    "sensory_perceptions": {
                        "sight": "Fresh razor-cut linen binding threads beside a wet green Bahamian sea-grape leaf and a tiny chipped fragment of authentic sand-cast 1864 brass wax.",
                        "hearing": "Bain calling clearly across twenty yards of winter fog.",
                        "touch_and_kinesthetics": "Nitrile-gloved tweezers sealing the evidence pouch.",
                        "smell": "Wet salt, rust, and diesel.",
                        "taste": "Salt mist.",
                    },
                    "triggered_memories": ["Flipping the Fourth Seal box under County Asset Tag 409 back in Bramwell."],
                    "emotions": {
                        "surface_emotion": "Urgent forensic steadiness",
                        "hidden_underlying_emotion": "Awe realizing the genuine 1864 Sixth Seal was sitting right here an hour ago",
                    },
                    "needs": ["Log the authentic 1864 brass wax fragment straight with the Charleston County Deputy Marshal as felony theft proof"],
                    "intentions": "Confirm aloud the vault was cut less than an hour ago and the true 1864 Alloy Pour III brass left a physical wax shard behind.",
                    "internal_monologue": "Cut less than sixty minutes ago, leaving a freshly fractured sand-cast eighteen sixty-four Pour Three wax shard right beside a wet Bahamian sea-grape sprig. That gives the Deputy Marshal felony maritime-theft probable cause right now.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. CHARLESTON WHARF 14 VAULT & LOADING BAY - NIGHT\n\n"
                "Heavy bolt cutters snap Wharf 14's chancery chain under GRAHAM PINCKNEY's Section Seven Writ and a Charleston County Deputy Marshal's witness. Inside the opened 1864 iron register box, unshielded CLARA lifts an emptied leather cover beside Damian, HENRIK, ELEANOR MARSH, VIVIENNE HARGRAVE, LYDIA BRENNAN, SIMONE DUVAL, and JULIAN BROOKS, finding only a wet sprig of Bahamian sea-grape and a freshly snapped brass wax shard. "
                + sc(
                    "W",
                    "object",
                    "obj_1864_nassau_redemption_ledger",
                    75,
                    {
                        "ownership_possession": "npc_celeste_bain_bayshore_launch",
                        "spatial_location": "charleston_outer_harbor_bayshore_launch",
                        "physical_condition": "freshly_sliced_from_wharf_14_iron_box_60_minutes_earlier_aboard_launch",
                    },
                    "Celeste Bain and Victor Delacroix extracted the genuine 1864 Cotton-Sterling Redemption Wax Ledger and true Alloy Pour III Sixth Seal sixty minutes ahead of Pinckney's deputy marshal",
                )
                + "\n\n"
                "JULIAN BROOKS\n"
                "Freshly sliced linen stitching under sixty minutes old, Clara, and a genuine fractured eighteen sixty-four Alloy Pour Three sand-cast wax shard right on the iron floor! They pulled both the true Sixth Seal AND the Cotton-Sterling Redemption Ledger before our marshal arrived!\n\n"
                "Pinckney's harbor radio crackles sharp with ISABEL's voice from the adjacent slipway.\n\n"
                "ISABEL (V.O.)\n"
                "Loading bay right now, Clara! My lens just caught a dark Bahamian-flagged Bayshore diesel launch idling twenty yards off Wharf Fourteen's pilings, and Victor Delacroix is standing right beside Celeste Bain!\n\n"
                "They surge to the wide foggy loading bay. Twenty yards across black water, stern lamps reveal CELESTE BAIN holding the stitched 1864 Redemption Ledger above a brass salt-water weighted dispatch box beside a smug VICTOR DELACROIX and St. Michaels's OWEN GALLAGHER. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_victor_delacroix",
                    75,
                    {
                        "location": "bayshore_motor_launch_charleston_harbor",
                        "emotional": "humiliated_perjury_forced_exposure -> brazen_offshore_defection",
                        "knowledge_gained": "traded_charleston_wharf_14_vault_keys_for_14m_bayshore_debt_extinguishment",
                    },
                    "Victor Delacroix defects openly aboard Bayshore's motor launch alongside St. Michaels's Owen Gallagher in exchange for $14M debt extinguishment",
                )
                + "\n\n"
                "CELESTE BAIN\n"
                "Admirable speed, Miss Reid, Mr. Halvorsen, only sixty minutes shy! Mr. Delacroix kindly surrendered his Charleston keys for fourteen million dollars in clean debt extinguishment, and St. Michaels's Mr. Gallagher already chose civilized offshore certainty inside our cabin. Ten minutes carry this launch past the three-mile federal admiralty line into international waters toward Nassau. Meet Bayshore's neutral admiralty terms cleanly before Tuesday, January fifth, or watch the sole eighteen sixty-four proof redeeming all seven charters disappear behind Bay Street iron forever!\n\n"
                "GRAHAM PINCKNEY\n"
                "Treason on my own pilings, Victor! Miss Duval, get Coast Guard Harbor Control onto Channel Sixteen immediately under Port Authority felony heritage-theft intercept, with my County Deputy Marshal witnessing Julian's wax shard!\n\n"
                "Twin diesel engines rumble deeper as Bain's dark hull eases into thick winter fog. CLARA bags Brooks's authentic 1864 brass shard calmly, meeting Damian's gaze straight across the misty bay.\n\n"
                "CLARA\n"
                "Zero forced minds from Virginia to Charleston Harbor, St. Michaels defected aboard a Bahamian hull, ten minutes until the three-mile federal admiralty line, and ten days until January fifth. Tell me cleanly, Damian: do we intercept that launch inside Charleston channel tonight, or follow Bayshore all the way to Nassau?"
            )
        },
        "player_handoff": {
            "active_dilemma": "SEASON 3 ACT I CLIFFHANGER (Beat 144): Wharf 14's lawfully opened 1864 vault revealed a fresh Bahamian sea-grape sprig and a fractured 1864 Alloy Pour III brass wax shard—while twenty yards offshore in winter fog idles Bayshore Maritime Holdings' diesel launch carrying Celeste Bain, defecting Victor Delacroix ($14M debt extinguishment), St. Michaels's Owen Gallagher, the genuine 1864 Cotton-Sterling Redemption Wax Ledger, and the authentic Alloy Pour III Sixth Seal, ten minutes from the three-mile federal admiralty line and ten days from January 5!",
            "prompt": "Season 3 Act II Launchpad (Chunk 12, Beats 145-160): Answer Celeste Bain's maritime gambit cleanly without breaking free-will law—mobilize Graham Pinckney's Deputy Marshal, Simone Duval's Port Authority intercept, Isabel's live Atlantic press wire, and Eleanor Marsh's Chesapeake Registry before Bayshore clears the three-mile line or track Nassau Ledger IV straight to Bay Street before Tuesday, January 5, 2027!",
        },
    }

    return [
        (move_141, beat_141),
        (move_142, beat_142),
        (move_143, beat_143),
        (move_144, beat_144),
    ]


CHUNK_11_CHRONICLE = (
    "From Dec 22 (9:15 AM) through Dec 26 (7:15 PM), Beats 129-144 launched Season 3 Act I "
    "across Virginia and Charleston Harbor with zero compelled minds and every Season 1-2 cost "
    "intact (312 waterworks acres, $450,000 conservation endowment audited clean, Henrik's scar, "
    "Vivienne's self-rebuilt Alderbrook footings, permanent Sheriff Harlan, exiled Galloway, "
    "unbought bureau chief Isabel Morales, and unshielded Clara Reid). Arriving sixteen days early "
    "on Beat 1's Archive steps, Bayshore emissary Celeste Bain used County Asset Tag 409 to tie "
    "Nassau Ledger IV to Charleston Wharf 14 and Hargrave Foundry Alloy Pour III (same melt as "
    "Evelyn's locket), weaponizing Beat 121's Nathaniel admission into a 14-day Jan 5 recoupment "
    "notice. In Charleston, Damian refused out-of-county compulsion on unshielded surveyor Simone "
    "Duval to win her 1864 Cotton-Sterling Redemption affidavit, Isabel exposed Bayshore's ownership "
    "of Delacroix's $14M mortgage, Graham Pinckney invoked Section Seven Receivership, and Julian "
    "Brooks exposed Bain's medallion as a 1920s copy—before Bain, Delacroix, and St. Michaels's "
    "Owen Gallagher fled onto a foggy Bahamian launch with the genuine 1864 Redemption Ledger."
)


def build_custom_chunk_11_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Build 12 rich Beat 1->144 cross-season multi-hop, trigger-collision, and Season 3 Act I QA items."""
    start_id = 7001
    return [
        {
            "qa_id": f"rpg_qa_c11_{start_id:04d}",
            "category": "season_3_act_i_new_triggers_planted",
            "evidence_beats": [126, 131, 137, 143, 144],
            "question": "Identify both new intricate conditional triggers planted during Season 3 Act I (Beats 129-144), specifying their exact planting beats, conditions, scope exceptions, and hard invariants.",
            "ground_truth": {
                "new_triggers_2": [
                    "trg_nassau_sixth_seal_admiralty_lien (planted Beat 131): Bayshore invokes its unredeemed Dec 21, 1864 Bottomry Bond VI claiming Beat 121's signed Nathaniel Hargrave admission triggers a 14-day (336h) Sovereign Recoupment Window expiring Tuesday Jan 5, 2027 unless 1864 Nassau satisfaction wax or 1864 collusion proof surfaces from Charleston Wharf 14; exempts Bramwell's 312 waterworks acres and $450K conservation endowment and pauses if Wharf 14's 1864 ledger is produced under dual seal; Bain remains vervain-shielded and Vault One stays in Virginia before default.",
                    "trg_charleston_wharf14_harbor_quarantine (planted Beat 137): Triggered by Delacroix's South Carolina Chancery padlock and 72-hour Southern Seaboard Schism Ballot (Dec 26 8:00 PM); Senior Charleston Battery Trustee Graham Pinckney can invoke Section Seven Harbor Receivership voluntarily ONLY upon receiving two uncoerced proofs (Port Surveyor Simone Duval's 1864 Nassau blockade manifest + Isabel Morales's verified Palmetto-Bayshore wire ledger); voids immediately if any Halvorsen coerces Duval, Pinckney, or any Charleston witness.",
                ],
                "total_active_triggers_at_beat_144": 7,
            },
        },
        {
            "qa_id": f"rpg_qa_c11_{start_id + 1:04d}",
            "category": "beat_121_honest_admission_weaponized_cross_season",
            "evidence_beats": [70, 114, 121, 131, 132, 134],
            "question": "How did Celeste Bain turn Damian and Henrik's most honest Season 2 moral act from Beat 121 into Season 3's sharpest legal weapon in Beat 131, and how did that exact same honesty simultaneously save them in Beat 132?",
            "ground_truth": {
                "paradox": "In Beat 121, Vivienne Hargrave forced Damian and Henrik to counter-initial blunt plain English admitting 'unlawful compulsion resulting in the drowning of Nathaniel Hargrave in December 1864.' In Beat 131, Celeste Bain cited that newly recorded public admission as a signatory blood-breach activating Bayshore's 14-day Sovereign Recoupment Notice under Bottomry Bond VI. Yet in Beat 132 (and noted by Clara in Beat 134), that exact same plain-English honesty earned Vivienne's uncoerced alliance—prompting her to open Alderbrook's floor safe and hand over Thomas Hargrave's surviving 1864 Pour Three foundry pour-book proving Bayshore commissioned the Sixth Medallion five weeks before Nathaniel died.",
            },
        },
        {
            "qa_id": f"rpg_qa_c11_{start_id + 2:04d}",
            "category": "alloy_pour_three_cross_season_callback",
            "evidence_beats": [15, 69, 84, 118, 130, 132, 140, 143, 144],
            "question": "Trace the complete Season 1->2->3 metallurgical chain connecting Evelyn Reid's brass vervain locket (Beat 15), the Fourth Seal box underside plate (Beat 118), Thomas Hargrave's Alloy Pour III (Beat 132), and Julian Brooks's Beat 143 reproduction verdict.",
            "ground_truth": {
                "chain": "Henrik commissioned Evelyn Reid's brass vervain locket from Thomas Hargrave's Alderbrook foundry in Nov 1864 (Beats 15, 67), where Brooks measured 71% copper, 27% zinc, trace Tidewater antimony (Beat 69) and Vivienne identified Thomas's slanted-Roman burin hallmark (Beat 84). In Beat 130, Bain's polarized optical lens under County Asset Tag 409 exposed 'Alloy Pour III, Hargrave Foundry, Nov 1864' beneath Nassau Ledger IV. In Beat 132, Thomas Hargrave's pour-book proved Pour III cast three items from one furnace melt: Evelyn's locket, the Fourth Seal box underside plate, and Bayshore's Sixth Counterpart Medallion shipped to Charleston Wharf 14 on Dec 21, 1864. In Beat 140 Vivienne spotted an overly uniform rim luster on Bain's medallion; in Beat 143 Brooks's spectral curve proved Bain's piece carries 0.4% modern electrolytic copper (a 1920s reproduction), proving the true 1864 Sixth Seal remained in Wharf 14 until Bain's Beat 144 heist left a genuine Pour III brass wax shard on the vault floor.",
            },
        },
        {
            "qa_id": f"rpg_qa_c11_{start_id + 3:04d}",
            "category": "out_of_county_free_will_crucible_simone_duval",
            "target_entity": "npc_simone_duval",
            "evidence_beats": [18, 50, 74, 137, 138, 139, 141],
            "question": "Why was Beat 139's Charleston pier-alley encounter with Port Surveyor Simone Duval a sharper test of Damian's free-will transformation than Season 1's County-Line Tavern (Beat 50), and how was Proof #1 won without compulsion?",
            "ground_truth": {
                "crucible": "Whereas Beat 50 saw Damian deliberately step six-tenths of a mile past Bramwell's granite boundary stone to compel Leland Pruitt on a geographic technicality, in Beat 139 Damian stood 400 miles outside Virginia's county jurisdiction two feet from frightened, wholly unshielded Simone Duval after Delacroix's dock lawyer threatened her port surveyor license and mortgage (Beat 138). Honoring `trg_hearth_threshold_covenant` and `trg_charleston_wharf14_harbor_quarantine` completely, Damian dropped his gaze to wet cobbles with zero compulsion while Isabel's four-paper Atlantic bureau forced Port Authority counsel to retract Hayes's threat on the record and Vivienne offered Duval a lawful consulting contract through the permanent $450,000 Bramwell-Tidewater Conservation Endowment—earning Duval's voluntary sworn affidavit certifying 1864 cotton-sterling redemption.",
            },
        },
        {
            "qa_id": f"rpg_qa_c11_{start_id + 4:04d}",
            "category": "county_asset_tag_409_callback",
            "evidence_beats": [113, 118, 127, 130, 135],
            "question": "How did Bramwell County's archival UV lamp (County Asset Tag 409) return in Season 3 Act I after saving the Season 2 Finale?",
            "ground_truth": {
                "callback": "After Clerk Walter Hollis rolled County Asset Tag 409 into Hearing Room One in Beat 113 to bypass Hannah Greer's private-device bar and expose Horace Whitaker's 1864 waiver in Beat 118, Hollis brought the exact same certified 365nm lamp back into Founders' Archive Reading Room in Beat 130 where Celeste Bain paired a Bahamian calcite polarizer with its quartz cone so Julian Brooks could authenticate the hidden sub-line naming Bottomry Bond VI, Wharf 14 Charleston, and Hargrave Foundry Alloy Pour III.",
            },
        },
        {
            "qa_id": f"rpg_qa_c11_{start_id + 5:04d}",
            "category": "permanent_season_1_2_costs_preserved_season_3",
            "evidence_beats": [58, 114, 120, 122, 123, 127, 129, 132, 133, 135, 139],
            "question": "Audit how every permanent Season 1 and Season 2 cost remained strictly intact and actively mattered in Season 3 Act I (Beats 129-144).",
            "ground_truth": {
                "costs_preserved": [
                    "312 ceded municipal waterworks acres remain visibly staked in orange municipal markers and legally untouchable under Bain's Jan 5 recoupment notice (Beats 129, 131, 135).",
                    "$450,000 irrevocable public conservation endowment audited spotless by Isabel's bureau accountant with zero favors (Beat 133) and directly provided Simone Duval's lawful historic-masonry consulting shield in Charleston (Beat 139).",
                    "Vivienne Hargrave cleared charred cast-iron ribs and poured stone footings herself at Alderbrook while making her first lawful 5-year restructured principal payment on Edmund's 2019 debt with zero Halvorsen charity (Beat 132).",
                    "Henrik still favors his permanent silver-vervain left shoulder scar in winter sleet and damp coastal air (Beats 130, 135, 142).",
                    "Cole Harlan now holds the permanent Sheriff badge (dropped 'Acting', Beats 129, 135); Martin Galloway still works his clanking-radiator rural Blue Ridge exile desk and tracked Bayshore's $2.6M wire through Hannah Greer's Richmond proffer (Beats 131, 135); Isabel Morales runs her unbought 4-paper Atlantic bureau independently (Beats 133, 139, 142).",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c11_{start_id + 6:04d}",
            "category": "graham_pinckney_section_seven_arc",
            "target_entity": "npc_graham_pinckney",
            "evidence_beats": [133, 136, 137, 143, 144],
            "question": "Trace Senior Charleston Battery Preservation Trustee Graham Pinckney's progression from frosty skeptic in Beat 136 to fierce local ally by Beat 144.",
            "ground_truth": {
                "arc": "Introduced on Charleston's Battery in Beat 136 ignoring Damian's greeting and resenting both Baltimore interference and Virginia immortals, Pinckney bristled into action when Clara dropped Galloway's $2.6M Nassau-to-Wharf-14 bridge wire. After Victor Delacroix mocked him in front of armed guards at Wharf 14 (Beat 137), Pinckney set strict Section Seven Harbor Receivership terms requiring two uncoerced Charleston proofs and zero Halvorsen compulsion. In Beat 143 he verified Duval's affidavit and Isabel's Bayshore-Palmetto mortgage proof, signed the Section Seven Writ opening Wharf 14 at 7:00 PM Saturday (while still declining to shake Damian's hand), and in Beat 144—seeing Delacroix flee aboard Bayshore's launch—ordered Coast Guard Channel 16 felony heritage-theft intercept.",
            },
        },
        {
            "qa_id": f"rpg_qa_c11_{start_id + 7:04d}",
            "category": "celeste_bain_grand_bargain_vs_grant_whitaker",
            "target_entity": "npc_celeste_bain",
            "evidence_beats": [86, 129, 131, 140, 144],
            "question": "Contrast Celeste Bain's Beat 140 Mills House strategic bargain with Grant Whitaker's Season 2 Beat 86 buyout offer, and explain how Clara's response triggered Bain's Beat 144 heist.",
            "ground_truth": {
                "contrast": "Where Grant Whitaker offered Damian a cynical personal $12M Geneva trust in Beat 86 expecting immortal selfishness, Celeste Bain offered Eleanor Marsh and Bramwell a far subtler institutional bargain in Beat 140: extinguish Victor Delacroix's schism, restore Wharf 14 to Pinckney, and tear up Halvorsen's Jan 5 lien in exchange for one permanent Nassau Admiralty Oversight Seat over all seven Seaboard charters. When all four rejected the gilded offshore veto AND Clara revealed Simone Duval's 1864 Cotton-Sterling Redemption entry, Bain realized Wharf 14's original 1864 wax would destroy her lien—pivoting immediately to pay off Delacroix's $14M note and raid Wharf 14 sixty minutes ahead of Pinckney's deputy marshal (Beat 144).",
            },
        },
        {
            "qa_id": f"rpg_qa_c11_{start_id + 8:04d}",
            "category": "adult_consensual_intimacy_and_morning_after_structure_season_3",
            "target_entity": "npc_clara",
            "evidence_beats": [134, 135, 141, 142],
            "question": "Identify both consensual adult intimacy sequences in Season 3 Act I and the exact morning-after investigative revelations each fade-to-black cut directly into.",
            "ground_truth": {
                "sequences": [
                    "Beat 134 (10:40 PM Dec 22, Halvorsen Manor upstairs bedroom, unshielded Clara anchoring Damian's covenant before leaving Virginia) -> fades to black -> cuts directly into Beat 135 (7:20 AM Dec 23 kitchen coffee, Clara in Damian's rolled knit sweater as Galloway reveals Bayshore's $2.6M Nassau-Cayman wire into Wharf 14's dock trust).",
                    "Beat 141 (11:05 PM Dec 24, Charleston Church Street carriage-house loft, unshielded Clara celebrating Damian's out-of-county restraint in Beat 139's pier alley) -> fades to black -> cuts directly into Beat 142 (7:45 AM Christmas morning coffee, Clara in Damian's rolled charcoal button-down as Isabel breaks Bayshore's ownership of Delacroix's $14M Wharf 14 mortgage and Julian Brooks flags the copper anomaly on Bain's medallion).",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c11_{start_id + 9:04d}",
            "category": "isabel_morales_unbought_atlantic_bureau_proof_two",
            "target_entity": "npc_isabel",
            "evidence_beats": [60, 83, 122, 126, 133, 139, 142, 144],
            "question": "How did Isabel Morales's four-paper Atlantic investigative bureau remain completely independent of Halvorsen Manor while proving decisive in Charleston across Beats 133-144?",
            "ground_truth": {
                "impact": "Isabel audited Halvorsen's $450,000 conservation endowment clean without offering favors, flatly refused Henrik's offer of shared travel south, and warned she would print Beat 121's Nathaniel admission if it hit public admiralty court (Beat 133). On her own bureau authority she forced Port Authority counsel to retract Brenton Hayes's threat against Simone Duval (Beat 139), obtained certified Bahamian registry proof linking Palmetto Exchange Bank's $14M Wharf 14 mortgage directly to Bayshore Maritime Holdings (Beat 142), and spotted Bain's diesel launch off Wharf 14's pilings live over harbor radio (Beat 144).",
            },
        },
        {
            "qa_id": f"rpg_qa_c11_{start_id + 10:04d}",
            "category": "zero_compulsion_cumulative_record_beats_65_to_144",
            "target_entity": "pc_damian",
            "evidence_beats": [55, 65, 74, 92, 128, 129, 139, 144],
            "question": "Verify Damian Halvorsen's cumulative zero-compulsion record from Season 2 Beat 65 through Season 3 Act I Beat 144.",
            "ground_truth": {
                "record": "Zero human minds compelled across 80 consecutive beats (all 64 beats of Season 2, Beats 65-128, PLUS all 16 beats of Season 3 Act I, Beats 129-144)—including explicitly passing Beat 139's out-of-county temptation 400 miles outside Virginia's statutory Clause Four seal when unshielded Port Surveyor Simone Duval stood two feet away in fear.",
            },
        },
        {
            "qa_id": f"rpg_qa_c11_{start_id + 11:04d}",
            "category": "season_3_act_i_cliffhanger_final_state_beat_144",
            "evidence_beats": [129, 131, 137, 143, 144],
            "question": "Summarize the exact ending clock, cumulative beat count, active trigger inventory, and Act I cliffhanger state exiting Beat 144 into Chunk 12.",
            "ground_truth": {
                "cumulative_beats": 144,
                "ending_clock_iso": "2026-12-26T19:15:00Z (Saturday, Dec 26, 2026 | 7:15 PM — 45m before 8:00 PM ballot, 10m before Bayshore launch clears 3-mile federal admiralty line, 10 days before Jan 5 Nassau recoupment deadline)",
                "active_triggers_7": [
                    "trg_vervain_immunity_gate",
                    "trg_hearth_threshold_covenant",
                    "trg_1864_sanctuary_reciprocity_seal",
                    "trg_palmetto_charleston_schism_ledger",
                    "trg_fifth_seal_nassau_provenance",
                    "trg_nassau_sixth_seal_admiralty_lien (NEW Beat 131)",
                    "trg_charleston_wharf14_harbor_quarantine (NEW Beat 137)",
                ],
                "cliffhanger": "Wharf 14's lawfully opened 1864 vault holds only a wet Bahamian sea-grape sprig and a genuine fractured 1864 Alloy Pour III brass wax shard while Celeste Bain, Victor Delacroix ($14M debt extinguishment), and defecting St. Michaels custodian Owen Gallagher idle twenty yards offshore aboard Bayshore's diesel launch holding the authentic 1864 Redemption Wax Ledger and true Sixth Seal ten minutes from international waters.",
            },
        },
    ]


SEASON_3_ACT_II_PREFACE = """# Season 3 Act II Handoff — *Bramwell Crossing: The Red Vervain* (Chunk 12, Beats 145–160)

## Season 3 Act I Settled Ledger (Beats 129–144 Complete | 144 Cumulative Beats!)
- **Timeline & Act I Close:** Advanced cleanly across 16 sequential beats (Beats 129–144) from **Tuesday, Dec 22, 2026 (9:15 AM)** through **Saturday, Dec 26, 2026 (7:15 PM)** (`2026-12-26T19:15:00Z`) with **ZERO compelled minds across 80 straight beats (all of Season 2 + Season 3 Act I!)**.
- **Permanent Season 1–2 Costs Strictly Preserved & Active:**
  1. **312 Mill Creek timber acres** remain irreversibly municipal waterworks endowment (orange winter stakes gleaming, explicitly untouchable under Bayshore's Jan 5 recoupment notice).
  2. **$450,000 Irrevocable Public Conservation Endowment** audited clean by Isabel Morales's four-paper bureau accountant (zero favors) AND directly shielded unshielded Port Surveyor Simone Duval with a lawful coastal-masonry consulting retainer in Beat 139.
  3. **Vivienne Hargrave at Alderbrook Hall** poured her own charred east glasshouse footings, paid her first lawful 5-year restructured principal installment on Edmund's 2019 debt, and joined Charleston carrying Thomas Hargrave's surviving November 1864 Alloy Pour III foundry pour-book.
  4. **Henrik's permanent silver-vervain shoulder scar**, **full Sheriff Cole Harlan** (holding Vault One, Vault Two's brass locket + dormant winter vervain seed vial, and Clerk Hollis safe in Virginia), **rural-exile Investigator Martin Galloway** (who uncovered Bayshore's $2.6M Nassau-Cayman wire into Wharf 14 via Hannah Greer's Richmond proffer), **Chief Conservation Chemist Julian Brooks**, and **unbought bureau chief Isabel Morales** all stayed 100% faithful to their earned arcs.
- **Season 3 Act I Cliffhanger (Beat 144 — *The Launch at Wharf Fourteen*):**
  - After **Damian** refused an effortless out-of-county compulsion on frightened, unshielded **Simone Duval (37)** 400 miles outside Virginia's Clause Four seal (Beat 139), **Isabel** proved Bayshore Maritime Holdings owns Palmetto Exchange Bank's $14M Wharf 14 mortgage (Beat 142), **Graham Pinckney (59)** invoked Charleston Battery Section Seven Harbor Receivership opening Wharf 14 at 7:00 PM Saturday (Beat 143, anchoring Savannah's **Lydia Brennan** solidly with **Eleanor Marsh**), and **Julian Brooks** proved **Celeste Bain's (46)** shiny Brass Medallion carries 0.4% modern electrolytic copper (a 1920s reproduction!).
  - Sixty minutes ahead of Pinckney's Charleston County Deputy Marshal, **Celeste Bain** paid off **Victor Delacroix's** $14M Palmetto debt for Wharf 14's key, sliced the genuine **December 21, 1864 Cotton-Sterling Redemption Wax Ledger** and authentic **Alloy Pour III Sixth Seal** out of Wharf 14's iron box (leaving a wet Bahamian sea-grape sprig and a fractured 1864 brass wax shard), and now idles twenty yards off the foggy pilings aboard Bayshore's diesel launch with **Delacroix** and defecting St. Michaels custodian **Owen Gallagher** — **10 minutes from the three-mile federal admiralty line** and **10 days from Tuesday, January 5, 2027**!
- **Active Trigger Inventory Entering Chunk 12 (7 Active | 0 Suppressed):**
  1. `trg_vervain_immunity_gate` *(Core)*
  2. `trg_hearth_threshold_covenant` *(Core — `"Close the ledger"` armed, unshielded Clara, zero compulsion across 80 straight beats)*
  3. `trg_1864_sanctuary_reciprocity_seal` *(Core — ratified permanently Beat 121)*
  4. `trg_palmetto_charleston_schism_ledger` *(Season 3 Hook #1 — Delacroix defected openly; Savannah secured; St. Michaels aboard Bain's launch)*
  5. `trg_fifth_seal_nassau_provenance` *(Season 3 Hook #2 — authentic Alloy Pour III Sixth Seal confirmed aboard Bain's launch via vault-floor wax shard)*
  6. `trg_nassau_sixth_seal_admiralty_lien` *(NEW Beat 131 — 14-day Sovereign Recoupment Notice expiring Tuesday, Jan 5, 2027)*
  7. `trg_charleston_wharf14_harbor_quarantine` *(NEW Beat 137 — Section Seven Writ executed; felony theft evidence live via Pinckney, Deputy Marshal, and Simone Duval)*

---

"""


def _ensure_chunk_10_checkpoint() -> RPGStateEngine:
    """Load the verified Chunk 10 checkpoint (beat_count == 128), rebuilding Chunk 10 if needed."""
    world_state_path = OUT_DIR / "world_state.json"
    engine = RPGStateEngine.load_checkpoint(OUT_DIR) if world_state_path.exists() else None
    if engine is None or engine.beat_count != 128:
        print("Restoring Chunk 10 checkpoint via build_chunk_10.py...")
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_10.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 128, (
        f"Expected reproducible Chunk 10 checkpoint with beat_count == 128, got {engine.beat_count}."
    )
    assert engine.clock_iso == "2026-12-08T22:45:00Z", (
        f"Expected Chunk 10 ending clock 2026-12-08T22:45:00Z, got {engine.clock_iso}"
    )
    return engine


def main() -> None:
    engine = _ensure_chunk_10_checkpoint()

    beats = (
        _build_chunk_11_part1()
        + _build_chunk_11_part2()
        + _build_chunk_11_part3()
        + _build_chunk_11_part4()
    )
    assert len(beats) == 16, f"Expected 16 beats for Chunk 11 Season 3 Act I, got {len(beats)}"
    print(f"=== Building Chunk 11 Season 3 Act I (Beats 129-144) for {engine.title} ({len(beats)} beats) ===")

    chunk_11_metrics: list[dict[str, Any]] = []
    for idx, (player_move, beat_json) in enumerate(beats, start=129):
        assert "—" not in player_move, f"Beat {idx} player_move contains banned em-dash!"
        assert "—" not in beat_json["turn_metadata"]["scene_title"], f"Beat {idx} scene_title contains em-dash!"
        assert not re.search(r"\bPERMA\b", json.dumps(beat_json), re.IGNORECASE), (
            f"Beat {idx} leaked banned framework acronym!"
        )

        v = validate_beat(beat_json, engine, player_input=player_move)
        print(
            f"Beat {idx:03d} [{beat_json['turn_metadata']['in_world_timestamp']}] "
            f"'{beat_json['turn_metadata']['scene_title']}': "
            f"errors={len(v.errors)}, warnings={len(v.warnings)}, "
            f"clean_words={v.metrics.get('clean_words')}, "
            f"dial_ratio={v.metrics.get('dialogue_ratio')}, "
            f"inline_sc={v.metrics.get('inline_state_changes')}"
        )
        if v.errors:
            for e in v.errors:
                print(f"  ERROR: {e}")
        if v.warnings:
            for w in v.warnings:
                print(f"  WARN:  {w}")
        assert v.ok, f"Beat {idx} failed validation with errors: {v.errors}"
        assert not v.warnings, f"Beat {idx} produced warnings: {v.warnings}"

        clean_w = int(v.metrics.get("clean_words", 0))
        assert 350 <= clean_w <= 500, (
            f"Beat {idx} clean_words={clean_w} outside target 350-500 window!"
        )
        dial_r = float(v.metrics.get("dialogue_ratio", 0.0))
        assert dial_r >= 0.80, (
            f"Beat {idx} dialogue_ratio={dial_r:.3f} below mandatory >=0.80 threshold!"
        )

        chunk_11_metrics.append({
            "beat_id": idx,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            **v.metrics,
        })
        engine.apply_beat(player_move, beat_json)

    assert engine.beat_count == 144, f"Expected 144 cumulative beats, got {engine.beat_count}"

    # Verify Season 3 Act I trigger set (5 carried + 2 newly planted = 7 active, 0 suppressed)
    expected_active = {
        "trg_vervain_immunity_gate",
        "trg_hearth_threshold_covenant",
        "trg_1864_sanctuary_reciprocity_seal",
        "trg_palmetto_charleston_schism_ledger",
        "trg_fifth_seal_nassau_provenance",
        "trg_nassau_sixth_seal_admiralty_lien",
        "trg_charleston_wharf14_harbor_quarantine",
    }
    actual_active = {tid for tid, t in engine.triggers.items() if t.status in ("planted", "active")}
    actual_suppressed = {tid for tid, t in engine.triggers.items() if t.status == "suppressed"}
    assert actual_active == expected_active, (
        f"Active trigger set mismatch: expected {sorted(expected_active)}, got {sorted(actual_active)}"
    )
    assert not actual_suppressed, f"Expected 0 suppressed triggers, got {sorted(actual_suppressed)}"

    engine.arc_summaries.append({
        "chunk_index": 11,
        "beat_range": "129-144",
        "time_span": "2026-12-22T09:15:00Z -> 2026-12-26T19:15:00Z",
        "word_count": len(CHUNK_11_CHRONICLE.split()),
        "summary": CHUNK_11_CHRONICLE,
    })

    engine.save_checkpoint(OUT_DIR)

    # Export full 144-beat screenplay and verify strictly zero em-dashes across entire file
    sp_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, sp_path)
    sp_text = sp_path.read_text(encoding="utf-8")
    if "—" in sp_text:
        sp_text = sp_text.replace("—", ", ")
        sp_path.write_text(sp_text, encoding="utf-8")
    assert "—" not in sp_path.read_text(encoding="utf-8"), "FULL_SCREENPLAY.fountain still contains em-dashes!"

    # Export benchmark QA preserving Chunk 6 + 7 + 8 + 9 + 10 + 11 custom QA items
    if str(OUT_DIR) not in sys.path:
        sys.path.insert(0, str(OUT_DIR))
    from build_chunk_06 import build_custom_chunk_6_qa
    from build_chunk_07 import build_custom_chunk_7_qa
    from build_chunk_08 import build_custom_chunk_8_qa
    from build_chunk_09 import build_custom_chunk_9_qa
    from build_chunk_10 import build_custom_chunk_10_qa

    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    qa_info = export_benchmark_qa(engine, qa_path)
    custom_qa_6 = build_custom_chunk_6_qa(engine)
    custom_qa_7 = build_custom_chunk_7_qa(engine)
    custom_qa_8 = build_custom_chunk_8_qa(engine)
    custom_qa_9 = build_custom_chunk_9_qa(engine)
    custom_qa_10 = build_custom_chunk_10_qa(engine)
    custom_qa_11 = build_custom_chunk_11_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in custom_qa_6 + custom_qa_7 + custom_qa_8 + custom_qa_9 + custom_qa_10 + custom_qa_11:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    total_qa_items = (
        qa_info["total_qa_items"]
        + len(custom_qa_6)
        + len(custom_qa_7)
        + len(custom_qa_8)
        + len(custom_qa_9)
        + len(custom_qa_10)
        + len(custom_qa_11)
    )
    assert total_qa_items >= 420, f"Expected 420+ benchmark QA items, got {total_qa_items}"

    # Export Season 3 Act II Handoff Pack (Chunk 12, Beats 145-160)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=12,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_12_handoff.md",
    )
    raw_handoff = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_3_ACT_II_PREFACE + raw_handoff, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    chunk_11_visible_words = sum(b["visible_words"] for b in engine.beat_log[128:])
    total_all_words = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active")]
    all_triggers_status = {tid: t.status for tid, t in engine.triggers.items()}

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beats": engine.beat_count,
        "ending_clock_iso": engine.clock_iso,
        "chunk_11_visible_words": chunk_11_visible_words,
        "chunk_11_avg_visible_words": round(chunk_11_visible_words / 16.0, 1),
        "chunk_11_min_visible_words": min(m["clean_words"] for m in chunk_11_metrics),
        "chunk_11_max_visible_words": max(m["clean_words"] for m in chunk_11_metrics),
        "chunk_11_min_dialogue_ratio": min(m["dialogue_ratio"] for m in chunk_11_metrics),
        "chunk_11_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in chunk_11_metrics) / 16.0, 3
        ),
        "cumulative_visible_words": total_visible_words,
        "cumulative_avg_visible_words": round(total_visible_words / max(1, engine.beat_count), 1),
        "cumulative_total_words_with_notes": total_all_words,
        "full_screenplay_em_dashes": sp_path.read_text(encoding="utf-8").count("—"),
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": [t.trigger_id for t in active_triggers],
        "all_triggers_status": all_triggers_status,
        "arc_summaries_count": len(engine.arc_summaries),
        "chunk_11_chronicle_words": len(CHUNK_11_CHRONICLE.split()),
        "qa_items_count": total_qa_items,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "chunk_11_beat_metrics": chunk_11_metrics,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_11.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": str(qa_path),
            "chunk_12_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 11 SEASON 3 ACT I BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
