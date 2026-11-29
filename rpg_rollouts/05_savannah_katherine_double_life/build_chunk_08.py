#!/usr/bin/env python3
"""Build, validate, fold, and export Chunk 8 - Season 2 Act II (Beats 81-96) of:
Magnolia Vault: The Velvet Alibi (05_savannah_katherine_double_life).

Season 2 Act II: The Six-Hour Deposition & Vienna's Winter Summons.
Resumes deterministically from the verified Chunk 7 Season 2 Act I checkpoint
(beat_count == 80) via RPGStateEngine.load_checkpoint(OUT_DIR) (auto-rebuilding via
build_chunk_07.py if beat_count != 80 for 100% reproducibility), advances 16 sequential
HBO-grade beats (Beats 81-96) with monotonic ISO timestamps, validates every beat with
0 errors and 0 warnings, saves cumulative world_state.json and beats.jsonl (96 beats),
and exports FULL_SCREENPLAY.fountain (zero em-dashes), benchmark_qa.jsonl (with rich
Season 1->2 distant-callback, trigger-collision, and Midpoint Reversal QA items), and
chunk_09_handoff.md (Season 2 Act III handoff brief for Beats 97-112).
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any

OUT_DIR = Path(__file__).resolve().parent
STORYTREE_ROOT = OUT_DIR.parents[1]

if str(STORYTREE_ROOT) not in sys.path:
    sys.path.insert(0, str(STORYTREE_ROOT))

from rpg_pipeline.rollout_runner import (
    export_benchmark_qa,
    export_human_screenplay,
    generate_subagent_handoff_pack,
)
from rpg_pipeline.state_engine import RPGStateEngine
from rpg_pipeline.validators import validate_beat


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
    """Emit a guaranteed-valid inline state_change JSON string for screenplay_beat.script."""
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


def _build_beats_81_to_84() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 81-84: The Bernese observer Matthias Keller, Lukas Steiner's Suite 402
    print spool in Marcel's cellar, Celeste's Geneva wire & Margot's Article Twelve discovery,
    and planting trg_keller_geneva_seal_ledger_parity strictly on foreign envoy Matthias Keller."""

    # =========================================================================
    # BEAT 81: River Street Exchange - The Observer From Bern
    # =========================================================================
    move_81 = (
        "Three minutes past eleven-fifteen inside Magistrate Beatrice Moreau's oak chambers, I hold "
        "Dr. Dietrich Hofmann's gaze without blinking while resting my scarred left palm flat beside "
        "the reunited 1790 Founder's Ledger. Turning calmly toward Geneva's silent silver-badged "
        "emergency observer, I demand his full name, official docket authority, and the exact hour "
        "Beatrice Moreau can convene my open-record sworn deposition under my true legal name, "
        "Katarina Petrova, so neither Vienna nor Geneva can shut Celeste out before five-fifteen."
    )

    beat_81_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - DAY (WEDNESDAY, 11:18 AM)\n\n"
        "The silver-badged Swiss jurist steps cleanly past Dietrich Hofmann, laying a crisp crimson-bordered "
        "Geneva High Council credential beside the joined 1790 seven-star parchment. "
        + sc(
            "M",
            "person_or_agent",
            "npc_matthias_keller",
            50,
            {
                "location": "river_street_exchange",
                "age": 48,
                "role": "geneva_high_council_deputy_registrar_emergency_observer",
                "emotional": "crisp_bernese_procedural_gravity",
                "knowledge_gained": "both_1790_halves_joined_exposing_celestes_concealed_c_de_montclair_witness_line",
            },
            "Geneva Deputy Registrar Matthias Keller stepped forward to serve Clause 14 emergency suspension notice",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_beatrice_moreau",
            25,
            {
                "emotional": "austere_diplomatic_vigilance -> razor_procedural_command",
                "knowledge_gained": "deputy_registrar_matthias_keller_holds_clause_14_suspension_authority_expiring_515pm",
            },
            "Beatrice Moreau logged Matthias Keller's Geneva credential and claimed formal courtroom scheduling",
        )
        + "\n\nKELLER\n"
        "Matthias Keller, Deputy Registrar of the Geneva High Council, Bern bar. Spare me rhetorical "
        "flourishes, Frau Petrova. Under Emergency Suspension Clause Fourteen, my seal executes "
        "provisional suspension against Envoy Celeste de Montclair at five-fifteen sharp unless you "
        "enter full sworn open-record testimony answering both the 1714 Hradcany indictment and this "
        "newly authenticated 1790 witness line.\n"
        "I am here neither as Vienna's ally nor as Savannah's enemy. Produce verified testimony on "
        "open transcript before five-fifteen, and Geneva's moderate bench keeps her chair alive. "
        "Default, conceal one alias, or stall past sunset, and I stamp suspension on the dot.\n\n"
        "HOFMANN\n"
        "And remind Frau Petrova of one polite detail, Herr Keller. Under Continental Reciprocity "
        "Article Nine, testifying openly under her true legal name places her October 1919 Haus "
        "Bruckner surety onto the exact same public record. Every word spoken to save Geneva hands "
        "Vienna fresh standing.\n\n"
        "HELENA\n"
        "Stop talking over my grandmother's parchment as if Savannah belongs to your hotel suite, "
        "Doctor Hofmann. Magistrate Moreau just certified me as Clarisse Bouchard's lawful Eighth "
        "Peer. You do not dictate when this court sits, and you do not intimidate my curator or my "
        "witnesses.\n\n"
        "BEATRICE\n"
        "Enough sparring across my blotter. Both halves of the 1790 Founder's Ledger go straight "
        "into my steel courtroom safe under dual Savannah-Geneva wax until four-thirty sharp. "
        "Herr Keller, this bench convenes Katarina Petrova's open sworn deposition at four-thirty "
        "on live Geneva transcript, leaving forty-five minutes before your five-fifteen deadline.\n\n"
        "MARGOT\n"
        "I am putting Chatham County's chain-of-custody ledger straight in my briefcase, Beatrice, "
        "and I will be back in this front row at four-twenty-five. Nobody tampers with a 1790 "
        "Savannah document on my watch.\n\n"
        "Beatrice locks the reunited 1790 parchment inside her iron wall safe as Raymond Cleary "
        "glances quietly down toward the cobbled bay courtyard. "
        + sc(
            "W",
            "object",
            "obj_1790_joined_founders_ledger",
            50,
            {
                "spatial_location": "river_street_exchange_steel_courtroom_safe",
                "physical_condition": "reunited_1790_halves_locked_under_dual_savannah_geneva_wax_until_430pm",
            },
            "Beatrice Moreau locked the joined 1790 Founder's Ledger in her steel safe until the 4:30 PM deposition",
        )
        + "\n\nRAYMOND\n"
        "Doctor Hofmann already sent his driver ahead, Miss Katarina. And Lukas Steiner is waiting "
        "for us down at Marcel's Bay Street cellar right now carrying whatever came off Suite Four "
        "Oh Two's hotel printer before breakfast."
    )

    beat_81 = {
        "turn_metadata": {
            "beat_id": 81,
            "scene_title": "The Observer From Bern",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-11-25T11:18:00Z",
            "in_world_day_label": "Wednesday, Nov 25, 2026 - 11:18 AM",
        },
        "author_simulation": {
            "time_step_duration": "3 minutes",
            "calendar_check": "Advances monotonically +3 minutes from Beat 80 (11:15 -> 11:18 UTC, Wednesday Nov 25, 2026); 5 hours 57 minutes remain until 5:15 PM Geneva suspension.",
            "why_cut_here": "Locks the 4:30 PM open-record deposition schedule under Bernese Deputy Registrar Matthias Keller while pivoting immediately toward Lukas Steiner's Suite 402 print spool at Marcel's cellar.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants a firm open deposition clock from Geneva's observer; Matthias Keller wants strict Bernese procedural compliance by 5:15 PM; Hofmann wants Katarina's testimony to expose her 1919 surety.",
                    "what_if_they_fail": "Celeste loses her permanent Geneva voting chair at 5:15 PM sharp and Vienna seizes Geneva's western desk.",
                    "why_now": "Only five hours and fifty-seven minutes stand between Beat 80's joined seam and Clause 14 suspension.",
                },
                "value_charge_flip": "courtroom_control: hofmann_ambush -> beatrice_430pm_docket_locked_with_twin_exposure_risk",
                "active_opposition_and_clock": "trg_celeste_geneva_ninety_day_reckoning (5h 57m to 5:15 PM), trg_vienna_directorate_audit_summons (16 days to Dec 11), trg_seven_house_discovery_paradox (22.83h / 48.0h).",
                "someone_behaves_badly": "Matthias Keller cuts off polite pleasantries with icy Bernese impatience, treating Savannah's entire coalition like litigants running out of time.",
            },
            "core_problem": "IS: Saving Celeste at 4:30 PM under Katarina's true legal name simultaneously hands Hofmann sworn public proof of Katarina's 1919 Haus Bruckner surety; SHOULD: Katarina needs counter-leverage from Lukas Steiner's Suite 402 files before walking back into Beatrice's chambers.",
            "pressure_and_dilemma": "Refusing open testimony kills Celeste's Geneva seat at 5:15 PM; testifying blind hands Vienna fresh ammunition for Director Gruber's Winter Conclave.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "335.97h / 720.0h elapsed (16 days to Dec 11). Helena stands authenticated as Eighth Peer yet summoned personally to Vienna.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "Emergency Clause 14 clock ticking live (5h 57m to 5:15 PM). Beatrice scheduled Katarina's sworn open deposition for 4:30 PM sharp.",
                },
                {
                    "trigger_id": "trg_seven_house_discovery_paradox",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_dietrich_hofmann", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "22.83h / 48.0h elapsed. Joined 1790 parchment locked under dual seal in Beatrice's safe until 4:30 PM.",
                },
            ],
            "who_knows_what": {
                "npc_matthias_keller": {
                    "knows": [
                        "Both 1790 halves mated seamlessly on Beatrice Moreau's blotter exposing 'C. de Montclair'",
                        "Katarina Petrova's open sworn deposition opens at 4:30 PM sharp with a hard 5:15 PM Clause 14 cutoff",
                    ],
                    "falsely_believes": ["Dietrich Hofmann handed him a complete, unredacted Vienna transmittal file at 9:45 AM"],
                    "hides": ["Fierce Bernese disdain for theatrical aristocrats on both Vienna and Geneva benches"],
                    "must_not_know": ["Hofmann stripped the dissident Haus Bruckner co-signer out of his 9:45 AM dossier"],
                },
                "npc_dietrich_hofmann": {
                    "knows": [
                        "Deposition opens at 4:30 PM leaving only forty-five minutes before 5:15 PM",
                        "Katarina testifying under her real name enters her 1919 Haus Bruckner surety onto continental record",
                    ],
                    "falsely_believes": ["His Suite 402 print spool was destroyed when he severed Lukas Steiner from the pouch"],
                    "hides": ["Quiet satisfaction noting Keller's tight forty-five-minute window favors his Clause 14 motion"],
                    "must_not_know": ["Lukas Steiner is already waiting at Marcel's Bay Street cellar with Suite 402 printouts"],
                },
                "npc_helena": {
                    "knows": [
                        "Beatrice locked both reunited 1790 halves safely until 4:30 PM",
                        "Lukas Steiner waits at Marcel's cellar with papers from Hofmann's hotel printer",
                    ],
                    "falsely_believes": ["Katarina and she will tackle Vienna's Dec 11 summons side by side once Celeste is saved"],
                    "hides": ["Sharp anger at Hofmann trying to turn Clarisse Bouchard's victory into a trap"],
                    "must_not_know": ["Katarina will soon be tempted to draft a solo Advocate substitution to keep her out of Vienna"],
                },
            },
            "cause_and_effect": "Beat 80's joined 1790 seam activates Geneva's 6-hour suspension clock -> Because Deputy Registrar Matthias Keller enforces Clause 14 while Beatrice sets a 4:30 PM open deposition -> Katarina's team moves immediately to Marcel's Bay Street cellar to inspect Lukas Steiner's Suite 402 print spool.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_matthias_keller",
                    "obvious_cliche_reaction": "Act like a corrupt Vienna puppet smirking beside Hofmann.",
                    "original_chosen_reaction": "Establish crisp, incorruptible Bernese jurist neutrality—refusing to flatter either Hofmann or Katarina while enforcing 5:15 PM strictly by statute.",
                    "new_light_reframe": "Makes winning Keller over a genuine legal and psychological chess match rather than beating a cardboard villain.",
                    "voice_fingerprint_check": "Dry, clipped, statute-bound Swiss appellate lawyer precision.",
                },
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Freeze in terror at the Vienna summons.",
                    "original_chosen_reaction": "Push straight back at Hofmann across Beatrice's desk claiming Clarisse Bouchard's Eighth-Peer chair without flinching.",
                    "new_light_reframe": "Establishes Helena's sovereign courage early in Act II before Katarina's protective instinct clashes with it.",
                    "voice_fingerprint_check": "Direct, unintimidated Georgia craftswoman pride.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Studying Matthias Keller's crisp Bernese neutrality wakes her sharpest tactical focus: an incorruptible legalist is far more useful than a bribed clerk.",
                    "whole_life_pressure": "Five hours and twelve minutes until 4:30 PM open testimony; five hours fifty-seven until Celeste falls.",
                    "sensory_perceptions": {
                        "sight": "Silver Geneva crest pinned straight on Keller's charcoal lapel beside Beatrice's heavy iron safe door.",
                        "hearing": "Heavy brass tumblers clicking shut over the reunited 1790 parchment.",
                        "touch_and_kinesthetics": "Cool oak blotter beneath her permanently silver-scarred left palm.",
                        "smell": "Sealing wax, damp wool coats, and river mist.",
                        "taste": "Dry midday air.",
                    },
                    "triggered_memories": ["Standing before Beatrice's gavel in Beat 39 burning her last escape passport so nobody could call her a fugitive again."],
                    "emotions": {
                        "surface_emotion": "ice_calm_command",
                        "hidden_underlying_emotion": "sharp_curiosity_about_what_hofmann_hid_from_matthias_keller",
                    },
                    "needs": ["Read Lukas Steiner's Suite 402 print spool at Marcel's cellar", "Find legal leverage to beat Clause 14 without compelling any Savannah citizen"],
                    "intentions": "Await player move advancing to Marcel's Bay Street cellar.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_matthias_keller",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Lifelong Swiss appellate aversion to dramatic aristocratic shortcuts makes him suspicious of both Katarina's polish and Hofmann's smoothness.",
                    "whole_life_pressure": "Overnight Zurich-to-Savannah flight left a dull ache behind his spectacles; his Geneva clerk desk expects live audio confirmation by 4:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Katarina's steady scarred palm resting openly beside the magistrate's blotter.",
                        "hearing": "Beatrice Moreau's firm Southern cadence setting clear chamber order.",
                        "touch_and_kinesthetics": "Heavy brass Geneva suspension stamp sitting cool inside his coat pocket.",
                        "smell": "Old oak varnish and rain on wool.",
                        "taste": "Stale airplane coffee.",
                    },
                    "triggered_memories": ["Reprimanding a Zurich banking barrister in 2014 for burying an annex footnote."],
                    "emotions": {
                        "surface_emotion": "brisk_neutral_severity",
                        "hidden_underlying_emotion": "grudging_respect_for_beatrice_moreaus_courtroom_discipline",
                    },
                    "needs": ["Keep Geneva's Clause 14 record unimpeachable", "Grab black espresso at River Street Hotel before 4:30 PM"],
                    "intentions": "Return to River Street Hotel mezzanine to review Hofmann's transmittal binder before four-thirty.",
                    "internal_monologue": "Four-thirty leaves forty-five minutes on live Geneva wire. Either Katarina Petrova brings hard documented law or Envoy de Montclair loses her chair at five-fifteen sharp.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Standing openly as Clarisse Bouchard's Eighth Peer steels her spine against Hofmann's smooth condescension.",
                    "whole_life_pressure": "Needs to call her Bull Street framing supplier to push back a Friday varnish delivery.",
                    "sensory_perceptions": {
                        "sight": "Margot Beauchamp snapping her municipal logbook shut with militant Savannah pride.",
                        "hearing": "Raymond whispering Steiner's location beside the chamber doors.",
                        "touch_and_kinesthetics": "Sapphire brooch resting cool and solid against her collarbone.",
                        "smell": "Beeswax, wet cedar, and salt breeze.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Pulling the 1790 brass seal out of her Bull Street worktable twelve nights ago."],
                    "emotions": {
                        "surface_emotion": "steady_sovereign_defiance",
                        "hidden_underlying_emotion": "protective_watchfulness_over_katarinas_calm_expression",
                    },
                    "needs": ["Get to Marcel's Bay Street cellar immediately and see what Lukas Steiner pulled off Hofmann's printer"],
                    "intentions": "Walk straight down Bay Street beside Katarina, Gabriel, and Raymond.",
                    "internal_monologue": "Hofmann thinks naming me Eighth Peer makes me a hostage. Let us see what Lukas Steiner pulled off his Suite 402 printer first.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_lukas_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "Uncompelled Graz appellate conscience keeps his spine straight even knowing his Vienna career is finished.",
                    "whole_life_pressure": "Phone vibrating silently in his wet coat pocket with missed calls from Vienna's consular desk.",
                    "sensory_perceptions": {
                        "sight": "Marcel eyeing him suspiciously across the excavated Lot Four ballast trench.",
                        "hearing": "Rain dripping steadily down the Factors Walk brick grate.",
                        "touch_and_kinesthetics": "Damp folded Suite 402 printer pages clutched carefully inside his wool coat.",
                        "smell": "Old mahogany, damp mortar, and vervain tea.",
                        "taste": "Dry nervousness.",
                    },
                    "triggered_memories": ["Swearing his Graz legal clerk oath six years ago promising never to alter a public record."],
                    "emotions": {
                        "surface_emotion": "polite_guarded_resolve",
                        "hidden_underlying_emotion": "quiet_relief_that_he_finally_stopped_running_errands_for_dietrich_hofmann",
                    },
                    "needs": ["Show Katarina and Helena the redacted 1790 witness cover sheet before Hofmann tracks him down"],
                    "intentions": "Stand his ground calmly under Marcel's glare until Katarina arrives.",
                    "internal_monologue": "Marcel looks ready to toss me out into Bay Street with one good arm. Fair enough. Wait until he sees what Hofmann cut off page two.",
                    "offscreen_activity": "Inside Marcel's Bay Street antique cellar, uncompelled Lukas Steiner waits uneasily under Marcel's blunt watch holding the damp Suite 402 print-spool pages.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_81_script},
        "player_handoff": {
            "active_dilemma": "Beatrice locked the 4:30 PM Geneva deposition schedule under incorruptible Bernese jurist Matthias Keller, leaving five hours before 5:15 PM while Lukas Steiner waits in Marcel's cellar with Hofmann's Suite 402 printer pages.",
            "prompt": "Advancing thirty-four minutes to Wednesday 11:52 AM inside Marcel's Bay Street cellar, how do you cut through Marcel's sharp distrust of Lukas Steiner and inspect what Hofmann tried to hide on Suite 402's print spool?",
        },
    }

    # =========================================================================
    # BEAT 82: Marcel's Bay Street Cellar - The Suite 402 Print Spool
    # =========================================================================
    move_82 = (
        "Advancing thirty-four minutes to Wednesday morning at 11:52 AM inside Marcel's lamplit Bay "
        "Street antique cellar alongside Gabriel, Helena, and Raymond Cleary, I step past the open "
        "1790 Lot Four ballast trench without trying to smooth over Marcel's prickly suspicion of "
        "Lukas Steiner. Giving Marcel his full say first in his own shop, I ask Steiner plainly to "
        "lay every damp Suite 402 print-spool sheet straight across Marcel's oak workbench and show "
        "us exactly what Dr. Dietrich Hofmann stripped out of Matthias Keller's morning dossier."
    )

    beat_82_script = (
        "INT. MARCEL'S BAY STREET ANTIQUE CELLAR - DAY (WEDNESDAY, 11:52 AM)\n\n"
        "A work lamp hangs above the excavated 1790 ballast trench beside the old Factors Walk storm "
        "drain grate. Marcel props his good right hand on his hip, canvas sling snug across his left "
        "shoulder, scowling flatly at Lukas Steiner. "
        + sc(
            "M",
            "person_or_agent",
            "npc_marcel",
            25,
            {
                "location": "jazz_cellar",
                "emotional": "dry_unsentimental_solidarity -> blunt_territorial_skepticism",
                "knowledge_gained": "lukas_steiner_brought_suite_402_print_spool_pages_exposing_hofmanns_redactions",
            },
            "Marcel bluntly challenged former Vienna attaché Lukas Steiner inside his Bay Street cellar",
        )
        + "\n\nMARCEL\n"
        "Before anybody pours him tea, explain why I am letting Austria's junior padlock clerk stand "
        "six feet from the exact storm drain Gabriel and Helena smashed through twelve days ago. "
        "Yesterday this gentleman tried to freeze Margot Beauchamp's stacks. Today he wants sanctuary "
        "beside my broken calipers?\n\n"
        "STEINER\n"
        "You owe me neither tea nor forgiveness, Mister Marcel. Yesterday I nearly signed an illegal "
        "port freeze because I trusted my superior's brass ring more than my own Graz law degree. "
        "Look at these three thermal print-spool sheets from River Street Hotel's business printer "
        "instead of taking my word.\n\n"
        "Steiner spreads three ink-smudged sheets cleanly across Marcel's scarred oak bench. Gabriel "
        "leans in beside Helena, tapping the top header calmly. "
        + sc(
            "W",
            "object",
            "obj_suite_402_print_spool",
            75,
            {
                "spatial_location": "marcel_bay_street_cellar_workbench",
                "physical_condition": "three_hotel_business_center_print_spool_sheets_showing_redacted_1790_transmittal_blank_lindholm_stay_and_clipped_article_twelve",
                "ownership_possession": "delivered_voluntarily_by_uncompelled_lukas_steiner",
            },
            "Lukas Steiner voluntarily produced Hofmann's Suite 402 print spool exposing redacted 1790 witness lines, a blank Lindholm stay, and clipped Article Twelve",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_lukas_steiner",
            50,
            {
                "location": "jazz_cellar",
                "emotional": "resolute_principled_defiance -> sober_unflinching_accountability",
                "knowledge_gained": "shared_suite_402_redaction_proof_and_blank_lindholm_stay_with_savannah_coalition",
            },
            "Steiner answered Marcel's blunt challenge with verifiable documentary proof",
        )
        + "\n\nSTEINER\n"
        "Sheet one: at nine-forty-five this morning, Hofmann handed Deputy Registrar Keller a "
        "redacted Vienna brief on the 1790 second page. Hofmann scrubbed out the second Austrian "
        "line right beside Clarisse Bouchard: 'Heinrich Bruckner, Dissident Junior Partner.' By "
        "hiding Vienna's own 1790 split, Hofmann painted your Swiss envoy Celeste as a lone traitor "
        "breaking Geneva's oath.\n"
        "Sheet two is worse. Hofmann brought a pre-signed blank Geneva procedural stay bearing "
        "Senior Assessor Henrik Lindholm's wet-ink courtesy seal from Zurich. If Keller hesitates "
        "at four-thirty, Hofmann plans to type today's date onto that blank stay on our hotel "
        "thermal ribbon and slam Clause Fourteen shut before you finish speaking.\n\n"
        "GABRIEL\n"
        "That is pure fraud on Georgia soil. And what is sheet three, Lukas? Half the bottom Latin "
        "paragraph is clipped off the margin.\n\n"
        "STEINER\n"
        "Vienna's 1790 Article Twelve governing Eighth-Peer Conclave summons. I only caught the top "
        "half before Hofmann killed my suite keycard. It mentions mandatory reciprocal Safe-Conduct "
        "Surety from the summoning Vienna House, plus an Advocate-Substitution clause, before the "
        "printer jammed.\n\n"
        "HELENA\n"
        "Margot Beauchamp keeps Savannah's 1790 colonial customhouse correspondence box locked at "
        "Whitaker Archive. If Vienna milled Article Twelve in November 1790, Clarisse Bouchard kept "
        "a Savannah copy.\n\n"
        "Marcel studies Steiner's thermal timestamps two blunt seconds, then nudges a clean mug "
        "halfway down the oak bench with his right knuckles.\n\n"
        "MARCEL\n"
        "Still do not like Austrians in my cellar, Steiner. Drink it anyway before it goes cold. "
        "Raymond, your hotel bell captain can sign an affidavit confirming that thermal ribbon came "
        "out of River Street Hotel's business center today, not Geneva."
    )

    beat_82 = {
        "turn_metadata": {
            "beat_id": 82,
            "scene_title": "The Suite 402 Print Spool",
            "location_id": "jazz_cellar",
            "in_world_timestamp": "2026-11-25T11:52:00Z",
            "in_world_day_label": "Wednesday, Nov 25, 2026 - 11:52 AM",
        },
        "author_simulation": {
            "time_step_duration": "34 minutes",
            "calendar_check": "Advances monotonically +34 minutes from Beat 81 (11:18 -> 11:52 UTC, Wednesday Nov 25, 2026); 5 hours 23 minutes remain to 5:15 PM.",
            "why_cut_here": "Exposes Hofmann's two hidden weapons (redacted Keller brief + forged hotel-ribbon Lindholm stay) plus clipped 1790 Article Twelve, sending Helena and Katarina to Whitaker Archive while Raymond secures the hotel print affidavit.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Helena want proof of Hofmann's manipulation before 4:30 PM; Marcel wants honest accountability before trusting a former Vienna attaché in his cellar.",
                    "what_if_they_fail": "Hofmann drops Lindholm's pre-signed stay at 4:50 PM and shuts down Katarina's deposition before Celeste's seat can be saved.",
                    "why_now": "Only four hours and thirty-eight minutes remain before Beatrice gavels the 4:30 PM Geneva deposition open.",
                },
                "value_charge_flip": "intelligence_asymmetry: blind_to_hofmanns_trap -> armed_with_suite_402_redaction_and_hotel_ribbon_evidence",
                "active_opposition_and_clock": "trg_celeste_geneva_ninety_day_reckoning (5h 23m to 5:15 PM), trg_vienna_directorate_audit_summons (16 days to Dec 11), trg_seven_house_discovery_paradox (23.4h / 48.0h).",
                "someone_behaves_badly": "Marcel refuses polite forgiveness and grills Lukas Steiner harshly beside his own excavated ballast trench before grudgingly sliding him a mug.",
            },
            "core_problem": "IS: Hofmann secretly briefed Matthias Keller with a doctored dossier and carries a blank Lindholm courtesy stay ready for 4:30 PM; SHOULD: Savannah must complete Article Twelve at Whitaker Archive and find a lawful way to ensure Matthias Keller inspects both sides of the record at 4:30 PM.",
            "pressure_and_dilemma": "Entering Steiner's printouts prematurely risks Vienna disqualifying them as stolen diplomatic mail, yet waiting lets Hofmann spring Lindholm's blank stay unopposed.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "336.53h / 720.0h elapsed. Steiner's clipped sheet three reveals Vienna's 1790 Article Twelve contains both Safe-Conduct Surety and an Advocate-Substitution clause.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "5h 23m to 5:15 PM deadline. Steiner proves Hofmann stripped 'Heinrich Bruckner, Dissident Junior Partner' out of Keller's 9:45 AM brief to frame Celeste.",
                },
                {
                    "trigger_id": "trg_seven_house_discovery_paradox",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_dietrich_hofmann", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "23.40h / 48.0h elapsed. Hofmann's blank Lindholm stay threatens to abuse Article Nine's Geneva Precedence Counter-Clause.",
                },
            ],
            "who_knows_what": {
                "npc_marcel": {
                    "knows": [
                        "Lukas Steiner voluntarily brought Suite 402 printouts proving Hofmann doctored Keller's Geneva dossier",
                        "His Bay Street ballast trench sits six feet from Beat 48's Factors Walk storm drain grate",
                    ],
                    "falsely_believes": ["This whole war is international banking sabotage by ruthless Vienna lawyers"],
                    "hides": ["Grudging respect that Steiner owned yesterday's mistake without whining"],
                    "must_not_know": ["Katarina previously planted trg_steiner_harbor_manifest_escrow on Steiner in Beat 72"],
                },
                "npc_lukas_steiner": {
                    "knows": [
                        "Hofmann redacted Heinrich Bruckner from Keller's 9:45 AM brief and holds a pre-signed blank Lindholm stay",
                        "Article Twelve includes reciprocal Safe-Conduct Surety and an Advocate-Substitution clause",
                    ],
                    "falsely_believes": ["His hotel printouts will immediately satisfy Geneva's observer without diplomatic blowback"],
                    "hides": ["Quiet tension feeling his consular phone buzz relentlessly in his pocket"],
                    "must_not_know": ["Hofmann is already revoking his Austrian diplomatic passport from Suite 402"],
                },
                "npc_helena": {
                    "knows": [
                        "Hofmann hid Vienna's own 1790 internal split and carries a forged-date courtesy stay",
                        "Savannah's 1790 customhouse correspondence at Whitaker Archive may hold the missing half of Article Twelve",
                    ],
                    "falsely_believes": ["Article Twelve's Safe-Conduct clause will keep her and Katarina cleanly protected together"],
                    "hides": ["Intense curiosity about the clipped Advocate-Substitution wording"],
                    "must_not_know": ["Katarina is already noticing how Advocate-Substitution could shield Helena from boarding a plane"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Hofmann plans to use a hotel-printed courtesy stay to freeze Matthias Keller at 4:30 PM",
                        "Raymond can verify River Street Hotel's thermal print ribbon legally via his bell-desk friend",
                    ],
                    "falsely_believes": ["Exposing the hotel thermal ribbon alone will force Hofmann out of Savannah tomorrow"],
                    "hides": ["Alert watchfulness catching the quiet calculating stillness on Katarina's face when Steiner mentioned Advocate-Substitution"],
                    "must_not_know": ["Director Gruber will soon bar him personally from Austrian customs using Beat 23's Tybee blood-surety"],
                },
            },
            "cause_and_effect": "Uncompelled Lukas Steiner brings Suite 402's print spool to Marcel's cellar -> Because it exposes Hofmann's redacted Keller brief, blank Lindholm stay, and clipped Article Twelve -> Raymond moves to secure the River Street Hotel thermal-ribbon log while Katarina, Helena, and Gabriel head to Whitaker Archive to match Article Twelve and brief Celeste.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcel",
                    "obvious_cliche_reaction": "Instantly hug Steiner as a redeemed ally.",
                    "original_chosen_reaction": "Challenge Steiner bluntly beside his canvas sling and broken calipers, then silently slide him a hot mug only after Steiner owns his mistake with hard paper.",
                    "new_light_reframe": "Preserves Marcel's Season 1 blue-collar authenticity and weaves Beat 48's Factors Walk storm drain seamlessly into the cellar geography.",
                    "voice_fingerprint_check": "Blunt, unsentimental, practical Bay Street antique restorer.",
                },
                {
                    "character_id": "npc_lukas_steiner",
                    "obvious_cliche_reaction": "Beg Katarina for forgiveness and promise blind loyalty.",
                    "original_chosen_reaction": "Tell Marcel straight that he owes him neither tea nor forgiveness and lay three verifiable thermal sheets cleanly on the oak bench.",
                    "new_light_reframe": "Establishes Steiner as a dignified, self-authored mortal whistleblower.",
                    "voice_fingerprint_check": "Stiffly honest, precise Austrian appellate lawyer.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing 'Advocate-Substitution clause' immediately triggers a century-old protective reflex to step between Helena and Vienna's winter—even before checking whether Helena would ever allow it.",
                    "whole_life_pressure": "Four hours and thirty-eight minutes until 4:30 PM open deposition.",
                    "sensory_perceptions": {
                        "sight": "Faint thermal toner lines across damp hotel paper beside Marcel's brass dividers.",
                        "hearing": "Rain dripping rhythmically down the Factors Walk cellar grate.",
                        "touch_and_kinesthetics": "Cool oak bench rim beneath her scarred left palm.",
                        "smell": "Vervain tea, damp brick mortar, and aged mahogany.",
                        "taste": "Sharp mineral cellar air.",
                    },
                    "triggered_memories": ["Sliding through Beat 48's Factors Walk storm drain alongside Gabriel and Helena to break Novak's siege."],
                    "emotions": {
                        "surface_emotion": "cool_analytical_focus",
                        "hidden_underlying_emotion": "protective_calculation_testing_how_to_keep_helena_out_of_viennas_reach",
                    },
                    "needs": ["Verify full Article Twelve at Whitaker Archive", "Ensure Matthias Keller forces open-record inspection before 5:15 PM"],
                    "intentions": "Await player move advancing to Whitaker Maritime Archive.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Lingering soreness in his sprained left shoulder keeps his patience razor-thin for smooth Europeans.",
                    "whole_life_pressure": "Three Georgian walnut chairs waiting for hide glue upstairs before humidity ruins the joints.",
                    "sensory_perceptions": {
                        "sight": "Steiner standing straight without flinching beside the ballast trench.",
                        "hearing": "Raymond already pulling his notebook to verify the hotel print ribbon.",
                        "touch_and_kinesthetics": "Warm porcelain mug sliding cleanly off his right knuckles.",
                        "smell": "Herb tea and raw cedar dust.",
                        "taste": "Bitter vervain.",
                    },
                    "triggered_memories": ["Tackling a Prague blade onto wet Tybee gravel and hearing his 1890s caliper box crack."],
                    "emotions": {
                        "surface_emotion": "gruff_skeptical_reserve",
                        "hidden_underlying_emotion": "quiet_savannah_pride_watching_raymond_and_helena_outthink_vienna",
                    },
                    "needs": ["Keep Bay Street cellar locked tight and help Raymond log the hotel ribbon witness"],
                    "intentions": "Watch Steiner closely while offering him clean coffee and a dry chair away from Hofmann's scouts.",
                    "internal_monologue": "At least the Austrian boy brought receipts instead of excuses. Still keeping him off my upstairs ledger until Beatrice stamps this whole mess dead.",
                },
                {
                    "character_id": "npc_lukas_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "Uncompelled Graz legal honor holds firm even as his coat pocket vibrates with angry Vienna calls.",
                    "whole_life_pressure": "His mother in Graz still expects him home for Advent next Friday.",
                    "sensory_perceptions": {
                        "sight": "Steam curling from the mug Marcel nudged across oak.",
                        "hearing": "Helena's quick decisive steps moving toward the cellar stair.",
                        "touch_and_kinesthetics": "Cold wet coat clinging to his wrists.",
                        "smell": "Vervain, wood shavings, and old brick.",
                        "taste": "Warm bitter herb tea.",
                    },
                    "triggered_memories": ["Watching Raymond Cleary cite Savannah Folio 1790-VII aloud in Beatrice's chambers yesterday."],
                    "emotions": {
                        "surface_emotion": "composed_stiff_candor",
                        "hidden_underlying_emotion": "quiet_gratitude_being_judged_on_evidence_instead_of_rank",
                    },
                    "needs": ["Stay out of Hofmann's reach until 4:30 PM", "Testify cleanly on the hotel print log if Beatrice permits"],
                    "intentions": "Drink the vervain mug silently and walk with Raymond to verify the River Street Hotel business-center log.",
                    "internal_monologue": "Two days ago I thought Savannah was a sleepy backwater port. Now I am drinking herb tea in an antique cellar hoping Georgia law beats Haus Bruckner.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_dietrich_hofmann",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Ice-cool Viennese foresight already noticed his hotel business-center print counter advanced by three pages overnight.",
                    "whole_life_pressure": "Must speak with Vienna's consular bureau before 1:00 PM to cancel Lukas Steiner's diplomatic credentials cleanly.",
                    "sensory_perceptions": {
                        "sight": "River Street Hotel Suite 402 print-queue log showing three spooled sheets under Steiner's access PIN.",
                        "hearing": "Soft dial tone connecting straight to Vienna's Chancery.",
                        "touch_and_kinesthetics": "Heavy brass Vienna signet cool against his thumb.",
                        "smell": "Plum tea and fresh ink.",
                        "taste": "Dry Austrian black tea.",
                    },
                    "triggered_memories": ["Handling a rebellious junior notary in Zurich in 1974 without ever raising his voice."],
                    "emotions": {
                        "surface_emotion": "serene_unhurried_precision",
                        "hidden_underlying_emotion": "mild_disappointment_at_lukas_steiners_naivete",
                    },
                    "needs": ["Revoke Steiner's diplomatic passport before 4:00 PM so Suite 402 printouts can be challenged as stolen consular property"],
                    "intentions": "File Vienna's consular passport revocation against Lukas Steiner and meet Matthias Keller downstairs for coffee.",
                    "internal_monologue": "Three thermal pages printed on Lukas's PIN. Predictable, conscientious, and fatally young. Revoke his consular passport before three o'clock and turn his own conscience into an inadmissibility motion.",
                    "offscreen_activity": "Inside River Street Hotel Suite 402, Dietrich Hofmann discovers Steiner's three printed pages on the hotel queue log and calmly initiates Vienna's consular revocation of Lukas Steiner's diplomatic passport.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_82_script},
        "player_handoff": {
            "active_dilemma": "Steiner's Suite 402 print spool exposes Hofmann's doctored Keller dossier, a blank Lindholm courtesy stay, and a clipped 1790 Article Twelve Safe-Conduct and Advocate-Substitution clause.",
            "prompt": "Advancing one hour and eighteen minutes to Wednesday 1:10 PM inside Whitaker Maritime Archive with Margot Beauchamp, Helena, Gabriel, and Beatrice Moreau on an encrypted Geneva wire to Celeste, how do you verify the missing half of Article Twelve and read Matthias Keller's exact legal pressure point?",
        },
    }

    # =========================================================================
    # BEAT 83: Whitaker Maritime Archive - Geneva Wire and the Missing Half-Page
    # =========================================================================
    move_83 = (
        "Advancing one hour and eighteen minutes to Wednesday afternoon at 1:10 PM inside the hushed "
        "Whitaker Maritime Archive alongside Helena, Gabriel, and Magistrate Beatrice Moreau, I wait "
        "until Dr. Margot Beauchamp unlocks Savannah's 1790 colonial customhouse correspondence box "
        "on pure archival merit, never once using compulsion. While Margot matches Steiner's clipped "
        "Article Twelve photocopy against Clarisse Bouchard's original Savannah copy, I ask Celeste "
        "plainly over Beatrice's encrypted Geneva handset what makes Bernese Deputy Registrar Matthias "
        "Keller tick and how long Henrik Lindholm can hold Lake Geneva's floor."
    )

    beat_83_script = (
        "INT. WHITAKER MARITIME PRESERVATION ARCHIVE - DAY (WEDNESDAY, 1:10 PM)\n\n"
        "Dr. Margot Beauchamp lifts a crisp folded 1790 Collector's Receipt from a cedar archival box "
        "using cotton gloves while Beatrice Moreau switches her encrypted Geneva handset live inside "
        "the glass side alcove, safely out of Margot's earshot. "
        + sc(
            "W",
            "object",
            "obj_1790_article_twelve_copy",
            75,
            {
                "spatial_location": "whitaker_maritime_archive_reading_table",
                "physical_condition": "complete_1790_savannah_copy_of_article_twelve_safe_conduct_and_advocate_clause",
                "ownership_possession": "authenticated_by_dr_margot_beauchamp_in_public_custody",
            },
            "Dr. Margot Beauchamp located Savannah's complete 1790 copy of Article Twelve confirming Safe-Conduct Surety and Advocate standing",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            25,
            {
                "emotional": "stripped_fierce_aristocratic_candor -> taut_surgical_focus",
                "knowledge_gained": "hofmann_redacted_heinrich_bruckner_from_kellers_brief_and_holds_blank_lindholm_stay",
            },
            "Celeste learned over Beatrice's encrypted wire how Hofmann doctored Matthias Keller's morning dossier",
        )
        + "\n\nCELESTE (V.O.)\n"
        "Henrik Lindholm is holding our moderate bench by his fingernails until eleven-fifteen "
        "Geneva time, which gives you four hours and five minutes in Savannah. Listen carefully "
        "about Matthias Keller, Katarina. Do not waste one second trying to bribe or flatter him. "
        "Keller is an incorruptible Bernese bore who worships symmetrical statutes above bloodlines.\n"
        "If Hofmann scrubbed 'Heinrich Bruckner, Dissident Junior Partner' out of Keller's nine-forty-five "
        "brief, Keller genuinely believes I committed lone perjury against Geneva in 1820. Make him "
        "inspect both sides of the joined 1790 parchment and expose Hofmann's hotel-printed stay "
        "before five-fifteen, and Keller's own Swiss vanity will destroy Hofmann's motion for you.\n\n"
        "BEATRICE\n"
        "Wait, Celeste. If Keller sees Henrik Lindholm's genuine wet-ink courtesy seal on that "
        "hotel stay, Swiss hierarchical protocol forces Keller to defer until Geneva confirms "
        "forgery by morning. Which means five-fifteen expires while Keller waits.\n\n"
        "CELESTE (V.O.)\n"
        "Precisely. Which is why you cannot let Hofmann close the transcript early at four-fifty, "
        "Katarina. And if you save my chair tonight, expect Henrik's moderates to demand a price "
        "from me tomorrow. Geneva never hands out mercy for free.\n\n"
        "Beatrice clicks the handset off as Margot Beauchamp taps the mahogany reading table crisply "
        "from the main room, holding up Clarisse Bouchard's intact 1790 Article Twelve parchment. "
        + sc(
            "M",
            "person_or_agent",
            "npc_margot_beauchamp",
            25,
            {
                "emotional": "indignant_fierce_curatorial_alliance -> sharp_triumphant_vindication",
                "knowledge_gained": "article_twelve_requires_summoning_vienna_house_to_post_equal_safe_conduct_collateral_in_savannah_escrow",
            },
            "Margot Beauchamp uncovered the complete 1790 Article Twelve Safe-Conduct and Advocate clause cleanly",
        )
        + "\n\nMARGOT\n"
        "Here is the missing half your Austrian banker tried to hide, Helena. Listen to Clarisse "
        "Bouchard's own 1790 English translation of Article Twelve: 'Whenever Vienna summons Savannah's "
        "Eighth Peer to Winter Conclave, the summoning House must first surrender its Senior Envoy "
        "and Atlantic collateral bonds into Savannah Magistrate escrow as Safe-Conduct Surety until "
        "the heir returns unharmed.'\n\n"
        "HELENA\n"
        "Wait a second, Margot, read the very next sentence underneath your thumb.\n\n"
        "MARGOT\n"
        "'Alternatively, the Eighth Peer may name a sworn Continental Legal Advocate to appear "
        "co-bound at her side, or in strictly certified medical incapacity, in her stead.' Tell "
        "your Austrian friend at four-thirty, Miss Petrova, Savannah reads the fine print too.\n\n"
        "GABRIEL\n"
        "Hold on. That gives us two battles before sunset: keeping Matthias Keller's gavel open "
        "past Hofmann's Clause Fourteen trick at four-thirty, and deciding tonight how we answer "
        "Vienna's summons. Where does Deputy Registrar Keller take his afternoon espresso, Beatrice?"
    )

    beat_83 = {
        "turn_metadata": {
            "beat_id": 83,
            "scene_title": "Geneva Wire and the Missing Half-Page",
            "location_id": "whitaker_maritime_archive",
            "in_world_timestamp": "2026-11-25T13:10:00Z",
            "in_world_day_label": "Wednesday, Nov 25, 2026 - 1:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 18 minutes",
            "calendar_check": "Advances monotonically +1h 18m from Beat 82 (11:52 -> 13:10 UTC, Wednesday Nov 25, 2026); 4 hours 5 minutes left to 5:15 PM.",
            "why_cut_here": "Arms Katarina with both Celeste's exact psychological profile of Matthias Keller AND Margot's complete 1790 Article Twelve text (Safe-Conduct Surety + Advocate clause), pivoting straight toward Katarina's River Street Hotel mezzanine move.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants the complete 1790 Article Twelve text from Margot honestly and Keller's psychological map from Celeste; Celeste wants Katarina to keep Keller's record open past 4:50 PM.",
                    "what_if_they_fail": "Hofmann springs Lindholm's courtesy seal at 4:50 PM, stalling Keller past 5:15 PM and collapsing Celeste's Geneva shield.",
                    "why_now": "Only three hours and twenty minutes remain until Beatrice opens the 4:30 PM deposition.",
                },
                "value_charge_flip": "legal_arsenal: half_clipped_article_twelve -> complete_safe_conduct_and_advocate_leverage_plus_keller_profile",
                "active_opposition_and_clock": "trg_celeste_geneva_ninety_day_reckoning (4h 05m to 5:15 PM), trg_vienna_directorate_audit_summons (16 days to Dec 11), trg_seven_house_discovery_paradox (24.70h / 48.0h).",
                "someone_behaves_badly": "Celeste dismisses Matthias Keller tartly as an 'incorruptible Bernese bore' while warning unsentimentally that Geneva never grants mercy without exacting a price tomorrow.",
            },
            "core_problem": "IS: Matthias Keller's Swiss hierarchical deference will freeze him if Hofmann drops Henrik Lindholm's courtesy stay at 4:50 PM; SHOULD: Katarina needs a clean, self-dissolving procedural parity rule strictly on foreign envoy Keller (zero innocent Savannah mortals touched!) to buy minutes for Helena and Beatrice to expose the hotel thermal ribbon.",
            "pressure_and_dilemma": "Katarina swore to Gabriel in Beat 70 never to touch an innocent Savannah mortal—targeting foreign Geneva officer Matthias Keller tests that exact razor edge while leaving his Bernese pride intact and armed with a clean Beatrice release switch.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "337.83h / 720.0h elapsed. Margot Beauchamp verified Clarisse Bouchard's complete 1790 Article Twelve granting Safe-Conduct Surety in Savannah escrow plus Advocate co-appearance.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "4h 05m remaining to 5:15 PM. Celeste confirms Lindholm's bench holds until 5:15 PM Savannah time, yet warns Keller will defer to Lindholm's wet-ink courtesy seal unless forced onto full open record.",
                },
                {
                    "trigger_id": "trg_seven_house_discovery_paradox",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_dietrich_hofmann", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "24.70h / 48.0h elapsed. Both sides now prepare for the 4:30 PM collision inside Beatrice's chambers.",
                },
            ],
            "who_knows_what": {
                "npc_margot_beauchamp": {
                    "knows": [
                        "Savannah's 1790 Collector's Receipt contains the full Article Twelve Safe-Conduct Surety and Advocate clauses",
                        "Beatrice spoke on a private legal line in the alcove",
                    ],
                    "falsely_believes": ["The private call was simply Beatrice coordinating with Swiss banking counsel in Geneva"],
                    "hides": ["Fierce glee imagining Dietrich Hofmann's face when Savannah demands he post his own passport as collateral"],
                    "must_not_know": ["Vampires, immortal Councils, or supernatural compulsion exist"],
                },
                "npc_celeste": {
                    "knows": [
                        "Hofmann redacted Heinrich Bruckner from Matthias Keller's 9:45 AM brief and carries a blank Lindholm courtesy stay",
                        "Katarina's open sworn deposition starts at 4:30 PM Savannah time",
                    ],
                    "falsely_believes": ["Once Katarina defeats Clause 14 today, Geneva's moderate bench will simply let her keep her western chair with minor diplomatic penance"],
                    "hides": ["Cold unspoken awareness that Lindholm's moderates are already whispering about sending her to Vienna as official observer"],
                    "must_not_know": ["Arch-Prefect Ludvik Kral is preparing a desperate cipher trade from Geneva's remand cells"],
                },
                "npc_helena": {
                    "knows": [
                        "1790 Article Twelve forces Vienna to surrender Dietrich Hofmann and Atlantic bonds into Savannah escrow as Safe-Conduct Surety",
                        "Article Twelve allows a sworn Continental Legal Advocate to appear co-bound at her side",
                    ],
                    "falsely_believes": ["Katarina wants to use the Advocate clause strictly for co-appearance together"],
                    "hides": ["Quiet pride watching Margot Beauchamp treat her like a peer archivist"],
                    "must_not_know": ["Katarina already caught the Advocate-Substitution wording and is weighing whether to shield Helena behind Savannah's borders"],
                },
            },
            "cause_and_effect": "Margot unlocks Clarisse Bouchard's complete 1790 Article Twelve while Celeste profiles Matthias Keller's incorruptible Bernese pride -> Because Keller will defer to Lindholm's courtesy stay unless forced to examine both sides of the record -> Katarina tracks Keller to River Street Hotel's sunlit mezzanine for a surgical, self-dissolving parity move.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Plead emotionally with Katarina to save her life.",
                    "original_chosen_reaction": "Deliver a brisk, razor-edged character dissection of Matthias Keller and remind Katarina unsentimentally that Geneva's mercy always carries tomorrow's invoice.",
                    "new_light_reframe": "Honors Celeste's hard invariant as an unsentimental, sharp-edged political rival while foreshadowing Beat 92's Vienna Observer appointment.",
                    "voice_fingerprint_check": "Arctic, aristocratic, surgical Old-World strategist.",
                },
                {
                    "character_id": "npc_margot_beauchamp",
                    "obvious_cliche_reaction": "Ask nosy questions about the supernatural phone call.",
                    "original_chosen_reaction": "Stay focused strictly on her 1790 Georgia customhouse box and savor slapping Vienna's banker with Clarisse Bouchard's own fine print.",
                    "new_light_reframe": "Keeps Margot 100% grounded inside Savannah archival realism and strict Fog of War.",
                    "voice_fingerprint_check": "Tart, proud, document-loving Savannah curator.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Two clear solutions form at once: a surgical self-dissolving Bernese parity cue for foreign envoy Keller today, and a quiet private plan to use Article Twelve's Advocate wording to keep Helena safe in Savannah.",
                    "whole_life_pressure": "Three hours and twenty minutes until 4:30 PM; Gabriel is watching her closely across the table.",
                    "sensory_perceptions": {
                        "sight": "Crisp 1790 iron-gall English script glowing under Margot's reading lamp.",
                        "hearing": "Soft click as Beatrice disconnects Geneva's encrypted handset.",
                        "touch_and_kinesthetics": "Warm brass Forsyth key tucked beside her scarred palm inside her coat pocket.",
                        "smell": "Cedar archival boxes, beeswax, and dry linen paper.",
                        "taste": "Clean archive air.",
                    },
                    "triggered_memories": ["Planting trg_steiner_harbor_manifest_escrow in River Street Hotel's sunlit corridor yesterday with zero harm to Steiner's mind."],
                    "emotions": {
                        "surface_emotion": "composed_tactical_lucidity",
                        "hidden_underlying_emotion": "fierce_determination_not_to_lose_celeste_today_or_helena_next_month",
                    },
                    "needs": ["Intercept foreign envoy Matthias Keller cleanly at River Street Hotel mezzanine", "Build a two-exception self-dissolving rule leaving Keller's Bernese dignity 100% intact"],
                    "intentions": "Await player move advancing to River Street Hotel mezzanine at 2:25 PM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Fourteen decades of knowing Katarina let him spot the exact half-second her gaze lingered on 'in her stead'—storing the warning cleanly for later without ambushing her in front of Margot.",
                    "whole_life_pressure": "Permanent silver rib scar stiffens slightly from damp November air.",
                    "sensory_perceptions": {
                        "sight": "Katarina's steady eyes resting two extra beats on Article Twelve's Advocate sentence.",
                        "hearing": "Margot briskly folding her cotton gloves.",
                        "touch_and_kinesthetics": "Cool silver pocket watch clicking lightly inside his vest.",
                        "smell": "Cedar dust and rain.",
                        "taste": "Dark roast coffee.",
                    },
                    "triggered_memories": ["Catching Katarina's Vienna escape kit beside his 1919 letter on Beat 33's desk."],
                    "emotions": {
                        "surface_emotion": "calm_tactical_readiness",
                        "hidden_underlying_emotion": "wary_affectionate_watchfulness_ready_to_call_her_out_honestly_if_she_tries_solitary_martyrdom",
                    },
                    "needs": ["Spot Matthias Keller at River Street Hotel mezzanine and keep Hofmann occupied downstairs"],
                    "intentions": "Escort Katarina cleanly toward River Street Hotel while Raymond checks the lobby bell log.",
                    "internal_monologue": "She caught that 'in her stead' phrase instantly. We save Celeste at four-thirty first, then we are having a very straight talk across our kitchen table.",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Judicial fury at Vienna misusing a pre-signed Lindholm courtesy stay stays ice-calm behind impeccable chambers poise.",
                    "whole_life_pressure": "Must clear her 3:00 PM Chatham County maritime probate motion before convening Geneva's 4:30 PM link.",
                    "sensory_perceptions": {
                        "sight": "Margot's pristine 1790 Collector's Receipt verifying Savannah's Safe-Conduct rights.",
                        "hearing": "Celeste's crisp alpine tone fading off the line.",
                        "touch_and_kinesthetics": "Warm brass chambers bell weight familiar in memory.",
                        "smell": "Old calfskin and lemon oil.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Ringing her bronze gavel cleanly during Beat 48 to snap Emmett Hollis out of Novak's cipher."],
                    "emotions": {
                        "surface_emotion": "austere_magisterial_poise",
                        "hidden_underlying_emotion": "quiet_resolve_to_keep_kellers_430pm_record_completely_uncorrupted",
                    },
                    "needs": ["Prepare her chambers audio bridge for Geneva", "Verify Geneva Statute 1815, Article Four text for courtroom citation"],
                    "intentions": "Tell Gabriel where Keller drinks afternoon espresso (River Street Hotel mezzanine) before heading back to her chambers.",
                    "internal_monologue": "Geneva Statute 1815, Article Four mandates full mutual inspection whenever a foreign courtesy stay is contested on open bench. Let Hofmann try slipping hotel stationery past my brass bell.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_matthias_keller",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Prickly Bernese perfectionism leaves him mildly uneasy over why Hofmann's 9:45 AM dossier had a missing staple on page two.",
                    "whole_life_pressure": "Needs double espresso before 4:30 PM to shake off seven hours of Zurich-to-Georgia jet lag.",
                    "sensory_perceptions": {
                        "sight": "Savannah River container ships gliding slowly past River Street Hotel's sunlit mezzanine windows.",
                        "hearing": "Quiet clink of demitasse porcelain on marble.",
                        "touch_and_kinesthetics": "Crisp Geneva red-bordered suspension ledger open beneath his manicured hand.",
                        "smell": "Dark espresso and polished mahogany.",
                        "taste": "Bitter roasted espresso.",
                    },
                    "triggered_memories": ["Dissenting from his Bern senior partner in 2009 over an incomplete probate exhibit."],
                    "emotions": {
                        "surface_emotion": "composed_academic_aloofness",
                        "hidden_underlying_emotion": "nagging_professional_itch_that_vienna_left_a_footnote_out",
                    },
                    "needs": ["Finish reviewing Geneva's Clause 14 checklist cleanly before 4:30 PM"],
                    "intentions": "Drink his espresso undisturbed on River Street Hotel's quiet mezzanine.",
                    "internal_monologue": "Dietrich Hofmann is altogether too smooth for a legal archivist. If Frau Petrova actually brings hard documents at four-thirty, I will hear every line.",
                    "offscreen_activity": "On River Street Hotel's quiet second-floor mezzanine, Deputy Registrar Matthias Keller drinks black espresso while reviewing Geneva's Clause 14 checklist and noticing a missing staple mark in Hofmann's morning binder.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_83_script},
        "player_handoff": {
            "active_dilemma": "With zero innocent Savannah mortals permitted as targets, foreign Geneva officer Matthias Keller sits alone on River Street Hotel's mezzanine two hours before Hofmann plans to spring Lindholm's courtesy stay.",
            "prompt": "Advancing one hour and fifteen minutes to Wednesday 2:25 PM on River Street Hotel's sunlit mezzanine while Gabriel watches the marble stair below, how do you approach foreign Deputy Registrar Matthias Keller and plant a surgical, self-dissolving Bernese parity rule that preserves his intelligence and pride?",
        },
    }

    # =========================================================================
    # BEAT 84: River Street Hotel Mezzanine - The Bernese Parity Rule
    # =========================================================================
    move_84 = (
        "Advancing one hour and fifteen minutes to Wednesday afternoon at 2:25 PM on River Street "
        "Hotel's quiet sunlit mezzanine while Gabriel watches the marble staircase below and zero "
        "Savannah citizens are touched, I walk openly up to foreign Geneva Deputy Registrar Matthias "
        "Keller's marble café table under my true name. Appealing directly to his fierce Bernese "
        "statute pride over his half-finished espresso, I lock steady eye contact for three surgical "
        "seconds and plant trg_keller_geneva_seal_ledger_parity: whenever Dietrich Hofmann invokes "
        "Clause Fourteen before five-fifteen to cut off my testimony or seal the record early, "
        "Keller's own Swiss jurist honor compels him to demand full open-record reading of both sides "
        "of the 1790 parchment and Vienna's unredacted Suite 402 transmittal sheet before stamping "
        "suspension; freezing immediately under Exception One if Hofmann produces a wet-ink Geneva "
        "High Seat Seal signed by Henrik Lindholm, and dissolving cleanly to zero with zero residue "
        "under Exception Two the instant Beatrice Moreau strikes her brass chambers bell twice and "
        "cites 'Geneva Statute 1815, Article Four.'"
    )

    beat_84_script = (
        "INT. RIVER STREET HOTEL - SECOND-FLOOR MEZZANINE - DAY (WEDNESDAY, 2:25 PM)\n\n"
        "Afternoon light slants across marble café tables overlooking the Savannah River. Deputy "
        "Registrar Matthias Keller sets down his espresso cup briskly as Katarina stops squarely "
        "across his table with both palms open on the brass rail. "
        + sc(
            "M",
            "person_or_agent",
            "npc_matthias_keller",
            50,
            {
                "location": "river_street_hotel",
                "emotional": "crisp_bernese_procedural_gravity -> prickly_intellectual_alertness",
                "psychological_defense": "surgical_bernese_parity_rule_layered_with_full_critical_wit_intact",
            },
            "Katarina engaged foreign Geneva officer Matthias Keller openly on his Bernese statute pride and planted trg_keller_geneva_seal_ledger_parity",
        )
        + sc(
            "N",
            "rule_or_effect",
            "trg_keller_geneva_seal_ledger_parity",
            75,
            {
                "name": "Bernese Open-Record Parity Rule (Foreign Envoy Matthias Keller)",
                "activation_status": "active",
                "condition": "Whenever Dr. Dietrich Hofmann invokes Geneva Suspension Clause 14 prior to 5:15 PM Nov 25 to close Katarina Petrova's deposition early or suppress Vienna's Suite 402 papers, Deputy Registrar Matthias Keller's Bernese procedural honor compels him to halt the suspension stamp and demand full open-record reading of both sides of the reunited 1790 parchment plus Vienna's unredacted Suite 402 transmittal cover sheet.",
                "exceptions": [
                    "Exception 1 (Hostile Hierarchical Override): Freezes immediately under Swiss appellate deference if Dietrich Hofmann produces a wet-ink Geneva High Seat Seal counter-signed by Senior Assessor Henrik Lindholm",
                    "Exception 2 (Clean Release Switch): Dissolves permanently to zero with zero cognitive residue the instant Magistrate Beatrice Moreau strikes her brass chambers bell twice and cites 'Geneva Statute 1815, Article Four'",
                ],
                "hard_invariants": [
                    "Zero innocent Savannah mortals touched; strictly scoped to foreign Old-World Geneva tribunal officer Matthias Keller",
                    "Keller's Bernese legal intelligence, skepticism, and dignity remain 100% intact",
                    "Auto-expires at 5:15 PM UTC on Wednesday, Nov 25, 2026 regardless of firing",
                ],
                "intensity_driver": "peaks_at_450pm_clause_14_collision_and_clears_via_beatrice_bell",
                "cooldown_or_timer_hours": 2.83,
            },
            "Katarina planted surgical self-dissolving trg_keller_geneva_seal_ledger_parity strictly on foreign Geneva Deputy Registrar Matthias Keller",
            trigger_id="trg_keller_geneva_seal_ledger_parity",
            targets=["npc_matthias_keller"],
        )
        + "\n\nKELLER\n"
        "Approaching a presiding Geneva observer in a hotel café two hours before testimony is "
        "breathtakingly irregular, Frau Petrova. If you are about to slide me an envelope or recite "
        "a tragic Prague biography, save your breath. Bern trains its magistrates to read statutes, "
        "not theatrical charm.\n\n"
        "Katarina holds his cool blue eyes three quiet heartbeats without breaking posture or "
        "raising her voice. Keller blinks once, taps the missing staple hole on page two of his "
        "leather binder with a brisk fountain pen, and exhales sharply.\n\n"
        "KELLER\n"
        "Now that is an interesting point of law, Frau Petrova, even coming from an interested "
        "party. You are quite right about one thing: a Bernese jurist never stamps a permanent "
        "suspension off a half-clipped dossier. If Doctor Hofmann tries invoking Clause Fourteen at "
        "four-thirty to cut off open reading of both sides of that 1790 parchment or his own Suite "
        "Four Oh Two transmittal sheet, I will make him put every missing page on Beatrice Moreau's "
        "record myself.\n"
        "Naturally, if Vienna carries Senior Assessor Henrik Lindholm's own wet-ink High Seat seal, "
        "Swiss hierarchy binds my hand until Zurich confirms it. Short of Henrik's signature, nobody "
        "rushes my stamp. Now kindly leave my mezzanine before Doctor Hofmann accuses us both of "
        "ex parte impropriety.\n\n"
        "Down below the mahogany balustrade, Gabriel glances up calmly from a folded newspaper as "
        "Raymond Cleary finishes handing a quiet signed business-center receipt to the bell captain.\n\n"
        "RAYMOND\n"
        "Business-center ribbon lot number signed, dated, and witnessed under Georgia commercial "
        "notary seal, Miss Katarina. My old bell captain even kept the blank header test strip "
        "showing today's Savannah date line.\n\n"
        "GABRIEL\n"
        "Clean three-second lock, zero hotel clerks touched, and Raymond just walked out the lobby "
        "door holding the signed thermal-ribbon affidavit from River Street Hotel's business center. "
        "Two hours to four-thirty, Katarina. Let us get back to Helena's Bull Street studio and "
        "build your sworn binder before Hofmann catches wind of what Steiner gave us."
    )

    beat_84 = {
        "turn_metadata": {
            "beat_id": 84,
            "scene_title": "The Bernese Parity Rule",
            "location_id": "river_street_hotel",
            "in_world_timestamp": "2026-11-25T14:25:00Z",
            "in_world_day_label": "Wednesday, Nov 25, 2026 - 2:25 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 15 minutes",
            "calendar_check": "Advances monotonically +1h 15m from Beat 83 (13:10 -> 14:25 UTC, Wednesday Nov 25, 2026); 2 hours 50 minutes remain to 5:15 PM.",
            "why_cut_here": "Successfully plants New Trigger #1 (`trg_keller_geneva_seal_ledger_parity`) strictly on foreign Geneva operative Matthias Keller while Raymond secures the uncompelled hotel ribbon affidavit, advancing straight into Bull Street prep.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants a surgical open-record safeguard on foreign envoy Matthias Keller without stripping his dignity or touching Savannah mortals; Keller wants to preserve strict Swiss judicial independence.",
                    "what_if_they_fail": "Hofmann ambushes the 4:30 PM transcript with Clause 14 and shuts Celeste out before Helena can expose the forged thermal ribbon.",
                    "why_now": "Keller is alone on the mezzanine for fifteen minutes before meeting Hofmann prior to 4:30 PM.",
                },
                "value_charge_flip": "deposition_safeguard: vulnerable_to_clause_14_ambush -> armed_with_two_exception_bernese_parity_rule",
                "active_opposition_and_clock": "trg_celeste_geneva_ninety_day_reckoning (2h 50m to 5:15 PM), trg_vienna_directorate_audit_summons (16 days to Dec 11), trg_seven_house_discovery_paradox (25.95h / 48.0h), newly planted trg_keller_geneva_seal_ledger_parity (0.0h / 2.83h).",
                "someone_behaves_badly": "Matthias Keller brusquely orders Katarina off the hotel mezzanine for 'breathtakingly irregular' ex parte contact even as his Bernese pride locks onto the missing staple hole.",
            },
            "core_problem": "IS: Foreign envoy Matthias Keller's Bernese parity trigger carries a genuine Henrik Lindholm Override Exception (which Hofmann already holds in his pocket!); SHOULD: Katarina's team must have Helena's UV lamp, Raymond's hotel ribbon affidavit, and Beatrice's Statute 1815 release bell synced to the exact second.",
            "pressure_and_dilemma": "Katarina honored Beat 70's strict ethical rule (zero Savannah citizens touched, clean Beatrice release switch), yet Keller's Lindholm Exception guarantees a hair-trigger courtroom collision at 4:50 PM.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "339.08h / 720.0h elapsed. Still ticking toward Dec 11 Winter Conclave summons.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "2h 50m remaining until 5:15 PM suspension deadline. Open deposition begins in 2h 05m.",
                },
                {
                    "trigger_id": "trg_seven_house_discovery_paradox",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_dietrich_hofmann", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "25.95h / 48.0h elapsed. Hard invariant honored strictly: zero Savannah mortals compelled inside the 48-hour window.",
                },
                {
                    "trigger_id": "trg_keller_geneva_seal_ledger_parity",
                    "status": "active_latent",
                    "targets": ["npc_matthias_keller"],
                    "interaction_or_collision": "Newly planted (0.0h / 2.83h) strictly on foreign Geneva officer Matthias Keller; primed to collide live with Hofmann's Clause 14 motion and blank Lindholm stay at 4:50 PM.",
                },
            ],
            "who_knows_what": {
                "npc_matthias_keller": {
                    "knows": [
                        "Katarina Petrova confronted him openly on the mezzanine and left immediately when told",
                        "Page two of Dietrich Hofmann's morning binder shows a suspicious missing staple mark",
                    ],
                    "falsely_believes": ["His fierce insistence on inspecting both sides of the 1790 parchment and Suite 402's cover sheet is 100% pure Bernese appellate instinct"],
                    "hides": ["Prickly annoyance that a five-century fugitive spotted a staple gap in his dossier before he did"],
                    "must_not_know": ["Katarina just planted trg_keller_geneva_seal_ledger_parity with two explicit release and override clauses"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Katarina strictly targeted foreign Geneva operative Matthias Keller without touching a single Savannah mortal",
                        "Raymond Cleary secured the signed River Street Hotel business-center thermal-ribbon affidavit honestly",
                    ],
                    "falsely_believes": ["Their biggest friction today is purely beating Hofmann at 4:30 PM"],
                    "hides": ["Quiet watchful doubt about what Katarina plans to write into her Bull Street prep binder regarding Vienna"],
                    "must_not_know": ["Hofmann already succeeded in getting Vienna to revoke Lukas Steiner's diplomatic passport"],
                },
            },
            "cause_and_effect": "Katarina plants surgical self-dissolving trg_keller_geneva_seal_ledger_parity on foreign Geneva envoy Matthias Keller while Raymond secures the signed hotel thermal-ribbon affidavit -> Because two hours remain before 4:30 PM -> Katarina and Gabriel return to Helena's Bull Street studio to assemble the sworn testimony binder.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_matthias_keller",
                    "obvious_cliche_reaction": "Go glaze-eyed and agree robotically to everything Katarina asks.",
                    "original_chosen_reaction": "Scold Katarina briskly for ex parte impropriety, retain every shred of Bernese skepticism, and seamlessly rationalize open-record parity as his own strict Swiss duty while ordering her off his mezzanine.",
                    "new_light_reframe": "Showcases intellectual mind-control craft at HBO level: zero puppetry, intact pride, genuine two-way vulnerability via Lindholm's Exception 1.",
                    "voice_fingerprint_check": "Crisp, prickly, statute-minded Bernese jurist.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Leaving Keller's pride sharp and installing Beatrice's brass-bell release switch feels cleanly earned—no lingering predatory stain, zero Savannah citizens compromised.",
                    "whole_life_pressure": "Two hours and five minutes until she places her scarred palm on Beatrice's open notary book under her own true name.",
                    "sensory_perceptions": {
                        "sight": "Bright river glare catching the silver Geneva badge on Keller's charcoal coat.",
                        "hearing": "Soft scrape of Keller's fountain pen circling the missing staple hole on page two.",
                        "touch_and_kinesthetics": "Warm brass mezzanine rail beneath her steady fingers.",
                        "smell": "Roasted espresso and waxed mahogany.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Honoring Gabriel's Beat 70 kitchen-table pact never to touch an innocent Savannah mind again."],
                    "emotions": {
                        "surface_emotion": "velvet_surgical_poise",
                        "hidden_underlying_emotion": "quiet_pride_that_precision_beat_cruelty",
                    },
                    "needs": ["Prepare her sworn 4:30 PM binder at Bull Street studio alongside Helena and Gabriel"],
                    "intentions": "Await player move advancing to Bull Street restoration studio at 3:15 PM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_matthias_keller",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "trg_keller_geneva_seal_ledger_parity sits seamlessly fused with his own genuine Bernese distrust of incomplete exhibits.",
                    "whole_life_pressure": "Must change his damp dress collar before 4:30 PM chambers.",
                    "sensory_perceptions": {
                        "sight": "Tiny twin staple punctures along the upper left corner of Hofmann's Vienna brief.",
                        "hearing": "Katarina's calm, unhurried footsteps descending the marble staircase.",
                        "touch_and_kinesthetics": "Cool fountain pen barrel tapped lightly against his teeth.",
                        "smell": "Bitter espresso.",
                        "taste": "Dark roast coffee.",
                    },
                    "triggered_memories": ["Catching an omitted Zurich collateral annex during his very first appellate hearing in 2008."],
                    "emotions": {
                        "surface_emotion": "clipped_judicial_annoyance",
                        "hidden_underlying_emotion": "fierce_bernese_determination_not_to_be_used_by_vienna_or_savannah",
                    },
                    "needs": ["Verify both sides of Beatrice's 1790 ledger on live record at 4:30 PM"],
                    "intentions": "Finish his espresso and walk to River Street Exchange early to inspect Beatrice's chambers audio link.",
                    "internal_monologue": "Bold woman, walking straight up to my café table. Still, there is unmistakably a missing staple on Hofmann's page two, and nobody stamps a High Council suspension off a half-clipped file on my watch.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet warmth noting Katarina kept her Beat 70 word to the exact letter—zero Savannah locals touched, clean release switch built in.",
                    "whole_life_pressure": "Watching the lobby revolving doors for Dietrich Hofmann's silver-headed cane.",
                    "sensory_perceptions": {
                        "sight": "Raymond slipping the signed business-center thermal receipt neatly into his coat pocket.",
                        "hearing": "Katarina stepping smoothly down the marble stairs beside him.",
                        "touch_and_kinesthetics": "Warm brass watch fob tucked against his vest.",
                        "smell": "Coffee, rain-washed marble, and river air.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing on this exact marble floor in Beat 71 watching Raymond reclaim his hotel dignity."],
                    "emotions": {
                        "surface_emotion": "steady_partner_composure",
                        "hidden_underlying_emotion": "quiet_respect_tempered_by_watchfulness_over_her_vienna_plans",
                    },
                    "needs": ["Get back to Bull Street studio before 3:15 PM and review every page going into Beatrice's chambers"],
                    "intentions": "Walk beside Katarina up Whitaker Street toward Bull Street studio.",
                    "internal_monologue": "Clean move, zero innocent collateral, and Raymond has the hotel ribbon signed. Now let us see what she tries to slip past Helena back at Bull Street.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Craftsman precision keeps her nerves razor-steady preparing her UV lamp and 1790 chain-line plates.",
                    "whole_life_pressure": "Two hours until she sits front-row beside Margot Beauchamp facing Vienna's best archivist.",
                    "sensory_perceptions": {
                        "sight": "Fresh batteries clicking smoothly into her handheld ultraviolet conservation lamp.",
                        "hearing": "Marcel whistling softly while checking the courtyard bolt one-handed.",
                        "touch_and_kinesthetics": "Sapphire brooch cool against her collar.",
                        "smell": "Vervain tea and linseed oil.",
                        "taste": "Clean herb steam.",
                    },
                    "triggered_memories": ["Using this exact UV lamp in Beat 25 to uncover Viktor Novak's 1712 Prague co-signature."],
                    "emotions": {
                        "surface_emotion": "sharp_focused_resolve",
                        "hidden_underlying_emotion": "quiet_steel_ready_to_match_dietrich_hofmann_line_for_line",
                    },
                    "needs": ["Test the ultraviolet beam on a sample hotel thermal receipt before 4:30 PM"],
                    "intentions": "Lay out the deposition exhibits cleanly on her oak worktable awaiting Katarina and Gabriel.",
                    "internal_monologue": "If Dietrich Hofmann typed today's date onto a Swiss courtesy stay using a hotel thermal printer, my UV lamp will light that fresh ink up like neon in front of Matthias Keller.",
                    "offscreen_activity": "Inside her Bull Street restoration studio, Helena calibrates her handheld UV lamp on a fresh thermal sample receipt while Marcel stands guard over the courtyard.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_84_script},
        "player_handoff": {
            "active_dilemma": "Keller's Bernese parity safeguard is armed and Raymond holds the signed hotel thermal affidavit, yet back at Bull Street studio Katarina's protective instinct to hide Helena from Vienna's summons is about to collide head-on with Helena's sovereign courage.",
            "prompt": "Advancing fifty minutes to Wednesday 3:15 PM inside Helena's Bull Street restoration studio as you assemble your sworn testimony binder, how do you test the idea of keeping Helena behind Savannah's 1790 sanctuary border while you face Director Gruber alone?",
        },
    }

    return [
        (move_81, beat_81),
        (move_82, beat_82),
        (move_83, beat_83),
        (move_84, beat_84),
    ]


def _build_beats_85_to_88() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 85-88: Helena's sovereign clash ('no porcelain dolls') referencing Beat 1's brooch,
    Hofmann revoking Lukas Steiner's consular passport in the Exchange vestibule, Katarina testifying
    openly under her true name at 4:30 PM, and the live multi-trigger Clause 14 collision at 4:50 PM."""

    # =========================================================================
    # BEAT 85: Bull Street Studio - The 1919 Ledger and the Porcelain Doll
    # =========================================================================
    move_85 = (
        "Advancing fifty minutes to Wednesday afternoon at 3:15 PM inside Helena's Bull Street "
        "restoration studio beside Helena, Gabriel, and Marcel, I review Raymond's signed hotel "
        "thermal affidavit and Helena's ultraviolet test sheet beside my 1919 Haus Bruckner credit "
        "voucher. Sliding Margot's copy of Article Twelve's Advocate-Substitution line beside my "
        "leather deposition folder, I suggest evenly that once we save Celeste at five-fifteen, "
        "Helena stays safely behind Bull Street's ratified 1790 sanctuary line while I invoke "
        "Advocate standing and walk into Director Alois Gruber's Vienna summons alone."
    )

    beat_85_script = (
        "INT. HELENA'S BULL STREET ART RESTORATION STUDIO - DAY (WEDNESDAY, 3:15 PM)\n\n"
        "Ultraviolet test light clicks off cleanly over a sample hotel thermal slip. Helena sets "
        "the handheld lamp straight down on oak, lifts two fingers to the sapphire brooch pinned at "
        "her collar, and meets Katarina's eyes without blinking once. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            50,
            {
                "location": "savannah_art_restoration_studio",
                "emotional": "fearless_clear_eyed_composure -> fierce_sovereign_indignation",
                "knowledge_gained": "katarina_wants_to_use_article_twelve_advocate_clause_to_face_vienna_alone_without_her",
            },
            "Helena rejected Katarina's protective suggestion to shelter her behind Bull Street's border",
        )
        + "\n\nHELENA\n"
        "Look at this sapphire brooch on my lapel, Katarina. Twelve days ago on Forsyth balcony "
        "you wore my pin to hide behind my face while keeping me locked in the dark. Do not try "
        "putting on my grandmother's Eighth-Peer chair now so you can tuck me safely inside a "
        "velvet closet like a porcelain doll.\n"
        "Clarisse Bouchard did not sign equal sovereign standing beside Vienna's Seven Houses so "
        "her granddaughter could hide behind shutters while you play solitary martyr in Austria. "
        "And read Margot's translation again: solo Advocate substitution only holds under certified "
        "medical incapacity. If you walk into Alois Gruber's hall pretending I am too fragile to "
        "cross an ocean, Gruber throws you out on technical default and strips Bull Street anyway.\n\n"
        "GABRIEL\n"
        "Helena is dead right, Katarina, and not just on the Latin. Twelve nights ago over morning "
        "coffee we agreed to fight straight across the table instead of hiding solo exits inside "
        "leather folders. You do not get to spend five centuries perfecting self-sacrifice and call "
        "it protection.\n\n"
        "MARCEL\n"
        "Hate interrupting a family argument with seventy-five minutes left on Geneva's clock, "
        "ladies, especially with my left arm still trussed up from last week. Right now you both "
        "have an Austrian lawyer sitting three blocks down River Street waiting to bury Celeste at "
        "five-fifteen.\n"
        "Save the transatlantic travel debate until tonight, because Raymond just texted me from "
        "River Street Exchange. Dietrich Hofmann cornered Lukas Steiner right outside the marble "
        "vestibule two minutes ago with two Georgia harbor constables and a fresh Viennese fax.\n\n"
        "Helena slips her ultraviolet pocket lamp and Margot's Article Twelve plate briskly into "
        "her canvas portfolio, her chin still lifted straight at Katarina. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "savannah_art_restoration_studio",
                "emotional": "unhurried_equal_devotion_and_resolve -> sharp_candid_accountability",
                "knowledge_gained": "hofmann_intercepted_lukas_steiner_outside_river_street_exchange_vestibule",
            },
            "Gabriel backed Helena's sovereignty openly and pivoted fast to rescue Lukas Steiner at the Exchange",
        )
        + "\n\nHELENA\n"
        "This conversation is not finished, Katarina Petrova, not by a mile. Now grab your 1919 "
        "voucher and let us go pull Lukas Steiner out of Dietrich Hofmann's teeth before four-thirty."
    )

    beat_85 = {
        "turn_metadata": {
            "beat_id": 85,
            "scene_title": "The 1919 Ledger and the Porcelain Doll",
            "location_id": "savannah_art_restoration_studio",
            "in_world_timestamp": "2026-11-25T15:15:00Z",
            "in_world_day_label": "Wednesday, Nov 25, 2026 - 3:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "50 minutes",
            "calendar_check": "Advances monotonically +50 minutes from Beat 84 (14:25 -> 15:15 UTC, Wednesday Nov 25, 2026); 1 hour 15 minutes until 4:30 PM deposition.",
            "why_cut_here": "Lands Helena's fierce Beat 1 brooch callback rejecting Katarina's velvet-martyr reflex, then snaps directly into crisis as Raymond texts that Hofmann just cornered Lukas Steiner outside River Street Exchange.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants to shelter Helena safely in Savannah; Helena demands equal sovereign standing; Marcel wants them focused before Hofmann crushes Steiner outside the Exchange.",
                    "what_if_they_fail": "Hofmann arrests or disqualifies Lukas Steiner before 4:30 PM, erasing their thermal-ribbon witness.",
                    "why_now": "Raymond just texted that Hofmann cornered Steiner in the Exchange vestibule with harbor constables.",
                },
                "value_charge_flip": "coalition_harmony: united_front -> sharp_internal_trust_fracture_interrupted_by_hofmanns_strike",
                "active_opposition_and_clock": "trg_celeste_geneva_ninety_day_reckoning (2h 00m to 5:15 PM), trg_keller_geneva_seal_ledger_parity (0.83h / 2.83h), trg_vienna_directorate_audit_summons (16 days), trg_seven_house_discovery_paradox (26.78h / 48.0h).",
                "someone_behaves_badly": "Helena calls out Katarina's Beat 1 stolen-brooch disguise bluntly across the bench, and Gabriel sides squarely with Helena instead of smoothing over Katarina's protective habit.",
            },
            "core_problem": "IS: Centuries of solitary survivalism still tempt Katarina to protect loved ones by hiding them behind velvet curtains; SHOULD: Equal chosen family requires risking the truth together, starting with rescuing uncompelled ally Lukas Steiner right now.",
            "pressure_and_dilemma": "Katarina's protective instinct just bruised her hard-won trust with Helena and Gabriel—and there is zero time to mend it before Hofmann neutralizes Steiner outside Beatrice's courtroom.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "339.92h / 720.0h elapsed. Helena refuses to let Katarina invoke solo medical-incapacity substitution to shield her from Vienna.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "2h 00m left to 5:15 PM. Hofmann is now moving against Lukas Steiner before 4:30 PM.",
                },
                {
                    "trigger_id": "trg_seven_house_discovery_paradox",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_dietrich_hofmann", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "26.78h / 48.0h elapsed. Deposition opens in 75 minutes.",
                },
                {
                    "trigger_id": "trg_keller_geneva_seal_ledger_parity",
                    "status": "active_latent",
                    "targets": ["npc_matthias_keller"],
                    "interaction_or_collision": "0.83h / 2.83h elapsed. Armed on foreign envoy Keller for 4:30 PM.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "Katarina tried to steer her toward staying hidden behind Bull Street's border",
                        "Dietrich Hofmann just cornered Lukas Steiner outside River Street Exchange",
                    ],
                    "falsely_believes": ["Katarina dropped the solo-substitution idea the moment she called it out"],
                    "hides": ["Sharp hurt that Katarina still reflexively reaches for solitary martyrdom"],
                    "must_not_know": ["Katarina will still wrestle with drafting a private substitution note tonight after 5:15 PM"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Katarina floated a solo Vienna move and Helena shut it down cleanly",
                        "Hofmann intercepted Steiner at the Exchange with harbor constables",
                    ],
                    "falsely_believes": ["They can finish this honest talk safely tonight once Celeste's chair is secure"],
                    "hides": ["Fierce protective warmth for both women—refusing to let Katarina slip back into 1919 habits"],
                    "must_not_know": ["Director Gruber will bar him from Austria tomorrow"],
                },
                "npc_marcel": {
                    "knows": [
                        "Raymond texted that Hofmann cornered Steiner outside the Exchange with a Viennese fax",
                    ],
                    "falsely_believes": ["The argument between Katarina and Helena is strictly about who should fly to Austria to argue with merchant bankers"],
                    "hides": ["Dry amusement seeing Helena out-stubborn a woman who stared down Prague smugglers"],
                    "must_not_know": ["Vampires or immortal Seven Houses exist"],
                },
            },
            "cause_and_effect": "Katarina tests shelving Helena behind Bull Street's 1790 border -> Because Helena rejects being hidden like a porcelain doll and Gabriel backs her openly right as Raymond texts that Hofmann cornered Steiner -> Katarina, Helena, and Gabriel race straight to River Street Exchange's vestibule.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Agree gratefully to stay home safe while Katarina handles danger.",
                    "original_chosen_reaction": "Touch her Beat 1 sapphire brooch directly, dismantle Katarina's protective alibi on both emotional and legal grounds, and march straight out the door to rescue Steiner.",
                    "new_light_reframe": "Pays off Season 1 Beat 1 with razor-sharp character growth and sets up Act II's central trust arc.",
                    "voice_fingerprint_check": "Fierce, lucid, unintimidated Georgia craftswoman.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Helena's Beat 1 brooch sting lands deeper than silver—realizing how closely 'protecting someone in secret' resembles her old velvet manipulations.",
                    "whole_life_pressure": "Seventy-five minutes to 4:30 PM; Lukas Steiner is cornered by Hofmann right now.",
                    "sensory_perceptions": {
                        "sight": "Deep blue sapphire glinting crisp against Helena's collar beside the packed UV lamp.",
                        "hearing": "Marcel's heavy boots thudding softly as he locks the rear courtyard latch one-handed.",
                        "touch_and_kinesthetics": "Crisp leather strap of her deposition folder tight against her scarred left palm.",
                        "smell": "Vervain, wood polish, and damp November air.",
                        "taste": "Sharp dry air.",
                    },
                    "triggered_memories": ["Unpinning Helena's sapphire brooch on Beat 1 Forsyth balcony thinking disguises kept everybody safe."],
                    "emotions": {
                        "surface_emotion": "composed_stung_poise",
                        "hidden_underlying_emotion": "fierce_conflicted_love_torn_between_shielding_helena_and_honoring_her_as_an_equal",
                    },
                    "needs": ["Intercept Dietrich Hofmann in River Street Exchange vestibule before he disqualifies Lukas Steiner"],
                    "intentions": "Await player move advancing to River Street Exchange vestibule at 3:55 PM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Sovereign refusal to be treated as fragile burns clean and focused.",
                    "whole_life_pressure": "Needs to verify her UV lamp batteries stay bright for Beatrice's courtroom.",
                    "sensory_perceptions": {
                        "sight": "Gabriel meeting her gaze with quiet steady solidarity across the worktable.",
                        "hearing": "Rain tapping briskly on Bull Street skylights.",
                        "touch_and_kinesthetics": "Cool sapphire pin solid beneath her fingertips.",
                        "smell": "Linseed oil and vervain.",
                        "taste": "Clean tense air.",
                    },
                    "triggered_memories": ["Standing on Tybee dock refusing to hide behind anybody while holding her cold-wax negative."],
                    "emotions": {
                        "surface_emotion": "fierce_clear_eyed_command",
                        "hidden_underlying_emotion": "refusal_to_let_katarina_slip_back_into_dying_alone",
                    },
                    "needs": ["Keep Lukas Steiner free and testify cleanly beside Katarina at 4:30 PM"],
                    "intentions": "Lead the brisk walk down Bull Street to River Street Exchange.",
                    "internal_monologue": "She still thinks love means taking the bullet behind closed doors. Not on my watch, and not under Clarisse Bouchard's name.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Honoring Beat 62's honest-table promise feels steady and grounding even during sharp friction.",
                    "whole_life_pressure": "Watching the clock closely; 3:55 PM leaves barely thirty-five minutes before chambers open.",
                    "sensory_perceptions": {
                        "sight": "Katarina absorbing Helena's rebuke without a single venomous deflection.",
                        "hearing": "Marcel locking the studio gate cleanly behind them.",
                        "touch_and_kinesthetics": "Wool overcoat firm across his scarred ribs.",
                        "smell": "Rain and cedar.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Handing Katarina the solid brass Forsyth key in Beat 62 promising to argue straight instead of walking out."],
                    "emotions": {
                        "surface_emotion": "calm_candid_resolve",
                        "hidden_underlying_emotion": "quiet_pride_that_katarina_stayed_in_the_room_for_the_truth",
                    },
                    "needs": ["Back Raymond and Lukas Steiner at River Street Exchange vestibule"],
                    "intentions": "Match Katarina's stride down Bull Street.",
                    "internal_monologue": "Good. She did not flinch or spin a lie. Now let us see what kind of Viennese warrant Hofmann pulled on poor Lukas Steiner.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "Uncompelled Savannah composure keeps him standing calmly beside Lukas Steiner right in front of two puzzled harbor constables.",
                    "whole_life_pressure": "Keeping the signed River Street Hotel thermal affidavit dry inside his breast pocket.",
                    "sensory_perceptions": {
                        "sight": "Dietrich Hofmann holding a crimson-stamped Austrian consular revocation fax cleanly between gloved fingers.",
                        "hearing": "Heavy oak chambers doors opening behind them as Beatrice Moreau steps into the vestibule.",
                        "touch_and_kinesthetics": "Folded hotel receipt safe over his chest.",
                        "smell": "Wet marble and wool.",
                        "taste": "Cool mist.",
                    },
                    "triggered_memories": ["Standing on Beatrice's courtroom floor yesterday citing Savannah Folio 1790-VII."],
                    "emotions": {
                        "surface_emotion": "courteous_unflappable_poise",
                        "hidden_underlying_emotion": "dry_amusement_watching_georgia_constables_ignore_austrian_bluster",
                    },
                    "needs": ["Hold the vestibule calmly until Katarina, Helena, and Beatrice neutralize Hofmann's consular warrant"],
                    "intentions": "Keep Lukas Steiner strictly on municipal Georgia marble beside Beatrice Moreau's open doorway.",
                    "internal_monologue": "Two Chatham County constables who know Beatrice Moreau by first name versus one Austrian fax. Let Doctor Hofmann try.",
                    "offscreen_activity": "Inside River Street Exchange's marble vestibule, Raymond Cleary stands calmly beside uncompelled Lukas Steiner as Dietrich Hofmann serves Vienna's consular passport revocation in front of two Georgia harbor constables.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_85_script},
        "player_handoff": {
            "active_dilemma": "Helena rejected Katarina's solo-martyr proposal cold, and Hofmann has just cornered Lukas Steiner in River Street Exchange's vestibule with a Vienna consular passport revocation trying to taint the Suite 402 thermal evidence before 4:30 PM.",
            "prompt": "Advancing forty minutes to Wednesday 3:55 PM inside River Street Exchange's marble vestibule as Beatrice Moreau steps out beside Raymond and Lukas Steiner, how do you defeat Hofmann's consular-espionage motion cleanly under Georgia commercial law?",
        },
    }

    # =========================================================================
    # BEAT 86: River Street Exchange Vestibule - Hofmann's Counter-Check
    # =========================================================================
    move_86 = (
        "Advancing forty minutes to Wednesday afternoon at 3:55 PM inside River Street Exchange's "
        "marble vestibule alongside Helena and Gabriel, I step cleanly beside Raymond Cleary and "
        "Lukas Steiner without touching a single harbor constable. Facing Dr. Dietrich Hofmann's "
        "fresh Viennese consular passport revocation calmly in front of Magistrate Beatrice Moreau, "
        "I point out that a public Savannah hotel business-center print log signed by a Chatham "
        "County hotel clerk is Georgia commercial record, not Austrian diplomatic pouch property, "
        "and ask Beatrice to log Lukas Steiner as a protected material witness for our 4:30 PM bench."
    )

    beat_86_script = (
        "INT. RIVER STREET EXCHANGE - MARBLE VESTIBULE - DAY (WEDNESDAY, 3:55 PM)\n\n"
        "Rain mists through tall open archways as Dietrich Hofmann holds a crimson-stamped Vienna "
        "Chancery fax crisply beside two hesitant Georgia harbor constables. Lukas Steiner stands "
        "straight beside Raymond Cleary without stepping back an inch. "
        + sc(
            "M",
            "person_or_agent",
            "npc_lukas_steiner",
            50,
            {
                "location": "river_street_exchange",
                "emotional": "sober_unflinching_accountability -> quiet_unshakeable_dignity",
                "knowledge_gained": "vienna_chancery_revoked_his_diplomatic_passport_at_hofmanns_request",
                "social_relational": "logged_under_beatrice_moreau_georgia_material_witness_protection",
            },
            "Lukas Steiner refused to fold when Dietrich Hofmann served Vienna's consular passport revocation",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_dietrich_hofmann",
            25,
            {
                "location": "river_street_exchange",
                "emotional": "ice_calm_diplomatic_checkmate_pressure -> razor_polished_recalculation",
                "knowledge_gained": "raymond_cleary_holds_signed_georgia_hotel_business_center_print_affidavit",
            },
            "Hofmann saw his consular-theft disqualification counter-checked by Georgia commercial record law",
        )
        + "\n\nHOFMANN\n"
        "Pity, Lukas. Six years of exemplary service in Graz ended over three stolen hotel sheets. "
        "Magistrate Moreau, Vienna's Chancery revoked Herr Steiner's diplomatic passport at three "
        "o'clock sharp for unauthorized removal of consular correspondence. Enter one scrap from "
        "Suite Four Oh Two into your four-thirty transcript, and Vienna moves immediately to strike "
        "Frau Petrova's entire deposition as tainted diplomatic espionage.\n\n"
        "STEINER\n"
        "Then arrest me under Georgia law if you can, Doctor Hofmann, because I never touched your "
        "locked consular leather pouch. Those three sheets spooled out of River Street Hotel's "
        "public lobby business center on a commercial hotel folio paid by corporate card. Graz "
        "taught me the difference between state mail and a Georgia hotel receipt.\n\n"
        "RAYMOND\n"
        "And here is the River Street Hotel bell captain's notarized business-center print log "
        "confirming every timestamp as ordinary Chatham County commercial record, Magistrate Moreau. "
        "No diplomatic pouch, no theft, and zero Austrian jurisdiction over a Savannah hotel lobby.\n\n"
        "Beatrice Moreau reads Raymond's notarized hotel log calmly, then lowers her spectacles "
        "toward the two Georgia harbor constables.\n\n"
        "BEATRICE\n"
        "Constables, Vienna's foreign administrative fax carries zero arrest warrant in Chatham "
        "County Superior Jurisdiction. Thank you both for escorting Doctor Hofmann; you are dismissed "
        "back to the docks. Herr Lukas Steiner is hereby entered onto my docket as a protected "
        "material witness inside Georgia jurisdiction until this proceeding adjourns.\n\n"
        "HOFMANN\n"
        "Briskly played, Magistrate, and surprisingly sharp from a former concierge, Mister Cleary. "
        "Do keep your hotel printouts dry. At four-thirty sharp, Deputy Registrar Keller sits under "
        "Geneva High Council rules, not Chatham County hotel receipts, and Geneva Suspension Clause "
        "Fourteen requires only one wet-ink signature to close the floor.\n\n"
        "Hofmann inclines his silver-headed cane cleanly toward Katarina and strolls unhurriedly "
        "inside the oak courtroom doors. "
        + sc(
            "M",
            "person_or_agent",
            "npc_raymond_cleary",
            25,
            {
                "location": "river_street_exchange",
                "emotional": "dry_poised_mastery -> steady_vindicated_pride",
                "knowledge_gained": "beatrice_dismissed_hofmanns_consular_fax_and_protected_steiner_as_material_witness",
            },
            "Raymond Cleary cleanly answered Hofmann's patronizing remark with Chatham County commercial law",
        )
        + "\n\nHELENA\n"
        "He did not even blink when Beatrice threw out his consular warrant, Katarina. That means "
        "he is still holding Senior Assessor Lindholm's pre-signed courtesy stay right inside his "
        "breast pocket. Thirty-five minutes until four-thirty; let us take our seats."
    )

    beat_86 = {
        "turn_metadata": {
            "beat_id": 86,
            "scene_title": "Hofmann's Counter-Check on the Riverfront",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-11-25T15:55:00Z",
            "in_world_day_label": "Wednesday, Nov 25, 2026 - 3:55 PM",
        },
        "author_simulation": {
            "time_step_duration": "40 minutes",
            "calendar_check": "Advances monotonically +40 minutes from Beat 85 (15:15 -> 15:55 UTC, Wednesday Nov 25, 2026); 35 minutes until 4:30 PM deposition.",
            "why_cut_here": "Defeats Hofmann's consular-revocation ambush cleanly via Raymond's notarized hotel log and Beatrice's Georgia witness order, while Hofmann's calm exit confirms he is holding Lindholm's courtesy stay for 4:30 PM.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hofmann wants to disqualify Suite 402's printouts and neutralize Steiner; Katarina, Raymond, and Steiner want Beatrice to admit the hotel record under Georgia commercial law.",
                    "what_if_they_fail": "Steiner is barred from testifying and Hofmann uses Lindholm's hotel-printed stay unchallenged at 4:50 PM.",
                    "why_now": "Thirty-five minutes remain before Matthias Keller opens the live Geneva audio transcript.",
                },
                "value_charge_flip": "witness_admissibility: threatened_by_consular_revocation -> secured_under_georgia_material_witness_protection",
                "active_opposition_and_clock": "trg_celeste_geneva_ninety_day_reckoning (1h 20m to 5:15 PM), trg_keller_geneva_seal_ledger_parity (1.50h / 2.83h), trg_vienna_directorate_audit_summons (16 days), trg_seven_house_discovery_paradox (27.45h / 48.0h).",
                "someone_behaves_badly": "Dietrich Hofmann patronizes Raymond Cleary as 'a former concierge' while coolly ending Lukas Steiner's six-year Austrian diplomatic career on a marble hallway floor.",
            },
            "core_problem": "IS: Hofmann sacrificed Steiner's career cleanly and still holds Lindholm's wet-ink Geneva courtesy stay for 4:30 PM; SHOULD: Katarina must testify openly under her true legal name at 4:30 PM while springing Keller's parity rule and Beatrice's Statute 1815 bell cleanly.",
            "pressure_and_dilemma": "Steiner just lost his Austrian passport permanently for choosing truth—raising the real mortal cost of Savannah's fight right before the 4:30 PM gavel falls.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "340.58h / 720.0h elapsed. Vienna's Chancery already moved swiftly to revoke Steiner's passport.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "1h 20m remaining to 5:15 PM deadline. Deposition opens in 35 minutes.",
                },
                {
                    "trigger_id": "trg_seven_house_discovery_paradox",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_dietrich_hofmann", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "27.45h / 48.0h elapsed. Zero Savannah mortals compelled; hotel print log admitted purely on Georgia commercial record.",
                },
                {
                    "trigger_id": "trg_keller_geneva_seal_ledger_parity",
                    "status": "active_latent",
                    "targets": ["npc_matthias_keller"],
                    "interaction_or_collision": "1.50h / 2.83h elapsed. Hofmann explicitly foreshadowed invoking Clause 14 with one wet-ink Geneva signature.",
                },
            ],
            "who_knows_what": {
                "npc_lukas_steiner": {
                    "knows": [
                        "Vienna revoked his Austrian diplomatic passport permanently at 3:00 PM",
                        "Magistrate Beatrice Moreau logged him under Georgia material-witness protection",
                    ],
                    "falsely_believes": ["Exposing Hofmann's hotel-printed stay today will also clear his legal name back in Graz"],
                    "hides": ["Cold hollow weight realizing he cannot simply fly home to Graz next Friday"],
                    "must_not_know": ["Vampires or immortal Seven Houses exist behind Vienna's Directorate"],
                },
                "npc_dietrich_hofmann": {
                    "knows": [
                        "Beatrice admitted the River Street Hotel business-center print log under Georgia commercial law",
                        "Steiner is now legally protected inside Savannah",
                    ],
                    "falsely_believes": ["Henrik Lindholm's wet-ink Geneva courtesy stay will still freeze Matthias Keller past 5:15 PM regardless of Savannah's hotel logs"],
                    "hides": ["Cool admiration for Beatrice Moreau's surgical dismissal of his harbor constables"],
                    "must_not_know": ["Helena packed a handheld UV lamp capable of proving the stay's date line came off Suite 402's thermal ribbon today"],
                },
            },
            "cause_and_effect": "Raymond's notarized hotel log and Beatrice's Georgia witness order neutralize Hofmann's consular revocation against Lukas Steiner -> Because Hofmann still marches serenely inside carrying Lindholm's wet-ink stay -> Katarina's team files into Beatrice's chambers for the 4:30 PM open deposition.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lukas_steiner",
                    "obvious_cliche_reaction": "Break down weeping over losing his passport.",
                    "original_chosen_reaction": "Stand straight beside Raymond and cite the exact legal line between a diplomatic leather pouch and a commercial hotel receipt.",
                    "new_light_reframe": "Pays off Steiner's Graz appellate integrity with quiet prestige-drama gravitas.",
                    "voice_fingerprint_check": "Steady, formal, legally disciplined Austrian voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seeing Lukas Steiner pay for honesty with his Austrian passport cements her resolve to protect him cleanly once 5:15 PM passes.",
                    "whole_life_pressure": "Thirty-five minutes until open sworn deposition under her own real name.",
                    "sensory_perceptions": {
                        "sight": "Red Viennese wax fading across Hofmann's folded fax as the two constables walk back toward River Street.",
                        "hearing": "Soft rhythmic tap of Hofmann's silver-headed cane vanishing into the oak courtroom.",
                        "touch_and_kinesthetics": "Cold marble pillar beside her right shoulder.",
                        "smell": "Wet stone and sea wind.",
                        "taste": "Clean river mist.",
                    },
                    "triggered_memories": ["Watching Raymond Cleary tremble behind River Street Hotel's desk in Beat 6—now standing tall beside Steiner outwitting Vienna."],
                    "emotions": {
                        "surface_emotion": "ice_clear_poise",
                        "hidden_underlying_emotion": "fierce_respect_for_raymond_and_steiner_holding_the_line_without_magic",
                    },
                    "needs": ["Enter Beatrice's chambers at 4:30 PM and deliver unassailable open testimony under her true legal name"],
                    "intentions": "Await player move advancing to 4:30 PM open deposition.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet Savannah pride warms his chest answering Hofmann's 'former concierge' jab with airtight Chatham County paperwork.",
                    "whole_life_pressure": "Needs to text his mother that he will be late bringing over Thursday's pecan pie.",
                    "sensory_perceptions": {
                        "sight": "Beatrice Moreau's crisp approving nod over her reading spectacles.",
                        "hearing": "Harbor constables' boots receding smoothly down the stone steps.",
                        "touch_and_kinesthetics": "Warm wool coat dry over his ledger.",
                        "smell": "Rain and polished oak.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Calling his old bell captain in Beat 65 to catch Hofmann's 'Bruckner' registration."],
                    "emotions": {
                        "surface_emotion": "unflappable_southern_courtesy",
                        "hidden_underlying_emotion": "deep_satisfaction_standing_square_in_daylight",
                    },
                    "needs": ["Keep Lukas Steiner seated safely beside him in the public gallery at 4:30 PM"],
                    "intentions": "Escort Steiner calmly inside Beatrice's chambers.",
                    "internal_monologue": "Former concierge, indeed. Wait until Doctor Hofmann learns my bell captain also dated the thermal ribbon lot number.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_margot_beauchamp",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce local pride keeps her arriving ten minutes early to claim the front-row bench.",
                    "whole_life_pressure": "Left her assistant curator strict instructions on the north map case humidity gauge.",
                    "sensory_perceptions": {
                        "sight": "Brass wall clock above Beatrice's gavel ticking toward four o'clock.",
                        "hearing": "Courtroom audio technician testing the Geneva wire tone.",
                        "touch_and_kinesthetics": "Heavy leather portfolio holding Savannah's 1790 chain-of-custody ledger across her lap.",
                        "smell": "Oak polish and lavender sachet.",
                        "taste": "Mint lozenge.",
                    },
                    "triggered_memories": ["Testifying before Georgia's historic preservation board in 2016 and winning every line."],
                    "emotions": {
                        "surface_emotion": "crisp_prepared_authority",
                        "hidden_underlying_emotion": "protective_affection_for_helena_walking_into_this_storm",
                    },
                    "needs": ["Keep every 1790 Georgia document authenticated on open record"],
                    "intentions": "Hold front-row seats for Helena and Katarina.",
                    "internal_monologue": "Four-thirty sharp. Let that smooth Viennese banker try talking down to Savannah's archives in front of a Swiss magistrate.",
                    "offscreen_activity": "Inside Magistrate Beatrice Moreau's oak courtroom, Dr. Margot Beauchamp takes the front row early with her authenticated 1790 chain-of-custody ledger.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_86_script},
        "player_handoff": {
            "active_dilemma": "Lukas Steiner is protected under Georgia law and Raymond's hotel thermal log is admitted, yet Hofmann still holds Henrik Lindholm's wet-ink courtesy stay as the 4:30 PM Geneva audio bridge goes live.",
            "prompt": "Advancing thirty-five minutes to Wednesday 4:30 PM inside Beatrice Moreau's chambers with Lake Geneva listening live, how do you lay your scarred palm on the open notary book and deliver sworn testimony under your true legal name, Katarina Petrova?",
        },
    }

    # =========================================================================
    # BEAT 87: River Street Exchange - Sworn Under My Own Name
    # =========================================================================
    move_87 = (
        "Advancing thirty-five minutes to Wednesday afternoon at 4:30 PM inside Magistrate Beatrice "
        "Moreau's packed oak chambers with Lake Geneva's live audio-transcript light glowing green, "
        "I step forward beside Gabriel, Helena, and Margot Beauchamp and press my permanently "
        "silver-scarred left palm flat onto Beatrice's open 1790 notary book. Testifying openly "
        "under my true legal name, Katarina Petrova, without denying a single century, I affirm "
        "the 1714 Hradcany exoneration alongside Celeste, acknowledge my genuine October 1919 Haus "
        "Bruckner credit slip in New Orleans openly so Vienna cannot cry concealment, and testify "
        "that Clarisse Bouchard, dissident partner Heinrich Bruckner, and C. de Montclair chartered "
        "Savannah's Eighth Seat legally in 1790 thirty years before Celeste ever swore Geneva's oath."
    )

    beat_87_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - DAY (WEDNESDAY, 4:30 PM)\n\n"
        "A green transcript indicator glows beside Beatrice Moreau's brass chambers bell as Katarina "
        "sets her permanently silver-scarred left palm squarely onto the open 1790 notary book. "
        "Deputy Registrar Matthias Keller records every citation in crisp fountain pen while Dietrich "
        "Hofmann sits serene behind his silver-headed cane. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "river_street_exchange",
                "emotional": "unmasked_sovereign_belonging_at_home -> unbowed_public_record_candor",
                "knowledge_gained": "sworn_open_testimony_entered_on_live_geneva_wire_acknowledging_1919_slip_and_1790_split",
            },
            "Katarina Petrova testified openly under her true legal name on live Geneva transcript without aliases",
        )
        + "\n\nBEATRICE\n"
        "For Lake Geneva's live bench and Chatham County record at four-forty-seven: witness Katarina "
        "Petrova has testified openly under her sole legal name, acknowledged her October 1919 Haus "
        "Bruckner commercial voucher without evasion, and entered the complete 1714 Hradcany "
        "exoneration alongside Savannah's authenticated 1790 seven-star seam. Cross-examination "
        "belongs to Vienna, Doctor Hofmann. Twenty-eight minutes remain before five-fifteen.\n\n"
        "Dietrich Hofmann rises smoothly, offering Katarina a polished Austrian bow before pivoting "
        "straight toward Deputy Registrar Matthias Keller with ice-calm precision. "
        + sc(
            "M",
            "person_or_agent",
            "npc_dietrich_hofmann",
            50,
            {
                "emotional": "razor_polished_recalculation -> velvet_lethal_strike",
                "knowledge_gained": "katarina_admitted_1919_haus_bruckner_surety_and_tybee_records_on_sworn_open_transcript",
            },
            "Hofmann logged Katarina's 1919 sworn admission and immediately invoked Geneva Suspension Clause 14",
        )
        + "\n\nHOFMANN\n"
        "Admirable poise, Frau Petrova, and Vienna thanks you warmly for entering your 1919 Haus "
        "Bruckner surety onto permanent continental transcript. Unfortunately for Envoy de Montclair, "
        "candor does not cure statutory perjury.\n"
        "Deputy Registrar Keller, look at your nine-forty-five Geneva brief. Whether Savannah's "
        "charter was drafted in 1790 or yesterday, Celeste de Montclair swore exclusive allegiance to "
        "Geneva in 1820 while concealing a prior sovereign surety mark on American soil. Under "
        "Geneva Suspension Clause Fourteen, further cross-examination is legally moot. I move to "
        "close this transcript right now at four-forty-nine and execute provisional suspension.\n\n"
        "Across the silent oak bench, Keller's silver cuff gleams as he uncorks his brass Geneva "
        "suspension stamp. Helena leans forward slightly beside Margot Beauchamp, fingers resting "
        "lightly over her canvas portfolio clasp.\n\n"
        "HELENA\n"
        "Hold on, Herr Keller. Look at the back margin of Vienna's own 1790 page before you close "
        "this transcript. Doctor Hofmann just spent five minutes lecturing Lake Geneva about "
        "concealment while skipping the very Haus Bruckner co-signer who broke ranks in November 1790.\n\n"
        "GABRIEL\n"
        "Listen to the clock, Beatrice. He is not even answering Katarina's testimony about Haus "
        "Bruckner's own dissident partner in 1790. He wants Keller's brass stamp down before "
        "Steiner's unredacted transmittal sheet ever reaches Geneva's live microphone.\n\n"
        "KELLER\n"
        "Silence at counsel table, Mister Gabriel, and kindly keep your seat, Fraulein Helena. "
        "Doctor Hofmann has formally invoked Geneva Suspension Clause Fourteen at four-forty-nine. "
        "Let the record show my brass suspension stamp is poised."
    )

    beat_87 = {
        "turn_metadata": {
            "beat_id": 87,
            "scene_title": "Sworn Under My Own Name",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-11-25T16:30:00Z",
            "in_world_day_label": "Wednesday, Nov 25, 2026 - 4:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "35 minutes",
            "calendar_check": "Advances monotonically +35 minutes from Beat 86 (15:55 -> 16:30 UTC, Wednesday Nov 25, 2026); beat covers opening testimony through Hofmann's 4:49 PM Clause 14 motion (26 minutes to 5:15 PM).",
            "why_cut_here": "Cuts the exact second Hofmann invokes Geneva Suspension Clause 14 and Matthias Keller lifts his brass suspension stamp—priming Beat 88's live triple-trigger collision.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants her honest open testimony to save Celeste's Geneva seat; Hofmann wants Clause 14 to slam the transcript shut at 4:49 PM before his 1790 redaction hits Lake Geneva's microphone.",
                    "what_if_they_fail": "Keller stamps suspension right now and Celeste loses Geneva's western chair permanently.",
                    "why_now": "Keller just uncorked his brass Geneva suspension stamp on live continental wire.",
                },
                "value_charge_flip": "deposition_momentum: strong_open_testimony -> poised_brass_suspension_stamp",
                "active_opposition_and_clock": "trg_celeste_geneva_ninety_day_reckoning (26m to 5:15 PM), trg_keller_geneva_seal_ledger_parity (firing imminent), trg_seven_house_discovery_paradox (28.03h / 48.0h), trg_vienna_directorate_audit_summons (16 days).",
                "someone_behaves_badly": "Hofmann sweetly thanks Katarina for handing Vienna her sworn 1919 admission before moving instantly to gag the rest of the hearing under Clause 14.",
            },
            "core_problem": "IS: Katarina's honest testimony just armed Vienna with her 1919 record while Hofmann invokes Clause 14 to stamp Celeste out right now; SHOULD: trg_keller_geneva_seal_ledger_parity must fire cleanly right on Keller's poised hand, forcing Vienna's redactions onto open wire.",
            "pressure_and_dilemma": "Everything now rides on whether Keller's Bernese parity trigger holds—and how Savannah answers the Henrik Lindholm Override Exception sitting inside Hofmann's coat pocket.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "341.17h / 720.0h elapsed. Katarina's sworn testimony just placed her 1919 Haus Bruckner surety onto continental record.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "26 minutes left before 5:15 PM. Hofmann formally invoked Clause 14 to shut down Katarina's open testimony early.",
                },
                {
                    "trigger_id": "trg_seven_house_discovery_paradox",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_dietrich_hofmann", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "28.03h / 48.0h elapsed. Colliding head-on with Clause 14 over whether Vienna produced its complete unredacted 1790 record.",
                },
                {
                    "trigger_id": "trg_keller_geneva_seal_ledger_parity",
                    "status": "firing",
                    "targets": ["npc_matthias_keller"],
                    "interaction_or_collision": "2.08h / 2.83h elapsed. Exact activation condition ('Hofmann invokes Clause 14 prior to 5:15 PM to close the record early') just tripped live as Keller lifted his brass stamp.",
                },
            ],
            "who_knows_what": {
                "npc_matthias_keller": {
                    "knows": [
                        "Katarina Petrova testified openly under her true legal name without a single alias",
                        "Dietrich Hofmann just invoked Clause 14 to close the transcript before reading Vienna's reverse 1790 witness margin",
                    ],
                    "falsely_believes": ["The sharp sudden legal jolt halting his hand above the ink pad is purely his own Bernese disgust at Hofmann rushing a half-clipped file"],
                    "hides": ["Fierce Swiss annoyance catching Hofmann's exact maneuver to silence the microphone"],
                    "must_not_know": ["trg_keller_geneva_seal_ledger_parity just ignited inside his procedural pride"],
                },
                "npc_dietrich_hofmann": {
                    "knows": [
                        "Katarina's sworn open testimony formally admitted her 1919 Haus Bruckner surety on permanent continental record",
                        "Keller just uncorked his brass Geneva suspension stamp",
                    ],
                    "falsely_believes": ["Keller will stamp suspension cleanly inside ninety seconds"],
                    "hides": ["His left hand resting ready over Henrik Lindholm's pre-signed blank courtesy stay inside his breast pocket just in case"],
                    "must_not_know": ["Keller is about to halt mid-stamp and demand Vienna's unredacted Suite 402 transmittal sheet"],
                },
            },
            "cause_and_effect": "Katarina testifies openly under her true name -> Because Hofmann moves immediately under Geneva Suspension Clause 14 to close the record early -> Hofmann trips trg_keller_geneva_seal_ledger_parity live right as Matthias Keller lifts his brass stamp.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_dietrich_hofmann",
                    "obvious_cliche_reaction": "Shout furiously calling Katarina a liar during cross-examination.",
                    "original_chosen_reaction": "Bow with immaculate Viennese politeness, thank her warmly for putting her 1919 surety on permanent record, and surgically move to gag the hearing under Clause 14.",
                    "new_light_reframe": "Maintains Hofmann's chilling prestige-TV brilliance—even when Katarina speaks the truth, he harvests it cleanly.",
                    "voice_fingerprint_check": "Silk-smooth, lethal Viennese legal scholar.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Speaking her true name and her 1919 past openly on international record feels bracingly clean—no shadow left for Vienna to whisper about behind closed doors.",
                    "whole_life_pressure": "Twenty-six minutes left to 5:15 PM; Keller's brass stamp is hanging two inches above red ink.",
                    "sensory_perceptions": {
                        "sight": "Red ink pad gleaming right beneath Matthias Keller's steady Swiss wrist.",
                        "hearing": "Faint static hum of Lake Geneva's open clerk microphone.",
                        "touch_and_kinesthetics": "Warm rough rag paper of the 1790 notary book under her scarred left palm.",
                        "smell": "Beeswax, old leather, and rain-damp wool.",
                        "taste": "Dry electric air.",
                    },
                    "triggered_memories": ["Standing on Tybee stone in Beat 59 holding steady while Henrik Lindholm inspected genuine physical wax."],
                    "emotions": {
                        "surface_emotion": "unblinking_sovereign_calm",
                        "hidden_underlying_emotion": "coiled_precision_waiting_for_kellers_bernese_parity_rule_to_fire",
                    },
                    "needs": ["Watch Keller halt Clause 14 and force Hofmann to burn his blank Lindholm stay in open view"],
                    "intentions": "Await player move for Beat 88's live trigger collision.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_matthias_keller",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "trg_keller_geneva_seal_ledger_parity ignites seamlessly into his Bernese horror at an incomplete exhibit.",
                    "whole_life_pressure": "Geneva's stenographers are logging every pause live across the Atlantic.",
                    "sensory_perceptions": {
                        "sight": "Missing twin staple pinholes staring straight up from page two of Hofmann's binder.",
                        "hearing": "Beatrice Moreau's regulator clock ticking cleanly toward four-fifty.",
                        "touch_and_kinesthetics": "Heavy brass stamp stopping dead still two inches above the crimson pad.",
                        "smell": "Fountain ink and oak polish.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Swearing before the Bern bar never to seal a judgment off a clipped brief."],
                    "emotions": {
                        "surface_emotion": "sudden_glacial_swiss_severity",
                        "hidden_underlying_emotion": "sharp_indignation_at_hofmann_trying_to_rush_a_missing_staple_past_his_stamp",
                    },
                    "needs": ["Halt Clause 14 right now and demand Vienna produce its unredacted reverse margin and Suite 402 transmittal sheet"],
                    "intentions": "Set the brass stamp down unused and confront Dietrich Hofmann on live Geneva record.",
                    "internal_monologue": "Stop. He just tried to close the wire before reading the reverse of page two, right where my binder has a missing staple hole. Not on a Bernese docket.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Every nerve locked onto Hofmann's left breast pocket waiting for the forged thermal stay to appear.",
                    "whole_life_pressure": "Handheld UV lamp sits unlocked inside her canvas portfolio clasp.",
                    "sensory_perceptions": {
                        "sight": "Keller's wrist halting completely still above the red ink pad.",
                        "hearing": "Margot Beauchamp exhaling softly beside her.",
                        "touch_and_kinesthetics": "Cool metal cylinder of her UV lamp beneath her right fingertips.",
                        "smell": "Old vellum and rain.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Sliding her infrared print out at Beat 52 knowing physical craft beats aristocratic bluster."],
                    "emotions": {
                        "surface_emotion": "taut_watchful_focus",
                        "hidden_underlying_emotion": "fierce_readiness_to_light_up_hofmanns_hotel_ink_in_front_of_geneva",
                    },
                    "needs": ["Wait for Hofmann to drop Henrik Lindholm's courtesy stay so she can expose the thermal ribbon live"],
                    "intentions": "Keep her hand steady on her portfolio until the exact second Hofmann plays his card.",
                    "internal_monologue": "Wait for it. Keller just stopped. Pull out your hotel-printed Lindholm stay, Doctor Hofmann, and let Savannah's ultraviolet lamp do the talking.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries of aristocratic nerve hold motionless beside Lake Geneva's open clerk speaker.",
                    "whole_life_pressure": "10:49 PM Geneva time; High Council marshals stand already arrayed along the marble wall.",
                    "sensory_perceptions": {
                        "sight": "Henrik Lindholm leaning slightly forward beside the glowing Savannah wire speaker.",
                        "hearing": "Dietrich Hofmann invoking Clause 14 across the Atlantic.",
                        "touch_and_kinesthetics": "Cold marble rail beneath her black gloved palms.",
                        "smell": "Alpine winter stone and iris.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Standing on Tybee dock as Katarina took silver across her palm to save real proof."],
                    "emotions": {
                        "surface_emotion": "marble_still_poise",
                        "hidden_underlying_emotion": "razor_alertness_waiting_for_katarinas_counterstroke",
                    },
                    "needs": ["Hold Geneva's gallery silent while Katarina springs her Clause 14 counter-trap"],
                    "intentions": "Watch Henrik Lindholm's eyes closely as Savannah's audio crackles.",
                    "internal_monologue": "Come on, Katarina. You swore your real name and gave him 1919 straight across the nose. Spring whatever you left inside Matthias Keller before he drops that brass stamp.",
                    "offscreen_activity": "Inside Geneva's High Council marble gallery at 10:49 PM local time, Celeste listens live beside Henrik Lindholm as Hofmann invokes Clause 14 in Savannah.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_87_script},
        "player_handoff": {
            "active_dilemma": "Hofmann just invoked Geneva Suspension Clause 14 at 4:49 PM, tripping trg_keller_geneva_seal_ledger_parity right as Matthias Keller's brass stamp hovers over the red ink pad.",
            "prompt": "Holding steady at Wednesday 4:50 PM across Beatrice's oak bench as Keller's Bernese parity rule fires live, how do you press Vienna's redacted 1790 witness margin and force Hofmann to play his pre-signed Henrik Lindholm courtesy stay onto the open blotter?",
        },
    }

    # =========================================================================
    # BEAT 88: River Street Exchange - Clause Fourteen Collides With Bern
    # =========================================================================
    move_88 = (
        "Holding my ground cleanly at Wednesday 4:50 PM across Beatrice Moreau's oak blotter with "
        "twenty-five minutes left before five-fifteen, I do not shout or interrupt Deputy Registrar "
        "Matthias Keller as trg_keller_geneva_seal_ledger_parity halts his hand mid-air. Looking "
        "straight at Keller's clipped binder, I ask calmly on live Geneva transcript why page two "
        "of Vienna's nine-forty-five dossier bears two fresh staple pinholes where 'Heinrich "
        "Bruckner, Dissident Junior Partner' used to sit, pressing Dr. Dietrich Hofmann cleanly "
        "until he is forced to slide Henrik Lindholm's pre-signed courtesy stay straight onto "
        "open record."
    )

    beat_88_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - DAY (WEDNESDAY, 4:50 PM)\n\n"
        "Matthias Keller's brass stamp halts dead still two inches above the crimson pad. Slowly, "
        "deliberately, Keller sets the unused stamp aside on green blotter felt and turns ice-cold "
        "eyes squarely onto Dietrich Hofmann. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_keller_geneva_seal_ledger_parity",
            100,
            {
                "activation_status": "firing",
                "intensity_level": "firing_live_colliding_with_clause_14_and_exception_1_lindholm_override",
            },
            "trg_keller_geneva_seal_ledger_parity fired live halting Keller's suspension stamp, then collided head-on with Hofmann's Exception 1 Henrik Lindholm courtesy stay",
            trigger_id="trg_keller_geneva_seal_ledger_parity",
            targets=["npc_matthias_keller"],
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_matthias_keller",
            75,
            {
                "emotional": "prickly_intellectual_alertness -> outraged_bernese_rigor_frozen_by_lindholm_seal",
                "knowledge_gained": "hofmann_stripped_heinrich_bruckner_from_his_brief_yet_produced_wet_ink_lindholm_stay",
            },
            "Keller demanded full open inspection of Vienna's redacted 1790 line until Hofmann's wet-ink Lindholm seal triggered Exception 1",
        )
        + "\n\nKELLER\n"
        "Motion denied provisionally, Doctor Hofmann. Bern does not rubber-stamp a permanent High "
        "Council suspension off an altered exhibit with fresh staple holes on page two! Before my "
        "stamp touches ink, Magistrate Moreau will read both sides of the reunited 1790 parchment "
        "aloud into Lake Geneva's microphone, and you will place your complete, unredacted Suite "
        "Four Oh Two transmittal sheet right here on this bench.\n\n"
        "BEATRICE\n"
        "Reading the reverse witness margin of Vienna's own 1790 page onto live Geneva record: "
        "'Co-executed with Heinrich Bruckner, Dissident Junior Partner of Vienna, establishing "
        "neutral port arbitration prior to any Geneva oath.' That completely reframes Envoy de "
        "Montclair's 1790 mark, Herr Keller.\n\n"
        "Dietrich Hofmann does not raise his voice by a single decibel. Smiling like winter glass, "
        "he reaches calmly inside his tailored wool coat and slides a crisp folded cream vellum "
        "sheet straight across Beatrice's oak blotter right under Matthias Keller's spectacles. "
        + sc(
            "W",
            "object",
            "obj_hofmann_lindholm_stay",
            75,
            {
                "spatial_location": "river_street_exchange_magistrate_blotter",
                "physical_condition": "authentic_wet_ink_lindholm_geneva_courtesy_seal_bearing_freshly_typed_hotel_thermal_date_line",
                "ownership_possession": "laid_onto_open_record_by_dietrich_hofmann",
            },
            "Dietrich Hofmann laid Henrik Lindholm's pre-signed wet-ink Geneva courtesy stay onto Beatrice's blotter triggering Exception 1",
        )
        + "\n\nHOFMANN\n"
        "Admirable thoroughness, Herr Keller, though sadly outranked. Read the bottom right corner "
        "of this procedural stay before taking another word from Savannah. Wet-ink Geneva High Seat "
        "Seal, personally counter-signed by Senior Assessor Henrik Lindholm himself, staying all "
        "supplementary Savannah witness exhibits until Geneva convenes next week.\n"
        "Swiss hierarchical statute leaves you zero discretion over Henrik Lindholm's own wet ink, "
        "Deputy Registrar. Record closes at four-fifty-two, and Clause Fourteen strikes at five-fifteen.\n\n"
        "Keller's brisk Bernese spine goes utterly rigid staring at Henrik Lindholm's genuine wax "
        "seal. Slowly, his gloved fingers slide right back around the brass suspension stamp.\n\n"
        "KELLER\n"
        "That is Senior Assessor Lindholm's authentic personal wax and hand. Under Swiss appellate "
        "deference, I am legally barred from overriding his stay until Zurich verifies it tomorrow "
        "morning. I must suspend further exhibit entry now, Magistrate Moreau.\n\n"
        "HELENA\n"
        "Not before you look at the date line on that stay under my ultraviolet conservation lamp, "
        "Herr Keller! Beatrice, look at the fresh ribbon gloss right above Henrik Lindholm's wax!"
    )

    beat_88 = {
        "turn_metadata": {
            "beat_id": 88,
            "scene_title": "Clause Fourteen Collides With Bern",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-11-25T16:50:00Z",
            "in_world_day_label": "Wednesday, Nov 25, 2026 - 4:50 PM",
        },
        "author_simulation": {
            "time_step_duration": "20 minutes",
            "calendar_check": "Advances monotonically +20 minutes from Beat 87 (16:30 -> 16:50 UTC, Wednesday Nov 25, 2026); 25 minutes left to 5:15 PM (by beat exit 4:52 PM, 23 minutes left).",
            "why_cut_here": "Executes the full live triple-trigger collision (`trg_keller_geneva_seal_ledger_parity` firing -> Exception 1 Henrik Lindholm wet-ink stay locking Keller cold) and cuts the exact instant Helena aims her ultraviolet conservation lamp at the hotel-typed date line!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Beatrice want Keller to enter Vienna's redacted 1790 margin; Hofmann wants Lindholm's wet-ink stay to freeze Keller's hand via Swiss hierarchy; Helena wants Keller to inspect the forged thermal date line.",
                    "what_if_they_fail": "Keller closes the record at 4:52 PM and Celeste's Geneva voting seat falls dead at 5:15 PM.",
                    "why_now": "Keller's gloved fingers just closed back around the brass suspension stamp under Exception 1.",
                },
                "value_charge_flip": "courtroom_advantage: keller_parity_blocks_hofmann -> lindholm_override_freezes_keller_until_helenas_uv_lamp_strikes",
                "active_opposition_and_clock": "Three triggers colliding live simultaneously: trg_keller_geneva_seal_ledger_parity (firing -> blocked by Exception 1), trg_celeste_geneva_ninety_day_reckoning (23m to 5:15 PM), trg_seven_house_discovery_paradox (28.37h / 48.0h), plus trg_vienna_directorate_audit_summons (16 days).",
                "someone_behaves_badly": "Dietrich Hofmann smoothly drops a fraudulently dated courtesy stay bearing Henrik Lindholm's own wax seal straight onto Beatrice's bench without a shred of shame.",
            },
            "core_problem": "IS: Hofmann just tripped Exception 1 of trg_keller_geneva_seal_ledger_parity using Lindholm's authentic wet-ink seal, locking Keller back toward the suspension stamp; SHOULD: Helena's UV lamp plus Raymond's hotel ribbon affidavit and Beatrice's double brass bell (`Geneva Statute 1815, Article Four`) must dissolve the trigger cleanly so uncompelled Keller destroys Hofmann's fraud himself.",
            "pressure_and_dilemma": "Katarina must trust physical craft (Helena's UV lamp + Raymond's commercial hotel log) and a clean release of Keller's mind—zero forceful mind control—to win the final twenty minutes before 5:15 PM.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "341.50h / 720.0h elapsed. Beatrice just entered Heinrich Bruckner's 1790 dissident co-execution onto continental record.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "23 minutes left to 5:15 PM. Hofmann's blank Lindholm stay threatens to freeze the docket past deadline.",
                },
                {
                    "trigger_id": "trg_seven_house_discovery_paradox",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_dietrich_hofmann", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "28.37h / 48.0h elapsed. Colliding live with Clause 14 and Vienna's redacted transmittal file.",
                },
                {
                    "trigger_id": "trg_keller_geneva_seal_ledger_parity",
                    "status": "blocked_by_exception",
                    "targets": ["npc_matthias_keller"],
                    "interaction_or_collision": "Fired live halting Keller's stamp, then immediately blocked by Exception 1 when Hofmann produced Henrik Lindholm's wet-ink Geneva High Seat Seal—setting up Beatrice's Exception 2 clean release bell in Beat 89.",
                },
            ],
            "who_knows_what": {
                "npc_matthias_keller": {
                    "knows": [
                        "Vienna hid Heinrich Bruckner's 1790 dissident co-signature on page two",
                        "Dietrich Hofmann just produced Henrik Lindholm's authentic wet-ink personal seal on a procedural stay",
                    ],
                    "falsely_believes": ["The stay's typed date line was issued in Zurich before Hofmann boarded his flight"],
                    "hides": ["Bitter Swiss frustration feeling trapped by hierarchy while suspecting foul play"],
                    "must_not_know": ["trg_keller_geneva_seal_ledger_parity is currently paused by Exception 1 and about to dissolve cleanly via Beatrice's brass bell"],
                },
                "npc_dietrich_hofmann": {
                    "knows": [
                        "Henrik Lindholm's authentic wet-ink seal froze Matthias Keller instantly",
                        "Helena just aimed a handheld conservation lamp straight over the stay's typed date line",
                    ],
                    "falsely_believes": ["No Savannah artisan can prove a hotel thermal ribbon from Zurich office toner inside twenty minutes"],
                    "hides": ["The very first cool flicker of genuine alarm seeing Helena's ultraviolet beam strike his typed header"],
                    "must_not_know": ["Raymond Cleary already logged the exact River Street Hotel thermal ribbon lot number under notary seal"],
                },
            },
            "cause_and_effect": "Keller's Bernese parity trigger fires live forcing Beatrice to read Vienna's concealed 1790 margin onto Geneva wire -> Because Hofmann counters with Henrik Lindholm's wet-ink courtesy seal triggering Exception 1 -> Helena steps straight in with her ultraviolet conservation lamp to expose the hotel-typed date line.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_matthias_keller",
                    "obvious_cliche_reaction": "Ignore Lindholm's seal simply because Katarina compelled him.",
                    "original_chosen_reaction": "Respect Exception 1 strictly—freezing under genuine Swiss appellate deference the instant Lindholm's authentic wax appears, proving Katarina's hard rule invariants are truly binding.",
                    "new_light_reframe": "Makes the victory in Beat 89 earned strictly through craft, truth, and free will rather than unstoppable mind-control.",
                    "voice_fingerprint_check": "Clipped, dutiful, pained Bernese magistrate.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Exception 1 bite cleanly confirms exactly why leaving Helena's craft and Beatrice's law in charge beats brute mental dominance every single time.",
                    "whole_life_pressure": "Twenty-three minutes left until 5:15 PM; Beatrice's hand is already inching toward her brass chambers bell.",
                    "sensory_perceptions": {
                        "sight": "Violet-blue conservation light snapping cleanly across the cream vellum date line on Beatrice's blotter.",
                        "hearing": "Sharp intake of breath from Dr. Margot Beauchamp in the front row.",
                        "touch_and_kinesthetics": "Scarred left palm resting calm and flat along the mahogany rail.",
                        "smell": "Warm beeswax, old paper, and wet wool.",
                        "taste": "Clean tense air.",
                    },
                    "triggered_memories": ["Standing beside Raymond in Beat 74 waiting for Folio 1790-VII to snap Lukas Steiner free from Hofmann's Paragraph Sieben."],
                    "emotions": {
                        "surface_emotion": "cool_unhurried_precision",
                        "hidden_underlying_emotion": "fierce_pride_watching_helena_beat_vienna_with_light_and_truth",
                    },
                    "needs": ["Let Helena's UV scan and Raymond's hotel ribbon log expose the fraud while Beatrice strikes Exception 2's brass bell cleanly"],
                    "intentions": "Await player move for Beat 89's clean release and 5:11 PM certification.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_dietrich_hofmann",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "First tiny fracture in two centuries of polished composure as violet conservation light hits his hotel-printed thermal header.",
                    "whole_life_pressure": "Lake Geneva's live microphone is still green—Henrik Lindholm himself is listening across the ocean.",
                    "sensory_perceptions": {
                        "sight": "Fluorescent ribbon sheen flaring bright across today's Savannah date above Lindholm's aged wax.",
                        "hearing": "Beatrice Moreau setting her knuckles lightly beside her brass chambers bell.",
                        "touch_and_kinesthetics": "Silver cane head suddenly cool and slick beneath his gloved palm.",
                        "smell": "Old vellum and rain.",
                        "taste": "Dry metallic tension.",
                    },
                    "triggered_memories": ["Hearing Director Alois Gruber warn him never to underestimate a city whose artisans check their own ink."],
                    "emotions": {
                        "surface_emotion": "glacial_unblinking_composure",
                        "hidden_underlying_emotion": "sharp_startled_awareness_that_his_courtesy_stay_is_about_to_explode_live_in_front_of_henrik_lindholm",
                    },
                    "needs": ["Contain the damage to Clause 14 cleanly while keeping Katarina's sworn 1919 record intact for Director Gruber"],
                    "intentions": "Keep his face unreadable and prepare his fallback move onto Article Nine and Vienna's summons.",
                    "internal_monologue": "Ultraviolet conservation glass in a magistrate's courtroom. Brilliant girl. Fine, lose Clause Fourteen cleanly—Katarina Petrova already gave Director Gruber her sworn 1919 signature ten minutes ago.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Pure craftsman exhilaration watching fluorescent hotel thermal gloss betray Vienna's cleanest diplomat.",
                    "whole_life_pressure": "Keeping the violet beam angled at thirty degrees so Keller, Beatrice, and Margot all see the exact ink mismatch.",
                    "sensory_perceptions": {
                        "sight": "Bright blue-white fluorescence gleaming sharply over the fresh thermal date line while Lindholm's older wax stays dark.",
                        "hearing": "Lukas Steiner shifting forward from the gallery holding his matching Suite 402 spool.",
                        "touch_and_kinesthetics": "Warm aluminum cylinder of her UV lamp steady in her fingers.",
                        "smell": "Ink, beeswax, and damp wool.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Using this exact angle of UV light on Beat 25 to break Viktor Novak's secret wide open."],
                    "emotions": {
                        "surface_emotion": "fierce_lucid_triumph",
                        "hidden_underlying_emotion": "quiet_joy_saving_savannah_and_celeste_with_honest_restoration_science",
                    },
                    "needs": ["Match the thermal fluorescence directly to Raymond's notarized River Street Hotel ribbon log"],
                    "intentions": "Hold the lamp dead steady for Keller and Beatrice.",
                    "internal_monologue": "Fluorescent optical brightener from a Savannah hotel business center right above Swiss wax. Check and mate on Clause Fourteen, Doctor Hofmann.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henrik_lindholm",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Ice-cold Scandinavian judicial outrage rising rapidly beside Lake Geneva's open speaker.",
                    "whole_life_pressure": "10:52 PM in Geneva; thirty High Council peers are listening to Hofmann invoke his personal wax seal across the Atlantic.",
                    "sensory_perceptions": {
                        "sight": "Celeste turning one slow, devastating glance straight toward him beside the speaker grille.",
                        "hearing": "Dietrich Hofmann claiming Henrik personally signed a Savannah witness stay today.",
                        "touch_and_kinesthetics": "Knuckles resting flat and rigid against Geneva's marble desk.",
                        "smell": "Cold stone and parchment.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Signing two blank administrative courtesy stays for Zurich's clerks in October—never for Vienna to type in a Georgia hotel."],
                    "emotions": {
                        "surface_emotion": "austere_nordic_stillness",
                        "hidden_underlying_emotion": "blistering_fury_at_vienna_forging_a_date_above_his_own_signature",
                    },
                    "needs": ["Hear Matthias Keller verify Helena's ultraviolet test live on the wire"],
                    "intentions": "Stay silent until Savannah finishes reading the ribbon proof, then restore Celeste's chair with a vengeance.",
                    "internal_monologue": "I never signed a Savannah stay today. If that restorer's ultraviolet lamp proves Hofmann typed onto one of my Zurich courtesy blanks, Vienna will regret touching my seal.",
                    "offscreen_activity": "In Geneva's High Council gallery, Senior Assessor Henrik Lindholm listens in freezing anger as Dietrich Hofmann invokes a stay bearing his personal wax seal that Henrik never issued for Savannah.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_88_script},
        "player_handoff": {
            "active_dilemma": "Hofmann's wet-ink Lindholm courtesy stay triggered Exception 1 and froze Matthias Keller cold, yet Helena's ultraviolet lamp just lit up fresh hotel thermal gloss right across the typed date line.",
            "prompt": "Advancing twenty-one minutes through the decisive courtroom reckoning to Wednesday 5:11 PM (four minutes before 5:15 PM), how do you combine Helena's UV scan, Raymond's notarized hotel ribbon log, and Beatrice Moreau's Exception Two brass bell ('Geneva Statute 1815, Article Four') to dissolve Keller's trigger cleanly and save Celeste's Geneva seat?",
        },
    }

    return [
        (move_85, beat_85),
        (move_86, beat_86),
        (move_87, beat_87),
        (move_88, beat_88),
    ]


def _build_beats_89_to_92() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 89-92: Beat 89 clean Exception 2 release & 5:11 PM saving Celeste's Geneva seat;
    Beat 90 consensual adult sensual sequence #1 (50/50 soft-erotic prose + HBO fade-to-black into
    Thursday morning reckoning); Beat 91 Helena's sovereign stand at Bull Street; Beat 92 Whitaker
    Archive Safe-Conduct drafting & Celeste's Geneva warning."""

    # =========================================================================
    # BEAT 89: River Street Exchange - Geneva Statute 1815, Article Four
    # =========================================================================
    move_89 = (
        "Advancing twenty-one minutes through the decisive forensic reading to Wednesday evening at "
        "5:11 PM inside Magistrate Beatrice Moreau's chambers with four minutes left before five-fifteen, "
        "I keep my hands calmly visible beside the notary book while Helena's ultraviolet lamp, "
        "Raymond Cleary's notarized River Street Hotel thermal-ribbon log, and Lukas Steiner's "
        "Suite 402 spool lay bare Hofmann's forged date line right above Henrik Lindholm's courtesy "
        "wax. Nodding once to Beatrice Moreau to strike her brass chambers bell twice and invoke "
        "'Geneva Statute 1815, Article Four' cleanly dissolving trg_keller_geneva_seal_ledger_parity "
        "to zero, I leave Deputy Registrar Matthias Keller completely uncompelled to certify my "
        "sworn open deposition under my true legal name before sunset."
    )

    beat_89_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - EVENING (WEDNESDAY, 5:11 PM)\n\n"
        "Violet conservation light exposes bright optical thermal gloss across today's Savannah date "
        "line directly beside Raymond Cleary's notarized hotel ribbon log. Beatrice Moreau strikes "
        "her brass chambers bell twice, crisp iron chimes ringing across the silent hall. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_keller_geneva_seal_ledger_parity",
            100,
            {
                "activation_status": "expired",
                "intensity_level": "dissolved_cleanly_to_zero_via_exception_2_geneva_statute_1815_article_four",
            },
            "Beatrice Moreau rang her brass chambers bell twice citing Geneva Statute 1815, Article Four, dissolving trg_keller_geneva_seal_ledger_parity to zero with zero cognitive residue",
            trigger_id="trg_keller_geneva_seal_ledger_parity",
            targets=["npc_matthias_keller"],
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_matthias_keller",
            75,
            {
                "emotional": "outraged_bernese_rigor_frozen_by_lindholm_seal -> clear_headed_uncompelled_bernese_wrath",
                "psychological_defense": "compulsion_dissolved_cleanly_zero_residue_swiss_dignity_intact",
                "knowledge_gained": "hofmann_fraudulently_typed_savannah_hotel_date_onto_pre_signed_lindholm_courtesy_stay",
            },
            "Completely uncompelled, Matthias Keller voided Hofmann's fraudulent Clause 14 stay and certified Katarina Petrova's open deposition at 5:11 PM",
        )
        + "\n\nBEATRICE\n"
        "Under Geneva Statute 1815, Article Four, any contested courtesy stay bearing proven local "
        "alteration stands void on open record. Deputy Registrar Keller, your mind and docket are "
        "entirely your own. Four minutes remain until five-fifteen.\n\n"
        "Keller exhales once, sharp and crystalline, lifting his spectacles to glare straight down "
        "at the glowing thermal ribbon ink above Henrik Lindholm's stolen courtesy wax.\n\n"
        "KELLER\n"
        "You typed a Georgia hotel business-center date onto Senior Assessor Lindholm's Zurich "
        "courtesy blank, Doctor Hofmann? On live Geneva transcript?! Clause Fourteen is permanently "
        "dismissed for procedural fraud! At five-eleven sharp, I certify Katarina Petrova's sworn "
        "open-record deposition in full, complete with Heinrich Bruckner's 1790 dissident line and "
        "Doctor Beauchamp's municipal chain of custody!\n\n"
        "MARGOT\n"
        "And enter my front-row stamp beside Raymond Cleary's hotel ribbon log, Herr Keller, so "
        "nobody in Vienna claims Savannah failed to date its paperwork properly.\n\n"
        "Green lights flare across Beatrice's speaker grille as Lake Geneva's bench answers live, "
        "Celeste's cool aristocratic tone cutting straight through the static. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_celeste_geneva_ninety_day_reckoning",
            100,
            {
                "activation_status": "expired",
                "intensity_level": "satisfied_and_closed_via_katarina_petrova_open_sworn_deposition_at_511pm",
            },
            "Katarina Petrova's certified 5:11 PM open deposition permanently restored Celeste's Geneva voting seat and secured Geneva's diplomatic shield over Savannah",
            trigger_id="trg_celeste_geneva_ninety_day_reckoning",
            targets=["pc_katarina", "npc_celeste"],
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            75,
            {
                "emotional": "taut_surgical_focus -> glacial_vindicated_triumph",
                "social_relational": "geneva_voting_seat_permanently_restored_with_diplomatic_shield_over_savannah",
            },
            "Henrik Lindholm's Geneva bench permanently restored Celeste's seat and logged Geneva's diplomatic shield",
        )
        + "\n\nCELESTE (V.O.)\n"
        "Henrik Lindholm just hammered the High Council gavel, Beatrice. Provisional suspension "
        "vacated, my permanent Geneva seat restored, and Savannah enters Geneva's formal diplomatic "
        "shield at five-twelve! Well played under your real name, Katarina Petrova. Expect my wire "
        "tomorrow morning once Henrik collects his political pound of flesh.\n\n"
        "Dietrich Hofmann calmly folds his discredited stay without a ripple of embarrassment, "
        "resting both gloved palms serenely atop his silver-headed cane.\n\n"
        "HOFMANN\n"
        "Bravo indeed, Frau Petrova, and exquisite ultraviolet work, Fraulein Helena. You saved "
        "Geneva by four whole minutes. Yet do recall what your sworn five-eleven transcript just "
        "handed Director Alois Gruber permanently: your acknowledged 1919 Haus Bruckner surety and "
        "Mister Gabriel's prior Tybee blood-surety record.\n"
        "Article Nine's forty-eight-hour compact expires right here tomorrow at twelve-twenty-eight "
        "sharp. Bring your answer to Vienna's Winter Conclave summons, Fraulein Helena, because "
        "Director Gruber never plays only one board."
    )

    beat_89 = {
        "turn_metadata": {
            "beat_id": 89,
            "scene_title": "Geneva Statute 1815, Article Four",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-11-25T17:11:00Z",
            "in_world_day_label": "Wednesday, Nov 25, 2026 - 5:11 PM",
        },
        "author_simulation": {
            "time_step_duration": "21 minutes",
            "calendar_check": "Advances monotonically +21 minutes from Beat 88 (16:50 -> 17:11 UTC, Wednesday Nov 25, 2026); certifies deposition 4 minutes before the 5:15 PM cutoff.",
            "why_cut_here": "Pays off the entire 6-hour Geneva deposition sprint with clean dissolution of Keller's trigger, permanent restoration of Celeste's seat, and Hofmann's chilling reminder that Katarina's sworn record just armed Director Gruber for tomorrow's 12:28 PM Article Nine expiry.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Helena want uncompelled Keller to certify open testimony before 5:15 PM; Hofmann wants to salvage Director Gruber's long-game leverage from Katarina's sworn admissions.",
                    "what_if_they_fail": "Celeste's Geneva seat collapses at 5:15 PM.",
                    "why_now": "Four minutes remain on Clause 14's sunset clock.",
                },
                "value_charge_flip": "six_hour_geneva_crisis: imminent_collapse -> won_at_511pm_yet_arming_gruber_with_1919_and_tybee_records",
                "active_opposition_and_clock": "trg_keller_geneva_seal_ledger_parity EXPIRED CLEANLY; trg_celeste_geneva_ninety_day_reckoning SATISFIED & EXPIRED; trg_seven_house_discovery_paradox (19h 17m left to Thu 12:28 PM); trg_vienna_directorate_audit_summons (16 days to Dec 11).",
                "someone_behaves_badly": "Hofmann refuses to look humbled even caught forging a date above Henrik Lindholm's wax, smoothly turning Savannah's 5:11 PM triumph into tomorrow's Vienna invoice.",
            },
            "core_problem": "IS: Savannah just saved Celeste's Geneva seat cleanly without compelling a single Savannah citizen, yet Katarina's sworn testimony handed Alois Gruber permanent continental record of her 1919 surety and Gabriel's Beat 23 Tybee bond; SHOULD: Tonight Katarina and Gabriel must drop every remaining shield and confront tomorrow's 12:28 PM Vienna answer honestly.",
            "pressure_and_dilemma": "Classic HBO 'yes, and worse': Celeste's chair is saved and Keller leaves completely free, yet tomorrow at 12:28 PM Savannah must answer Director Gruber's summons on Helena.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "341.85h / 720.0h elapsed. Now sharpened by Katarina's sworn continental admission of 1919 Haus Bruckner surety.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "expired_explicitly",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "Satisfied and expired explicitly at 5:11 PM via Katarina Petrova's certified open-record deposition, restoring Celeste's permanent Geneva voting seat and activating Geneva's diplomatic shield over Savannah.",
                },
                {
                    "trigger_id": "trg_seven_house_discovery_paradox",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_dietrich_hofmann", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "28.72h / 48.0h elapsed (19h 17m remaining until Thursday 12:28 PM expiration).",
                },
                {
                    "trigger_id": "trg_keller_geneva_seal_ledger_parity",
                    "status": "expired_explicitly",
                    "targets": ["npc_matthias_keller"],
                    "interaction_or_collision": "Dissolved cleanly to zero with zero cognitive residue via Beatrice Moreau's Exception 2 double brass bell citing 'Geneva Statute 1815, Article Four'; uncompelled Keller then destroyed Hofmann's Clause 14 fraud by pure free will.",
                },
            ],
            "who_knows_what": {
                "npc_matthias_keller": {
                    "knows": [
                        "Dietrich Hofmann typed a Georgia hotel business-center date onto Henrik Lindholm's pre-signed Zurich courtesy blank",
                        "Katarina Petrova's sworn deposition is certified on Lake Geneva record restoring Celeste's permanent seat",
                    ],
                    "falsely_believes": ["His entire courtroom clarity today owed strictly to his Bernese training and Helena's UV lamp"],
                    "hides": ["Fierce satisfaction planning to witness Savannah's Article Twelve Safe-Conduct filing tomorrow morning"],
                    "must_not_know": ["trg_keller_geneva_seal_ledger_parity ever existed before Beatrice's brass bell dissolved it"],
                },
                "npc_dietrich_hofmann": {
                    "knows": [
                        "Clause 14 failed and Celeste's Geneva seat is permanently restored",
                        "Katarina Petrova's 5:11 PM transcript permanently entered her 1919 Haus Bruckner surety and Gabriel's Beat 23 Tybee bond onto open record",
                    ],
                    "falsely_believes": ["Savannah will fold or fracture tomorrow at 12:28 PM over Helena's Dec 11 Vienna summons"],
                    "hides": ["Quiet wire already scheduled tonight to send Katarina's full 5:11 PM transcript straight to Director Alois Gruber in Vienna"],
                    "must_not_know": ["Savannah already holds Clarisse Bouchard's complete 1790 Article Twelve demanding Hofmann surrender his own passport into Beatrice's escrow"],
                },
            },
            "cause_and_effect": "Helena's UV lamp and Raymond's notarized hotel log expose Hofmann's forged date line while Beatrice's Exception 2 brass bell cleanly dissolves Keller's trigger -> Because uncompelled Keller voids Clause 14 and certifies Katarina's open testimony at 5:11 PM -> Celeste's Geneva seat is permanently restored, yet Hofmann wires Katarina's sworn 1919 and Tybee admissions straight to Director Gruber ahead of tomorrow's 12:28 PM reckoning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_matthias_keller",
                    "obvious_cliche_reaction": "Apologize meekly to Katarina and become her sycophant.",
                    "original_chosen_reaction": "Explode with crisp, dignified Bernese indignation strictly over Vienna abusing Henrik Lindholm's Zurich seal and certify the deposition cleanly by statute.",
                    "new_light_reframe": "Proves Keller's freedom and dignity survived intact after clean Exception 2 release.",
                    "voice_fingerprint_check": "Outraged, clipped, principled Bernese appellate voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep clean exhaustion mingles with sharp awareness that Hofmann's calm smile about 1919 and Gabriel means tomorrow's board will cut closer than today's.",
                    "whole_life_pressure": "Five hours until night settles over Forsyth Square; nineteen hours until Article Nine expires at 12:28 PM tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Sunset gold hitting Beatrice's tall oak windows as Keller seals the green certification ribbon.",
                        "hearing": "Celeste's crisp victorious sign-off fading through the speaker grille.",
                        "touch_and_kinesthetics": "Warm scarred left palm lifting cleanly off the 1790 notary book.",
                        "smell": "Beeswax, damp wool, and harbor twilight.",
                        "taste": "Clean evening air.",
                    },
                    "triggered_memories": ["Standing on Tybee dock after dawn watching Kral chained—knowing victories in the Old World always wake the next ledger."],
                    "emotions": {
                        "surface_emotion": "composed_weary_triumph",
                        "hidden_underlying_emotion": "protective_ache_realizing_hofmann_just_put_both_helena_and_gabriel_in_grubers_sights",
                    },
                    "needs": ["Step home to Forsyth Square with Gabriel tonight with zero armor left between them"],
                    "intentions": "Await player move advancing to Forsyth Square parlor tonight.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Hofmann casually drop his Beat 23 Tybee blood-surety bond triggers zero panic—only steady protective iron and longing to hold Katarina in quiet lamplight.",
                    "whole_life_pressure": "Permanent silver rib scar aches mildly after six hours standing guard through damp weather.",
                    "sensory_perceptions": {
                        "sight": "Katarina standing unbowed in amber sunset light beside Helena and Margot.",
                        "hearing": "Beatrice Moreau's gavel striking cleanly to adjourn until Thursday twelve-twenty-eight.",
                        "touch_and_kinesthetics": "Warmth brushing Katarina's sleeve as he steps cleanly to her side.",
                        "smell": "Oak polish and river salt.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Stepping onto Beat 23's Tybee chalk line offering his immortal blood-surety without a second's regret."],
                    "emotions": {
                        "surface_emotion": "quiet_proud_steadiness",
                        "hidden_underlying_emotion": "deep_desire_for_one_unguarded_night_at_home_before_thursday_breaks",
                    },
                    "needs": ["Bring Katarina home to Forsyth Square tonight and keep her honest about Vienna tomorrow morning"],
                    "intentions": "Offer his arm cleanly as Beatrice adjourns chambers.",
                    "internal_monologue": "Four minutes to spare, zero Savannah citizens touched, and Celeste owes us a seat. Take her home to Forsyth Square tonight; tomorrow we answer Alois Gruber together.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Relieved Savannah pride reading Raymond's quick text from chambers confirming Clause 14 died cleanly.",
                    "whole_life_pressure": "Finishing hide glue on two walnut chair rungs one-handed before closing up Bay Street for the evening.",
                    "sensory_perceptions": {
                        "sight": "Raymond's short text lighting up his phone screen: '5:11 PM certified. Celeste safe. Tomorrow 12:28 PM.'",
                        "hearing": "Evening traffic humming softly along Bay Street cobbles.",
                        "touch_and_kinesthetics": "Canvas sling resting snug against his aching left collarbone.",
                        "smell": "Warm hide glue and cedar.",
                        "taste": "Cold coffee.",
                    },
                    "triggered_memories": ["Closing up his cellar in Beat 10 wondering if he would ever own his own mind again."],
                    "emotions": {
                        "surface_emotion": "dry_gruff_satisfaction",
                        "hidden_underlying_emotion": "genuine_quiet_affection_for_his_odd_savannah_crew",
                    },
                    "needs": ["Lock Bay Street tight and check in at Helena's Bull Street studio first thing Thursday morning"],
                    "intentions": "Wipe the glue brush clean and lock his cellar hatch.",
                    "internal_monologue": "Saved a Swiss countess with a Savannah UV lamp and a hotel receipt. Tomorrow we see what Austria tries next.",
                    "offscreen_activity": "At Bay Street antique cellar, Marcel receives Raymond's 5:12 PM confirmation text, finishes gluing his walnut chair one-handed, and locks up for the night.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_89_script},
        "player_handoff": {
            "active_dilemma": "You beat Clause 14 at 5:11 PM and restored Celeste's Geneva seat with zero Savannah mortals compelled, yet Hofmann's parting reminder about your 1919 surety and Helena's Vienna summons hangs over Forsyth Square tonight.",
            "prompt": "Advancing five hours into Wednesday night at 10:15 PM inside your quiet hearthlit Forsyth Square parlor with Gabriel, how do you share an unhurried, deeply consenting adult evening together before fading to black into Thursday morning at 6:45 AM when Gabriel discovers your quiet handwritten Article Twelve substitution draft?",
        },
    }

    # =========================================================================
    # BEAT 90: Forsyth Square Parlor - After Five-Fifteen (Consensual Adult Sequence #1)
    # =========================================================================
    move_90 = (
        "Advancing five hours to Wednesday night at 10:15 PM inside our hearthlit Forsyth Square "
        "parlor above the permanently bolted brass threshold screws, I set my empty leather "
        "deposition satchel aside and step cleanly into Gabriel's arms without a single velvet "
        "alibi left between us. Letting slow, unhurried kisses trace along jaw, throat, "
        "collarbone, and parted lips as warm hands caress waist, shoulders, and spine in quiet "
        "equal closeness and shared breath, I surrender every guard for the night before fading "
        "cleanly to black into Thursday morning at 6:45 AM as coffee steams beside the writing "
        "desk where Gabriel spots my early-morning handwritten Article Twelve solo-substitution "
        "draft resting next to our brass Forsyth house key."
    )

    beat_90_script = (
        "INT. FORSYTH SQUARE TOWNHOUSE PARLOR - NIGHT (WEDNESDAY, 10:15 PM)\n\n"
        "Oak firelight warms the bolted brass sill screws as Gabriel draws Katarina close, palms "
        "tracing slow along her waist, throat, and silk shoulders. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "location": "forsyth_parlor",
                "emotional": "sharp_candid_accountability -> deeply_anchored_hearthlit_devotion",
            },
            "Gabriel and Katarina shared deeply earned consenting adult intimacy in Forsyth parlor after winning the 5:15 PM Geneva crucible",
        )
        + "\n\nGABRIEL\n"
        "Four minutes to spare, zero Savannah citizens touched, and you stood on live continental "
        "wire speaking your own true name without blinking once. Let tonight stay completely ours, "
        "Katarina. Feel how steady your breath runs against my collarbone while my fingers trace "
        "the warm line along your spine and nape.\n"
        "No Viennese lawyers in this parlor, no clocks ticking on Beatrice's wall. Just your lips "
        "opening warm against mine, slow kisses moving down your neck and shoulder, your warm palms "
        "unbuttoning my linen collar over my pulse, and both of us still standing right here in the "
        "room we chose.\n\n"
        "Unhurried kisses deepen along jaw, collarbone, and mouth as warm hands caress gently in "
        "amber firelight.\n\n"
        "GABRIEL\n"
        "Stay right here against me in the firelight, love. Tomorrow belongs to Vienna; tonight "
        "belongs solely to us.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. FORSYTH SQUARE TOWNHOUSE PARLOR - MORNING (THURSDAY, 6:45 AM)\n\n"
        "Gabriel sets two steaming coffee mugs down beside his silver rib scar, his gaze stopping "
        "on a handwritten sheet beside the brass Forsyth key. "
        + sc(
            "W",
            "object",
            "obj_katarina_solo_substitution_draft",
            50,
            {
                "spatial_location": "forsyth_parlor_writing_desk_beside_brass_key",
                "physical_condition": "handwritten_article_twelve_solo_advocate_petition_offering_katarina_in_helenas_place",
                "ownership_possession": "discovered_by_gabriel_over_thursday_morning_coffee",
            },
            "Gabriel discovered Katarina's early-morning handwritten Article Twelve solo-substitution draft beside the Forsyth brass key",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "emotional": "deeply_anchored_hearthlit_devotion -> steady_unflinching_morning_candor",
                "knowledge_gained": "katarina_drafted_a_private_solo_vienna_substitution_petition_before_dawn",
            },
            "Gabriel honored his Beat 62 kitchen-table pact by challenging Katarina straight across morning coffee instead of walking out",
        )
        + "\n\nGABRIEL\n"
        "Morning, love. Coffee is black, just how you drink it. Now tell me straight across this "
        "table why an Article Twelve solo-substitution petition in your neat handwriting is sitting "
        "beside our brass house key at six-forty-five in the morning.\n"
        "I promised twelve nights ago I would never slam a door and walk out on you again, Katarina, "
        "so I am staying right in this chair while you answer me honestly. You won five-fifteen "
        "yesterday by stepping out of velvet secrecy into daylight. Do not wake up before dawn "
        "trying to trade your neck to Alois Gruber behind Helena's back.\n"
        "Five hours and forty-three minutes until twelve-twenty-eight sharp. Clarisse Bouchard left "
        "her seat to a living granddaughter with backbone, not to a ghost hiding behind velvet "
        "curtains. Fold that page in your coat, walk down to Bull Street with me right now, and "
        "lay it open on Helena's restoration bench where she can look you in the eye."
    )

    beat_90 = {
        "turn_metadata": {
            "beat_id": 90,
            "scene_title": "After Five-Fifteen",
            "location_id": "forsyth_parlor",
            "in_world_timestamp": "2026-11-26T06:45:00Z",
            "in_world_day_label": "Thursday, Nov 26, 2026 - 6:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 34 minutes",
            "calendar_check": "Advances monotonically +13h 34m from Beat 89 (Wed 17:11 -> Wed 22:15 hearth scene -> FADE OUT/FADE IN -> Thu 06:45 UTC, Nov 26, 2026); 5h 43m remain until 12:28 PM Article Nine expiry.",
            "why_cut_here": "Delivers earned Consensual Adult Sequence #1 (50% soft-erotic literary prose + 50% crisp HBO fade-to-black) cutting straight into Thursday morning's sharp moral reckoning over Katarina's secret solo-substitution draft.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gabriel wants Katarina to abandon solitary velvet martyrdom and lay her solo Vienna petition openly before Helena; Katarina wrestles with her centuries-old reflex to absorb danger alone.",
                    "what_if_they_fail": "Secretly filing solo substitution shatters her chosen family's trust and hands Alois Gruber an easy technical default against Bull Street.",
                    "why_now": "Only five hours and forty-three minutes remain before Article Nine expires at 12:28 PM.",
                },
                "value_charge_flip": "relational_openness: deeply_earned_night_parity -> dawn_secrecy_caught_and_challenged_honestly",
                "active_opposition_and_clock": "trg_seven_house_discovery_paradox (42.28h / 48.0h; 5h 43m to Thu 12:28 PM expiry), trg_vienna_directorate_audit_summons (15 days to Dec 11).",
                "someone_behaves_badly": "Katarina's old protective instinct slipped out before dawn onto a secret solo petition, and Gabriel refuses to look away over coffee.",
            },
            "core_problem": "IS: Even after burning every escape passport, Katarina's deepest surviving habit is taking the blow alone in secret to spare people she loves; SHOULD: Real belonging means placing that draft openly on Helena's Bull Street bench and letting Helena choose beside her.",
            "pressure_and_dilemma": "Honesty risks watching a twenty-six-year-old mortal walk straight toward Vienna's Winter Conclave; secrecy destroys the exact unmasked partnership that saved Savannah twice.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "355.42h / 720.0h elapsed (15 days remaining to Dec 11). Katarina's pre-dawn solo-substitution draft directly tests whether Savannah answers Vienna together or fractured.",
                },
                {
                    "trigger_id": "trg_seven_house_discovery_paradox",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_dietrich_hofmann", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "42.28h / 48.0h elapsed. Expires at 12:28 PM today (5h 43m left), forcing Savannah's formal Article Twelve response.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Katarina wrote a private Article Twelve solo-substitution petition before dawn offering herself to Vienna in Helena's stead",
                        "5 hours and 43 minutes remain before Article Nine expires at 12:28 PM",
                    ],
                    "falsely_believes": ["If Helena and Katarina agree to face Vienna together, he will naturally board the plane right beside them"],
                    "hides": ["Quiet tenderness beneath his firmness—loving how fiercely she tries to guard Helena even when her method is wrong"],
                    "must_not_know": ["Director Gruber is already drafting an Emergency Quorum decree barring Gabriel from Austrian customs under his Beat 23 Tybee blood-surety"],
                },
            },
            "cause_and_effect": "After an unguarded consenting night celebrating their 5:11 PM Geneva win, Katarina's protective habit surfaces before dawn in a solo Vienna substitution draft -> Because Gabriel honors Beat 62's kitchen-table promise and challenges her straight over coffee -> Katarina carries the draft openly to Helena's Bull Street studio.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Explode in melodramatic betrayal or storm out of the townhouse.",
                    "original_chosen_reaction": "Pour her black coffee calmly, honor his Beat 62 promise not to walk out, and press her with steady equal dignity to take that sheet straight onto Helena's worktable.",
                    "new_light_reframe": "Deepens their adult partnership and illustrates genuine unmasked love versus old survivalist secrecy.",
                    "voice_fingerprint_check": "Warm, direct, Southern-cadenced adult devotion.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Being caught by Gabriel without venom or theatrics strips away the last shred of justification for solitary martyrdom.",
                    "whole_life_pressure": "Five hours and forty-three minutes until Article Nine closes at 12:28 PM.",
                    "sensory_perceptions": {
                        "sight": "Morning sun hitting the solid brass Forsyth key beside her neat fountain-pen script.",
                        "hearing": "Soft clink of ceramic coffee cups across oak.",
                        "touch_and_kinesthetics": "Lingering warmth of last night's closeness giving way to crisp morning clarity.",
                        "smell": "Fresh dark roast coffee and old oak hearth ash.",
                        "taste": "Rich black coffee.",
                    },
                    "triggered_memories": ["Leaving her 1919 letter under Gabriel's New Orleans door in silence—versus standing face to face over coffee in daylight now."],
                    "emotions": {
                        "surface_emotion": "quiet_unshielded_recognition",
                        "hidden_underlying_emotion": "deep_relief_that_gabriel_held_the_line_against_her_oldest_ghost",
                    },
                    "needs": ["Walk openly to Helena's Bull Street studio and lay the handwritten draft straight on her oak bench"],
                    "intentions": "Await player move advancing to Bull Street restoration studio at 8:30 AM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep settled love makes confronting her old reflex calm instead of bitter.",
                    "whole_life_pressure": "Pale silver rib scar catches morning light under his unbuttoned collar.",
                    "sensory_perceptions": {
                        "sight": "Katarina's steady eyes absorbing his challenge without reaching for a single polished excuse.",
                        "hearing": "Morning mockingbirds singing out over Forsyth Park oaks.",
                        "touch_and_kinesthetics": "Warm ceramic mug steady in his palms.",
                        "smell": "Fresh coffee and lingering hearth smoke.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Giving Katarina the solid brass Forsyth key in Beat 62 so neither of them ever left rooms in the dark again."],
                    "emotions": {
                        "surface_emotion": "calm_unyielding_honesty",
                        "hidden_underlying_emotion": "quiet_fierce_gratitude_seeing_her_choose_trust_over_velvet_secrecy",
                    },
                    "needs": ["Walk beside Katarina down to Bull Street so Helena, Marcel, Raymond, and Steiner build their 12:28 PM compact openly"],
                    "intentions": "Finish his coffee and shrug on his coat beside her.",
                    "internal_monologue": "She did not hide the page when I walked in. She left it right beside the brass key. That means part of her already knew she wanted to be stopped.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp sovereign focus reviewing Margot's 1790 Article Twelve photocopy over morning vervain tea.",
                    "whole_life_pressure": "Lukas Steiner and Raymond Cleary just arrived with fresh notebooks to draft Savannah's Safe-Conduct terms before noon.",
                    "sensory_perceptions": {
                        "sight": "Clarisse Bouchard's bold 1790 handwriting under morning Bull Street light.",
                        "hearing": "Marcel unlocking the studio street gate one-handed.",
                        "touch_and_kinesthetics": "Warm vervain cup steady against her fingers.",
                        "smell": "Vervain steam, varnish, and crisp November air.",
                        "taste": "Clean herb tea.",
                    },
                    "triggered_memories": ["Swearing beside Clarisse Bouchard's copper plate never to hide from Vienna."],
                    "emotions": {
                        "surface_emotion": "clear_headed_resolve",
                        "hidden_underlying_emotion": "curiosity_about_what_katarina_decided_overnight",
                    },
                    "needs": ["Lock down Article Twelve Safe-Conduct terms demanding Hofmann's passport before 12:28 PM"],
                    "intentions": "Spread Margot's plates across her worktable for Katarina and Gabriel.",
                    "internal_monologue": "Twelve-twenty-eight is less than four hours away. If Dietrich Hofmann wants Clarisse Bouchard's Eighth Peer in Vienna, he is putting his own passport into Beatrice's safe first.",
                    "offscreen_activity": "At her Bull Street restoration studio, Helena reviews Margot Beauchamp's Article Twelve Safe-Conduct plates with Marcel, Raymond Cleary, and uncompelled Lukas Steiner.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_90_script},
        "player_handoff": {
            "active_dilemma": "Over Thursday morning coffee, Gabriel caught your pre-dawn solo Vienna substitution draft beside the brass Forsyth key and held you straight to your Beat 62 promise of radical honesty.",
            "prompt": "Advancing one hour and forty-five minutes to Thursday 8:30 AM inside Helena's sunlit Bull Street studio alongside Gabriel, Marcel, Raymond, and uncompelled Lukas Steiner, how do you lay your handwritten draft openly onto Helena's conservation bench and forge an equal Article Twelve compact?",
        },
    }

    # =========================================================================
    # BEAT 91: Bull Street Studio - No Porcelain Dolls on Bull Street
    # =========================================================================
    move_91 = (
        "Advancing one hour and forty-five minutes to Thursday morning at 8:30 AM inside Helena's "
        "sunlit Bull Street studio beside Gabriel, Marcel, Raymond Cleary, and uncompelled Lukas "
        "Steiner, I choose complete candor over centuries of velvet habit. Unfolding my pre-dawn "
        "handwritten Article Twelve solo-substitution draft cleanly onto Helena's oak conservation "
        "bench beside her sapphire brooch and Margot's photocopy, I admit plainly that my first "
        "instinct at sunrise was still trying to keep her out of Vienna's reach alone, and ask "
        "Helena as an equal sovereign peer what terms she wants sealed on Beatrice's blotter at "
        "twelve-twenty-eight."
    )

    beat_91_script = (
        "INT. HELENA'S BULL STREET ART RESTORATION STUDIO - DAY (THURSDAY, 8:30 AM)\n\n"
        "Morning light hits gold-leaf trays as Katarina lays her folded solo-substitution draft "
        "openly onto Helena's oak bench. Helena reads six lines in crisp silence, looks straight up "
        "at Katarina, and slides the handwritten sheet smoothly back across the grain. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            75,
            {
                "emotional": "fierce_sovereign_indignation -> grounded_unshakeable_sovereign_equality",
                "knowledge_gained": "katarina_confessed_her_pre_dawn_solo_draft_openly_instead_of_filing_it_in_secret",
                "social_relational": "forged_equal_eighth_peer_and_sworn_advocate_partnership_for_vienna",
            },
            "Helena honored Katarina's radical honesty and formally claimed equal Eighth-Peer standing with Katarina as sworn Advocate",
        )
        + "\n\nHELENA\n"
        "Thank you for putting that on my bench instead of filing it behind my back, Katarina. That "
        "took more spine than staring down Dietrich Hofmann yesterday. Now listen to my answer: "
        "burn that solo petition.\n"
        "Clarisse Bouchard did not carve an Eighth Sovereign Seat out of Haus Bruckner so her "
        "granddaughter could sit wrapped in tissue paper on Bull Street while you trade yourself to "
        "Alois Gruber alone. I am answering Vienna's Winter Conclave summons under my own name as "
        "Eighth Peer, and I am naming you right beside me as my sworn Continental Legal Advocate.\n\n"
        "STEINER\n"
        "And under Clarisse Bouchard's complete 1790 Article Twelve text, co-appearance activates "
        "Vienna's heaviest statutory lock. Read clause four, Miss Helena: the moment you formally "
        "accept the summons alongside your sworn Advocate, Haus Bruckner must surrender its Senior "
        "Envoy, Dr. Dietrich Hofmann himself, plus its Atlantic shipping collateral bonds into "
        "Magistrate Moreau's Savannah escrow until you both step safely back onto Georgia soil.\n\n"
        "MARCEL\n"
        "Hold everything. You are telling me Vienna's own 1790 charter makes Dietrich Hofmann hand "
        "over his diplomatic passport and sit right here under Beatrice Moreau's thumb while "
        "Helena and Katarina handle Austria? Suddenly my aching shoulder feels fifty percent better.\n\n"
        "RAYMOND\n"
        "Not only that, Mister Marcel. If Vienna attempts detention, coercion, or any breach of "
        "safe-conduct on Austrian soil, Haus Bruckner forfeits those Atlantic collateral bonds "
        "straight to Magnolia Vault and loses its Geneva voting proxy permanently. Lukas and I "
        "stayed up until midnight cross-checking the exact Latin clauses.\n\n"
        "GABRIEL\n"
        "Wait a second. That puts Hofmann right inside Savannah as living collateral, which means "
        "Beatrice and Deputy Registrar Keller need to certify our Article Twelve bond at Whitaker "
        "Archive before twelve-twenty-eight. Let us walk over to Margot Beauchamp now; Beatrice "
        "texted that Celeste is calling from Geneva at ten-forty."
    )

    beat_91 = {
        "turn_metadata": {
            "beat_id": 91,
            "scene_title": "No Porcelain Dolls on Bull Street",
            "location_id": "savannah_art_restoration_studio",
            "in_world_timestamp": "2026-11-26T08:30:00Z",
            "in_world_day_label": "Thursday, Nov 26, 2026 - 8:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 45 minutes",
            "calendar_check": "Advances monotonically +1h 45m from Beat 90 (06:45 -> 08:30 UTC, Thursday Nov 26, 2026); 3h 58m remain until 12:28 PM Article Nine expiry.",
            "why_cut_here": "Resolves the Katarina-Helena trust fracture cleanly through radical honesty, locks in Helena's sovereign decision to face Vienna as Eighth Peer with Katarina as sworn Advocate, and pivots to Whitaker Archive for Safe-Conduct certification and Celeste's 10:40 AM Geneva call.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants honest alignment with Helena; Helena claims equal Eighth-Peer agency naming Katarina as sworn Advocate; Steiner and Raymond arm them with Article Twelve's Safe-Conduct Surety lock.",
                    "what_if_they_fail": "Article Nine expires at 12:28 PM without a reciprocal Vienna collateral bond, leaving Helena unprotected.",
                    "why_now": "Less than four hours remain before Beatrice convenes the 12:28 PM Article Nine closing bench.",
                },
                "value_charge_flip": "partnership_trust: fractured_by_martyrdom_habit -> forged_into_equal_eighth_peer_advocate_pact",
                "active_opposition_and_clock": "trg_seven_house_discovery_paradox (44.03h / 48.0h; 3h 58m left), trg_vienna_directorate_audit_summons (15 days to Dec 11).",
                "someone_behaves_badly": "Marcel cracks darkly that seeing Dietrich Hofmann locked under Beatrice's thumb makes his permanently sprained shoulder feel fifty percent better.",
            },
            "core_problem": "IS: Facing Vienna's Seven Houses carries real peril across an ocean; SHOULD: Chosen peers share risk openly and bind Haus Bruckner under its own 1790 Safe-Conduct Surety before anyone boards a plane.",
            "pressure_and_dilemma": "Forcing Dietrich Hofmann to surrender his passport inside Savannah looks like a masterstroke—yet nobody in Bull Street studio yet knows what counterstroke Director Alois Gruber already wired from Vienna.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "357.17h / 720.0h elapsed. Helena formally elects personal Eighth-Peer appearance with Katarina as sworn Advocate under Article Twelve Safe-Conduct Reciprocity.",
                },
                {
                    "trigger_id": "trg_seven_house_discovery_paradox",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_dietrich_hofmann", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "44.03h / 48.0h elapsed (3h 58m left to 12:28 PM expiry). Zero Savannah mortals compelled.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "Katarina chose honesty by bringing her solo-substitution draft openly to Bull Street",
                        "1790 Article Twelve compels Dietrich Hofmann and Haus Bruckner's Atlantic bonds into Beatrice's Savannah escrow upon formal co-appearance",
                    ],
                    "falsely_believes": ["They still have fifteen full days until December 11 to prepare for Vienna alongside Gabriel"],
                    "hides": ["Deep steady pride watching Katarina truly drop the last shred of solitary secrecy"],
                    "must_not_know": ["Director Gruber is about to invoke Seven-Day Emergency Quorum and bar Gabriel from Austrian customs"],
                },
                "npc_lukas_steiner": {
                    "knows": [
                        "He and Raymond verified every Latin Safe-Conduct Surety clause in Article Twelve until midnight",
                        "Staying in Raymond's spare Oglethorpe room keeps him safely under Beatrice's Georgia protection",
                    ],
                    "falsely_believes": ["Trapping Hofmann as Safe-Conduct collateral will force Director Gruber to negotiate gently"],
                    "hides": ["Quiet awe at how generously Raymond and Helena took him in after Vienna stripped his passport"],
                    "must_not_know": ["Director Gruber is already invoking Vienna's 1790 Maritime Asset-Freeze Rider against Margot Beauchamp and Marcel"],
                },
            },
            "cause_and_effect": "Katarina chooses radical honesty by laying her solo draft openly on Helena's bench -> Because Helena burns the solo petition and joins Katarina as Eighth Peer and sworn Advocate under Article Twelve Safe-Conduct Reciprocity -> The coalition moves to Whitaker Maritime Archive at 10:40 AM to draft the formal compact with Beatrice, Margot, and uncompelled Matthias Keller.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Stay angry and refuse to speak to Katarina over the pre-dawn draft.",
                    "original_chosen_reaction": "Credit Katarina plainly for bringing the sheet into daylight instead of hiding it, then command the room as Clarisse Bouchard's Eighth Peer choosing co-appearance together.",
                    "new_light_reframe": "Elevates Helena and Katarina's relationship into true adult parity built on craft and earned trust.",
                    "voice_fingerprint_check": "Steady, fearless, plainspoken Savannah sovereignty.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Helena slide the solo draft back without anger—and name her sworn Advocate as an equal—dissolves five centuries of believing survival only works alone.",
                    "whole_life_pressure": "Less than four hours until 12:28 PM Article Nine expiry at Beatrice's bench.",
                    "sensory_perceptions": {
                        "sight": "Morning sun catching gold-leaf flecks and Helena's sapphire brooch across the oak worktable.",
                        "hearing": "Marcel's dry chuckle beside Lukas Steiner's crisp Austrian citations.",
                        "touch_and_kinesthetics": "Warmth of Gabriel's quiet glance resting steady beside her shoulder.",
                        "smell": "Vervain tea, linseed oil, and morning breeze.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing in Beat 10 finally handing Helena her brooch back without glamour—now standing beside her as equal peers."],
                    "emotions": {
                        "surface_emotion": "grounded_clear_eyed_resolve",
                        "hidden_underlying_emotion": "fierce_unspoken_gratitude_for_chosen_family_that_refuses_her_masks",
                    },
                    "needs": ["Draft the airtight Article Twelve Safe-Conduct Bond at Whitaker Archive with Beatrice, Margot, and uncompelled Matthias Keller"],
                    "intentions": "Await player move advancing to Whitaker Maritime Archive at 10:40 AM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Stepping freely into Clarisse Bouchard's chair beside Katarina feels completely right—zero terror, pure craftsman clarity.",
                    "whole_life_pressure": "Needs to arrange with Marcel and Raymond to keep Bull Street restoration clients covered while she flies to Vienna.",
                    "sensory_perceptions": {
                        "sight": "Katarina's steady scarred palm resting openly beside the burned-away solo draft.",
                        "hearing": "Raymond and Steiner trading crisp Latin folio references like old colleagues.",
                        "touch_and_kinesthetics": "Cool sapphire pin solid at her collar.",
                        "smell": "Vervain tea and cedar wood.",
                        "taste": "Warm herbal steam.",
                    },
                    "triggered_memories": ["Sitting beside Margot Beauchamp four years ago learning to read 1790 rag-paper watermarks."],
                    "emotions": {
                        "surface_emotion": "calm_sovereign_command",
                        "hidden_underlying_emotion": "deep_warmth_knowing_katarina_finally_trusted_her_with_the_truth",
                    },
                    "needs": ["Certify Article Twelve Safe-Conduct plates at Whitaker Archive and hear Celeste's 10:40 AM Geneva update"],
                    "intentions": "Pack her certified 1790 rubbing portfolio and head over to Whitaker Archive.",
                    "internal_monologue": "No velvet closets, no martyrs. We lock Dietrich Hofmann's passport into Beatrice's safe at twelve-twenty-eight, and then Clarisse Bouchard's heir goes to Vienna on her own feet.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Glacial political pragmatism absorbing the exact price Henrik Lindholm's moderates just collected for restoring her chair.",
                    "whole_life_pressure": "4:30 PM Geneva time; her packed Vienna diplomatic trunk already sits beside her office door.",
                    "sensory_perceptions": {
                        "sight": "Fresh Geneva High Council appointment seal naming her Official Geneva Observer to Vienna's Winter Conclave.",
                        "hearing": "Alpine wind rattling high lakeside casements.",
                        "touch_and_kinesthetics": "Cold gold signet ring turning once against her finger.",
                        "smell": "French iris and damp stone.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Warning Katarina yesterday that Geneva never hands out mercy for free."],
                    "emotions": {
                        "surface_emotion": "arctic_unflappable_composure",
                        "hidden_underlying_emotion": "sharp_unease_over_alois_grubers_eerie_silence_since_511pm",
                    },
                    "needs": ["Warn Katarina at 10:40 AM Savannah time about her Vienna Observer assignment and Gruber's silence"],
                    "intentions": "Wait beside the encrypted line for Beatrice Moreau's 10:40 AM Whitaker Archive connection.",
                    "internal_monologue": "Henrik saved my chair and promptly ordered me to Vienna as Geneva's Winter Conclave Observer. Worse still, Alois Gruber has not sent a single protest cable since yesterday evening. That old wolf is setting a trap.",
                    "offscreen_activity": "In Geneva, Celeste receives her binding High Council commission as Official Geneva Observer to Vienna's Winter Conclave and prepares her 10:40 AM Savannah warning call.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_91_script},
        "player_handoff": {
            "active_dilemma": "Helena rejected solitary martyrdom and claimed equal Eighth-Peer co-appearance with you as sworn Advocate, setting up Article Twelve's Safe-Conduct lock on Dietrich Hofmann—now Beatrice awaits at Whitaker Archive with Margot, uncompelled Matthias Keller, and Celeste on the encrypted wire.",
            "prompt": "Advancing two hours and ten minutes to Thursday 10:40 AM inside Whitaker Maritime Archive, how do you draft the airtight Article Twelve Safe-Conduct Bond beside Margot Beauchamp and uncompelled Deputy Registrar Keller while questioning Celeste about Henrik Lindholm's price and Director Gruber's eerie silence?",
        },
    }

    # =========================================================================
    # BEAT 92: Whitaker Maritime Archive - The Safe-Conduct Ultimatum
    # =========================================================================
    move_92 = (
        "Advancing two hours and ten minutes to Thursday morning at 10:40 AM inside Whitaker "
        "Maritime Archive alongside Helena and Gabriel, I greet uncompelled Chief Curator Dr. "
        "Margot Beauchamp, Magistrate Beatrice Moreau, and crisp, completely uncompelled Deputy "
        "Registrar Matthias Keller beside Folio 1790-VII. Inspecting Margot's newly certified "
        "photographic plates of Clarisse Bouchard's Article Twelve Safe-Conduct clauses, I ask "
        "Keller cleanly as an impartial Swiss officer to witness our wet-ink bond at twelve-twenty-eight, "
        "then step beside Beatrice's encrypted alcove handset to hear what price Geneva collected "
        "from Celeste and why Director Alois Gruber has gone dead silent in Vienna."
    )

    beat_92_script = (
        "INT. WHITAKER MARITIME PRESERVATION ARCHIVE - DAY (THURSDAY, 10:40 AM)\n\n"
        "Dr. Margot Beauchamp stamps Savannah's municipal curator crest crisply onto two bound "
        "copies of Clarisse Bouchard's 1790 Article Twelve plates. Beside her, completely "
        "uncompelled Deputy Registrar Matthias Keller inspects the Latin Safe-Conduct text through "
        "brass spectacles with tight Bernese approval. "
        + sc(
            "M",
            "person_or_agent",
            "npc_matthias_keller",
            25,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "clear_headed_uncompelled_bernese_wrath -> crisp_impartial_swiss_precision",
                "knowledge_gained": "reviewed_authenticated_1790_article_twelve_safe_conduct_surety_plates_at_whitaker_archive",
            },
            "Uncompelled Matthias Keller independently verified Clarisse Bouchard's 1790 Article Twelve Safe-Conduct text",
        )
        + "\n\nMARGOT\n"
        "There you go, Helena: certified Chatham County archival plates, chain of custody sealed "
        "tight, and not one missing staple on any page. If Austrian bankers think Savannah curators "
        "skip the back margins, let Doctor Hofmann chew on Article Twelve at twelve-twenty-eight.\n\n"
        "KELLER\n"
        "For the record, Frau Petrova, my presence here is strictly neutral Geneva oversight. After "
        "Dietrich Hofmann attempted to pass Georgia hotel thermal ink off as Senior Assessor "
        "Lindholm's seal yesterday, Geneva has a keen statutory interest in verifying Vienna's "
        "Safe-Conduct Surety escrow firsthand at twelve-twenty-eight.\n"
        "Mind you, read paragraph six of Article Twelve closely before celebrating, Fraulein Helena. "
        "While Haus Bruckner must indeed post its Senior Envoy and Atlantic collateral here in "
        "Savannah, Vienna's Director retains Emergency Winter Quorum power to advance the Conclave "
        "date on seven days' notice and restrict Austrian entry strictly to the Eighth Peer and one "
        "named Advocate.\n\n"
        "Beatrice Moreau clicks her encrypted alcove line live safely out of Margot's hearing, "
        "Celeste's cool alpine voice cutting straight across the Atlantic. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            50,
            {
                "emotional": "glacial_vindicated_triumph -> cold_foreboding_precision",
                "knowledge_gained": "appointed_official_geneva_observer_to_viennas_winter_conclave_and_noticed_grubers_silence",
            },
            "Celeste warned Katarina of her Vienna Observer appointment and Director Alois Gruber's ominous overnight silence",
        )
        + "\n\nCELESTE (V.O.)\n"
        "Listen carefully, Katarina, because Henrik Lindholm just collected his invoice. To hold "
        "the moderate bench together after saving my chair yesterday, Geneva just commissioned me "
        "as Official High Council Observer to Vienna's Winter Conclave. I board the Alpine express "
        "tonight, which means all three of us are converging on Haus Bruckner.\n"
        "And here is what should chill your blood before twelve-twenty-eight: Director Alois Gruber "
        "has not filed one single diplomatic protest over Hofmann's humiliated hotel stay last "
        "night. I have known Alois Gruber two hundred years, Katarina. When that old wolf goes "
        "completely silent after losing a hand, it means he already received your five-eleven "
        "transcript and is holding a heavier hammer for noon.\n\n"
        "GABRIEL\n"
        "One hour and forty-five minutes until twelve-twenty-eight sharp, Katarina. Whatever hammer "
        "Gruber wired Dietrich Hofmann overnight, we walk into Beatrice's chambers with our eyes "
        "wide open and lock Hofmann's passport down first."
    )

    beat_92 = {
        "turn_metadata": {
            "beat_id": 92,
            "scene_title": "The Safe-Conduct Ultimatum",
            "location_id": "whitaker_maritime_archive",
            "in_world_timestamp": "2026-11-26T10:40:00Z",
            "in_world_day_label": "Thursday, Nov 26, 2026 - 10:40 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 10 minutes",
            "calendar_check": "Advances monotonically +2h 10m from Beat 91 (08:30 -> 10:40 UTC, Thursday Nov 26, 2026); 1h 48m remain until 12:28 PM Article Nine expiry.",
            "why_cut_here": "Foreshadows Article Twelve's exact Emergency Quorum exception via uncompelled Matthias Keller AND reveals Celeste's Vienna Observer commission plus Alois Gruber's ominous silence right before 12:28 PM.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Helena want Margot's certified Article Twelve plates and neutral Geneva witness Keller before 12:28 PM; Celeste warns them Gruber's silence means a noon counterstroke.",
                    "what_if_they_fail": "They walk blind into Director Gruber's 12:28 PM Emergency Quorum ambush.",
                    "why_now": "Article Nine's 48-hour clock expires in one hour and forty-eight minutes.",
                },
                "value_charge_flip": "safe_conduct_confidence: airtight_counter_trap -> shadowed_by_emergency_quorum_clause_and_grubers_silence",
                "active_opposition_and_clock": "trg_seven_house_discovery_paradox (46.20h / 48.0h; 1h 48m left), trg_vienna_directorate_audit_summons (15 days—about to be slashed by Gruber!).",
                "someone_behaves_badly": "Matthias Keller bluntly punctures Savannah's celebration by pointing straight at Article Twelve paragraph six (Emergency Winter Quorum + entry restriction) without softening a word.",
            },
            "core_problem": "IS: Article Twelve protects Helena and Katarina via Hofmann's Savannah escrow YET gives Director Gruber the exact statutory lever to accelerate the Conclave and restrict who crosses Austrian customs; SHOULD: Savannah must sign Safe-Conduct Reciprocity cleanly at 12:28 PM and brace for Alois Gruber's counter-move.",
            "pressure_and_dilemma": "Even knowing paragraph six carries sharp teeth, refusing Article Twelve leaves Helena summoned to Vienna with zero collateral holding Hofmann in Savannah.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "359.33h / 720.0h elapsed. Keller flags Article Twelve paragraph six allowing Director Gruber to accelerate the Winter Conclave on 7 days' notice.",
                },
                {
                    "trigger_id": "trg_seven_house_discovery_paradox",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_dietrich_hofmann", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "46.20h / 48.0h elapsed (1h 48m to explicit expiration at 12:28 PM).",
                },
            ],
            "who_knows_what": {
                "npc_margot_beauchamp": {
                    "knows": [
                        "She certified Savannah's 1790 Article Twelve Safe-Conduct plates for Beatrice's 12:28 PM bench",
                        "Swiss observer Matthias Keller agreed to witness the escrow neutrally",
                    ],
                    "falsely_believes": ["Her Whitaker Archive endowment sits completely safe inside Georgia banking channels"],
                    "hides": ["Tart pride watching even a stiff Bernese jurist respect her archival cleanliness"],
                    "must_not_know": ["Vampires exist, OR that Gruber is freezing her Whitaker Archive endowment at 12:42 PM"],
                },
                "npc_matthias_keller": {
                    "knows": [
                        "Clarisse Bouchard's 1790 Article Twelve requires Hofmann to surrender his passport and Atlantic bonds into Savannah escrow",
                        "Paragraph six allows Director Gruber to accelerate the Conclave on 7-day notice and restrict Austrian visas",
                    ],
                    "falsely_believes": ["He is witnessing a fierce 236-year-old European sovereign-charter arbitration"],
                    "hides": ["Crisp admiration for Helena's composure reading paragraph six without blinking"],
                    "must_not_know": ["Katarina previously planted and dissolved trg_keller_geneva_seal_ledger_parity on him yesterday"],
                },
                "npc_celeste": {
                    "knows": [
                        "Geneva commissioned her Official High Council Observer to Vienna's Winter Conclave",
                        "Director Alois Gruber has sent zero diplomatic protest since 5:11 PM yesterday",
                    ],
                    "falsely_believes": ["Gruber's noon counterstroke is purely financial or procedural"],
                    "hides": ["Cold unspoken tension preparing to sit across from Alois Gruber again after 236 years"],
                    "must_not_know": ["Arch-Prefect Ludvik Kral is negotiating a desperate cipher deal inside Geneva's remand wing tonight"],
                },
            },
            "cause_and_effect": "Margot certifies Clarisse Bouchard's 1790 Article Twelve plates while uncompelled Keller warns of paragraph six and Celeste warns of Alois Gruber's silence -> Because Article Nine expires in 1h 48m -> Katarina, Helena, Gabriel, Beatrice, and Keller converge on River Street Exchange for the decisive 12:28 PM closing bench.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_matthias_keller",
                    "obvious_cliche_reaction": "Cheer Savannah on as a brand-new best friend.",
                    "original_chosen_reaction": "Maintain strict Bernese neutrality—agreeing to witness the escrow solely because Vienna abused Lindholm's seal, while coolly pointing out paragraph six's sharp teeth against Savannah.",
                    "new_light_reframe": "Plants fair-play dramatic foreshadowing for Beat 94's Midpoint Reversal right inside Keller's dry legalism.",
                    "voice_fingerprint_check": "Dry, balanced, statute-exact Bernese jurist.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Keller read 'restrict Austrian entry strictly to the Eighth Peer and one named Advocate' sends a sudden sharp chill down her calm composure—clocking instantly who Gruber might try to leave behind in Georgia.",
                    "whole_life_pressure": "One hour and forty-eight minutes until 12:28 PM.",
                    "sensory_perceptions": {
                        "sight": "Margot's blue archival stamp drying crisp beside Keller's neat spectacles.",
                        "hearing": "Celeste's icy warning fading off Beatrice's alcove handset.",
                        "touch_and_kinesthetics": "Warm brass Forsyth key steady inside her pocket beside her scarred palm.",
                        "smell": "Cedar map drawers and ink.",
                        "taste": "Dry cool air.",
                    },
                    "triggered_memories": ["Hearing Hofmann casually mention Gabriel's Beat 23 Tybee blood-surety yesterday evening at 5:12 PM."],
                    "emotions": {
                        "surface_emotion": "ice_calm_readiness",
                        "hidden_underlying_emotion": "cold_dawning_suspicion_that_gruber_intends_to_separate_her_from_gabriel",
                    },
                    "needs": ["Close Article Nine cleanly at 12:28 PM and bind Dietrich Hofmann into Beatrice's Savannah escrow"],
                    "intentions": "Await player move advancing to River Street Exchange at 12:28 PM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Also caught Keller's 'one named Advocate' phrase instantly—masking his steel calmly behind quiet Southern poise.",
                    "whole_life_pressure": "Watching Katarina's eyes across the reading table and reading her exact same realization in half a heartbeat.",
                    "sensory_perceptions": {
                        "sight": "Helena tucking Margot's certified plates calmly into her canvas portfolio.",
                        "hearing": "Archive wall regulator ticking past ten-forty-five.",
                        "touch_and_kinesthetics": "Cool silver watch case inside his vest.",
                        "smell": "Old calfskin and lemon polish.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Stepping onto Beat 23's Tybee chalk line knowing blood-surety stays etched in Old-World ink."],
                    "emotions": {
                        "surface_emotion": "steady_watchful_calm",
                        "hidden_underlying_emotion": "grim_readiness_to_hold_savannah_if_vienna_bars_him_at_the_border",
                    },
                    "needs": ["Stand beside Katarina and Helena at 12:28 PM when Hofmann reveals Gruber's wire"],
                    "intentions": "Walk steadily beside Katarina toward River Street Exchange.",
                    "internal_monologue": "Eighth Peer and one named Advocate. So that is why Hofmann smiled about my Tybee blood-surety yesterday. Whatever Gruber drops at noon, we hold both sides of the Atlantic.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_dietrich_hofmann",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Immaculate chessmaster serenity packing his own personal leather overnight bag for an extended Savannah stay.",
                    "whole_life_pressure": "Just received Director Alois Gruber's crimson-sealed diplomatic courier pouch off the 9:50 AM Zurich-Atlanta wire.",
                    "sensory_perceptions": {
                        "sight": "His own Austrian diplomatic passport and Haus Bruckner's Atlantic bond ledger stacked neatly beside Director Gruber's crimson-sealed decree.",
                        "hearing": "Savannah River barge horn echoing softly below Suite 402.",
                        "touch_and_kinesthetics": "Heavy red Viennese wax seal solid beneath his thumb.",
                        "smell": "Plum tea and crisp vellum.",
                        "taste": "Dry Austrian black tea.",
                    },
                    "triggered_memories": ["Director Alois Gruber dictating Emergency Winter Quorum seven hours ago over Vienna's secure line."],
                    "emotions": {
                        "surface_emotion": "serene_unhurried_courtesy",
                        "hidden_underlying_emotion": "genuine_aristocratic_relish_preparing_to_stay_in_savannah_as_living_collateral_while_splitting_katarina_from_gabriel",
                    },
                    "needs": ["Arrive at Beatrice Moreau's bench at 12:28 PM sharp carrying both his passport and Gruber's crimson decree"],
                    "intentions": "Pick up his silver-headed cane and stroll down River Street toward Exchange chambers.",
                    "internal_monologue": "They think locking me inside Savannah is a cage. How charming. Let us see how Katarina Petrova enjoys crossing the Atlantic without Mister Gabriel while Director Gruber freezes Savannah's underwriters behind them.",
                    "offscreen_activity": "Inside River Street Hotel Suite 402, Dietrich Hofmann packs his diplomatic passport and Haus Bruckner's Atlantic bonds alongside Director Alois Gruber's crimson-sealed noon decree.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_92_script},
        "player_handoff": {
            "active_dilemma": "With Article Nine's 48-hour clock expiring at 12:28 PM sharp, Margot's certified Article Twelve plates are ready, Keller agrees to witness neutrally, and Celeste warns that Alois Gruber's eerie silence signals a heavy noon counterstroke.",
            "prompt": "Advancing one hour and forty-eight minutes to Thursday 12:28 PM inside Magistrate Beatrice Moreau's chambers as Article Nine reaches its exact 48-hour expiration, how do you and Helena co-sign trg_vienna_eighth_peer_proxy_bond and demand Dr. Dietrich Hofmann's passport and Haus Bruckner's Atlantic bonds into Savannah escrow?",
        },
    }

    return [
        (move_89, beat_89),
        (move_90, beat_90),
        (move_91, beat_91),
        (move_92, beat_92),
    ]


def _build_beats_93_to_96() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 93-96: Beat 93 exact 48h expiry of trg_seven_house_discovery_paradox &
    planting trg_vienna_eighth_peer_proxy_bond; Beat 94 Director Gruber's Midpoint Reversal
    hammer (Dec 3 Quorum, Gabriel barred via Beat 23 Tybee bond, Savannah archive/marine freeze);
    Beat 95 consensual adult parting sequence #2 (50/50 soft-erotic prose + HBO fade-to-black);
    Beat 96 Riverfront departure & Celeste's bombshell that Ludvik Kral traded Prague ciphers
    for a Vienna Winter Conclave witness seat."""

    # =========================================================================
    # BEAT 93: River Street Exchange - The Eighth-Peer Safe-Conduct Bond
    # =========================================================================
    move_93 = (
        "Advancing one hour and forty-eight minutes to Thursday midday at 12:28 PM sharp inside "
        "Magistrate Beatrice Moreau's chambers beside Helena, Gabriel, Margot Beauchamp, Raymond "
        "Cleary, and neutral Geneva witness Matthias Keller, I close Continental Reciprocity "
        "Article Nine cleanly on its exact forty-eight-hour mark with zero Savannah citizens "
        "compelled. Stepping side by side with Helena as equal sovereign peers, I co-sign "
        "trg_vienna_eighth_peer_proxy_bond in crisp wet ink under my true legal name, Katarina "
        "Petrova, binding Helena's personal Eighth-Peer appearance with me as her sworn Legal "
        "Advocate while demanding under 1790 Article Twelve that Dr. Dietrich Hofmann surrender "
        "his Austrian diplomatic passport and Haus Bruckner's Atlantic collateral bonds into "
        "Beatrice Moreau's Savannah escrow right now."
    )

    beat_93_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - DAY (THURSDAY, 12:28 PM)\n\n"
        "The wall regulator strikes twelve-twenty-eight sharp as Helena and Katarina sign wet black "
        "ink side by side across Clarisse Bouchard's 1790 Article Twelve Safe-Conduct Compact. "
        "Beatrice Moreau stamps dual Savannah-Geneva wax cleanly beside Matthias Keller's neutral "
        "counter-signature. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_seven_house_discovery_paradox",
            100,
            {
                "activation_status": "expired",
                "intensity_level": "completed_cleanly_at_exact_48h_mark_with_both_1790_halves_authenticated_and_zero_savannah_compulsion",
            },
            "Continental Reciprocity Article Nine expired explicitly on the exact 48-hour mark at Thursday 12:28 PM",
            trigger_id="trg_seven_house_discovery_paradox",
            targets=["pc_katarina", "npc_dietrich_hofmann", "npc_helena", "npc_beatrice_moreau"],
        )
        + sc(
            "N",
            "rule_or_effect",
            "trg_vienna_eighth_peer_proxy_bond",
            100,
            {
                "name": "1790 Article Twelve Eighth-Peer Co-Appearance & Safe-Conduct Escrow Bond",
                "activation_status": "active",
                "condition": "Helena formally accepts Vienna's Winter Conclave summons as Clarisse Bouchard's lawful Eighth Sovereign Peer with Katarina Petrova co-bound as her sworn Legal Advocate; in strict statutory exchange, Dr. Dietrich Hofmann surrenders his Austrian diplomatic passport and Haus Bruckner's Atlantic shipping collateral bonds into Magistrate Beatrice Moreau's Savannah escrow as living Safe-Conduct Surety until both women return safely to Georgia.",
                "exceptions": [
                    "Exception 1 (Vienna Emergency Winter Quorum Clause): Director Alois Gruber may accelerate the Winter Conclave date inside the Dec 11 window upon 7-day notice and restrict Austrian Safe-Conduct entry strictly to the Eighth Peer and one named Advocate, excluding third-party blood-sureties bound on prior tribunal records",
                    "Exception 2 (Breach-of-Sanctuary Forfeiture): Any detention, violence, or compulsion attempted against Helena or Katarina on Austrian soil automatically forfeits Haus Bruckner's escrowed Atlantic bonds to Savannah's Magnolia Vault and strips Vienna's Geneva voting proxy permanently",
                ],
                "hard_invariants": [
                    "Zero innocent Savannah mortals may be compelled by either side",
                    "Helena's ratified 1790 Sanctuary Patent over Bull Street and Bay Street remains inviolate",
                    "Magistrate Beatrice Moreau retains impartial Savannah escrow custody of Hofmann's passport and Haus Bruckner's collateral bonds",
                ],
                "intensity_driver": "locks_hofmann_into_savannah_escrow_while_exposing_gruber_emergency_quorum_counterstrike",
                "cooldown_or_timer_hours": 168.0,
            },
            "Helena and Katarina executed 1790 Article Twelve Safe-Conduct Compact binding Hofmann's passport and Haus Bruckner bonds in Savannah escrow",
            trigger_id="trg_vienna_eighth_peer_proxy_bond",
            targets=["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
        )
        + "\n\nHELENA\n"
        "Read both signatures aloud for Vienna's record, Beatrice: Helena Bouchard, lawful Eighth "
        "Sovereign Peer, co-appearing alongside Katarina Petrova as sworn Continental Legal "
        "Advocate. No proxies hiding behind shutters, Doctor Hofmann, and zero excuses for Haus "
        "Bruckner to dodge Savannah's reciprocal collateral clause.\n\n"
        "BEATRICE\n"
        "At twelve-twenty-eight sharp, Article Nine Reciprocal Discovery stands satisfied and "
        "closed in full, zero Savannah witnesses compromised. In its place, I enter and seal the "
        "1790 Article Twelve Eighth-Peer Safe-Conduct Bond witnessed by Deputy Registrar Keller. "
        "Doctor Hofmann, Savannah calls Vienna's collateral: place your diplomatic passport and "
        "Haus Bruckner's Atlantic shipping bonds onto my oak blotter.\n\n"
        "Not a flicker of annoyance crosses Dietrich Hofmann's cultured Viennese face. Reaching "
        "calmly inside his leather attaché case, he lays his crimson-crested Austrian diplomatic "
        "passport and a heavy ribboned bond ledger straight beside Beatrice's brass bell. "
        + sc(
            "W",
            "object",
            "obj_hofmann_savannah_escrow",
            75,
            {
                "spatial_location": "river_street_exchange_steel_courtroom_safe",
                "physical_condition": "hofmann_diplomatic_passport_and_haus_bruckner_atlantic_bonds_deposited_in_escrow",
                "ownership_possession": "held_in_impartial_savannah_custody_by_beatrice_moreau",
            },
            "Dietrich Hofmann calmly surrendered his diplomatic passport and Haus Bruckner's Atlantic bonds into Beatrice's Savannah escrow",
        )
        + "\n\nHOFMANN\n"
        "With absolute pleasure, Magistrate Moreau. One Austrian diplomatic passport, and four "
        "hundred million francs of Haus Bruckner Atlantic shipping collateral, voluntarily placed "
        "inside your Savannah iron safe until Clarisse Bouchard's Eighth Peer and her sworn "
        "Advocate walk safely back onto Bull Street. I shall even take a quiet apartment overlooking "
        "Forsyth Park while I wait.\n\n"
        "KELLER\n"
        "Escrow collateral verified genuine under Geneva seal, Magistrate. Any detention, coercion, "
        "or violence against Fraulein Helena or Frau Petrova on Austrian soil forfeits these four "
        "hundred million francs directly to Magnolia Vault and strips Vienna's Geneva proxy. Hold "
        "one moment, Doctor Hofmann; what is that second crimson-waxed cylinder resting beneath "
        "your left sleeve?\n\n"
        "Hofmann glides a heavy red-sealed Vienna Chancery cylinder smoothly across the oak desk "
        "right between Katarina and Gabriel, his cool gaze lingering deliberately on Gabriel.\n\n"
        "HOFMANN\n"
        "Director Alois Gruber's formal acceptance of your Article Twelve Safe-Conduct Bond, "
        "signed in Vienna seven hours ago after reading Frau Petrova's admirable five-eleven "
        "deposition transcript. Do break the wax aloud, Magistrate Moreau. Paragraph six makes "
        "fascinating noon reading."
    )

    beat_93 = {
        "turn_metadata": {
            "beat_id": 93,
            "scene_title": "The Eighth-Peer Safe-Conduct Bond",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-11-26T12:28:00Z",
            "in_world_day_label": "Thursday, Nov 26, 2026 - 12:28 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 48 minutes",
            "calendar_check": "Advances monotonically +1h 48m from Beat 92 (10:40 -> 12:28 UTC, Thursday Nov 26, 2026); hits the EXACT 48.0h expiration of trg_seven_house_discovery_paradox planted in Beat 75 (Tue 12:28 PM).",
            "why_cut_here": "Closes Article Nine cleanly, plants New Trigger #2 (`trg_vienna_eighth_peer_proxy_bond`), locks Hofmann's passport and Haus Bruckner's bonds into Beatrice's safe, and cuts right as Hofmann slides Director Alois Gruber's crimson decree straight between Katarina and Gabriel.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena and Katarina want Hofmann's passport and Haus Bruckner collateral locked into Savannah escrow; Hofmann cheerfully pays the collateral specifically to spring Director Gruber's paragraph-six decree.",
                    "what_if_they_fail": "Refusing Gruber's sealed acceptance voids Eighth-Peer standing permanently.",
                    "why_now": "Article Nine just struck its exact 48-hour expiration at 12:28 PM.",
                },
                "value_charge_flip": "safe_conduct_trap: savannah_locks_hofmann_down -> hofmann_smiles_and_slides_grubers_crimson_cylinder",
                "active_opposition_and_clock": "trg_seven_house_discovery_paradox EXPIRED AT 48.0H; trg_vienna_eighth_peer_proxy_bond PLANTED LIVE (168h / 7-day clock incoming); trg_vienna_directorate_audit_summons firing.",
                "someone_behaves_badly": "Hofmann remarks cheerily that he will rent a quiet apartment overlooking Forsyth Park right across from Katarina and Gabriel's home while awaiting Vienna's verdict.",
            },
            "core_problem": "IS: Hofmann didn't even blink at surrendering his passport and four hundred million francs of Haus Bruckner bonds because Director Gruber already weaponized Katarina's 5:11 PM transcript under Article Twelve paragraph six; SHOULD: Beatrice must break Gruber's crimson wax aloud and face the Midpoint Reversal head-on.",
            "pressure_and_dilemma": "Savannah just traded away Article Nine's calm forty-eight-hour window for an irreversible Atlantic compact—and Gruber's red cylinder is about to split the room in half.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "361.13h / 720.0h elapsed. Director Gruber's crimson cylinder is about to collide live with Article Twelve Exception 1.",
                },
                {
                    "trigger_id": "trg_seven_house_discovery_paradox",
                    "status": "expired_explicitly",
                    "targets": ["pc_katarina", "npc_dietrich_hofmann", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "48.00h / 48.0h elapsed. Satisfied and expired cleanly on the exact 48-hour mark with zero Savannah citizens compelled.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Newly planted in wet ink: locks Hofmann's passport and Haus Bruckner's Atlantic bonds into Savannah escrow while immediately exposing Savannah to Exception 1 (Emergency Winter Quorum).",
                },
            ],
            "who_knows_what": {
                "npc_dietrich_hofmann": {
                    "knows": [
                        "His diplomatic passport and Haus Bruckner's 400M franc collateral are now safely logged in Beatrice's escrow",
                        "Director Gruber's crimson decree slashes the Conclave to Dec 3, bars Gabriel from Austria, and freezes Margot and Marcel's European underwriters",
                    ],
                    "falsely_believes": ["Separating Gabriel from Katarina will rattle her calm before she ever reaches Vienna"],
                    "hides": ["Quiet genuine anticipation at matching wits with Gabriel across Forsyth Square while Katarina faces Gruber"],
                    "must_not_know": ["What secret counter-network Lukas Steiner holds in Graz and Vienna"],
                },
                "npc_helena": {
                    "knows": [
                        "She and Katarina just co-signed the Article Twelve Safe-Conduct Bond as equal peers",
                        "Hofmann surrendered his passport far too smoothly and dropped a crimson cylinder from Alois Gruber",
                    ],
                    "falsely_believes": ["Gruber's cylinder merely moves the travel schedule up a few days"],
                    "hides": ["Cold dread noticing Hofmann aimed his smile straight at Gabriel"],
                    "must_not_know": ["Gruber's decree is about to freeze Margot Beauchamp's Whitaker Archive endowment and Marcel's insurance"],
                },
            },
            "cause_and_effect": "Helena and Katarina close Article Nine at 48.0h and plant trg_vienna_eighth_peer_proxy_bond demanding Hofmann's Savannah escrow -> Because Hofmann cheerfully deposits his passport and Haus Bruckner bonds and slides Alois Gruber's crimson decree straight between Katarina and Gabriel -> Beatrice breaks the seal launching Beat 94's Midpoint Reversal.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_dietrich_hofmann",
                    "obvious_cliche_reaction": "Refuse furiously to hand over his passport and threaten violence.",
                    "original_chosen_reaction": "Surrender his passport and four hundred million francs of Haus Bruckner bonds with breezy aristocratic hospitality, cheerfully announcing he will rent a flat overlooking Forsyth Park while sliding Gruber's crimson cylinder between Katarina and Gabriel.",
                    "new_light_reframe": "Elevates Hofmann into an iconic prestige-TV adversary who turns even captivity in Savannah into an offensive position.",
                    "voice_fingerprint_check": "Unruffled, gracious, razor-edged Viennese diplomat.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seeing Hofmann place that red Vienna cylinder directly between her and Gabriel confirms her Whitaker Archive hunch in one icy heartbeat.",
                    "whole_life_pressure": "Beatrice's ivory letter opener is already sliding under Director Alois Gruber's crimson wax.",
                    "sensory_perceptions": {
                        "sight": "Red Viennese seal gleaming on Beatrice's green blotter right beside Hofmann's surrendered passport.",
                        "hearing": "Crisp dry crack as Beatrice breaks Gruber's wax cylinder open.",
                        "touch_and_kinesthetics": "Warmth of Helena's steady elbow brushing hers at counsel table.",
                        "smell": "Sealing wax, fountain ink, and winter river air.",
                        "taste": "Sharp dry stillness.",
                    },
                    "triggered_memories": ["Watching Viktor Novak drop his crimson 1790 revocation rider in Beat 30—except Alois Gruber strikes with pure unstoppable law."],
                    "emotions": {
                        "surface_emotion": "ice_calm_braced_composure",
                        "hidden_underlying_emotion": "fierce_silent_grip_bracing_for_the_cost_falling_on_gabriel_and_savannah",
                    },
                    "needs": ["Hear every word of Gruber's crimson decree aloud without giving Hofmann a flicker of weakness"],
                    "intentions": "Await player move for Beat 94's Midpoint Reversal.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Catching Hofmann's polite remark about renting an apartment on Forsyth Park locks his Southern composure into solid granite.",
                    "whole_life_pressure": "Knowing before Beatrice even reads a word that Director Gruber is using Beat 23's Tybee blood-surety to pin him on Georgia soil.",
                    "sensory_perceptions": {
                        "sight": "Dietrich Hofmann resting gloved hands lightly on his silver cane, looking right back at him with polite amusement.",
                        "hearing": "Beatrice unfolding stiff cream Vienna parchment.",
                        "touch_and_kinesthetics": "Permanent silver rib scar steady beneath his wool coat.",
                        "smell": "Ink and beeswax.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Standing on Beat 23's chalk line swearing immortal blood-surety so Katarina could breathe free."],
                    "emotions": {
                        "surface_emotion": "unblinking_southern_iron",
                        "hidden_underlying_emotion": "fierce_quiet_resolve_to_keep_hofmann_and_savannah_locked_down_if_he_cannot_fly",
                    },
                    "needs": ["Hear Gruber's exact legal terms and protect Katarina's calm in front of Vienna"],
                    "intentions": "Stand rock-still beside Katarina as Beatrice reads the decree.",
                    "internal_monologue": "An apartment overlooking Forsyth Park. You want to sit across the grass from me while Gruber takes Katarina and Helena to Vienna, Hofmann? Fine. Try moving one inch past Beatrice's line.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Ordinary midday business focus suddenly jarred by a red banner email from his London-Vienna marine insurer.",
                    "whole_life_pressure": "Just finished packing a restored 1840 Charleston barometer for afternoon delivery when his shop tablet chimes loudly.",
                    "sensory_perceptions": {
                        "sight": "Red 'INTERIM CONTINENTAL UNDERWRITING HOLD - HAUS BRUCKNER DIRECTIVE' banner lighting up his Bay Street tablet.",
                        "hearing": "His shop phone ringing immediately as Margot Beauchamp's assistant calls in alarm.",
                        "touch_and_kinesthetics": "Canvas sling pulling tight as he grabs the phone with his right hand.",
                        "smell": "Cedar varnish and brass polish.",
                        "taste": "Stale coffee.",
                    },
                    "triggered_memories": ["Watching Celeste try to foreclose his Bay Street mortgage in Beat 8—now Austria is freezing his marine insurance bond from across an ocean."],
                    "emotions": {
                        "surface_emotion": "blunt_savannah_fury",
                        "hidden_underlying_emotion": "stubborn_refusal_to_let_european_bankers_scare_him_or_helena",
                    },
                    "needs": ["Call Raymond and Helena immediately to warn them Vienna just froze Bay Street's marine underwriting"],
                    "intentions": "Forward the underwriting freeze notice straight to Beatrice's chambers.",
                    "internal_monologue": "Haus Bruckner Directive freezing my marine insurance bond until December third? Those Vienna suits fight dirtier than Prague smugglers.",
                    "offscreen_activity": "At Bay Street antique cellar, Marcel receives an automated European underwriting freeze notice citing Haus Bruckner's 1790 Interim Maritime Asset-Freeze Rider and forwards it immediately toward Beatrice's chambers.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_93_script},
        "player_handoff": {
            "active_dilemma": "Article Nine closed cleanly and Dietrich Hofmann surrendered his diplomatic passport and 400M francs of Haus Bruckner collateral into Beatrice's safe—then calmly slid Director Alois Gruber's crimson decree right between you and Gabriel.",
            "prompt": "Holding completely steady fourteen minutes later at Thursday 12:42 PM as Beatrice Moreau reads Director Alois Gruber's crimson decree aloud and Marcel's urgent alert lights up Helena's phone, how do you meet Vienna's three-pronged Midpoint Reversal head-on without blinking in front of Dietrich Hofmann?",
        },
    }

    # =========================================================================
    # BEAT 94: River Street Exchange - Gruber's Seven-Day Hammer (Midpoint Reversal)
    # =========================================================================
    move_94 = (
        "Holding completely still at Thursday 12:42 PM inside Magistrate Beatrice Moreau's chambers "
        "beside Helena, Gabriel, Margot Beauchamp, Raymond Cleary, and Matthias Keller, I refuse to "
        "give Dietrich Hofmann a single flinch as Beatrice finishes reading Director Alois Gruber's "
        "crimson decree aloud. Absorbing all three blows at once, the seven-day Conclave advance "
        "to December third, the customs bar pinning Gabriel to Savannah under his Season One Tybee "
        "blood-surety, and the European underwriting freeze hitting Margot's archive and Marcel's "
        "cellar, I rest my scarred palm cleanly on Beatrice's desk and confirm openly that Helena "
        "and I board tomorrow morning's diplomatic launch on schedule while Gabriel holds Savannah "
        "with Dietrich Hofmann right inside his sightline."
    )

    beat_94_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - DAY (THURSDAY, 12:42 PM)\n\n"
        "Silence drops heavy as iron across Beatrice Moreau's oak bench. Beatrice sets Director "
        "Alois Gruber's red-sealed parchment flat beside Helena's buzzing phone, her crisp voice "
        "steady as winter granite. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_vienna_eighth_peer_proxy_bond",
            100,
            {
                "activation_status": "firing",
                "intensity_level": "exception_1_triggered_live_slashing_conclave_to_dec_3_and_barring_gabriel_via_beat_23_surety",
            },
            "Director Alois Gruber triggered Exception 1 of trg_vienna_eighth_peer_proxy_bond, accelerating Vienna's Conclave to Dec 3 and barring Gabriel from Austrian customs",
            trigger_id="trg_vienna_eighth_peer_proxy_bond",
            targets=["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
        )
        + sc(
            "N",
            "rule_or_effect",
            "trg_vienna_directorate_audit_summons",
            100,
            {
                "activation_status": "firing",
                "intensity_level": "accelerated_to_dec_3_emergency_winter_quorum_plus_1790_savannah_maritime_asset_freeze_rider",
            },
            "Director Gruber advanced the Conclave deadline 8 days to Dec 3 and invoked Vienna's 1790 Interim Maritime Asset-Freeze Rider against Whitaker Archive and Bay Street",
            trigger_id="trg_vienna_directorate_audit_summons",
            targets=["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
        )
        + "\n\nBEATRICE\n"
        "Three rulings from Vienna under Article Twelve paragraph six, verified genuine by Deputy "
        "Registrar Keller. First: Director Alois Gruber invokes Seven-House Emergency Winter Quorum, "
        "moving the Conclave forward eight days from December eleventh to Thursday, December third. "
        "Helena and Katarina Petrova must depart Savannah tomorrow morning at eight-fifteen to clear "
        "continental staging.\n"
        "Second: citing Frau Petrova's sworn five-eleven transcript from yesterday, Gruber enforces "
        "strict entry restriction to the Eighth Peer and one named Advocate. Mister Gabriel is "
        "explicitly barred from Austrian customs under his prior Tybee tribunal blood-surety bond.\n\n"
        "MARGOT\n"
        "And read the third page, Beatrice, because my assistant just forwarded an international "
        "underwriting alert alongside Marcel's text! Director Gruber just invoked an 18th-century "
        "Haus Bruckner Interim Maritime Asset-Freeze Rider across European reinsurance, locking "
        "Whitaker Archive's preservation endowment and Marcel's Bay Street marine-insurance bond "
        "until Vienna's December third vote closes!\n\n"
        "KELLER\n"
        "Every line is excruciatingly legal under 1790 Article Twelve, Magistrate Moreau. Vienna "
        "cannot seize Georgia real estate, yet Director Gruber can choke European endowment and "
        "marine underwriting cleanly for seven days while splitting Mister Gabriel off at customs.\n\n"
        "Gabriel does not waste one breath cursing across the oak rail. Resting one calm palm "
        "briefly against Katarina's sleeve, he meets Dietrich Hofmann's polished smile straight "
        "across the courtroom. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            75,
            {
                "location": "river_street_exchange",
                "emotional": "steady_unflinching_morning_candor -> granite_protective_separation_resolve",
                "knowledge_gained": "gruber_barred_him_from_austrian_customs_via_beat_23_tybee_surety_and_froze_margot_and_marcel_underwriting",
            },
            "Gabriel absorbed Gruber's Austrian border bar cleanly and claimed the Savannah watch over Dietrich Hofmann",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_margot_beauchamp",
            50,
            {
                "location": "river_street_exchange",
                "emotional": "sharp_triumphant_vindication -> bristling_unbowed_savannah_grit",
                "knowledge_gained": "haus_bruckner_asset_freeze_rider_locked_whitaker_archive_endowment_until_dec_3",
            },
            "Uncompelled Dr. Margot Beauchamp learned Haus Bruckner froze Whitaker Archive's European preservation endowment",
        )
        + "\n\nGABRIEL\n"
        "Fine. Then we split the board clean, Katarina. You and Helena beat Alois Gruber in Vienna "
        "on December third. Down here in Savannah, Marcel, Raymond, Margot, Beatrice, and I keep "
        "Bull Street and Bay Street standing through any seven-day underwriting freeze, and I keep "
        "my eyes squarely on our newest Forsyth Park neighbor.\n\n"
        "HELENA\n"
        "You heard him, Doctor Hofmann. Freeze Margot's endowment and Marcel's insurance for seven "
        "days if Director Gruber thinks starvation scares Georgia artisans. Katarina and I will be "
        "on that eight-fifteen diplomatic launch tomorrow morning.\n\n"
        "HOFMANN\n"
        "How remarkably civilized, Mister Gabriel and Fraulein Helena. You wanted a living guarantor "
        "in Savannah, and here I stand. Enjoy your quiet evening at Forsyth Square before tomorrow's "
        "eight-fifteen launch, Frau Petrova. Director Gruber looks forward keenly to welcoming "
        "Clarisse Bouchard's Eighth Peer to Vienna's winter."
    )

    beat_94 = {
        "turn_metadata": {
            "beat_id": 94,
            "scene_title": "Gruber's Seven-Day Hammer",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-11-26T12:42:00Z",
            "in_world_day_label": "Thursday, Nov 26, 2026 - 12:42 PM",
        },
        "author_simulation": {
            "time_step_duration": "14 minutes",
            "calendar_check": "Advances monotonically +14 minutes from Beat 93 (12:28 -> 12:42 UTC, Thursday Nov 26, 2026); slams the Season 2 Midpoint Reversal down with 7 days to Dec 3 Winter Conclave and 19.5 hours until Friday 8:15 AM departure.",
            "why_cut_here": "Executes the full three-pronged Season 2 Midpoint Reversal colliding trg_vienna_eighth_peer_proxy_bond Exception 1 with trg_vienna_directorate_audit_summons, splitting Katarina & Helena (Vienna) from Gabriel, Marcel, Raymond, Margot & Hofmann (Savannah)!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Director Gruber wants to separate Katarina from Gabriel, squeeze Savannah's mortal institutions financially, and rush Helena onto Vienna soil in seven days; Katarina and Gabriel refuse to buckle under the split.",
                    "what_if_they_fail": "Margot's archive endowment and Marcel's insurance stay frozen and Vienna strips Clarisse Bouchard's Eighth Peerage on December 3.",
                    "why_now": "Gruber's crimson decree forces tomorrow morning's 8:15 AM diplomatic departure.",
                },
                "value_charge_flip": "season_two_board: united_savannah_coalition -> split_transatlantic_two_front_war_with_hofmann_inside_savannah",
                "active_opposition_and_clock": "trg_vienna_eighth_peer_proxy_bond (firing Exception 1 -> 168h to Dec 3 Conclave) colliding live with trg_vienna_directorate_audit_summons (accelerated to Dec 3 + Savannah maritime asset freeze).",
                "someone_behaves_badly": "Dietrich Hofmann wishes Katarina a pleasant final evening at Forsyth Square with glacial Austrian politeness right after splitting her from Gabriel across an ocean.",
            },
            "core_problem": "IS: Winning yesterday's 5:11 PM Geneva fight handed Director Gruber the exact legal lever to slash the Conclave to December 3, bar Gabriel at Austrian customs via Beat 23's Tybee blood-surety, and freeze Margot and Marcel's underwriting; SHOULD: Katarina and Gabriel must turn this painful separation into a disciplined two-front stand without losing each other.",
            "pressure_and_dilemma": "Only one last night remains in Forsyth Square before Katarina and Helena fly into Vienna's winter—leaving Gabriel behind to hold Savannah with Dietrich Hofmann walking free across Forsyth Park.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Collided live with trg_vienna_eighth_peer_proxy_bond Exception 1: Winter Conclave slashed 8 days forward to Dec 3, and Haus Bruckner's 1790 Interim Maritime Asset-Freeze Rider locked Whitaker Archive's endowment and Marcel's marine-insurance bond.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Exception 1 invoked live: Hofmann remains in Savannah escrow while Gabriel is explicitly barred from Austrian customs under Season 1 Beat 23's Tybee blood-surety; Katarina and Helena depart tomorrow at 8:15 AM.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Director Gruber barred him from crossing Austrian customs using his Season 1 Beat 23 Tybee blood-surety",
                        "Dietrich Hofmann is staying right in Savannah overlooking Forsyth Park while Margot and Marcel face a 7-day underwriting freeze",
                    ],
                    "falsely_believes": ["Katarina and Helena face only Director Alois Gruber and Geneva Observer Celeste in Vienna"],
                    "hides": ["Sharp quiet ache knowing tomorrow morning puts four thousand miles between him and Katarina for the first time since they stopped hiding"],
                    "must_not_know": ["Arch-Prefect Ludvik Kral is trading Prague vault ciphers tonight to take a Vienna witness chair against Katarina"],
                },
                "npc_margot_beauchamp": {
                    "knows": [
                        "Haus Bruckner's 1790 Interim Maritime Asset-Freeze Rider just locked Whitaker Archive's European preservation endowment and Marcel's marine bond until December 3",
                        "Helena and Katarina must fly to Vienna tomorrow morning to lift the freeze permanently",
                    ],
                    "falsely_believes": ["This is purely brutal European merchant-banking pressure designed to intimidate Chatham County's heir"],
                    "hides": ["Blazing Georgia stubbornness swearing silently that Whitaker Archive will run on baked beans before folding to Vienna"],
                    "must_not_know": ["Vampires, blood-sureties, or immortal Conclaves exist"],
                },
            },
            "cause_and_effect": "Beatrice breaks Gruber's crimson decree -> Because Exception 1 advances Vienna's Conclave to Dec 3, bars Gabriel via Beat 23's Tybee blood-surety, and freezes Margot and Marcel's European underwriting -> Katarina and Gabriel face one last unguarded Savannah night at Forsyth Square before tomorrow morning's 8:15 AM departure.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Vow recklessly to sneak onto an Austrian plane in defiance of customs.",
                    "original_chosen_reaction": "Accept the split cleanly with granite Southern command—turning Gruber's border bar into an intentional two-front defense keeping Hofmann, Bull Street, and Bay Street locked down.",
                    "new_light_reframe": "Sets up Chunk 09's thrilling dual-theater Season 2 Act III (Vienna Conclave + Savannah Siege) with total adult dignity.",
                    "voice_fingerprint_check": "Calm, grounded, protective Southern partner.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Gruber's strike against Gabriel hits harder than any silver blade—yet feeling Gabriel's steady palm brush her sleeve without panic anchors her straight back to steel.",
                    "whole_life_pressure": "Less than twenty hours before she and Helena board the 8:15 AM river launch heading to the diplomatic charter strip.",
                    "sensory_perceptions": {
                        "sight": "Margot Beauchamp's jaw set in fierce local defiance beside Helena's steady sapphire brooch.",
                        "hearing": "Dietrich Hofmann's soft polite footsteps strolling calmly out into Savannah sunshine as a resident hostage.",
                        "touch_and_kinesthetics": "Warmth lingering on her wool sleeve where Gabriel's hand briefly rested.",
                        "smell": "Red sealing wax, old oak, and river mist.",
                        "taste": "Sharp cool air.",
                    },
                    "triggered_memories": ["Leaving New Orleans in 1919 alone in the dark—swearing silently that leaving for Vienna tomorrow morning in broad daylight will never feel like running away again."],
                    "emotions": {
                        "surface_emotion": "ice_calm_command",
                        "hidden_underlying_emotion": "deep_fierce_ache_wanting_tonight_unhurried_with_gabriel_before_the_ocean_divides_them",
                    },
                    "needs": ["Pack one clean satchel under her real name and spend her last Savannah night completely unshielded with Gabriel"],
                    "intentions": "Await player move advancing to Thursday night at Forsyth Square gallery.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Gruber weaponize his Beat 23 Tybee blood-surety stings sharply, yet keeping Dietrich Hofmann inside his sightline in Savannah gives him clear purpose.",
                    "whole_life_pressure": "Needs to coordinate Savannah's seven-day watch schedule with Marcel, Raymond, Beatrice, and Lukas Steiner before evening.",
                    "sensory_perceptions": {
                        "sight": "Katarina's steady eyes answering his across Beatrice's bench without a shred of fear.",
                        "hearing": "Keller snapping his brass ledger clasp shut in grim Swiss respect.",
                        "touch_and_kinesthetics": "Warmth of Katarina's sleeve still lingering on his fingers.",
                        "smell": "Beeswax and cool oak.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Standing on Beat 62's sunlit rug promising Katarina neither of them leaves quietly anymore."],
                    "emotions": {
                        "surface_emotion": "granite_southern_steadiness",
                        "hidden_underlying_emotion": "fierce_longing_to_hold_her_close_tonight_above_those_bolted_brass_screws",
                    },
                    "needs": ["Clear Savannah's defense errands by dusk and keep tonight completely theirs in Forsyth gallery"],
                    "intentions": "Walk out into Savannah daylight beside Katarina and Helena.",
                    "internal_monologue": "Gruber thinks pinning me in Georgia breaks us. Tonight I hold her until dawn, tomorrow morning she walks out openly with my promise, and Dietrich Hofmann learns how long seven days feel in Savannah.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_lukas_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet determined loyalty writing out his private Graz legal directory and his mother's safe Vienna flat address by hand.",
                    "whole_life_pressure": "Sitting at Raymond Cleary's neat Oglethorpe desk knowing he cannot fly home yet can still arm Helena with honest Austrian ground.",
                    "sensory_perceptions": {
                        "sight": "His neat German cursive listing trusted Graz court clerks and his mother's quiet Josefstädter Strasse address in Vienna.",
                        "hearing": "Afternoon rain clearing off Oglethorpe Square live oaks.",
                        "touch_and_kinesthetics": "Fountain pen smooth between his dry fingers.",
                        "smell": "Black ink and fresh laundry.",
                        "taste": "Plain black tea.",
                    },
                    "triggered_memories": ["Sitting at his mother's Vienna kitchen table reading appellate briefs over apple strudel."],
                    "emotions": {
                        "surface_emotion": "quiet_steadfast_focus",
                        "hidden_underlying_emotion": "warm_hope_that_his_family_home_can_shelter_helena_and_katarina_if_vienna_turns_ugly",
                    },
                    "needs": ["Hand his Vienna safe-house directory directly to Helena and Katarina at tomorrow's 8:15 AM departure wharf"],
                    "intentions": "Seal the cream envelope cleanly for morning.",
                    "internal_monologue": "Haus Bruckner owns half of Vienna's legal district, but they do not own my mother's flat in Josefstadt or my old Graz clerks. Helena will not land in Austria blind.",
                    "offscreen_activity": "At Raymond Cleary's Oglethorpe guest desk, uncompelled Lukas Steiner writes out a private Graz legal directory and his mother's Vienna residence address to hand Helena before tomorrow's 8:15 AM launch.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_94_script},
        "player_handoff": {
            "active_dilemma": "Gruber's Midpoint Reversal just split the board across the Atlantic: tomorrow morning at 8:15 AM you and Helena depart for Vienna's accelerated December 3 Conclave while Gabriel stays pinned in Savannah guarding Bull Street, Bay Street, and living collateral Dietrich Hofmann.",
            "prompt": "Advancing nearly ten hours into Thursday night at 10:30 PM inside Forsyth Square gallery with your single open-name satchel packed beside the 1919 letter, how do you share one unhurried, deeply consenting final night with Gabriel before fading cleanly to black into Friday morning at 7:00 AM as you leave the brass Forsyth key waiting for your return?",
        },
    }

    # =========================================================================
    # BEAT 95: Forsyth Square Gallery - The Last Night Above the Brass Screws (Consensual Adult Sequence #2)
    # =========================================================================
    move_95 = (
        "Advancing nearly ten hours to Thursday night at 10:30 PM inside our quiet lamplit Forsyth "
        "Square gallery, I buckle a single leather travel satchel carrying zero false passports "
        "beside Gabriel's unburned 1919 New Orleans letter and our solid brass Forsyth house key. "
        "Turning slowly into Gabriel's arms knowing four thousand miles will divide us at eight-fifteen "
        "tomorrow morning, I meet his unhurried kisses across jaw, throat, collarbone, and parted lips, "
        "guiding his warm hands slowly over my waist, back, and unbuttoned silk shoulders in quiet "
        "power parity and shared breath, before fading cleanly to black straight into Friday morning "
        "at 7:00 AM where sunlight warms the floorboards and I set the brass Forsyth key squarely "
        "beside the 1919 letter as an open promise to walk back home through the front door."
    )

    beat_95_script = (
        "INT. FORSYTH SQUARE TOWNHOUSE GALLERY - NIGHT (THURSDAY, 10:30 PM)\n\n"
        "One leather satchel sits beside the 1919 letter in warm lamplight as Gabriel draws "
        "Katarina close, kisses tracing slow along jaw, neck, and silk collar. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "location": "forsyth_gallery",
                "emotional": "granite_protective_separation_resolve -> deeply_tender_unhurried_parting_devotion",
            },
            "Gabriel and Katarina shared an unhurried consenting final night in Forsyth gallery before Vienna's border bar separated them",
        )
        + "\n\nGABRIEL\n"
        "Look at that single satchel sitting beside my 1919 letter, Katarina. Not one forged "
        "passport inside it, not one back-alley escape route. Come closer against me and let my "
        "hands stay slow along your waist and spine while tonight still belongs strictly to us.\n"
        "No rushing before morning, love. Just your warm breath steady against my throat, slow "
        "kisses lingering over your collarbone and parted lips, your palms warm along my back "
        "beneath linen, and your fingers laced firmly into mine so we both remember exactly what "
        "waits on this side of the Atlantic.\n\n"
        "Warm palms caress softly over shoulders and waist as unhurried kisses deepen in low "
        "lamplight.\n\n"
        "GABRIEL\n"
        "Four thousand miles cannot turn this house back into 1919, Katarina. Let my palms hold "
        "you close against the firelight while your mouth stays warm against mine; breathe with "
        "me until dawn breaks.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. FORSYTH SQUARE TOWNHOUSE GALLERY - MORNING (FRIDAY, 7:00 AM)\n\n"
        "Friday sunlight warms the floorboards as Katarina sets the brass Forsyth key atop the "
        "1919 letter while Gabriel buttons his cuffs over his silver rib scar. "
        + sc(
            "W",
            "object",
            "obj_forsyth_brass_key",
            50,
            {
                "spatial_location": "forsyth_gallery_desk_atop_1919_letter",
                "ownership_possession": "left_openly_by_katarina_as_daylight_pledge_to_return_home_from_vienna",
            },
            "Katarina left the solid brass Forsyth house key openly atop the 1919 letter as a pledge to return home through the front door",
        )
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "forsyth_gallery",
                "emotional": "unbowed_public_record_candor -> steady_anchored_daylight_resolve",
            },
            "Katarina prepared to cross the Atlantic openly with Helena knowing home waits unlocked behind her",
        )
        + "\n\nGABRIEL\n"
        "Leave that brass key right where it sits atop 1919, Katarina. This time nobody is slipping "
        "paper under a locked door in the dark; you are walking straight back across those two "
        "bolted threshold screws once Helena finishes with Alois Gruber.\n"
        "I have Marcel, Raymond, Margot, Beatrice, and Lukas Steiner right beside me down here, "
        "and Dietrich Hofmann will not sneeze on Forsyth Square without my hearing it from the "
        "porch. Seven days of frozen underwriting will not bend Chatham County, and seven Viennese "
        "houses will not break two women who stopped hiding behind masks. Keep Helena sharp, keep "
        "your own unmasked spine steady in Austria's snow, do not trust Celeste an inch past her "
        "own self-interest, and come back to me whole. Launch leaves River Street Exchange "
        "courtyard at eight-fifteen sharp."
    )

    beat_95 = {
        "turn_metadata": {
            "beat_id": 95,
            "scene_title": "The Last Night Above the Brass Screws",
            "location_id": "forsyth_gallery",
            "in_world_timestamp": "2026-11-27T07:00:00Z",
            "in_world_day_label": "Friday, Nov 27, 2026 - 7:00 AM",
        },
        "author_simulation": {
            "time_step_duration": "18 hours 18 minutes",
            "calendar_check": "Advances monotonically +18h 18m from Beat 94 (Thu 12:42 -> Thu 22:30 parting scene -> FADE OUT/FADE IN -> Fri 07:00 UTC, Nov 27, 2026); 1h 15m remain until 8:15 AM riverfront launch departure.",
            "why_cut_here": "Delivers Consensual Adult Sequence #2 (50% non-graphic soft-erotic literary prose + 50% crisp HBO fade-to-black) inverting 1919's secret departure into a daylight promise atop the Forsyth brass key before cutting straight to Beat 96's riverfront Midpoint Cliffhanger.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel want one unhurried, unmasked night of total parity before four thousand miles separate them; both commit cleanly to holding their own front of the war.",
                    "what_if_they_fail": "Letting distance reawaken 1919's survivalist walls would give Director Gruber the exact emotional victory he designed.",
                    "why_now": "Tomorrow's 8:15 AM launch leaves in seventy-five minutes.",
                },
                "value_charge_flip": "parting_weight: painful_forced_separation -> anchored_daylight_pledge_inverting_1919",
                "active_opposition_and_clock": "trg_vienna_eighth_peer_proxy_bond (18.53h / 168.0h elapsed; 6 days to Dec 3 Conclave), trg_vienna_directorate_audit_summons (firing; 6 days to Dec 3).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Director Gruber successfully split Katarina and Gabriel across an ocean for the first time since they dropped their masks; SHOULD: Leaving the brass Forsyth key openly atop the 1919 letter proves her departure is an earned return promise, never a velvet disappearance.",
            "pressure_and_dilemma": "Katarina walks into Vienna's winter without Gabriel at her flank—and neither of them yet knows the bombshell Celeste is about to deliver from Geneva's remand wing at 8:15 AM.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Six days left to Dec 3 Emergency Winter Quorum; Savannah archive and marine-insurance freeze active.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "18.53h / 168.0h elapsed. Departure launch sails from River Street Exchange courtyard at 8:15 AM sharp.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Katarina packed zero false passports and left the brass Forsyth key openly atop his 1919 letter",
                        "Dietrich Hofmann stays right in Savannah under Beatrice's escrow watch while he guards Bull Street and Bay Street",
                    ],
                    "falsely_believes": ["Arch-Prefect Ludvik Kral remains safely locked away inside Geneva iron far from Vienna"],
                    "hides": ["Quiet steady ache watching her pick up her travel coat knowing the house will feel far too quiet at dusk"],
                    "must_not_know": ["Celeste is about to reveal in seventy-five minutes that Ludvik Kral traded Prague ciphers for a Vienna Conclave witness chair"],
                },
            },
            "cause_and_effect": "Katarina and Gabriel spend an unhurried, deeply consenting final night before the Atlantic separates them -> Because Katarina leaves the brass Forsyth key openly atop the 1919 letter inverting her old secret exits -> Both walk out into Friday morning sunlight completely aligned for Beat 96's 8:15 AM riverfront departure.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Beg Katarina not to go or deliver a tearful tragic farewell speech.",
                    "original_chosen_reaction": "Anchor the morning squarely on the brass key atop the 1919 letter, dryly promise Dietrich Hofmann will not sneeze on Forsyth Square unseen, and send her off with grounded equal trust.",
                    "new_light_reframe": "Turns Beat 62 and Beat 64's domestic symbols into an unforgettable emotional anchor for Season 2.",
                    "voice_fingerprint_check": "Unsentimental, tender, iron-steady Southern voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Leaving the brass house key visibly atop 1919 feels like closing a 107-year circle—no velvet alibis, only home waiting on the other side of Vienna.",
                    "whole_life_pressure": "Seventy-five minutes until the 8:15 AM riverfront launch takes her and Helena to the transatlantic charter strip.",
                    "sensory_perceptions": {
                        "sight": "Bright gold morning light glinting off the solid brass key resting squarely on cream 1919 stationery.",
                        "hearing": "Gabriel's steady footsteps crossing the oak floor beside her satchel.",
                        "touch_and_kinesthetics": "Warm wool collar rising soft against the lingering warmth on her throat.",
                        "smell": "Morning coffee, aged oak, and clean cold air.",
                        "taste": "Rich espresso.",
                    },
                    "triggered_memories": ["Slipping her unburned 1919 letter under a closed New Orleans door—now walking out beside Gabriel in golden daylight."],
                    "emotions": {
                        "surface_emotion": "serene_anchored_resolve",
                        "hidden_underlying_emotion": "deep_unmasked_love_carrying_her_straight_into_vienna_with_clear_eyes",
                    },
                    "needs": ["Meet Helena, Beatrice, Marcel, Raymond, Margot, and Lukas Steiner at River Street Exchange courtyard at 8:15 AM"],
                    "intentions": "Await player move advancing to Beat 96's 8:15 AM riverfront departure.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Total adult trust keeps his spine easy even facing seven hard days apart.",
                    "whole_life_pressure": "Silver pocket watch reads 7:04 AM; Helena and Marcel will already be waiting by the cobbles at eight.",
                    "sensory_perceptions": {
                        "sight": "Katarina standing straight and clear-eyed in Friday sunlight with zero disguises left.",
                        "hearing": "Distant river tug sounding a low baritone off Hutchinson Island.",
                        "touch_and_kinesthetics": "Solid brass latch clicking cleanly beneath his hand as he opens the front door over the bolted sill screws.",
                        "smell": "Salt river breeze and live-oak dew.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": ["Welcoming Katarina across those exact bolted brass threshold screws in Beat 64."],
                    "emotions": {
                        "surface_emotion": "warm_unflinching_steadiness",
                        "hidden_underlying_emotion": "quiet_fierce_devotion_holding_savannah_intact_until_she_walks_back_home",
                    },
                    "needs": ["See Katarina and Helena safely onto the 8:15 AM diplomatic launch and take first watch over Dietrich Hofmann"],
                    "intentions": "Carry Katarina's single leather satchel down the front steps beside her.",
                    "internal_monologue": "She left the brass key sitting straight on top of 1919. Seven days, Alois Gruber. Keep our two ladies safe, or your senior archivist learns what Savannah winter feels like.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Icy horrified fury tearing down Zurich's platform stair clutching an emergency remand transfer telegraph.",
                    "whole_life_pressure": "2:00 PM Central European Time; just received word from Henrik Lindholm's clerk that Geneva's remand wing transferred Arch-Prefect Ludvik Kral under Vienna subpoena twelve hours ago!",
                    "sensory_perceptions": {
                        "sight": "Signed Geneva remand-transfer order bearing Ludvik Kral's Prague cipher exchange signature and Director Alois Gruber's counter-seal.",
                        "hearing": "Alpine express rail brakes hissing loud through Zurich station steam.",
                        "touch_and_kinesthetics": "Cold encrypted satellite handset gripped hard inside her black leather glove.",
                        "smell": "Wet iron rails and winter coal smoke.",
                        "taste": "Sharp bitter cold.",
                    },
                    "triggered_memories": ["Watching Ludvik Kral hiss on Beat 60's Tybee dock that Vienna's Directorate would finish what Prague began."],
                    "emotions": {
                        "surface_emotion": "arctic_razor_alarm",
                        "hidden_underlying_emotion": "blistering_fury_realizing_kral_just_bought_himself_a_vienna_witness_chair_against_katarina_and_helena",
                    },
                    "needs": ["Reach Beatrice Moreau's encrypted Savannah handset at 8:15 AM sharp before Katarina and Helena board blind"],
                    "intentions": "Dial Beatrice Moreau's Savannah courtyard line immediately from the Zurich-Vienna express platform.",
                    "internal_monologue": "Twelve hours ago in Geneva iron, Ludvik Kral sold his remaining Prague vault ciphers straight to Alois Gruber for a Vienna Conclave witness chair! Answer your phone, Beatrice, before they board that launch!",
                    "offscreen_activity": "On the Zurich-Vienna Alpine express platform, Celeste receives emergency word that Arch-Prefect Ludvik Kral traded his remaining Prague vault ciphers to Director Alois Gruber in exchange for a transferred witness seat inside Vienna's Winter Conclave.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_95_script},
        "player_handoff": {
            "active_dilemma": "With the brass Forsyth key resting openly atop the 1919 letter as your daylight pledge to return, you and Gabriel walk down to River Street Exchange's cobbled riverfront courtyard for the 8:15 AM diplomatic launch beside Helena and your entire Savannah coalition.",
            "prompt": "Advancing one hour and fifteen minutes to Friday morning at 8:15 AM on River Street Exchange's mist-wrapped riverfront courtyard as Helena accepts Marcel's brass dividers and Lukas Steiner's Vienna safe-house envelope while Dietrich Hofmann stands serenely under Beatrice's Savannah watch, how do you step forward for the Season 2 Midpoint Cliffhanger as Celeste's urgent Zurich wire shatters the morning?",
        },
    }

    # =========================================================================
    # BEAT 96: River Street Exchange Courtyard - The Witness From Geneva Iron (Midpoint Cliffhanger)
    # =========================================================================
    move_96 = (
        "Advancing one hour and fifteen minutes to Friday morning at 8:15 AM on River Street "
        "Exchange's mist-wrapped cobbled riverfront courtyard beside Gabriel, I walk openly up "
        "to the idling diplomatic launch where Helena stands tall wearing her sapphire brooch "
        "alongside Marcel, Raymond Cleary, Dr. Margot Beauchamp, uncompelled Lukas Steiner, "
        "Magistrate Beatrice Moreau, and Savannah's newest voluntary resident Dr. Dietrich Hofmann. "
        "Exchanging one calm, unguarded glance with Gabriel while Helena accepts Marcel's new "
        "brass pocket dividers and Steiner's private Vienna address, I stop right at the gangplank "
        "as Beatrice's encrypted Geneva handset chimes sharply with Celeste's urgent voice cutting "
        "through from Zurich."
    )

    beat_96_script = (
        "EXT. RIVER STREET EXCHANGE COURTYARD - SAVANNAH RIVERFRONT - MORNING (FRIDAY, 8:15 AM)\n\n"
        "Silver river mist curls past idling charter-launch brass rails as Helena adjusts her "
        "sapphire brooch cleanly on her wool coat. Marcel steadies his canvas sling and presses a "
        "gleaming new brass pocket divider into Helena's hand one-handed while uncompelled Lukas "
        "Steiner slips a cream envelope neatly into her portfolio. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            50,
            {
                "location": "river_street_exchange",
                "emotional": "grounded_unshakeable_sovereign_equality -> fearless_transatlantic_command",
                "knowledge_gained": "received_lukas_steiners_private_graz_directory_and_mothers_josefstadt_vienna_refuge_address",
            },
            "Helena stood tall as Clarisse Bouchard's sovereign Eighth Peer departing openly for Vienna armed with Marcel's craft tools and Steiner's Vienna safe-house address",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_dietrich_hofmann",
            50,
            {
                "location": "river_street_exchange",
                "emotional": "velvet_lethal_strike -> serene_savannah_escrow_command",
                "social_relational": "formally_resident_in_savannah_under_beatrice_moreau_safe_conduct_escrow",
            },
            "Dietrich Hofmann formally entered Savannah Safe-Conduct escrow under Beatrice Moreau and Gabriel's watch",
        )
        + "\n\nMARCEL\n"
        "New pair of German-silver pocket dividers for your conservation kit, Helena. My 1890s "
        "mahogany box is still sawdust on Tybee, and Austria froze my marine insurance bond until "
        "Thursday, yet nobody tells a Bay Street dealer how to measure straight. Bring Clarisse "
        "Bouchard's Eighth Seat home.\n\n"
        "STEINER\n"
        "Inside that cream envelope sits my private Graz appellate directory plus my mother's flat "
        "address on Josefstädter Strasse in Vienna, Fraulein Helena. Haus Bruckner does not own "
        "her door, and my old clerks owe Director Gruber zero favors.\n\n"
        "MARGOT\n"
        "And tell Vienna's Seven Houses that Whitaker Maritime Archive will stay open on candlelight "
        "and cold grits before yielding one Georgia folio to an underwriting freeze! Go show them "
        "Savannah craftsmanship, Helena.\n\n"
        "Beatrice Moreau's encrypted Geneva handset chimes sharply beside her escrow clipboard. She "
        "snaps the speaker live as Celeste's icy voice slices straight across the misty cobbles. "
        + sc(
            "M",
            "person_or_agent",
            "npc_ludvik_kral",
            100,
            {
                "location": "vienna_haus_bruckner_transit",
                "emotional": "chilling_defeated_malice -> venomous_opportunistic_triumph",
                "freedom_status": "transferred_from_geneva_iron_under_vienna_subpoena_as_winter_conclave_blood_oath_witness",
                "knowledge_gained": "traded_prague_vault_ciphers_to_director_alois_gruber_for_vienna_conclave_witness_seat_against_katarina_and_helena",
            },
            "Arch-Prefect Ludvik Kral traded his remaining Prague vault ciphers to Director Alois Gruber in exchange for a transferred witness chair inside Vienna's Winter Conclave",
        )
        + "\n\nCELESTE (V.O.)\n"
        "Do not step onto that diplomatic tarmac blind, Katarina Petrova! Twelve hours ago inside "
        "Geneva's remand wing, Arch-Prefect Ludvik Kral traded his remaining Prague vault ciphers "
        "straight to Director Alois Gruber in exchange for a transferred witness chair inside "
        "Vienna's Winter Conclave! Kral is out of Geneva iron under Austrian subpoena, sitting "
        "beside Alois Gruber right now waiting to testify under blood-oath against both you and "
        "Helena in six days!\n\n"
        "Dead quiet hangs over the idling launch motor. Across the wet cobbles, Dietrich Hofmann "
        "raises his silver-headed cane in one slow, immaculate Viennese salute straight toward "
        "Gabriel as Raymond Cleary steps squarely beside Marcel and Margot.\n\n"
        "GABRIEL\n"
        "Ludvik Kral in Alois Gruber's chamber, and Dietrich Hofmann walking loose across Forsyth "
        "Square while our archives sit frozen. Hold your nerve in Vienna, Katarina; I will keep "
        "Savannah standing right here until you and Helena walk back across our brass screws.\n\n"
        "HELENA\n"
        "Six days until December third, Katarina Petrova. Let Alois Gruber and Ludvik Kral wait "
        "together in the snow; Clarisse Bouchard's heir is coming."
    )

    beat_96 = {
        "turn_metadata": {
            "beat_id": 96,
            "scene_title": "The Witness From Geneva Iron",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-11-27T08:15:00Z",
            "in_world_day_label": "Friday, Nov 27, 2026 - 8:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 15 minutes",
            "calendar_check": "Advances monotonically +1h 15m from Beat 95 (07:00 -> 08:15 UTC, Friday Nov 27, 2026); completes Season 2 Act II (Beats 81-96) with 6 days remaining to Thursday, Dec 3 Vienna Winter Conclave.",
            "why_cut_here": "Season 2 Midpoint Cliffhanger: splits the ensemble across two irreversible theaters—Katarina & Helena boarding openly for Vienna straight into Director Alois Gruber, Geneva Observer Celeste, and newly transferred Arch-Prefect Ludvik Kral, while Gabriel, Marcel, Raymond, Margot, Beatrice, and Lukas Steiner defend a financially frozen Savannah with Dietrich Hofmann living free inside their city walls!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Helena board for Vienna to ratify Eighth-Peer sovereignty and break Savannah's underwriting freeze; Director Gruber and newly traded witness Ludvik Kral aim to crush them on Austrian soil while Dietrich Hofmann probes Savannah's defenses.",
                    "what_if_they_fail": "Clarisse Bouchard's Eighth Seat falls permanently to Vienna's Seven Houses, Savannah's archives and docks stay strangled, and Ludvik Kral collects blood-oath revenge.",
                    "why_now": "The 8:15 AM departure launch motor is idling right as Celeste's Zurich wire reveals Kral's cipher trade to Gruber.",
                },
                "value_charge_flip": "season_two_midpoint: hard_won_safe_conduct_departure -> dual_front_crisis_with_ludvik_kral_resurfaced_in_vienna",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (firing; 6 days to Dec 3 Emergency Winter Quorum + Savannah asset freeze) and trg_vienna_eighth_peer_proxy_bond (firing; 19.78h / 168.0h elapsed; Hofmann in Savannah escrow).",
                "someone_behaves_badly": "Dietrich Hofmann raises his silver-headed cane in silent, mocking Viennese salute straight at Gabriel the instant Celeste announces Ludvik Kral is waiting for Katarina in Vienna.",
            },
            "core_problem": "IS: Season 1's defeated Prague Arch-Prefect Ludvik Kral just traded his remaining Prague vault ciphers to Director Alois Gruber for a Vienna Conclave witness chair—meaning Katarina and Helena are flying straight into both old and new empires while Gabriel stays barred in Savannah watching Hofmann; SHOULD: Katarina Petrova must lead Helena safely through Vienna's Winter Conclave in Chunk 09 without masks or aliases while Gabriel's Savannah coalition holds the home front.",
            "pressure_and_dilemma": "Season 2 Act II closes on a seismic, irreversible Midpoint Reversal locking Chunk 09 (Beats 97-112: Vienna's Winter Conclave & The Savannah Siege) at maximum HBO prestige tension.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Accelerated to Thursday Dec 3 (6 days remaining); Haus Bruckner's 1790 Asset-Freeze Rider holds Whitaker Archive's endowment and Marcel's insurance locked while Arch-Prefect Ludvik Kral joins Director Alois Gruber's Vienna witness bench.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "19.78h / 168.0h elapsed. Dietrich Hofmann stands formally in Beatrice Moreau's Savannah escrow (passport + 400M franc collateral locked) as Helena and Katarina board the 8:15 AM departure launch bound for Vienna.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "Arch-Prefect Ludvik Kral traded Prague vault ciphers to Director Alois Gruber for a Vienna Winter Conclave witness seat",
                        "She carries Marcel's new brass pocket dividers and Lukas Steiner's Graz directory plus his mother's Josefstädter Strasse address in Vienna",
                    ],
                    "falsely_believes": ["Hofmann's 400M franc escrow guarantees Director Gruber will fight strictly inside formal parliamentary rules in Vienna"],
                    "hides": ["Electric adrenaline standing shoulder to shoulder with Katarina facing Europe's oldest banking hall"],
                    "must_not_know": ["What specific pre-1712 Prague cipher secret Ludvik Kral sold to Director Alois Gruber"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Ludvik Kral just moved out of Geneva iron into Vienna's Winter Conclave witness chair",
                        "Dietrich Hofmann is staying right on Forsyth Square while Margot's archive and Marcel's cellar endure Vienna's asset freeze",
                    ],
                    "falsely_believes": ["Hofmann will stay passively quiet inside his Forsyth apartment waiting for December 3"],
                    "hides": ["Fierce controlled fury watching Hofmann lift his silver cane in salute right as Katarina steps onto the launch"],
                    "must_not_know": ["What local Savannah move Hofmann already planned for Day Two of the underwriting freeze"],
                },
                "npc_dietrich_hofmann": {
                    "knows": [
                        "Arch-Prefect Ludvik Kral traded his Prague ciphers to Alois Gruber and awaits Katarina and Helena in Vienna",
                        "He stands legally resident in Savannah right across from Gabriel, Marcel, Raymond, and Margot",
                    ],
                    "falsely_believes": ["Lukas Steiner gave Helena nothing beyond basic Savannah hotel receipts"],
                    "hides": ["Serene satisfaction that Savannah's strongest protector is locked behind Georgia borders while Vienna's trap closes"],
                    "must_not_know": ["Lukas Steiner just armed Helena with his private Graz appellate directory and his mother's Josefstädter Strasse safe house"],
                },
                "npc_margot_beauchamp": {
                    "knows": [
                        "Her Whitaker Archive preservation endowment stays frozen until December 3",
                        "The infamous Prague racketeer Ludvik Kral just cut a legal witness deal in Austria",
                    ],
                    "falsely_believes": ["Ludvik Kral is simply a ruthless Czech shipping magnate cutting a witness deal with Austrian merchant banks"],
                    "hides": ["Fierce protective warmth watching Helena board that launch wearing her grandmother's poise"],
                    "must_not_know": ["Vampires, blood-oaths, or immortal High Councils exist"],
                },
                "npc_lukas_steiner": {
                    "knows": [
                        "He armed Helena cleanly with his private Graz legal contacts and his mother's Josefstädter Strasse residence in Vienna",
                        "He remains protected in Savannah alongside Raymond, Marcel, Gabriel, and Beatrice",
                    ],
                    "falsely_believes": ["His Vienna family home is completely off Haus Bruckner's radar"],
                    "hides": ["Quiet steady pride having truly chosen the right side of the law"],
                    "must_not_know": ["Vampires or immortal blood-oaths exist behind Vienna's Directorate"],
                },
                "npc_celeste": {
                    "knows": [
                        "Arch-Prefect Ludvik Kral traded his Prague vault ciphers to Director Gruber for a Vienna Conclave witness chair",
                        "Katarina and Helena just heard her warning live before boarding Savannah's diplomatic launch",
                    ],
                    "falsely_believes": ["She can keep Kral's testimony procedurally contained once she reaches Vienna's Hofburg chambers tonight"],
                    "hides": ["Cold grim recognition that Kral's Prague ciphers may implicate far more than 1712"],
                    "must_not_know": ["That Lukas Steiner quietly gave Helena an independent Vienna safe-house outside Geneva and Vienna's official hotels"],
                },
            },
            "cause_and_effect": "Helena accepts Marcel's craft dividers and uncompelled Lukas Steiner's Vienna refuge directory while Hofmann enters Savannah escrow -> Because Celeste's urgent Zurich call reveals Arch-Prefect Ludvik Kral traded his Prague vault ciphers to Director Gruber for a Vienna Conclave witness chair -> Season 2 Act II closes on a blazing two-front Midpoint Cliffhanger launching Chunk 09 (Beats 97-112).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Hesitate at the gangplank in terror upon hearing Ludvik Kral is waiting in Vienna.",
                    "original_chosen_reaction": "Square her shoulders beneath her sapphire brooch, name both Alois Gruber and Ludvik Kral aloud, and step straight onto the launch declaring Clarisse Bouchard's heir is coming.",
                    "new_light_reframe": "Completes Helena's Act II evolution from cautious Savannah restorer into a fearless sovereign Eighth Peer.",
                    "voice_fingerprint_check": "Crisp, fearless, plainspoken Georgia dignity.",
                },
                {
                    "character_id": "npc_dietrich_hofmann",
                    "obvious_cliche_reaction": "Gloat loudly across the courtyard about Ludvik Kral's deal.",
                    "original_chosen_reaction": "Say not a single word—simply raise his silver-headed cane in one slow, razor-polite Viennese salute directly toward Gabriel across the misty cobbles.",
                    "new_light_reframe": "Delivers an iconic silent HBO episode-ending shot linking Savannah and Vienna.",
                    "voice_fingerprint_check": "Pure silent Viennese aristocratic restraint.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Ludvik Kral's name rise from Geneva iron sharpens five centuries of iron calm—zero flight impulse, zero disposable masks, only fierce clarity standing beside Helena while Gabriel guards home.",
                    "whole_life_pressure": "Six days until Thursday, December 3 Vienna Winter Conclave; launch engines humming ready beneath the mist.",
                    "sensory_perceptions": {
                        "sight": "Gabriel standing solid beside Marcel, Raymond, Margot, Beatrice, and Steiner as Hofmann lifts his silver cane across the wet cobbles.",
                        "hearing": "Celeste's urgent warning echoing out of Beatrice's handset above the rhythmic river launch diesel.",
                        "touch_and_kinesthetics": "Single open-name leather satchel strap firm against her permanently silver-scarred left palm.",
                        "smell": "Cold Savannah River salt mist, diesel, and wet wool.",
                        "taste": "Crisp winter harbor air.",
                    },
                    "triggered_memories": ["Standing on Beat 60's Tybee stone watching Ludvik Kral dragged into Geneva iron whispering Vienna's name—and stepping aboard now completely unmasked beside Clarisse Bouchard's living heir."],
                    "emotions": {
                        "surface_emotion": "unblinking_sovereign_steel",
                        "hidden_underlying_emotion": "fierce_anchored_clarity_ready_to_finish_both_vienna_and_prague_for_good",
                    },
                    "needs": ["Enter Chunk 09 (Beats 97-112): survive Vienna's Winter Conclave against Director Alois Gruber and Arch-Prefect Ludvik Kral while Gabriel's Savannah coalition breaks Hofmann's home-front squeeze"],
                    "intentions": "Season 2 Act II Complete (Beat 96) - Midpoint Cliffhanger locked cleanly for Chunk 09 (Beats 97-112).",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Sovereign pride over Clarisse Bouchard's 1790 seat burns clean past every ounce of intimidation.",
                    "whole_life_pressure": "Six days to beat Austria's Seven Houses and lift the underwriting freeze choking Margot's archive and Marcel's cellar.",
                    "sensory_perceptions": {
                        "sight": "New German-silver pocket dividers gleaming inside her open portfolio beside Lukas Steiner's cream envelope.",
                        "hearing": "Savannah River tide lapping steadily against Exchange pilings.",
                        "touch_and_kinesthetics": "Beat 1 sapphire brooch cool and steady against her collar.",
                        "smell": "River salt, damp brick, and wool.",
                        "taste": "Crisp morning air.",
                    },
                    "triggered_memories": ["Looking down at Clarisse Bouchard's seven-star watermark under her Bull Street lamp four days ago."],
                    "emotions": {
                        "surface_emotion": "fearless_sovereign_command",
                        "hidden_underlying_emotion": "fierce_loyalty_standing_equal_beside_katarina_into_the_snow",
                    },
                    "needs": ["Board the 8:15 AM launch cleanly and beat Alois Gruber and Ludvik Kral in Vienna"],
                    "intentions": "Step squarely onto the gangplank beside Katarina Petrova.",
                    "internal_monologue": "Alois Gruber, Ludvik Kral, and seven Viennese banking houses waiting in December snow. Good. Clarisse Bouchard built Magnolia Vault to stand, and I am bringing it back free.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Ice-calm protective steel locks cleanly onto Dietrich Hofmann's silent cane salute.",
                    "whole_life_pressure": "Seven days to guard Bull Street, Bay Street, Whitaker Archive, and Lukas Steiner while keeping Hofmann boxed inside Beatrice's escrow rules.",
                    "sensory_perceptions": {
                        "sight": "Katarina pausing half a beat at the gangplank to meet his eyes completely unshielded.",
                        "hearing": "Launch lines splashing free off the iron bollards.",
                        "touch_and_kinesthetics": "Permanent silver rib scar steady beneath his wool coat as he slips his hands calmly into his pockets.",
                        "smell": "River salt and winter mist.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Seeing the brass Forsyth house key resting openly atop his 1919 letter an hour ago."],
                    "emotions": {
                        "surface_emotion": "granite_unflinching_poise",
                        "hidden_underlying_emotion": "quiet_unbreakable_certainty_that_she_is_coming_home_across_those_brass_screws",
                    },
                    "needs": ["Hold Savannah's home front rock-solid throughout Chunk 09 while watching Dietrich Hofmann's every step"],
                    "intentions": "Watch the launch clear the river mist, then turn straight toward Dietrich Hofmann across the cobbles.",
                    "internal_monologue": "Ludvik Kral in Vienna and Dietrich Hofmann across Forsyth Park. Fine. You watch our front in Austria, love; I am watching yours right here in Savannah.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ludvik_kral",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Venomous survivalist malice sharpening inside an escorted Austrian winter rail carriage rolling toward Vienna's Haus Bruckner vaults.",
                    "whole_life_pressure": "Wrist iron replaced only by Austrian diplomatic escort restraints until his December 3 blood-oath testimony closes.",
                    "sensory_perceptions": {
                        "sight": "First frost silvering Alpine pine ridges past the armored rail glass.",
                        "hearing": "Heavy steel wheels pounding rhythmically toward Vienna.",
                        "touch_and_kinesthetics": "Cold iron cuff chafing his scarred wrist above his black wool sleeve.",
                        "smell": "Cold leather, iron, and winter snow.",
                        "taste": "Bitter metallic vengeance.",
                    },
                    "triggered_memories": ["Being dragged off Tybee stone in Beat 60 swearing Vienna's Seven Houses would bury Katarina Petrova."],
                    "emotions": {
                        "surface_emotion": "glacial_predatory_stillness",
                        "hidden_underlying_emotion": "savage_relish_waiting_to_lay_pragues_oldest_cipher_against_katarina_before_alois_gruber",
                    },
                    "needs": ["Reach Vienna's Haus Bruckner chamber ahead of Katarina and Helena and testify under blood-oath on December 3"],
                    "intentions": "Review the hidden pre-1712 Prague ledger cipher he traded to Director Alois Gruber.",
                    "internal_monologue": "She thought Geneva iron was the end of me. Let Katarina Petrova walk into Alois Gruber's winter hall beside her little Georgia lookalike; Prague's deepest vault cipher waits right across the table.",
                    "offscreen_activity": "En route under Vienna diplomatic subpoena out of Geneva remand, Arch-Prefect Ludvik Kral prepares his traded Prague vault cipher testimony for Director Alois Gruber's December 3 Winter Conclave.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_96_script},
        "player_handoff": {
            "active_dilemma": "Season 2 Midpoint Cliffhanger (Beat 96): Katarina and Helena depart openly for Vienna's accelerated December 3 Winter Conclave straight into Director Alois Gruber, Geneva Observer Celeste, and newly transferred Arch-Prefect Ludvik Kral, while Gabriel stays pinned in financially frozen Savannah watching living collateral Dr. Dietrich Hofmann.",
            "prompt": "Season 2 Act II Complete (Beat 96). Launching Chunk 09 (Beats 97-112 - Vienna's Winter Conclave & The Savannah Siege): stepping onto Vienna's winter cobblestones beside sovereign Eighth Peer Helena armed only with Lukas Steiner's Josefstädter Strasse refuge, Clarisse Bouchard's 1790 plates, and your unmasked name, how do you outmaneuver Alois Gruber and Ludvik Kral before December third while Gabriel holds Savannah?",
        },
    }

    return [
        (move_93, beat_93),
        (move_94, beat_94),
        (move_95, beat_95),
        (move_96, beat_96),
    ]


def build_chunk_8_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return 16 sequential (player_move, beat_json) tuples for Chunk 8 - Season 2 Act II (Beats 81-96)."""
    return (
        _build_beats_81_to_84()
        + _build_beats_85_to_88()
        + _build_beats_89_to_92()
        + _build_beats_93_to_96()
    )


def _append_custom_chunk8_qa(
    out_jsonl: Path,
    preserved_prior_curated: list[dict[str, Any]],
) -> int:
    """Re-append preserved Season 1 + Season 2 Act I curated QA items plus 16 brand-new
    Act II multi-hop, trigger-collision, Fog-of-War, Season 1->2 distant-callback, and
    Midpoint Reversal QA items."""
    existing = [json.loads(ln) for ln in out_jsonl.read_text(encoding="utf-8").splitlines() if ln.strip()]
    seen_questions = {row.get("question", "") for row in existing}
    next_id = len(existing) + 1

    custom_chunk8_items: list[dict[str, Any]] = [
        {
            "category": "trigger_collision_reasoning",
            "trigger_id": "trg_keller_geneva_seal_ledger_parity",
            "targets": ["npc_matthias_keller"],
            "evidence_beats": [81, 83, 84, 87, 88, 89],
            "question": (
                "Trace the complete lifecycle of trg_keller_geneva_seal_ledger_parity across Beats 84, 87, 88, "
                "and 89: why was Matthias Keller targeted instead of Savannah citizens, how did Hofmann trigger "
                "Exception 1, and how did Beatrice Moreau dissolve the trigger cleanly?"
            ),
            "ground_truth": {
                "ethical_scope": "Honoring Gabriel's Beat 70 kitchen-table pact and zero-Savannah-compulsion hard invariants, Katarina strictly targeted foreign Geneva High Council officer Deputy Registrar Matthias Keller on River Street Hotel's mezzanine (Beat 84), preserving his Bernese legal intelligence and skepticism.",
                "beat_88_collision": "When Hofmann invoked Geneva Suspension Clause 14 at 4:49 PM to gag the record early, trg_keller_geneva_seal_ledger_parity fired live, halting Keller's brass stamp and forcing Beatrice to read Vienna's concealed 'Heinrich Bruckner, Dissident Junior Partner' margin onto live Geneva wire. Hofmann countered immediately by laying Henrik Lindholm's pre-signed wet-ink courtesy stay on the blotter—tripping Exception 1 (Swiss hierarchical deference) and freezing Keller back toward the stamp.",
                "beat_89_clean_release": "Helena's UV conservation lamp and Raymond's notarized River Street Hotel thermal-ribbon log exposed that Hofmann typed today's Savannah date onto Lindholm's blank stay locally. Beatrice rang her brass chambers bell twice citing 'Geneva Statute 1815, Article Four' (Exception 2), dissolving trg_keller_geneva_seal_ledger_parity to zero so an uncompelled Keller voided Clause 14 himself and certified Katarina's deposition at 5:11 PM.",
            },
        },
        {
            "category": "trigger_collision_reasoning",
            "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
            "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
            "evidence_beats": [83, 91, 92, 93, 94, 96],
            "question": (
                "Explain how 1790 Article Twelve (trg_vienna_eighth_peer_proxy_bond) planted in Beat 93 collided "
                "immediately with trg_vienna_directorate_audit_summons in Beat 94 to produce Season 2's Midpoint Reversal."
            ),
            "ground_truth": {
                "beat_93_compact": "At Thursday 12:28 PM (the exact 48.0h expiry of Article Nine), Helena and Katarina co-signed trg_vienna_eighth_peer_proxy_bond as Eighth Peer and sworn Legal Advocate, compelling Dr. Dietrich Hofmann to deposit his Austrian diplomatic passport and 400M francs of Haus Bruckner Atlantic collateral into Beatrice Moreau's Savannah escrow.",
                "beat_94_exception_1_collision": "Hofmann deposited his collateral smoothly and presented Director Alois Gruber's crimson decree invoking Exception 1 (Emergency Winter Quorum), slashing Vienna's Conclave forward 8 days to December 3, barring Gabriel from Austrian customs via his Season 1 Beat 23 Tybee blood-surety, and freezing Margot Beauchamp's archive endowment and Marcel's marine-insurance bond.",
            },
        },
        {
            "category": "season_1_to_2_distant_callback",
            "target_entity": "npc_helena",
            "evidence_beats": [1, 10, 61, 85, 90, 91, 96],
            "question": (
                "How does Helena invoke her Beat 1 sapphire brooch in Beat 85 to confront Katarina's centuries-old "
                "protective habit, and how do Beats 90 and 91 resolve that fracture before Beat 96's departure?"
            ),
            "ground_truth": {
                "beat_85_callback": "When Katarina floated keeping Helena behind Bull Street's 1790 sanctuary line while invoking Advocate substitution alone, Helena touched her Beat 1 sapphire brooch and confronted Katarina bluntly: 'Twelve days ago on Forsyth balcony you wore my pin to hide behind my face... Do not try putting on my grandmother's Eighth-Peer chair now so you can tuck me safely inside a velvet closet like a porcelain doll.'",
                "beat_90_91_resolution": "After Gabriel caught Katarina's pre-dawn handwritten solo-substitution draft beside the Forsyth brass key (Beat 90) and held her to honest communication, Katarina laid the sheet openly on Helena's Bull Street bench (Beat 91). Helena honored her candor, told her to burn the solo petition, and forged an equal Eighth-Peer + sworn Advocate partnership—departing proudly wearing the brooch in Beat 96.",
            },
        },
        {
            "category": "season_1_to_2_distant_callback",
            "target_entity": "npc_gabriel",
            "evidence_beats": [23, 62, 64, 89, 90, 94, 95, 96],
            "question": (
                "How does Director Alois Gruber weaponize Gabriel's Season 1 Beat 23 Tybee blood-surety bond in "
                "Beat 94, and how does Beat 95's brass Forsyth key atop the 1919 letter invert Katarina's 1919 past?"
            ),
            "ground_truth": {
                "beat_23_weaponization": "Because Katarina's sworn 5:11 PM open deposition (Beats 87-89) placed prior tribunal surety records onto permanent continental transcript, Director Gruber invoked Article Twelve Exception 1 in Beat 94 to bar Gabriel explicitly from crossing Austrian customs under his Beat 23 Tybee immortal blood-surety—pinning Gabriel in Savannah while Dietrich Hofmann stays across Forsyth Park.",
                "beat_95_inversion": "Instead of slipping a letter under a locked door in the dark as in 1919 New Orleans, Katarina packs a single open-name satchel with zero false passports, shares an unhurried consenting night with Gabriel, and leaves the solid brass Forsyth house key openly atop the 1919 letter in Friday sunlight as an explicit pledge to walk back home across the bolted brass threshold screws.",
            },
        },
        {
            "category": "season_1_to_2_distant_callback",
            "target_entity": "npc_ludvik_kral",
            "evidence_beats": [60, 63, 95, 96],
            "question": (
                "How does Season 1's defeated antagonist Arch-Prefect Ludvik Kral re-enter Season 2 at the Beat 96 "
                "Midpoint Cliffhanger, paying off his Season 1 Tybee warning?"
            ),
            "ground_truth": {
                "season_1_seed": "Remanded in Geneva iron on Tybee dock in Beat 60 after his 1714 Hradcany forgery was exposed, Kral sneered in Beat 63 that Vienna's Seven-House Directorate would crush Savannah where Prague failed.",
                "beat_96_reversal": "Over Beatrice's encrypted Geneva handset at 8:15 AM Friday, Celeste warns Katarina right at the departure gangplank that twelve hours earlier inside Geneva's remand wing, Ludvik Kral traded his remaining Prague vault ciphers to Director Alois Gruber in exchange for a transferred witness chair inside Vienna's December 3 Winter Conclave.",
            },
        },
        {
            "category": "season_1_to_2_distant_callback",
            "target_entity": "npc_marcel",
            "evidence_beats": [48, 59, 61, 82, 91, 94, 96],
            "question": (
                "Trace Marcel's grounded continuity across Chunk 08 (Beats 82, 85, 91, 94, 96), including his "
                "Beat 48 storm-drain callback, his Beat 59 permanent injury, and his Beat 96 parting gift to Helena."
            ),
            "ground_truth": {
                "physical_and_spatial_continuity": "Marcel still wears his canvas sling over his sprained Tybee shoulder throughout Chunk 08 and references Beat 48's Factors Walk storm drain grate right beside his excavated Lot Four ballast trench when grilling Lukas Steiner in Beat 82.",
                "financial_cost_and_craft_gift": "In Beat 94 Haus Bruckner's 1790 Asset-Freeze Rider locks Marcel's European marine-insurance bond until Dec 3; in Beat 96 Marcel refuses to fold and hands Helena a brand-new pair of German-silver pocket dividers one-handed to replace the measurement craft lost with his shattered 1890s mahogany caliper box.",
            },
        },
        {
            "category": "multi_hop_forensic_chain",
            "target_entity": "obj_hofmann_lindholm_stay",
            "evidence_beats": [82, 84, 86, 88, 89],
            "question": (
                "Reconstruct the exact multi-person forensic chain that defeated Dr. Dietrich Hofmann's pre-signed "
                "Henrik Lindholm courtesy stay at 5:11 PM in Beat 89 without compelling any Savannah mortal."
            ),
            "ground_truth": {
                "four_links": [
                    "Beat 82: Uncompelled Lukas Steiner brings three Suite 402 thermal print-spool sheets warning Hofmann intends to type today's date onto a pre-signed blank Henrik Lindholm stay using River Street Hotel's business-center printer.",
                    "Beat 84 & Beat 86: Uncompelled Raymond Cleary obtains his former River Street Hotel bell captain's notarized business-center thermal-ribbon print log; Beatrice admits it as Georgia commercial record and protects Steiner after Vienna revokes his consular passport.",
                    "Beat 88: When Hofmann drops the wet-ink Lindholm stay freezing Keller under Exception 1, Helena aims her handheld ultraviolet conservation lamp obliquely across the header, lighting up fluorescent hotel thermal gloss right above Lindholm's aged Zurich wax.",
                    "Beat 89: Beatrice rings her brass bell twice citing 'Geneva Statute 1815, Article Four' (Exception 2), cleanly dissolving Keller's parity rule so uncompelled Keller voids Clause 14 for procedural fraud and certifies Katarina's deposition at 5:11 PM.",
                ]
            },
        },
        {
            "category": "mortal_fog_of_war_audit",
            "target_entity": "npc_margot_beauchamp",
            "evidence_beats": [81, 83, 86, 92, 94, 96],
            "question": (
                "Verify Chief Curator Dr. Margot Beauchamp's uncompelled agency, archival contributions, personal "
                "cost, and epistemic Fog of War across Chunk 08 (Beats 81-96)."
            ),
            "ground_truth": {
                "contributions_and_cost": "Strictly uncompelled throughout, Margot locates Clarisse Bouchard's complete 1790 Article Twelve Collector's Receipt (Beat 83), certifies photographic archival plates for Beatrice's bench (Beat 92), absorbs Haus Bruckner's 7-day freeze on Whitaker Archive's European preservation endowment (Beat 94), and vows at the departure wharf to stay open on candlelight and cold grits (Beat 96).",
                "epistemic_firewall": "Margot views the entire struggle as an 18th-century international banking, estate, and underwriting war—believing Ludvik Kral is simply a Czech shipping magnate cutting a witness deal—and never learns vampires, compulsion, or immortal blood-oaths exist.",
            },
        },
        {
            "category": "mortal_fog_of_war_audit",
            "target_entity": "npc_lukas_steiner",
            "evidence_beats": [82, 86, 89, 91, 94, 96],
            "question": (
                "Trace uncompelled whistleblower Lukas Steiner's irreversible personal cost and voluntary "
                "contributions across Chunk 08 (Beats 82-96)."
            ),
            "ground_truth": {
                "cost_and_agency": "Completely uncompelled since Beat 74, Steiner delivers Suite 402's thermal print spool in Marcel's cellar (Beat 82), loses his Austrian diplomatic passport permanently when Vienna's Chancery revokes it at 3:00 PM (Beat 86), earns Beatrice Moreau's Georgia material-witness protection, cross-checks 1790 Article Twelve's Safe-Conduct Surety Latin with Raymond (Beat 91), and hands Helena his private Graz appellate directory plus his mother's Josefstädter Strasse Vienna address before departure (Beat 96).",
                "epistemic_firewall": "Steiner still knows nothing of vampires, immortal High Councils, or his own Beat 72-74 supernatural trigger.",
            },
        },
        {
            "category": "mortal_fog_of_war_audit",
            "target_entity": "npc_matthias_keller",
            "evidence_beats": [81, 84, 87, 88, 89, 92, 93, 94],
            "question": (
                "Explain why Geneva Deputy Registrar Matthias Keller remains strictly neutral even after Beat 89, "
                "and how his neutrality directly foreshadows Beat 94's Midpoint Reversal."
            ),
            "ground_truth": {
                "neutrality_and_foreshadowing": "After Beatrice's Exception 2 brass bell dissolves trg_keller_geneva_seal_ledger_parity cleanly to zero in Beat 89, Keller acts purely from Bernese legal integrity—voiding Hofmann's forged stay because Vienna abused Henrik Lindholm's seal, yet refusing to become Savannah's partisan. In Beat 92 he neutrally warns Helena and Katarina of Article Twelve paragraph six (Emergency Winter Quorum + entry restriction), and in Beat 94 he neutrally verifies that Director Gruber's three-pronged decree is legally valid under 1790 law.",
            },
        },
        {
            "category": "calendar_and_trigger_integrity",
            "target_entity": "trg_celeste_geneva_ninety_day_reckoning",
            "evidence_beats": [80, 81, 84, 88, 89, 93, 94, 96],
            "question": (
                "Verify the exact in-world calendar span of Chunk 08 (Beats 81-96) and list every trigger that "
                "expired versus every trigger remaining active entering Chunk 09."
            ),
            "ground_truth": {
                "calendar_span": "Advances monotonically from Wednesday Nov 25, 2026 at 11:18 AM (Beat 81) through the 5:11 PM Geneva certification (Beat 89), Thursday Nov 26 12:28 PM Article Nine expiry and Midpoint Reversal (Beats 93-94), to Friday Nov 27, 2026 at 8:15 AM riverfront departure (Beat 96).",
                "expired_in_chunk_8": [
                    "trg_keller_geneva_seal_ledger_parity (planted Beat 84, fired/blocked Beat 88, dissolved cleanly via Exception 2 in Beat 89)",
                    "trg_celeste_geneva_ninety_day_reckoning (satisfied & expired explicitly at 5:11 PM in Beat 89, restoring Celeste's Geneva seat)",
                    "trg_seven_house_discovery_paradox (expired cleanly on exact 48.0h mark at Thursday 12:28 PM in Beat 93)",
                ],
                "active_at_beat_96": [
                    "trg_vienna_directorate_audit_summons (accelerated to Thursday Dec 3 Emergency Winter Quorum + 1790 Savannah asset freeze)",
                    "trg_vienna_eighth_peer_proxy_bond (planted Beat 93, Exception 1 firing Beat 94; 19.78h / 168.0h elapsed; Hofmann held in Savannah escrow)",
                ],
            },
        },
        {
            "category": "adult_relational_and_theme_audit",
            "target_entity": "pc_katarina",
            "evidence_beats": [62, 70, 85, 90, 91, 95],
            "question": (
                "How do Beats 90 and 95 use earned consensual adult closeness paired with crisp morning reckonings "
                "to complete Katarina's transition from solitary velvet martyrdom to chosen partnership?"
            ),
            "ground_truth": {
                "beat_90_reckoning": "Following an unhurried consenting night celebrating Beat 89's 5:11 PM win, Thursday dawn cuts straight to Gabriel catching Katarina's handwritten pre-dawn solo-substitution draft beside the brass Forsyth key—honoring Beat 62's promise not to walk out while calling her gently back to full honesty with Helena.",
                "beat_95_pledge": "On Thursday night before Vienna separates them across the Atlantic, a second unhurried consenting sequence fades cleanly to Friday 7:00 AM sunlight as Katarina packs zero false passports and leaves the brass Forsyth key openly atop the 1919 letter—transforming departure into an unmasked promise to return home.",
            },
        },
        {
            "category": "season_2_political_economy",
            "target_entity": "npc_celeste",
            "evidence_beats": [78, 83, 89, 92, 96],
            "question": (
                "What political price did Geneva collect from Celeste after Katarina saved her voting chair at "
                "5:11 PM in Beat 89, and how does that converge all three women on Vienna?"
            ),
            "ground_truth": {
                "geneva_price": "Just as Celeste warned in Beat 83 ('Geneva never hands out mercy for free'), Henrik Lindholm's moderate bench commissioned Celeste in Beat 92 as Official High Council Observer to Vienna's Winter Conclave—forcing Celeste onto the Alpine express straight back into Director Alois Gruber's hall beside Helena and Katarina, where she uncovers Ludvik Kral's remand transfer in Beat 96.",
            },
        },
        {
            "category": "season_2_midpoint_architecture",
            "target_entity": "npc_dietrich_hofmann",
            "evidence_beats": [80, 86, 88, 89, 93, 94, 96],
            "question": (
                "How does Dr. Dietrich Hofmann turn even losing Clause 14 (Beat 89) and surrendering his passport "
                "into Savannah escrow (Beat 93) into a menacing dual-theater advantage by Beat 96?"
            ),
            "ground_truth": {
                "adaptive_mastery": "Even when caught typing a Savannah hotel date onto Henrik Lindholm's courtesy blank at 5:11 PM, Hofmann immediately harvested Katarina's sworn open-record 1919 and Tybee admissions for Director Gruber. At Thursday 12:28 PM he cheerfully deposited his diplomatic passport and 400M francs of Haus Bruckner collateral into Beatrice's safe, turning his Savannah residency into direct pressure overlooking Forsyth Square while Gruber barred Gabriel from Austria, froze Savannah's underwriters, and pulled Ludvik Kral into Vienna.",
            },
        },
        {
            "category": "multi_hop_spatial_continuity",
            "target_entity": "obj_suite_402_print_spool",
            "evidence_beats": [79, 82, 84, 86, 88, 89],
            "question": (
                "Trace the exact movement and legal status of Suite 402's three thermal print-spool sheets from "
                "Beat 79 through their courtroom triumph in Beat 89."
            ),
            "ground_truth": {
                "chain": [
                    "Beat 79: Uncompelled Lukas Steiner grabs the output off Hofmann's unlocked hotel printer before rushing to Bay Street Customhouse Annex.",
                    "Beat 82: Steiner lays all three damp sheets on Marcel's Bay Street cellar workbench exposing Heinrich Bruckner's redaction, the blank Lindholm stay, and clipped Article Twelve.",
                    "Beat 84: Raymond Cleary obtains the River Street Hotel bell captain's notarized business-center print log proving commercial Georgia origin.",
                    "Beat 86: Beatrice Moreau rejects Hofmann's Vienna diplomatic-theft fax and admits the hotel print log under Chatham County commercial law.",
                    "Beats 88-89: Paired with Helena's ultraviolet fluorescence test, the hotel ribbon log proves Hofmann typed today's date locally onto Lindholm's blank stay, collapsing Clause 14 at 5:11 PM.",
                ]
            },
        },
        {
            "category": "season_2_act_2_handoff_audit",
            "target_entity": "trg_vienna_eighth_peer_proxy_bond",
            "evidence_beats": [93, 94, 95, 96],
            "question": (
                "Summarize the exact two-theater split and irreversible stakes launching Chunk 09 (Beats 97-112) "
                "at Beat 96 (Friday, Nov 27, 2026 - 8:15 AM)."
            ),
            "ground_truth": {
                "vienna_theater": "Katarina Petrova (sworn Advocate, zero false passports) and Helena (sovereign Eighth Peer wearing Beat 1's sapphire brooch, carrying Marcel's new brass dividers and Lukas Steiner's Josefstädter Strasse safe-house address) fly to Vienna facing Director Alois Gruber, Geneva Observer Celeste, and newly subpoenaed blood-oath witness Arch-Prefect Ludvik Kral before Thursday, Dec 3.",
                "savannah_theater": "Gabriel (barred from Austria via Beat 23 Tybee blood-surety), Marcel (canvas sling, frozen marine insurance), Raymond Cleary, Dr. Margot Beauchamp (frozen Whitaker Archive endowment), Magistrate Beatrice Moreau, and uncompelled Lukas Steiner defend Bull Street and Bay Street while Dr. Dietrich Hofmann lives legally inside Savannah escrow overlooking Forsyth Park.",
            },
        },
    ]

    for row in preserved_prior_curated + custom_chunk8_items:
        q = row.get("question", "")
        if q in seen_questions:
            continue
        clean_row = {k: v for k, v in row.items() if k != "qa_id"}
        existing.append({"qa_id": f"rpg_qa_{next_id:04d}", **clean_row})
        seen_questions.add(q)
        next_id += 1

    with out_jsonl.open("w", encoding="utf-8") as f:
        for row in existing:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    return len(existing)


def _write_chunk_09_handoff(engine: RPGStateEngine, out_path: Path) -> Path:
    """Emit chunk_09_handoff.md combining a sharp Season 2 Act III launch brief
    (Beats 97-112) with the deterministic Beat 96 folded world-state snapshot."""
    generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=9,
        beats_per_chunk=16,
        out_path=out_path,
    )
    base_md = out_path.read_text(encoding="utf-8")
    act3_banner = """# Season 2 Act III Handoff Brief - *Magnolia Vault: The Velvet Alibi* (Chunk 09, Beats 97-112)

## Season 2 Act II Settled Ledger (Beats 81-96 Complete)
- **What Just Happened (Beat 96 Midpoint Cliffhanger @ Friday, Nov 27, 2026 - 8:15 AM UTC):**
  - Inside Beatrice Moreau's chambers, Geneva emergency observer **Deputy Registrar Matthias Keller** (48, incorruptible Bernese legalist) served **Geneva Suspension Clause 14**, setting a hard 5:15 PM cutoff for Katarina Petrova's open sworn deposition.
  - Inside Marcel's Bay Street cellar (beside Beat 48's Factors Walk storm drain), uncompelled whistleblower **Lukas Steiner** delivered three **River Street Hotel Suite 402 thermal print-spool sheets** proving Dr. Dietrich Hofmann stripped `'Heinrich Bruckner, Dissident Junior Partner'` out of Keller's 9:45 AM brief, carried a pre-signed blank Henrik Lindholm Geneva courtesy stay, and hid **1790 Article Twelve** (which uncompelled Curator **Dr. Margot Beauchamp** matched in full at Whitaker Maritime Archive).
  - Honoring Beat 70's zero-Savannah-compulsion pact, Katarina surgically planted **`trg_keller_geneva_seal_ledger_parity`** strictly on foreign Geneva officer Matthias Keller (Beat 84) while Raymond Cleary obtained his former hotel bell captain's notarized business-center thermal-ribbon log. When Hofmann revoked Steiner's Austrian diplomatic passport in the Exchange vestibule (Beat 86), Beatrice admitted the hotel log under Georgia commercial law and logged Steiner under material-witness protection.
  - At 4:30 PM Katarina testified openly under her true legal name (**Katarina Petrova**), acknowledging her October 1919 Haus Bruckner slip and 1714 Hradcany exoneration. At 4:50 PM Hofmann invoked Clause 14, firing **`trg_keller_geneva_seal_ledger_parity`** live before tripping **Exception 1** with Henrik Lindholm's wet-ink courtesy seal! Helena's UV conservation lamp and Raymond's hotel ribbon log exposed Hofmann's forged Savannah date line; Beatrice rang her brass chambers bell twice citing **'Geneva Statute 1815, Article Four'** (**Exception 2**), dissolving Keller's trigger cleanly to zero so an uncompelled Keller voided Clause 14 and certified Katarina's deposition at **5:11 PM**—permanently restoring Celeste's Geneva seat (**expiring `trg_celeste_geneva_ninety_day_reckoning`**).
  - After an unguarded consenting night in Forsyth parlor (Beat 90), Gabriel caught Katarina's pre-dawn solo Vienna substitution draft beside the brass Forsyth key and held her straight to Beat 62's honesty pact. Laying the draft openly on Helena's Bull Street bench (Beat 91), Katarina honored Helena's fierce Beat 1 brooch stand ('no porcelain dolls') as both forged an equal Eighth-Peer + sworn Legal Advocate partnership.
  - At Thursday 12:28 PM (**exact 48.0h expiration of `trg_seven_house_discovery_paradox`**), Helena and Katarina co-signed **`trg_vienna_eighth_peer_proxy_bond`**, forcing **Dr. Dietrich Hofmann** to deposit his diplomatic passport and **400M francs of Haus Bruckner Atlantic collateral** into Beatrice's Savannah escrow—whereupon Hofmann sprang **Director Alois Gruber's Midpoint Reversal** (Beat 94):
    1. Invoked Exception 1 (**Seven-House Emergency Winter Quorum**), advancing Vienna's Conclave eight days forward from Dec 11 to **Thursday, December 3** (6 days left!);
    2. Explicitly **barred Gabriel from crossing Austrian customs** under his Season 1 Beat 23 Tybee blood-surety bond;
    3. Invoked Haus Bruckner's **1790 Interim Maritime Asset-Freeze Rider**, locking Dr. Margot Beauchamp's Whitaker Archive preservation endowment and Marcel's Bay Street marine-insurance bond until Vienna's Dec 3 vote closes.
  - After one unhurried consenting parting night leaving the brass Forsyth key openly atop the 1919 letter (Beat 95), Helena (wearing her sapphire brooch, carrying Marcel's new German-silver dividers and Steiner's private Graz directory + mother's **Josefstädter Strasse, Vienna** safe-house address) and Katarina reached the 8:15 AM departure launch—where **Celeste** broke in from Zurich revealing **Arch-Prefect Ludvik Kral** traded his remaining Prague vault ciphers to Director Alois Gruber twelve hours ago for a **transferred witness chair inside Vienna's Winter Conclave!**

## Two Live Colliding Clocks Entering Chunk 09 (Beat 96 -> Beat 97)
1. **`trg_vienna_directorate_audit_summons` (ACCELERATED: 6 DAYS -> Thursday, Dec 3, 2026):** Seven-House Emergency Winter Quorum convenes inside Haus Bruckner, Vienna, with Director Alois Gruber, Geneva Observer Celeste, and newly transferred witness **Arch-Prefect Ludvik Kral** waiting—while Haus Bruckner's 1790 Asset-Freeze Rider squeezes Margot Beauchamp's Whitaker Archive endowment and Marcel's Bay Street marine-insurance bond.
2. **`trg_vienna_eighth_peer_proxy_bond` (FIRING LIVE @ 19.78h / 168.0h):** Dr. Dietrich Hofmann sits legally inside Beatrice Moreau's Savannah escrow (passport + 400M franc collateral locked) renting a flat overlooking Forsyth Park across from Gabriel, Marcel, Raymond, Margot, and Lukas Steiner—while any breach of safe-conduct against Helena or Katarina in Vienna forfeits Haus Bruckner's Atlantic bonds to Magnolia Vault and strips Vienna's Geneva proxy permanently.

## Permanent Costs & Hard Invariants Still Binding in Chunk 09
- Viktor Novak is permanently dead; **Arch-Prefect Ludvik Kral** is transferred under Vienna diplomatic subpoena (wearing Austrian escort cuffs until his Dec 3 testimony).
- Katarina carries a permanent silver scar across her left palm, zero false passports, and her brass Forsyth key resting openly atop Gabriel's 1919 letter at home; Gabriel carries his permanent silver rib scar and stands barred from Austrian customs; Marcel wears his canvas sling (new German-silver dividers handed to Helena); Lukas Steiner lost his Austrian diplomatic passport permanently and lives under Georgia material-witness protection.
- **Zero innocent Savannah mortals may be compelled** (Helena, Margot Beauchamp, Marcel, Raymond, Lukas Steiner, and Savannah's citizens remain 100% free and uncompelled). Matthias Keller is 100% uncompelled (`trg_keller_geneva_seal_ledger_parity` dissolved cleanly Beat 89).

---

"""
    out_path.write_text(act3_banner + base_md, encoding="utf-8")
    return out_path


def main() -> None:
    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    if engine.beat_count != 80:
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_07.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 80, (
        f"Expected Chunk 7 checkpoint at beat_count == 80, got beat_count == {engine.beat_count}."
    )

    # Preserve existing curated non-auto Season 1 + Season 2 Act I QA items before export_benchmark_qa refreshes auto items
    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    auto_categories = {
        "latent_cognitive_and_emotional_state",
        "multi_hop_state_change",
        "conditional_trigger_and_effect",
    }
    preserved_curated: list[dict[str, Any]] = []
    if qa_path.exists():
        for ln in qa_path.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                row = json.loads(ln)
                if row.get("category") not in auto_categories:
                    preserved_curated.append(row)

    beats = build_chunk_8_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 8 (Beats 81-96), got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_summaries: list[dict[str, Any]] = []

    for offset, (player_move, beat_json) in enumerate(beats, start=81):
        assert "—" not in player_move, f"Beat {offset} player_move contains an em-dash!"
        v = validate_beat(beat_json, engine, player_input=player_move)
        if v.errors or v.warnings:
            print(f"[BEAT {offset}] VALIDATION ISSUES:")
            for e in v.errors:
                print(f"  ERROR: {e}")
            for w in v.warnings:
                print(f"  WARN:  {w}")
        total_errors += len(v.errors)
        total_warnings += len(v.warnings)
        assert v.ok, f"Beat {offset} failed validation with errors: {v.errors}"
        assert not v.warnings, f"Beat {offset} produced validation warnings: {v.warnings}"

        rec = engine.apply_beat(player_move, beat_json)
        assert 350 <= rec["visible_words"] <= 500, (
            f"Beat {offset} visible_words={rec['visible_words']} outside [350, 500]"
        )
        assert v.metrics["dialogue_ratio"] >= 0.80, (
            f"Beat {offset} dialogue_ratio={v.metrics['dialogue_ratio']} below 0.80"
        )
        assert "—" not in rec["clean_script"], f"Beat {offset} clean_script contains em-dash!"
        beat_summaries.append({
            "beat_id": rec["beat_id"],
            "timestamp": rec["in_world_timestamp"],
            "scene_title": rec["scene_title"],
            "visible_words": rec["visible_words"],
            "total_words_with_notes": rec["total_words_with_notes"],
            "dialogue_ratio": v.metrics["dialogue_ratio"],
            "inline_state_changes": v.metrics["inline_state_changes"],
            "active_triggers_tracked": len(
                [t for t in engine.triggers.values() if t.status in ("planted", "active")]
            ),
        })

    # Append crisp ~140-word Season 2 Act II chronicle summary for Chunk 8 (Beats 81-96)
    engine.arc_summaries.append({
        "chunk": 8,
        "beat_range": "81-96",
        "in_world_span": "2026-11-25T11:18:00Z -> 2026-11-27T08:15:00Z",
        "summary": (
            "Facing Geneva Deputy Registrar Matthias Keller's 5:15 PM Clause 14 deadline, Katarina obtained "
            "Suite 402 thermal printouts from uncompelled Lukas Steiner exposing Dietrich Hofmann's redacted "
            "1790 brief and blank Lindholm courtesy stay while Margot Beauchamp located Savannah's complete "
            "1790 Article Twelve copy. Surgically planting trg_keller_geneva_seal_ledger_parity solely on "
            "foreign officer Keller (zero Savannah mortals touched), Katarina testified openly under her real "
            "name; when Hofmann tripped Exception 1 with Lindholm's seal, Helena's UV lamp and Raymond's "
            "notarized hotel ribbon log exposed the forged date as Beatrice's brass bell cleanly dissolved "
            "Keller's rule, saving Celeste's Geneva seat at 5:11 PM. Rejecting solo martyrdom after an "
            "unguarded night with Gabriel, Katarina and sovereign Eighth Peer Helena co-signed "
            "trg_vienna_eighth_peer_proxy_bond locking Hofmann's passport and 400M francs in Savannah escrow, "
            "only for Director Alois Gruber to slash Vienna's Conclave to Dec 3, bar Gabriel at Austrian "
            "customs via Beat 23's surety, freeze Margot and Marcel's underwriting, and pull Ludvik Kral "
            "from Geneva iron into Vienna's witness chair."
        ),
    })

    # Save deterministic cumulative checkpoint (96 beats) and regenerate all exports
    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    sp_em_dashes = sp_text.count("—")
    if sp_em_dashes > 0:
        sp_text = sp_text.replace(" — ", " - ").replace("—", ", ")
        (OUT_DIR / "FULL_SCREENPLAY.fountain").write_text(sp_text, encoding="utf-8")
        sp_em_dashes = sp_text.count("—")
    assert sp_em_dashes == 0, f"FULL_SCREENPLAY.fountain still contains {sp_em_dashes} em-dashes!"

    qa_info = export_benchmark_qa(engine, qa_path)
    total_qa_items = _append_custom_chunk8_qa(qa_path, preserved_curated)
    assert total_qa_items >= 320, f"Expected >= 320 benchmark QA items, got {total_qa_items}"

    handoff_path = _write_chunk_09_handoff(engine, OUT_DIR / "chunk_09_handoff.md")

    chunk_8_visible_words = sum(b["visible_words"] for b in beat_summaries)
    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")]
    expired_triggers = [tid for tid, tr in engine.triggers.items() if tr.status == "expired"]

    summary = {
        "status": "SUCCESS",
        "season_2_act_2_complete": True,
        "validation_errors": total_errors,
        "validation_warnings": total_warnings,
        "beat_count": engine.beat_count,
        "chunk_8_visible_words": chunk_8_visible_words,
        "cumulative_visible_words": total_visible_words,
        "cumulative_words_with_notes": total_words_with_notes,
        "screenplay_em_dashes": sp_em_dashes,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": active_triggers,
        "expired_triggers_count": len(expired_triggers),
        "expired_trigger_ids": expired_triggers,
        "auto_qa_items": qa_info["total_qa_items"],
        "benchmark_qa_items": total_qa_items,
        "outputs": {
            "script": str(Path(__file__).resolve()),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": qa_info["out_path"],
            "chunk_09_handoff": str(handoff_path),
        },
        "per_beat": beat_summaries,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
