#!/usr/bin/env python3
"""Build, validate, fold, and export Chunk 9 - Season 2 Act III (Beats 97-112) of:
Magnolia Vault: The Velvet Alibi (05_savannah_katherine_double_life).

Season 2 Act III: Winter Vienna & The Frozen Harbor.
Resumes deterministically from the verified Chunk 8 Season 2 Act II checkpoint
(beat_count == 96) via RPGStateEngine.load_checkpoint(OUT_DIR) (auto-rebuilding via
build_chunk_08.py if beat_count != 96 for 100% reproducibility), advances 16 sequential
HBO-grade beats (Beats 97-112) with monotonic ISO timestamps, validates every beat with
0 errors and 0 warnings, saves cumulative world_state.json and beats.jsonl (112 beats),
and exports FULL_SCREENPLAY.fountain (zero em-dashes), benchmark_qa.jsonl (with rich
Season 1->2 distant-callback, trigger-collision, and Act III cliffhanger QA items), and
chunk_10_handoff.md (Season 2 Finale handoff brief for Beats 113-128).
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


def _build_beats_97_to_100() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 97-100: Arriving at Frau Ingrid Steiner's Josefstädter Strasse bookbindery,
    meeting Geneva Observer Celeste outside Palais Bruckner, Beatrice and Gabriel's Savannah
    underwriting wire, and facing Director Alois Gruber inside the Hofburg Reading Hall."""

    # =========================================================================
    # BEAT 97: Josefstädter Strasse Bookbindery - Off Vienna's Hotel Board
    # =========================================================================
    move_97 = (
        "Advancing twenty-three hours and twenty-five minutes across our overnight transatlantic "
        "charter to Saturday morning at 7:40 AM in snow-dusted Vienna, I leave Haus Bruckner's "
        "waiting airport limousine idling empty at Schwechat and bring Helena straight by municipal "
        "tram to Frau Ingrid Steiner's bookbinding shop on Josefstädter Strasse. Keeping my hands "
        "visibly open with zero compulsion anywhere near an ordinary Viennese citizen, I let Helena "
        "present Lukas Steiner's cream envelope openly while checking Beatrice's encrypted handset "
        "for Celeste's morning dispatch from Palais Bruckner."
    )

    beat_97_script = (
        "INT. INGRID STEINER'S BOOKBINDERY - JOSEFSTADTER STRASSE, VIENNA - MORNING (SATURDAY, 7:40 AM)\n\n"
        "Snow clings to cast-iron tram rails outside tall workshop windows smelling of linen thread "
        "and hide glue. Retired bookbinder Frau Ingrid Steiner, sixty-four, silver hair pinned tight "
        "above a stained leather apron, slits Lukas's cream envelope with a bone folder and studies "
        "both women plainly over steel spectacles. "
        + sc(
            "W",
            "location",
            "vienna_josefstadt_refuge",
            75,
            {
                "atmosphere": "warm_glue_scented_viennese_bookbindery_safe_house",
                "access_security": "off_haus_bruckner_hotel_registry_protected_by_uncompelled_ingrid_steiner",
            },
            "Katarina and Helena bypassed Haus Bruckner's official hotel and reached Frau Ingrid Steiner's Josefstädter Strasse bookbindery",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_ingrid_steiner",
            50,
            {
                "location": "vienna_josefstadt_refuge",
                "age": 64,
                "role": "mortal_retired_viennese_bookbinder_lukas_mother",
                "emotional": "crisp_viennese_scrutiny -> wry_protective_hospitality",
                "knowledge_gained": "lukas_lost_his_consular_passport_exposing_haus_bruckner_redactions_and_sent_helena_bouchard_for_shelter",
            },
            "Uncompelled Frau Ingrid Steiner read her son's handwritten note and judged Helena and Katarina honestly on her own terms",
        )
        + sc(
            "W",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "vienna_josefstadt_refuge",
                "emotional": "steady_anchored_daylight_resolve -> sharp_winter_vienna_readiness",
            },
            "Katarina established an independent Vienna foothold without touching a single Austrian civilian mind",
        )
        + "\n\nINGRID\n"
        "My son's handwriting is unmistakable, and so is his stubborn Graz streak. He says Haus "
        "Bruckner revoked his diplomatic passport in Georgia because he refused to hide forged "
        "banking exhibits, and that you two dodged their airport Mercedes to stand in my snow.\n"
        "Upstairs sit two clean bedrooms, a cast-iron stove, and heavy oak shutters that keep "
        "nosy streetcars out. Put your tea tins on my counter, Fraulein Helena; if Dietrich Hofmann's "
        "employers think they own every doorknob in the eighth district, they have never met a "
        "widowed bookbinder.\n\n"
        "HELENA\n"
        "Thank you, Frau Steiner. Lukas is safe under Georgia Magistrate protection beside friends "
        "of mine, and he told us not to track snow across your pressing boards. I even brought "
        "dried vervain from Bull Street if you do not mind me steeping a kettle upstairs.\n\n"
        "INGRID\n"
        "Boil whatever herbs keep your nerves straight against Viennese bankers, child. Just do "
        "not spill tea on my 1880s calfskin spines, and lock the courtyard bolt twice after dusk. "
        "Your telephone is buzzing like an angry wasp inside your coat.\n\n"
        "Helena taps Beatrice's encrypted receiver open beside a stack of uncut rag paper as "
        "Celeste's cool alpine voice cuts clean through the morning frost. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            25,
            {
                "location": "vienna_josefstadt_refuge",
                "knowledge_gained": "alois_gruber_called_a_4pm_hofburg_reading_hall_reception_with_ludvik_kral_already_in_haus_bruckner_vaults",
            },
            "Helena received Celeste's Vienna morning intelligence inside Ingrid Steiner's workshop",
        )
        + "\n\nCELESTE (V.O.)\n"
        "Smart move skipping Haus Bruckner's airport car, Katarina. Director Alois Gruber's "
        "driver just reported an empty arrival lounge, which annoyed him for exactly four seconds. "
        "Listen closely: Gruber formally summoned Helena Bouchard and her sworn Advocate to an "
        "informal Hofburg Reading Hall reception at four o'clock today.\n"
        "Arch-Prefect Ludvik Kral arrived from Geneva before dawn under Austrian escort iron "
        "guarded by Oberrat Ernst Lindner. Meet me alone in Palais Bruckner's outer winter "
        "colonnade at eleven-fifteen if you want to know which of Vienna's Seven Houses actually "
        "hates Alois Gruber before you step inside his parlour.\n\n"
        "HELENA\n"
        "Eleven-fifteen in neutral stone, then Beatrice's Savannah check-in wire at one-thirty "
        "before we walk into Gruber's hall at four. Let us brew my vervain kettle first, Katarina, "
        "and check Marcel's dividers."
    )

    beat_97 = {
        "turn_metadata": {
            "beat_id": 97,
            "scene_title": "The Bookbinder's Door on Josefstädter Strasse",
            "location_id": "vienna_josefstadt_refuge",
            "in_world_timestamp": "2026-11-28T07:40:00Z",
            "in_world_day_label": "Saturday, Nov 28, 2026 - 7:40 AM",
        },
        "author_simulation": {
            "time_step_duration": "23 hours 25 minutes",
            "calendar_check": "Advances monotonically +23h 25m across overnight transatlantic charter from Beat 96 (Friday Nov 27 08:15 -> Saturday Nov 28 07:40 UTC); 5 days remain to Thursday Dec 3 Winter Conclave.",
            "why_cut_here": "Pays off Lukas Steiner's Beat 96 Josefstädter Strasse address immediately with an authentic uncompelled Viennese artisan ally while setting Saturday's three-stage schedule: 11:15 Celeste brief, 1:30 Savannah wire, 4:00 Gruber reception.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Helena want an independent Vienna foothold off Haus Bruckner's surveillance grid; Celeste wants Katarina briefed on Vienna's Seven-House fractures before 4:00 PM.",
                    "what_if_they_fail": "Staying inside Haus Bruckner's diplomatic hotel hands Director Gruber total physical and eavesdropping control over their prep before Thursday.",
                    "why_now": "Gruber already moved Ludvik Kral inside Palais Bruckner before dawn and summoned both women for 4:00 PM today.",
                },
                "value_charge_flip": "vienna_foothold: exposed_in_hostile_city -> sheltered_off_grid_in_honest_artisan_workshop",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (5 days to Dec 3 Emergency Winter Quorum), trg_vienna_eighth_peer_proxy_bond (43.20h / 168.0h elapsed).",
                "someone_behaves_badly": "Frau Ingrid Steiner warns them tartly not to ruin her 1880s calfskin spines with American tea before granting shelter, showing grounded Viennese bluntness instead of instant subservience.",
            },
            "core_problem": "IS: Director Alois Gruber controls Vienna's official hotels and already holds Arch-Prefect Ludvik Kral behind Palais Bruckner's walls; SHOULD: Katarina and Helena must build a clean off-grid base using ordinary human trust (zero compulsion!) and map Vienna's internal Seven-House splits before 4:00 PM.",
            "pressure_and_dilemma": "Refusing Gruber's hotel keeps their conversations private, yet guarantees Gruber knows Lukas Steiner gave them local aid and increases scrutiny on every step they take across Vienna.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Five days to Dec 3 Winter Conclave. Gruber accelerated local pressure by scheduling a 4:00 PM Saturday reception with Kral already inside Vienna.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "43.20h / 168.0h elapsed. Safe-Conduct Surety binds Haus Bruckner's 400M francs in Savannah escrow while Katarina and Helena step onto Austrian soil.",
                },
            ],
            "who_knows_what": {
                "npc_ingrid_steiner": {
                    "knows": [
                        "Her son Lukas lost his Austrian consular passport after refusing to conceal forged Haus Bruckner documents in Savannah",
                        "Helena Bouchard and Katarina Petrova bypassed Haus Bruckner's airport limousine to stay quietly above her bookbindery",
                    ],
                    "falsely_believes": ["This entire dangerous dispute is an aristocratic Viennese merchant-banking war over an 18th-century shipping estate"],
                    "hides": ["Fierce maternal anxiety hoping Lukas truly stays safe across the ocean"],
                    "must_not_know": ["Vampires, immortal Seven Houses, or blood-oaths exist"],
                },
                "npc_helena": {
                    "knows": [
                        "Ingrid Steiner granted them clean off-grid lodging above her bookbindery",
                        "Gruber called a 4:00 PM Hofburg reception and Ludvik Kral is already lodged inside Palais Bruckner under Oberrat Ernst Lindner",
                    ],
                    "falsely_believes": ["Her vervain kettle and Beatrice's 400M franc escrow guarantee Gruber will keep 4:00 PM strictly diplomatic"],
                    "hides": ["Quiet comfort smelling hide glue and linen thread so much like her Bull Street workshop"],
                    "must_not_know": ["What specific Day Two financial strike Dietrich Hofmann is preparing right now across Forsyth Square"],
                },
                "npc_celeste": {
                    "knows": [
                        "Katarina and Helena skipped Haus Bruckner's airport car and secured an independent Vienna location",
                        "Ludvik Kral entered Palais Bruckner before dawn under Oberrat Ernst Lindner's Austrian escort cuffs",
                    ],
                    "falsely_believes": ["She can steer Katarina and Helena cleanly at 11:15 without revealing her own deepest 1711 history with Vienna"],
                    "hides": ["Cold dread wondering exactly which Prague vault cipher Ludvik Kral sold to Alois Gruber"],
                    "must_not_know": ["That Katarina and Helena are staying at Lukas Steiner's mother's bookbindery on Josefstädter Strasse"],
                },
            },
            "cause_and_effect": "Using Lukas Steiner's Beat 96 envelope, Katarina and Helena bypass Haus Bruckner's airport car and earn uncompelled shelter from Frau Ingrid Steiner -> Because Celeste confirms Ludvik Kral already sits inside Palais Bruckner ahead of Gruber's 4:00 PM reception -> Both women prepare to meet Celeste at 11:15 AM to map Vienna's Seven-House factions.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ingrid_steiner",
                    "obvious_cliche_reaction": "Weep over her son and blindly pledge her life to strangers.",
                    "original_chosen_reaction": "Slit Lukas's envelope cleanly with a bone folder, snort at Viennese bankers, and lay down sharp house rules protecting her 1880s calfskin bindings.",
                    "new_light_reframe": "Echoes Savannah's grounded artisan dignity (Marcel, Margot, Helena) right inside winter Vienna.",
                    "voice_fingerprint_check": "Dry, unsentimental, craft-proud Viennese grandmother.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Smelling hide glue and rag paper beside a stove reminds her fiercely of Bull Street and Forsyth Square four thousand miles behind her.",
                    "whole_life_pressure": "Jet-lagged mortal partner Helena needs hot tea and an hour's rest before 11:15 AM snow.",
                    "sensory_perceptions": {
                        "sight": "Snow drifting past tall workshop panes onto uncut linen rag sheets.",
                        "hearing": "Steel tram bell clanging faintly down Josefstädter Strasse.",
                        "touch_and_kinesthetics": "Warmth radiating off the tiled stove against her chilled coat sleeves.",
                        "smell": "Hide glue, old calfskin, and dried vervain leaves.",
                        "taste": "Crisp winter frost.",
                    },
                    "triggered_memories": ["Leaving the brass Forsyth key openly atop Gabriel's 1919 letter yesterday morning."],
                    "emotions": {
                        "surface_emotion": "composed_winter_vigilance",
                        "hidden_underlying_emotion": "quiet_gratitude_seeing_ordinary_craftspeople_still_refuse_to_bow_to_haus_bruckner",
                    },
                    "needs": ["Meet Celeste at Palais Bruckner's outer colonnade at 11:15 AM", "Check in with Gabriel and Beatrice at 1:30 PM"],
                    "intentions": "Await player move advancing to 11:15 AM meeting with Celeste.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Immediate artisan kinship with Ingrid Steiner steadies her nerves before facing Europe's oldest banking hall.",
                    "whole_life_pressure": "Overnight Atlantic crossing left her shoulders stiff; needs fresh vervain tea brewed before noon.",
                    "sensory_perceptions": {
                        "sight": "Brass standing presses and stitched vellum signatures along Ingrid's oak bench.",
                        "hearing": "Celeste's clipped alpine cadence echoing softly off the handset speaker.",
                        "touch_and_kinesthetics": "Marcel's German-silver pocket dividers solid inside her coat pocket beside her Beat 1 brooch.",
                        "smell": "Paste, beeswax thread, and bitter vervain.",
                        "taste": "Dry cabin air waiting for tea.",
                    },
                    "triggered_memories": ["Standing on River Street Exchange cobbles accepting Marcel's dividers one-handed yesterday."],
                    "emotions": {
                        "surface_emotion": "steady_sovereign_poise",
                        "hidden_underlying_emotion": "sharp_curiosity_to_see_director_gruber_face_to_face_at_four",
                    },
                    "needs": ["Brew fresh vervain tisane", "Learn Vienna's Seven-House split from Celeste at 11:15 AM"],
                    "intentions": "Unpack Margot's certified 1790 plates upstairs and walk with Katarina to Palais Bruckner's colonnade.",
                    "internal_monologue": "Lukas's mother runs a real bindery. Feels like Bull Street with snow on the sill. Now let us see what Celeste wants for her Viennese map.",
                },
                {
                    "character_id": "npc_ingrid_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "Lifelong Viennese skepticism toward Ringstrasse banking families makes sheltering Lukas's allies feel like overdue justice.",
                    "whole_life_pressure": "Two municipal parish hymnals still need spine sewing before Monday delivery.",
                    "sensory_perceptions": {
                        "sight": "Two composed women standing cleanly without tracking slush onto her rag stock.",
                        "hearing": "Iron kettle beginning to murmur on the back stove.",
                        "touch_and_kinesthetics": "Smooth ivory bone folder cool between her arthritic knuckles.",
                        "smell": "Warm glue pot and cold wool.",
                        "taste": "Black Viennese roast coffee.",
                    },
                    "triggered_memories": ["Lukas calling from Graz law school refusing a soft internship at Haus Bruckner's legal bureau."],
                    "emotions": {
                        "surface_emotion": "tart_unflustered_practicality",
                        "hidden_underlying_emotion": "quiet_maternal_pride_in_her_sons_courage",
                    },
                    "needs": ["Keep her upstairs guests quiet and warm while finishing her parish binding order"],
                    "intentions": "Show Helena the upstairs key and stove damper, then return to her sewing frame.",
                    "internal_monologue": "Took their diplomatic passport away from my boy over honest ink. Good; let those silk foxes at Palais Bruckner hunt empty hotel lobbies all morning.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Predatory low-country watchfulness sharpens at Savannah dawn seeing Dietrich Hofmann stroll past Forsyth Square's wrought-iron gate.",
                    "whole_life_pressure": "2:40 AM Savannah time just broke toward dawn preparation; Marcel texted that his marine insurer demanded an emergency Saturday morning liquidity audit.",
                    "sensory_perceptions": {
                        "sight": "First gray light hitting Forsyth Park's live oaks while the brass house key gleams calmly atop his 1919 letter.",
                        "hearing": "Distant harbor foghorn off Bay Street.",
                        "touch_and_kinesthetics": "Permanent silver rib scar cool beneath his cotton shirt as he pours dark coffee.",
                        "smell": "Fresh roasted chicory coffee and Savannah damp.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Watching Hofmann lift his silver-headed cane at yesterday's 8:15 AM departure wharf."],
                    "emotions": {
                        "surface_emotion": "granite_unblinking_readiness",
                        "hidden_underlying_emotion": "fierce_resolve_to_counter_hofmanns_local_squeeze_before_tuesday",
                    },
                    "needs": ["Convene Beatrice, Marcel, Raymond, and Margot for the 8:30 AM Savannah (1:30 PM Vienna) wire"],
                    "intentions": "Walk straight down to Bay Street cellar at first light to inspect Marcel's marine-insurer liquidity demand.",
                    "internal_monologue": "Eighteen hours after Katarina leaves, Hofmann's underwriters hit Marcel with a Saturday morning cash surety demand. Fine. Let us show Vienna how Georgia commercial law bites back.",
                    "offscreen_activity": "At Savannah dawn, Gabriel verifies that Dr. Dietrich Hofmann's underwriters just served Marcel a sudden $180,000 warehouse liquidity demand and calls an emergency 8:30 AM (1:30 PM Vienna) bridge inside Beatrice Moreau's chambers.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_97_script},
        "player_handoff": {
            "active_dilemma": "Settled off Haus Bruckner's grid inside Frau Ingrid Steiner's bindery, you have four hours before Gruber's 4:00 PM Hofburg reception where Ludvik Kral already waits.",
            "prompt": "Advancing three hours and thirty-five minutes to Saturday 11:15 AM in Palais Bruckner's freezing outer winter colonnade beside Helena, how do you meet Geneva Observer Celeste and extract Vienna's true Seven-House fault line before facing Alois Gruber?",
        },
    }

    # =========================================================================
    # BEAT 98: Palais Bruckner Outer Colonnade - The Alpine Observer's Price
    # =========================================================================
    move_98 = (
        "Advancing three hours and thirty-five minutes to Saturday morning at 11:15 AM inside Palais "
        "Bruckner's snow-dusted marble outer colonnade beside Helena, I step out from behind a "
        "granite arch to meet Geneva High Council Observer Celeste de Montclair in full daylight. "
        "Holding my scarred left palm openly at my side without revealing where we slept last night, "
        "I ask Celeste plainly which of Vienna's Seven Houses quietly resents Alois Gruber's "
        "monopoly, who guards Haus Bruckner's suppressed 1790 Heinrich Bruckner annex, and what "
        "exact Prague vault cipher Ludvik Kral is boasting about behind Oberrat Lindner's escort iron."
    )

    beat_98_script = (
        "EXT. PALAIS BRUCKNER - OUTER WINTER COLONNADE - DAY (SATURDAY, 11:15 AM)\n\n"
        "Dry Vienna snow swirls through baroque limestone arches separating the public street from "
        "Haus Bruckner's gilded bronze courtyard gates. Celeste stands in severe black cashmere "
        "bearing her silver Geneva Observer signet on her glove, her sharp gaze flicking once over "
        "Helena's Beat 1 sapphire brooch before settling cleanly on Katarina. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            25,
            {
                "location": "vienna_palais_bruckner_cloister",
                "emotional": "cold_foreboding_precision -> tart_unsentimental_brokerage",
                "knowledge_gained": "katarina_and_helena_refuse_to_disclose_their_vienna_refuge_even_to_geneva",
            },
            "Celeste met Katarina and Helena on neutral Palais Bruckner limestone and clocked their operational discipline",
        )
        + "\n\nCELESTE\n"
        "Not even telling Geneva where you hung your coats last night. Good. Four centuries "
        "finally taught you operational manners, Katarina. Before I hand you Vienna's voting map, "
        "answer me without velvet theater: are you here to preserve the Seven-House charter with "
        "Clarisse Bouchard seated cleanly as Eighth Peer, or do you mean to burn Haus Bruckner's "
        "entire floor down on Thursday?\n\n"
        "HELENA\n"
        "We are here to claim Clarisse Bouchard's lawful Eighth Seat, protect Bull Street and "
        "Bay Street, and lift Austria's freeze off Margot Beauchamp's archive and Marcel's shop. "
        "If Alois Gruber tries turning Thursday into a rigged execution using Ludvik Kral's stolen "
        "Prague ink, then whatever burns in his ledger is his own match.\n\n"
        "CELESTE\n"
        "Fair enough, Fraulein Bouchard; your grandmother spoke just as bluntly in 1790. Listen "
        "closely, because I will not repeat names once those bronze doors open at four. Gruber "
        "commands four conservative Vienna houses by debt and fear. His sharpest rival on the "
        "moderate bench is Grafin Mathilde von Sternberg of House Sternberg. Her grandfather "
        "backed Heinrich Bruckner's 1790 dissent before Gruber buried him.\n"
        "Wait before celebrating: Mathilde von Sternberg is no romantic. Gruber already fed her "
        "your 1919 credit slip and rumors of Charleston 1986. Unless you hand her hard physical "
        "proof matching Savannah's sheared copper plate to Heinrich Bruckner's suppressed 1790 "
        "Counter-Annex, Sternberg will vote cleanly with Gruber to save her own shipping credit.\n\n"
        "Celeste lifts one gloved finger toward an arched third-floor mullioned gallery overlooking "
        "the inner court. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "vienna_palais_bruckner_cloister",
                "knowledge_gained": "mathilde_von_sternberg_is_viennas_swing_house_franziska_hofer_guards_1790_annex_and_ernst_lindner_guards_kral",
            },
            "Katarina mapped Vienna's internal targets: swing peer Mathilde von Sternberg, Archivist Franziska Hofer, and Escort Marshal Ernst Lindner",
        )
        + "\n\nCELESTE\n"
        "Up behind that third-floor grill sits Haus Bruckner's Chief Vault Archivist, Kanzleirat "
        "Franziska Hofer. Two hundred years of Habsburg bureaucratic obsession; she despises "
        "forged margins almost as much as she obeys Gruber. And down in the east wing sits "
        "Ludvik Kral under Protocol Marshal Oberrat Ernst Lindner's escort iron, bragging loudly "
        "that a pre-1712 Prague blood-ledger cipher will strip Helena's Eighth Seat before Thursday "
        "noon. Do not stumble at four o'clock, Katarina; my Geneva signet can witness the rules, "
        "not fight your war for you."
    )

    beat_98 = {
        "turn_metadata": {
            "beat_id": 98,
            "scene_title": "The Alpine Observer's Price",
            "location_id": "vienna_palais_bruckner_cloister",
            "in_world_timestamp": "2026-11-28T11:15:00Z",
            "in_world_day_label": "Saturday, Nov 28, 2026 - 11:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 35 minutes",
            "calendar_check": "Advances monotonically +3h 35m from Beat 97 (07:40 -> 11:15 UTC, Saturday Nov 28, 2026); 4 hours 45 minutes until Gruber's 4:00 PM reception.",
            "why_cut_here": "Maps Vienna's entire Season 2 Act III political board cleanly in one razor scene: swing peer Mathilde von Sternberg, Archivist Kanzleirat Franziska Hofer, Protocol Marshal Oberrat Ernst Lindner, and Ludvik Kral's pre-1712 Prague cipher threat.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants Vienna's internal faction map from Celeste; Celeste wants confirmation that Katarina will not destroy Geneva's continental order along with Gruber.",
                    "what_if_they_fail": "Walking blind into Gruber's 4:00 PM hall lets Vienna's four conservative houses lock Sternberg into unanimous suppression before Monday.",
                    "why_now": "Gruber's reception starts in under five hours, and he is already briefing Grafin Mathilde von Sternberg with 1919 and 1986 dirt.",
                },
                "value_charge_flip": "vienna_intelligence: blind_outsiders -> surgical_map_of_three_key_vienna_insiders",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (5 days to Dec 3), trg_vienna_eighth_peer_proxy_bond (46.78h / 168.0h elapsed).",
                "someone_behaves_badly": "Celeste stays coldly transactional, probing Katarina's motives like a rival diplomat and refusing to fight her battle beyond strict Geneva protocol.",
            },
            "core_problem": "IS: Alois Gruber holds four of Vienna's Seven Houses and already poisoned Grafin Mathilde von Sternberg against Katarina using 1919 and 1986; SHOULD: Katarina and Helena must win Sternberg's abstention by forcing Franziska Hofer's suppressed 1790 Heinrich Bruckner Counter-Annex onto public record while neutralizing Kral's cipher.",
            "pressure_and_dilemma": "Celeste's Geneva signet guarantees impartial procedural witness, yet Celeste herself hides deep anxiety over what Kral's pre-1712 Prague cipher might expose.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Five days left. Celeste identifies Mathilde von Sternberg as the pivotal swing vote against Gruber's unanimous-seal quorum.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "46.78h / 168.0h elapsed. Celeste acts as official Geneva guarantor verifying Austrian Safe-Conduct compliance.",
                },
            ],
            "who_knows_what": {
                "npc_celeste": {
                    "knows": [
                        "Mathilde von Sternberg holds the swing moderate vote inside Vienna's Seven Houses",
                        "Gruber already fed Sternberg Katarina's 1919 credit slip and 1986 Charleston rumors",
                        "Kral boasts of a pre-1712 Prague blood-ledger cipher under Ernst Lindner's escort iron",
                    ],
                    "falsely_believes": ["Kral's pre-1712 cipher only targets Clarisse Bouchard's 1790 gold source and cannot reach Celeste's own 1711 seal"],
                    "hides": ["Chilled unease over whether Prague kept any copy of her own 1711 youthful concordat with Haus Bruckner"],
                    "must_not_know": ["That Katarina and Helena are lodging at Frau Ingrid Steiner's Josefstädter Strasse bookbindery"],
                    "nested_tom": ["Celeste assumes Katarina thinks Geneva sent her purely as a neutral penalty rather than fearing Kral's Prague archive"],
                },
                "npc_helena": {
                    "knows": [
                        "Grafin Mathilde von Sternberg remembers Heinrich Bruckner's 1790 dissent yet demands physical proof matching Savannah's 34mm sheared copper corner",
                        "Kanzleirat Franziska Hofer guards the suppressed 1790 Counter-Annex inside the third-floor vault",
                    ],
                    "falsely_believes": ["Showing Sternberg Margot's certified plates alone will quickly sway House Sternberg"],
                    "hides": ["Quiet steely pride hearing Celeste compare her bluntness to Clarisse Bouchard"],
                    "must_not_know": ["That Celeste signed a secret 1711 Prague-Vienna dead-man's switch concordat with Alois Gruber"],
                },
            },
            "cause_and_effect": "Celeste maps Vienna's exact internal fault lines (Mathilde von Sternberg, Franziska Hofer, Ernst Lindner) -> Because Katarina learns Gruber is already poisoning Sternberg with 1919 and 1986 while locking down the 1790 Counter-Annex -> Katarina and Helena return to Josefstädter Strasse for Beatrice's 1:30 PM Savannah wire before entering Gruber's hall at 4:00 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Act like Katarina's warm converted best friend and confess all her secrets immediately.",
                    "original_chosen_reaction": "Stay frostily transactional under her silver Geneva signet, approving Katarina's secrecy while warning sharply that Geneva watches rules rather than fighting her war.",
                    "new_light_reframe": "Keeps Celeste authentically 420-year-old aristocratic and preserves the devastating Beat 111 reveal of her 1711 concordat.",
                    "voice_fingerprint_check": "Arctic, laconic, unsentimental Alpine courtier.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing both Franziska Hofer's Habsburg archival obsession and Ernst Lindner's escort protocol instantly outlines two clean institutional pressure points without ever touching a Vienna civilian.",
                    "whole_life_pressure": "Beatrice's transatlantic Savannah wire opens in two hours; need to hear Gabriel's voice before walking into Gruber's house.",
                    "sensory_perceptions": {
                        "sight": "Snowflakes catching along Celeste's black cashmere lapel beside her silver Geneva signet.",
                        "hearing": "Distant wrought-iron gate creaking softly inside Palais Bruckner's courtyard.",
                        "touch_and_kinesthetics": "Cold limestone chill seeping through leather boots.",
                        "smell": "Wet marble, frost, and faint coal smoke.",
                        "taste": "Sharp winter air.",
                    },
                    "triggered_memories": ["Confessing Charleston 1986 openly before Helena and Gabriel in Beat 9 so nobody could blackmail her with it again."],
                    "emotions": {
                        "surface_emotion": "cool_predatory_clarity",
                        "hidden_underlying_emotion": "steady_iron_calm_knowing_gruber_cannot_shame_her_with_truths_she_already_owned",
                    },
                    "needs": ["Take Beatrice and Gabriel's 1:30 PM Savannah wire", "Study Franziska Hofer and Ernst Lindner closely at 4:00 PM"],
                    "intentions": "Await player move advancing to 1:30 PM transatlantic Savannah wire.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old Beat 40 collarbone scar aches slightly in Vienna frost, sharpening her irritation at standing out in the wind.",
                    "whole_life_pressure": "Must log her official Geneva Observer arrival ribbon with Gruber's secretariat by noon.",
                    "sensory_perceptions": {
                        "sight": "Helena's Beat 1 sapphire brooch glinting cleanly against dark winter wool.",
                        "hearing": "Wind whistling softly through baroque stone arches.",
                        "touch_and_kinesthetics": "Heavy silver Geneva signet ring tight over black kidskin leather.",
                        "smell": "Cold stone and pine snow.",
                        "taste": "Dry frost.",
                    },
                    "triggered_memories": ["Signing a young envoy's crimson seal beside Alois Gruber in 1711 before Clarisse Bouchard ever sailed for Savannah."],
                    "emotions": {
                        "surface_emotion": "arctic_diplomatic_detachment",
                        "hidden_underlying_emotion": "buried_tension_dreading_what_kral_pulled_out_of_pragues_oldest_vault",
                    },
                    "needs": ["Keep Katarina and Helena alive long enough to break Gruber's quorum without exposing Geneva's 1711 skeletons"],
                    "intentions": "Walk calmly back through Palais Bruckner's bronze gate to log her observer ribbon before noon.",
                    "internal_monologue": "Two stubborn women and one old Viennese wolf. Pray Kral only bought 1712 forgery scraps, because if Prague kept the 1711 Concordat, none of us walk out of Thursday unscathed.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Five centuries of Habsburg banking supremacy make Katarina skipping his airport Mercedes an amusing little move worth answering with iron.",
                    "whole_life_pressure": "Reviewing Dietrich Hofmann's overnight Savannah telegram confirming Marcel's $180,000 liquidity squeeze hits at Savannah dawn.",
                    "sensory_perceptions": {
                        "sight": "Frost tracing gilded stags across Palais Bruckner's tall Reading Hall windows.",
                        "hearing": "Franziska Hofer's brisk heels locking the cedar doors of the 1790 Counter-Annex cabinet.",
                        "touch_and_kinesthetics": "Heavy gold Haus Bruckner signet warm against his silver beard.",
                        "smell": "Beeswax polish, mahogany, and hot roasted chestnuts.",
                        "taste": "Dry Austrian Riesling.",
                    },
                    "triggered_memories": ["Forcing junior partner Heinrich Bruckner out of the 1790 ledger room after he sided with Clarisse Bouchard."],
                    "emotions": {
                        "surface_emotion": "velvet_habsburg_amusement",
                        "hidden_underlying_emotion": "cold_unforgiving_determination_to_keep_savannah_permanently_under_vienna_heel",
                    },
                    "needs": ["Test Helena's vervain immunity discreetly at 4:00 PM and unveil Ludvik Kral's witness seat before Mathilde von Sternberg"],
                    "intentions": "Order Oberrat Ernst Lindner to stage Ludvik Kral behind the Reading Hall brass partition before 3:45 PM.",
                    "internal_monologue": "Skipping my airport car was cute, Frau Petrova. Let us see how steady your Georgia restorer stays when she meets Arch-Prefect Kral across my marble desk at four.",
                    "offscreen_activity": "Inside Palais Bruckner, Director Alois Gruber approves Dietrich Hofmann's Savannah liquidity strike and instructs Oberrat Ernst Lindner to stage Ludvik Kral behind the Hofburg Reading Hall's brass partition for 4:00 PM.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_98_script},
        "player_handoff": {
            "active_dilemma": "Celeste mapped Vienna's internal targets (swing voter Mathilde von Sternberg, Archivist Franziska Hofer, Escort Marshal Ernst Lindner), and Beatrice's transatlantic Savannah wire opens at 1:30 PM.",
            "prompt": "Advancing two hours and fifteen minutes to Saturday 1:30 PM back in Frau Ingrid Steiner's quiet upstairs room beside Helena as Beatrice Moreau's encrypted wire connects live to Gabriel, Marcel, Margot, and Raymond in Savannah, how do you counter Dietrich Hofmann's Day Two financial strike on Savannah?",
        },
    }

    # =========================================================================
    # BEAT 99: Josefstädter Strasse Attic - The Frozen Harbor Wire (Savannah Front I)
    # =========================================================================
    move_99 = (
        "Advancing two hours and fifteen minutes to Saturday afternoon at 1:30 PM inside Frau Ingrid "
        "Steiner's quiet shuttered attic room beside Helena, I answer Beatrice Moreau's encrypted "
        "transatlantic audio bridge straight from Savannah's 8:30 AM Saturday chambers. Listening "
        "closely as Gabriel, Beatrice, Marcel, Dr. Margot Beauchamp, and Raymond Cleary report "
        "Dietrich Hofmann's sudden Day Two local squeeze across Forsyth Square and Bay Street, I "
        "instruct Gabriel to bring Season One's Arthur Pendelton and Owen Gallagher's ratified 1790 "
        "Sanctuary Patent into Chatham County commercial court to put Hofmann's escrowed 400M francs "
        "under formal Exception Two Breach-of-Sanctuary scrutiny before Tuesday noon."
    )

    beat_99_script = (
        "INT. JOSEFSTADTER STRASSE ATTIC ROOM - VIENNA - DAY (SATURDAY, 1:30 PM)\n\n"
        "Muted winter glare silvers the dormer casement while steam rises from Helena's fresh vervain "
        "mug beside Margot's certified 1790 plates. Across the encrypted speakerphone, Beatrice "
        "Moreau's Savannah chambers hum with Saturday morning tension four thousand miles away. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "river_street_exchange",
                "emotional": "deeply_tender_unhurried_parting_devotion -> taut_protective_savannah_command",
                "knowledge_gained": "hofmann_used_maritime_reinsurers_to_hit_marcel_with_180k_tuesday_cash_demand_and_pressured_margots_trustees",
            },
            "Gabriel reported Dietrich Hofmann's Day Two Savannah liquidity strike live over Beatrice's transatlantic wire",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_marcel",
            25,
            {
                "location": "river_street_exchange",
                "emotional": "blunt_territorial_skepticism -> stubborn_unyielding_lowcountry_grit",
                "knowledge_gained": "european_underwriters_demanded_180k_unencumbered_cash_surety_by_tuesday_noon",
            },
            "Marcel absorbed Haus Bruckner's supplemental $180,000 warehouse surety squeeze without flinching",
        )
        + "\n\nGABRIEL (V.O.)\n"
        "Good morning from Savannah, Katarina, and glad to hear you skipped Vienna's hotel trap. "
        "Here is Day Two on our side of the water: Dietrich Hofmann walked straight past Forsyth "
        "Square's iron fence at sunrise with his silver cane asking sweetly how you like Austrian "
        "snow. Twenty minutes later, his European reinsurers hit Marcel and Margot below the belt.\n\n"
        "MARCEL (V.O.)\n"
        "Yeah, listen to this garbage, Helena. Because Austria froze my regular marine policy, "
        "the municipal harbor broker just slapped a Supplemental Liquidity Audit on my cellar door: "
        "post one hundred and eighty thousand dollars in unencumbered cash surety by Tuesday noon, "
        "or Chatham Harbor locks my Bay Street warehouse license until spring. Still wearing my "
        "sling, still not folding.\n\n"
        "MARGOT (V.O.)\n"
        "And two of Whitaker Archive's board trustees received polite Zurich cables overnight "
        "suggesting they shutter my public reading room while our preservation endowment sits "
        "frozen! Tell Alois Gruber from me that Georgia archives survived Sherman, and we will "
        "survive Austrian bankers too.\n\n"
        "BEATRICE (V.O.)\n"
        "Hold steady, Margot. Katarina's commercial counter-play is sharp, Gabriel. Under 1790 "
        "Article Twelve Exception Two, Haus Bruckner's passive European freeze is strictly legal, "
        "yet active local coercion against Savannah witnesses forfeits Hofmann's four hundred "
        "million francs in my steel safe. If Arthur Pendelton files our ratified Season One 1790 "
        "Sanctuary Patent in Chatham County commercial court tonight, and Lukas Steiner traces "
        "whether Hofmann personally wired Savannah's harbor broker from Forsyth Park, I can haul "
        "Dietrich Hofmann onto my carpet tomorrow at his forty-eight-hour escrow check-in.\n\n"
        "RAYMOND (V.O.)\n"
        "Already ahead of you, Magistrate. Lukas and I are pulling River Street's commercial cable "
        "relay logs legally through Arthur's clerk right now. Keep your head up in that snow, "
        "Miss Helena; Bay Street is not giving one inch.\n\n"
        "Helena touches her sapphire brooch cleanly beside the speaker while Gabriel's voice drops "
        "half an octave, quiet and unmistakable across the wire. "
        + sc(
            "M",
            "person_or_agent",
            "npc_beatrice_moreau",
            25,
            {
                "emotional": "razor_procedural_command -> coiled_escrow_counterstrike",
                "knowledge_gained": "preparing_chatham_county_commercial_filing_to_test_hofmann_under_exception_2_escrow_forfeiture",
            },
            "Beatrice Moreau aligned Arthur Pendelton, Lukas Steiner, and Gabriel to trap Hofmann under Exception 2 breach-of-sanctuary rules",
        )
        + "\n\nGABRIEL (V.O.)\n"
        "Call our parlor line tonight after you walk out of Alois Gruber's hall, Katarina. "
        "Nobody touches our house down here, and your brass key has not moved an inch off 1919."
    )

    beat_99 = {
        "turn_metadata": {
            "beat_id": 99,
            "scene_title": "The Frozen Harbor Wire",
            "location_id": "vienna_josefstadt_refuge",
            "in_world_timestamp": "2026-11-28T13:30:00Z",
            "in_world_day_label": "Saturday, Nov 28, 2026 - 1:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 15 minutes",
            "calendar_check": "Advances monotonically +2h 15m from Beat 98 (11:15 -> 13:30 UTC, Saturday Nov 28, 2026; 8:30 AM EST in Savannah); 2.5 hours until Gruber's 4:00 PM reception.",
            "why_cut_here": "Pays off Hofmann's Beat 96 Day Two Savannah strike directly ($180k warehouse surety on Marcel + trustee pressure on Margot), triggers Season 1 Arthur Pendelton/1790 Patent callback, and sets up Sunday's live Exception 2 escrow ambush on Hofmann.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah's home front wants a lawful weapon to stop Hofmann's $180k warehouse squeeze before Tuesday noon; Katarina wants Hofmann boxed under Beatrice's Exception 2 escrow probation.",
                    "what_if_they_fail": "Marcel loses his Bay Street warehouse license by Tuesday noon and Whitaker Archive's trustees lock Margot's doors before Vienna's Dec 3 vote even opens.",
                    "why_now": "Hofmann's mandatory 48-hour Savannah escrow check-in falls tomorrow (Sunday 12:45 PM EST / 5:45 PM UTC), giving Gabriel and Beatrice one razor window to catch his local cable trail.",
                },
                "value_charge_flip": "savannah_home_front: passively_frozen -> counter_mobilizing_under_exception_2_escrow_leverage",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (5 days to Dec 3; Tuesday noon $180k Marcel cutoff), trg_vienna_eighth_peer_proxy_bond (49.03h / 168.0h elapsed).",
                "someone_behaves_badly": "Dietrich Hofmann deliberately strolled past Forsyth Square's wrought-iron fence at dawn to needle Gabriel with velvet politeness right before his reinsurers hit Marcel.",
            },
            "core_problem": "IS: Hofmann is weaponizing European reinsurance to choke Marcel ($180k surety) and Margot's trustees locally while staying superficially inside 1790 law; SHOULD: Gabriel, Beatrice, Raymond, Arthur Pendelton, and Lukas Steiner must prove Hofmann actively wired local Savannah brokers from Forsyth Park, triggering Exception 2 Breach-of-Sanctuary collateral pressure.",
            "pressure_and_dilemma": "Katarina and Helena cannot fly back to help Marcel or Margot without forfeiting Vienna's Dec 3 vote, so Savannah must win its own commercial war completely uncompelled while Vienna burns.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "1790 Interim Maritime Asset-Freeze Rider escalates into a Tuesday noon $180k warehouse surety demand on Marcel and trustee pressure on Margot.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "49.03h / 168.0h elapsed. Beatrice prepares to test Hofmann's local cable trail against Exception 2 (400M franc collateral forfeiture for active coercion).",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Katarina and Helena arrived safely off Haus Bruckner's grid in Vienna",
                        "Hofmann's underwriters slapped a $180k Tuesday noon cash surety on Marcel and cabled Margot's board trustees",
                        "Beatrice, Raymond, Arthur Pendelton, and Lukas Steiner are tracing Hofmann's local Forsyth cable log for Sunday's escrow check-in",
                    ],
                    "falsely_believes": ["Hofmann stayed careful enough to hide his Forsyth cable trail behind Zurich brokers"],
                    "hides": ["Quiet fierce longing wanting Katarina beside him on Forsyth porch instead of four thousand miles away in snow"],
                    "must_not_know": ["What specific pre-1712 Prague cipher Ludvik Kral brought inside Palais Bruckner"],
                },
                "npc_margot_beauchamp": {
                    "knows": [
                        "Zurich cables pressured Whitaker Archive trustees to shutter her public reading room during the endowment freeze",
                        "Arthur Pendelton is filing Savannah's 1790 Sanctuary Patent in Chatham County commercial court",
                    ],
                    "falsely_believes": ["Beatrice Moreau's escrow court is simply a powerful international maritime arbitration bench"],
                    "hides": ["Genuine worry over her two junior archivists' December paychecks even while talking tough"],
                    "must_not_know": ["Vampires, blood-oaths, or immortal Seven Houses exist"],
                },
                "npc_marcel": {
                    "knows": [
                        "Harbor insurers demanded $180,000 cash surety by Tuesday noon to keep his Bay Street warehouse license open",
                        "Helena carried his new German-silver dividers safely to Vienna",
                    ],
                    "falsely_believes": ["Dietrich Hofmann is merely a ruthless Viennese reinsurance shark"],
                    "hides": ["Dull throb in his slung shoulder and tight jaw over whether his cash reserve covers Tuesday"],
                    "must_not_know": ["Vampires or supernatural compulsion exist"],
                },
            },
            "cause_and_effect": "Dietrich Hofmann launches his Day Two local underwriting strike against Marcel and Margot -> Because Katarina directs Gabriel and Beatrice to pair Season 1's ratified 1790 Sanctuary Patent with Lukas Steiner's cable trace under Exception 2 -> Savannah mobilizes to trap Hofmann at Sunday's 48-hour escrow check-in while Katarina and Helena walk toward Gruber's 4:00 PM Hofburg reception.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_margot_beauchamp",
                    "obvious_cliche_reaction": "Panic and beg Helena to come back home immediately.",
                    "original_chosen_reaction": "Dryly invoke Georgia surviving Sherman and refuse to surrender one archival chair while letting Arthur Pendelton go to work.",
                    "new_light_reframe": "Shows Savannah's ordinary mortal allies defending their own city with grit and zero compulsion.",
                    "voice_fingerprint_check": "Tart, historically sharp Savannah archivist.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Gabriel mention the brass key resting untouched atop 1919 settles a deep anchor behind her ribs before stepping into Gruber's house.",
                    "whole_life_pressure": "Two and a half hours until 4:00 PM Hofburg Reading Hall reception.",
                    "sensory_perceptions": {
                        "sight": "Pale afternoon snow reflecting across Ingrid Steiner's sloped plaster ceiling.",
                        "hearing": "Gabriel's low steady voice lingering off the encrypted speaker.",
                        "touch_and_kinesthetics": "Warm porcelain tea cup resting against her scarred left palm.",
                        "smell": "Vervain steam and old paper.",
                        "taste": "Bitter mountain herb tea.",
                    },
                    "triggered_memories": ["Standing with Arthur Pendelton and Owen Gallagher in Season 1 when the 1790 Sanctuary Patent first stopped Celeste's liens."],
                    "emotions": {
                        "surface_emotion": "razor_strategic_focus",
                        "hidden_underlying_emotion": "fierce_tenderness_hearing_savannah_fight_shoulder_to_shoulder_without_her",
                    },
                    "needs": ["Enter Gruber's 4:00 PM reception unblinking beside Helena", "Read Franziska Hofer and Mathilde von Sternberg firsthand"],
                    "intentions": "Await player move advancing to 4:00 PM inside Palais Bruckner's Hofburg Reading Hall.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Marcel's $180,000 squeeze hardens her resolve into pure titanium; nobody starves Bay Street while she holds Clarisse Bouchard's chair.",
                    "whole_life_pressure": "Must press her wool coat lapels and check her Beat 1 sapphire brooch pin before walking through snow to Palais Bruckner.",
                    "sensory_perceptions": {
                        "sight": "Marcel's German-silver pocket dividers gleaming beside Margot's certified plates.",
                        "hearing": "Beatrice's calm legal cadence signing off the encrypted wire.",
                        "touch_and_kinesthetics": "Warm vervain heat spreading steady through her hands.",
                        "smell": "Vervain and cedar portfolio leather.",
                        "taste": "Clean herbal tea.",
                    },
                    "triggered_memories": ["Marcel handing her the dividers one-handed through river mist yesterday morning."],
                    "emotions": {
                        "surface_emotion": "cool_collected_fire",
                        "hidden_underlying_emotion": "fierce_protective_loyalty_to_marcel_margot_and_raymond",
                    },
                    "needs": ["Drink a second full cup of vervain tea before 4:00 PM", "Face Alois Gruber squarely as Clarisse Bouchard's sovereign heir"],
                    "intentions": "Pack Margot's 1790 plates cleanly into her leather folio and head toward Palais Bruckner.",
                    "internal_monologue": "One hundred eighty thousand dollars on Marcel's shop by Tuesday. Fine, Director Gruber. You want Clarisse Bouchard's heir at four o'clock; you are about to get every ounce of her.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_dietrich_hofmann",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cultured Viennese amusement over Gabriel's silent glare through Forsyth Square's wrought-iron railings at dawn.",
                    "whole_life_pressure": "Must appear cleanly in Beatrice Moreau's chambers tomorrow at 12:45 PM EST for his mandatory 48-hour escrow attendance check.",
                    "sensory_perceptions": {
                        "sight": "Morning sun glinting over Forsyth Park fountain from his rented second-floor bay window.",
                        "hearing": "Soft chime of a Zurich cable confirmation on his parlor desk.",
                        "touch_and_kinesthetics": "Polished silver cane knob cool beneath his manicured palm.",
                        "smell": "Plum tea and toasted brioche.",
                        "taste": "Sweet Austrian tea.",
                    },
                    "triggered_memories": ["Forcing a Genoa merchant guild to settle in four days during the winter of 1958 using reinsurance bonds alone."],
                    "emotions": {
                        "surface_emotion": "serene_velvet_complacency",
                        "hidden_underlying_emotion": "quiet_underestimation_of_lukas_steiners_knowledge_of_haus_bruckner_cable_routing",
                    },
                    "needs": ["Keep pressure tight on Marcel and Margot until Tuesday noon while observing Beatrice's escrow rules on paper"],
                    "intentions": "Take an unhurried afternoon walk along Bull Street observing Helena's locked studio storefront.",
                    "internal_monologue": "A polite morning greeting at Gabriel's gate, and by Tuesday noon their little antique dealer runs out of liquidity. Truly, finance is far more civilized than swords.",
                    "offscreen_activity": "From his rented apartment overlooking Forsyth Park, Dietrich Hofmann logs confirmation that Savannah's harbor broker served Marcel's $180,000 liquidity notice, unaware that Lukas Steiner and Raymond Cleary are already tracing his local Forsyth cable relay with Arthur Pendelton.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_99_script},
        "player_handoff": {
            "active_dilemma": "Savannah is mobilizing Arthur Pendelton and Lukas Steiner to catch Hofmann under Exception 2 escrow rules tomorrow, while Director Alois Gruber's 4:00 PM Hofburg Reading Hall reception begins in Vienna.",
            "prompt": "Advancing two hours and thirty minutes to Saturday 4:00 PM inside Palais Bruckner's vaulted Hofburg Reading Hall beside sovereign Eighth Peer Helena before Director Alois Gruber, Celeste, Grafin Mathilde von Sternberg, Kanzleirat Franziska Hofer, and Oberrat Ernst Lindner, how do you step onto Vienna's floor unmasked?",
        },
    }

    # =========================================================================
    # BEAT 100: Hofburg Reading Hall - The Winter Wolf of Haus Bruckner
    # =========================================================================
    move_100 = (
        "Advancing two hours and thirty minutes to Saturday afternoon at 4:00 PM inside Palais "
        "Bruckner's vaulted Hofburg Reading Hall, I walk openly beside Helena under my true legal "
        "name, Katarina Petrova, wearing zero aliases and resting my scarred left palm visibly on "
        "my leather folio. Watching Director Alois Gruber test Helena with velvet hospitality and "
        "a subtle compulsion cue before Grafin Mathilde von Sternberg, Celeste, Archivist Franziska "
        "Hofer, and Protocol Marshal Ernst Lindner, I stand cleanly at Helena's shoulder as her equal "
        "sworn Advocate, letting Clarisse Bouchard's sovereign heir answer Gruber's trap herself "
        "while clocking every movement of Hofer and Lindner."
    )

    beat_100_script = (
        "INT. PALAIS BRUCKNER - HOFBURG READING HALL - DAY (SATURDAY, 4:00 PM)\n\n"
        "Tall baroque bookcases rise toward snow-lit clerestory arches above a forty-foot green marble "
        "council table. Silver-bearded Director Alois Gruber, regal in charcoal wool and gold signet, "
        "slides a porcelain teacup and a cream procedural waiver smoothly toward Helena across the "
        "polished stone as Grafin Mathilde von Sternberg watches in crisp silence beside Celeste. "
        + sc(
            "M",
            "person_or_agent",
            "npc_alois_gruber",
            50,
            {
                "location": "vienna_hofburg_reading_hall",
                "age": 520,
                "role": "vienna_seven_house_directorate_patriarch_antagonist",
                "emotional": "velvet_habsburg_amusement -> clipped_alert_recalculation",
                "knowledge_gained": "helena_is_completely_vervain_immune_and_refuses_interim_procedural_proxy",
            },
            "Director Alois Gruber tested Helena with a velvet compulsion cue and saw it bounce cleanly off her Beat 1 vervain immunity",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_mathilde_sternberg",
            50,
            {
                "location": "vienna_hofburg_reading_hall",
                "age": 340,
                "role": "vienna_house_sternberg_senior_peer_swing_vote",
                "emotional": "cool_aristocratic_skepticism -> intrigued_watchful_appraisal",
                "knowledge_gained": "helena_defeated_grubers_table_compulsion_without_blinking",
            },
            "Grafin Mathilde von Sternberg witnessed Helena reject Gruber's subtle compulsion test with sovereign poise",
        )
        + "\n\nGRUBER\n"
        "Welcome to Vienna, Fraulein Bouchard, and welcome back to Austrian soil, Frau Petrova, "
        "even without the forged Vienna passport you so dramatically burned on Savannah oak last "
        "month. Do drink your lime-blossom tea, child; travel across the Atlantic tires mortal "
        "nerves, so you will naturally feel quite relieved signing this brief interim floor proxy "
        "letting Haus Bruckner present your preliminary docket cleanly.\n\n"
        "Helena does not blink as Gruber's dark, five-century compulsion hums flat against her "
        "vervain-steeped blood. Touching her Beat 1 sapphire brooch calmly, she slides Gruber's "
        "unopened teacup three inches back across green marble and sets Margot's certified 1790 "
        "plates plus Marcel's German-silver dividers squarely on top of his waiver. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            50,
            {
                "location": "vienna_hofburg_reading_hall",
                "emotional": "fearless_transatlantic_command -> unshakeable_sovereign_challenge",
                "knowledge_gained": "gruber_attempted_covert_compulsion_despite_400m_franc_savannah_escrow",
            },
            "Helena blocked Gruber's covert compulsion openly via vervain tisane and cited 1790 Article Twelve Safe-Conduct before Celeste and Sternberg",
        )
        + "\n\nHELENA\n"
        "Keep your lime-blossom tea, Director Gruber; I drank Bull Street vervain before crossing "
        "your threshold. And kindly remind your clerks that attempting covert coercion against an "
        "Eighth Peer on Austrian soil triggers Exception Two of Clarisse Bouchard's 1790 Bond, "
        "forfeiting four hundred million francs in Magistrate Moreau's Savannah safe.\n\n"
        "CELESTE\n"
        "Geneva logs that attempted tea waiver on the official observer ledger, Director Gruber. "
        "One millimeter further and I telegraph Beatrice Moreau tonight.\n\n"
        "STERNBERG\n"
        "Sharp eyes for twenty-six, Fraulein Bouchard. Yet courage does not explain why your "
        "sworn Advocate still owes Haus Bruckner an unredeemed October 1919 New Orleans credit "
        "slip, or why you bypassed our official diplomatic suites this morning.\n\n"
        "Gruber's silver beard tilts in cold, unhurried amusement. He taps two rings lightly "
        "against the green marble as Kanzleirat Franziska Hofer grips a locked folio tight against "
        "her chest and Protocol Marshal Oberrat Ernst Lindner rolls back the tall brass screen "
        "along the east wall, revealing Arch-Prefect Ludvik Kral seated in Austrian escort cuffs "
        "behind the witness bar. "
        + sc(
            "M",
            "person_or_agent",
            "npc_franziska_hofer",
            50,
            {
                "location": "vienna_hofburg_reading_hall",
                "age": 215,
                "role": "vienna_seven_house_chief_vault_archivist",
                "emotional": "rigid_habsburg_watchfulness",
                "knowledge_gained": "helena_brought_savannah_1790_plates_and_precision_dividers_to_vienna",
            },
            "Chief Vault Archivist Kanzleirat Franziska Hofer observed Helena's plates while gripping the locked 1790 Counter-Annex",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_ernst_lindner",
            50,
            {
                "location": "vienna_hofburg_reading_hall",
                "age": 190,
                "role": "vienna_directorate_protocol_marshal_escort_warden",
                "emotional": "stiff_imperial_garrison_discipline",
                "knowledge_gained": "katarina_petrova_and_helena_bouchard_entered_under_geneva_safe_conduct",
            },
            "Protocol Marshal Oberrat Ernst Lindner unveiled Arch-Prefect Ludvik Kral in Austrian escort cuffs",
        )
        + "\n\nGRUBER\n"
        "How delightful that you prefer open daylight, Frau Petrova. Then let us dispense with "
        "tea altogether. Oberrat Lindner, present Vienna's subpoenaed witness from Geneva remand: "
        "Arch-Prefect Ludvik Kral has a pre-1712 ledger margin Fraulein Bouchard simply must hear."
    )

    beat_100 = {
        "turn_metadata": {
            "beat_id": 100,
            "scene_title": "The Winter Wolf of Haus Bruckner",
            "location_id": "vienna_hofburg_reading_hall",
            "in_world_timestamp": "2026-11-28T16:00:00Z",
            "in_world_day_label": "Saturday, Nov 28, 2026 - 4:00 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 30 minutes",
            "calendar_check": "Advances monotonically +2h 30m from Beat 99 (13:30 -> 16:00 UTC, Saturday Nov 28, 2026); 5 days to Thursday Dec 3 Conclave.",
            "why_cut_here": "Delivers the flagship first clash with Director Alois Gruber: pays off Season 1 Beat 1/5 vervain & brooch, Beat 39 burned Vienna passport, live Exception 2 400M franc collateral threat, introduces Sternberg/Hofer/Lindner on screen, and pulls back the brass curtain straight onto Ludvik Kral!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gruber wants to quietly neutralize Helena's speaking floor and rattle Katarina before Sternberg; Helena and Katarina want to claim sovereign Eighth-Peer standing and read Vienna's insiders.",
                    "what_if_they_fail": "Signing Gruber's interim proxy strips Helena's floor voice and hands Gruber uncontested control over Kral's testimony.",
                    "why_now": "Saturday's 4:00 PM Hofburg reception is the first public test in front of swing peer Mathilde von Sternberg and Geneva Observer Celeste.",
                },
                "value_charge_flip": "opening_dominance: gruber_velvet_trap -> helena_sovereign_parry_answered_by_krals_unveiling",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (5 days to Dec 3), trg_vienna_eighth_peer_proxy_bond (51.53h / 168.0h elapsed - Exception 2 invoked aloud as deterrence!).",
                "someone_behaves_badly": "Gruber calmly attempts covert compulsion across a teacup despite a 400M franc Safe-Conduct bond, banking on polite deniability until Helena and Celeste call him straight onto the record.",
            },
            "core_problem": "IS: Gruber smoothly tests the boundary of Safe-Conduct Escrow, sneers at Katarina's Beat 39 burned passport, and unveils Ludvik Kral as his pre-1712 witness; SHOULD: Helena and Katarina must hold complete poise before Mathilde von Sternberg while isolating Franziska Hofer's suppressed 1790 Counter-Annex.",
            "pressure_and_dilemma": "Calling out Gruber's compulsion earns Sternberg's cool respect and Celeste's formal log, yet provokes Gruber into unveiling his sharpest weapon early: Ludvik Kral on Vienna's witness bench.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Gruber introduces Ludvik Kral's pre-1712 Prague claim to taint Savannah's 1790 Charter before Thursday's vote.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "51.53h / 168.0h elapsed. Helena and Celeste directly weaponize Exception 2 (400M franc collateral forfeiture) to shut down Gruber's subtle compulsion test on the spot.",
                },
            ],
            "who_knows_what": {
                "npc_alois_gruber": {
                    "knows": [
                        "Helena Bouchard drinks vervain and cannot be subtly nudged across a teacup",
                        "Katarina Petrova burned her forged Vienna passport in Savannah last month",
                        "Celeste will enforce Exception 2 strictly if he crosses overt coercion lines",
                    ],
                    "falsely_believes": ["Unveiling Ludvik Kral's 1711 Prague-to-Vienna excise margin will instantly shatter Mathilde von Sternberg's moderate sympathy"],
                    "hides": ["Genuine irritation that Franziska Hofer still insists on keeping Heinrich Bruckner's 1790 Counter-Annex physically intact instead of incinerated"],
                    "must_not_know": ["That Katarina already noticed Franziska Hofer's tight grip on the locked 1790 Counter-Annex folio"],
                },
                "npc_mathilde_sternberg": {
                    "knows": [
                        "Helena Bouchard resisted Gruber's covert compulsion cleanly and cited 1790 Article Twelve law without flinching",
                        "Katarina Petrova still carries an unredeemed October 1919 Haus Bruckner credit slip",
                    ],
                    "falsely_believes": ["Ludvik Kral's witness appearance is purely a routine Prague debt-provenance subpoena"],
                    "hides": ["Sharp contempt watching Gruber stoop to teacup compulsion against a mortal peer"],
                    "must_not_know": ["That Gruber intends to lock Heinrich Bruckner's 1790 Counter-Annex behind unanimous Gold Seal wax on Monday morning"],
                },
                "npc_franziska_hofer": {
                    "knows": [
                        "She holds the sealed 1790 Heinrich Bruckner Counter-Annex inside her locked folio",
                        "Helena Bouchard laid authentic Savannah photographic plates and German-silver dividers on Gruber's desk",
                    ],
                    "falsely_believes": ["Gruber will eventually permit proper archival cross-indexing of the 1790 annex after Dec 3"],
                    "hides": ["Acute Habsburg archival discomfort seeing an original co-founder annex withheld from a sitting peer"],
                    "must_not_know": ["That Katarina is already reading her archival pride as tomorrow morning's clean institutional opening"],
                },
            },
            "cause_and_effect": "Helena defeats Gruber's velvet compulsion via Beat 1/5 vervain and invokes Exception 2's 400M franc collateral beside Celeste -> Because Gruber realizes soft persuasion will not bend Clarisse Bouchard's heir -> Gruber pulls back the brass screen to unleash Arch-Prefect Ludvik Kral directly onto Vienna's floor.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Snarl in villainous rage when Helena resists his compulsion.",
                    "original_chosen_reaction": "Pivot smoothly with velvet Habsburg composure, treat her defiance as amusing candor, and unveil Ludvik Kral like an orchestra conductor lifting a baton.",
                    "new_light_reframe": "Establishes Gruber as an HBO-caliber aristocratic apex predator far deadlier than Viktor Novak.",
                    "voice_fingerprint_check": "Silk-voiced, iron-backed imperial Viennese financier.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seeing Ludvik Kral alive in Austrian escort iron pulls Beat 59's Tybee silver palm scar tight with cold, clean focus.",
                    "whole_life_pressure": "Must watch Hofer's folio and Lindner's escort protocol closely while Kral speaks next.",
                    "sensory_perceptions": {
                        "sight": "Franziska Hofer's gloved thumb pressing tight against a waxed red ribbon on her locked 1790 folio.",
                        "hearing": "Heavy brass partition wheels rolling smoothly over marble tiles.",
                        "touch_and_kinesthetics": "Scarred left palm steady against the leather spine of Margot's archival binder.",
                        "smell": "Beeswax, hot lime-blossom tea, and cold iron cuffs.",
                        "taste": "Sharp metallic winter air.",
                    },
                    "triggered_memories": ["Burning her forged Vienna escape passport on Beatrice Moreau's oak gavel block in Season 1 Beat 39."],
                    "emotions": {
                        "surface_emotion": "glacial_unblinking_composure",
                        "hidden_underlying_emotion": "fierce_pride_watching_helena_crush_grubers_teacup_trick_all_on_her_own",
                    },
                    "needs": ["Hear Kral's exact pre-1712 accusation", "Spot the vulnerability in Gruber's sealed 1790 Counter-Annex"],
                    "intentions": "Await player move confronting Ludvik Kral across the marble rail.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Mild surprise at how cleanly a twenty-six-year-old Georgia mortal blocked five centuries of Viennese cadence.",
                    "whole_life_pressure": "Must hold Mathilde von Sternberg's moderate house inside the conservative bloc through Thursday roll-call.",
                    "sensory_perceptions": {
                        "sight": "Marcel's gleaming German-silver dividers resting impertinently atop his cream waiver.",
                        "hearing": "Celeste's crisp pen logging his tea test in Geneva's observer book.",
                        "touch_and_kinesthetics": "Warm gold ring rapping twice on green marble.",
                        "smell": "Lime tea and aged parchment.",
                        "taste": "Dry vintage wine.",
                    },
                    "triggered_memories": ["Clarisse Bouchard slamming a Savannah port chart onto this exact marble table in 1790."],
                    "emotions": {
                        "surface_emotion": "impeccable_grandmaster_courtesy",
                        "hidden_underlying_emotion": "keen_predatory_enjoyment_finding_worthy_opponents",
                    },
                    "needs": ["Let Kral poison Savannah's 1790 capital provenance in front of Sternberg", "Keep Franziska Hofer's 1790 Counter-Annex locked until Monday's Gold Seal"],
                    "intentions": "Give Ludvik Kral the floor behind Ernst Lindner's brass barrier.",
                    "internal_monologue": "Vervain in her blood and Clarisse Bouchard's nerve in her voice. No matter. Let Mathilde von Sternberg hear where Prague says Savannah's gold came from.",
                },
                {
                    "character_id": "npc_mathilde_sternberg",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Three centuries of chafing under Haus Bruckner's banking arrogance makes Helena's crisp pushback quietly gratifying.",
                    "whole_life_pressure": "House Sternberg's Adriatic grain shipping lines depend on Geneva tariff neutrality this winter.",
                    "sensory_perceptions": {
                        "sight": "Ludvik Kral stepping forward behind Ernst Lindner's escort chains.",
                        "hearing": "Soft clink of Austrian diplomatic wrist-iron against the witness rail.",
                        "touch_and_kinesthetics": "Heavy sable wrap warm over her shoulders.",
                        "smell": "Cedar, cold brass, and old paper.",
                        "taste": "Unsweetened espresso.",
                    },
                    "triggered_memories": ["Her grandfather warning her in 1812 never to sign an unread Haus Bruckner consolidation bond."],
                    "emotions": {
                        "surface_emotion": "austere_imperial_neutrality",
                        "hidden_underlying_emotion": "sharp_curiosity_to_test_katarina_petrova_privately_tomorrow",
                    },
                    "needs": ["Assess whether Kral's Prague evidence is genuine or another Gruber monopoly ploy"],
                    "intentions": "Listen silently to Kral's accusation, then summon Helena and Katarina to Palais Sternberg tomorrow at noon.",
                    "internal_monologue": "Gruber actually tried teacup compulsion right in front of Geneva's observer. Sloppy, Alois. Still, if Kral has real Prague ink against Savannah, I will not bleed for sentiment.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_lukas_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet stubborn Graz appellate pride drives him through six hundred lines of Savannah commercial cable relay logs.",
                    "whole_life_pressure": "11:00 AM Saturday in Savannah; Arthur Pendelton needs his notarized cable trace before Sunday court chambers open.",
                    "sensory_perceptions": {
                        "sight": "Commercial routing stamp proving a Zurich reinsurance instruction bounced straight from Forsyth Park's local leased line at 1:14 AM.",
                        "hearing": "Raymond Cleary exhaling a sharp satisfied whistle over his shoulder.",
                        "touch_and_kinesthetics": "Warm pen rolling smoothly across yellow Chatham County legal pad.",
                        "smell": "Ink toner and Bay Street rain.",
                        "taste": "Strong dark coffee.",
                    },
                    "triggered_memories": ["Recognizing Dietrich Hofmann's personal three-digit Haus Bruckner routing prefix from his Vienna clerkship."],
                    "emotions": {
                        "surface_emotion": "intense_appellate_concentration",
                        "hidden_underlying_emotion": "quiet_vindicated_relief_finding_the_exact_smoking_cable",
                    },
                    "needs": ["Deliver the Forsyth routing match to Gabriel and Beatrice Moreau tonight"],
                    "intentions": "Cross-sign the Savannah commercial routing affidavit beside Raymond Cleary and Arthur Pendelton.",
                    "internal_monologue": "Prefix 419-HB routed straight from Forsyth Park at one-fourteen in the morning. Doctor Hofmann forgot I spent three years coding his own Viennese telex headers.",
                    "offscreen_activity": "Inside Oglethorpe Square with Arthur Pendelton and Raymond Cleary, uncompelled Lukas Steiner identifies Dietrich Hofmann's personal Haus Bruckner cable prefix originating directly from Forsyth Park at 1:14 AM, arming Beatrice Moreau for Sunday's Exception 2 escrow ambush.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_100_script},
        "player_handoff": {
            "active_dilemma": "Helena smashed Gruber's covert compulsion with Beat 1/5 vervain and Exception 2's 400M franc bond, only for Gruber to unveil Arch-Prefect Ludvik Kral behind Ernst Lindner's escort iron.",
            "prompt": "Holding steady twenty-eight minutes later at Saturday 4:28 PM inside the Hofburg Reading Hall as Arch-Prefect Ludvik Kral unveils his traded pre-1712 Prague claim before Mathilde von Sternberg and Celeste while Franziska Hofer clutches the locked 1790 Counter-Annex, how do you press the tell you just caught on Hofer without giving Gruber an inch?",
        },
    }

    return [
        (move_97, beat_97),
        (move_98, beat_98),
        (move_99, beat_99),
        (move_100, beat_100),
    ]


def _build_beats_101_to_104() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 101-104: Ludvik Kral's 1711 excise accusation in Hofburg Reading Hall,
    Katarina and Gabriel's transatlantic intimacy & Sunday dawn cut, planting
    trg_hofer_bruckner_seal_countersign strictly on culpable Archivist Franziska Hofer,
    and Grafin Mathilde von Sternberg's 1919/1986 reckoning at Palais Sternberg."""

    # =========================================================================
    # BEAT 101: Hofburg Reading Hall - The Witness in Escort Iron
    # =========================================================================
    move_101 = (
        "Holding completely still twenty-eight minutes later at Saturday 4:28 PM inside the Hofburg "
        "Reading Hall beside Helena, I refuse to grant Arch-Prefect Ludvik Kral a single flicker of "
        "heat as Oberrat Ernst Lindner locks his Austrian escort chain to the witness bar. Letting "
        "Kral lay out his traded pre-1712 Prague accusation before Grafin Mathilde von Sternberg "
        "and Geneva Observer Celeste, I fix my gaze sharply on the red-ribboned 1790 Heinrich "
        "Bruckner Counter-Annex gripped beneath Kanzleirat Franziska Hofer's gloved thumb and press "
        "publicly for open archival inspection of Vienna's own 1790 capital ledger."
    )

    beat_101_script = (
        "INT. PALAIS BRUCKNER - HOFBURG READING HALL - DAY (SATURDAY, 4:28 PM)\n\n"
        "Steel escort links clink softly against brass as Oberrat Ernst Lindner snaps Ludvik "
        "Kral's Vienna custody chain onto the witness lectern. Kral's pale gaze locks straight "
        "onto Katarina's scarred left palm with venomous satisfaction as he spreads a brittle "
        "parchment copy beneath the hall lamps. "
        + sc(
            "M",
            "person_or_agent",
            "npc_ludvik_kral",
            50,
            {
                "location": "vienna_hofburg_reading_hall",
                "emotional": "venomous_opportunistic_triumph -> icy_theatrical_malice",
                "knowledge_gained": "mathilde_von_sternberg_is_visibly_rattled_by_prague_1711_capital_taint_claim",
            },
            "Ludvik Kral entered his 1711 Prague-to-Vienna excise claim onto the Hofburg floor to taint Helena's 1790 Charter",
        )
        + "\n\nKRAL\n"
        "You look quite healthy for a woman who bled across Tybee gravel, Katarina Petrova. "
        "Naturally, Geneva's moderates vacated your personal 1712 indictment after Viktor Novak "
        "died on that dock. Yet read this authenticated 1711 Prague-to-Vienna Transfer Margin "
        "before Thursday's vote, Grafin von Sternberg.\n"
        "Savannah's 1790 Charter was never capitalized with clean colonial shipping drafts. Three "
        "hundred thousand florins of Clarisse Bouchard's founding bullion came straight out of "
        "an unpaid Prague High Seat excise ledger vanished during the 1712 unrest. Under "
        "Continental Charter Law, a seat founded on tainted excise forfeits straight back to "
        "Vienna's Seven Houses regardless of who stands beside Fraulein Bouchard today.\n\n"
        "STERNBERG\n"
        "Quiet, Kral; spare me Bohemian dramatics and answer one banking question. If Clarisse "
        "Bouchard's 1790 Savannah capital came from Prague excise instead of Virginia tobacco and "
        "indigo bills, then Heinrich Bruckner's original 1790 Vienna Counter-Annex will list the "
        "exact bullion provenance in ink. Kanzleirat Hofer, bring that Counter-Annex forward.\n\n"
        "Across the table, Franziska Hofer's gloved thumb stiffens unmistakably along the crimson "
        "wax ribbon of her cedar folio before Director Alois Gruber raises one smooth hand, "
        "snapping the archive lock cleanly shut before she can rise. "
        + sc(
            "W",
            "object",
            "obj_1790_heinrich_bruckner_annex",
            75,
            {
                "spatial_location": "vienna_hofburg_third_floor_vault",
                "physical_condition": "sealed_1790_counter_annex_documenting_savannah_capital_provenance_and_34mm_copper_shear",
                "ownership_possession": "locked_under_alois_gruber_order_in_franziska_hofer_custody",
            },
            "Director Alois Gruber barred open inspection of Heinrich Bruckner's 1790 Counter-Annex until Thursday's roll-call",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_franziska_hofer",
            25,
            {
                "emotional": "rigid_habsburg_watchfulness -> prickly_suppressed_archival_dismay",
                "knowledge_gained": "gruber_ordered_her_to_withhold_authentic_1790_co_founder_annex_from_sternberg_and_helena",
            },
            "Franziska Hofer bristled silently under Habsburg archival pride when Gruber sealed the 1790 Counter-Annex off the table",
        )
        + "\n\nGRUBER\n"
        "Regrettably not today, Mathilde. Heinrich Bruckner's 1790 notes remain private family "
        "correspondence under Haus Bruckner's archival seal until formal Thursday roll-call. "
        "Kanzleirat Hofer will return the folio to the third-floor annex vault immediately.\n\n"
        "HOFER\n"
        "As the Director orders. Though for the archival register, my Sunday morning inventory "
        "still requires a routine humidity check on the third-floor cedar racks at ten-fifteen.\n\n"
        "HELENA\n"
        "Funny how fast Vienna locks up its own ink the second Savannah asks to check the math, "
        "Director Gruber. We heard every word, Arch-Prefect Kral; see you back in daylight once "
        "Geneva checks your chain of custody.\n\n"
        "CELESTE\n"
        "Session adjourned for Saturday. Oberrat Lindner, log Kral's escort cuffs back into the "
        "east wing; Geneva demands every Prague cipher serial entered on public docket before "
        "Thursday morning."
    )

    beat_101 = {
        "turn_metadata": {
            "beat_id": 101,
            "scene_title": "The Witness in Escort Iron",
            "location_id": "vienna_hofburg_reading_hall",
            "in_world_timestamp": "2026-11-28T16:28:00Z",
            "in_world_day_label": "Saturday, Nov 28, 2026 - 4:28 PM",
        },
        "author_simulation": {
            "time_step_duration": "28 minutes",
            "calendar_check": "Advances monotonically +28m from Beat 100 (16:00 -> 16:28 UTC, Saturday Nov 28, 2026).",
            "why_cut_here": "Reveals Kral's lethal 1711 excise gambit threatening Helena's Eighth Seat even after Katarina's personal acquittal, exposes Gruber hiding Heinrich Bruckner's 1790 Counter-Annex, and lets Franziska Hofer accidentally drop her exact Sunday 10:15 AM solitary inventory window!",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Kral and Gruber want Sternberg to doubt Savannah's 1790 capital provenance; Katarina and Helena want open access to Heinrich Bruckner's 1790 Counter-Annex.",
                    "what_if_they_fail": "If Kral's 1711 excise claim stands unrefuted through Thursday, Vienna's moderate houses vote with Gruber to void Helena's Eighth Seat legally.",
                    "why_now": "Gruber just sealed the 1790 Counter-Annex into the third-floor vault until Thursday, leaving Hofer's Sunday 10:15 AM inventory as the only clean opening.",
                },
                "value_charge_flip": "charter_legitimacy: proven_in_savannah -> endangered_by_1711_excise_taint_and_sealed_vienna_annex",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (5 days to Dec 3), trg_vienna_eighth_peer_proxy_bond (52.00h / 168.0h elapsed).",
                "someone_behaves_badly": "Ludvik Kral deliberately flaunts Katarina's Beat 59 silver palm scar from behind Austrian diplomatic escort iron while twisting her own 1712 exoneration against Helena.",
            },
            "core_problem": "IS: Gruber locked Heinrich Bruckner's 1790 Counter-Annex out of discovery so Kral's 1711 excise claim poisons Sternberg's mind; SHOULD: Katarina must meet Kanzleirat Franziska Hofer during her Sunday 10:15 AM inventory and arm Hofer's Habsburg archival conscience without touching a single innocent Viennese mortal.",
            "pressure_and_dilemma": "Breaking into Palais Bruckner's third-floor vault physically would hand Gruber a lawful Safe-Conduct breach excuse, so Katarina must defeat Gruber's lock purely through institutional leverage and surgical trigger craft.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Kral enters his 1711 Prague excise claim directly onto Vienna's pre-conclave record while Gruber seals the disproving 1790 Counter-Annex.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "52.00h / 168.0h elapsed. Safe-Conduct forbids Katarina or Helena from violent vault entry, channeling the fight straight into lawful archival protocol.",
                },
            ],
            "who_knows_what": {
                "npc_ludvik_kral": {
                    "knows": [
                        "His 1711 Prague excise claim rattled Grafin Mathilde von Sternberg",
                        "He still holds the far deadlier 1711 Blood-Oath Concordat locked inside his black-iron cipher box for Wednesday",
                    ],
                    "falsely_believes": ["Katarina and Helena will waste three days chasing the 1790 Counter-Annex while missing his real Wednesday bomb"],
                    "hides": ["Savage delight saving Celeste de Montclair's 1711 crimson seal for the final eve of Conclave"],
                    "must_not_know": ["That Katarina already mapped Oberrat Ernst Lindner as a future procedural choke point on his custody chain"],
                },
                "npc_franziska_hofer": {
                    "knows": [
                        "Heinrich Bruckner's 1790 Counter-Annex explicitly records Virginia tobacco and indigo drafts, not Prague bullion",
                        "Gruber just ordered her to lock away an authentic co-founder ledger during an active peer audit",
                    ],
                    "falsely_believes": ["Mentioning her Sunday 10:15 AM humidity check was merely routine archival transparency"],
                    "hides": ["Quiet professional disgust at Alois Gruber treating imperial linen rag paper like a back-alley shell game"],
                    "must_not_know": ["That Katarina Petrova plans to walk into her third-floor annex at 10:15 AM tomorrow"],
                },
                "npc_mathilde_sternberg": {
                    "knows": [
                        "Gruber abruptly refused to open Heinrich Bruckner's 1790 Counter-Annex the second she asked to check Kral's math",
                        "Helena Bouchard called Gruber's concealment straight out in open hall",
                    ],
                    "falsely_believes": ["Gruber might still hold a genuine smoking gun justifying his secrecy"],
                    "hides": ["Growing determination to summon Helena and Katarina privately to Palais Sternberg at Sunday noon"],
                    "must_not_know": ["That Franziska Hofer already suspects Gruber is falsifying the archival record"],
                },
            },
            "cause_and_effect": "Kral drops his 1711 Prague excise claim and Gruber seals Heinrich Bruckner's disproving 1790 Counter-Annex -> Because Franziska Hofer inadvertently reveals her Sunday 10:15 AM third-floor inventory window -> Katarina gains a surgical Sunday morning target on Hofer right before Sternberg's noon summons.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ludvik_kral",
                    "obvious_cliche_reaction": "Rant wildly about killing Katarina and scream threats through his cuffs.",
                    "original_chosen_reaction": "Concede Katarina's 1712 personal acquittal with icy theatrical polish, then pivot cleanly to attacking Clarisse Bouchard's 1790 capital provenance straight at Mathilde von Sternberg's banker instincts.",
                    "new_light_reframe": "Turns Kral from a defeated Season 1 thug into a genuinely dangerous Season 2 legal saboteur.",
                    "voice_fingerprint_check": "Silk-venomous, calculating Bohemian aristocrat.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Hofer stiffen over Gruber's seal order clicks every gear in her mind cleanly: Hofer's pride in Habsburg ink is the exact lever needed tomorrow at 10:15 AM.",
                    "whole_life_pressure": "Snow deepens outside Palais Bruckner; promised Gabriel she would call Forsyth parlor tonight.",
                    "sensory_perceptions": {
                        "sight": "Red archival ribbon pressed tight under Franziska Hofer's white cotton glove.",
                        "hearing": "Kral's escort links rasping softly as Ernst Lindner steers him back behind brass.",
                        "touch_and_kinesthetics": "Cold marble edge cool under her fingertips.",
                        "smell": "Old iron-gall ink, beeswax, and winter wool.",
                        "taste": "Bitter frost.",
                    },
                    "triggered_memories": ["Planting trg_keller_geneva_seal_ledger_parity purely on Matthias Keller's Bernese pride in Beat 84."],
                    "emotions": {
                        "surface_emotion": "ice_cool_detachment",
                        "hidden_underlying_emotion": "sharp_quiet_fatigue_longing_for_ten_unguarded_minutes_with_gabriel_tonight",
                    },
                    "needs": ["Return safely to Josefstädter Strasse", "Call Gabriel tonight and prepare Sunday's 10:15 AM move on Franziska Hofer"],
                    "intentions": "Await player move advancing to Saturday night's transatlantic call with Gabriel.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ludvik_kral",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Austrian escort cuffs chafe his wrists, fueling quiet obsessive savoring of Wednesday's real surprise.",
                    "whole_life_pressure": "Ernst Lindner watches his every breath like a clockwork garrison sergeant.",
                    "sensory_perceptions": {
                        "sight": "Mathilde von Sternberg's cool frown settling over the 1711 excise copy.",
                        "hearing": "Celeste's curt demand for Geneva chain-of-custody logs.",
                        "touch_and_kinesthetics": "Heavy steel links dragging along his black wool cuffs.",
                        "smell": "Oil-rubbed iron and candle tallow.",
                        "taste": "Dry bitter malice.",
                    },
                    "triggered_memories": ["Celeste's youthful hand stamping crimson wax onto Prague's 1711 Concordat beside Alois Gruber."],
                    "emotions": {
                        "surface_emotion": "composed_aristocratic_spite",
                        "hidden_underlying_emotion": "ravenous_anticipation_saving_celestes_1711_seal_for_wednesday",
                    },
                    "needs": ["Keep his black-iron 1711 cipher box locked out of Celeste's sight until Wednesday afternoon"],
                    "intentions": "Let Ernst Lindner escort him smoothly back to the east wing while Gruber seals the 1790 annex.",
                    "internal_monologue": "Let them chase Heinrich Bruckner's little tobacco ledger all weekend. Wait until Celeste de Montclair sees her own 1711 crimson seal spill across marble on Wednesday.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Low-country evening settles quiet over Forsyth parlor as he waits beside the phone for Katarina's Vienna call.",
                    "whole_life_pressure": "11:28 AM Saturday in Savannah; Lukas Steiner just arrived at Forsyth Square with Arthur Pendelton's notarized Forsyth Park cable routing affidavit.",
                    "sensory_perceptions": {
                        "sight": "Yellow Chatham County legal sheet proving Dietrich Hofmann wired Zurich straight from Forsyth Park at 1:14 AM.",
                        "hearing": "Marcel laughing grimly from the hallway holding a fresh thermos of coffee.",
                        "touch_and_kinesthetics": "Warm brass Forsyth house key gleaming calmly atop his 1919 letter.",
                        "smell": "Live-oak rain, cedar kindling, and dark chicory roast.",
                        "taste": "Rich coffee.",
                    },
                    "triggered_memories": ["Standing across Beatrice's courtroom bench watching Hofmann smile as if Georgia clerks never read cable headers."],
                    "emotions": {
                        "surface_emotion": "quiet_wolfish_satisfaction",
                        "hidden_underlying_emotion": "deep_steady_longing_for_katarinas_voice_tonight",
                    },
                    "needs": ["Deliver Steiner's notarized cable proof straight to Beatrice Moreau for tomorrow's 12:45 PM escrow ambush"],
                    "intentions": "Lock the affidavit in his coat, build the evening hearth fire in Forsyth parlor, and wait by the private line.",
                    "internal_monologue": "Prefix 419-HB straight out of Hofmann's Forsyth flat at one-fourteen in the morning. Tomorrow at twelve-forty-five, Beatrice puts four hundred million Austrian francs on the chopping block.",
                    "offscreen_activity": "At Forsyth Square, Gabriel receives Lukas Steiner and Arthur Pendelton's notarized cable-routing proof catching Dietrich Hofmann red-handed wiring Savannah's harbor broker from his Forsyth flat, setting up Sunday's Exception 2 ambush.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_101_script},
        "player_handoff": {
            "active_dilemma": "Kral's 1711 excise claim has rattled Mathilde von Sternberg while Gruber sealed Heinrich Bruckner's 1790 Counter-Annex, yet Franziska Hofer dropped her Sunday 10:15 AM solo inventory window.",
            "prompt": "Advancing six hours and forty-two minutes to Saturday night at 11:10 PM inside Frau Ingrid Steiner's quiet lamplit attic room as Vienna snow gathers on the sill and you dial Gabriel's Forsyth parlor hearth line across four thousand miles, how do you drop every ounce of tactical armor with him before fading cleanly into Sunday morning's reckoning?",
        },
    }

    # =========================================================================
    # BEAT 102: Josefstädter Strasse Attic - Snow on the Sill, Hearth Across the Sea
    #           (Consensual Adult Intimacy Beat #1: 50% Soft-Erotic / 50% Fade-to-Black)
    # =========================================================================
    move_102 = (
        "Advancing six hours and forty-two minutes to Saturday night at 11:10 PM inside Frau Ingrid "
        "Steiner's quiet shuttered attic room on Josefstädter Strasse while Helena sleeps downstairs "
        "and heavy Vienna snow collects along the sill, I unbutton my charcoal wool collar beside the "
        "warm tiled stove and dial Gabriel's private Forsyth parlor line across four thousand miles. "
        "Letting every velvet shield fall away in unguarded power parity as his low hearthlit voice "
        "answers beside our brass key and 1919 letter, I trace my own warm collarbone and lips softly "
        "against memory of his slow kisses along jaw, throat, and silk shoulders, sharing unhurried "
        "breath and quiet sensual longing through the receiver before fading cleanly to black straight "
        "into Sunday morning at 8:05 AM when Frau Ingrid Steiner knocks with fresh coffee and a "
        "wax-stamped noon summons from Grafin Mathilde von Sternberg."
    )

    beat_102_script = (
        "INT. JOSEFSTADTER STRASSE ATTIC ROOM - VIENNA - NIGHT (SATURDAY, 11:10 PM)\n\n"
        "Snow drifts silently past dark eaves while low amber stove light warms Katarina's loosened "
        "silk collar beside the encrypted receiver. Across the ocean in Forsyth parlor, firelight "
        "crackles softly behind Gabriel's hushed, unhurried voice. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "location": "forsyth_parlor",
                "emotional": "taut_protective_savannah_command -> deeply_tender_transatlantic_devotion",
                "knowledge_gained": "helena_defeated_grubers_compulsion_and_katarina_targets_franziska_hofer_sunday_morning",
            },
            "Gabriel and Katarina shared an unhurried, deeply consenting transatlantic night across snow and hearth firelight",
        )
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "vienna_josefstadt_refuge",
                "emotional": "sharp_winter_vienna_readiness -> unguarded_hearth_anchored_tenderness",
            },
            "Katarina let every survivalist mask drop in unguarded mutual intimacy with Gabriel across the Atlantic",
        )
        + "\n\nGABRIEL (V.O.)\n"
        "Shut your briefcase for one hour, Katarina, and lean back against that warm Viennese "
        "stove. I am sitting right beside our fireplace with the brass key glinting atop 1919, "
        "wishing my hands were sliding slow beneath your silk collar instead of gripping cold "
        "plastic four thousand miles west.\n"
        "Close your eyes and stay with my voice, love. Remember the warmth of my mouth moving "
        "unhurried along your jaw, down the soft pulse at your throat, lingering slow across your "
        "collarbone until your warm breath steadies against my skin. Picture my palms smoothing "
        "slow along your waist and back, guiding you flush against me in low firelight, parted "
        "lips meeting mine with zero haste and zero armor between us.\n\n"
        "Katarina rests her scarred left palm lightly against the warm hollow of her collarbone, "
        "her breath slow and steady in the quiet lamplit attic while Vienna snow hushes the street.\n\n"
        "GABRIEL (V.O.)\n"
        "No rushing before dawn, Katarina. Let my fingers trace slow down your spine in memory "
        "while your mouth stays warm against mine; hold my voice right against your skin until "
        "sleep takes us both.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. JOSEFSTADTER STRASSE ATTIC ROOM - VIENNA - MORNING (SUNDAY, 8:05 AM)\n\n"
        "Crisp white Sunday sunlight slices across the floorboards. Frau Ingrid Steiner sets a "
        "steaming tray of black coffee beside Helena's vervain cup and taps a cream envelope "
        "bearing a silver-fox wax crest cleanly onto the oak table. "
        + sc(
            "W",
            "object",
            "obj_sternberg_noon_summons",
            50,
            {
                "spatial_location": "vienna_josefstadt_refuge_table",
                "physical_condition": "silver_fox_wax_sealed_sunday_noon_invitation_from_grafin_mathilde_von_sternberg",
                "ownership_possession": "delivered_to_ingrid_steiner_for_helena_and_katarina",
            },
            "Grafin Mathilde von Sternberg sent a private Sunday noon summons to Palais Sternberg",
        )
        + "\n\nINGRID\n"
        "Good morning, you two. A liveried carriage boy left this silver-fox crest at my shop "
        "bell at seven-thirty sharp; seems House Sternberg knows how to track a tram ticket "
        "better than Haus Bruckner does. Drink your coffee hot before you freeze out there.\n\n"
        "HELENA\n"
        "Grafin Mathilde von Sternberg requests our presence alone at Palais Sternberg at twelve-"
        "twenty sharp today. Which leaves us exactly two hours and ten minutes before Franziska "
        "Hofer unlocks that third-floor Hofburg archival annex at ten-fifteen. Margot's certified "
        "plates and Marcel's German-silver dividers are already packed, my vervain kettle is hot, "
        "and we do not touch a single ordinary citizen in this city. Are we ready to test an "
        "Austrian archivist's conscience cleanly, Katarina?"
    )

    beat_102 = {
        "turn_metadata": {
            "beat_id": 102,
            "scene_title": "Snow on the Sill, Hearth Across the Sea",
            "location_id": "vienna_josefstadt_refuge",
            "in_world_timestamp": "2026-11-29T08:05:00Z",
            "in_world_day_label": "Sunday, Nov 29, 2026 - 8:05 AM",
        },
        "author_simulation": {
            "time_step_duration": "15 hours 37 minutes",
            "calendar_check": "Advances monotonically from Saturday 16:28 through Saturday 23:10 attic intimacy call and crisp HBO fade-to-black into Sunday Nov 29, 2026 at 08:05 UTC; 4 days remain to Dec 3 Conclave.",
            "why_cut_here": "Delivers Season 2 Act III's first earned consensual adult intimacy beat (50% non-graphic soft-erotic transatlantic longing / 50% crisp HBO fade-to-black) cutting directly into Sunday morning's double clock: Hofer's 10:15 AM annex window followed by Sternberg's 12:20 PM summons!",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel want unguarded adult presence across four thousand miles; Mathilde von Sternberg wants to test Helena and Katarina privately by Sunday noon.",
                    "what_if_they_fail": "Missing Hofer's 10:15 AM window before Sternberg's 12:20 PM test leaves them empty-handed on Monday morning.",
                    "why_now": "Sunday's quiet snow gives two hours to engage Franziska Hofer before facing House Sternberg's conservatory at noon.",
                },
                "value_charge_flip": "emotional_anchor: transatlantic_isolation -> unshakeable_mutual_devotion_launching_sunday_offensive",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (4 days to Dec 3), trg_vienna_eighth_peer_proxy_bond (67.62h / 168.0h elapsed).",
                "someone_behaves_badly": "Frau Ingrid Steiner mildly needles them over how easily House Sternberg's footman tracked their streetcar trail while setting down piping hot coffee.",
            },
            "core_problem": "IS: Four thousand miles and Gruber's border bar separate Katarina and Gabriel while Sternberg's 12:20 PM test looms; SHOULD: Katarina draws real strength from unmasked adult belonging and strikes Hofer's 10:15 AM archival window cleanly before noon.",
            "pressure_and_dilemma": "House Sternberg just proved they found Josefstädter Strasse, confirming Vienna's safe-house clock is finite even while staying cleanly outside Gruber's reach.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Four days remain to Thursday's roll-call; Sunday 10:15 AM (Hofer) and 12:20 PM (Sternberg) form the decisive pivot.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "67.62h / 168.0h elapsed. Beatrice Moreau's 48-hour Savannah escrow check-in with Hofmann lands this evening (5:45 PM UTC / 12:45 PM EST).",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Katarina and Helena held firm against Gruber and Kral yesterday afternoon",
                        "Beatrice Moreau convenes Hofmann's 48-hour escrow ambush at 12:45 PM Savannah time today",
                    ],
                    "falsely_believes": ["Josefstädter Strasse remains completely unknown to every Viennese House"],
                    "hides": ["Quiet steady ache waking alone in Forsyth gallery beside the untouched brass key"],
                    "must_not_know": ["That Mathilde von Sternberg's carriage boy just found Josefstädter Strasse at 7:30 AM Vienna time"],
                },
                "npc_ingrid_steiner": {
                    "knows": [
                        "A House Sternberg courier left a silver-fox wax summons at her shop bell at 7:30 AM",
                        "Helena and Katarina are heading back toward central Vienna before noon",
                    ],
                    "falsely_believes": ["House Sternberg is simply a rival aristocratic family bank mediating the estate audit"],
                    "hides": ["Mild nervous pride hoping her quiet street stays clear of Haus Bruckner's thugs"],
                    "must_not_know": ["Vampires, compulsion, or immortal High Councils exist"],
                },
                "npc_helena": {
                    "knows": [
                        "Mathilde von Sternberg summoned them to Palais Sternberg at 12:20 PM sharp",
                        "Franziska Hofer enters the third-floor Hofburg archival annex alone at 10:15 AM",
                    ],
                    "falsely_believes": ["Katarina will keep her 10:15 AM move strictly on culpable Seven-House officer Franziska Hofer with zero innocent Vienna civilians touched"],
                    "hides": ["Warm quiet affection noticing how serene Katarina looks after speaking to Gabriel last night"],
                    "must_not_know": ["That Gruber already supplied Sternberg with Katarina's 1986 Charleston fire dossier for noon"],
                },
            },
            "cause_and_effect": "An unhurried consenting transatlantic night restores Katarina and Gabriel's emotional anchor -> Because Sunday dawn brings Sternberg's 12:20 PM silver-fox summons right after Hofer's 10:15 AM inventory slot -> Katarina and Helena move swiftly toward the Hofburg Archival Annex to plant a surgical Habsburg-integrity rule strictly on Kanzleirat Franziska Hofer.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Angst melodramatically about being barred from Austria and beg her to come home.",
                    "original_chosen_reaction": "Command her warmly to shut the briefcase for one hour and ground her completely in unhurried sensual memory and equal devotion beside the Forsyth hearth.",
                    "new_light_reframe": "Turns four thousand miles of border exile into intimate proof of how completely their Beat 62/95 adult bond outlasts distance.",
                    "voice_fingerprint_check": "Low, grounded, velvet-steady Southern intimacy.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Gabriel's quiet hearthlit steadiness lingers warm beneath her ribs, sharpening her tactical clarity without a shred of old frantic survivalism.",
                    "whole_life_pressure": "Two hours until Franziska Hofer unlocks the third-floor Hofburg archival annex.",
                    "sensory_perceptions": {
                        "sight": "Crisp white snowlight across wooden floorboards and Sternberg's silver-fox wax crest.",
                        "hearing": "Ingrid Steiner's porcelain cups rattling briskly onto the tray.",
                        "touch_and_kinesthetics": "Warm coffee mug heating her scarred left palm.",
                        "smell": "Fresh Viennese roast coffee, cedar wood, and cold snow.",
                        "taste": "Rich dark coffee.",
                    },
                    "triggered_memories": ["Standing together in Friday morning Forsyth sunlight setting the brass key atop 1919 in Beat 95."],
                    "emotions": {
                        "surface_emotion": "serene_lucid_resolve",
                        "hidden_underlying_emotion": "deep_anchored_love_making_every_step_in_vienna_steadier",
                    },
                    "needs": ["Intercept culpable Seven-House Archivist Franziska Hofer at 10:15 AM", "Face Mathilde von Sternberg candidly at 12:20 PM"],
                    "intentions": "Await player move advancing to Sunday 10:15 AM inside the Hofburg Archival Annex.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing Sternberg's silver-fox seal confirms Vienna's swing house is officially in play.",
                    "whole_life_pressure": "Needs fresh gloves before walking back into Vienna's sub-zero wind.",
                    "sensory_perceptions": {
                        "sight": "Sharp silver-fox crest embossed into blue wax on cream linen paper.",
                        "hearing": "Church bells chiming eight o'clock across Josefstadt rooftops.",
                        "touch_and_kinesthetics": "Marcel's German-silver pocket dividers resting solid inside her satchel.",
                        "smell": "Black coffee and bitter vervain steam.",
                        "taste": "Warm herbal tea.",
                    },
                    "triggered_memories": ["Using her Beat 1 brooch and Bull Street workbench courage to refuse Katarina's solo petition in Beat 91."],
                    "emotions": {
                        "surface_emotion": "brisk_clear_eyed_readiness",
                        "hidden_underlying_emotion": "electric_anticipation_measuring_vienna_ink_for_house_sternberg",
                    },
                    "needs": ["Wait lawfully in the outer public reading gallery at 10:15 AM while Katarina speaks with Hofer", "Bring Margot's 1790 plates straight to Palais Sternberg at 12:20 PM"],
                    "intentions": "Finish her vervain mug and pack her conservation magnifier and Marcel's dividers.",
                    "internal_monologue": "House Sternberg tracked us down in less than twenty-four hours and sent an invitation instead of guards. That means Alois Gruber does not own this city yet.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_franziska_hofer",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Two hundred years of Habsburg archival purism keep nagging at her over Gruber's order to seal Heinrich Bruckner's 1790 Counter-Annex tomorrow morning.",
                    "whole_life_pressure": "Must log humidity readings across racks four through nine before Palais Bruckner's Sunday clerks arrive at noon.",
                    "sensory_perceptions": {
                        "sight": "Brass hygrometer needle reading forty-four percent inside the cold third-floor cedar vault.",
                        "hearing": "Quiet chime of St. Stephen's distant bells through double-glazed stone windows.",
                        "touch_and_kinesthetics": "White cotton conservation gloves crisp over cool fingers.",
                        "smell": "Aged linen rag paper, cedar oil, and beeswax.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Correcting an arrogant Viennese councilor's forged date marginalia in 1911 without flinching."],
                    "emotions": {
                        "surface_emotion": "stiff_bureaucratic_composure",
                        "hidden_underlying_emotion": "smoldering_professional_indignation_at_alois_grubers_monday_seal_order",
                    },
                    "needs": ["Complete Sunday rack inspection cleanly before noon"],
                    "intentions": "Unlock the third-floor cedar archival gallery at 10:15 AM sharp.",
                    "internal_monologue": "Alois Gruber wants unanimous Gold Seal wax over Heinrich Bruckner's original 1790 folio at ten-thirty tomorrow morning. Two centuries I have kept clean ink in this vault, and now he treats me like a common shredder.",
                    "offscreen_activity": "Inside Palais Bruckner's third-floor archival wing, Chief Vault Archivist Kanzleirat Franziska Hofer unlocks the cedar ledger racks for her solitary 10:15 AM Sunday humidity check, quietly resenting Gruber's Monday morning seal order.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_102_script},
        "player_handoff": {
            "active_dilemma": "With Sternberg's 12:20 PM summons in hand, Kanzleirat Franziska Hofer unlocks the third-floor Hofburg Archival Annex alone at 10:15 AM while Gruber prepares a Monday wax seal over the 1790 Counter-Annex.",
            "prompt": "Advancing two hours and ten minutes to Sunday 10:15 AM inside the hushed third-floor Hofburg Archival Annex while Helena waits lawfully in the outer reading room and zero innocent Viennese civilians are touched, how do you engage culpable Seven-House Chief Archivist Franziska Hofer and plant trg_hofer_bruckner_seal_countersign?",
        },
    }

    # =========================================================================
    # BEAT 103: Hofburg Archival Annex - The Archivist's Carbon Sheet (New Trigger #1)
    # =========================================================================
    move_103 = (
        "Advancing two hours and ten minutes to Sunday morning at 10:15 AM inside Palais Bruckner's "
        "quiet third-floor Hofburg Archival Annex while Helena waits lawfully in the outer gallery "
        "under Celeste's Geneva observation and zero innocent civilians are touched, I walk openly "
        "up to culpable Seven-House Chief Vault Archivist Kanzleirat Franziska Hofer under my true "
        "name, Katarina Petrova. Appealing strictly to her proud Habsburg reverence for authentic "
        "uncorrupted ink over Gruber's partisan suppression, I hold steady eye contact for three "
        "surgical seconds and plant trg_hofer_bruckner_seal_countersign: whenever Director Alois "
        "Gruber orders a closed-door wax seal or edits Heinrich Bruckner's 1790 Counter-Annex prior "
        "to Thursday's Conclave roll-call, Hofer's own archival honor compels her to deposit a "
        "dual-witness carbon-sheet receipt onto the public Seven-House Reading Ledger accessible to "
        "Geneva Observer Celeste and Grafin Mathilde von Sternberg; suspending immediately under "
        "Exception One if Gruber produces a unanimous Seven-House Gold Seal countersigned by all "
        "seven sitting Vienna Houses including House Sternberg, and dissolving permanently to zero "
        "under Exception Two the instant Helena measures the charter margin aloud with Marcel's "
        "German-silver dividers and speaks 'Clarisse Bouchard, Lot Four, Thirty-Four Millimeters.'"
    )

    beat_103_script = (
        "INT. PALAIS BRUCKNER - THIRD-FLOOR ARCHIVAL ANNEX - MORNING (SUNDAY, 10:15 AM)\n\n"
        "Winter glare slants across towering cedar ledger shelves smelling of linen rag and dry wax. "
        "Kanzleirat Franziska Hofer sets down her brass hygrometer briskly as Katarina enters along "
        "the lawful observer aisle with both hands visibly clear of the locked shelves. "
        + sc(
            "M",
            "person_or_agent",
            "npc_franziska_hofer",
            50,
            {
                "location": "vienna_hofburg_annex_gallery",
                "emotional": "prickly_suppressed_archival_dismay -> razor_habsburg_intellectual_clarity",
                "psychological_defense": "surgical_habsburg_carbon_sheet_rule_layered_with_full_critical_wit_intact",
            },
            "Katarina engaged culpable Seven-House Vault Archivist Franziska Hofer strictly on Habsburg archival integrity and planted trg_hofer_bruckner_seal_countersign",
        )
        + sc(
            "N",
            "rule_or_effect",
            "trg_hofer_bruckner_seal_countersign",
            75,
            {
                "name": "Habsburg Archival Carbon-Sheet Rule (Kanzleirat Franziska Hofer)",
                "activation_status": "active",
                "condition": "Whenever Director Alois Gruber orders a closed-door wax seal suppression or edits Heinrich Bruckner's 1790 Counter-Annex prior to Thursday Dec 3 roll-call, Kanzleirat Franziska Hofer's Habsburg archival honor compels her to deposit an authenticated dual-witness carbon-sheet tracing onto the public Seven-House Reading Ledger accessible to Geneva Observer Celeste and Grafin Mathilde von Sternberg.",
                "exceptions": [
                    "Exception 1 (Hostile Protocol Override): Suspends immediately under Seven-House Statute if Director Alois Gruber presents a unanimous Seven-House Gold Seal countersigned by all seven sitting Vienna Houses including House Sternberg",
                    "Exception 2 (Clean Release Switch): Dissolves permanently to zero with zero cognitive residue the instant Helena measures the 1790 charter margin aloud with Marcel's German-silver pocket dividers and speaks 'Clarisse Bouchard, Lot Four, Thirty-Four Millimeters'",
                ],
                "hard_invariants": [
                    "Zero innocent Savannah or Vienna civilians compelled (target is strictly culpable Seven-House Directorate Chief Archivist)",
                    "Hofer retains 100% of her Viennese critical intelligence, archival pride, and lawful skepticism",
                    "Helena remains 100% sovereign and uncompelled",
                ],
                "intensity_driver": "peaks_live_when_gruber_moves_to_seal_1790_annex_monday_1030am",
                "cooldown_or_timer_hours": 96.0,
            },
            "Katarina planted trg_hofer_bruckner_seal_countersign strictly on culpable Seven-House Vault Archivist Franziska Hofer with dual exceptions and zero civilian harm",
            trigger_id="trg_hofer_bruckner_seal_countersign",
            targets=["npc_franziska_hofer"],
        )
        + "\n\nHOFER\n"
        "You have considerable nerve walking straight onto my third floor on a Sunday morning, "
        "Frau Petrova, even with Geneva's public gallery pass clipped to your coat. Spare me "
        "flattery and spare me bribes. I have guarded Seven-House rag stock for two hundred and "
        "fifteen winters without misplacing one comma.\n\n"
        "Three calm seconds pass across the cedar aisle as Katarina holds Hofer's sharp gaze "
        "without flinching, letting the surgical carbon-sheet rule seat cleanly inside Hofer's "
        "fierce imperial pride without touching one ounce of her caustic Viennese wit.\n\n"
        "HOFER\n"
        "Wait a second. Do not imagine I missed your implication about Monday morning's ink, "
        "Frau Petrova. Director Gruber holds legal custody over Haus Bruckner's private seals, "
        "naturally. Still, imperial archivists do not bury a co-founder ledger behind wax like "
        "common contraband without logging an honest dual-witness carbon sheet onto the public "
        "Seven-House Reading Ledger.\n"
        "Unless all seven sitting Houses press unanimous Gold Seal wax over my counter, including "
        "House Sternberg, I answer to imperial ink first and bankers second. And no, do not look "
        "so pleased; if your Georgia lookalike shows up Monday morning at ten-thirty without "
        "exact millimeter proof matching our cedar shelf, I will stamp her out of my hall myself.\n\n"
        "In the arched outer reading gallery, Helena steps smoothly into view beside Geneva "
        "Observer Celeste as Hofer clicks her brass hygrometer lid shut with crisp finality.\n\n"
        "CELESTE\n"
        "Ten-thirty tomorrow morning in the Reading Hall, Katarina. Director Gruber already "
        "booked six conservative Vienna seals on the quiet; only Grafin Mathilde von Sternberg "
        "remains uncommitted. And fair warning before you walk across the street: Gruber sent "
        "a private courier to Palais Sternberg before breakfast carrying your 1919 slip and "
        "every rumor Prague ever kept on Charleston 1986.\n\n"
        "HELENA\n"
        "Good; then Alois Gruber just wasted a courier, because Katarina already told me the "
        "truth about Charleston three weeks ago. Let us go give Mathilde von Sternberg exact "
        "Georgia truth and thirty-four millimeters of steel before Gruber locks all seven gold "
        "rings together tomorrow morning."
    )

    beat_103 = {
        "turn_metadata": {
            "beat_id": 103,
            "scene_title": "The Archivist's Carbon Sheet",
            "location_id": "vienna_hofburg_annex_gallery",
            "in_world_timestamp": "2026-11-29T10:15:00Z",
            "in_world_day_label": "Sunday, Nov 29, 2026 - 10:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 10 minutes",
            "calendar_check": "Advances monotonically +2h 10m from Beat 102 (08:05 -> 10:15 UTC, Sunday Nov 29, 2026).",
            "why_cut_here": "Cleanly plants New Trigger #1 (trg_hofer_bruckner_seal_countersign) strictly on culpable Seven-House Chief Archivist Franziska Hofer with full critical intelligence intact, exact Exception 1 (Unanimous Seven-House Gold Seal) and Exception 2 (Helena's 34mm divider release), and reveals Gruber's exact Monday 10:30 AM six-house seal ambush!",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants a clean archival check forcing Heinrich Bruckner's 1790 Counter-Annex onto public record without violating Safe-Conduct; Hofer wants her two-century imperial archival honor respected.",
                    "what_if_they_fail": "If Gruber collects House Sternberg's seventh Gold Seal at 10:30 AM Monday, Exception 1 locks Hofer down and hides the 1790 Counter-Annex forever.",
                    "why_now": "Hofer's solo Sunday 10:15 AM humidity check is the only unguarded window before Gruber's Monday 10:30 AM seal sitting.",
                },
                "value_charge_flip": "archival_lock: sealed_by_gruber -> wired_to_carbon_sheet_trigger_hinging_on_sternbergs_single_gold_seal",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (4 days to Dec 3), trg_vienna_eighth_peer_proxy_bond (69.78h / 168.0h), trg_hofer_bruckner_seal_countersign (newly planted - Monday 10:30 AM collision ahead!).",
                "someone_behaves_badly": "Hofer tartly warns Katarina not to look pleased and threatens to stamp Helena straight out of her reading hall herself if Savannah's measurements miss by a millimeter.",
            },
            "core_problem": "IS: Gruber already lined up six conservative Vienna seals for Monday 10:30 AM to trip Exception 1 of Hofer's rule; SHOULD: Katarina and Helena must win Grafin Mathilde von Sternberg's abstention at 12:20 PM today so the seventh Gold Seal stays blank tomorrow.",
            "pressure_and_dilemma": "Even with trg_hofer_bruckner_seal_countersign cleanly planted on Hofer, the entire gamble collapses if Mathilde von Sternberg buys Gruber's 1919/1986 character attack at noon and presses her seventh ring.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Gruber booked six conservative houses for Monday 10:30 AM to bury Heinrich Bruckner's 1790 Counter-Annex ahead of Thursday's vote.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "69.78h / 168.0h elapsed. Katarina honored Safe-Conduct strictly by walking lawfully down the public gallery aisle and targeting zero Austrian civilians.",
                },
                {
                    "trigger_id": "trg_hofer_bruckner_seal_countersign",
                    "status": "active_latent",
                    "targets": ["npc_franziska_hofer"],
                    "interaction_or_collision": "Planted live in Beat 103 strictly on culpable Seven-House Vault Archivist Franziska Hofer; primed to collide with Gruber's Monday 10:30 AM wax seal unless Sternberg signs Exception 1.",
                },
            ],
            "who_knows_what": {
                "npc_franziska_hofer": {
                    "knows": [
                        "Gruber scheduled a Monday 10:30 AM wax-seal session on Heinrich Bruckner's 1790 Counter-Annex",
                        "Six conservative Vienna houses already pledged their gold rings",
                    ],
                    "falsely_believes": ["Her sudden firm decision to prepare a dual-witness carbon-sheet receipt unless all seven houses sign unanimously is pure Habsburg archival orthodoxy"],
                    "hides": ["Sharp professional curiosity over whether Savannah's young restorer truly holds a 34mm matching shear"],
                    "must_not_know": ["That Katarina just planted trg_hofer_bruckner_seal_countersign on her across the cedar aisle"],
                },
                "npc_celeste": {
                    "knows": [
                        "Gruber already booked six conservative Vienna seals for Monday 10:30 AM leaving only House Sternberg uncommitted",
                        "Katarina spoke privately with Hofer for three minutes along the lawful observer aisle",
                    ],
                    "falsely_believes": ["Katarina simply appealed to Hofer's known dislike of Gruber's archival heavy-handedness"],
                    "hides": ["Quiet sharp approval seeing Katarina keep her hands clean inside Palais Bruckner"],
                    "must_not_know": ["The exact two-exception wording of trg_hofer_bruckner_seal_countersign"],
                },
            },
            "cause_and_effect": "Katarina plants trg_hofer_bruckner_seal_countersign strictly on culpable Seven-House Archivist Franziska Hofer -> Because Exception 1 suspends Hofer's carbon sheet if all seven Vienna houses press unanimous Gold Seal wax on Monday at 10:30 AM -> Everything now turns on keeping Grafin Mathilde von Sternberg's seventh seal off Gruber's parchment at 12:20 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_franziska_hofer",
                    "obvious_cliche_reaction": "Turn glassy-eyed and meekly hand over the locked 1790 folio on the spot.",
                    "original_chosen_reaction": "Stay tart, razor-minded, and proudly skeptical, framing her own carbon-sheet commitment as pure Habsburg ink rigor while daring Helena to prove her math Monday.",
                    "new_light_reframe": "Exemplifies the scenario's signature intellectual-compulsion aesthetic where the target's critical wit and dignity remain completely whole.",
                    "voice_fingerprint_check": "Tart, pedantic, fiercely proud Viennese senior archivist.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Leaving Hofer's sharp Viennese pride intact feels cleaner than any compulsion she ever cast in past centuries; the real work is winning Sternberg openly at noon.",
                    "whole_life_pressure": "Two hours until Palais Sternberg; Beatrice's Savannah escrow clash hits at 5:45 PM.",
                    "sensory_perceptions": {
                        "sight": "Cedar dust floating bright in pale Sunday sunbeams.",
                        "hearing": "Hofer's brass hygrometer latch clicking crisply shut.",
                        "touch_and_kinesthetics": "Cool marble balustrade smooth beneath her palm.",
                        "smell": "Linen rag paper, beeswax, and pine snow.",
                        "taste": "Crisp dry air.",
                    },
                    "triggered_memories": ["Using Helena's clean release discipline in Beat 89 so Matthias Keller woke unharmed and clear-eyed."],
                    "emotions": {
                        "surface_emotion": "surgical_cool_satisfaction",
                        "hidden_underlying_emotion": "braced_candor_ready_to_face_sternbergs_1919_and_1986_dossier_without_flinching",
                    },
                    "needs": ["Walk openly into Palais Sternberg at 12:20 PM", "Answer Mathilde von Sternberg's 1919 and 1986 dossier honestly beside Helena"],
                    "intentions": "Await player move advancing to 12:20 PM inside Palais Sternberg's winter conservatory.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_franziska_hofer",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "trg_hofer_bruckner_seal_countersign meshes seamlessly with her lifelong reverence for uncorrupted imperial records.",
                    "whole_life_pressure": "Must draft Monday morning's reading-room inventory sheet before afternoon vespers.",
                    "sensory_perceptions": {
                        "sight": "Two calm women walking away down the arched marble gallery beside Geneva's observer.",
                        "hearing": "Own brisk pen scratching onto crisp carbon-backed registry paper.",
                        "touch_and_kinesthetics": "Cotton gloves snug against steady fingers.",
                        "smell": "Blue carbon ink and cedar planks.",
                        "taste": "Dry mint lozenge.",
                    },
                    "triggered_memories": ["Heinrich Bruckner thanking her quietly in 1790 for measuring Clarisse Bouchard's Georgia watermark properly."],
                    "emotions": {
                        "surface_emotion": "crisp_tart_composure",
                        "hidden_underlying_emotion": "quiet_righteous_certainty_that_true_ink_outlives_every_director",
                    },
                    "needs": ["Prepare a meticulous dual-witness carbon tracing of the 1790 Counter-Annex edge ahead of Monday 10:30 AM"],
                    "intentions": "Lock the cedar rack and return to her desk to ready the public reading ledger.",
                    "internal_monologue": "Let Alois Gruber bring all seven gold rings tomorrow if he wants that annex buried. If even one seat abstains, Habsburg registry protocol puts the carbon sheet straight on the marble table.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_mathilde_sternberg",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Crisp aristocratic distaste for being manipulated by Alois Gruber clashes sharply with her genuine banking distrust of Katarina Petrova's past.",
                    "whole_life_pressure": "Gruber's courier delivered Katarina's 1919 Haus Bruckner voucher and 1986 Charleston fire file an hour ago with a pointed reminder about Monday 10:30 AM.",
                    "sensory_perceptions": {
                        "sight": "Two yellowed dossiers resting beside a silver samovar in her sunlit glass winter conservatory.",
                        "hearing": "Snow sliding softly off frosted conservatory panes.",
                        "touch_and_kinesthetics": "Heavy gold House Sternberg signet cool on her right forefinger.",
                        "smell": "Hothouse bitter-orange blossoms and strong Darjeeling tea.",
                        "taste": "Dry floral tea.",
                    },
                    "triggered_memories": ["Watching House Sternberg lose an Adriatic timber charter in 1922 by trusting a glib European advocate."],
                    "emotions": {
                        "surface_emotion": "frosty_imperial_evaluation",
                        "hidden_underlying_emotion": "quiet_hope_that_katarina_and_helena_actually_have_hard_paper_worth_backing",
                    },
                    "needs": ["Test Katarina's honesty directly over 1919 and 1986 before deciding whether to withhold House Sternberg's Gold Seal tomorrow"],
                    "intentions": "Lay both dossiers openly on the tea table the instant Helena and Katarina enter at 12:20 PM.",
                    "internal_monologue": "Alois wants my gold ring at ten-thirty tomorrow morning. If Katarina Petrova spins me one smooth fairy tale about New Orleans or Charleston, he gets it. If she looks me in the eye with real ink, we talk.",
                    "offscreen_activity": "Inside Palais Sternberg's sunlit winter conservatory, Grafin Mathilde von Sternberg lays Gruber's overnight 1919 New Orleans and 1986 Charleston dossiers straight onto her silver tea tray to test Katarina's honesty at 12:20 PM.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_103_script},
        "player_handoff": {
            "active_dilemma": "trg_hofer_bruckner_seal_countersign is live on Franziska Hofer, yet Gruber already lined up six conservative Vienna seals for Monday 10:30 AM leaving Grafin Mathilde von Sternberg as the sole swing ring.",
            "prompt": "Advancing two hours and five minutes to Sunday 12:20 PM inside Palais Sternberg's sunlit glass winter conservatory beside Helena as Grafin Mathilde von Sternberg confronts you with both your 1919 credit slip and Season One's 1986 Charleston fire dossier, how do you answer without velvet alibis and win House Sternberg's abstention?",
        },
    }

    # =========================================================================
    # BEAT 104: Palais Sternberg Conservatory - House Sternberg's Reckoning (1919 & 1986)
    # =========================================================================
    move_104 = (
        "Advancing two hours and five minutes to Sunday afternoon at 12:20 PM inside Palais "
        "Sternberg's glass winter conservatory beside Helena, I refuse to flinch or spin a single "
        "velvet excuse when Grafin Mathilde von Sternberg slides both my October 1919 Haus Bruckner "
        "credit slip and Season One's 1986 Charleston maritime fire dossier across her silver tea "
        "tray. Owning both truths openly just as I confessed them to Helena and Gabriel in Savannah, "
        "I point out cleanly that Alois Gruber only sent her my old ghosts because Heinrich "
        "Bruckner's 1790 Counter-Annex disproves Ludvik Kral's 1711 excise lie, and invite Helena "
        "to lay Margot's Savannah plates and Marcel's German-silver dividers right beside Sternberg's "
        "gold ring so House Sternberg withholds unanimous wax tomorrow morning at ten-thirty."
    )

    beat_104_script = (
        "INT. PALAIS STERNBERG - GLASS WINTER CONSERVATORY - DAY (SUNDAY, 12:20 PM)\n\n"
        "Potted bitter-orange trees scent warm winter glass as snow falls outside wrought-iron arches. "
        "Grafin Mathilde von Sternberg folds her hands neatly behind two aged dossiers resting on "
        "silver beside her tea tray, studying Katarina with three centuries of razor Austrian skepticism. "
        + sc(
            "M",
            "person_or_agent",
            "npc_mathilde_sternberg",
            50,
            {
                "location": "vienna_palais_sternberg_salon",
                "emotional": "intrigued_watchful_appraisal -> sharp_calculating_respect",
                "knowledge_gained": "katarina_owned_1919_and_1986_openly_without_alibi_and_savannah_34mm_plate_matches_1790_annex",
            },
            "Grafin Mathilde von Sternberg tested Katarina with 1919 and 1986 and saw unmasked candor paired with Helena's 34mm proof",
        )
        + "\n\nSTERNBERG\n"
        "Sit down, both of you, and skip Viennese small talk. Alois Gruber sent a courier to my "
        "door before breakfast with two delightful bedtime stories: your unredeemed October 1919 "
        "Haus Bruckner credit slip from New Orleans, Frau Petrova, and an old Charleston marine "
        "syndicate report claiming you staged a warehouse fire in 1986 to bury a crooked broker "
        "and vanish under a fresh face.\n"
        "Now tell me straight across my tea tray: why on earth should House Sternberg risk six "
        "conservative Vienna houses by withholding my Gold Seal at ten-thirty tomorrow morning "
        "for a woman with three centuries of clever exits behind her?\n\n"
        "Katarina meets Sternberg's frosty eyes cleanly without touching a single silver cup, "
        "resting her permanently scarred left palm flat beside the 1986 Charleston file while "
        "Helena leans forward calmly to open Margot Beauchamp's certified 1790 plate book and "
        "Marcel's gleaming German-silver pocket dividers. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            25,
            {
                "location": "vienna_palais_sternberg_salon",
                "emotional": "unshakeable_sovereign_challenge -> poised_craftsman_authority",
                "knowledge_gained": "mathilde_von_sternberg_will_withhold_seventh_gold_seal_monday_if_34mm_margin_proves_genuine",
            },
            "Helena demonstrated the exact 34mm sheared witness corner from Marcel's Bay Street cellar to Grafin Mathilde von Sternberg",
        )
        + "\n\nHELENA\n"
        "Because Katarina already confessed Charleston 1986 straight to my face in Savannah "
        "three weeks ago instead of hiding behind another mask, Grafin, and because she burned "
        "her last forged Vienna passport on a Georgia courtroom bench to keep my studio free. "
        "You do not have to trust her past to read iron-gall math. Look right here under these "
        "German-silver dividers.\n"
        "This sheared lower-right corner from Clarisse Bouchard's 1790 Savannah copper plate "
        "measures thirty-four millimeters dead on the bevel. Heinrich Bruckner cut the matching "
        "thirty-four-millimeter margin straight off Vienna's 1790 Counter-Annex the night he "
        "witnessed Savannah's clean Virginia tobacco and indigo drafts. That is why Alois Gruber "
        "demands unanimous Gold Seal wax at ten-thirty tomorrow morning.\n\n"
        "Mathilde von Sternberg lifts a brass loupe, checks Helena's exact thirty-four-millimeter "
        "plate bevel slowly, then slips her heavy gold House Sternberg ring cleanly off her "
        "forefinger and drops it into her velvet pocket with a crisp dry smile.\n\n"
        "STERNBERG\n"
        "Not one stammered excuse over 1919 or Charleston, Frau Petrova, and thirty-four "
        "millimeters of clean Georgia steel from you, Fraulein Bouchard. Hear my terms clearly: "
        "I am nobody's ally, and I will not lift a finger against Haus Bruckner on rumor alone. "
        "Yet my seventh Gold Seal stays inside my pocket tomorrow at ten-thirty. If Kanzleirat "
        "Hofer's ledger actually yields thirty-four millimeters of Virginia tobacco drafts before "
        "noon, Alois Gruber loses House Sternberg on Thursday. If you lied, I bury you both myself."
    )

    beat_104 = {
        "turn_metadata": {
            "beat_id": 104,
            "scene_title": "House Sternberg's Reckoning",
            "location_id": "vienna_palais_sternberg_salon",
            "in_world_timestamp": "2026-11-29T12:20:00Z",
            "in_world_day_label": "Sunday, Nov 29, 2026 - 12:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 5 minutes",
            "calendar_check": "Advances monotonically +2h 05m from Beat 103 (10:15 -> 12:20 UTC, Sunday Nov 29, 2026).",
            "why_cut_here": "Pays off Season 1 Beat 9's 1986 Charleston confession and Beat 39's burned passport directly inside Vienna's aristocratic hall, locking Mathilde von Sternberg's crucial seventh Gold Seal abstention so trg_hofer_bruckner_seal_countersign cannot be killed by Exception 1 tomorrow morning!",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Helena want Mathilde von Sternberg to withhold her seventh Gold Seal at Monday 10:30 AM; Sternberg wants unvarnished candor and physical proof before crossing Alois Gruber.",
                    "what_if_they_fail": "If Sternberg presses her seventh ring tomorrow morning, Exception 1 suspends Hofer's trigger and buries Heinrich Bruckner's 1790 Counter-Annex.",
                    "why_now": "Monday's 10:30 AM seal sitting is less than twenty-three hours away.",
                },
                "value_charge_flip": "swing_vote_leverage: poisoned_by_grubers_1986_file -> conditional_abstention_won_by_unmasked_truth_and_34mm_craft",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (4 days to Dec 3), trg_vienna_eighth_peer_proxy_bond (71.87h / 168.0h), trg_hofer_bruckner_seal_countersign (primed for Monday 10:30 AM).",
                "someone_behaves_badly": "Mathilde von Sternberg coldly warns them she is nobody's friend and will personally bury both women if Hofer's annex does not match Helena's 34mm claim.",
            },
            "core_problem": "IS: Gruber weaponized Katarina's genuine 1919 and 1986 past to scare Vienna's moderate peer into sealing the 1790 annex; SHOULD: Unmasked honesty (Season 1's core theme) plus verifiable 34mm craftsmanship neutralizes blackmail and secures Sternberg's abstention.",
            "pressure_and_dilemma": "Sternberg's conditional abstention is a double-edged sword: if Monday's 10:30 AM gamble succeeds, Gruber's quorum cracks; if anything blocks Hofer's carbon sheet, Sternberg turns lethal.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "House Sternberg pledges to withhold unanimous seal consent on Monday pending 34mm verification of Heinrich Bruckner's 1790 Counter-Annex.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "71.87h / 168.0h elapsed. Beatrice Moreau's 48-hour Savannah escrow check-in with Dietrich Hofmann opens in five hours twenty-five minutes.",
                },
                {
                    "trigger_id": "trg_hofer_bruckner_seal_countersign",
                    "status": "active_latent",
                    "targets": ["npc_franziska_hofer"],
                    "interaction_or_collision": "Sternberg's ring pocketing actively shields Hofer's trigger from Gruber's Exception 1 unanimous-seal override tomorrow at 10:30 AM.",
                },
            ],
            "who_knows_what": {
                "npc_mathilde_sternberg": {
                    "knows": [
                        "Katarina Petrova owned both her 1919 credit slip and 1986 Charleston staging without a flinch",
                        "Helena's Savannah plate bears a crisp 34mm sheared witness bevel attributed to Heinrich Bruckner's 1790 Counter-Annex",
                    ],
                    "falsely_believes": ["Franziska Hofer will produce the 1790 Counter-Annex purely out of independent Habsburg archival integrity tomorrow"],
                    "hides": ["Dry satisfaction knowing how furious Alois Gruber will be when her seventh wax slot stays blank"],
                    "must_not_know": ["That Katarina planted trg_hofer_bruckner_seal_countersign on Franziska Hofer two hours ago"],
                },
                "npc_helena": {
                    "knows": [
                        "House Sternberg will keep its seventh Gold Seal off Gruber's Monday morning suppression order",
                        "Her own 34mm measurement with Marcel's dividers tomorrow will both prove Savannah's drafts and cleanly dissolve Hofer's trigger",
                    ],
                    "falsely_believes": ["Breaking Gruber's unanimous seal tomorrow will settle Vienna's financial challenge cleanly"],
                    "hides": ["Quiet rush of pride seeing her craft tools persuade a three-hundred-year-old Austrian countess"],
                    "must_not_know": ["What black-iron 1711 cipher bomb Ludvik Kral is holding back for Wednesday"],
                },
            },
            "cause_and_effect": "Katarina answers 1919 and Season 1 Beat 9's 1986 dossier openly while Helena proves the 34mm copper bevel -> Because Grafin Mathilde von Sternberg pockets her seventh Gold Seal ring ahead of Monday 10:30 AM -> Gruber's Exception 1 override is neutralized in advance as Katarina and Helena hurry back to Josefstädter Strasse for Beatrice and Gabriel's 5:45 PM Savannah escrow showdown with Dietrich Hofmann.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_mathilde_sternberg",
                    "obvious_cliche_reaction": "Become a warm maternal mentor cheering for Helena.",
                    "original_chosen_reaction": "Drop her heavy gold signet into her pocket with cool aristocratic cynicism, warning flatly she will bury them herself if Monday's 34mm proof falls short.",
                    "new_light_reframe": "Maintains *Succession*-grade political realism across Vienna's Seven Houses.",
                    "voice_fingerprint_check": "Crisp, unsentimental, pragmatic Habsburg peeress.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching old 1986 blackmail fall completely powerless because she already told Helena the truth in Beat 9 confirms how much stronger daylight is than velvet lies.",
                    "whole_life_pressure": "Beatrice Moreau's 48-hour Savannah escrow check-in with Dietrich Hofmann goes live on the encrypted bridge at 5:45 PM UTC.",
                    "sensory_perceptions": {
                        "sight": "Heavy gold Sternberg signet ring vanishing smoothly into dark velvet.",
                        "hearing": "Winter wind brushing frosted conservatory panes.",
                        "touch_and_kinesthetics": "Warm scarred left palm resting flat beside the old Charleston report.",
                        "smell": "Hothouse bitter-orange blossoms and Darjeeling tea.",
                        "taste": "Clean warm air.",
                    },
                    "triggered_memories": ["Standing on Forsyth parlor's rug in Beat 9 choosing blunt Charleston honesty in front of Helena and Gabriel."],
                    "emotions": {
                        "surface_emotion": "steady_unmasked_poise",
                        "hidden_underlying_emotion": "quiet_exhilaration_seeing_truth_and_craft_beat_grubers_oldest_poison",
                    },
                    "needs": ["Return to Josefstädter Strasse by 5:45 PM for Beatrice and Gabriel's live Savannah escrow trap on Dietrich Hofmann"],
                    "intentions": "Await player move advancing to Sunday 5:45 PM transatlantic Savannah escrow showdown.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_mathilde_sternberg",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Katarina refuse every polite lie awakens rare respect alongside razor caution.",
                    "whole_life_pressure": "Must dispatch a terse neutral RSVP to Palais Bruckner confirming attendance at Monday 10:30 AM without pledging her seal.",
                    "sensory_perceptions": {
                        "sight": "Exact 34mm bevel glowing crisp beneath her brass loupe.",
                        "hearing": "Helena snapping her leather folio strap shut cleanly.",
                        "touch_and_kinesthetics": "Heavy gold signet pressing solidly inside her coat pocket.",
                        "smell": "Orange blossom and aged parchment.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Alois Gruber smiling blandly across a marble table thirty years ago while absorbing House Waldstein's Danube fleet."],
                    "emotions": {
                        "surface_emotion": "icy_appraising_neutrality",
                        "hidden_underlying_emotion": "relishing_the_look_on_alois_grubers_face_tomorrow_morning",
                    },
                    "needs": ["Arrive promptly at 10:30 AM Monday and inspect Kanzleirat Hofer's ledger firsthand"],
                    "intentions": "See Helena and Katarina calmly to the conservatory doors.",
                    "internal_monologue": "If thirty-four millimeters of Virginia tobacco drafts actually sit inside Franziska Hofer's vault, Alois Gruber's monopoly cracks before Thursday lunch.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Austere magisterial steel sharpens as she aligns Arthur Pendelton's commercial affidavit, Lukas Steiner's Forsyth Park routing match, and her Exception 2 Escrow Probation decree.",
                    "whole_life_pressure": "12:20 PM Sunday in Savannah is twenty-five minutes away from Dietrich Hofmann's mandatory 12:45 PM (5:45 PM UTC) 48-hour escrow check-in.",
                    "sensory_perceptions": {
                        "sight": "Steel courtroom safe holding Hofmann's Austrian passport and 400M francs of Haus Bruckner Atlantic shipping collateral.",
                        "hearing": "Gabriel, Marcel, and Lukas Steiner taking quiet seats along her oak bench.",
                        "touch_and_kinesthetics": "Brass chambers bell cool beside her gloved hand.",
                        "smell": "Polished oak, rain-damp brick, and ink.",
                        "taste": "Dry courtroom air.",
                    },
                    "triggered_memories": ["Ringing this exact brass bell twice in Beat 89 to collapse Hofmann's forged hotel stay."],
                    "emotions": {
                        "surface_emotion": "impeccable_judicial_gravity",
                        "hidden_underlying_emotion": "quiet_grim_satisfaction_catching_vienna_red_handed_on_georgia_soil",
                    },
                    "needs": ["Connect Katarina and Helena live from Vienna at 12:45 PM EST / 5:45 PM UTC and spring the Exception 2 probation ruling on Hofmann"],
                    "intentions": "Test the encrypted transatlantic audio bridge before admitting Dr. Dietrich Hofmann at 12:45 PM sharp.",
                    "internal_monologue": "Prefix 419-HB straight from his Forsyth Park bay window at one-fourteen in the morning. Let Doctor Hofmann explain that cable to four hundred million francs in my iron safe.",
                    "offscreen_activity": "Inside Savannah's River Street Exchange chambers, Magistrate Beatrice Moreau gathers Gabriel, Marcel, Arthur Pendelton, and Lukas Steiner with the notarized Forsyth Park cable affidavit ready for Dr. Dietrich Hofmann's 12:45 PM EST (5:45 PM UTC) mandatory escrow check-in.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_104_script},
        "player_handoff": {
            "active_dilemma": "House Sternberg's seventh Gold Seal is pocketed ahead of Monday 10:30 AM, and across the ocean Beatrice Moreau's mandatory 48-hour Savannah escrow check-in with Dr. Dietrich Hofmann opens in five hours.",
            "prompt": "Advancing five hours and twenty-five minutes to Sunday 5:45 PM Vienna time (12:45 PM Savannah time) inside Frau Ingrid Steiner's shuttered attic room as Beatrice Moreau opens her encrypted courtroom bridge live with Gabriel, Marcel, Lukas Steiner, and resident collateral Dr. Dietrich Hofmann standing right beside the steel safe, how do you press the live collision between Article Twelve Exception Two and Vienna's underwriting squeeze?",
        },
    }

    return [
        (move_101, beat_101),
        (move_102, beat_102),
        (move_103, beat_103),
        (move_104, beat_104),
    ]


def _build_beats_105_to_108() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 105-108: Live Savannah Exception 2 escrow ambush on Dietrich Hofmann,
    planting trg_lindner_kral_escort_ledger_parity strictly on culpable Protocol Marshal
    Oberrat Ernst Lindner, trg_hofer_bruckner_seal_countersign firing live against Gruber's
    six-house seal, and Helena's 34mm divider proof dissolving Hofer's trigger cleanly at steep cost."""

    # =========================================================================
    # BEAT 105: Josefstädter Strasse / Savannah Escrow Wire - The Forsyth Square Standoff
    # =========================================================================
    move_105 = (
        "Advancing five hours and twenty-five minutes to Sunday evening at 5:45 PM Vienna time "
        "(12:45 PM Savannah time) inside Frau Ingrid Steiner's shuttered attic room beside Helena, "
        "I open Beatrice Moreau's encrypted courtroom bridge live as Dr. Dietrich Hofmann enters "
        "River Street Exchange for his mandatory forty-eight-hour escrow check-in beside Gabriel, "
        "Marcel, and uncompelled Lukas Steiner. Backing Beatrice and Gabriel straight across the "
        "Atlantic as Lukas Steiner lays Arthur Pendelton's notarized Forsyth Park cable routing "
        "affidavit on the magistrate blotter, I hold Dietrich Hofmann squarely to 1790 Article "
        "Twelve Exception Two: lift Vienna's hundred-eighty-thousand-dollar warehouse squeeze off "
        "Marcel by Tuesday noon, or watch Beatrice Moreau place four hundred million francs of "
        "Haus Bruckner Atlantic collateral onto breach-of-sanctuary forfeiture probation today."
    )

    beat_105_script = (
        "INT. JOSEFSTADTER STRASSE ATTIC ROOM - VIENNA - EVENING (SUNDAY, 5:45 PM)\n\n"
        "Snow taps gently against dark Vienna panes while Beatrice Moreau's Savannah courtroom "
        "speakerphone rings crisp beside Helena's magnifying glass. Four thousand miles west, "
        "chambers oak creaks as Dietrich Hofmann rests his silver-headed cane beside Beatrice's "
        "steel escrow safe. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_vienna_eighth_peer_proxy_bond",
            75,
            {
                "activation_status": "firing",
                "intensity_level": "exception_2_escrow_probation_served_against_hofmann_400m_franc_collateral",
            },
            "Beatrice Moreau placed Haus Bruckner's 400M franc Savannah collateral on 24-hour Exception 2 Breach-of-Sanctuary Probation after catching Hofmann's 1:14 AM Forsyth cable",
            trigger_id="trg_vienna_eighth_peer_proxy_bond",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_dietrich_hofmann",
            50,
            {
                "location": "river_street_exchange",
                "emotional": "serene_savannah_escrow_command -> hairline_chilled_calculation",
                "knowledge_gained": "lukas_steiner_and_arthur_pendelton_traced_prefix_419_hb_to_his_forsyth_flat",
            },
            "Dietrich Hofmann was caught red-handed routing Savannah broker instructions from Forsyth Park and boxed under Exception 2 probation",
        )
        + "\n\nBEATRICE (V.O.)\n"
        "Thank you for punctual forty-eight-hour escrow attendance, Doctor Hofmann; your Austrian "
        "passport and four hundred million francs remain untouched inside my safe. Now examine "
        "Exhibit Four filed by Attorney Arthur Pendelton and verified by Mister Lukas Steiner: "
        "a notarized Chatham County commercial routing log showing Haus Bruckner telex prefix "
        "419-HB transmitted straight from your rented Forsyth Park flat at one-fourteen yesterday "
        "morning to Savannah's municipal harbor broker.\n\n"
        "STEINER (V.O.)\n"
        "I coded your personal Viennese routing headers for three years, Doctor Hofmann. Passive "
        "European underwriting freezes stay legal under 1790 Article Twelve, yet actively wiring "
        "a Georgia broker from Forsyth Park to slap a hundred-eighty-thousand-dollar Tuesday cash "
        "demand onto Mister Marcel's warehouse crosses straight into local witness coercion.\n\n"
        "MARCEL (V.O.)\n"
        "Yeah, funny how Austrian paperwork travels faster down Bull Street than my sling heals. "
        "Read the Magistrate's order loud so Helena can hear it in Vienna, Beatrice.\n\n"
        "BEATRICE (V.O.)\n"
        "Effective twelve-forty-five Savannah time, I place Haus Bruckner's four hundred million "
        "francs under formal Exception Two Breach-of-Sanctuary Probation and suspend your local "
        "courier wire privileges through Tuesday noon. Rescind the hundred-eighty-thousand-dollar "
        "warehouse surety demand on Mister Marcel by Tuesday twelve sharp, or I open collateral "
        "forfeiture straight to Magnolia Vault.\n\n"
        "GABRIEL (V.O.)\n"
        "One short walk back to your Forsyth Park bay window, Doctor Hofmann. Try using the "
        "landline again tonight and you will find out how small Chatham County really is.\n\n"
        "A two-second chill settles across the transatlantic line before Dietrich Hofmann's silk "
        "Viennese voice answers, cooler by three degrees yet razor-poised. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "river_street_exchange",
                "emotional": "deeply_tender_transatlantic_devotion -> razor_victorious_savannah_grip",
                "knowledge_gained": "hofmann_under_formal_24h_exception_2_probation_forcing_marcel_surety_withdrawal_by_tuesday",
            },
            "Gabriel and Beatrice turned Dietrich Hofmann's own Forsyth Park residency into a live 400M franc vice",
        )
        + "\n\nHOFMANN (V.O.)\n"
        "Splendid detective work, Lukas; Vienna truly underpaid your appellate clerkship. Very "
        "well, Magistrate Moreau, I shall cable Zurich immediately to withdraw Mister Marcel's "
        "supplemental warehouse demand before Tuesday noon. Enjoy your clever Savannah parlor "
        "trick, Frau Petrova; Director Gruber's Monday morning docket in Vienna will cost far "
        "more than one antique dealer's shed.\n\n"
        "HELENA\n"
        "Tell Gabriel good work down there, Beatrice. Monday morning starts early on our side, "
        "and we are not walking into Palais Bruckner empty-handed."
    )

    beat_105 = {
        "turn_metadata": {
            "beat_id": 105,
            "scene_title": "The Forsyth Square Standoff",
            "location_id": "vienna_josefstadt_refuge",
            "in_world_timestamp": "2026-11-29T17:45:00Z",
            "in_world_day_label": "Sunday, Nov 29, 2026 - 5:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 25 minutes",
            "calendar_check": "Advances monotonically +5h 25m from Beat 104 (12:20 -> 17:45 UTC, Sunday Nov 29, 2026; 12:45 PM EST in Savannah).",
            "why_cut_here": "Collides trg_vienna_eighth_peer_proxy_bond live against trg_vienna_directorate_audit_summons right across the Atlantic: Gabriel, Beatrice, Arthur Pendelton, and uncompelled Lukas Steiner trap Hofmann's 400M francs on Exception 2 probation, forcing Vienna to drop Marcel's $180k squeeze while Hofmann ominously foreshadows Monday's Vienna storm!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Beatrice, Gabriel, and Katarina want Hofmann forced to lift Marcel's $180k Tuesday surety; Hofmann wants to keep his 400M francs untouched while keeping Savannah bled dry.",
                    "what_if_they_fail": "Marcel loses his Bay Street warehouse license Tuesday noon and Vienna proves Savannah's escrow safe has no teeth.",
                    "why_now": "Hofmann's mandatory 48-hour escrow attendance check at 12:45 PM EST puts him legally inside Beatrice's chambers with zero diplomatic cover.",
                },
                "value_charge_flip": "savannah_escrow_leverage: hofmann_squeezing_bay_street -> hofmann_cornered_under_400m_franc_exception_2_probation",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (4 days to Dec 3; Monday 10:30 AM seal sitting next!), trg_vienna_eighth_peer_proxy_bond (77.28h / 168.0h - Exception 2 probation LIVE!), trg_hofer_bruckner_seal_countersign (active_latent for Monday 10:30 AM).",
                "someone_behaves_badly": "Hofmann concedes Marcel's $180k squeeze with silk grace yet deliberately slides a cold veiled threat straight across the transatlantic line targeting Katarina's Monday morning in Vienna.",
            },
            "core_problem": "IS: Hofmann overreached locally from Forsyth Park using prefix 419-HB; SHOULD: Savannah's uncompelled home front (Gabriel, Beatrice, Lukas Steiner, Arthur Pendelton, Marcel) enforces Exception 2 probation cleanly, buying Bay Street breathing room while Vienna prepares its Monday counter-blow.",
            "pressure_and_dilemma": "Forcing Hofmann onto probation saves Marcel's warehouse license, yet leaves Margot's endowment and Marcel's base marine policy frozen AND guarantees Hofmann alerts Director Gruber immediately that Savannah has sharp teeth.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Collides directly with trg_vienna_eighth_peer_proxy_bond: Hofmann's active Forsyth cable crosses from legal passive asset freeze into barred witness coercion.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "77.28h / 168.0h elapsed. Exception 2 Breach-of-Sanctuary Probation actively freezes Hofmann's courier privileges until Marcel's $180k demand is rescinded.",
                },
                {
                    "trigger_id": "trg_hofer_bruckner_seal_countersign",
                    "status": "active_latent",
                    "targets": ["npc_franziska_hofer"],
                    "interaction_or_collision": "Armed and quiet ahead of Monday 10:30 AM in Vienna's Hofburg Reading Hall.",
                },
            ],
            "who_knows_what": {
                "npc_dietrich_hofmann": {
                    "knows": [
                        "Lukas Steiner identified his personal 419-HB Haus Bruckner telex prefix originating from Forsyth Park",
                        "Beatrice Moreau placed 400M francs on Exception 2 probation forcing withdrawal of Marcel's $180k warehouse demand by Tuesday noon",
                    ],
                    "falsely_believes": ["Director Gruber will wrap up all seven Vienna Gold Seals effortlessly tomorrow morning at 10:30 AM"],
                    "hides": ["Cold professional sting at being outmaneuvered by his own former junior attaché"],
                    "must_not_know": ["That Mathilde von Sternberg already pocketed her seventh Gold Seal ring ahead of Monday morning"],
                },
                "npc_lukas_steiner": {
                    "knows": [
                        "His knowledge of prefix 419-HB just forced Dietrich Hofmann to back off Marcel's $180,000 warehouse demand",
                        "Helena and Katarina heard him speak live from Vienna",
                    ],
                    "falsely_believes": ["This entire fight is an international banking and maritime-charter prosecution"],
                    "hides": ["Warm quiet pride earning Marcel's gruff respect without a trace of condescension"],
                    "must_not_know": ["Vampires, immortal councils, or his mother currently sheltering Helena and Katarina upstairs on Josefstädter Strasse"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Beatrice's Exception 2 probation forced Hofmann to withdraw Marcel's Tuesday cash squeeze",
                        "Hofmann warned Katarina that Monday morning in Vienna carries a heavier blow",
                    ],
                    "falsely_believes": ["Hofmann will stay pinned under Beatrice's courier freeze through Thursday"],
                    "hides": ["Alert protective dread over what Gruber plans to unleash in Vienna tomorrow"],
                    "must_not_know": ["That Gruber will wire Hofmann tomorrow to launch a 48-hour auction lien on Whitaker Archive's private building trust"],
                },
            },
            "cause_and_effect": "Uncompelled Lukas Steiner and Arthur Pendelton prove Hofmann wired Savannah's broker via prefix 419-HB from Forsyth Park -> Because Beatrice Moreau slams Exception 2 Breach-of-Sanctuary Probation onto Hofmann's 400M francs -> Hofmann concedes Marcel's $180k warehouse squeeze while Katarina prepares to lock down Oberrat Ernst Lindner's Kral escort chain at Monday dawn before Gruber's 10:30 AM Reading Hall showdown.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_dietrich_hofmann",
                    "obvious_cliche_reaction": "Explode in anger at Lukas Steiner or threaten Beatrice Moreau.",
                    "original_chosen_reaction": "Compliment Lukas Steiner's appellate nose with velvet irony, yield Marcel's $180k demand cleanly to safeguard 400M francs, and aim a chilling pointer straight at Monday morning in Vienna.",
                    "new_light_reframe": "Preserves Hofmann as an ultra-disciplined HBO antagonist who sacrifices a pawn cleanly while keeping his grand strategy lethal.",
                    "voice_fingerprint_check": "Silk-calm, ironic, unruffled Viennese senior counsel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Gabriel, Beatrice, Marcel, and Lukas Steiner beat Dietrich Hofmann cleanly without her lifting a finger in Savannah fills her with quiet, fierce steadiness.",
                    "whole_life_pressure": "Monday dawn brings two Vienna choke points back to back: Oberrat Ernst Lindner at 8:40 AM, then Gruber's 10:30 AM Reading Hall seal clash.",
                    "sensory_perceptions": {
                        "sight": "Snow frosting Ingrid Steiner's dormer glass dark blue at dusk.",
                        "hearing": "Hofmann's cool Viennese farewell clicking off Beatrice's encrypted line.",
                        "touch_and_kinesthetics": "Warm brass speaker casing cool beneath her fingertips.",
                        "smell": "Vervain tea and birchwood stove smoke.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Standing on River Street Hotel mezzanine in Beat 84 designing a clean two-exception rule for Matthias Keller."],
                    "emotions": {
                        "surface_emotion": "sharp_poised_command",
                        "hidden_underlying_emotion": "deep_pride_in_the_chosen_family_holding_savannah_without_a_single_compelled_mortal",
                    },
                    "needs": ["Intercept culpable Protocol Marshal Oberrat Ernst Lindner at Palais Bruckner's vestibule at 8:40 AM tomorrow", "Keep Kral's pre-1712 Prague cipher box under Geneva chain-of-custody lock"],
                    "intentions": "Await player move advancing to Monday 8:40 AM inside Palais Bruckner's marble vestibule.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Relief that Marcel keeps his Bay Street shop snaps straight into laser focus for tomorrow's 10:30 AM Reading Hall confrontation.",
                    "whole_life_pressure": "Needs to rehearse the exact German-silver divider alignment on Margot's plate tonight so her hands stay rock-steady before all seven Vienna houses.",
                    "sensory_perceptions": {
                        "sight": "Margot's 1790 plate copy gleaming under the attic desk lamp.",
                        "hearing": "Ingrid Steiner humming faintly downstairs while locking her bindery shutters.",
                        "touch_and_kinesthetics": "Cold German-silver divider hinge smooth between thumb and forefinger.",
                        "smell": "Beeswax, coffee, and crisp linen paper.",
                        "taste": "Bitter vervain.",
                    },
                    "triggered_memories": ["Using her ultraviolet conservation lamp in Beat 88 to expose Hofmann's hotel thermal ink in Beatrice's courtroom."],
                    "emotions": {
                        "surface_emotion": "steady_artisan_focus",
                        "hidden_underlying_emotion": "fierce_determination_to_make_monday_morning_count_for_marcel_and_margot",
                    },
                    "needs": ["Walk beside Celeste across the vestibule at 8:40 AM while Katarina handles Protocol Marshal Lindner", "Step straight to the marble lectern at 10:30 AM"],
                    "intentions": "Check her divider bevel against Margot's 34mm plate once more and get six clean hours of sleep.",
                    "internal_monologue": "Marcel keeps his cellar, and Dietrich Hofmann actually flinched on the line. Tomorrow at ten-thirty we crack Alois Gruber's vault wide open.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ernst_lindner",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Imperial Viennese garrison discipline makes him quietly despise Ludvik Kral's smirking arrogance inside his east-wing custody cell.",
                    "whole_life_pressure": "Must inspect the brass vestibule escort ledger at 8:40 AM Monday before Kral's sealed Prague cipher trunk moves into pre-conclave staging.",
                    "sensory_perceptions": {
                        "sight": "Heavy black-iron Prague cipher box locked inside the east-wing strongbox beside Kral's diplomatic custody writ.",
                        "hearing": "Ludvik Kral tapping one cuffed knuckle smugly against his iron bench.",
                        "touch_and_kinesthetics": "Stiff gold-braided protocol cuffs snug at his wrists.",
                        "smell": "Gun oil, polished brass, and cold damp stone.",
                        "taste": "Strong Austrian black tea.",
                    },
                    "triggered_memories": ["Escorting a Prague emissary in 1848 who tried smuggling an unlogged wax stamp past imperial guards."],
                    "emotions": {
                        "surface_emotion": "iron_garrison_rigidity",
                        "hidden_underlying_emotion": "cold_professional_contempt_for_impeached_bohemian_schemers",
                    },
                    "needs": ["Keep Kral's escort chain strictly by Imperial protocol without letting Prague violate Vienna's custody book"],
                    "intentions": "Open Palais Bruckner's marble vestibule desk at 8:40 AM sharp to verify Monday's morning passes.",
                    "internal_monologue": "Director Gruber ordered me to babysit an impeached Prague fox and his black iron trunk. Fine. So long as every key serial hits my vestibule bell-book by the letter, nobody blames Ernst Lindner.",
                    "offscreen_activity": "Inside Palais Bruckner's east wing, Protocol Marshal Oberrat Ernst Lindner double-locks Ludvik Kral's black-iron 1711 Prague cipher box for the night and logs his 8:40 AM Monday morning vestibule desk shift.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_105_script},
        "player_handoff": {
            "active_dilemma": "Savannah trapped Hofmann under Exception 2 probation saving Marcel's warehouse license, yet tomorrow morning in Vienna brings both Ludvik Kral's unlogged Prague cipher box and Gruber's 10:30 AM Reading Hall seal sitting.",
            "prompt": "Advancing fourteen hours and fifty-five minutes to Monday morning at 8:40 AM inside Palais Bruckner's marble vestibule while Helena and Celeste lawfully check the docket board across the hall and zero innocent Vienna civilians are touched, how do you engage culpable Protocol Marshal Oberrat Ernst Lindner and plant trg_lindner_kral_escort_ledger_parity?",
        },
    }

    # =========================================================================
    # BEAT 106: Palais Bruckner Vestibule - The Escort Marshal's Brass Barrier (New Trigger #2)
    # =========================================================================
    move_106 = (
        "Advancing fourteen hours and fifty-five minutes to Monday morning at 8:40 AM inside Palais "
        "Bruckner's cold marble vestibule while Helena and Celeste lawfully inspect the public "
        "Seven-House docket board across the hall and zero innocent Vienna civilians are touched, "
        "I step openly up to culpable Directorate Protocol Marshal Oberrat Ernst Lindner's brass "
        "guard lectern under my true legal name, Katarina Petrova. Appealing strictly to his rigid "
        "Austrian garrison honor and Season One's Hradcany remand custody treaty that transferred "
        "Ludvik Kral out of Geneva iron, I hold steady eye contact for three surgical seconds and "
        "plant trg_lindner_kral_escort_ledger_parity: whenever Arch-Prefect Ludvik Kral attempts "
        "to introduce an unverified pre-1712 Prague cipher exhibit outside Geneva Observer Celeste's "
        "chain-of-custody docket or step beyond Austrian escort cuff-protocol prior to Thursday's "
        "roll-call, Lindner's Imperial escort honor compels him to halt the transfer, announce the "
        "exact Prague vault-key serial aloud on the Hofburg vestibule bell-record, and hold Kral "
        "behind the brass barrier until Celeste countersigns the chain-of-custody slip; freezing "
        "immediately under Exception One if Director Alois Gruber invokes the 1714 Imperial Crown "
        "Emergency Writ countersigned by a sitting High Seat Arch-Prefect, and dissolving permanently "
        "to zero under Exception Two the instant Geneva Observer Celeste taps her silver Geneva "
        "signet twice against marble and cites 'Article Seven, Hradcany Remand Record.'"
    )

    beat_106_script = (
        "INT. PALAIS BRUCKNER - MARBLE VESTIBULE - MORNING (MONDAY, 8:40 AM)\n\n"
        "Early frost glitters across tall vestibule windows overlooking snow-packed cobbles. "
        "Protocol Marshal Oberrat Ernst Lindner straightens cleanly behind his brass custody lectern "
        "as Katarina approaches alone along the public marble aisle, both hands clear at her sides "
        "while Helena and Celeste inspect the posted Monday docket thirty paces away. "
        + sc(
            "M",
            "person_or_agent",
            "npc_ernst_lindner",
            50,
            {
                "location": "vienna_palais_bruckner_vestibule",
                "emotional": "stiff_imperial_garrison_discipline -> crisp_unyielding_protocol_pride",
                "psychological_defense": "surgical_imperial_escort_ledger_rule_layered_with_full_military_wit_intact",
            },
            "Katarina engaged culpable Directorate Protocol Marshal Oberrat Ernst Lindner strictly on Austrian garrison honor and planted trg_lindner_kral_escort_ledger_parity",
        )
        + sc(
            "N",
            "rule_or_effect",
            "trg_lindner_kral_escort_ledger_parity",
            75,
            {
                "name": "Imperial Escort Chain-of-Custody Parity Rule (Oberrat Ernst Lindner)",
                "activation_status": "active",
                "condition": "Whenever Arch-Prefect Ludvik Kral attempts to introduce an unverified pre-1712 Prague cipher exhibit outside Geneva Observer Celeste's chain-of-custody docket or step beyond Austrian escort cuff-protocol prior to Thursday Dec 3 roll-call, Oberrat Ernst Lindner's Imperial escort honor compels him to halt the transfer, announce the exact Prague vault-key serial aloud on the Hofburg vestibule bell-record, and hold Kral behind the brass barrier until Celeste countersigns the custody slip.",
                "exceptions": [
                    "Exception 1 (Hostile Subpoena Override): Freezes immediately under Habsburg garrison deference if Director Alois Gruber invokes the 1714 Imperial Crown Emergency Writ countersigned by a sitting High Seat Arch-Prefect",
                    "Exception 2 (Clean Release Switch): Dissolves permanently to zero with zero cognitive residue the instant Geneva Observer Celeste taps her silver Geneva signet twice against the marble lectern and cites 'Article Seven, Hradcany Remand Record'",
                ],
                "hard_invariants": [
                    "Zero innocent Savannah or Vienna civilians compelled (target is strictly culpable Seven-House Directorate Protocol Marshal)",
                    "Lindner retains 100% of his Austrian military intelligence, dignity, and lawful judgment",
                    "Helena remains 100% sovereign and uncompelled",
                ],
                "intensity_driver": "peaks_live_when_kral_and_gruber_unveil_black_iron_1711_prague_cipher_box",
                "cooldown_or_timer_hours": 96.0,
            },
            "Katarina planted trg_lindner_kral_escort_ledger_parity strictly on culpable Directorate Protocol Marshal Oberrat Ernst Lindner with dual exceptions and zero civilian harm",
            trigger_id="trg_lindner_kral_escort_ledger_parity",
            targets=["npc_ernst_lindner"],
        )
        + "\n\nLINDNER\n"
        "State your name and gallery pass for the vestibule log, Frau Petrova. Safe-Conduct "
        "allows Eighth Peer Bouchard and her sworn Advocate onto this marble floor before ten-"
        "thirty, not behind my east-wing escort barrier. If you came hoping to rattle my watch "
        "over Ludvik Kral's custody chain, save your breath.\n\n"
        "Three steady seconds hold across the brass lectern as Katarina meets Lindner's cool "
        "Austrian gaze without a flicker of arrogance, seating the escort-parity rule squarely "
        "inside his fierce garrison pride while leaving every trace of his military mind untouched.\n\n"
        "LINDNER\n"
        "Still, do not lecture an Austrian Protocol Marshal on remand custody treaties, Frau "
        "Petrova. I signed the Hradcany transfer slip out of Geneva iron myself. Prague exiles "
        "do not smuggle unverified cipher trunks past my brass rail without Geneva's Observer "
        "countersigning every vault-key serial aloud on the vestibule bell-record.\n"
        "Only a lawful 1714 Imperial Crown Emergency Writ countersigned by a sitting High Seat "
        "Arch-Prefect outranks my guard line in this house. Now step cleanly back to the docket "
        "board; the Reading Hall doors unbolt in one hour and fifty minutes, and Director Gruber "
        "does not appreciate spectators loitering beside his marshal.\n\n"
        "Katarina steps smoothly back across the frost-bright marble toward Helena and Celeste as "
        "heavy oak doors groan open along the mezzanine stair above them.\n\n"
        "CELESTE\n"
        "Look up at the balcony gallery, Katarina. Six conservative Vienna House clerks just "
        "entered the Reading Hall carrying gold wax trays for ten-thirty, and Grafin Mathilde "
        "von Sternberg just arrived downstairs wearing zero rings on her right hand.\n\n"
        "HELENA\n"
        "Marcel's German-silver dividers are warm in my pocket, my vervain is fresh, and Hofer "
        "just wheeled the cedar book cart past the balustrade. One hour and fifty minutes until "
        "Alois Gruber discovers House Sternberg did not bring wax."
    )

    beat_106 = {
        "turn_metadata": {
            "beat_id": 106,
            "scene_title": "The Escort Marshal's Brass Barrier",
            "location_id": "vienna_palais_bruckner_vestibule",
            "in_world_timestamp": "2026-11-30T08:40:00Z",
            "in_world_day_label": "Monday, Nov 30, 2026 - 8:40 AM",
        },
        "author_simulation": {
            "time_step_duration": "14 hours 55 minutes",
            "calendar_check": "Advances monotonically +14h 55m from Beat 105 (Sunday 17:45 -> Monday Nov 30 08:40 UTC); 3 days remain to Thursday Dec 3 Conclave.",
            "why_cut_here": "Cleanly plants New Trigger #2 (trg_lindner_kral_escort_ledger_parity) strictly on culpable Directorate Protocol Marshal Oberrat Ernst Lindner with exact Exception 1 (1714 Imperial Crown Writ countersigned by a sitting Arch-Prefect — setting up Season 1 Beat 60's impeachment kill-shot!) and Exception 2 (Celeste's silver signet clean release), pivoting straight into Monday 10:30 AM's Reading Hall clash!",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants a clean procedural choke point preventing Kral from slipping an unlogged Prague cipher past Geneva; Lindner wants to uphold strict Austrian garrison honor.",
                    "what_if_they_fail": "Kral smuggles his unverified black-iron Prague cipher straight into Gruber's closed chamber before Geneva can audit its provenance.",
                    "why_now": "Monday morning before 10:30 AM is the final calm vestibule window before Gruber's Reading Hall session triggers open war.",
                },
                "value_charge_flip": "prague_cipher_defense: exposed_to_closed_chamber_ambush -> guarded_by_imperial_escort_parity_trigger",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (3 days to Dec 3), trg_vienna_eighth_peer_proxy_bond (92.20h / 168.0h), trg_hofer_bruckner_seal_countersign (1h 50m to 10:30 AM firing!), trg_lindner_kral_escort_ledger_parity (newly planted).",
                "someone_behaves_badly": "Lindner briskly orders Katarina off his marble rail as a loitering spectator despite absorbing the escort parity rule, preserving his prickly garrison pride.",
            },
            "core_problem": "IS: Four active triggers now interlock across Vienna and Savannah as six conservative houses carry gold wax trays into Gruber's 10:30 AM Reading Hall; SHOULD: Katarina and Helena spring Hofer's carbon sheet cleanly at 10:30 AM while keeping Lindner's trigger dormant and ready for Kral's Prague cipher box.",
            "pressure_and_dilemma": "Planting a second surgical trigger inside Palais Bruckner doubles Vienna's institutional leverage, yet both rules carry sharp hostile overrides (Exception 1) that Gruber is fully capable of testing.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Three days to Dec 3. Six conservative houses bring gold wax trays to 10:30 AM while Mathilde von Sternberg arrives ringless.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "92.20h / 168.0h elapsed. Safe-Conduct lawfully admits Helena and Katarina onto Palais Bruckner's vestibule floor while Hofmann faces tomorrow's Savannah noon deadline.",
                },
                {
                    "trigger_id": "trg_hofer_bruckner_seal_countersign",
                    "status": "active_latent",
                    "targets": ["npc_franziska_hofer"],
                    "interaction_or_collision": "Hofer just wheeled the cedar annex cart into the Reading Hall for 10:30 AM.",
                },
                {
                    "trigger_id": "trg_lindner_kral_escort_ledger_parity",
                    "status": "active_latent",
                    "targets": ["npc_ernst_lindner"],
                    "interaction_or_collision": "Planted live in Beat 106 strictly on culpable Protocol Marshal Ernst Lindner; Exception 1 explicitly hinges on a sitting Arch-Prefect countersigning a 1714 Crown Writ.",
                },
            ],
            "who_knows_what": {
                "npc_ernst_lindner": {
                    "knows": [
                        "Katarina Petrova logged her gallery pass openly and spoke about Hradcany remand treaty protocol",
                        "Six conservative Vienna houses just filed into the Reading Hall for Gruber's 10:30 AM wax sitting",
                    ],
                    "falsely_believes": ["His sudden crisp resolve to require Geneva countersignature and loud bell-record key serials on Kral's Prague trunk is pure Austrian military exactness"],
                    "hides": ["Mild annoyance at Ludvik Kral whistling softly inside the east-wing custody room"],
                    "must_not_know": ["That Katarina just planted trg_lindner_kral_escort_ledger_parity on him across the brass lectern"],
                },
                "npc_celeste": {
                    "knows": [
                        "Six conservative houses brought gold wax trays into the Reading Hall while Grafin Mathilde von Sternberg arrived with zero rings on her right hand",
                        "Kanzleirat Franziska Hofer just wheeled the 1790 cedar annex cart past the balustrade",
                    ],
                    "falsely_believes": ["Katarina merely reminded Ernst Lindner of Geneva's chain-of-custody notice"],
                    "hides": ["Razor anticipation waiting to see Alois Gruber's face when Sternberg withholds her seventh seal"],
                    "must_not_know": ["That Katarina coded Celeste's own silver Geneva signet and 'Article Seven, Hradcany Remand Record' as Lindner's clean Exception 2 release switch"],
                },
            },
            "cause_and_effect": "Katarina plants trg_lindner_kral_escort_ledger_parity strictly on culpable Protocol Marshal Oberrat Ernst Lindner -> Because six conservative Vienna houses already carry gold wax into the Reading Hall while Sternberg arrives ringless -> All eyes converge on the 10:30 AM Hofburg Reading Hall clash where trg_hofer_bruckner_seal_countersign is primed to fire live.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ernst_lindner",
                    "obvious_cliche_reaction": "Salute Katarina warmly and offer to spy on Gruber.",
                    "original_chosen_reaction": "Snap back with crisp Austrian garrison hauteur, owning his Hradcany remand custody duty as pure personal soldierly honor and dismissing Katarina back to the public board.",
                    "new_light_reframe": "Maintains strict people-not-puppets dignity while planting a razor-sharp time-bomb under Gruber and Kral's Wednesday coup.",
                    "voice_fingerprint_check": "Clipped, formal, rigid Habsburg military warden.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Two surgical institutional triggers now stand inside Palais Bruckner, zero innocent citizens touched, and both wired to clean mortal/Geneva release keys.",
                    "whole_life_pressure": "One hour and fifty minutes until Alois Gruber brings six gold rings into the Reading Hall.",
                    "sensory_perceptions": {
                        "sight": "Grafin Mathilde von Sternberg's unringed right hand resting calmly on her sable cuff downstairs.",
                        "hearing": "Heavy wooden Reading Hall doors groaning wide along the upper gallery.",
                        "touch_and_kinesthetics": "Cold marble frost rising through her boot soles.",
                        "smell": "Polished brass, coal smoke, and winter wool.",
                        "taste": "Clean frost.",
                    },
                    "triggered_memories": ["Hearing Henrik Lindholm certify Kral's forged 0.42mm 1714 Hradcany die on Tybee stone in Season 1 Beat 60."],
                    "emotions": {
                        "surface_emotion": "glacial_tactical_poise",
                        "hidden_underlying_emotion": "focused_exhilaration_aligning_all_four_gears_for_ten_thirty",
                    },
                    "needs": ["Walk straight into the 10:30 AM Reading Hall beside Helena", "Let Hofer's carbon sheet fire and back Helena's 34mm divider verification cleanly"],
                    "intentions": "Await player move advancing to Monday 10:30 AM inside the Hofburg Reading Hall.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ernst_lindner",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "trg_lindner_kral_escort_ledger_parity fuses seamlessly with two centuries of garrison loyalty to lawful imperial custody.",
                    "whole_life_pressure": "Kral's morning tea tray must be inspected for concealed metal before noon.",
                    "sensory_perceptions": {
                        "sight": "Clean ink column in his brass-bound vestibule escort register.",
                        "hearing": "Distant chimes of Hofburg courtyard clocks.",
                        "touch_and_kinesthetics": "Heavy iron key ring solid at his hip.",
                        "smell": "Floor wax and leather polish.",
                        "taste": "Bitter black tea.",
                    },
                    "triggered_memories": ["Refusing a drunken nobleman access to an imperial remand cell in 1894 despite threats."],
                    "emotions": {
                        "surface_emotion": "unbending_martial_reserve",
                        "hidden_underlying_emotion": "quiet_certainty_that_his_vestibule_rail_will_not_bend_for_bohemian_shortcuts",
                    },
                    "needs": ["Keep strict custody over Kral's black-iron trunk until Geneva countersigns or a valid 1714 Crown Writ appears"],
                    "intentions": "Verify Monday's court gallery passes and return to his east-wing inspection.",
                    "internal_monologue": "Prague exiles think Vienna's vestibule is a back room. Not on my ledger. Every vault key serial rings on the bell-record or stays behind brass.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Silent glacial fury after Dietrich Hofmann's overnight wire reported Beatrice Moreau's Exception 2 probation in Savannah.",
                    "whole_life_pressure": "Must seal Heinrich Bruckner's 1790 Counter-Annex behind unanimous seven-house Gold Wax at 10:30 AM sharp before Mathilde von Sternberg wavers.",
                    "sensory_perceptions": {
                        "sight": "Six gleaming gold Vienna House seals freshly stamped onto his crimson suppression order.",
                        "hearing": "Wax flame sizzling softly beneath a silver melting spoon.",
                        "touch_and_kinesthetics": "Heavy gold Bruckner signet tight against his palm.",
                        "smell": "Melting pine-resin wax and antique cedar.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Forcing Dietrich Hofmann's predecessor to swallow a Genoa loss in silence before striking back twice as hard."],
                    "emotions": {
                        "surface_emotion": "impeccable_imperial_serenity",
                        "hidden_underlying_emotion": "cold_preparedness_to_unleash_the_1714_crown_writ_if_sternberg_dares_break_ranks",
                    },
                    "needs": ["Force Mathilde von Sternberg's seventh gold seal onto the suppression order at 10:30 AM sharp"],
                    "intentions": "Enter the Hofburg Reading Hall with all six conservative houses seated behind him and order Franziska Hofer to seal the 1790 Counter-Annex permanently.",
                    "internal_monologue": "Savannah boxed Dietrich on a warehouse bond. Cute. Let us seal Heinrich Bruckner's 1790 notes under seven gold rings at ten-thirty and watch Fraulein Bouchard run out of air.",
                    "offscreen_activity": "Inside his private Palais Bruckner study, Director Alois Gruber collects six conservative Vienna Gold Seals onto his 1790 Counter-Annex suppression decree and keeps Ludvik Kral's 1714 Imperial Crown Writ tucked inside his coat as an emergency hammer.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_106_script},
        "player_handoff": {
            "active_dilemma": "Both new Vienna triggers (Hofer and Lindner) are armed cleanly with zero civilians touched, and six conservative houses just carried gold wax into the Hofburg Reading Hall for Gruber's 10:30 AM seal sitting.",
            "prompt": "Advancing one hour and fifty minutes to Monday 10:30 AM inside the Hofburg Reading Hall beside Helena, Celeste, and unringed Grafin Mathilde von Sternberg as Director Alois Gruber orders Kanzleirat Franziska Hofer to wax-seal Heinrich Bruckner's 1790 Counter-Annex, how do you watch trg_hofer_bruckner_seal_countersign collide live with Gruber's six-house Gold Seal?",
        },
    }

    # =========================================================================
    # BEAT 107: Hofburg Reading Hall - The Carbon Sheet Fires (Live Trigger Collision #1)
    # =========================================================================
    move_107 = (
        "Advancing one hour and fifty minutes to Monday morning at 10:30 AM inside the packed "
        "Hofburg Reading Hall beside sovereign Eighth Peer Helena, Geneva Observer Celeste, and "
        "unringed Grafin Mathilde von Sternberg, I stand silent and completely unblinking at the "
        "public lectern as Director Alois Gruber commands Kanzleirat Franziska Hofer to press "
        "permanent closed-door wax across Heinrich Bruckner's 1790 Counter-Annex. Letting "
        "trg_hofer_bruckner_seal_countersign fire naturally through Hofer's own Habsburg archival "
        "honor, I keep my scarred left palm flat on the marble rail and watch Gruber slam down his "
        "six-sealed Gold Parchment straight at Mathilde von Sternberg to try tripping Exception One."
    )

    beat_107_script = (
        "INT. PALAIS BRUCKNER - HOFBURG READING HALL - DAY (MONDAY, 10:30 AM)\n\n"
        "Six conservative Vienna House envoys line the tall green marble bench behind Director "
        "Alois Gruber as melting red wax curls fragrant smoke beside Heinrich Bruckner's locked "
        "1790 Counter-Annex. Gruber lifts his heavy silver seal spoon smoothly toward Kanzleirat "
        "Franziska Hofer's gloved hand. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_hofer_bruckner_seal_countersign",
            100,
            {
                "activation_status": "firing",
                "intensity_level": "live_collision_with_grubers_six_house_gold_seal_attempting_exception_1",
            },
            "trg_hofer_bruckner_seal_countersign fired live halting Gruber's wax seal and exposing his missing seventh House Sternberg ring",
            trigger_id="trg_hofer_bruckner_seal_countersign",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_franziska_hofer",
            50,
            {
                "location": "vienna_hofburg_reading_hall",
                "emotional": "razor_habsburg_intellectual_clarity -> rigid_unflinching_archival_defiance",
                "knowledge_gained": "gruber_presented_only_six_gold_seals_leaving_house_sternberg_slot_blank",
            },
            "Franziska Hofer halted Gruber's wax spoon cleanly and slid her dual-witness carbon tracing onto the public reading ledger",
        )
        + "\n\nGRUBER\n"
        "Let the pre-conclave docket record that Heinrich Bruckner's private 1790 family notes "
        "enter permanent closed vaulting prior to Thursday's roll-call. Press the Bruckner seal "
        "cleanly over the ribbon, Kanzleirat Hofer, so we may return to Arch-Prefect Kral's "
        "excise inquiry.\n\n"
        "Hofer's white-gloved palm freezes half an inch above the ribbon. Without raising her "
        "voice, she lifts the wax spoon safely away from the folio and glides a crisp blue-inked "
        "dual-witness carbon-sheet tracing straight across green marble into Celeste's and "
        "Mathilde von Sternberg's open view.\n\n"
        "HOFER\n"
        "Not without unanimous seven-house authority, Director Gruber. Habsburg Registry Rule "
        "Fourteen forbids burying a co-founder folio during an active peer audit without logging "
        "an authenticated carbon-sheet tracing of its lower-right margin onto the public Reading "
        "Ledger. Geneva's Observer and House Sternberg have full statutory sight of the edge.\n\n"
        "A razor hush falls across all six conservative chairs. Alois Gruber does not raise his "
        "voice by a fraction; reaching smoothly inside his charcoal wool lapel, he snaps a heavy "
        "gilded parchment down beside Hofer's carbon sheet displaying six gleaming gold wax seals "
        "above one glaringly blank seventh circle. "
        + sc(
            "M",
            "person_or_agent",
            "npc_alois_gruber",
            50,
            {
                "location": "vienna_hofburg_reading_hall",
                "emotional": "clipped_alert_recalculation -> ice_edged_public_ultimatum",
                "knowledge_gained": "hofer_refused_unilateral_wax_forcing_him_to_demand_sternbergs_seventh_ring_publicly",
            },
            "Gruber slammed his six-house Gold Seal parchment down trying to trigger Exception 1 by pressuring Mathilde von Sternberg publicly",
        )
        + "\n\nGRUBER\n"
        "Admirable zeal for Habsburg statutes, Franziska. Then inspect my unanimous Seven-House "
        "Gold Seal order: six sitting Vienna Houses have already pressed gold wax suspending "
        "your public carbon copy. Grafin Mathilde von Sternberg, the seventh circle awaits your "
        "signet ring right now.\n"
        "Choose carefully in front of Vienna's peers, Mathilde. Either press House Sternberg's "
        "gold ring onto that blank wax and close this colonial distraction cleanly, or explain "
        "to six Viennese banking houses why you broke solidarity for a fugitive from 1919 and "
        "a twenty-six-year-old Georgia clerk.\n\n"
        "CELESTE\n"
        "Geneva records six gold seals out of seven, Director Gruber. Until Grafin von Sternberg "
        "presses wax, Kanzleirat Hofer's public carbon tracing remains legally open on this table.\n\n"
        "Mathilde von Sternberg pulls her heavy gold House Sternberg ring slowly out of velvet, "
        "holding it one crisp inch above the warm wax as her frosted eyes lock straight onto Helena.\n\n"
        "STERNBERG\n"
        "You promised thirty-four millimeters of iron-gall truth, Fraulein Bouchard. Step up to "
        "this marble bench right now with your Bay Street brass dividers and prove it before my "
        "ring touches wax."
    )

    beat_107 = {
        "turn_metadata": {
            "beat_id": 107,
            "scene_title": "The Carbon Sheet Fires",
            "location_id": "vienna_hofburg_reading_hall",
            "in_world_timestamp": "2026-11-30T10:30:00Z",
            "in_world_day_label": "Monday, Nov 30, 2026 - 10:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 50 minutes",
            "calendar_check": "Advances monotonically +1h 50m from Beat 106 (08:40 -> 10:30 UTC, Monday Nov 30, 2026).",
            "why_cut_here": "Live Trigger Collision #1! trg_hofer_bruckner_seal_countersign fires cleanly across Gruber's wax spoon, Gruber attempts Exception 1 with six shining gold seals and forces Mathilde von Sternberg into a public high-wire ultimatum, cutting straight to Helena holding Marcel's German-silver dividers one inch from the wax!",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gruber wants Sternberg to press the seventh gold ring right now to trigger Exception 1; Sternberg wants Helena to prove her 34mm bevel claim live on marble before defying six Vienna houses.",
                    "what_if_they_fail": "Sternberg drops her gold ring onto wax, triggering Exception 1, suspending Hofer's carbon sheet, and handing Gruber Thursday's unanimous vote.",
                    "why_now": "Sternberg's gold signet literally hovers one inch above warm crimson wax in front of all seven Vienna houses and Geneva's observer.",
                },
                "value_charge_flip": "archival_breakthrough: hofer_carbon_sheet_exposed -> hanging_one_inch_below_sternbergs_seventh_gold_ring",
                "active_opposition_and_clock": "trg_hofer_bruckner_seal_countersign (FIRING LIVE! Exception 1 hovering 1 inch above wax!), trg_vienna_directorate_audit_summons (3 days to Dec 3), trg_vienna_eighth_peer_proxy_bond (94.03h / 168.0h), trg_lindner_kral_escort_ledger_parity (active_latent).",
                "someone_behaves_badly": "Alois Gruber publicly smears Katarina and belittles Helena as 'a twenty-six-year-old Georgia clerk' to bully Mathilde von Sternberg into conformity before six conservative peers.",
            },
            "core_problem": "IS: Hofer's carbon sheet fired cleanly, yet Gruber countered with six gold seals putting Mathilde von Sternberg under lethal peer pressure to stamp Exception 1; SHOULD: Sovereign Helena must step up unassisted with Marcel's German-silver dividers to verify the exact 34mm match AND cleanly dissolve Hofer's trigger via Exception 2.",
            "pressure_and_dilemma": "Everything hinges on a single physical millimeter measurement performed openly by a mortal Savannah restorer in front of seven ancient European houses.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Gruber demands unanimous seven-house seal to bury the 1790 Counter-Annex disproving Kral's 1711 excise claim.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "94.03h / 168.0h elapsed. Safe-Conduct guarantees Helena open floor access to step straight to the marble lectern unmolested.",
                },
                {
                    "trigger_id": "trg_hofer_bruckner_seal_countersign",
                    "status": "firing",
                    "targets": ["npc_franziska_hofer"],
                    "interaction_or_collision": "FIRING LIVE! Hofer slid the carbon sheet onto the public ledger; Gruber laid six gold seals down trying to force Sternberg into tripping Exception 1.",
                },
                {
                    "trigger_id": "trg_lindner_kral_escort_ledger_parity",
                    "status": "active_latent",
                    "targets": ["npc_ernst_lindner"],
                    "interaction_or_collision": "Dormant on Ernst Lindner at the vestibule doors while Kral waits in the east wing.",
                },
            ],
            "who_knows_what": {
                "npc_alois_gruber": {
                    "knows": [
                        "Franziska Hofer defied unilateral sealing and placed her carbon tracing onto the public ledger",
                        "Mathilde von Sternberg hesitated openly instead of pressing her seventh gold seal immediately",
                    ],
                    "falsely_believes": ["Helena cannot possibly produce a live physical match on green marble accurate enough to sway Sternberg against six Vienna houses"],
                    "hides": ["Cold realization that if Sternberg bolts right now, he must immediately accelerate Kral's 1714 Crown Writ to Wednesday"],
                    "must_not_know": ["That Katarina planted trg_hofer_bruckner_seal_countersign on Hofer yesterday AND trg_lindner_kral_escort_ledger_parity on Lindner two hours ago"],
                },
                "npc_franziska_hofer": {
                    "knows": [
                        "Her carbon sheet sits lawfully on the public Seven-House Reading Ledger because only six gold seals are pressed",
                        "Helena Bouchard is stepping straight toward her carbon tracing carrying precision German-silver dividers",
                    ],
                    "falsely_believes": ["Her own defiant archival stand was 100% spontaneous Habsburg conscience"],
                    "hides": ["Breathless professional curiosity seeing whether Savannah's young restorer actually has the exact 34mm shear"],
                    "must_not_know": ["That Helena's next spoken phrase will cleanly dissolve trg_hofer_bruckner_seal_countersign to zero"],
                },
            },
            "cause_and_effect": "Gruber orders unilateral sealing of the 1790 Counter-Annex -> Because trg_hofer_bruckner_seal_countersign fires live putting Hofer's carbon sheet before Celeste and Sternberg -> Gruber slams six gold seals onto marble demanding Sternberg's seventh ring, forcing Helena straight to the lectern with Marcel's German-silver dividers!",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_mathilde_sternberg",
                    "obvious_cliche_reaction": "Deliver a heroic speech denouncing Gruber's tyranny.",
                    "original_chosen_reaction": "Hold her gold signet a single cold inch above warm wax and dare Helena flatly to prove thirty-four millimeters right here on green marble.",
                    "new_light_reframe": "Makes Helena earn House Sternberg's split purely through verifiable craft, never plot convenience.",
                    "voice_fingerprint_check": "Razor-pragmatic, high-stakes aristocratic banker.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Pure electric trust holding silent at Helena's shoulder without stepping in front of her; this moment belongs 100% to Clarisse Bouchard's heir.",
                    "whole_life_pressure": "Watch Gruber's hand near his wool lapel closely in case he reaches for a secondary writ the instant Sternberg refuses.",
                    "sensory_perceptions": {
                        "sight": "Mathilde von Sternberg's heavy gold signet glinting an inch above soft red wax.",
                        "hearing": "Crisp metallic click as Helena opens Marcel's German-silver dividers.",
                        "touch_and_kinesthetics": "Scarred left palm steady against cold green marble.",
                        "smell": "Pine-resin sealing wax and blue archival carbon ink.",
                        "taste": "Sharp electric winter air.",
                    },
                    "triggered_memories": ["Helena standing in Bull Street in Beat 91 demanding equal sovereign partnership instead of being sheltered."],
                    "emotions": {
                        "surface_emotion": "ice_steady_presence",
                        "hidden_underlying_emotion": "fierce_unbounded_pride_watching_helena_step_onto_viennas_stage_unafraid",
                    },
                    "needs": ["Let Helena verify the 34mm shear aloud cleanly, dissolving Hofer's trigger via Exception 2 and cracking Gruber's quorum"],
                    "intentions": "Await player move backing Helena's 34mm proof and bracing for Gruber's immediate counterstrike.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Artisan muscle memory takes over completely; measuring an 18th-century copper bevel feels just as steady under Vienna chandeliers as under her Bull Street raking lamp.",
                    "whole_life_pressure": "Seven ancient banking houses stare straight at her fingertips.",
                    "sensory_perceptions": {
                        "sight": "Crisp blue carbon line tracing the exact sheared lower-right corner of Heinrich Bruckner's 1790 folio.",
                        "hearing": "Total vaulted silence across forty feet of marble.",
                        "touch_and_kinesthetics": "Cool precision weight of Marcel's German-silver dividers balanced cleanly between thumb and finger.",
                        "smell": "Beeswax, rag paper, and cold stone.",
                        "taste": "Faint bitter vervain.",
                    },
                    "triggered_memories": ["Measuring Lot Four's copper plate beside Marcel and Raymond in Beat 71 while her canvas sling friend laughed."],
                    "emotions": {
                        "surface_emotion": "composed_artisan_authority",
                        "hidden_underlying_emotion": "bright_fearless_focus_ready_to_speak_clarisse_bouchards_exact_measure",
                    },
                    "needs": ["Measure the exact 34mm shear aloud across both carbon sheet and Savannah plate and release Franziska Hofer cleanly"],
                    "intentions": "Set Marcel's divider needle cleanly on the carbon sheet's lower-right shear bevel.",
                    "internal_monologue": "Thirty-four millimeters dead on the bevel, Marcel. Watch Bay Street craftsmanship beat six gold rings in Vienna.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_margot_beauchamp",
                    "entity_type": "human",
                    "unconscious_effects": "Stubborn Southern curatorial defiance keeps Whitaker Maritime Archive's front door unlocked even with its preservation endowment frozen.",
                    "whole_life_pressure": "5:30 AM Monday in Savannah: opening her cedar archive early before sunrise to inventory the 1790 vault boxes alongside Raymond Cleary.",
                    "sensory_perceptions": {
                        "sight": "Early dawn fog curling past Whitaker Archive's tall brick windows.",
                        "hearing": "Coffee percolator ticking steadily in the curator's kitchenette.",
                        "touch_and_kinesthetics": "Warm knit shawl pulled snug over her elbows.",
                        "smell": "Aged cedar boxes and dark roast coffee.",
                        "taste": "Strong black coffee.",
                    },
                    "triggered_memories": ["Signing Chatham County's certified 1790 plate crest into Helena's hands in Beat 92."],
                    "emotions": {
                        "surface_emotion": "brisk_unbowed_determination",
                        "hidden_underlying_emotion": "quiet_hope_that_helena_is_giving_vienna_hell_right_now",
                    },
                    "needs": ["Keep Whitaker Maritime Archive open and solvent through Thursday's vote"],
                    "intentions": "Meet Arthur Pendelton and Gabriel at 8:00 AM to check the archive's building trust escrow.",
                    "internal_monologue": "Monday morning in Vienna already. Give those silk bankers thirty-four millimeters of Georgia brass, Helena.",
                    "offscreen_activity": "At pre-dawn Monday in Savannah, Dr. Margot Beauchamp opens Whitaker Maritime Archive stubbornly under frozen endowment conditions, unaware Alois Gruber is minutes away from wiring Dietrich Hofmann a 48-hour building-trust auction lien.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_107_script},
        "player_handoff": {
            "active_dilemma": "trg_hofer_bruckner_seal_countersign fired live exposing Hofer's carbon tracing, yet Sternberg's seventh gold ring hovers one inch above Gruber's wax waiting for Helena's live 34mm verification.",
            "prompt": "Holding completely steady twenty-two minutes later at Monday 10:52 AM inside the Hofburg Reading Hall as sovereign Helena aligns Marcel's German-silver dividers across Hofer's carbon sheet to speak the Exception Two release phrase aloud, how do you lock in House Sternberg's break while bracing straight for Director Alois Gruber's ruthless counterstrike?",
        },
    }

    # =========================================================================
    # BEAT 108: Hofburg Reading Hall - Thirty-Four Millimeters of Truth
    #           (Clean Exception 2 Release + Major Victory at Steep Escalation Cost)
    # =========================================================================
    move_108 = (
        "Holding completely steady twenty-two minutes later at Monday morning 10:52 AM inside the "
        "Hofburg Reading Hall, I step one calm pace back so every camera angle of Vienna's Seven "
        "Houses belongs strictly to sovereign Eighth Peer Helena. Watching Helena open Marcel's "
        "German-silver pocket dividers cleanly across Kanzleirat Franziska Hofer's carbon tracing "
        "and Margot Beauchamp's Savannah plate to speak the Exception Two release phrase aloud, "
        "dissolving trg_hofer_bruckner_seal_countersign cleanly to zero so an uncompelled Hofer "
        "and Mathilde von Sternberg open Heinrich Bruckner's 1790 Counter-Annex together, I fix "
        "my eyes straight on Director Alois Gruber's coat pocket the instant his six-house seal "
        "shatters, bracing for his ruthless Wednesday counter-hammer."
    )

    beat_108_script = (
        "INT. PALAIS BRUCKNER - HOFBURG READING HALL - DAY (MONDAY, 10:52 AM)\n\n"
        "Helena sets one gleaming German-silver divider point cleanly on the beveled carbon corner, "
        "swings the twin tip onto Margot Beauchamp's certified Savannah copper-plate photograph "
        "without a millimeter of slip, and looks straight up into Mathilde von Sternberg's eyes. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_hofer_bruckner_seal_countersign",
            100,
            {
                "activation_status": "firing -> expired",
                "intensity_level": "clean_exception_2_dissolution_zero_residue",
            },
            "Helena spoke 'Clarisse Bouchard, Lot Four, Thirty-Four Millimeters' aloud with Marcel's dividers, dissolving trg_hofer_bruckner_seal_countersign cleanly to zero via Exception 2",
            trigger_id="trg_hofer_bruckner_seal_countersign",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_franziska_hofer",
            50,
            {
                "emotional": "rigid_unflinching_archival_defiance -> clear_eyed_uncompelled_archival_awe",
                "psychological_defense": "compulsion_dissolved_cleanly_zero_residue_habsburg_dignity_intact",
            },
            "Uncompelled Franziska Hofer saw the authentic 34mm shear match with her own eyes and voluntarily opened the 1790 Counter-Annex",
        )
        + "\n\nHELENA\n"
        "Look straight down the silver points, Grafin von Sternberg and Kanzleirat Hofer: "
        "'Clarisse Bouchard, Lot Four, Thirty-Four Millimeters.' Dead match across two hundred "
        "and thirty-six years of Atlantic salt. That Bay Street copper plate and your Vienna "
        "Counter-Annex were sheared off the exact same sheet in 1790.\n\n"
        "The faint tension clears smoothly behind Franziska Hofer's spectacles as her mind wakes "
        "100% free and uncompelled. Bending low with her own brass loupe over the exact thirty-"
        "four-millimeter match, Hofer breaks the crimson ribbon herself and turns page four straight "
        "toward Mathilde von Sternberg and Celeste. "
        + sc(
            "W",
            "object",
            "obj_1790_heinrich_bruckner_annex",
            75,
            {
                "spatial_location": "vienna_hofburg_reading_hall_marble_table",
                "physical_condition": "opened_publicly_proving_savannah_1790_capital_came_from_virginia_tobacco_and_indigo_drafts",
                "ownership_possession": "entered_into_official_geneva_observer_evidence_record",
            },
            "Uncompelled Franziska Hofer opened Heinrich Bruckner's 1790 Counter-Annex disproving Ludvik Kral's 1711 Prague excise claim",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_mathilde_sternberg",
            50,
            {
                "emotional": "sharp_calculating_respect -> glacial_vindicated_rupture_with_gruber",
                "social_relational": "broke_grubers_unanimous_seal_and_aligned_house_sternberg_with_open_charter_audit",
            },
            "Grafin Mathilde von Sternberg pocketed her seventh gold ring unpressed, breaking Gruber's unanimous Vienna bloc",
        )
        + "\n\nHOFER\n"
        "Exact thirty-four millimeters, verified by my own eyes. Read Heinrich Bruckner's sworn "
        "margin aloud, Geneva: 'Savannah Charter capital remitted solely via clean Virginia "
        "tobacco and Carolina indigo bills of exchange; zero Bohemian excise funds touched.' "
        "Arch-Prefect Kral's 1711 excise accusation is archival rubbish, Director Gruber.\n\n"
        "STERNBERG\n"
        "And there goes your unanimous seal, Alois. My gold ring stays in my pocket, House "
        "Sternberg enters Heinrich Bruckner's Counter-Annex onto Thursday's ballot, and your "
        "conservative bloc just fractured down the middle.\n\n"
        "Not one muscle twitches across Alois Gruber's silver-bearded face. Reaching deliberately "
        "inside his wool coat, he lays a heavy black-bordered imperial writ onto green marble "
        "beside a fresh Savannah telegraph slip, his silk voice dropping frost across the hall. "
        + sc(
            "M",
            "person_or_agent",
            "npc_alois_gruber",
            75,
            {
                "emotional": "ice_edged_public_ultimatum -> ruthless_imperial_escalation",
                "knowledge_gained": "lost_1790_annex_and_house_sternberg_pivoting_immediately_to_wednesday_1714_crown_writ_and_whitaker_lien",
            },
            "Director Alois Gruber answered his Reading Hall defeat by invoking 1714 Crown Writ for Wednesday and wiring a 48-hour Whitaker Archive building lien to Savannah",
        )
        + "\n\nGRUBER\n"
        "Marvelous craft, Fraulein Bouchard; my compliments to your antique dealer's dividers. "
        "Yet Heinrich Bruckner's tobacco bills only answer 1790, not what Arch-Prefect Kral "
        "brought out of Prague's deepest vault. Under the 1714 Imperial Crown Emergency Writ, "
        "I hereby accelerate Kral's blood-oath cipher unveiling to Wednesday afternoon at two-"
        "ten sharp in the marble vestibule.\n"
        "And do telegraph Savannah, Frau Petrova: since Magistrate Moreau politely rescued "
        "Mister Marcel's warehouse bond yesterday, Haus Bruckner's Zurich trust just served an "
        "emergency forty-eight-hour auction lien against Whitaker Maritime Archive's private "
        "building deed. Enjoy Tuesday, ladies; Wednesday belongs to Prague."
    )

    beat_108 = {
        "turn_metadata": {
            "beat_id": 108,
            "scene_title": "Thirty-Four Millimeters of Truth",
            "location_id": "vienna_hofburg_reading_hall",
            "in_world_timestamp": "2026-11-30T10:52:00Z",
            "in_world_day_label": "Monday, Nov 30, 2026 - 10:52 AM",
        },
        "author_simulation": {
            "time_step_duration": "22 minutes",
            "calendar_check": "Advances monotonically +22m from Beat 107 (10:30 -> 10:52 UTC, Monday Nov 30, 2026).",
            "why_cut_here": "Pays off Marcel's Beat 96 German-silver dividers and Lot Four's 34mm shear, cleanly dissolves trg_hofer_bruckner_seal_countersign via Exception 2 so uncompelled Hofer and Sternberg shatter Kral's 1711 excise lie AND Gruber's unanimous bloc — then immediately hits 'yes, but worse' as Gruber slams down the 1714 Crown Writ for Wednesday 2:10 PM and targets Margot's Whitaker Archive building deed!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena wants to prove the 34mm match honestly and break Gruber's seal; Gruber wants to seize back initiative before House Sternberg turns the other moderate seats.",
                    "what_if_they_fail": "If Gruber's 48-hour Whitaker Archive building lien executes or Kral's Wednesday 2:10 PM 1714 Crown Writ lands unchecked, Savannah loses its historical archive and Vienna's floor collapses before Thursday.",
                    "why_now": "Gruber just lost Heinrich Bruckner's 1790 Counter-Annex publicly and pivots instantaneously to his deadliest Wednesday hammer.",
                },
                "value_charge_flip": "vienna_momentum: victorious_annex_breakthrough -> slammed_by_wednesday_1714_crown_writ_and_whitaker_building_lien",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (3 days to Dec 3; 48h Whitaker Archive lien + Wednesday 2:10 PM Kral cipher unveiling!), trg_vienna_eighth_peer_proxy_bond (94.40h / 168.0h), trg_hofer_bruckner_seal_countersign (EXPIRED EXPLICITLY via Exception 2!), trg_lindner_kral_escort_ledger_parity (primed for Wednesday 2:10 PM!).",
                "someone_behaves_badly": "Gruber pays Helena a silk compliment on Marcel's dividers in the exact same breath he serves an emergency 48-hour auction lien aimed straight at Margot Beauchamp's historic Savannah building.",
            },
            "core_problem": "IS: Winning the 1790 Counter-Annex cleanly broke Gruber's unanimous bloc, provoking him to accelerate Kral's black-iron cipher box to Wednesday 2:10 PM under a 1714 Imperial Crown Writ while launching a 48-hour auction lien on Whitaker Archive's building in Savannah; SHOULD: Gabriel and Savannah's home front must stop the Whitaker building lien by Tuesday night while Katarina prepares to collide Oberrat Lindner's trigger with Season 1 Beat 60's Hradcany impeachment record on Wednesday.",
            "pressure_and_dilemma": "Katarina suddenly realizes Gruber just explicitly named the exact '1714 Imperial Crown Emergency Writ' coded into trg_lindner_kral_escort_ledger_parity Exception 1 — meaning Wednesday 2:10 PM will be a live razor duel over whether Ludvik Kral still legally holds a sitting Arch-Prefect signature!",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Heinrich Bruckner's 1790 Counter-Annex disproves Kral's 1711 excise lie; Gruber escalates with a Wednesday 2:10 PM 1714 Crown Writ sitting and a 48-hour Whitaker Archive building-trust lien.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "94.40h / 168.0h elapsed. Hofmann's Zurich trust aims around Marcel's protected warehouse straight at Whitaker Archive's private building trust.",
                },
                {
                    "trigger_id": "trg_hofer_bruckner_seal_countersign",
                    "status": "expired_explicitly",
                    "targets": ["npc_franziska_hofer"],
                    "interaction_or_collision": "Dissolved cleanly to zero via Exception 2 when Helena spoke 'Clarisse Bouchard, Lot Four, Thirty-Four Millimeters' using Marcel's German-silver dividers; uncompelled Hofer opened the 1790 Counter-Annex of her own free will.",
                },
                {
                    "trigger_id": "trg_lindner_kral_escort_ledger_parity",
                    "status": "active_latent",
                    "targets": ["npc_ernst_lindner"],
                    "interaction_or_collision": "Gruber explicitly announced invoking the 1714 Imperial Crown Emergency Writ on Wednesday at 2:10 PM in the marble vestibule, locking in a direct live collision with Lindner's Exception 1!",
                },
            ],
            "who_knows_what": {
                "npc_franziska_hofer": {
                    "knows": [
                        "Helena's Savannah copper plate matches Heinrich Bruckner's 1790 Vienna Counter-Annex at exactly 34mm",
                        "Heinrich Bruckner's authentic 1790 ink proves Savannah's capital came cleanly from Virginia tobacco and Carolina indigo bills",
                    ],
                    "falsely_believes": ["She broke Gruber's ribbon entirely from her own unassisted imperial conscience"],
                    "hides": ["Quiet professional pride watching Alois Gruber swallow defeat over authentic ink"],
                    "must_not_know": ["That Katarina ever planted or dissolved trg_hofer_bruckner_seal_countersign on her"],
                },
                "npc_alois_gruber": {
                    "knows": [
                        "House Sternberg broke ranks and Heinrich Bruckner's 1790 Counter-Annex is now on Geneva's public record",
                        "Kral's black-iron 1711 cipher box containing Celeste's crimson seal will shatter the hall at Wednesday 2:10 PM under the 1714 Crown Writ",
                    ],
                    "falsely_believes": ["His 1714 Imperial Crown Emergency Writ countersigned by Ludvik Kral will legally override Ernst Lindner's vestibule guard line cleanly"],
                    "hides": ["Icy predatory anticipation waiting to watch Celeste de Montclair's face on Wednesday afternoon"],
                    "must_not_know": ["That Katarina already wired Ernst Lindner's trigger AND remembers Henrik Lindholm's Season 1 Beat 60 permanent impeachment of Kral's 1714 title"],
                },
                "npc_celeste": {
                    "knows": [
                        "Heinrich Bruckner's 1790 Counter-Annex is officially entered onto Geneva's observer ledger",
                        "Gruber invoked a 1714 Imperial Crown Emergency Writ accelerating Kral's cipher unveiling to Wednesday 2:10 PM",
                    ],
                    "falsely_believes": ["Henrik Lindholm's Tybee impeachment record will cleanly void Gruber's 1714 writ and end Kral's threat"],
                    "hides": ["Cold unspoken tremor hearing 'Prague's deepest vault' and 'Wednesday belongs to Prague'"],
                    "must_not_know": ["That Kral's black-iron box holds her own authentic 1711 Blood-Oath Concordat with Alois Gruber"],
                },
            },
            "cause_and_effect": "Helena aligns Marcel's dividers and dissolves trg_hofer_bruckner_seal_countersign cleanly via Exception 2 -> Because uncompelled Hofer and Sternberg shatter Kral's 1711 excise lie and fracture Gruber's seven-house bloc -> Gruber retaliates instantly with a 48-hour Whitaker Archive building lien in Savannah and accelerates Kral's 1714 Imperial Crown Writ cipher unveiling to Wednesday 2:10 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Shout at Hofer and storm out of the Reading Hall defeated.",
                    "original_chosen_reaction": "Compliment Helena's antique dealer's dividers with velvet grace while calmly slapping down Wednesday's 1714 Crown Writ and a 48-hour auction lien on Whitaker Archive's building.",
                    "new_light_reframe": "Enforces strict HBO 'yes, but at steep cost' escalation where defeating a grandmaster only reveals his deeper trap.",
                    "voice_fingerprint_check": "Silk-calm, lethal imperial strategist.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Gruber invoke the exact '1714 Imperial Crown Emergency Writ' snaps Beat 60's Tybee impeachment record straight into crystal focus.",
                    "whole_life_pressure": "Must warn Gabriel immediately about the 48-hour Whitaker Archive building lien and verify Celeste has Henrik Lindholm's verified Beat 60 impeachment scroll ready before Wednesday.",
                    "sensory_perceptions": {
                        "sight": "Uncompelled Franziska Hofer smiling a millimeter in proud archival vindication beside the open 1790 Counter-Annex.",
                        "hearing": "Gruber's smooth leather briefcase clicking shut over his Wednesday decree.",
                        "touch_and_kinesthetics": "Warmth of Helena's elbow steadying beside hers at the marble rail.",
                        "smell": "Cooling red wax, old linen paper, and frost.",
                        "taste": "Sharp adrenaline clarity.",
                    },
                    "triggered_memories": ["Standing bloodied on Tybee stone in Beat 60 watching Henrik Lindholm strip Ludvik Kral's Arch-Prefect title over the 0.42mm chipped Hradcany die."],
                    "emotions": {
                        "surface_emotion": "razor_poised_defiance",
                        "hidden_underlying_emotion": "fierce_urgency_hoping_gabriel_and_margot_beat_that_48_hour_whitaker_lien_by_tuesday_night",
                    },
                    "needs": ["Alert Gabriel and Beatrice on the Whitaker building lien", "Prepare Celeste's Beat 60 Hradcany impeachment record for Wednesday 2:10 PM"],
                    "intentions": "Await player move advancing to Tuesday night's transatlantic reckoning with Gabriel.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Pure earned artisan triumph collides hard with protective fury hearing Gruber aim a 48-hour auction lien straight at Margot Beauchamp's archive building.",
                    "whole_life_pressure": "Hands still holding Marcel's German-silver dividers while her mind races to protect Whitaker Archive across four thousand miles.",
                    "sensory_perceptions": {
                        "sight": "Heinrich Bruckner's clear 1790 handwriting confirming clean Virginia tobacco bills.",
                        "hearing": "Grafin Mathilde von Sternberg rising crisply to log her dissent with Celeste.",
                        "touch_and_kinesthetics": "Cold German-silver divider hinge snapping shut inside her palm.",
                        "smell": "Old iron-gall ink and wax.",
                        "taste": "Dry tension.",
                    },
                    "triggered_memories": ["Margot Beauchamp swearing at Beat 96's wharf to stay open on candlelight and cold grits."],
                    "emotions": {
                        "surface_emotion": "unflinching_sovereign_steel",
                        "hidden_underlying_emotion": "sharp_protective_anger_vowing_gruber_will_not_touch_one_brick_of_whitaker_archive",
                    },
                    "needs": ["Coordinate immediately with Celeste and Mathilde on Tuesday's rebuttal", "Hear from Gabriel Tuesday night that Savannah blocked the Whitaker building lien"],
                    "intentions": "Collect Margot's certified plate copy cleanly off marble and escort Katarina back toward Celeste's study.",
                    "internal_monologue": "We broke his unanimous seal and proved Savannah's charter clean, so he goes straight after Margot's building. Hold the line, Gabriel and Arthur; Wednesday we finish Ludvik Kral for good.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Controlled low-country fury turns instantly into crisp operational leadership the second Beatrice's courier delivers Gruber's 48-hour Whitaker Archive building-trust lien.",
                    "whole_life_pressure": "5:52 AM Monday in Savannah: forty-eight hours to rally Chatham County's local merchants, Arthur Pendelton, Marcel, and Raymond Cleary to post an emergency Georgia bridge bond blocking Zurich's trust lien.",
                    "sensory_perceptions": {
                        "sight": "Emergency Zurich trust lien notice glowing across Beatrice Moreau's forwarded tablet.",
                        "hearing": "Rain beginning to patter steadily on Forsyth Square's slate porch roof.",
                        "touch_and_kinesthetics": "Brass Forsyth house key gleaming calm atop his 1919 letter beside his coffee cup.",
                        "smell": "Wet live-oak bark and fresh coffee.",
                        "taste": "Dark bitter roast.",
                    },
                    "triggered_memories": ["Watching Savannah's ordinary merchants and clerks rally cleanly behind Helena's 1790 deeds in Season 1."],
                    "emotions": {
                        "surface_emotion": "granite_operational_command",
                        "hidden_underlying_emotion": "fierce_refusal_to_let_dietrich_hofmann_take_one_inch_of_savannah_brick",
                    },
                    "needs": ["Verify Hofmann lifts Marcel's $180k surety at Tuesday noon AND post a local Georgia merchant bridge bond protecting Whitaker Archive's building before Tuesday dusk"],
                    "intentions": "Call Arthur Pendelton, Marcel, Raymond Cleary, and Margot Beauchamp together at Bay Street before breakfast.",
                    "internal_monologue": "First Marcel's warehouse, now Margot's archive building. Fine, Hofmann; let us see how Zurich's lien likes thirty Chatham County merchants signing a Georgia bridge bond by Tuesday five o'clock.",
                    "offscreen_activity": "Across Monday and Tuesday in Savannah, Gabriel, Arthur Pendelton, Marcel, Raymond Cleary, and Margot Beauchamp enforce Hofmann's Tuesday noon withdrawal of Marcel's $180k demand AND rally Chatham County merchants to post a local Georgia bridge bond blocking Vienna's 48-hour Whitaker Archive building lien through Friday.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_108_script},
        "player_handoff": {
            "active_dilemma": "Helena's 34mm craft shattered Gruber's unanimous seal and freed Franziska Hofer cleanly, yet Gruber answered with a 48-hour Whitaker Archive building lien in Savannah and moved Kral's 1714 Crown Writ cipher unveiling up to Wednesday 2:10 PM.",
            "prompt": "Advancing thirty-five hours and thirty-eight minutes through Tuesday's intense Vienna preparation to Tuesday night at 10:30 PM inside Frau Ingrid Steiner's quiet lamplit attic room as Gabriel calls from Forsyth Square with Savannah's hard-won Tuesday verdict, how do you share one unguarded consenting night across the wire before cutting straight into Wednesday dawn's cipher storm?",
        },
    }

    return [
        (move_105, beat_105),
        (move_106, beat_106),
        (move_107, beat_107),
        (move_108, beat_108),
    ]


def _build_beats_109_to_112() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 109-112: Savannah's Tuesday bridge-bond victory + Consensual Adult Intimacy
    Beat #2 fading to Wednesday dawn, trg_lindner_kral_escort_ledger_parity firing live against
    Gruber's 1714 Crown Writ, Season 1 Beat 60's Hradcany impeachment release + Celeste's 1711
    Concordat bombshell, and the Act III Cliffhanger on the eve of Dec 3 Conclave."""

    # =========================================================================
    # BEAT 109: Josefstädter Strasse Attic - The Night Before the Cipher
    #           (Consensual Adult Intimacy Beat #2: 50% Soft-Erotic / 50% Fade-to-Black)
    # =========================================================================
    move_109 = (
        "Advancing thirty-five hours and thirty-eight minutes through Tuesday's intense archival "
        "preparation to Tuesday night at 10:30 PM inside Frau Ingrid Steiner's quiet candlelit "
        "attic room while Vienna snow seals the gables, I answer Gabriel's encrypted Forsyth Square "
        "call (5:30 PM Savannah dusk) to hear whether Savannah beat both Marcel's Tuesday noon "
        "cutoff and Vienna's forty-eight-hour Whitaker Archive building lien. Once Savannah's "
        "hard-won victory settles between us, I let the candle flame soften our silence and meet "
        "Gabriel's unhurried low voice across four thousand miles, tracing memory of his warm mouth "
        "over jaw, throat, collarbone, and parted lips, warm palms gliding slowly along silk "
        "shoulders and waist in quiet power parity and steady breath, before fading cleanly to "
        "black straight into Wednesday morning at 9:15 AM when Frau Ingrid Steiner knocks urgently "
        "with Celeste's hand-delivered dispatch warning that Ludvik Kral just brought an unmarked "
        "black-iron 1711 Prague Cipher Box into Palais Bruckner's east wing."
    )

    beat_109_script = (
        "INT. JOSEFSTADTER STRASSE ATTIC ROOM - VIENNA - NIGHT (TUESDAY, 10:30 PM)\n\n"
        "One beeswax candle warms Ingrid Steiner's sloped dormer plaster as snow ticks softly "
        "against glass. Across the quiet encrypted speaker, Forsyth Square's hearth fire pops "
        "warmly behind Gabriel's low, relieved Southern voice. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "location": "forsyth_gallery",
                "emotional": "razor_victorious_savannah_grip -> deeply_unguarded_evening_devotion",
                "knowledge_gained": "hofmann_withdrew_marcel_180k_surety_and_chatham_merchants_posted_georgia_bridge_bond_blocking_whitaker_lien",
            },
            "Gabriel reported Savannah's Tuesday bridge-bond victory and shared a deeply tender consenting transatlantic night with Katarina",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_margot_beauchamp",
            25,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "bristling_unbowed_savannah_grit -> fierce_vindicated_lowcountry_relief",
                "knowledge_gained": "chatham_county_merchant_bridge_bond_blocked_zurich_building_lien_through_friday",
            },
            "Dr. Margot Beauchamp and thirty Savannah merchants blocked Haus Bruckner's 48-hour Whitaker Archive building lien through Friday",
        )
        + "\n\nGABRIEL (V.O.)\n"
        "Savannah held, Katarina. At twelve sharp today Dietrich Hofmann's Zurich cable hit "
        "Beatrice's blotter dropping Marcel's hundred-eighty-thousand-dollar warehouse demand "
        "completely. And by four-thirty, Arthur Pendelton, Marcel, Raymond, and Margot rallied "
        "thirty Chatham County merchants to post a Georgia bridge bond locking Zurich's auction "
        "lien cleanly off Whitaker Archive's building through Friday.\n"
        "Margot's endowment and Marcel's base marine bond stay frozen until Thursday's vote, yet "
        "not one Savannah door locked today. Now put Alois Gruber out of this room for an hour, "
        "love. My fingers are resting right beside our brass key on the desk, wishing they were "
        "warming your waist and unbuttoned silk shoulders in that candlelight instead.\n\n"
        "Katarina leans back softly against the warm tiled stove wall, fingertips resting lightly "
        "across her warm throat and collarbone as candle shadows sway slow over the plaster.\n\n"
        "GABRIEL (V.O.)\n"
        "Breathe slow with me across this wire, Katarina. Remember how unhurried my kisses stay "
        "along your jaw, down your warm neck, lingering soft against your collarbone before "
        "finding your parted lips again. My palms sliding warm along your spine beneath silk, "
        "skin warm against skin, zero masks, zero hurry, just you and me until morning.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. JOSEFSTADTER STRASSE ATTIC ROOM - VIENNA - MORNING (WEDNESDAY, 9:15 AM)\n\n"
        "Grey December morning frost coats the eaves as Frau Ingrid Steiner raps briskly on the "
        "oak door and hands Helena a folded Geneva-crested slip smelling of cold coal smoke. "
        + sc(
            "W",
            "object",
            "obj_prague_1711_iron_cipher_box",
            75,
            {
                "spatial_location": "vienna_palais_bruckner_east_wing",
                "physical_condition": "unmarked_black_iron_prague_box_bearing_vault_serial_hrad_1711_ix_42",
                "ownership_possession": "carried_by_ludvik_kral_under_ernst_lindner_escort",
            },
            "Celeste's Wednesday morning dispatch warned that Ludvik Kral moved an unmarked black-iron 1711 Prague Cipher Box into Palais Bruckner ahead of 2:10 PM",
        )
        + "\n\nINGRID\n"
        "Your silver-haired Swiss acquaintance paid my milkman ten euros to bring this straight "
        "upstairs before nine-fifteen, Fraulein Helena. Her note looks urgent enough to melt snow.\n\n"
        "HELENA\n"
        "Listen to Celeste's handwriting, Katarina: 'Ludvik Kral just brought an unmarked black-"
        "iron 1711 Prague Cipher Box into Palais Bruckner's east staging room ahead of two-ten, "
        "and Alois Gruber refused to log its vault key serial onto Geneva's docket.' Less than "
        "five hours until two-ten in the marble vestibule, and Oberrat Ernst Lindner stands on "
        "guard right beside that box."
    )

    beat_109 = {
        "turn_metadata": {
            "beat_id": 109,
            "scene_title": "The Night Before the Cipher",
            "location_id": "vienna_josefstadt_refuge",
            "in_world_timestamp": "2026-12-02T09:15:00Z",
            "in_world_day_label": "Wednesday, Dec 2, 2026 - 9:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "46 hours 23 minutes",
            "calendar_check": "Advances monotonically from Monday 10:52 across Tuesday's Vienna preparation and Tuesday 22:30 candlelight intimacy call through crisp HBO fade-to-black into Wednesday Dec 2, 2026 at 09:15 UTC; 24 hours 45 minutes remain to Thursday Dec 3 10:00 AM Conclave.",
            "why_cut_here": "Pays off Savannah's entire Tuesday battle (Hofmann withdrawing Marcel's $180k surety + Chatham County's merchant bridge bond saving Margot's building), delivers Act III's second earned consenting adult intimacy beat (50% non-graphic soft-erotic / 50% crisp HBO fade-to-black), and cuts directly into Wednesday dawn's black-iron Prague cipher alarm!",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel want one unguarded hour of mutual warmth after surviving Tuesday's home-front siege; Celeste wants Katarina and Helena alerted immediately to Kral's unlogged black-iron 1711 box.",
                    "what_if_they_fail": "If Gruber and Kral push the unmarked 1711 box past Geneva's chain of custody at 2:10 PM, Vienna controls the entire Conclave narrative.",
                    "why_now": "Only four hours and fifty-five minutes remain until Gruber's 2:10 PM vestibule session, and less than twenty-five hours remain until Thursday's 10:00 AM Conclave.",
                },
                "value_charge_flip": "transatlantic_relief: savannah_saved_and_hearts_anchored -> jarred_by_krals_unmarked_1711_black_iron_box",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (24h 45m to Dec 3 10:00 AM roll-call; 4h 55m to 2:10 PM Kral sitting), trg_vienna_eighth_peer_proxy_bond (140.78h / 168.0h), trg_lindner_kral_escort_ledger_parity (armed for 2:10 PM!).",
                "someone_behaves_badly": "Celeste pays Frau Ingrid Steiner's milkman ten euros to bypass Palais Bruckner's watchdogs, quietly signaling that even Geneva's observer now knows Josefstädter Strasse.",
            },
            "core_problem": "IS: Savannah survived Hofmann's twin attacks completely uncompelled, yet Gruber and Kral now refuse to log the black-iron 1711 Prague Cipher Box onto Geneva's chain-of-custody docket ahead of 2:10 PM; SHOULD: Katarina must bring Henrik Lindholm's verified Season 1 Beat 60 Hradcany impeachment scroll to Palais Bruckner's marble vestibule so Oberrat Lindner's trigger and Celeste's signet trap Kral in open daylight.",
            "pressure_and_dilemma": "Forcing Kral's black-iron box open in front of Geneva and Mathilde von Sternberg is the only way to stop a closed-door ambush, yet neither Katarina nor Celeste yet knows the devastating 1711 secret sleeping inside that iron latch.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Under 25 hours to Thursday 10:00 AM Conclave. Savannah's local merchant bridge bond blocked Zurich's building lien through Friday while endowments stay frozen.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "140.78h / 168.0h elapsed. Exception 2 probation succeeded in forcing Hofmann to cancel Marcel's $180k surety at Tuesday noon.",
                },
                {
                    "trigger_id": "trg_lindner_kral_escort_ledger_parity",
                    "status": "active_latent",
                    "targets": ["npc_ernst_lindner"],
                    "interaction_or_collision": "Kral moving an unlogged black-iron 1711 cipher box straight toward 2:10 PM vestibule staging primes Lindner's trigger for live collision in under five hours.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Dietrich Hofmann formally rescinded Marcel's $180,000 warehouse surety Tuesday noon under Beatrice's Exception 2 probation",
                        "Thirty Chatham County merchants posted a Georgia bridge bond saving Margot Beauchamp's Whitaker Archive building through Friday",
                    ],
                    "falsely_believes": ["Hofmann has run out of lawful Savannah moves ahead of Thursday morning"],
                    "hides": ["Quiet fierce longing wanting Vienna finished tomorrow so Katarina walks back across the bolted brass sill"],
                    "must_not_know": ["That Gruber and Kral are about to unveil a 1711 Concordat giving Hofmann legal grounds for a Dawn Release Demand tonight"],
                },
                "npc_ingrid_steiner": {
                    "knows": [
                        "Celeste used her milkman to deliver a morning note directly to Josefstädter Strasse",
                        "Helena and Katarina face their biggest Palais Bruckner session at 2:10 PM today",
                    ],
                    "falsely_believes": ["The Swiss woman is simply an allied bank regulator helping Lukas's friends"],
                    "hides": ["Wry amusement that her milkman earned ten easy euros before breakfast"],
                    "must_not_know": ["Vampires, blood-oaths, or immortal tribunals exist"],
                },
                "npc_helena": {
                    "knows": [
                        "Savannah held both Marcel's warehouse and Margot's archive building without compelling one mortal",
                        "Ludvik Kral moved an unmarked black-iron 1711 Prague Cipher Box into Palais Bruckner ahead of 2:10 PM",
                    ],
                    "falsely_believes": ["Exposing Kral's Beat 60 impeachment record at 2:10 PM will finish Prague's interference for good"],
                    "hides": ["Deep grateful warmth hearing how thirty ordinary Savannah neighbors rallied around Margot's building"],
                    "must_not_know": ["That Celeste de Montclair's own 1711 crimson seal waits inside that black-iron box"],
                },
            },
            "cause_and_effect": "Savannah defeats Hofmann's twin underwriting attacks and Katarina shares an unguarded consenting night with Gabriel -> Because Wednesday dawn brings Celeste's alarm over Ludvik Kral's unlogged black-iron 1711 Prague Cipher Box -> Katarina and Helena arm themselves with Henrik Lindholm's verified Season 1 Beat 60 Hradcany impeachment scroll and walk into Palais Bruckner's 2:10 PM vestibule showdown.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Boast loudly like an action hero or drown the call in dramatic panic.",
                    "original_chosen_reaction": "Deliver Savannah's hard-won Tuesday victories briskly like a craftsman checking off a timber list, then drop straight into warm, unhurried private intimacy beside the brass key.",
                    "new_light_reframe": "Balances grounded civic solidarity (thirty Chatham County merchants!) with authentic adult romance.",
                    "voice_fingerprint_check": "Steady, tender, unsentimental Southern baritone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing thirty ordinary Savannah merchants protect Margot's building warms something deep that three centuries of lonely survival never touched.",
                    "whole_life_pressure": "Four hours and fifty-five minutes until 2:10 PM; must verify Celeste carries Henrik Lindholm's official Beat 60 Hradcany impeachment scroll to the vestibule.",
                    "sensory_perceptions": {
                        "sight": "Celeste's sharp slanted ink across Geneva blue stationery.",
                        "hearing": "Ingrid Steiner's brisk slippers retreating down the attic timber stair.",
                        "touch_and_kinesthetics": "Cool morning air brushing the lingering warmth at her throat as she fastens her wool coat.",
                        "smell": "Snuffed beeswax candle, coffee, and winter coal smoke.",
                        "taste": "Clean frost.",
                    },
                    "triggered_memories": ["Standing on Tybee dock in Beat 60 watching Henrik Lindholm stamp permanent impeachment across Ludvik Kral's 1714 die."],
                    "emotions": {
                        "surface_emotion": "razor_awakened_clarity",
                        "hidden_underlying_emotion": "steady_anchored_devotion_ready_to_meet_kral_and_gruber_head_on",
                    },
                    "needs": ["Hand Celeste Henrik Lindholm's Beat 60 impeachment scroll before 2:10 PM", "Let Oberrat Lindner's trigger halt Kral's unlogged black-iron box in full public sight"],
                    "intentions": "Await player move advancing to Wednesday 2:10 PM inside Palais Bruckner's marble vestibule.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Joy over Margot and Marcel holding Savannah sharpens instantly into vigilant determination seeing Celeste's courier slip.",
                    "whole_life_pressure": "Twenty-four hours until Thursday's 10:00 AM Conclave; needs one last fresh pot of vervain before 2:10 PM.",
                    "sensory_perceptions": {
                        "sight": "Frost ferns branching thick across the dormer glass.",
                        "hearing": "Church bells down Josefstädter Strasse chiming nine-fifteen.",
                        "touch_and_kinesthetics": "Beat 1 sapphire brooch solid beneath her fingers as she pins her scarf.",
                        "smell": "Cold coal smoke and warm vervain steam.",
                        "taste": "Bitter herb tea.",
                    },
                    "triggered_memories": ["Thirty Savannah neighbors showing up when Bull Street and Bay Street stood on the line."],
                    "emotions": {
                        "surface_emotion": "bright_unyielding_resolve",
                        "hidden_underlying_emotion": "quiet_unease_wondering_how_celeste_found_ingrids_milkman",
                    },
                    "needs": ["Walk into Palais Bruckner's vestibule at 2:10 PM beside Katarina and Mathilde von Sternberg"],
                    "intentions": "Pack her conservation loupe, Marcel's German-silver dividers, and Margot's copies of Beat 60's Tybee record.",
                    "internal_monologue": "Thirty Chatham County merchants saved Margot's building without a scrap of magic. Now let us see what Ludvik Kral brought inside that black-iron box.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ludvik_kral",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Six centuries of venomous pride purr silently beside the black-iron 1711 box waiting for 2:10 PM.",
                    "whole_life_pressure": "Oberrat Ernst Lindner stands stiff as granite outside his staging door checking his brass custody watch.",
                    "sensory_perceptions": {
                        "sight": "Black-iron box etched faintly with Prague's vault serial HRAD-1711-IX-42.",
                        "hearing": "Alois Gruber's smooth leather soles approaching down the east corridor carrying the 1714 Imperial Crown Writ.",
                        "touch_and_kinesthetics": "Heavy iron custody cuffs cool over his pale wrists.",
                        "smell": "Iron oil, antique vellum, and old crimson wax.",
                        "taste": "Sharp metallic relish.",
                    },
                    "triggered_memories": ["Storing Celeste de Montclair's authentic 1711 crimson Concordat inside Hradcany's deepest iron drawer three centuries ago."],
                    "emotions": {
                        "surface_emotion": "silken_viper_composure",
                        "hidden_underlying_emotion": "ecstatic_anticipation_of_detonating_celestes_1711_secret_across_viennas_floor",
                    },
                    "needs": ["Step into the marble vestibule at 2:10 PM and open the 1711 Blood-Oath Concordat right in front of Celeste, Helena, and Katarina"],
                    "intentions": "Let Gruber drop the 1714 Crown Writ past Ernst Lindner's rail, knowing that even if Geneva forces public inspection, the authentic 1711 Concordat inside still blows Savannah's Advocate bond sky-high!",
                    "internal_monologue": "Let Katarina Petrova play all the procedural chess she wants at two-ten. Once that iron lid lifts in public or private, Celeste's 1711 crimson wax and Katarina's 1919 slip burn Helena's Eighth Seat to ash.",
                    "offscreen_activity": "Inside Palais Bruckner's east staging room, Arch-Prefect Ludvik Kral locks eyes with Director Alois Gruber as both review the 1714 Imperial Crown Emergency Writ and the black-iron 1711 Prague Cipher Box (serial HRAD-1711-IX-42) ahead of 2:10 PM.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_109_script},
        "player_handoff": {
            "active_dilemma": "Savannah won its Tuesday siege cleanly, yet Ludvik Kral just moved an unmarked black-iron 1711 Prague Cipher Box into Palais Bruckner ahead of Gruber's 2:10 PM vestibule sitting.",
            "prompt": "Advancing four hours and fifty-five minutes to Wednesday afternoon at 2:10 PM inside Palais Bruckner's vaulted marble vestibule beside Helena, Celeste, and Grafin Mathilde von Sternberg as Ludvik Kral steps brazenly toward Gruber's closed chamber carrying the black-iron box, how do you watch trg_lindner_kral_escort_ledger_parity collide live with Gruber's 1714 Imperial Crown Writ?",
        },
    }

    # =========================================================================
    # BEAT 110: Palais Bruckner Vestibule - The 1714 Crown Writ Collision (Live Trigger Collision #2)
    # =========================================================================
    move_110 = (
        "Advancing four hours and fifty-five minutes to Wednesday afternoon at 2:10 PM inside Palais "
        "Bruckner's vaulted marble vestibule beside Helena, Geneva Observer Celeste, and Grafin "
        "Mathilde von Sternberg, I keep Henrik Lindholm's certified Season One Tybee impeachment "
        "scroll ready inside my wool coat as Arch-Prefect Ludvik Kral steps brazenly past the "
        "escort chalk line carrying the unmarked black-iron 1711 Prague Cipher Box straight toward "
        "Director Alois Gruber's closed chamber. Standing calm and silent while trg_lindner_kral_escort_ledger_parity "
        "fires cleanly through Oberrat Ernst Lindner's own Imperial garrison honor, I watch Lindner "
        "bar Kral behind brass and roar the exact Prague vault-key serial aloud before Director "
        "Gruber sweeps down the marble stair brandishing his 1714 Imperial Crown Emergency Writ to "
        "trip Exception One."
    )

    beat_110_script = (
        "INT. PALAIS BRUCKNER - MARBLE VESTIBULE - DAY (WEDNESDAY, 2:10 PM)\n\n"
        "Snowlight pours across black-and-white marble tiles as Arch-Prefect Ludvik Kral strides "
        "ahead of his escort line cradling an unmarked black-iron box straight toward Director "
        "Alois Gruber's carved chamber doors without stopping at Geneva's chain-of-custody table. "
        "Instantly, Oberrat Ernst Lindner steps squarely across Kral's path and slams his heavy "
        "brass marshal's baton horizontal across the marble rail! "
        + sc(
            "N",
            "rule_or_effect",
            "trg_lindner_kral_escort_ledger_parity",
            100,
            {
                "activation_status": "firing",
                "intensity_level": "live_collision_with_grubers_1714_imperial_crown_writ_tripping_exception_1",
            },
            "trg_lindner_kral_escort_ledger_parity fired live halting Kral and announcing vault serial HRAD-1711-IX-42 before Gruber tripped Exception 1 with the 1714 Crown Writ",
            trigger_id="trg_lindner_kral_escort_ledger_parity",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_ernst_lindner",
            50,
            {
                "location": "vienna_palais_bruckner_vestibule",
                "emotional": "crisp_unyielding_protocol_pride -> conflicted_garrison_freeze_under_1714_writ",
                "knowledge_gained": "kral_attempted_unlogged_cipher_transfer_and_gruber_invoked_1714_crown_writ_signed_by_kral",
            },
            "Oberrat Ernst Lindner barred Kral and announced HRAD-1711-IX-42 aloud before freezing sharply when Gruber tripped Exception 1",
        )
        + "\n\nLINDNER\n"
        "Halt on the marble line, prisoner! Nobody carries an unlogged Bohemian strongbox past "
        "my brass rail into closed session! Let the Hofburg vestibule bell-record log Prague "
        "vault-key serial HRAD-1711-IX-42 aloud right now! Not one millimeter further until "
        "Geneva Observer Celeste de Montclair countersigns the custody slip!\n\n"
        "STERNBERG\n"
        "Well done, Oberrat Lindner! Hear that vault serial, Alois? HRAD-1711-IX-42 belongs "
        "open on Geneva's marble table, not smuggled behind your mahogany doors twenty hours "
        "before Thursday's vote!\n\n"
        "CELESTE\n"
        "HRAD-1711-IX-42? Hold that iron lid shut, Marshal! Prague's 1711 vault registry was "
        "sealed jointly under Geneva-Vienna treaty!\n\n"
        "Director Alois Gruber glides smoothly down the marble stair without breaking stride. "
        "Unrolling a heavy black-bordered imperial scroll sealed in fresh crimson wax, he holds "
        "the signature block straight beneath Ernst Lindner's rigid gaze, tripping Exception One "
        "dead on the beat. "
        + sc(
            "W",
            "object",
            "obj_1714_imperial_crown_writ",
            75,
            {
                "spatial_location": "vienna_palais_bruckner_vestibule_lectern",
                "physical_condition": "1714_imperial_crown_emergency_writ_countersigned_by_ludvik_kral_as_sitting_arch_prefect",
                "ownership_possession": "invoked_by_director_alois_gruber_to_freeze_lindner",
            },
            "Director Alois Gruber invoked the 1714 Imperial Crown Emergency Writ countersigned by Ludvik Kral, tripping Exception 1 of Lindner's trigger",
        )
        + "\n\nGRUBER\n"
        "Lower your baton immediately, Oberrat Lindner. Read the crimson seal before your eyes: "
        "the 1714 Imperial Crown Emergency Writ, lawfully countersigned by Sitting Prague High "
        "Seat Arch-Prefect Ludvik Kral! Under Austrian garrison statute, a 1714 Crown Writ "
        "suspends vestibule bell-records and transfers HRAD-1711-IX-42 directly into my custody!\n\n"
        "Lindner's stiff brass baton dips three rigid inches under Habsburg military deference, "
        "his eyes locked hard onto the imperial crest as Ludvik Kral's cold smile widens behind "
        "his cuffs and his gloved thumb flicks the black-iron latch loose.\n\n"
        "KRAL\n"
        "Step aside, Marshal, and look closely, Celeste de Montclair. Twenty hours until Thursday "
        "roll-call, and Prague's oldest seal is about to greet you in Vienna.\n\n"
        "HELENA\n"
        "Wait one second, Director Gruber! Read that signature line beneath your thumb again, "
        "because Senior Assessor Henrik Lindholm already stripped Ludvik Kral of that title on "
        "Tybee stone! Katarina, give Celeste the Hradcany scroll right now!"
    )

    beat_110 = {
        "turn_metadata": {
            "beat_id": 110,
            "scene_title": "The 1714 Crown Writ Collision",
            "location_id": "vienna_palais_bruckner_vestibule",
            "in_world_timestamp": "2026-12-02T14:10:00Z",
            "in_world_day_label": "Wednesday, Dec 2, 2026 - 2:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 55 minutes",
            "calendar_check": "Advances monotonically +4h 55m from Beat 109 (09:15 -> 14:10 UTC, Wednesday Dec 2, 2026); 19 hours 50 minutes remain to Thursday Dec 3 10:00 AM Conclave.",
            "why_cut_here": "Live Trigger Collision #2! trg_lindner_kral_escort_ledger_parity fires cleanly halting Kral and roaring serial HRAD-1711-IX-42 onto the vestibule record, Gruber trips Exception 1 with his 1714 Imperial Crown Writ signed by Kral as 'Sitting Arch-Prefect', freezing Lindner's baton right as Helena and Katarina spot the fatal Season 1 Beat 60 impeachment flaw!",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gruber and Kral want to override Lindner via the 1714 Crown Writ and control the black-iron box; Katarina, Helena, and Celeste want Lindner's trigger cleanly released and the box opened strictly under Geneva custody.",
                    "what_if_they_fail": "Lindner yields to Exception 1, letting Gruber lock HRAD-1711-IX-42 inside his private chamber to ambush Thursday's roll-call.",
                    "why_now": "Kral's gloved thumb is literally on the black-iron latch with less than twenty hours to Thursday's Conclave.",
                },
                "value_charge_flip": "vestibule_control: lindner_bars_kral -> frozen_by_1714_crown_writ_exception_1_waiting_for_beat_60_impeachment_counter",
                "active_opposition_and_clock": "trg_lindner_kral_escort_ledger_parity (FIRING LIVE & BLOCKED BY EXCEPTION 1!), trg_vienna_directorate_audit_summons (19h 50m to Dec 3 10:00 AM), trg_vienna_eighth_peer_proxy_bond (145.70h / 168.0h).",
                "someone_behaves_badly": "Ludvik Kral smirks openly through Austrian escort cuffs calling Celeste out by name the second Lindner's brass baton dips.",
            },
            "core_problem": "IS: Gruber just tripped Exception 1 of Lindner's trigger by claiming Ludvik Kral is still a 'Sitting High Seat Arch-Prefect' under the 1714 Crown Writ; SHOULD: Katarina hands Celeste Henrik Lindholm's verified Season 1 Beat 60 Tybee impeachment scroll so Celeste triggers Exception 2 cleanly, dissolving Lindner's trigger and forcing the black-iron box onto Geneva's public marble table.",
            "pressure_and_dilemma": "Beating Gruber's 1714 Crown Writ legally with Season 1's Hradcany impeachment proof saves procedural integrity, yet Celeste's chilled reaction to serial `HRAD-1711-IX-42` warns that forcing the iron box open in public is about to unleash a nightmare nobody in Savannah predicted.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Under 20 hours to Conclave roll-call. Gruber attempts to smuggle Prague cipher HRAD-1711-IX-42 out of Geneva sight under a 1714 Crown Writ.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "145.70h / 168.0h elapsed. Safe-Conduct forbids armed seizure of the box, making lawful Geneva custody parity the decisive weapon.",
                },
                {
                    "trigger_id": "trg_lindner_kral_escort_ledger_parity",
                    "status": "blocked_by_exception",
                    "targets": ["npc_ernst_lindner"],
                    "interaction_or_collision": "Fired live halting Kral and announcing HRAD-1711-IX-42 aloud, then hit Exception 1 when Gruber flashed the 1714 Crown Writ countersigned by Kral.",
                },
            ],
            "who_knows_what": {
                "npc_ernst_lindner": {
                    "knows": [
                        "Kral carried Prague box serial HRAD-1711-IX-42 without Geneva's signature",
                        "Gruber invoked a 1714 Imperial Crown Emergency Writ bearing Ludvik Kral's countersignature as Sitting Arch-Prefect",
                    ],
                    "falsely_believes": ["Ludvik Kral still retains technical High Seat signatory standing despite his remand cuffs"],
                    "hides": ["Sharp garrison discomfort bowing to a cuffed Bohemian prisoner's wet crimson signature"],
                    "must_not_know": ["That Celeste tapping her silver signet in sixty seconds will dissolve trg_lindner_kral_escort_ledger_parity cleanly to zero"],
                },
                "npc_celeste": {
                    "knows": [
                        "The exact Prague vault-key serial inside Kral's box is HRAD-1711-IX-42",
                        "Gruber is trying to hide HRAD-1711-IX-42 behind a forged sitting-Arch-Prefect writ",
                    ],
                    "falsely_believes": ["She still has a slim chance HRAD-1711-IX-42 only contains Prague's old boundary ledger rather than her personal 1711 crimson seal"],
                    "hides": ["Ice-cold shock recognizing serial HRAD-1711-IX-42 straight out of her own three-hundred-year memory"],
                    "must_not_know": ["That Katarina coded Celeste's exact silver signet double-tap as Lindner's Exception 2 release switch"],
                },
            },
            "cause_and_effect": "Kral attempts to slip unmarked Prague box HRAD-1711-IX-42 past Geneva -> Because trg_lindner_kral_escort_ledger_parity fires live before Gruber trips Exception 1 with a 1714 Crown Writ signed by impeached Kral -> Helena and Katarina move instantly to arm Celeste with Henrik Lindholm's Season 1 Beat 60 impeachment scroll and dissolve Lindner's trigger cleanly in Beat 111.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Confess her 1711 secret immediately in a panic.",
                    "original_chosen_reaction": "Snap straight into arctic Geneva Observer authority the instant she hears serial HRAD-1711-IX-42, hiding her private dread behind razor procedural demand.",
                    "new_light_reframe": "Makes Beat 111's public unveiling of her 1711 crimson seal doubly devastating.",
                    "voice_fingerprint_check": "Icy, regal, unflinching Geneva high-court envoy.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Catching Celeste's split-second chill at the exact serial 'HRAD-1711-IX-42' warns her instantly that Prague's iron box cuts deeper than 1712.",
                    "whole_life_pressure": "Seconds until Kral lifts the iron lid; must hand Celeste Lindholm's verified Beat 60 impeachment scroll right now.",
                    "sensory_perceptions": {
                        "sight": "Lindner's brass baton dipping three inches as Kral's thumb hooks the black-iron latch.",
                        "hearing": "Celeste's sharp intake of frost hearing HRAD-1711-IX-42.",
                        "touch_and_kinesthetics": "Crisp Geneva-waxed Beat 60 impeachment scroll sliding warm out of her wool pocket.",
                        "smell": "Cold stone, old iron oil, and winter air.",
                        "taste": "Sharp mineral tension.",
                    },
                    "triggered_memories": ["Standing bloodied beside Gabriel and Celeste on Tybee dock as Henrik Lindholm impeached Ludvik Kral forever in Beat 60."],
                    "emotions": {
                        "surface_emotion": "ice_clear_surgical_speed",
                        "hidden_underlying_emotion": "sharp_foreboding_reading_celestes_sudden_pallor_over_hrad_1711_ix_42",
                    },
                    "needs": ["Put Beat 60's verified Hradcany impeachment scroll into Celeste's hand and trigger Exception 2 cleanly on Ernst Lindner"],
                    "intentions": "Await player move unveiling Beat 60's impeachment scroll and releasing Ernst Lindner cleanly.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ernst_lindner",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Exception 1's Habsburg garrison deference locks directly against his instinctive disgust at Ludvik Kral's smirking face.",
                    "whole_life_pressure": "Wait one heartbeat more and Kral opens that box outside Geneva's custody log.",
                    "sensory_perceptions": {
                        "sight": "Wet crimson ink shimmering on Gruber's 1714 Imperial Crown Writ.",
                        "hearing": "Helena shouting Henrik Lindholm's name across the marble hall.",
                        "touch_and_kinesthetics": "Heavy brass baton straining downward in his stiff white-gloved grip.",
                        "smell": "Fresh wax and cold marble.",
                        "taste": "Bitter metallic discipline.",
                    },
                    "triggered_memories": ["Being taught at Vienna's garrison academy that a lawful imperial signature overrides every personal instinct."],
                    "emotions": {
                        "surface_emotion": "rigid_conflicted_obedience",
                        "hidden_underlying_emotion": "silent_fury_wishing_someone_would_prove_that_bohemian_signature_void",
                    },
                    "needs": ["Verify immediately whether Ludvik Kral still lawfully holds the title of Sitting Prague Arch-Prefect"],
                    "intentions": "Hold half a breath while Geneva Observer Celeste steps up to his marble lectern.",
                    "internal_monologue": "If Geneva proves this Bohemian fox was impeached on Tybee stone, his crimson signature is worthless paper, and my baton goes right back across his chest.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_dietrich_hofmann",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Patience of two and a half centuries settles serenely over Forsyth Square waiting for Gruber's encrypted midnight signal from Vienna.",
                    "whole_life_pressure": "9:10 AM Wednesday in Savannah: sitting calmly in his rented bay window watching Gabriel walk down Forsyth steps beside Marcel.",
                    "sensory_perceptions": {
                        "sight": "Bright Georgia winter morning gleaming off Forsyth Park fountain.",
                        "hearing": "Encrypted Austrian courier terminal humming softly in standby mode on his mahogany desk.",
                        "touch_and_kinesthetics": "Freshly drafted Savannah Dawn Release Demand folded neatly inside his breast pocket.",
                        "smell": "Toasted almond pastry and Viennese roast.",
                        "taste": "Smooth black coffee.",
                    },
                    "triggered_memories": ["Director Alois Gruber quietly briefing him before Savannah on the secret 1711 Concordat clause linking Katarina's 1919 slip to Safe-Conduct voidance."],
                    "emotions": {
                        "surface_emotion": "serene_patient_anticipation",
                        "hidden_underlying_emotion": "velvet_relish_waiting_for_grubers_code_word_to_serve_beatrice_moreau_tonight",
                    },
                    "needs": ["Receive Gruber's confirmation that HRAD-1711-IX-42 is open on Vienna's record, then serve his Dawn Release Demand straight on Beatrice Moreau"],
                    "intentions": "Wait calmly beside his encrypted terminal for Vienna's signal.",
                    "internal_monologue": "Enjoy your Tuesday bridge bond, Mister Gabriel. The instant Alois opens HRAD-1711-IX-42 in Vienna, Frau Petrova's 1919 slip hands me back my passport and four hundred million francs before Thursday dawn.",
                    "offscreen_activity": "In his bay-window flat overlooking Forsyth Square, Dr. Dietrich Hofmann keeps his pre-drafted Dawn Release Demand ready beside his encrypted terminal, awaiting Director Gruber's confirmation that HRAD-1711-IX-42 has detonated in Vienna.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_110_script},
        "player_handoff": {
            "active_dilemma": "Gruber tripped Exception 1 of Lindner's trigger using Ludvik Kral's 1714 Crown Writ signature, freezing Lindner's baton right as Kral hooks the black-iron latch of HRAD-1711-IX-42.",
            "prompt": "Striking cleanly eighteen minutes later at Wednesday 2:28 PM inside Palais Bruckner's marble vestibule by sliding Henrik Lindholm's Season One Beat 60 Hradcany impeachment scroll into Celeste's gloved hand so she taps her silver signet twice citing 'Article Seven, Hradcany Remand Record', how do you dissolve Ernst Lindner's trigger cleanly and face the bombshell waiting inside HRAD-1711-IX-42?",
        },
    }

    # =========================================================================
    # BEAT 111: Palais Bruckner Vestibule - The Chipped Die of Hradcany
    #           (Season 1 Beat 60 Payoff + Clean Release + 1711 Concordat Bombshell!)
    # =========================================================================
    move_111 = (
        "Striking cleanly eighteen minutes later at Wednesday afternoon 2:28 PM inside Palais "
        "Bruckner's marble vestibule while every peer watches, I slide Senior Assessor Henrik "
        "Lindholm's Geneva-sealed Season One Tybee judgment straight into Celeste's gloved hand, "
        "exposing before Oberrat Ernst Lindner and Grafin Mathilde von Sternberg that Ludvik "
        "Kral's Prague Arch-Prefect title was permanently impeached and stripped for forging the "
        "0.42mm chipped 1714 Hradcany exchequer die, rendering Gruber's 1714 Imperial Crown Writ "
        "null on arrival. Signaling Celeste calmly to tap her silver Geneva signet twice against "
        "the marble lectern and speak 'Article Seven, Hradcany Remand Record' to dissolve "
        "trg_lindner_kral_escort_ledger_parity cleanly to zero, I hold my ground beside Helena as "
        "an uncompelled Ernst Lindner locks Kral to the public reading table and forces black-iron "
        "box HRAD-1711-IX-42 open in full daylight."
    )

    beat_111_script = (
        "INT. PALAIS BRUCKNER - MARBLE VESTIBULE - DAY (WEDNESDAY, 2:28 PM)\n\n"
        "Celeste sweeps Henrik Lindholm's crimson-ribboned Tybee judgment straight across Ernst "
        "Lindner's marble lectern, strikes her heavy silver Geneva signet ring twice sharply "
        "against cold stone, and fixes clear alpine eyes straight onto the Austrian marshal. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_lindner_kral_escort_ledger_parity",
            100,
            {
                "activation_status": "blocked_by_exception -> expired",
                "intensity_level": "clean_exception_2_dissolution_zero_residue",
            },
            "Celeste tapped her silver Geneva signet twice citing 'Article Seven, Hradcany Remand Record', dissolving trg_lindner_kral_escort_ledger_parity cleanly to zero via Exception 2",
            trigger_id="trg_lindner_kral_escort_ledger_parity",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_ernst_lindner",
            50,
            {
                "emotional": "conflicted_garrison_freeze_under_1714_writ -> clear_eyed_uncompelled_garrison_wrath",
                "psychological_defense": "compulsion_dissolved_cleanly_zero_residue_austrian_honor_intact",
            },
            "Uncompelled Oberrat Ernst Lindner verified Kral's Beat 60 Hradcany impeachment and forced HRAD-1711-IX-42 onto Geneva's public table",
        )
        + "\n\nCELESTE\n"
        "'Article Seven, Hradcany Remand Record!' Inspect Senior Assessor Henrik Lindholm's "
        "Geneva High Seat judgment from Tybee Island, Oberrat Lindner: Ludvik Kral was "
        "permanently impeached and stripped of Arch-Prefect office for forging the zero-point-"
        "forty-two-millimeter chipped 1714 Hradcany exchequer die! An impeached prisoner cannot "
        "countersign an Imperial Crown Emergency Writ!\n\n"
        "Every trace of artificial tension clears cleanly out of Ernst Lindner's shoulders as his "
        "mind stands 100% free and uncompelled. Reading Lindholm's wax impeachment crest with "
        "clipped Austrian wrath, Lindner snaps his brass baton straight down onto Kral's wrist "
        "chain, locks the prisoner hard to the public marble table, and throws the black-iron "
        "lid of HRAD-1711-IX-42 wide open before Geneva and House Sternberg!\n\n"
        "LINDNER\n"
        "A disgraced forger's signature passed off on an Austrian garrison officer! Your 1714 "
        "Crown Writ is void wastepaper, Director Gruber! Serial HRAD-1711-IX-42 opens right here "
        "on public Geneva record!\n\n"
        "Even chained flat to the public table, Ludvik Kral throws his head back in chilling, "
        "unhurried aristocratic laughter. Director Alois Gruber does not blink as he lifts a "
        "heavy vellum deed bearing three authentic crimson wax seals out of the open black-iron "
        "box, turning the third seal straight toward Celeste's suddenly pale face. "
        + sc(
            "W",
            "object",
            "obj_1711_blood_oath_concordat",
            100,
            {
                "spatial_location": "vienna_palais_bruckner_vestibule_public_table",
                "physical_condition": "authentic_1711_prague_vienna_concordat_bearing_gruber_bouchard_and_celeste_de_montclair_seals",
                "ownership_possession": "entered_onto_public_geneva_record_exposing_1919_advocate_forfeiture_switch",
            },
            "Public opening of HRAD-1711-IX-42 unveiled the authentic 1711 Concordat bearing Celeste de Montclair's crimson seal and the hidden 1919 Advocate forfeiture trap",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            75,
            {
                "emotional": "tart_unsentimental_brokerage -> stunned_pale_unmasked_dread",
                "knowledge_gained": "gruber_and_kral_weaponized_her_authentic_1711_concordat_against_katarinas_1919_slip_and_helenas_eighth_seat",
            },
            "Celeste's concealed 1711 crimson seal was unveiled publicly in front of Helena, Katarina, and Mathilde von Sternberg",
        )
        + "\n\nKRAL\n"
        "Bravo, Marshal, put it straight on public record! Read your own youthful 1711 crimson "
        "wax seal aloud before House Sternberg, Celeste de Montclair! You co-signed the 1711 "
        "Prague-Vienna Blood-Oath Concordat right beside Alois Gruber and Clarisse Bouchard!\n\n"
        "GRUBER\n"
        "And read Clause Nine aloud for tomorrow's ten o'clock roll-call, Grafin von Sternberg: "
        "'Should any sworn Legal Advocate co-appearing beside Clarisse Bouchard's Eighth Peer "
        "hold an unredeemed Haus Bruckner credit voucher at Conclave bell, Savannah's Eighth Seat "
        "forfeits automatically to Haus Bruckner and Safe-Conduct Surety voids on the stroke.' "
        "Your October 1919 New Orleans credit slip just stripped Helena Bouchard's chair, Frau "
        "Petrova. I am cabling Dietrich Hofmann in Savannah right now."
    )

    beat_111 = {
        "turn_metadata": {
            "beat_id": 111,
            "scene_title": "The Chipped Die of Hradcany",
            "location_id": "vienna_palais_bruckner_vestibule",
            "in_world_timestamp": "2026-12-02T14:28:00Z",
            "in_world_day_label": "Wednesday, Dec 2, 2026 - 2:28 PM",
        },
        "author_simulation": {
            "time_step_duration": "18 minutes",
            "calendar_check": "Advances monotonically +18m from Beat 110 (14:10 -> 14:28 UTC, Wednesday Dec 2, 2026); 19 hours 32 minutes remain to Thursday Dec 3 10:00 AM Conclave.",
            "why_cut_here": "Delivers Season 2 Act III's shattering double payoff: Season 1 Beat 60's 0.42mm chipped Hradcany die destroys Gruber's 1714 Crown Writ and cleanly dissolves trg_lindner_kral_escort_ledger_parity via Exception 2, ONLY for the public opening of HRAD-1711-IX-42 to detonate the authentic 1711 Blood-Oath Concordat bearing Celeste's crimson seal and turning Katarina's 1919 New Orleans slip into a ticking forfeiture bomb under Helena's Eighth Seat and Beatrice's Savannah escrow!",
            "dramaturgy_pulse": {
                "beat_function": "all_is_lost",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Celeste want HRAD-1711-IX-42 forced onto public Geneva record; Gruber and Kral want Clause Nine's authentic 1711 Concordat entered openly to trap Helena's seat through Katarina's 1919 slip.",
                    "what_if_they_fail": "At 10:00 AM Thursday roll-call, Katarina's unredeemed 1919 Haus Bruckner slip automatically strips Helena's Eighth Seat AND voids Beatrice Moreau's 400M franc Savannah Safe-Conduct Surety!",
                    "why_now": "Winning the procedural fight in Beat 111 actually entered Clause Nine cleanly onto Geneva's own binding record with nineteen and a half hours left!",
                },
                "value_charge_flip": "procedural_victory: beat_60_destroys_1714_writ -> catastrophic_1711_concordat_detonates_via_1919_slip",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (19h 32m to Dec 3 10:00 AM roll-call - Clause Nine forfeiture armed!), trg_vienna_eighth_peer_proxy_bond (146.00h / 168.0h - Gruber cabling Hofmann to demand Dawn Release of 400M francs & passport!), trg_lindner_kral_escort_ledger_parity (EXPIRED EXPLICITLY via Exception 2!).",
                "someone_behaves_badly": "Ludvik Kral laughs openly while chained flat to the marble table, savoring the exact second Celeste's three-hundred-year secret hits Helena and Katarina like a cannonball.",
            },
            "core_problem": "IS: Winning the vestibule battle lawfully opened HRAD-1711-IX-42 onto public Geneva record, unveiling Celeste's authentic 1711 crimson seal and Clause Nine turning Katarina's unredeemed 1919 New Orleans credit slip into an automatic forfeiture switch against Helena's Eighth Seat and Savannah's Safe-Conduct escrow; SHOULD: Katarina, Helena, and an unmasked Celeste must find the hidden redemption mechanism inside Clause Nine tonight before Thursday 10:00 AM while Gabriel and Beatrice hold off Dietrich Hofmann's Dawn Release Demand in Savannah.",
            "pressure_and_dilemma": "Katarina's own 1919 past and her co-bound Advocate loyalty to Helena have just been weaponized into a legal bomb against Helena's Eighth Seat — forcing the ultimate test of whether they fracture back into survivalism or hold together into Thursday's Conclave.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Clause Nine of the authentic 1711 Concordat now binds Thursday 10:00 AM roll-call: Katarina's unredeemed 1919 slip forfeits Helena's Eighth Seat unless legally redeemed before bell.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "146.00h / 168.0h elapsed. Gruber cables Dietrich Hofmann immediately to invoke Clause Nine and demand Dawn Release of his passport and 400M francs from Beatrice's Savannah safe at 4:00 AM EST / 10:00 AM Vienna!",
                },
                {
                    "trigger_id": "trg_lindner_kral_escort_ledger_parity",
                    "status": "expired_explicitly",
                    "targets": ["npc_ernst_lindner"],
                    "interaction_or_collision": "Dissolved cleanly to zero via Exception 2 when Celeste tapped her silver signet twice citing 'Article Seven, Hradcany Remand Record'; uncompelled Ernst Lindner voided Gruber's 1714 Crown Writ on his own Austrian honor.",
                },
            ],
            "who_knows_what": {
                "npc_ernst_lindner": {
                    "knows": [
                        "Henrik Lindholm permanently impeached Ludvik Kral on Tybee Island over the 0.42mm chipped 1714 die",
                        "He voided Gruber's 1714 Crown Writ cleanly and opened HRAD-1711-IX-42 onto public Geneva record",
                    ],
                    "falsely_believes": ["His principled vestibule stand was 100% unassisted Austrian military duty"],
                    "hides": ["Quiet grim shock seeing even Geneva's icy observer turn pale at the 1711 crimson seal"],
                    "must_not_know": ["That Katarina ever planted or dissolved trg_lindner_kral_escort_ledger_parity on him"],
                },
                "npc_celeste": {
                    "knows": [
                        "Her authentic 1711 crimson wax seal on the Prague-Vienna Blood-Oath Concordat is now public Geneva record",
                        "Gruber is cabling Dietrich Hofmann in Savannah to invoke Clause Nine for a Dawn Release Demand",
                    ],
                    "falsely_believes": ["Katarina and Helena will now cast her out permanently for concealing the 1711 dead-man's switch"],
                    "hides": ["Raw three-century remorse watching Clarisse Bouchard's granddaughter stare at her 1711 wax"],
                    "must_not_know": ["That Helena's conservation eye already spotted a hairline redemption footnote on the verso of Clause Nine"],
                },
                "npc_alois_gruber": {
                    "knows": [
                        "Clause Nine of the authentic 1711 Concordat is now irrevocably entered onto public Geneva record",
                        "Dietrich Hofmann is receiving his midnight cable right now to serve a Dawn Release Demand on Beatrice Moreau",
                    ],
                    "falsely_believes": ["Katarina cannot possibly redeem a 1919 Haus Bruckner credit voucher in nineteen hours while her Savannah allies sit under frozen underwriting"],
                    "hides": ["Cold grandmaster satisfaction knowing even losing Ernst Lindner's vestibule fight delivered his fatal blow straight onto Geneva's own docket"],
                    "must_not_know": ["That Clause Nine's redemption clause matches original Haus Bruckner signatory collateral sitting right inside Beatrice Moreau's Savannah iron safe"],
                },
            },
            "cause_and_effect": "Katarina and Celeste deploy Henrik Lindholm's Season 1 Beat 60 impeachment scroll to dissolve trg_lindner_kral_escort_ledger_parity cleanly and force HRAD-1711-IX-42 open -> Because the open black-iron box reveals Celeste's authentic 1711 Concordat Clause Nine weaponizing Katarina's 1919 New Orleans slip against Helena's Eighth Seat and Beatrice's 400M franc Savannah escrow -> All surviving players converge on Josefstädter Strasse tonight for the Act III Cliffhanger eleven hours before Thursday's 10:00 AM Conclave.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Curse Lindner for betraying him and panic over the voided 1714 writ.",
                    "original_chosen_reaction": "Turn losing the vestibule battle into instant checkmate by lifting the authentic 1711 Concordat calmly out of the publicly opened box and cabling Hofmann in Savannah without raising his voice.",
                    "new_light_reframe": "Delivers a jaw-dropping HBO 'victory that springs the real trap' reversal connecting 1711, 1790, 1919, and Season 1 Beat 60 seamlessly.",
                    "voice_fingerprint_check": "Glacial, surgical, grandmaster Viennese banker.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seeing her own 1919 New Orleans credit slip wired directly to strip Helena's Eighth Seat hits harder than any silver blade on Tybee stone.",
                    "whole_life_pressure": "Nineteen hours until Thursday 10:00 AM Conclave; Hofmann will hit Beatrice Moreau's Savannah chambers within hours.",
                    "sensory_perceptions": {
                        "sight": "Three dark crimson 1711 wax seals gleaming on ancient vellum while Celeste stands white as snow beside the lectern.",
                        "hearing": "Ludvik Kral's cold aristocratic laughter echoing off marble vaults.",
                        "touch_and_kinesthetics": "Permanent silver palm scar pulsing faintly as Helena grips her wool forearm steadily instead of pulling away.",
                        "smell": "Aged vellum, iron oil, and cold snow.",
                        "taste": "Bitter iron shock.",
                    },
                    "triggered_memories": ["Signing that October 1919 Haus Bruckner credit voucher in New Orleans after slipping her unburned letter under Gabriel's door."],
                    "emotions": {
                        "surface_emotion": "ice_stilled_reckoning",
                        "hidden_underlying_emotion": "fierce_refusal_to_let_1919_destroy_helena_or_send_dietrich_hofmann_walking_free_in_savannah",
                    },
                    "needs": ["Confront Celeste fully tonight at Josefstädter Strasse", "Examine every word of Clause Nine's redemption paragraph with Helena and coordinate with Beatrice and Gabriel across the Atlantic"],
                    "intentions": "Await player move advancing to Wednesday night 10:45 PM inside Josefstädter Strasse for the Act III Cliffhanger.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Even stunned by Celeste's 1711 wax seal, her trained restorer's eye automatically caught three cramped lines of faded Latin redemption ink along Clause Nine's bottom fold.",
                    "whole_life_pressure": "Nineteen hours to Thursday roll-call; refuses to let Katarina bolt into guilt or solo sacrifice tonight.",
                    "sensory_perceptions": {
                        "sight": "Faded 1711 Latin marginalia tucked neatly beneath Clarisse Bouchard's signature fold.",
                        "hearing": "Gruber briskly instructing a clerk to cable Dietrich Hofmann in Savannah.",
                        "touch_and_kinesthetics": "Warm wool of Katarina's sleeve steady beneath her firm hand.",
                        "smell": "Old vellum and cold marble.",
                        "taste": "Dry winter chill.",
                    },
                    "triggered_memories": ["Refusing Katarina's solo substitution draft on Bull Street in Beat 91."],
                    "emotions": {
                        "surface_emotion": "fierce_unshaken_steadiness",
                        "hidden_underlying_emotion": "sharp_electric_focus_locked_onto_that_three_line_redemption_clause_under_clause_nine",
                    },
                    "needs": ["Copy Clause Nine's full verso text onto Geneva's verified facsimile and drag Celeste straight back to Josefstädter Strasse tonight for total honesty"],
                    "intentions": "Demand Celeste's official certified photograph of the 1711 Concordat before leaving the vestibule.",
                    "internal_monologue": "Gruber read the top of Clause Nine loud, not the three cramped redemption lines Clarisse Bouchard added at the bottom margin. Hold steady, Katarina; we are not done yet.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Judicial alarm flares instantly as Dietrich Hofmann walks calmly into River Street Exchange at Savannah afternoon carrying Director Gruber's freshly decoded Vienna cable.",
                    "whole_life_pressure": "Wednesday afternoon in Savannah: Hofmann just served a formal Dawn Release Demand claiming Clause Nine voids Safe-Conduct Escrow at 4:00 AM EST (10:00 AM Vienna time) tomorrow!",
                    "sensory_perceptions": {
                        "sight": "Dietrich Hofmann's crisp Dawn Release Demand resting beside her brass chambers bell.",
                        "hearing": "Gabriel's boots striding rapidly down the oak corridor behind Lukas Steiner and Marcel.",
                        "touch_and_kinesthetics": "Cold steel combination dial of her courtroom safe holding Hofmann's passport and 400M francs.",
                        "smell": "Polished mahogany and Savannah river rain.",
                        "taste": "Sharp bitter espresso.",
                    },
                    "triggered_memories": ["Signing the 1790 Article Twelve Safe-Conduct Escrow Bond in Beat 93 knowing Vienna never stops at one trap."],
                    "emotions": {
                        "surface_emotion": "granite_magisterial_defiance",
                        "hidden_underlying_emotion": "razor_urgency_needing_katarina_and_helena_on_the_encrypted_bridge_immediately",
                    },
                    "needs": ["Connect immediately to Vienna tonight so both fronts see how Clause Nine's redemption collateral connects straight into her steel safe"],
                    "intentions": "Summon Gabriel, Marcel, Margot Beauchamp, and Lukas Steiner around her encrypted transatlantic bridge for 5:45 PM EST / 10:45 PM Vienna.",
                    "internal_monologue": "Dietrich Hofmann thinks a three-hundred-year Prague switch lets him walk out of my courtroom safe with four hundred million francs at four in the morning. Not before Katarina Petrova and I read every syllable of Clause Nine.",
                    "offscreen_activity": "In Savannah's River Street Exchange chambers, Dr. Dietrich Hofmann serves Magistrate Beatrice Moreau with a formal Dawn Release Demand citing 1711 Concordat Clause Nine to free his passport and 400M francs at 4:00 AM EST (10:00 AM Vienna), prompting Beatrice and Gabriel to open an emergency transatlantic war-council bridge.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_111_script},
        "player_handoff": {
            "active_dilemma": "Season 1 Beat 60 freed Ernst Lindner cleanly and exposed HRAD-1711-IX-42, yet Clause Nine of Celeste's authentic 1711 Concordat turns your unredeemed 1919 New Orleans credit slip into an automatic forfeiture switch against Helena's Eighth Seat and Beatrice's Savannah escrow at 10:00 AM tomorrow.",
            "prompt": "Advancing eight hours and seventeen minutes to Wednesday night at 10:45 PM inside Frau Ingrid Steiner's storm-lashed Josefstädter Strasse attic eleven hours before Thursday's Dec 3 Winter Conclave, with an unmasked Celeste, sovereign Helena holding her loupe over Clause Nine's redemption margin, and Gabriel and Beatrice breaking in live from Savannah over Hofmann's Dawn Release Demand, how do you lock every irreversible stake in place for the Season 2 Act III Cliffhanger?",
        },
    }

    # =========================================================================
    # BEAT 112: Josefstädter Strasse Attic - Eve of the December Third Conclave
    #           (Season 2 Act III Cliffhanger -> Launches Chunk 10 Season 2 Finale!)
    # =========================================================================
    move_112 = (
        "Advancing eight hours and seventeen minutes to Wednesday night at 10:45 PM inside Frau "
        "Ingrid Steiner's snow-lashed Josefstädter Strasse attic eleven hours and fifteen minutes "
        "before Vienna's December third Winter Conclave gavels open at ten sharp, I stand square "
        "between a pale, unshielded Celeste de Montclair and sovereign Eighth Peer Helena while "
        "Beatrice Moreau's encrypted wire opens live to Gabriel, Marcel, Margot Beauchamp, and "
        "Lukas Steiner in Savannah. Listening without flinching as Celeste owns her three-century "
        "1711 dead-man's switch honestly, Helena refuses flatly to cut my Advocate bond loose and "
        "reads Clarisse Bouchard's hidden Clause Nine redemption paragraph aloud through her loupe, "
        "and Gabriel reports Dietrich Hofmann's Dawn Release Demand at four in the morning Savannah "
        "time, I place my scarred left palm squarely beside Helena's sapphire brooch and Marcel's "
        "German-silver dividers and lock our twin-front counterstrike for ten o'clock tomorrow morning."
    )

    beat_112_script = (
        "INT. JOSEFSTADTER STRASSE ATTIC ROOM - VIENNA - NIGHT (WEDNESDAY, 10:45 PM)\n\n"
        "December snow drives hard against frosted dormer glass eleven hours before Conclave bell. "
        "Celeste stands stripped of four centuries of alpine armor beside Ingrid Steiner's stove, "
        "while Helena aims her conservation loupe cleanly over Geneva's verified photograph of "
        "the 1711 Blood-Oath Concordat right next to Beatrice Moreau's live Savannah speaker. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            50,
            {
                "location": "vienna_josefstadt_refuge",
                "emotional": "stunned_pale_unmasked_dread -> raw_penitent_alpine_candor",
                "social_relational": "entered_josefstadt_safe_house_unmasked_confessing_full_1711_concordat_origin",
            },
            "Celeste stepped unshielded into Josefstädter Strasse confessing why she built the 1711 dead-man's switch with Clarisse Bouchard",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            50,
            {
                "location": "vienna_josefstadt_refuge",
                "emotional": "poised_craftsman_authority -> fierce_unbreakable_eve_of_conclave_command",
                "knowledge_gained": "clause_nine_redemption_footnote_discharges_1919_voucher_via_original_signatory_savannah_collateral",
            },
            "Helena refused to sever Katarina's Advocate bond and uncovered Clarisse Bouchard's Clause Nine redemption footnote pointing straight into Beatrice Moreau's Savannah safe",
        )
        + "\n\nCELESTE\n"
        "Look at me without velvet pity, both of you. In 1711 I was young, arrogant, and "
        "terrified Prague would swallow Clarisse Bouchard's Atlantic refuge whole. I co-signed "
        "Clause Nine with Alois Gruber strictly to guarantee nobody carrying dirty Continental "
        "bank debt could hijack Savannah's Eighth Seat as a Trojan horse. I never imagined Alois "
        "would save your October 1919 New Orleans credit slip for a century just to spring my "
        "own dead-man's switch on you tomorrow at ten.\n\n"
        "HELENA\n"
        "Save the martyrdom speech, Celeste, and Katarina, do not even think about signing an "
        "Advocate withdrawal paper tonight. We stepped onto Savannah's riverfront launch side by "
        "side, and we walk into Alois Gruber's Conclave hall side by side at ten sharp.\n"
        "Now look under my magnifier at the three cramped Latin lines Clarisse Bouchard squeezed "
        "beneath Clause Nine's fold: 'Any unredeemed Haus Bruckner credit voucher held by a sworn "
        "Advocate stands fully discharged prior to roll-call if matched dollar-for-franc against "
        "escrowed Haus Bruckner signatory collateral certified on Savannah Magistrate record.' "
        "Beatrice, Gabriel, did you hear that?\n\n"
        "Across four thousand miles, Beatrice Moreau's encrypted speaker crackles taut with "
        "Savannah urgency as Gabriel, Margot, Marcel, and Lukas Steiner crowd her oak bench. "
        + sc(
            "M",
            "person_or_agent",
            "npc_beatrice_moreau",
            50,
            {
                "location": "river_street_exchange",
                "emotional": "coiled_escrow_counterstrike -> razor_dawn_reckoning_command",
                "knowledge_gained": "hofmann_served_4am_est_dawn_release_demand_matching_10am_vienna_conclave_bell",
            },
            "Beatrice Moreau reported Dietrich Hofmann's 4:00 AM Savannah Dawn Release Demand locking both theaters onto one 10:00 AM Vienna collision",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "location": "river_street_exchange",
                "emotional": "deeply_unguarded_evening_devotion -> iron_eve_of_battle_resolve",
                "knowledge_gained": "400m_franc_escrow_in_beatrices_safe_is_both_hofmanns_target_and_1919_redemption_key",
            },
            "Gabriel locked Savannah's dawn defense onto Beatrice's courtroom safe where 400M francs and Hofmann's passport sit poised to redeem 1919 or shatter escrow",
        )
        + "\n\nBEATRICE (V.O.)\n"
        "Every syllable, Helena! And here is why tomorrow morning decides everything at once: "
        "Dietrich Hofmann just served a formal Dawn Release Demand on my chambers claiming "
        "Clause Nine voids his Safe-Conduct Escrow at four in the morning Savannah time, the "
        "exact second Vienna's Conclave bell rings ten o'clock! He wants his passport and four "
        "hundred million francs out of my iron safe before you can match a single franc against "
        "Katarina's 1919 slip!\n\n"
        "GABRIEL (V.O.)\n"
        "Four in the morning here, ten in the morning in Vienna. Margot's archive endowment, "
        "Marcel's marine bond, four hundred million Austrian francs, Helena's Eighth Seat, "
        "Dietrich Hofmann's passport, and your unmasked name all hit the same iron bell at once. "
        "Eleven hours, Katarina. Keep your wire open to Beatrice's safe, walk straight into "
        "Alois Gruber's winter hall beside Helena, and let us finish Haus Bruckner together."
    )

    beat_112 = {
        "turn_metadata": {
            "beat_id": 112,
            "scene_title": "Eve of the December Third Conclave",
            "location_id": "vienna_josefstadt_refuge",
            "in_world_timestamp": "2026-12-02T22:45:00Z",
            "in_world_day_label": "Wednesday, Dec 2, 2026 - 10:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 17 minutes",
            "calendar_check": "Advances monotonically +8h 17m from Beat 111 (14:28 -> 22:45 UTC, Wednesday Dec 2, 2026; 5:45 PM EST in Savannah); completes Season 2 Act III (Beats 97-112) exactly 11 hours 15 minutes before Thursday, December 3, 2026 at 10:00 AM Vienna Winter Conclave!",
            "why_cut_here": "Season 2 Act III Cliffhanger! Unites every single thread across Season 1 and Season 2 onto one razor 10:00 AM Vienna / 4:00 AM Savannah synchronized clock: Celeste's unmasked 1711 confession, Helena's unshakeable sovereign partnership and Clause Nine redemption footnote, Dietrich Hofmann's Dawn Release Demand on Beatrice's 400M franc safe, and Gabriel's home-front vigil launching the Season 2 Finale (Chunk 10, Beats 113-128)!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina, Helena, Celeste, Beatrice, and Gabriel must synchronize Savannah's 4:00 AM escrow safe certification with Vienna's 10:00 AM Conclave roll-call to redeem the 1919 slip before Hofmann frees his 400M francs and Gruber strips Helena's Eighth Seat.",
                    "what_if_they_fail": "At 10:00 AM Vienna / 4:00 AM Savannah, Hofmann walks out of Beatrice's safe with 400M francs and his passport, Helena loses Clarisse Bouchard's Eighth Seat, Margot's endowment and Marcel's insurance stay crushed, and Gruber and Kral rule the Seven Houses.",
                    "why_now": "Eleven hours and fifteen minutes remain before the Thursday, December 3 Hofburg Conclave bell strikes ten sharp.",
                },
                "value_charge_flip": "act_3_finale_stakes: trapped_by_1711_switch -> razor_synchronized_two_continent_counterstrike_locked_for_10am_bell",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (11h 15m to Thursday Dec 3 10:00 AM Winter Conclave!), trg_vienna_eighth_peer_proxy_bond (154.28h / 168.0h - Hofmann's 4:00 AM EST / 10:00 AM Vienna Dawn Release Demand collides straight with Clause Nine's redemption paragraph!).",
                "someone_behaves_badly": "Helena cuts Celeste's penitent speech off cleanly and preemptively forbids Katarina from even thinking about drafting another midnight solo withdrawal.",
            },
            "core_problem": "IS: Director Alois Gruber, Arch-Prefect Ludvik Kral, and Dr. Dietrich Hofmann have synchronized Vienna's 10:00 AM Dec 3 Conclave bell with Savannah's 4:00 AM Dawn Release Demand via Clause Nine of the 1711 Concordat; SHOULD: Katarina, sovereign Helena, unmasked Celeste, and House Sternberg in Vienna must synchronize to the exact second with Gabriel, Beatrice Moreau, Marcel, Margot Beauchamp, Raymond Cleary, Arthur Pendelton, and Lukas Steiner in Savannah to redeem the 1919 slip off Haus Bruckner's own escrowed collateral before the bell strikes!",
            "pressure_and_dilemma": "Both theaters depend utterly on synchronized unmasked trust across four thousand miles with zero false passports, zero compelled civilians, and zero margin for error when Thursday dawn breaks.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "11h 15m remaining to Thursday Dec 3 10:00 AM Winter Conclave roll-call; House Sternberg broke Gruber's unanimous bloc, yet Clause Nine threatens automatic seat forfeiture via Katarina's 1919 slip unless discharged before bell.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "154.28h / 168.0h elapsed. Maximum live collision: Hofmann demands 4:00 AM EST / 10:00 AM Vienna release of his passport and 400M francs, while Clarisse Bouchard's Clause Nine redemption footnote identifies that exact Savannah escrow collateral as the lawful discharge instrument for 1919!",
                },
            ],
            "who_knows_what": {
                "npc_celeste": {
                    "knows": [
                        "She confessed her full 1711 Concordat motive openly inside Frau Ingrid Steiner's Josefstädter Strasse attic",
                        "Clarisse Bouchard's Clause Nine footnote links 1919 voucher redemption straight to Haus Bruckner's 400M franc collateral in Beatrice Moreau's Savannah safe",
                    ],
                    "falsely_believes": ["Her Geneva voting career may still die tomorrow even if Helena and Katarina win"],
                    "hides": ["Quiet stunned humility being treated as an accountable equal rather than an enemy by Helena Bouchard"],
                    "must_not_know": ["What final physical contingency Alois Gruber and Ludvik Kral prepared inside the Hofburg Conclave hall if Clause Nine fails"],
                },
                "npc_helena": {
                    "knows": [
                        "Clarisse Bouchard's three-line redemption footnote allows Katarina's 1919 slip to be discharged against Haus Bruckner's Savannah escrow collateral before 10:00 AM roll-call",
                        "Dietrich Hofmann just served a 4:00 AM EST / 10:00 AM Vienna Dawn Release Demand on Beatrice Moreau's courtroom safe",
                    ],
                    "falsely_believes": ["Synchronizing Beatrice's 4:00 AM safe certification with Vienna's 10:00 AM floor roll-call will force Gruber to concede cleanly"],
                    "hides": ["Steady fierce gratitude seeing Katarina never once reach for an exit door tonight"],
                    "must_not_know": ["Whether Ludvik Kral still holds one final desperate play inside Thursday's Winter Conclave"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Dietrich Hofmann expects Beatrice Moreau to release his passport and 400M francs at 4:00 AM Savannah time (10:00 AM Vienna)",
                        "Those exact 400M francs inside Beatrice's safe are the statutory key to discharging Katarina's 1919 voucher and saving Helena's Eighth Seat",
                    ],
                    "falsely_believes": ["Hofmann will wait politely inside his Forsyth Park flat until 3:45 AM to walk over to River Street Exchange"],
                    "hides": ["Fierce unshakeable certainty standing guard beside Beatrice's iron safe through the Savannah night"],
                    "must_not_know": ["Whether Hofmann will attempt a midnight move on River Street Exchange before 4:00 AM EST"],
                },
                "npc_beatrice_moreau": {
                    "knows": [
                        "Hofmann's Dawn Release Demand expires at 4:00 AM EST / 10:00 AM Vienna sharp",
                        "Clarisse Bouchard's Clause Nine footnote authorizes Savannah Magistrate certification matching the 1919 voucher against Haus Bruckner's escrowed signatory collateral",
                    ],
                    "falsely_believes": ["Staying strictly inside dual Savannah-Geneva statutory ink will contain Hofmann through dawn"],
                    "hides": ["Steel-cold readiness to ring her brass chambers bell straight into Alois Gruber's ear across four thousand miles tomorrow"],
                    "must_not_know": ["What final surprise Gruber planted inside the Hofburg Conclave chamber for 10:00 AM"],
                },
            },
            "cause_and_effect": "Celeste confesses her 1711 Concordat openly while Helena uncovers Clarisse Bouchard's Clause Nine redemption footnote -> Because Dietrich Hofmann simultaneously serves a 4:00 AM EST / 10:00 AM Vienna Dawn Release Demand on Beatrice's Savannah safe -> Both continents lock onto one irreversible Thursday Dec 3 10:00 AM Winter Conclave Finale (Chunk 10, Beats 113-128)!",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Angrily banish Celeste or panic that Katarina's 1919 debt ruined everything.",
                    "original_chosen_reaction": "Cut off both Celeste's self-flagellation and any Katarina withdrawal instinct in two crisp sentences, then point straight through her conservation loupe at Clarisse Bouchard's three-line Latin redemption footnote.",
                    "new_light_reframe": "Cements Helena as an authentic sovereign protagonist whose craftsmanship solves the impossible lock.",
                    "voice_fingerprint_check": "Sharp, grounded, unsentimental Savannah restorer and peer.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "For the first time in four centuries, facing a deadly morning trap beside an unmasked chosen family produces zero urge to run, only deep crystalline stillness.",
                    "whole_life_pressure": "Eleven hours and fifteen minutes to Thursday Dec 3 10:00 AM Conclave; every piece across Vienna and Savannah must move as one clock.",
                    "sensory_perceptions": {
                        "sight": "Helena's Beat 1 sapphire brooch, Marcel's German-silver dividers, and Geneva's 1711 facsimile aligned neatly under warm attic lamplight.",
                        "hearing": "Gabriel's steady baritone closing across four thousand miles of winter storm.",
                        "touch_and_kinesthetics": "Permanent silver palm scar flat and warm against Ingrid Steiner's scrubbed oak table.",
                        "smell": "Birchwood stove heat, vervain tea, and cold December snow.",
                        "taste": "Clean winter resolve.",
                    },
                    "triggered_memories": ["Standing on Forsyth gallery's sunlit boards in Beat 95 leaving the solid brass front-door key openly atop Gabriel's 1919 letter."],
                    "emotions": {
                        "surface_emotion": "luminous_unbowed_composure",
                        "hidden_underlying_emotion": "fierce_quiet_gratitude_knowing_she_never_has_to_fight_alone_behind_velvet_masks_again",
                    },
                    "needs": ["Enter Thursday Dec 3's 10:00 AM Vienna Winter Conclave side by side with Helena, Celeste, and House Sternberg while Beatrice and Gabriel execute the 4:00 AM Savannah escrow certification"],
                    "intentions": "Await player move launching Season 2 Finale (Chunk 10, Beats 113-128).",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Speaking three hundred years of hidden 1711 guilt aloud inside a Viennese bookbinder's attic leaves her astonishingly clear-headed.",
                    "whole_life_pressure": "Must draft Geneva's official pre-conclave procedural notice by 8:00 AM so Mathilde von Sternberg and Franziska Hofer stand ready when the 10:00 AM bell strikes.",
                    "sensory_perceptions": {
                        "sight": "Clarisse Bouchard's tiny 1711 Latin redemption footnote glowing crisp beneath Helena's loupe.",
                        "hearing": "Beatrice Moreau's commanding Savannah cadence ringing clear across the Atlantic.",
                        "touch_and_kinesthetics": "Heavy silver Geneva signet ring warm on her ungloved finger.",
                        "smell": "Hide glue from downstairs, vervain tea, and snow.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Watching Clarisse Bouchard add three tiny lines at the bottom of the 1711 deed with a fierce smile."],
                    "emotions": {
                        "surface_emotion": "stripped_steadfast_resolve",
                        "hidden_underlying_emotion": "quiet_awe_realizing_clarisse_bouchard_left_an_escape_door_for_honor_two_centuries_ago",
                    },
                    "needs": ["Stand openly beside Helena and Katarina at 10:00 AM tomorrow and enforce Clarisse Bouchard's redemption clause under Geneva seal"],
                    "intentions": "Sit down at Ingrid Steiner's attic desk and draft Geneva's verified Clause Nine redemption motion beside Helena.",
                    "internal_monologue": "Clarisse Bouchard outthought both Alois Gruber and me three centuries ago. Tomorrow at ten o'clock, I settle my 1711 debt in full daylight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Five centuries of icy grandmaster patience tighten around tomorrow morning's 10:00 AM Hofburg Winter Conclave.",
                    "whole_life_pressure": "Eleven hours until all seven Vienna Houses assemble in full winter regalia while Oberrat Ernst Lindner holds an unbending iron watch over Ludvik Kral.",
                    "sensory_perceptions": {
                        "sight": "Encrypted Savannah confirmation from Dietrich Hofmann reading 'Dawn Release Demand served on Moreau for 04:00 EST / 10:00 CET sharp.'",
                        "hearing": "Vienna wind howling across Palais Bruckner's gilded bronze gates.",
                        "touch_and_kinesthetics": "Heavy gold Haus Bruckner signet cool beside Katarina's original October 1919 New Orleans credit voucher.",
                        "smell": "Beeswax, old leather, and dry winter woodsmoke.",
                        "taste": "Aged Austrian Riesling.",
                    },
                    "triggered_memories": ["Locking away Katarina Petrova's 1919 New Orleans slip inside Haus Bruckner's private safe thinking it might prove useful one winter."],
                    "emotions": {
                        "surface_emotion": "glacial_imperial_triumph",
                        "hidden_underlying_emotion": "thin_edge_of_respect_wondering_what_three_stubborn_women_are_brewing_tonight",
                    },
                    "needs": ["Call Thursday's 10:00 AM Winter Conclave to order, enforce Clause Nine on the stroke of ten, and reclaim Savannah's Eighth Seat plus 400M francs at once"],
                    "intentions": "Lay Katarina's original 1919 New Orleans slip beside the 1711 Concordat inside his red leather Conclave portfolio.",
                    "internal_monologue": "Eleven hours until ten o'clock. Dietrich frees our four hundred million francs in Savannah at four in the morning, and Fraulein Bouchard's Eighth Seat falls back into Haus Bruckner's vault before noon.",
                    "offscreen_activity": "Inside Palais Bruckner's darkened study, Director Alois Gruber logs Dietrich Hofmann's confirmation that the 4:00 AM EST Dawn Release Demand is served in Savannah, laying Katarina's original 1919 New Orleans slip atop the 1711 Concordat ahead of Thursday's 10:00 AM Winter Conclave.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_112_script},
        "player_handoff": {
            "active_dilemma": "Season 2 Act III Cliffhanger (Beat 112): Eleven hours and fifteen minutes before Thursday, December 3 at 10:00 AM Vienna / 4:00 AM Savannah, Clause Nine of Celeste's 1711 Concordat collides head-on with Dietrich Hofmann's Dawn Release Demand on Beatrice's 400M franc safe and Clarisse Bouchard's hidden Savannah-collateral redemption footnote.",
            "prompt": "Season 2 Act III Complete (Beat 112). Launching Chunk 10 - Season 2 Finale (Beats 113-128 - The December Third Winter Conclave): as Vienna's Seven Houses gather in snow-choked Hofburg chambers and Dietrich Hofmann walks toward River Street Exchange's steel safe at 4:00 AM Savannah dawn, how do you synchronize both continents on the stroke of ten to discharge 1919, defeat Alois Gruber and Ludvik Kral, and bring Clarisse Bouchard's Eighth Seat home?",
        },
    }

    return [
        (move_109, beat_109),
        (move_110, beat_110),
        (move_111, beat_111),
        (move_112, beat_112),
    ]


def build_chunk_9_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return 16 sequential (player_move, beat_json) tuples for Chunk 9 - Season 2 Act III (Beats 97-112)."""
    return (
        _build_beats_97_to_100()
        + _build_beats_101_to_104()
        + _build_beats_105_to_108()
        + _build_beats_109_to_112()
    )


def _append_custom_chunk9_qa(
    out_jsonl: Path,
    preserved_prior_curated: list[dict[str, Any]],
) -> int:
    """Re-append preserved Season 1 + Season 2 Act I & II curated QA items plus 16 brand-new
    Act III multi-hop, trigger-collision, Fog-of-War, Season 1->2 distant-callback, and
    Eve-of-Conclave Cliffhanger QA items."""
    existing = [json.loads(ln) for ln in out_jsonl.read_text(encoding="utf-8").splitlines() if ln.strip()]
    seen_questions = {row.get("question", "") for row in existing}
    next_id = len(existing) + 1

    custom_chunk9_items: list[dict[str, Any]] = [
        {
            "category": "trigger_collision_reasoning",
            "trigger_id": "trg_hofer_bruckner_seal_countersign",
            "targets": ["npc_franziska_hofer"],
            "evidence_beats": [101, 103, 104, 107, 108],
            "question": (
                "Trace the complete lifecycle of trg_hofer_bruckner_seal_countersign across Beats 103, 104, "
                "107, and 108: why was Franziska Hofer targeted without touching Vienna civilians, how did "
                "Gruber try to trip Exception 1, and how did Helena dissolve the trigger cleanly?"
            ),
            "ground_truth": {
                "ethical_scope": "Honoring zero-innocent-civilian compulsion, Katarina targeted strictly culpable Seven-House Directorate Chief Vault Archivist Kanzleirat Franziska Hofer during her Sunday 10:15 AM inventory (Beat 103), leaving Hofer's Habsburg archival intelligence and skepticism 100% intact.",
                "beat_104_and_107_collision": "After Katarina and Helena won House Sternberg's abstention at Palais Sternberg (Beat 104), Hofer's trigger fired live on Monday 10:30 AM (Beat 107) when Gruber tried sealing Heinrich Bruckner's 1790 Counter-Annex, sliding her dual-witness carbon tracing onto the public ledger. Gruber slammed down six Vienna Gold Seals demanding Mathilde von Sternberg press the seventh ring to trip Exception 1.",
                "beat_108_clean_release": "Helena aligned Marcel's German-silver pocket dividers across Hofer's carbon tracing and Margot's Savannah plate, declaring 'Clarisse Bouchard, Lot Four, Thirty-Four Millimeters' (Exception 2), dissolving Hofer's trigger permanently to zero so an uncompelled Hofer opened the 1790 Counter-Annex and Sternberg broke Gruber's unanimous bloc.",
            },
        },
        {
            "category": "trigger_collision_reasoning",
            "trigger_id": "trg_lindner_kral_escort_ledger_parity",
            "targets": ["npc_ernst_lindner"],
            "evidence_beats": [106, 109, 110, 111],
            "question": (
                "Trace trg_lindner_kral_escort_ledger_parity from planting (Beat 106) through its Wednesday "
                "vestibule collision (Beat 110) and Season 1 Beat 60 clean release (Beat 111), including "
                "the ironic consequence of winning that vestibule battle."
            ),
            "ground_truth": {
                "planting_and_exception_1": "Planted strictly on culpable Directorate Protocol Marshal Oberrat Ernst Lindner in Beat 106, the rule fired live in Beat 110 when Ludvik Kral attempted to slip unmarked black-iron box HRAD-1711-IX-42 past Geneva's docket, forcing Lindner to announce serial HRAD-1711-IX-42 aloud. Director Gruber immediately tripped Exception 1 by presenting a 1714 Imperial Crown Emergency Writ countersigned by Kral as 'Sitting Prague Arch-Prefect.'",
                "beat_111_release_and_reversal": "Katarina gave Celeste Henrik Lindholm's Season 1 Beat 60 Tybee impeachment scroll stripping Kral's title for the 0.42mm chipped Hradcany die; Celeste tapped her silver Geneva signet twice citing 'Article Seven, Hradcany Remand Record' (Exception 2), dissolving Lindner's trigger to zero. Uncompelled Lindner voided the 1714 writ and threw HRAD-1711-IX-42 open on public record - ironically entering Celeste's authentic 1711 Concordat Clause Nine onto Geneva's binding docket.",
            },
        },
        {
            "category": "trigger_collision_reasoning",
            "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
            "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
            "evidence_beats": [99, 100, 105, 109, 111, 112],
            "question": (
                "How did trg_vienna_eighth_peer_proxy_bond collide live with trg_vienna_directorate_audit_summons "
                "across BOTH Vienna and Savannah in Chunk 09 (Beats 100, 105, and 112)?"
            ),
            "ground_truth": {
                "three_collisions": [
                    "Beat 100 (Vienna): When Gruber attempted covert teacup compulsion against Helena, Helena's vervain blocked it and she and Celeste cited Exception 2's 400M franc forfeiture live to force Gruber back inside parliamentary rules.",
                    "Beat 105 (Savannah): Lukas Steiner and Arthur Pendelton traced telex prefix 419-HB straight to Dietrich Hofmann's Forsyth Park flat; Beatrice placed Hofmann's 400M francs on Exception 2 Breach-of-Sanctuary Probation, forcing Hofmann to rescind Marcel's $180,000 warehouse demand by Tuesday noon (Beat 109).",
                    "Beat 112 (Synchronized Cliffhanger): Armed with 1711 Concordat Clause Nine, Hofmann served a 4:00 AM EST / 10:00 AM Vienna Dawn Release Demand to pull his passport and 400M francs out of Beatrice's safe right as Helena uncovered Clarisse Bouchard's redemption footnote requiring that exact Savannah collateral to discharge Katarina's 1919 slip.",
                ]
            },
        },
        {
            "category": "season_1_to_2_distant_callback",
            "target_entity": "npc_helena",
            "evidence_beats": [1, 5, 96, 100, 104, 108],
            "question": (
                "How do Season 1 Beat 1 & Beat 5 (Helena's sapphire brooch and nightly vervain tisane) "
                "plus Season 1 Beat 59 / Beat 96 (Marcel's German-silver dividers) pay off directly inside "
                "Vienna's Hofburg chambers in Chunk 09?"
            ),
            "ground_truth": {
                "vervain_and_brooch": "In Beat 100, Director Alois Gruber's covert five-century compulsion across lime-blossom tea bounces dead flat off Helena's Bull Street vervain tisane while she touches her Beat 1 sapphire brooch calmly before Celeste and Mathilde von Sternberg.",
                "dividers_craft_payoff": "In Beats 104 and 108, Helena uses Marcel's Beat 96 replacement German-silver pocket dividers (replacing his Season 1 Beat 59 Tybee-shattered 1890s caliper box) to align Lot Four's exact 34mm sheared copper corner onto Franziska Hofer's carbon tracing, proving Savannah's 1790 capital clean and dissolving Hofer's trigger via Exception 2.",
            },
        },
        {
            "category": "season_1_to_2_distant_callback",
            "target_entity": "pc_katarina",
            "evidence_beats": [7, 9, 39, 100, 104, 111, 112],
            "question": (
                "Explain how Katarina's Season 1 Beat 9 Charleston 1986 confession and Season 1 Beat 39 "
                "burned Vienna passport disarm Alois Gruber's smear campaign in Beat 104, yet why her "
                "October 1919 Haus Bruckner voucher becomes Beat 111's lethal trap."
            ),
            "ground_truth": {
                "disarmed_blackmail": "When Gruber mocks Katarina's Beat 39 burned passport (Beat 100) and feeds Grafin Mathilde von Sternberg her 1919 voucher and 1986 Charleston fire file (Beat 104), Katarina refuses every velvet excuse; because Helena already heard 1986 candidly in Beat 9 and witnessed Beat 39's sacrifice, Sternberg pockets her seventh gold ring instead of sealing the 1790 annex.",
                "1919_concordat_trap": "Even stripped of shame, Katarina's unredeemed October 1919 New Orleans credit slip remains a live legal instrument under Clause Nine of Celeste's authentic 1711 Concordat (Beat 111), threatening automatic forfeiture of Helena's Eighth Seat and Beatrice's Savannah escrow at 10:00 AM Thursday unless discharged via Clarisse Bouchard's Savannah-collateral footnote.",
            },
        },
        {
            "category": "season_1_to_2_distant_callback",
            "target_entity": "npc_ludvik_kral",
            "evidence_beats": [55, 60, 101, 110, 111],
            "question": (
                "How does Senior Assessor Henrik Lindholm's Season 1 Beat 60 authentication of the 0.42mm "
                "chipped 1714 Hradcany exchequer die defeat Director Gruber's 1714 Imperial Crown Writ "
                "in Beats 110-111?"
            ),
            "ground_truth": {
                "impeachment_payoff": "When Gruber tries to override Oberrat Ernst Lindner's vestibule rail in Beat 110 using a 1714 Imperial Crown Emergency Writ countersigned by Ludvik Kral as 'Sitting Prague Arch-Prefect', Katarina hands Celeste Lindholm's verified Beat 60 Tybee impeachment judgment (Beat 111). Because Kral was permanently stripped of office over the forged 0.42mm 1714 die, his countersignature is void paper, letting uncompelled Lindner reject Gruber's writ and force HRAD-1711-IX-42 onto Geneva's public table.",
            },
        },
        {
            "category": "mortal_fog_of_war_audit",
            "target_entity": "npc_ingrid_steiner",
            "evidence_beats": [96, 97, 102, 109, 112],
            "question": (
                "Verify retired Viennese bookbinder Frau Ingrid Steiner's uncompelled agency, spatial role, "
                "and strict Fog of War across Chunk 09 (Beats 97-112)."
            ),
            "ground_truth": {
                "agency_and_firewall": "Lukas Steiner's 64-year-old mother on Josefstädter Strasse remains 100% uncompelled throughout Chunk 09. Reading Lukas's Beat 96 cream envelope with a bone folder (Beat 97), she grants Helena and Katarina off-grid attic shelter out of maternal loyalty and Viennese disdain for Ringstrasse bankers, delivers Sternberg's silver-fox summons (Beat 102) and Celeste's milkman dispatch (Beat 109), and views the entire struggle strictly as an aristocratic merchant-banking war with zero knowledge of vampires, compulsion, or blood-oaths.",
            },
        },
        {
            "category": "mortal_fog_of_war_audit",
            "target_entity": "npc_lukas_steiner",
            "evidence_beats": [99, 100, 105, 109, 112],
            "question": (
                "How did uncompelled whistleblower Lukas Steiner strike a decisive blow against Dr. Dietrich "
                "Hofmann on Savannah's home front without ever leaving Georgia or learning supernatural truths?"
            ),
            "ground_truth": {
                "telex_prefix_419_hb": "Working alongside Raymond Cleary and Season 1 attorney Arthur Pendelton, Lukas Steiner audited Chatham County commercial cable relay logs and recognized Hofmann's personal Viennese routing header (prefix 419-HB) transmitted directly from Hofmann's rented Forsyth Park flat at 1:14 AM (Beat 100 offscreen -> Beat 105 courtroom wire), arming Beatrice Moreau to slap 400M francs onto Exception 2 probation and force withdrawal of Marcel's $180,000 warehouse demand while remaining completely ignorant of vampires or his mother's upstairs guests.",
            },
        },
        {
            "category": "savannah_home_front_continuity",
            "target_entity": "npc_gabriel",
            "evidence_beats": [97, 99, 102, 105, 108, 109, 112],
            "question": (
                "Reconstruct Gabriel's two-phase defense of frozen Savannah across Chunk 09 while barred from "
                "Austrian customs by his Season 1 Beat 23 Tybee blood-surety bond."
            ),
            "ground_truth": {
                "phase_1_marcel_surety": "When Dietrich Hofmann's reinsurers hit Marcel with a Tuesday noon $180,000 warehouse liquidity demand (Beat 99), Gabriel coordinated Beatrice Moreau, Arthur Pendelton, Raymond Cleary, and Lukas Steiner to trace Hofmann's Forsyth Park cable (419-HB) and trap Hofmann under Exception 2 probation on Sunday (Beat 105), forcing Hofmann to cancel Marcel's demand Tuesday noon (Beat 109).",
                "phase_2_whitaker_bridge_bond": "When Gruber retaliated Monday with a 48-hour Zurich auction lien on Margot Beauchamp's Whitaker Maritime Archive building (Beat 108), Gabriel, Arthur Pendelton, Marcel, Raymond, and Margot rallied thirty Chatham County merchants by Tuesday 4:30 PM to post a local Georgia bridge bond blocking the lien through Friday (Beat 109), before standing vigil beside Beatrice's iron safe against Hofmann's 4:00 AM Dawn Release Demand (Beat 112).",
            },
        },
        {
            "category": "multi_hop_forensic_chain",
            "target_entity": "obj_1790_heinrich_bruckner_annex",
            "evidence_beats": [101, 103, 104, 107, 108],
            "question": (
                "Trace the exact multi-person chain that disproved Arch-Prefect Ludvik Kral's 1711 Prague "
                "excise accusation against Clarisse Bouchard's 1790 Savannah capital."
            ),
            "ground_truth": {
                "chain": [
                    "Beat 101: Kral claims 300,000 florins of Clarisse Bouchard's 1790 capital came from unpaid Prague excise; Gruber immediately seals Heinrich Bruckner's 1790 Counter-Annex while Hofer lets slip her Sunday 10:15 AM solo inventory window.",
                    "Beat 103: Katarina plants trg_hofer_bruckner_seal_countersign strictly on culpable Archivist Franziska Hofer.",
                    "Beat 104: Katarina owns 1919 and 1986 candidly while Helena shows Grafin Mathilde von Sternberg Savannah's 34mm sheared copper plate bevel, convincing Sternberg to withhold her seventh Gold Seal Monday morning.",
                    "Beats 107-108: Hofer's trigger fires live placing her carbon-sheet tracing on public record; Helena aligns Marcel's German-silver dividers and speaks Exception 2 ('Clarisse Bouchard, Lot Four, Thirty-Four Millimeters'), dissolving Hofer's rule so uncompelled Hofer opens the 1790 Counter-Annex proving Savannah's capital came cleanly from Virginia tobacco and Carolina indigo bills.",
                ]
            },
        },
        {
            "category": "season_2_political_economy",
            "target_entity": "npc_mathilde_sternberg",
            "evidence_beats": [98, 100, 101, 104, 107, 108, 110],
            "question": (
                "Why did Grafin Mathilde von Sternberg refuse to press House Sternberg's seventh Gold Seal "
                "for Alois Gruber in Beats 107-108, and what does her break mean entering Thursday's Conclave?"
            ),
            "ground_truth": {
                "pragmatic_rupture": "Sternberg is no romantic partisan; she withheld her seventh Gold Seal solely because Katarina refused velvet excuses over 1919/1986 (Beat 104) and Helena proved the exact 34mm physical shear match live on green marble (Beat 108), proving Gruber was trying to bury Heinrich Bruckner's authentic 1790 ink to protect Haus Bruckner's monopoly. Breaking Gruber's unanimous bloc prevents silent suppression on Thursday, though Clause Nine of the 1711 Concordat now threatens to override the ballot automatically unless Katarina's 1919 slip is redeemed.",
            },
        },
        {
            "category": "adult_relational_and_theme_audit",
            "target_entity": "pc_katarina",
            "evidence_beats": [95, 102, 109, 112],
            "question": (
                "How do Chunk 09's two transatlantic intimacy beats (Beats 102 and 109) honor both Gabriel's "
                "Austrian border exile and the series' thematic shift from velvet survivalism to earned belonging?"
            ),
            "ground_truth": {
                "transatlantic_anchors": "Without breaking Gabriel's Beat 94 Austrian customs bar or abandoning his watch over Dietrich Hofmann in Savannah, Beats 102 and 109 pair unguarded consenting adult sensual closeness across snow and hearth firelight (beside Beat 95's untouched brass Forsyth key atop 1919) with crisp HBO fade-to-black cuts straight into Sunday and Wednesday morning tactical crises - proving that unmasked mutual trust holds firm across four thousand miles.",
            },
        },
        {
            "category": "multi_hop_secret_reveal",
            "target_entity": "obj_1711_blood_oath_concordat",
            "evidence_beats": [98, 109, 110, 111, 112],
            "question": (
                "Explain the hidden origin, Clause Nine trap, and Clarisse Bouchard redemption footnote "
                "inside black-iron Prague box HRAD-1711-IX-42 unveiled across Beats 110-112."
            ),
            "ground_truth": {
                "origin_and_trap": "Co-signed in 1711 by Alois Gruber, Clarisse Bouchard, and a young Celeste de Montclair to stop Prague from capturing Savannah's future seat via indebted European proxies, Clause Nine automatically forfeits Savannah's Eighth Seat and voids Safe-Conduct Surety at Conclave bell if any co-appearing sworn Legal Advocate holds an unredeemed Haus Bruckner credit voucher - weaponizing Katarina's October 1919 New Orleans credit slip.",
                "redemption_key": "In Beat 112 Helena spots three cramped Latin lines tucked beneath Clause Nine's bottom fold by Clarisse Bouchard: an Advocate's unredeemed Haus Bruckner voucher stands fully discharged prior to roll-call if matched dollar-for-franc against escrowed Haus Bruckner signatory collateral certified on Savannah Magistrate record - pointing directly to the 400M francs locked in Beatrice Moreau's Savannah steel safe.",
            },
        },
        {
            "category": "calendar_and_trigger_integrity",
            "target_entity": "trg_vienna_directorate_audit_summons",
            "evidence_beats": [96, 97, 102, 103, 106, 108, 109, 111, 112],
            "question": (
                "Verify Chunk 09's exact monotonic calendar progression (Beats 97-112) and list every trigger "
                "planted, collided, expired, and remaining active entering the Season 2 Finale (Chunk 10)."
            ),
            "ground_truth": {
                "calendar_span": "Advances monotonically from Saturday Nov 28, 2026 at 7:40 AM UTC (Beat 97) through Sunday's Hofer planting, Sternberg reckoning, and Savannah Exception 2 ambush (Beats 102-105), Monday's Lindner planting and Reading Hall 34mm clash (Beats 106-108), Tuesday's bridge-bond night (Beat 109), and Wednesday Dec 2's vestibule collision and 10:45 PM Eve-of-Conclave Cliffhanger (Beats 110-112) - exactly 11h 15m before Thursday Dec 3 at 10:00 AM Vienna / 4:00 AM Savannah.",
                "planted_and_cleanly_expired_in_chunk_9": [
                    "trg_hofer_bruckner_seal_countersign (planted Beat 103 on culpable Archivist Hofer, fired live Beat 107, dissolved cleanly to zero via Exception 2 in Beat 108)",
                    "trg_lindner_kral_escort_ledger_parity (planted Beat 106 on culpable Marshal Lindner, fired/Exception 1 blocked Beat 110, dissolved cleanly to zero via Exception 2 in Beat 111)",
                ],
                "active_at_beat_112": [
                    "trg_vienna_directorate_audit_summons (11h 15m to Thursday Dec 3 10:00 AM Conclave roll-call; Clause Nine armed)",
                    "trg_vienna_eighth_peer_proxy_bond (154.28h / 168.0h elapsed; Hofmann served 4:00 AM EST / 10:00 AM Vienna Dawn Release Demand colliding with Clause Nine redemption)",
                ],
            },
        },
        {
            "category": "zero_civilian_compulsion_invariant",
            "target_entity": "pc_katarina",
            "evidence_beats": [97, 103, 106, 108, 111, 112],
            "question": (
                "Confirm how Katarina upheld the zero-innocent-civilian-compulsion invariant across both "
                "Savannah and Vienna throughout Chunk 09 (Beats 97-112)."
            ),
            "ground_truth": {
                "strict_compliance": "Zero innocent Savannah or Vienna civilians were compelled in Chunk 09: Helena (vervain immune, sovereign peer), Frau Ingrid Steiner (uncompelled Viennese bookbinder), Margot Beauchamp, Marcel, Raymond Cleary, Arthur Pendelton, Lukas Steiner, and thirty Savannah bridge-bond merchants acted 100% freely. Both new triggers targeted strictly culpable Seven-House Directorate institutional officers (Archivist Kanzleirat Franziska Hofer and Protocol Marshal Oberrat Ernst Lindner), preserved their full critical intelligence, and were dissolved cleanly to zero via Exception 2 in Beats 108 and 111.",
            },
        },
        {
            "category": "season_2_act_3_handoff_audit",
            "target_entity": "trg_vienna_eighth_peer_proxy_bond",
            "evidence_beats": [111, 112],
            "question": (
                "Summarize the synchronized two-continent stakes locked at Beat 112 (Wednesday Dec 2, 10:45 PM "
                "UTC) launching the Season 2 Finale (Chunk 10, Beats 113-128)."
            ),
            "ground_truth": {
                "synchronized_clock": "At 10:00 AM Vienna / 4:00 AM Savannah on Thursday, December 3, 2026 (11h 15m after Beat 112), two irreversible legal clocks collide simultaneously: in Vienna, Director Alois Gruber and chained witness Arch-Prefect Ludvik Kral intend to invoke Clause Nine of Celeste's authentic 1711 Concordat against Katarina's October 1919 slip to strip Helena's Eighth Seat despite House Sternberg's split; in Savannah, Dr. Dietrich Hofmann served a Dawn Release Demand to extract his passport and 400M francs from Beatrice Moreau's steel safe at 4:00 AM sharp before Beatrice and Gabriel can certify that exact collateral to discharge Katarina's 1919 voucher under Clarisse Bouchard's redemption footnote.",
            },
        },
    ]

    for row in preserved_prior_curated + custom_chunk9_items:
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


def _write_chunk_10_handoff(engine: RPGStateEngine, out_path: Path) -> Path:
    """Emit chunk_10_handoff.md combining a sharp Season 2 Finale launch brief
    (Beats 113-128) with the deterministic Beat 112 folded world-state snapshot."""
    generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=10,
        beats_per_chunk=16,
        out_path=out_path,
    )
    base_md = out_path.read_text(encoding="utf-8")
    finale_banner = """# Season 2 Finale Handoff Brief - *Magnolia Vault: The Velvet Alibi* (Chunk 10, Beats 113-128)

## Season 2 Act III Settled Ledger (Beats 97-112 Complete)
- **What Just Happened (Beat 112 Act III Cliffhanger @ Wednesday, Dec 2, 2026 - 10:45 PM UTC):**
  - Bypassing Haus Bruckner's airport limousine, Katarina and sovereign Eighth Peer Helena earned uncompelled off-grid shelter above **Frau Ingrid Steiner's** (64, Lukas Steiner's bookbinder mother) workshop on **Josefstädter Strasse** (Beat 97), while Geneva Observer **Celeste** mapped Vienna's internal fault line: moderate swing peer **Grafin Mathilde von Sternberg** (House Sternberg), Chief Vault Archivist **Kanzleirat Franziska Hofer**, and Protocol Marshal **Oberrat Ernst Lindner** guarding **Arch-Prefect Ludvik Kral** (Beat 98).
  - At Saturday's 4:00 PM Hofburg reception, **Director Alois Gruber** tested Helena with covert compulsion over lime-blossom tea; it bounced dead flat off Helena's Beat 1/Beat 5 **vervain tisane** as she and Celeste invoked Exception 2's 400M franc Savannah collateral live (Beat 100). Gruber rolled back the brass screen to unveil **Ludvik Kral**, who alleged Savannah's 1790 capital came from unpaid Prague excise gold while Gruber sealed **Heinrich Bruckner's 1790 Counter-Annex** (Beat 101).
  - Honoring zero-innocent-civilian compulsion, Katarina planted **New Trigger #1 (`trg_hofer_bruckner_seal_countersign`)** strictly on culpable Seven-House Archivist **Franziska Hofer** (Beat 103), then answered Gruber's 1919 & Season 1 Beat 9 **1986 Charleston** dossiers candidly at Palais Sternberg while Helena demonstrated Savannah's **34mm sheared copper bevel**, convincing **Mathilde von Sternberg** to pocket her seventh Gold Seal ring (Beat 104).
  - On the **Frozen Savannah Front**, Dr. Dietrich Hofmann hit Marcel with a Tuesday noon $180,000 warehouse liquidity demand and pressured Margot's trustees (Beat 99). Uncompelled **Lukas Steiner** and **Arthur Pendelton** traced Haus Bruckner telex prefix `419-HB` straight to Hofmann's Forsyth Park flat, enabling **Beatrice Moreau** and **Gabriel** to slap **400M francs onto Exception 2 Breach-of-Sanctuary Probation** (Beat 105), forcing Hofmann to cancel Marcel's $180,000 squeeze Tuesday noon — and when Gruber retaliated Monday with a 48-hour auction lien on **Whitaker Archive's building** (Beat 108), Gabriel, Margot, Marcel, Raymond, and Arthur rallied thirty Chatham County merchants to post a Georgia bridge bond blocking the lien through Friday (Beat 109).
  - On Monday 10:30 AM, **`trg_hofer_bruckner_seal_countersign`** fired live across Gruber's wax spoon (Beat 107); sovereign Helena aligned **Marcel's German-silver pocket dividers** and spoke **`'Clarisse Bouchard, Lot Four, Thirty-Four Millimeters'`** (Exception 2), dissolving Hofer's trigger cleanly to zero so an uncompelled Hofer opened the 1790 Counter-Annex (proving Savannah's capital came cleanly from Virginia tobacco & Carolina indigo bills!) and Sternberg fractured Gruber's unanimous bloc (Beat 108).
  - Katarina planted **New Trigger #2 (`trg_lindner_kral_escort_ledger_parity`)** strictly on culpable Protocol Marshal **Oberrat Ernst Lindner** (Beat 106). On Wednesday 2:10 PM, Lindner's trigger fired live halting Kral's unlogged black-iron box **`HRAD-1711-IX-42`**, only for Gruber to trip Exception 1 with a **1714 Imperial Crown Emergency Writ** countersigned by Kral as "Sitting Arch-Prefect" (Beat 110). Deploying **Senior Assessor Henrik Lindholm's Season 1 Beat 60 Tybee impeachment scroll** (0.42mm chipped 1714 Hradcany die), Celeste tapped her silver signet twice citing **`'Article Seven, Hradcany Remand Record'`** (Exception 2), dissolving Lindner's trigger cleanly to zero so an uncompelled Lindner voided Gruber's writ and forced `HRAD-1711-IX-42` open on public record (Beat 111).
  - **THE ACT III BOMBSHELL & CLIFFHANGER (Beats 111-112):** Inside `HRAD-1711-IX-42` sat an authentic **1711 Prague-Vienna Blood-Oath Concordat** bearing Gruber's, Clarisse Bouchard's, AND **Celeste de Montclair's** youthful crimson seal: **Clause Nine** automatically forfeits Savannah's Eighth Seat and voids Safe-Conduct Surety at Conclave bell if any co-appearing Advocate holds an unredeemed Haus Bruckner voucher — weaponizing **Katarina's October 1919 New Orleans credit slip**! Confessing openly in the Josefstädter Strasse attic, Celeste stands beside Helena (who refuses to sever Katarina's Advocate bond and uncovers Clarisse Bouchard's hidden three-line redemption footnote discharging 1919 against escrowed Haus Bruckner signatory collateral on Savannah Magistrate record) right as Beatrice Moreau and Gabriel break in live: **Dietrich Hofmann just served a 4:00 AM EST / 10:00 AM Vienna Dawn Release Demand** on Beatrice's steel safe!

## Two Synchronized Clocks Colliding in Season 2 Finale (Chunk 10, Beats 113-128)
1. **`trg_vienna_directorate_audit_summons` (11 HOURS 15 MINUTES -> Thursday, Dec 3, 2026 @ 10:00 AM Vienna):** Seven-House Winter Conclave gavels open inside Haus Bruckner with Alois Gruber, chained Ludvik Kral, split moderate peer Grafin Mathilde von Sternberg, uncompelled Archivist Franziska Hofer, uncompelled Marshal Ernst Lindner, unmasked Geneva Observer Celeste, sovereign Eighth Peer Helena, and sworn Advocate Katarina Petrova.
2. **`trg_vienna_eighth_peer_proxy_bond` (FIRING LIVE @ 154.28h / 168.0h -> 4:00 AM EST / 10:00 AM Vienna COLLISION):** Dietrich Hofmann's Dawn Release Demand seeks to free his passport and 400M francs from Beatrice Moreau's steel courtroom safe on the exact stroke of ten in Vienna — while those exact 400M francs are the statutory discharge collateral under Clarisse Bouchard's Clause Nine redemption footnote!

## Permanent Costs & Hard Invariants Still Binding in Chunk 10
- **Zero innocent Savannah or Vienna civilians may be compelled** (Helena, Ingrid Steiner, Margot Beauchamp, Marcel, Raymond, Arthur Pendelton, Lukas Steiner remain 100% free and uncompelled). Both Act III institutional triggers (`trg_hofer_bruckner_seal_countersign` & `trg_lindner_kral_escort_ledger_parity`) dissolved cleanly to zero.
- Permanent scars & costs remain intact: Viktor Novak dead; Katarina's silver left-palm scar, zero false passports, brass Forsyth key resting atop Gabriel's 1919 letter; Gabriel's permanent silver rib scar & Austrian customs bar; Marcel's canvas sling (Margot's endowment & Marcel's European marine policy remain frozen until Dec 3 vote closes!); Lukas Steiner stripped of his Austrian consular passport permanently.

---

"""
    out_path.write_text(finale_banner + base_md, encoding="utf-8")
    return out_path


def main() -> None:
    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    if engine.beat_count != 96:
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_08.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 96, (
        f"Expected Chunk 8 checkpoint at beat_count == 96, got beat_count == {engine.beat_count}."
    )

    # Preserve existing curated non-auto Season 1 + Season 2 Act I & II QA items before export refreshes auto items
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

    beats = build_chunk_9_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 9 (Beats 97-112), got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_summaries: list[dict[str, Any]] = []

    for offset, (player_move, beat_json) in enumerate(beats, start=97):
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

    # Append crisp ~140-word Season 2 Act III chronicle summary for Chunk 9 (Beats 97-112)
    engine.arc_summaries.append({
        "chunk": 9,
        "beat_range": "97-112",
        "in_world_span": "2026-11-28T07:40:00Z -> 2026-12-02T22:45:00Z",
        "summary": (
            "Bypassing Haus Bruckner's hotels for uncompelled bookbinder Frau Ingrid Steiner's "
            "Josefstädter Strasse attic, Katarina and sovereign Eighth Peer Helena defeated Director "
            "Alois Gruber's covert Hofburg compulsion via vervain while Ludvik Kral alleged Prague "
            "excise tainted Savannah's 1790 capital. Across the Atlantic, Gabriel, Beatrice Moreau, "
            "Arthur Pendelton, and uncompelled Lukas Steiner traced Dietrich Hofmann's Forsyth cable "
            "to place 400M francs under Exception 2 probation, canceling Marcel's $180,000 squeeze "
            "before thirty Savannah merchants blocked Vienna's Whitaker Archive building lien. "
            "Planting trg_hofer_bruckner_seal_countersign strictly on culpable Archivist Franziska "
            "Hofer and winning Grafin Mathilde von Sternberg through 1919/1986 candor, Helena used "
            "Marcel's German-silver dividers to prove the 34mm shear, dissolve Hofer's rule, and "
            "break Gruber's bloc. Planting trg_lindner_kral_escort_ledger_parity on Marshal Ernst "
            "Lindner, Katarina and Celeste used Season 1 Beat 60's Hradcany impeachment to void "
            "Gruber's 1714 Crown Writ and release Lindner, yet opening HRAD-1711-IX-42 exposed "
            "Celeste's 1711 Concordat Clause Nine weaponizing Katarina's 1919 slip just as Hofmann "
            "served a 4:00 AM Dawn Release Demand on Beatrice's safe eleven hours before Dec 3 Conclave."
        ),
    })

    # Save deterministic cumulative checkpoint (112 beats) and regenerate all exports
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
    total_qa_items = _append_custom_chunk9_qa(qa_path, preserved_curated)
    assert total_qa_items >= 350, f"Expected >= 350 benchmark QA items, got {total_qa_items}"

    handoff_path = _write_chunk_10_handoff(engine, OUT_DIR / "chunk_10_handoff.md")

    chunk_9_visible_words = sum(b["visible_words"] for b in beat_summaries)
    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")]
    expired_triggers = [tid for tid, tr in engine.triggers.items() if tr.status == "expired"]

    summary = {
        "status": "SUCCESS",
        "season_2_act_3_complete": True,
        "validation_errors": total_errors,
        "validation_warnings": total_warnings,
        "beat_count": engine.beat_count,
        "chunk_9_visible_words": chunk_9_visible_words,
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
            "chunk_10_handoff": str(handoff_path),
        },
        "per_beat": beat_summaries,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
