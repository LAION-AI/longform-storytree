#!/usr/bin/env python3
"""Build, validate, fold, and export Chunk 10 - Season 2 Finale (Beats 113-128) of:
Magnolia Vault: The Velvet Alibi (05_savannah_katherine_double_life).

Season 2 Finale: Ten O'Clock in Vienna, Four O'Clock in Savannah.
Resumes deterministically from the verified Chunk 9 Season 2 Act III checkpoint
(beat_count == 112) via RPGStateEngine.load_checkpoint(OUT_DIR) (auto-rebuilding via
build_chunk_09.py if beat_count != 112 for 100% reproducibility), advances 16 sequential
HBO-grade beats (Beats 113-128) with monotonic ISO timestamps, validates every beat with
0 errors and 0 warnings, retires Season 2's completed triggers cleanly while planting two
grounded Season 3 hooks, saves cumulative world_state.json and beats.jsonl (128 beats),
and exports FULL_SCREENPLAY.fountain (zero em-dashes), benchmark_qa.jsonl (with rich
Beat 1->128 cross-season multi-hop & trigger-closure QA items), and chunk_11_handoff.md
(clean Season 3 Launchpad handoff brief).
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


def _build_beats_113_to_116() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 113-116: Synchronizing the 1711 Clause Nine redemption protocol across
    Vienna and Savannah, repelling Dietrich Hofmann's 1:15 AM pre-dawn federal courier move
    outside River Street Exchange without compelling any mortal, negotiating Grafin Mathilde
    von Sternberg's steep biennial audit and Celeste's Geneva censure price, and facing Alois
    Gruber and chained Ludvik Kral outside the bronze doors of the Winter Conclave."""

    # =========================================================================
    # BEAT 113: Josefstädter Strasse Attic - The Signatory's Ledger
    # =========================================================================
    move_113 = (
        "Advancing forty-five minutes to Wednesday night at 11:30 PM inside Frau Ingrid Steiner's "
        "shuttered Josefstädter Strasse attic, I keep Beatrice Moreau's Savannah wire live beside "
        "Helena's conservation loupe and point directly to the bottom Latin line of Clarisse "
        "Bouchard's 1711 redemption footnote. Noting calmly that Clause Nine's redemption requires "
        "both Beatrice's certified Savannah escrow offset and one surviving 1711 signatory attesting "
        "on Vienna's floor, I ask Celeste openly whether she is prepared to pay Geneva's political "
        "price in full daylight tomorrow morning while Frau Ingrid Steiner brings up Helena's freshly "
        "stitched linen charter spine."
    )

    beat_113_script = (
        "INT. JOSEFSTADTER STRASSE ATTIC ROOM - VIENNA - NIGHT (WEDNESDAY, 11:30 PM)\n\n"
        "Birch logs snap softly inside the tiled stove while sleet taps the dormer eaves. "
        "Celeste reads Clarisse Bouchard's tiny Latin marginalia beneath Helena's loupe, resting "
        "her silver Geneva signet flat beside the crisp 1919 credit tally. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            50,
            {
                "emotional": "raw_penitent_alpine_candor -> cold_unflinching_accountability",
                "knowledge_gained": "attesting_clarisse_bouchard_1711_footnote_exposes_her_to_formal_geneva_censure",
            },
            "Celeste accepted that testifying to Clarisse Bouchard's 1711 redemption footnote in open Conclave will cost her unilateral Geneva enforcement authority",
        )
        + "\n\nCELESTE\n"
        "Read that final clause carefully, Katarina. To redeem your October 1919 slip against "
        "Haus Bruckner's Savannah escrow before the tenth chime, Geneva requires two keys turning "
        "at once: Magistrate Moreau's certified offset off the four hundred million francs in "
        "Georgia, and a surviving original 1711 signatory attesting Clarisse Bouchard's footnote "
        "under oath on Vienna's marble floor.\n"
        "Clarisse is dust, and Alois Gruber would sooner swallow vitriol than confirm his own "
        "trapdoor. That leaves one surviving hand in Europe: mine. When I lay my silver signet "
        "onto that crimson wax tomorrow at ten, Geneva's High Seat will convene an ethics censure "
        "before sundown and strip my unilateral envoy warrant for two years. So be it. Four "
        "centuries of carrying a whip for other people's ledgers ends cleaner in daylight than in "
        "the dark.\n\n"
        "HELENA\n"
        "You are not paying that bill alone, Celeste, and nobody is hiding behind my coat either. "
        "Beatrice, Gabriel, check the exact 1919 statutory redemption math on Savannah record right "
        "now: principal plus one hundred seven years of simple Haus Bruckner commercial interest "
        "comes to eleven million four hundred thousand Swiss francs. Your courtroom safe holds "
        "four hundred million.\n\n"
        "BEATRICE (V.O.)\n"
        "Drafting the Statutory Offset Certificate by hand on Georgia vellum right now, Helena. "
        "Arthur Pendelton and Lukas Steiner are double-checking every exchange decimal, and Marcel "
        "locked our oak street shutters with iron bars.\n\n"
        "GABRIEL (V.O.)\n"
        "Keep one eye on the Viennese street below you, Katarina. Dietrich Hofmann is far too "
        "quiet inside his Forsyth flat tonight, which means he is either packing his trunks or "
        "warming up a midnight surprise before four in the morning.\n\n"
        "Wooden stairs creak once. Uncompelled Frau Ingrid Steiner enters carrying Helena's 1790 "
        "plates newly sewn into sturdy linen boards, glancing once back toward the frosted front "
        "pane. "
        + sc(
            "W",
            "location",
            "vienna_josefstadt_refuge",
            25,
            {
                "access_security": "two_unmarked_haus_bruckner_carriages_watching_josefstadter_strasse_tram_stop",
            },
            "Ingrid Steiner spotted two unmarked Haus Bruckner carriages idling outside the Josefstädter Strasse tram stop",
        )
        + "\n\nINGRID\n"
        "Fresh linen spine, double-stitched with waxed hemp so no Ringstrasse clerk can tear a "
        "page loose in a hurry, Fraulein Bouchard. Also, two black carriages with no livery plates "
        "just parked beside the corner tram stop watching my shop door. My basement coal chute "
        "opens onto Blindengasse if you ladies prefer breakfast at Palais Sternberg without an "
        "escort from Haus Bruckner."
    )

    beat_113 = {
        "turn_metadata": {
            "beat_id": 113,
            "scene_title": "The Signatory's Ledger",
            "location_id": "vienna_josefstadt_refuge",
            "in_world_timestamp": "2026-12-02T23:30:00Z",
            "in_world_day_label": "Wednesday, Dec 02, 2026 - 11:30 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "45 minutes",
            "calendar_check": "Advances monotonically +45m from Beat 112 (22:45 -> 23:30 UTC, Wednesday Dec 02, 2026); 10h 30m remain to 10:00 AM Vienna / 4:00 AM Savannah collision.",
            "why_cut_here": "Locks the two-continent Clause Nine legal mechanism, establishes Celeste's real permanent cost (two-year Geneva enforcement censure), and reveals Haus Bruckner surveillance tightening outside Ingrid Steiner's bookbindery.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Helena need Celeste's sworn 1711 attestation and Beatrice's certified Savannah offset; Gruber's watchers want to bottle them inside Josefstadt.",
                    "what_if_they_fail": "Without both keys turning before the tenth chime at 10:00 AM, Clause Nine voids Helena's Eighth Seat and releases Hofmann's 400M francs.",
                    "why_now": "Ten and a half hours remain before the Winter Conclave bell and Haus Bruckner's unmarked carriages just arrived outside Ingrid's door.",
                },
                "value_charge_flip": "redemption_plan: hopeful_discovery -> sharply_costed_and_under_surveillance",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (10h 30m to 10:00 AM bell), trg_vienna_eighth_peer_proxy_bond (155.03h / 168.0h elapsed).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Discharging Katarina's 1919 slip legally demands Celeste sacrifice her unilateral Geneva envoy authority while Gruber puts surveillance on Josefstadt and Hofmann plots in Savannah; SHOULD: Both continents must hold the line without touching an innocent mortal mind.",
            "pressure_and_dilemma": "Accepting Celeste's attestation saves Helena's Eighth Seat and Katarina's freedom but permanently alters Geneva's power map and signals Gruber that Josefstadt is compromised.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "10h 30m to Dec 3 10:00 AM Conclave; Clause Nine redemption footnote now mapped to 11.4M franc offset plus Celeste's 1711 attestation.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "155.03h / 168.0h elapsed; Haus Bruckner's 400M francs in Beatrice's safe serve simultaneously as Safe-Conduct Surety and Clause Nine discharge collateral.",
                },
            ],
            "who_knows_what": {
                "npc_celeste": {
                    "knows": [
                        "Attesting Clarisse Bouchard's 1711 footnote under oath will trigger a formal two-year Geneva enforcement censure against her",
                        "Beatrice Moreau is drafting the 11.4M franc Statutory Offset Certificate in Savannah",
                    ],
                    "falsely_believes": ["Haus Bruckner's carriages outside Ingrid's shop are merely routine intimidation"],
                    "hides": ["Quiet iron relief finally choosing clean accountability over four centuries of covert enforcer impunity"],
                    "must_not_know": ["That Dietrich Hofmann is already preparing an ex parte pre-dawn federal courier move on River Street Exchange in ninety minutes"],
                },
                "npc_ingrid_steiner": {
                    "knows": [
                        "Two unmarked black carriages are watching her Josefstädter Strasse storefront",
                        "Her hand-bound linen spine will keep Helena's historical charters intact at tomorrow's banking hearing",
                    ],
                    "falsely_believes": ["The carriages belong solely to arrogant Ringstrasse private-bank detectives"],
                    "hides": ["Stubborn Viennese pride helping her son's Georgia allies slip out through her Blindengasse coal chute"],
                    "must_not_know": ["Anything about vampires, blood-oaths, or supernatural compulsion"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Clarisse's redemption figure stands at 11.4M Swiss francs against Hofmann's 400M franc Savannah escrow",
                        "Dietrich Hofmann has gone suspiciously silent inside his Forsyth Park flat",
                    ],
                    "falsely_believes": ["Hofmann will strike after 2:00 AM rather than at 1:15 AM with a federal maritime courier"],
                    "hides": ["Coiled midnight vigilance standing watch just inside River Street Exchange's iron doors"],
                    "must_not_know": ["What price Mathilde von Sternberg plans to demand at Palais Sternberg before roll-call"],
                },
            },
            "cause_and_effect": "Helena and Celeste uncover Clarisse's redemption math requiring Celeste's sworn 1711 testimony -> Because Ingrid spots Haus Bruckner carriages watching Josefstadt -> They plan an early Blindengasse exit to Palais Sternberg while Savannah braces for Hofmann's midnight play.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Weep dramatically about sacrificing her career for friendship.",
                    "original_chosen_reaction": "Calculate the exact two-year Geneva enforcement censure like an alpine banker settling an overdue invoice and accept it dryly without self-pity.",
                    "new_light_reframe": "Elevates Celeste's redemption into genuine adult accountability with permanent institutional weight.",
                    "voice_fingerprint_check": "Dry, aristocratic, surgical alpine jurist.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Celeste accept permanent political cost and Ingrid offer a coal-chute exit freely without a drop of compulsion anchors her steadiness completely.",
                    "whole_life_pressure": "Ten hours until roll-call; must keep the transatlantic wire open through Savannah's midnight hours.",
                    "sensory_perceptions": {
                        "sight": "Waxed hemp stitches gleaming clean along Helena's freshly bound 1790 linen folio.",
                        "hearing": "Sleet ticking against dormer glass above Beatrice's crisp transatlantic voice.",
                        "touch_and_kinesthetics": "Warm brass stovetop edge steadying her scarred left palm.",
                        "smell": "Birchwood smoke, hide glue, and bitter vervain steam.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Standing alone on Forsyth balcony in Beat 1 hiding behind Helena's stolen brooch instead of a circle of equals."],
                    "emotions": {
                        "surface_emotion": "razor_quiet_steadiness",
                        "hidden_underlying_emotion": "deep_unflinching_respect_for_celestes_candor_and_ingrids_courage",
                    },
                    "needs": ["Keep Beatrice's Savannah safe unbroken until 4:00 AM EST", "Secure Mathilde von Sternberg's morning floor backing"],
                    "intentions": "Await player move advancing through the night to Savannah's 1:15 AM pre-dawn ambush.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Three centuries of covert Geneva privilege feel suddenly lighter once named plainly in front of Helena and Katarina.",
                    "whole_life_pressure": "Must draft her official Geneva Observer cable reservation before sunrise so Gruber cannot jam the Conclave floor line.",
                    "sensory_perceptions": {
                        "sight": "Her own silver signet resting beside Clarisse Bouchard's 1711 crimson wax copy.",
                        "hearing": "Ingrid Steiner's brisk footsteps descending back to her bookbindery.",
                        "touch_and_kinesthetics": "Old Beat 39 collarbone scar pulling faintly in the Vienna frost.",
                        "smell": "Beeswax, linen thread, and cold snow.",
                        "taste": "Bitter black tea.",
                    },
                    "triggered_memories": ["Signing the 1711 Concordat in Vienna thinking secrecy kept the world orderly."],
                    "emotions": {
                        "surface_emotion": "composed_alpine_resolve",
                        "hidden_underlying_emotion": "unexpected_relief_trading_hidden_power_for_clean_standing",
                    },
                    "needs": ["Protect the transatlantic Geneva cable tomorrow morning", "Endure Mathilde von Sternberg's inevitable morning reckoning"],
                    "intentions": "Draft the official Geneva High Seat cable dispatch authorization right now on Ingrid's desk.",
                    "internal_monologue": "Two years stripped of unilateral enforcement powers is a cheap tariff for cleaning a three-hundred-year stain off my own seal. Tomorrow at ten, Alois Gruber learns I do not hide behind old ink anymore.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain tea keeps her thoughts bright and cool as her artisan hands test Ingrid's waxed hemp stitches.",
                    "whole_life_pressure": "Less than eleven hours until her grandmother's Georgia studio and Savannah's entire maritime charter face Seven-House judgment.",
                    "sensory_perceptions": {
                        "sight": "Crisp 11.4M franc statutory math inked in neat columns beside Marcel's German-silver dividers.",
                        "hearing": "Gabriel's low protective warning crackling calmly from four thousand miles west.",
                        "touch_and_kinesthetics": "Sturdy linen boards warm between her fingertips.",
                        "smell": "Vervain herbs, old cotton paper, and pine smoke.",
                        "taste": "Herbal tea.",
                    },
                    "triggered_memories": ["Binding restoration portfolios beside her grandmother on Bull Street before any of this began."],
                    "emotions": {
                        "surface_emotion": "calm_craftsman_command",
                        "hidden_underlying_emotion": "fierce_determination_to_bring_everyone_home_clean",
                    },
                    "needs": ["Keep Katarina at her side through ten o'clock", "Ensure Margot and Marcel's Savannah livelihoods unfreeze tomorrow"],
                    "intentions": "Pack the newly bound folio and confirm tomorrow's 8:40 AM Blindengasse departure for Palais Sternberg.",
                    "internal_monologue": "Ingrid sewed this spine so tight Alois Gruber could hit it with a gavel all morning and not tear a single folio. Hold that safe, Gabriel. We are almost at the bell.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_dietrich_hofmann",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Chilled Viennese pride stings from Lukas Steiner's Beat 105 cable trace; he refuses to sit idle waiting for four o'clock.",
                    "whole_life_pressure": "5:30 PM Wednesday in Savannah; his retained federal maritime courier and Zurich commercial notary are assembling at his Forsyth Park flat.",
                    "sensory_perceptions": {
                        "sight": "Freshly notarized ex parte federal diplomatic property demand stamped for 1:15 AM service.",
                        "hearing": "Rain pattering steadily against Forsyth Park live oaks.",
                        "touch_and_kinesthetics": "Silver fountain pen cool inside his leather gloves.",
                        "smell": "Wet Spanish moss and Austrian cologne.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Watching Beatrice Moreau snap his passport inside her steel safe in Beat 93."],
                    "emotions": {
                        "surface_emotion": "silk_edged_legal_aggression",
                        "hidden_underlying_emotion": "quiet_alarm_suspecting_moreau_found_a_way_to_weaponize_the_escrow_before_ten",
                    },
                    "needs": ["Force physical access to Beatrice Moreau's courtroom safe before Savannah finishes certifying any Clause Nine offset"],
                    "intentions": "March down to River Street Exchange at 1:15 AM EST with a federal maritime courier and a Zurich bank injunction.",
                    "internal_monologue": "Moreau thinks I will stand politely on her porch until four in the morning while she writes a Clause Nine offset off my own safe. Let her argue jurisdiction with a federal maritime courier at one-fifteen.",
                    "offscreen_activity": "Inside his rented Forsyth Park flat, Dr. Dietrich Hofmann briefs an uncompelled federal maritime courier and a Zurich commercial notary to serve an emergency 1:15 AM ex parte seizure writ on River Street Exchange.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_113_script},
        "player_handoff": {
            "active_dilemma": "Celeste has accepted a formal two-year Geneva censure to attest Clarisse Bouchard's 1711 footnote, Haus Bruckner carriages are watching Josefstädter Strasse, and Gabriel senses Dietrich Hofmann moving early in Savannah.",
            "prompt": "Advancing seven hours and forty-five minutes to Thursday at 7:15 AM Vienna / 1:15 AM Savannah as Beatrice Moreau's open line bursts alive with Dietrich Hofmann arriving early outside River Street Exchange flanked by a federal maritime courier and Zurich notary, how do you coordinate Savannah's uncompelled defense from Vienna without breaking a single sanctuary rule?",
        },
    }

    # =========================================================================
    # BEAT 114: Midnight on River Street (7:15 AM Vienna / 1:15 AM Savannah)
    # =========================================================================
    move_114 = (
        "Advancing seven hours and forty-five minutes to Thursday morning at 7:15 AM in Vienna, "
        "which is 1:15 AM dark rain in Savannah, I snap straight to Beatrice Moreau's crackling "
        "transatlantic speaker beside Helena as Dietrich Hofmann marches onto River Street Exchange's "
        "granite steps nearly three hours early with a federal maritime courier and Zurich notary. "
        "Speaking crisply into the open speaker so Gabriel and Beatrice keep every Savannah mortal "
        "100 percent uncompelled, I urge Lukas Steiner to put Beat 105's notarized 419-HB breach-of-"
        "sanctuary probation docket straight into the federal courier's hands before Hofmann can "
        "claim diplomatic immunity over the steel safe."
    )

    beat_114_script = (
        "INT. JOSEFSTADTER STRASSE ATTIC ROOM - VIENNA - DAWN (THURSDAY, 7:15 AM CET / 1:15 AM EST)\n\n"
        "Blue Vienna dawn glints off snow-laden roofs while Beatrice Moreau's encrypted tabletop "
        "speaker carries the hard smack of Georgia rain and heavy knocking against oak double "
        "doors four thousand miles away. "
        + sc(
            "W",
            "location",
            "river_street_exchange",
            50,
            {
                "atmosphere": "rain_lashed_1am_portico_standoff_over_400m_franc_safe",
                "access_security": "iron_shuttered_chambers_defended_by_beatrice_gabriel_and_uncompelled_savannah_circle",
            },
            "Dietrich Hofmann arrived nearly three hours early at River Street Exchange with a federal maritime courier and Zurich notary",
        )
        + "\n\nHOFMANN (V.O.)\n"
        "Open your granite vestibule, Magistrate Moreau. It is one-fifteen in the morning, and "
        "this federal maritime courier holds an emergency ex parte petition declaring Haus "
        "Bruckner's four hundred million francs contested Austrian diplomatic property. Hand over "
        "your steel safe key now before Zurich freezes your municipal wire lines.\n\n"
        "BEATRICE (V.O.)\n"
        "Keep your umbrella off my flagstones, Doctor Hofmann! This portico sits under Georgia "
        "Superior Court Sanctuary Jurisdiction and dual Savannah-Geneva escrow seal. Counselor "
        "Pendelton, Mr. Steiner, step forward under the porch lamp and hand this federal officer "
        "our certified Sunday order!\n\n"
        "Rain hisses over the line as crisp footsteps cross wet brick, followed by the unmistakable "
        "snap of Lukas Steiner's uncompelled Austrian-accented baritone reading off stamped paper. "
        + sc(
            "M",
            "person_or_agent",
            "npc_lukas_steiner",
            50,
            {
                "emotional": "quiet_unshakeable_dignity -> clear_eyed_fearless_civic_defiance",
                "knowledge_gained": "federal_maritime_courier_honored_beat_105_probation_order_against_hofmann",
            },
            "Uncompelled Lukas Steiner stood openly on River Street Exchange's steps and served Hofmann's federal courier with Beat 105's notarized 419-HB probation order",
        )
        + "\n\nLUKAS STEINER (V.O.)\n"
        "Officer, look at Exhibit Four before you touch that brass latch. Your petitioner forfeited "
        "uncontested diplomatic status Sunday afternoon when Chatham County traced commercial "
        "telex prefix four-one-nine-HB straight to his Forsyth Park flat violating federal harbor "
        "sanctuary probation. Serve an unlawful raid on Magistrate Moreau's safe tonight, and your "
        "own federal marshal badge goes onto Judge Moreau's contempt calendar by nine.\n\n"
        "MARCEL (V.O.)\n"
        "And just so we are square, buddy, Dr. Margot Beauchamp and half of Bay Street are "
        "standing right behind this iron grille filming every badge number under streetlamp. "
        "You still want to pry open a Georgia judge's safe at one-twenty in the morning?\n\n"
        "Heavy wet footsteps retreat back down granite stairs. Hofmann's silk-cold voice drops "
        "razor-close to the brass grille. "
        + sc(
            "M",
            "person_or_agent",
            "npc_dietrich_hofmann",
            50,
            {
                "emotional": "hairline_chilled_calculation -> cold_cornered_ruthlessness",
                "knowledge_gained": "savannah_mortals_and_beatrice_blocked_his_115am_seizure_leaving_only_the_4am_zurich_relay_freeze",
            },
            "Blocked by uncompelled Lukas Steiner and Beatrice Moreau, Hofmann pivoted to a 3:55 AM Zurich bank relay injunction",
        )
        + "\n\nHOFMANN (V.O.)\n"
        "Charming lowcountry theater, Lukas. Enjoy your borrowed Georgia rain. Magistrate Moreau, "
        "at three fifty-five sharp Zurich triggers a five-minute municipal commercial wire hold on "
        "every bank ticker leaving Chatham County. Try certifying a single franc across the sea "
        "at four o'clock when your telephone lines go dead.\n\n"
        "GABRIEL (V.O.)\n"
        "He just told us his last card, Katarina. Hofmann cannot touch the safe, so he and Gruber "
        "plan to kill Savannah's commercial wire five minutes before ten o'clock. Tell Celeste we "
        "need Geneva's direct diplomatic cable open inside Palais Bruckner before nine-fifty."
    )

    beat_114 = {
        "turn_metadata": {
            "beat_id": 114,
            "scene_title": "Midnight on River Street",
            "location_id": "vienna_josefstadt_refuge",
            "in_world_timestamp": "2026-12-03T07:15:00Z",
            "in_world_day_label": "Thursday, Dec 03, 2026 - 7:15 AM CET / 1:15 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 45 minutes",
            "calendar_check": "Advances monotonically +7h 45m from Beat 113 (Wed 23:30 -> Thu 07:15 UTC, Dec 03, 2026); 2h 45m remain to 10:00 AM Vienna / 4:00 AM Savannah collision.",
            "why_cut_here": "Pays off Gabriel's Beat 112 false belief (Hofmann strikes at 1:15 AM instead of waiting politely), showcases uncompelled Lukas Steiner, Marcel, Margot, and Beatrice holding the safe cleanly, and unveils Hofmann and Gruber's lethal 3:55 AM wire-blackout ambush!",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hofmann wants premature physical seizure of the 400M franc safe; Beatrice, Gabriel, and uncompelled Lukas Steiner want to hold escrow intact until 4:00 AM.",
                    "what_if_they_fail": "If Hofmann breaks the safe or jams the 3:55 AM wire, Vienna receives no certified offset and Clause Nine strips Helena's Eighth Seat.",
                    "why_now": "Two hours and forty-five minutes remain to roll-call and Hofmann just exposed Vienna's wire-cut ambush.",
                },
                "value_charge_flip": "savannah_safe_security: ambushed -> defended_cleanly_but_wire_relay_threatened",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (2h 45m to 10:00 AM bell), trg_vienna_eighth_peer_proxy_bond (162.78h / 168.0h elapsed).",
                "someone_behaves_badly": "Dietrich Hofmann attempts a 1:15 AM ex parte federal raid on Beatrice Moreau's safe and sneers at passportless whistleblower Lukas Steiner.",
            },
            "core_problem": "IS: Savannah defeated Hofmann's 1:15 AM raid cleanly with zero compulsion, but Hofmann's 3:55 AM Zurich commercial wire hold threatens to blind Vienna right before roll-call; SHOULD: Celeste must route Beatrice's offset over Geneva's immune High Seat diplomatic cable while Katarina and Helena win Mathilde von Sternberg at 8:40 AM.",
            "pressure_and_dilemma": "Commercial Chatham County bank lines will freeze at 3:55 AM EST / 9:55 AM CET, forcing total reliance on Celeste's official Geneva cable inside Gruber's own palace.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "2h 45m to Conclave bell; Hofmann reveals Vienna's coordinated 9:55 AM wire-blackout gambit.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "162.78h / 168.0h elapsed; Beat 105 Exception 2 probation order stops Hofmann's federal courier cold on River Street Exchange's steps.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Uncompelled Lukas Steiner, Beatrice, Marcel, and Margot repelled Hofmann's 1:15 AM federal courier cleanly",
                        "Zurich will freeze Chatham County commercial bank tickers at 3:55 AM EST / 9:55 AM CET",
                    ],
                    "falsely_believes": ["Geneva's High Seat diplomatic cable inside Palais Bruckner cannot be touched physically by Gruber's clerks"],
                    "hides": ["Fierce pride watching ordinary uncompelled Savannah citizens hold the line against a two-century Viennese predator"],
                    "must_not_know": ["What personal concession Mathilde von Sternberg will extract from Helena and Celeste in eighty-five minutes"],
                },
                "npc_lukas_steiner": {
                    "knows": [
                        "Facing down Hofmann on wet Savannah brick protected Beatrice Moreau's safe under Georgia law",
                        "He has permanently burned every bridge back to Haus Bruckner's Vienna chancery",
                    ],
                    "falsely_believes": ["Hofmann is simply a brutal Austrian merchant-bank attorney using Zurich regulatory tricks"],
                    "hides": ["Cold morning chill worrying whether his mother Ingrid in Vienna is safe from Haus Bruckner's retaliation"],
                    "must_not_know": ["That his mother Ingrid just sheltered Helena and Katarina upstairs and mapped their Blindengasse escape"],
                },
                "npc_dietrich_hofmann": {
                    "knows": [
                        "His 1:15 AM ex parte seizure failed without scratching Beatrice's steel safe",
                        "His 3:55 AM Zurich commercial ticker hold is armed and synced with Gruber's Conclave Rule Three switchboard cut",
                    ],
                    "falsely_believes": ["Beatrice Moreau has no non-commercial diplomatic transmission channel capable of reaching Palais Bruckner's floor at 10:00 AM"],
                    "hides": ["Sharp wounded vanity at being humiliated publicly by his own former junior attache Lukas Steiner"],
                    "must_not_know": ["That Celeste de Montclair is already locking Geneva's High Seat diplomatic ticker onto Beatrice's courtroom line"],
                },
            },
            "cause_and_effect": "Hofmann attempts an early 1:15 AM ex parte federal raid on Beatrice's safe -> Because uncompelled Lukas Steiner and Beatrice repel him using Beat 105's 419-HB probation order -> Hofmann reveals his 3:55 AM Zurich commercial wire hold, giving Katarina and Celeste ninety minutes to lock Geneva's diplomatic cable before roll-call.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lukas_steiner",
                    "obvious_cliche_reaction": "Cower behind Gabriel and let vampires intimidate the federal courier.",
                    "original_chosen_reaction": "Step directly under the wet porch lamp with Arthur's stamped Beat 105 docket and dismantle Hofmann's federal writ using crisp administrative law.",
                    "new_light_reframe": "Completes Lukas Steiner's Season 2 arc from intimidated junior clerk to sovereign, uncompelled civic whistleblower.",
                    "voice_fingerprint_check": "Exact, measured Graz appellate lawyer speaking crisp statutory English.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Gabriel's dry certainty and uncompelled Lukas Steiner dismantle Hofmann's writ confirms every instinct she trusted when she left compulsion behind.",
                    "whole_life_pressure": "Must exit via Ingrid's Blindengasse coal chute within forty minutes to make Mathilde von Sternberg's 8:40 AM pre-conclave table.",
                    "sensory_perceptions": {
                        "sight": "Snow pale blue across Josefstädter Strasse roofs while Celeste scribbles Geneva cable codes.",
                        "hearing": "Savannah rain hammering granite portico steps over the encrypted speaker.",
                        "touch_and_kinesthetics": "Warm wool coat sleeve brushed clean against her scarred palm.",
                        "smell": "Fresh Vienna coffee and pine stove ash.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Compelling Raymond Cleary in Beat 6 out of habit, contrasted with watching Lukas Steiner stand free today."],
                    "emotions": {
                        "surface_emotion": "ice_bright_tactical_focus",
                        "hidden_underlying_emotion": "fierce_warm_devotion_hearing_gabriel_hold_their_home_front_clean",
                    },
                    "needs": ["Lock Celeste's Geneva High Seat cable straight into Beatrice's bench", "Close Mathilde von Sternberg's floor coalition at 8:40 AM"],
                    "intentions": "Await player move slipping down Blindengasse to Palais Sternberg.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Margot and Marcel stand openly under Savannah rain steadies every ounce of pre-conclave adrenaline.",
                    "whole_life_pressure": "Less than three hours until Vienna's Seven Houses open the bronze doors.",
                    "sensory_perceptions": {
                        "sight": "Her grandfather's brass seal and Ingrid's linen-bound 1790 folio packed tight inside her leather satchel.",
                        "hearing": "Marcel's gritty Savannah drawl chasing off a federal courier over speaker.",
                        "touch_and_kinesthetics": "Warm steel thermos tucked inside her wool coat pocket.",
                        "smell": "Vervain steam and cold winter frost.",
                        "taste": "Sharp lemon vervain.",
                    },
                    "triggered_memories": ["Marcel handing her his newly boxed German-silver dividers at the rainy airfield in Beat 96."],
                    "emotions": {
                        "surface_emotion": "clear_eyed_savannah_grit",
                        "hidden_underlying_emotion": "fierce_gratitude_for_every_free_neighbor_standing_behind_her",
                    },
                    "needs": ["Meet Grafin Mathilde von Sternberg at 8:40 AM and win moderate Vienna votes without surrendering Savannah's sovereignty"],
                    "intentions": "Slip through Ingrid's Blindengasse passage with Katarina and Celeste right now.",
                    "internal_monologue": "Lukas Steiner just beat Dietrich Hofmann on our front steps with nothing but stamped paper and backbone. Now it is our turn inside Palais Sternberg.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_mathilde_sternberg",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Still furious at discovering Celeste de Montclair hid her 1711 crimson seal for three centuries; intends to extract a real price before backing Clarisse Bouchard's heir.",
                    "whole_life_pressure": "Two hours until Winter Conclave roll-call; three moderate Vienna houses await her breakfast signal.",
                    "sensory_perceptions": {
                        "sight": "Franziska Hofer setting the unsealed 1790 Counter-Annex cleanly beside silver coffee pots.",
                        "hearing": "Snow shovels scraping Palais Sternberg's courtyard cobbles.",
                        "touch_and_kinesthetics": "Heavy silver-fox signet ring cool against porcelain.",
                        "smell": "Roasted Viennese coffee and cold winter lilies.",
                        "taste": "Black espresso.",
                    },
                    "triggered_memories": ["Listening to Alois Gruber preach institutional purity while hiding Heinrich Bruckner's 1790 ledger."],
                    "emotions": {
                        "surface_emotion": "glacial_pragmatic_command",
                        "hidden_underlying_emotion": "sharp_delight_holding_the_exact_swing_vote_both_sides_desperately_need",
                    },
                    "needs": ["Force symmetrical biennial audit terms on Savannah and formal two-year enforcement censure on Celeste before pledging House Sternberg's floor vote"],
                    "intentions": "Test Helena Bouchard and Katarina Petrova face-to-face at 8:40 AM in Palais Sternberg's conservatory.",
                    "internal_monologue": "If Celeste de Montclair and Clarisse Bouchard's heir want House Sternberg to break Haus Bruckner's neck at ten o'clock, neither Geneva nor Savannah walks out of this conservatory paying zero tariff.",
                    "offscreen_activity": "Inside Palais Sternberg's snow-lit conservatory, Grafin Mathilde von Sternberg reviews the unsealed 1790 Counter-Annex with uncompelled Archivist Franziska Hofer and drafts her steep reciprocal audit and Geneva censure terms ahead of Helena and Katarina's 8:40 AM arrival.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_114_script},
        "player_handoff": {
            "active_dilemma": "Uncompelled Lukas Steiner and Beatrice Moreau defeated Hofmann's 1:15 AM raid cleanly, exposing Vienna's 3:55 AM commercial wire blackout; now only Celeste's Geneva High Seat cable and Grafin Mathilde von Sternberg's swing coalition stand between Helena and ten o'clock.",
            "prompt": "Advancing one hour and twenty-five minutes to Thursday at 8:40 AM inside Palais Sternberg's glass conservatory after slipping cleanly past Haus Bruckner's carriages through Ingrid's Blindengasse lane, how do you meet Grafin Mathilde von Sternberg's ruthless price alongside Helena, Celeste, and uncompelled Archivist Franziska Hofer?",
        },
    }

    # =========================================================================
    # BEAT 115: Palais Sternberg Conservatory - The Swing Peer's Tariff
    # =========================================================================
    move_115 = (
        "Advancing one hour and twenty-five minutes to Thursday morning at 8:40 AM after slipping "
        "past Haus Bruckner's parked carriages through Frau Ingrid Steiner's Blindengasse coal lane, "
        "I step into Palais Sternberg's frost-rimmed glass conservatory beside Helena and Celeste "
        "where Grafin Mathilde von Sternberg waits with uncompelled Chief Archivist Franziska Hofer. "
        "Setting Celeste's Geneva High Seat cable dispatch authorization openly beside our bound "
        "1790 folio, I meet Sternberg's cold aristocratic gaze straight without a trace of velvet "
        "flattery and let Helena counter whatever tariff House Sternberg demands for breaking Alois "
        "Gruber's conservative bloc at ten."
    )

    beat_115_script = (
        "INT. PALAIS STERNBERG - GLASS CONSERVATORY - MORNING (THURSDAY, 8:40 AM CET)\n\n"
        "White winter light glares through frosted iron panes onto dark mahogany. Grafin Mathilde "
        "von Sternberg ignores Celeste's outstretched folio entirely, tapping a single crisp "
        "parchment sheet beside uncompelled Archivist Franziska Hofer's porcelain cup. "
        + sc(
            "M",
            "person_or_agent",
            "npc_mathilde_sternberg",
            50,
            {
                "emotional": "glacial_vindicated_rupture_with_gruber -> ruthless_opportunistic_leverage",
                "knowledge_gained": "celeste_is_ready_to_accept_formal_geneva_censure_and_helena_insists_on_reciprocal_atlantic_oversight",
            },
            "Grafin Mathilde von Sternberg demanded a steep real price for House Sternberg's swing coalition: formal Geneva censure for Celeste and biennial Atlantic ledger oversight",
        )
        + "\n\nSTERNBERG\n"
        "Sit down, Frau Petrova, and spare me appeals to justice. Justice does not keep House "
        "Sternberg's Adriatic grain hulls insured. Celeste de Montclair concealed her own 1711 "
        "crimson seal from this Directorate for three hundred years, and now you expect my moderate "
        "houses to shatter Alois Gruber's bloc at ten o'clock out of warm Georgia sentiment?\n"
        "Here is my price, inked and non-negotiable. First, Celeste signs a formal Geneva High "
        "Seat censure motion right on the floor stripping her unilateral hunter-envoy warrant for "
        "two full years. Second, Savannah's Magnolia Vault submits its Atlantic shipping ledgers "
        "to a biennial joint Vienna-Geneva charter audit beginning ninety days from today. Refuse "
        "either clause, and House Sternberg abstains while Clause Nine eats your chair whole.\n\n"
        "CELESTE\n"
        "Write my two-year censure in black iron ink, Mathilde. I drafted half the text myself "
        "at midnight. Provided Geneva's High Seat cable stays legally live on the floor until ten-"
        "fifteen so Beatrice Moreau's Savannah redemption offset lands untouched.\n\n"
        "HELENA\n"
        "Wait one minute, Grafin von Sternberg. You want Savannah's Magnolia Vault audited every "
        "two years under bright Vienna daylight? Done, on one strict Savannah condition: make that "
        "audit reciprocal down to the last copper penny. Every time Vienna audits Bull Street and "
        "Bay Street, Savannah's Eighth Sovereign Peer audits Vienna's Seven-House Atlantic shipping "
        "ledgers on the exact same docket. Equal peers read each other's books, or we walk into "
        "that hall alone.\n\n"
        "Across the frosted glass table, uncompelled Franziska Hofer suppresses a sharp flicker of "
        "archival approval while Mathilde von Sternberg studies Helena's unblinking twenty-six-"
        "year-old eyes for three clipped seconds, then unscrews her silver fountain pen. "
        + sc(
            "M",
            "person_or_agent",
            "npc_franziska_hofer",
            25,
            {
                "emotional": "clear_eyed_uncompelled_archival_awe -> crisp_institutional_backbone",
                "knowledge_gained": "helena_secured_reciprocal_biennial_audit_parity_with_house_sternberg",
            },
            "Uncompelled Archivist Franziska Hofer witnessed Helena lock reciprocal biennial audit parity with House Sternberg",
        )
        + "\n\nHOFER\n"
        "Reciprocal Atlantic auditing eliminates forty percent of Haus Bruckner's hidden brokerage "
        "surcharges on Adriatic hulls, Grafin. As Chief Vault Archivist, I will certify the exact "
        "parity language before roll-call.\n\n"
        "STERNBERG\n"
        "Clarisse Bouchard's teeth inside a Savannah restorer's coat. Signed, Fraulein Bouchard. "
        "Deliver Beatrice Moreau's Savannah offset before the tenth chime finishes, and House "
        "Sternberg brings two wavering houses straight across the marble with us."
    )

    beat_115 = {
        "turn_metadata": {
            "beat_id": 115,
            "scene_title": "The Swing Peer's Tariff",
            "location_id": "vienna_palais_sternberg_salon",
            "in_world_timestamp": "2026-12-03T08:40:00Z",
            "in_world_day_label": "Thursday, Dec 03, 2026 - 8:40 AM CET / 2:40 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 25 minutes",
            "calendar_check": "Advances monotonically +1h 25m from Beat 114 (07:15 -> 08:40 UTC, Thursday Dec 03, 2026); 1h 20m remain to Conclave bell.",
            "why_cut_here": "Delivers genuine character friction (Mathilde von Sternberg behaving unsentimentally and demanding steep permanent costs), establishes Celeste's two-year censure and Helena's reciprocal biennial audit (planting Season 3's governance engine organically!), and locks House Sternberg's floor coalition.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Sternberg wants Geneva's leash clipped and Savannah audited; Helena wants reciprocal Eighth-Peer parity and Sternberg's swing bloc.",
                    "what_if_they_fail": "Without Sternberg's moderate coalition, even defeating Clause Nine leaves Gruber enough votes to bury Savannah's maritime unfreeze.",
                    "why_now": "Eighty minutes remain until Palais Bruckner's bronze bell rings ten.",
                },
                "value_charge_flip": "vienna_coalition: uncertain -> forged_at_permanent_political_cost",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (1h 20m to Conclave), trg_vienna_eighth_peer_proxy_bond (164.20h / 168.0h elapsed).",
                "someone_behaves_badly": "Grafin Mathilde von Sternberg snubs Celeste coldly over her hidden 1711 crimson seal and holds House Sternberg's swing vote hostage for permanent institutional concessions.",
            },
            "core_problem": "IS: Winning Vienna's moderate swing peers requires permanent, un-erasable institutional prices on both Celeste and Savannah; SHOULD: Helena must negotiate equal reciprocal dignity rather than accepting tributary status.",
            "pressure_and_dilemma": "Accepting one-sided audits would turn Savannah into Vienna's vassal; insisting on reciprocal audits risks alienating Sternberg eighty minutes before roll-call.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "80 minutes to 10:00 AM roll-call; Sternberg pledges three moderate houses conditional on reciprocal biennial audit and Beatrice's offset landing before stroke ten.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "164.20h / 168.0h elapsed; Celeste locks Geneva's diplomatic cable directly into the parity terms so Beatrice's 400M franc offset bypasses Zurich's 3:55 AM commercial hold.",
                },
            ],
            "who_knows_what": {
                "npc_mathilde_sternberg": {
                    "knows": [
                        "Celeste signed onto her own two-year Geneva censure without flinching",
                        "Helena's reciprocal biennial audit actually breaks Haus Bruckner's hidden brokerage toll on Adriatic hulls",
                    ],
                    "falsely_believes": ["Alois Gruber will accept parliamentary defeat gracefully once Clause Nine is redeemed"],
                    "hides": ["Genuine sharp admiration watching a twenty-six-year-old Georgia art restorer negotiate like an eighteenth-century maritime peer"],
                    "must_not_know": ["That Gruber intends to trigger Conclave Rule Three's physical switchboard cut AND that Ludvik Kral bought a junior bailiff inside Palais Bruckner"],
                },
                "npc_franziska_hofer": {
                    "knows": [
                        "She is 100% free and uncompelled certifying the reciprocal parity clause on archival conscience",
                        "Heinrich Bruckner's unsealed 1790 Counter-Annex sits ready for floor verification",
                    ],
                    "falsely_believes": ["Palais Bruckner's floor clerks will respect Celeste's Geneva cable jack automatically"],
                    "hides": ["Quiet professional excitement seeing Haus Bruckner's three-century archival monopoly finally broken open"],
                    "must_not_know": ["That Katarina ever planted or dissolved trg_hofer_bruckner_seal_countersign on her"],
                },
                "npc_celeste": {
                    "knows": [
                        "Her unilateral Geneva hunter-envoy era ends formally on Vienna's marble floor at 10:00 AM",
                        "Sternberg's three moderate houses will cross the floor once Beatrice's offset prints",
                    ],
                    "falsely_believes": ["Gruber's only remaining barrier is Clause Nine plus the commercial bank wire hold"],
                    "hides": ["Quiet steely focus wondering what final physical card Ludvik Kral is carrying behind Ernst Lindner's iron"],
                    "must_not_know": ["That Gruber already filed a secondary 1919 New Orleans estate probate notice waiting outside the bronze doors"],
                },
            },
            "cause_and_effect": "Sternberg demands permanent political costs for breaking Gruber's bloc -> Because Celeste accepts two-year censure and Helena counters with reciprocal biennial audit parity -> Sternberg signs on with uncompelled Hofer's certification, forging a real parliamentary majority while planting Season 3's Atlantic governance framework.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_mathilde_sternberg",
                    "obvious_cliche_reaction": "Cheerfully join the heroes out of noble admiration.",
                    "original_chosen_reaction": "Demand hard geopolitical concessions from both Celeste and Helena and only sign once Franziska Hofer confirms Helena's reciprocal counter-clause financially benefits House Sternberg's Adriatic hulls.",
                    "new_light_reframe": "Keeps Vienna's politics ruthlessly HBO-real, grounded in shipping ledgers and power parity rather than fairytale altruism.",
                    "voice_fingerprint_check": "Unsentimental, razor-sharp Habsburg shipping magnate.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Helena stand unblinking across Sternberg's mahogany table and win reciprocal parity makes her realize Helena never needed a velvet shield — only an open table.",
                    "whole_life_pressure": "One hour until Palais Bruckner's bronze doors open; must keep watch on both Gruber and chained Ludvik Kral in the vestibule.",
                    "sensory_perceptions": {
                        "sight": "Silver-fox wax drying bright red on Mathilde von Sternberg's signed parity sheet.",
                        "hearing": "Hofer's brisk boots gathering the certified 1790 Counter-Annex.",
                        "touch_and_kinesthetics": "Warm linen folio weight resting steady under her arm.",
                        "smell": "Cold conservatory glass, espresso, and pine frost.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Helena returning her sapphire brooch gaze in Marcel's cellar back in Beat 5, refusing to blink even on night one."],
                    "emotions": {
                        "surface_emotion": "cool_admiring_composure",
                        "hidden_underlying_emotion": "deep_quiet_pride_standing_as_sworn_advocate_beside_a_true_sovereign_equal",
                    },
                    "needs": ["Enter Palais Bruckner cleanly before 9:45 AM", "Anticipate Gruber's final procedural trap before the bronze bell tolls ten"],
                    "intentions": "Await player move walking straight up Palais Bruckner's snow-dusted marble stairs.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_mathilde_sternberg",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Three centuries of resentment at Haus Bruckner skimming Adriatic shipping fees sharpens her satisfaction watching Helena turn the audit symmetrical.",
                    "whole_life_pressure": "Must brief Houses Lobkowitz and Dietrichstein in the cloakroom before 9:55 AM so all three benches cross cleanly together.",
                    "sensory_perceptions": {
                        "sight": "Helena's Beat 1 sapphire pin glinting cold blue against dark Savannah wool.",
                        "hearing": "Celeste sliding Geneva's diplomatic cable authorization cleanly into her leather case.",
                        "touch_and_kinesthetics": "Heavy sable wrap warm over her narrow shoulders.",
                        "smell": "Fresh ink and bitter coffee.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Clarisse Bouchard laughing softly in 1790 while outmaneuvering Heinrich Bruckner's clerks."],
                    "emotions": {
                        "surface_emotion": "clipped_imperial_pragmatism",
                        "hidden_underlying_emotion": "keen_sporting_anticipation_for_ten_oclock",
                    },
                    "needs": ["Verify Beatrice Moreau's offset lands live before stroke ten", "Hold her moderate bloc steady if Gruber turns ugly"],
                    "intentions": "Depart Palais Sternberg immediately to brief the two wavering houses before the bronze doors unbar.",
                    "internal_monologue": "Reciprocal Atlantic audits. Alois Gruber is going to choke on his own gold chain when Franziska Hofer reads that paragraph aloud.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ernst_lindner",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Still burning with crisp Austrian garrison disgust over Gruber trying to pass off Ludvik Kral's disgraced signature on a 1714 Crown Writ yesterday.",
                    "whole_life_pressure": "Eighteen minutes until he marches chained Ludvik Kral into Palais Bruckner's marble vestibule ahead of the Seven Houses.",
                    "sensory_perceptions": {
                        "sight": "Heavy steel wrist chains checked twice along Kral's dark coat cuffs.",
                        "hearing": "Junior bailiff boots shuffling nervously beside the east-wing lectern.",
                        "touch_and_kinesthetics": "Brass protocol baton cool and weighted in his gloved right hand.",
                        "smell": "Floor wax, iron oil, and winter draft.",
                        "taste": "Plain mineral water.",
                    },
                    "triggered_memories": ["Slamming his baton onto HRAD-1711-IX-42 yesterday afternoon once Henrik Lindholm's impeachment scroll proved Kral a forger."],
                    "emotions": {
                        "surface_emotion": "iron_garrison_rigor",
                        "hidden_underlying_emotion": "wary_professional_suspicion_that_kral_looks_far_too_serene_for_a_man_headed_back_to_geneva_iron",
                    },
                    "needs": ["Enforce strict Austrian garrison neutrality inside the Conclave hall", "Keep Kral's chains bolted tight to the witness lectern"],
                    "intentions": "Double-check the witness rail bolt and escort Kral into the vestibule at 9:40 AM sharp.",
                    "internal_monologue": "No unlogged boxes and no forged Crown writs today. If the Director tries cutting corners in front of Geneva again, this baton comes down harder than yesterday.",
                    "offscreen_activity": "Inside Palais Bruckner's east wing, uncompelled Protocol Marshal Oberrat Ernst Lindner inspects Ludvik Kral's escort chains before marching him into the marble vestibule, unaware that a bribed junior bailiff just palmed a concealed silver-edged brass pin into Kral's sleeve seam.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_115_script},
        "player_handoff": {
            "active_dilemma": "House Sternberg has signed on at real permanent cost (Celeste's two-year Geneva censure and Helena's reciprocal biennial Atlantic audit), leaving sixty-two minutes before the bronze doors of Palais Bruckner open.",
            "prompt": "Advancing one hour and two minutes to Thursday at 9:42 AM inside Palais Bruckner's crowded marble vestibule eighteen minutes before Conclave bell, where Director Alois Gruber and chained Ludvik Kral step straight across your path beneath uncompelled Marshal Ernst Lindner's watch, how do you hold the line without surrendering an inch before the doors swing wide?",
        },
    }

    # =========================================================================
    # BEAT 116: Palais Bruckner Vestibule - Eighteen Minutes to Bell
    # =========================================================================
    move_116 = (
        "Advancing one hour and two minutes to Thursday at 9:42 AM inside Palais Bruckner's tall "
        "marble vestibule eighteen minutes before Conclave bell, I walk openly beside Helena and "
        "Celeste past filing Seven-House peers under my true legal name with zero false badges and "
        "zero velvet detours. Stopping straight before Director Alois Gruber while uncompelled "
        "Oberrat Ernst Lindner holds chained Ludvik Kral tight beside the bronze double doors, I "
        "lift my Beat 59 scarred left palm calmly to adjust my dark wool cuff and invite Gruber "
        "dryly to read whatever last procedural ambush he brought out of his private vault."
    )

    beat_116_script = (
        "INT. PALAIS BRUCKNER - MARBLE VESTIBULE - MORNING (THURSDAY, 9:42 AM CET / 3:42 AM EST)\n\n"
        "Snow lashes tall leaded windows as black-robed Vienna peers file through gilded bronze "
        "doors. Director Alois Gruber intercepts Katarina and Helena directly before the marble "
        "arch, holding a crisp red leather dossier beside uncompelled Ernst Lindner and chained "
        "Ludvik Kral. "
        + sc(
            "M",
            "person_or_agent",
            "npc_alois_gruber",
            50,
            {
                "location": "vienna_palais_bruckner_vestibule",
                "emotional": "ruthless_imperial_escalation -> silk_voiced_apex_certainty",
                "knowledge_gained": "katarina_and_helena_arrived_openly_with_celeste_and_mathilde_von_sternbergs_parity_sheet",
            },
            "Director Alois Gruber confronted Katarina and Helena outside the Conclave doors with Conclave Rule Three's switchboard cut and a New Orleans 1919 probate warning",
        )
        + "\n\nGRUBER\n"
        "Punctual, unmasked, and carrying Grafin von Sternberg's fresh ink under your arm. You "
        "have learned genuine Vienna manners since Saturday, Frau Petrova. Naturally I anticipated "
        "Clarisse Bouchard's charming three-line 1711 redemption footnote; Heinrich Bruckner's "
        "clerks were never blind.\n"
        "Which brings us to two small winter realities before the bell strikes ten. First, at "
        "nine fifty-seven sharp, Conclave Secrecy Rule Three cuts every exterior commercial "
        "switchboard inside Palais Bruckner so no Savannah judge can interrupt our roll-call. "
        "Second, even if a miracle delivers Beatrice Moreau's offset in time, redeeming your "
        "October 1919 New Orleans voucher automatically triggers Orleans Parish Succession Docket "
        "1919-B on Clarisse Bouchard's forgotten Louisiana trust. Ask yourself whether you really "
        "want New Orleans opening the ledger you fled in 1919.\n\n"
        "HELENA\n"
        "You keep waving ghosts from a century ago because your math failed on Monday, Director "
        "Gruber. Whatever sits in New Orleans, we can read it together in bright daylight once "
        "Savannah's Eighth Chair is seated. And check Geneva's treaty book before you touch a wire "
        "at nine fifty-seven.\n\n"
        "CELESTE\n"
        "He already read the treaty book, Helena; he is simply wagering that no Vienna floor "
        "clerk dares call him out in public. Try cutting Geneva's High Seat diplomatic line at "
        "nine fifty-seven, Alois, and watch Exception Two strip Haus Bruckner's Geneva vote "
        "before lunch.\n\n"
        "Beside the bronze doorpost, Ludvik Kral lets his iron wrist chains rattle softly against "
        "a nervous junior bailiff's sleeve, curving his pale mouth straight at Katarina's scarred "
        "palm. "
        + sc(
            "M",
            "person_or_agent",
            "npc_ludvik_kral",
            50,
            {
                "location": "vienna_palais_bruckner_vestibule",
                "emotional": "icy_theatrical_malice -> coiled_desperate_predatory_venom",
                "knowledge_gained": "bribed_junior_bailiff_just_slipped_a_concealed_silver_letter_pin_into_his_left_cuff_seam",
            },
            "Ludvik Kral quietly received a concealed silver-edged brass pin from a bribed junior bailiff while taunting Katarina outside the bronze doors",
        )
        + "\n\nKRAL\n"
        "Listen to the little restorer preaching daylight, Katarina. Funny how you burned your "
        "passports on a Georgia dock and still think Vienna's marble floor runs purely on paper. "
        "A century in Prague taught me one rule Clarisse Bouchard forgot to ink: when the ledgers "
        "fail, cold metal still settles a bloodline fast.\n\n"
        "LINDNER\n"
        "Enough mouth out of an impeached prisoner, Kral! Step through those doors before I bolt "
        "your jaw shut beside your wrists. Madame Celeste, Fraulein Bouchard, Frau Petrova: the "
        "Seven Houses are seated. Ten minutes to roll-call."
    )

    beat_116 = {
        "turn_metadata": {
            "beat_id": 116,
            "scene_title": "Eighteen Minutes to Bell",
            "location_id": "vienna_palais_bruckner_vestibule",
            "in_world_timestamp": "2026-12-03T09:42:00Z",
            "in_world_day_label": "Thursday, Dec 03, 2026 - 9:42 AM CET / 3:42 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 2 minutes",
            "calendar_check": "Advances monotonically +1h 02m from Beat 115 (08:40 -> 09:42 UTC, Thursday Dec 03, 2026); 18 minutes remain to 10:00 AM Vienna / 4:00 AM Savannah collision.",
            "why_cut_here": "Arms every element of the synchronized climax: Gruber's 9:57 AM Conclave Rule Three switchboard cut, the organic Season 3 foreshadowing of Orleans Parish Docket 1919-B, and Kral's subtle sleeve transfer with the bribed junior bailiff right before the bronze doors open!",
            "dramaturgy_pulse": {
                "beat_function": "all_is_lost",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gruber wants Katarina to flinch away from redeeming 1919 (or fail behind a 9:57 AM wire blackout); Katarina and Helena want open roll-call with Beatrice's live offset.",
                    "what_if_they_fail": "If Gruber cuts the wire at 9:57 AM or Katarina hesitates over New Orleans 1919, Clause Nine strips Helena's seat at 10:00 AM sharp.",
                    "why_now": "Eighteen minutes remain until the bronze Conclave bell strikes ten.",
                },
                "value_charge_flip": "momentum: rising_coalition -> boxed_by_rule_three_blackout_and_hidden_threat",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (18m to 10:00 AM bell), trg_vienna_eighth_peer_proxy_bond (165.23h / 168.0h elapsed).",
                "someone_behaves_badly": "Ludvik Kral openly threatens mortal violence against Helena from behind Austrian escort chains while taking a hidden silver pin from a bribed bailiff.",
            },
            "core_problem": "IS: Gruber plans to blind Palais Bruckner's switchboard at 9:57 AM while Kral quietly arms himself for physical sabotage if Clause Nine fails; SHOULD: Katarina, Helena, and Celeste must enter the hall alert to both procedural blackout and physical assault.",
            "pressure_and_dilemma": "Redeeming Katarina's 1919 voucher saves Helena's seat today at the permanent cost of unsealing Orleans Parish Docket 1919-B in Season 3, while refusing hands Savannah to Haus Bruckner.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "18 minutes to Dec 3 10:00 AM bell; Gruber threatens Conclave Rule Three switchboard blackout at 9:57 AM.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "165.23h / 168.0h elapsed; both Savannah's 4:00 AM safe and Vienna's 10:00 AM floor now converge inside one chamber.",
                },
            ],
            "who_knows_what": {
                "npc_alois_gruber": {
                    "knows": [
                        "Clarisse Bouchard's 1711 redemption footnote exists and Celeste plans to attest it",
                        "Conclave Rule Three cuts commercial Palais switchboards at 9:57 AM, synchronized with Hofmann's 3:55 AM Zurich ticker hold",
                    ],
                    "falsely_believes": ["His floor clerk can silently unplug Celeste's Geneva Observer jack as 'technical interference' without triggering Exception 2"],
                    "hides": ["Quiet cold satisfaction knowing even if Katarina wins today, Orleans Parish Docket 1919-B will tear open her past in Louisiana"],
                    "must_not_know": ["That uncompelled Marshal Ernst Lindner is already suspicious of Gruber's floor tricks and will physically guard Celeste's Geneva jack"],
                },
                "npc_ludvik_kral": {
                    "knows": [
                        "A concealed silver-edged brass pin now rests inside his left coat cuff seam",
                        "If Clause Nine fails, he faces permanent Geneva alpine iron",
                    ],
                    "falsely_believes": ["Katarina and Celeste are too focused on Gruber's parchment to watch his left wrist chain"],
                    "hides": ["Suicidal Bohemian spite ready to kill Clarisse Bouchard's heir before the final roll-call can be signed"],
                    "must_not_know": ["That Katarina just clocked the junior bailiff's stiff sleeve brushing against his iron chain"],
                },
                "npc_ernst_lindner": {
                    "knows": [
                        "Ludvik Kral just made an explicit verbal threat toward Clarisse Bouchard's heir in his presence",
                        "The Seven Houses are seated for 10:00 AM roll-call",
                    ],
                    "falsely_believes": ["Kral's wrist chains are completely secure on the witness bolt"],
                    "hides": ["Iron garrison resolve to tolerate zero procedural or physical sabotage inside this chamber today"],
                    "must_not_know": ["That one of his own junior floor bailiffs accepted Prague coin to slip Kral a silver pin"],
                },
            },
            "cause_and_effect": "Gruber unveils his 9:57 AM Conclave Rule Three blackout and New Orleans 1919-B warning while Kral secretly palms a silver pin -> Because Katarina spots the bailiff's brush and refuses to flinch over 1919 -> They enter the Great Winter Conclave Hall primed to defend both Geneva's live cable and Helena's life.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Boast clumsily that nobody could possibly know about his 1711 trap.",
                    "original_chosen_reaction": "Casually admit he already knew about Clarisse's footnote, reveal the 9:57 AM switchboard blackout with silky courtesy, and calmly drop the Orleans Parish 1919-B consequence to test whether Katarina still runs from her own past.",
                    "new_light_reframe": "Maintains Gruber as a formidable Season 2 grandmaster while planting Season 3's New Orleans probate organically from his own mouth.",
                    "voice_fingerprint_check": "Velvet-edged, devastatingly prepared imperial Viennese patriarch.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing 'Orleans Parish Docket 1919-B' pulls an old buried October chill across her spine, yet not a single muscle considers retreating behind an alias.",
                    "whole_life_pressure": "Eighteen minutes to ten; spotted the junior bailiff's hand linger half a second too long on Kral's left cuff.",
                    "sensory_perceptions": {
                        "sight": "Red leather Conclave portfolio under Gruber's arm and a faint brass glint vanishing inside Kral's wool cuff.",
                        "hearing": "Heavy bronze doors rolling open onto vaulted Austrian marble.",
                        "touch_and_kinesthetics": "Beat 59 silver palm scar steady against her coat lapel.",
                        "smell": "Beeswax candles, winter wool, and cold iron.",
                        "taste": "Sharp metallic frost.",
                    },
                    "triggered_memories": ["Standing on a humid New Orleans wharf in October 1919 signing a Haus Bruckner credit slip to keep a promise she never told Gabriel."],
                    "emotions": {
                        "surface_emotion": "unblinking_ice_poise",
                        "hidden_underlying_emotion": "fierce_alertness_clocking_krals_sleeve_while_owning_1919_openly",
                    },
                    "needs": ["Protect Celeste's Geneva High Seat cable at 9:57 AM", "Keep herself positioned between chained Kral and Helena once inside the hall"],
                    "intentions": "Await player move stepping onto Vienna's green marble Conclave floor at 9:56 AM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Genuine grandmaster intrigue watching Katarina absorb his New Orleans 1919-B warning without a single flicker of flight.",
                    "whole_life_pressure": "Must gavel ten o'clock cleanly before Mathilde von Sternberg's moderate coalition gains floor momentum.",
                    "sensory_perceptions": {
                        "sight": "Four hundred years of Bruckner portraits staring down from vaulted arches.",
                        "hearing": "Seven-House whispers rising behind the bronze threshold.",
                        "touch_and_kinesthetics": "Heavy gold signet warm against his red leather dossier.",
                        "smell": "Old cedar, beeswax, and snow melt.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Locking Katarina's 1919 New Orleans credit voucher into Haus Bruckner's vault a century ago."],
                    "emotions": {
                        "surface_emotion": "magnificent_habsburg_poise",
                        "hidden_underlying_emotion": "cool_wary_respect_for_a_woman_who_finally_stopped_running",
                    },
                    "needs": ["Cut the commercial switchboard at 9:57 AM, stall Celeste's Geneva jack for three minutes, and let Clause Nine fall on stroke ten"],
                    "intentions": "Lead the procession onto the dais and signal his floor clerk to sever the switchboard at 9:57 AM sharp.",
                    "internal_monologue": "She did not even blink at Orleans Parish 1919-B. Pity. Three minutes without a Savannah wire at nine fifty-seven will settle what intimidation could not.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Iron judicial calm; her Savannah courtroom safe stands unlocked to the final brass tumbler while Geneva's diplomatic relay hums green beside her gavel.",
                    "whole_life_pressure": "3:42 AM EST in Savannah; Dietrich Hofmann's footsteps just echoed onto River Street Exchange's outer walk while Zurich's commercial ticker warns of a 3:55 AM suspension.",
                    "sensory_perceptions": {
                        "sight": "Hand-lettered 11.4M franc Statutory Offset Certificate gleaming crisp under brass banker's lamp beside Margot's certified 1790 ledger.",
                        "hearing": "Geneva's dedicated diplomatic teleprinter clicking steady green confirmation tones.",
                        "touch_and_kinesthetics": "Cold steel dial of her courtroom safe smooth beneath her fingers.",
                        "smell": "Rain-damp oak, fountain-pen ink, and dark coffee.",
                        "taste": "Strong black chicory.",
                    },
                    "triggered_memories": ["Gaveling Helena's 1790 Sanctuary Patent into permanent record on Tybee stone in Beat 60."],
                    "emotions": {
                        "surface_emotion": "granite_magistrate_command",
                        "hidden_underlying_emotion": "cold_legal_relish_preparing_to_turn_hofmanns_own_400m_francs_into_katarinas_redemption_key",
                    },
                    "needs": ["Transmit Savannah's Statutory Offset Certificate directly across Celeste's Geneva High Seat cable on the exact stroke of 4:00 AM EST / 10:00 AM CET"],
                    "intentions": "Admit Dietrich Hofmann to the courtroom rail at 3:55 AM with Gabriel standing guard beside the safe.",
                    "internal_monologue": "Let Zurich freeze every commercial ticker in Chatham County at three fifty-five. Geneva's High Seat wire sits hot right under my left hand, and at four o'clock sharp Doctor Hofmann watches his own collateral pay off 1919.",
                    "offscreen_activity": "Inside River Street Exchange at 3:42 AM EST, Magistrate Beatrice Moreau verifies Geneva's direct High Seat teleprinter link beside Gabriel, Margot, Marcel, Raymond, Arthur, and uncompelled Lukas Steiner as Dietrich Hofmann ascends the wet granite steps for his 4:00 AM Dawn Release Demand.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_116_script},
        "player_handoff": {
            "active_dilemma": "Gruber has revealed his 9:57 AM Conclave Rule Three switchboard blackout and Orleans Parish Docket 1919-B while chained Ludvik Kral secretly palmed a concealed silver pin inside his left sleeve.",
            "prompt": "Advancing fourteen minutes to Thursday at 9:56 AM Vienna / 3:56 AM Savannah inside the vaulted Great Winter Conclave Chamber as Gruber triggers Rule Three's switchboard cut and his floor clerk reaches straight for Celeste's official Geneva High Seat cable jack four minutes before the bronze bell tolls ten, how do you stop the blackout cleanly without compelling a single mind?",
        },
    }

    return [
        (move_113, beat_113),
        (move_114, beat_114),
        (move_115, beat_115),
        (move_116, beat_116),
    ]



def _build_beats_117_to_120() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 117-120: The synchronized 10:00 AM Vienna / 4:00 AM Savannah Winter
    Conclave Climax — defending Celeste's Geneva High Seat cable via uncompelled Ernst Lindner,
    discharging Katarina's 1919 voucher on the tenth chime against Beatrice's 400M franc safe,
    stopping Ludvik Kral's desperate silver lunge across green marble, and sealing Helena's
    permanent Eighth Seat alongside real permanent political costs and trigger retirement."""

    # =========================================================================
    # BEAT 117: Great Winter Conclave Chamber - Four Minutes to the Bronze Bell
    # =========================================================================
    move_117 = (
        "Advancing fourteen minutes to Thursday at 9:56 AM Vienna / 3:56 AM Savannah inside Palais "
        "Bruckner's vaulted Winter Conclave Chamber, I step calmly to the sworn Advocate's rail "
        "beside Helena while positioning my left shoulder directly between chained Ludvik Kral's "
        "witness lectern and Helena's elbow. The instant Director Alois Gruber invokes Conclave "
        "Rule Three to kill the commercial switchboard and his floor clerk reaches down to pull "
        "Celeste's copper Geneva High Seat cable jack on 'technical interference,' I point straight "
        "at Exception Two's Geneva voting-proxy forfeiture clause aloud without compelling a single "
        "soul, inviting uncompelled Protocol Marshal Ernst Lindner to inspect whose seal sits on "
        "that brass line."
    )

    beat_117_script = (
        "INT. PALAIS BRUCKNER - GREAT WINTER CONCLAVE CHAMBER - MORNING (THURSDAY, 9:56 AM CET / 3:56 AM EST)\n\n"
        "Seven dark-wood peer benches curve in a horseshoe beneath high snow-frosted clerestory "
        "windows. At the dais, Director Alois Gruber lowers a brass switchboard lever; every "
        "commercial wall lamp dies at once. A Bruckner floor clerk darts straight toward the "
        "copper Geneva teleprinter jack beside Celeste's table. "
        + sc(
            "W",
            "location",
            "vienna_winter_conclave_hall",
            75,
            {
                "atmosphere": "high_vaulted_seven_house_winter_conclave_four_minutes_to_bell",
                "access_security": "commercial_switchboards_cut_under_rule_three_geneva_high_seat_cable_contested",
            },
            "Alois Gruber cut Palais Bruckner's commercial switchboards at 9:56 AM under Conclave Rule Three while his clerk moved to unplug Celeste's Geneva High Seat cable",
        )
        + "\n\nGRUBER\n"
        "Conclave Secrecy Rule Three is active four minutes prior to bell. Clear all exterior "
        "lines, including Madame Celeste's auxiliary teleprinter jack until technical static "
        "clears after roll-call.\n\n"
        "CELESTE\n"
        "Touch that copper plug, clerk, and you commit a documented breach of 1790 Article Twelve "
        "Exception Two before seven witnesses! Pulling a Geneva High Seat diplomatic line strips "
        "Haus Bruckner's Geneva voting proxy permanently before the bell even rings!\n\n"
        "STERNBERG\n"
        "She is quoting statute verbatim, Alois! House Sternberg did not trudge through December "
        "snow to watch your floor clerks yank Geneva's telegraph wires out of the plaster. Oberrat "
        "Lindner, you hold garrison authority over this floor: whose crest stamps that jack?\n\n"
        "Uncompelled Protocol Marshal Ernst Lindner strides cleanly across the green marble, "
        "inspects the engraved silver Swiss cross on the brass socket, and slaps his heavy "
        "garrison baton straight across the clerk's outstretched knuckles, stepping squarely over "
        "the wire. "
        + sc(
            "M",
            "person_or_agent",
            "npc_ernst_lindner",
            50,
            {
                "location": "vienna_winter_conclave_hall",
                "emotional": "clear_eyed_uncompelled_garrison_wrath -> iron_unbending_constitutional_command",
                "knowledge_gained": "gruber_attempted_to_sever_official_geneva_high_seat_diplomatic_cable_before_roll_call",
            },
            "Uncompelled Marshal Ernst Lindner physically blocked Gruber's clerk from unplugging Geneva's High Seat teleprinter cable",
        )
        + "\n\nLINDNER\n"
        "Hands off Geneva property, clerk! Yesterday this house tried sliding a forged 1714 writ "
        "past my badge; today nobody touches an accredited High Seat cable while I wear Austrian "
        "iron! Keep your teleprinter hot, Madame Celeste.\n\n"
        "The brass Geneva ticker whirs alive with a sharp emerald lamp as Beatrice Moreau's clear "
        "Savannah cadence snaps through the dedicated diplomatic speaker from four thousand miles "
        "west. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            25,
            {
                "location": "vienna_winter_conclave_hall",
                "emotional": "fierce_unbreakable_eve_of_conclave_command -> poised_razor_calm_at_the_lectern",
            },
            "Helena stood poised at the Eighth-Peer lectern as Geneva's High Seat wire connected straight to Beatrice Moreau's Savannah courtroom",
        )
        + "\n\nBEATRICE (V.O.)\n"
        "Geneva High Seat line verified live from River Street Exchange, Savannah, three fifty-"
        "eight Eastern! Zurich just froze our commercial bank tickers, and Doctor Dietrich Hofmann "
        "is standing right across my oak rail holding his watch! Two minutes to four o'clock here, "
        "two minutes to ten in Vienna. Stand ready, Helena and Katarina!\n\n"
        "GABRIEL (V.O.)\n"
        "Safe dial is set to the final brass notch, Margot and Marcel are flanking the clerk "
        "table, and Lukas Steiner is logging every second on Georgia vellum. Hold your ground on "
        "that marble floor, Katarina; the instant the bronze bell starts, we answer you stroke "
        "for stroke."
    )

    beat_117 = {
        "turn_metadata": {
            "beat_id": 117,
            "scene_title": "Four Minutes to the Bronze Bell",
            "location_id": "vienna_winter_conclave_hall",
            "in_world_timestamp": "2026-12-03T09:56:00Z",
            "in_world_day_label": "Thursday, Dec 03, 2026 - 9:56 AM CET / 3:56 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "14 minutes",
            "calendar_check": "Advances monotonically +14m from Beat 116 (09:42 -> 09:56 UTC, Thursday Dec 03, 2026); 4 minutes remain to 10:00 AM Vienna / 4:00 AM Savannah collision.",
            "why_cut_here": "Pays off Beat 111's uncompelled release of Marshal Ernst Lindner directly in the climax: Lindner blocks Gruber's clerk purely out of Austrian garrison honor, keeping Beatrice Moreau's Savannah wire live two minutes before the bronze bell strikes ten!",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gruber wants to sever Geneva's Savannah line before 10:00 AM; Katarina, Celeste, and Sternberg need uncompelled Ernst Lindner to enforce High Seat cable neutrality.",
                    "what_if_they_fail": "If Geneva's teleprinter dies for four minutes, Beatrice's Savannah redemption certificate never reaches the floor and Clause Nine strips Helena's chair.",
                    "why_now": "Zurich just froze Chatham County's commercial tickers at 3:55 AM EST; Celeste's Geneva wire is the sole live bridge across the Atlantic.",
                },
                "value_charge_flip": "transatlantic_link: threatened_with_blackout -> secured_under_austrian_garrison_iron",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (4m to 10:00 AM bell), trg_vienna_eighth_peer_proxy_bond (165.47h / 168.0h elapsed).",
                "someone_behaves_badly": "Director Alois Gruber orders his floor clerk to yank an accredited Geneva High Seat teleprinter cable under the bogus pretext of 'technical static.'",
            },
            "core_problem": "IS: Gruber tries to win by silencing Savannah across the wire two minutes before ten; SHOULD: Uncompelled institutional integrity (Lindner + Sternberg + Geneva statute) holds the transatlantic channel wide open for the synchronized collision.",
            "pressure_and_dilemma": "Even with the Geneva cable protected, both continents now have fewer than two hundred seconds to outrun Clause Nine before the tenth chime finishes.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "4 minutes to roll-call; Gruber invokes Rule Three switchboard cut, countered cleanly via Geneva High Seat cable immunity.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "165.47h / 168.0h elapsed; Exception 2 voting-proxy forfeiture warning halts Gruber's cable sabotage while Hofmann steps to Beatrice's rail in Savannah.",
                },
            ],
            "who_knows_what": {
                "npc_ernst_lindner": {
                    "knows": [
                        "Gruber's clerk tried unplugging an accredited Geneva High Seat teleprinter cable",
                        "Beatrice Moreau's Savannah line is now live on the Conclave floor",
                    ],
                    "falsely_believes": ["Standing guard over Celeste's cable leaves Kral's witness chain safely bolted ten feet away"],
                    "hides": ["Fierce satisfaction watching Gruber swallow another clean Austrian garrison check"],
                    "must_not_know": ["That stepping away from Kral's witness lectern just gave Kral four clear yards of green marble toward Helena"],
                },
                "npc_alois_gruber": {
                    "knows": [
                        "Lindner blocked his clerk and Savannah is live on Geneva's wire",
                        "Clause Nine still drops automatically on the stroke of ten unless BOTH Beatrice's certified offset AND Celeste's sworn 1711 attestation execute before the tenth chime",
                    ],
                    "falsely_believes": ["Celeste will still hesitate at the last second rather than publicly sign her own two-year Geneva censure"],
                    "hides": ["Cold predatory readiness lifting Katarina's original October 1919 New Orleans slip out of his red dossier"],
                    "must_not_know": ["That Celeste already drafted her own censure text at midnight in Ingrid Steiner's attic"],
                },
                "npc_ludvik_kral": {
                    "knows": [
                        "Ernst Lindner just stepped twelve feet away from his witness rail to guard Celeste's cable",
                        "His concealed silver-edged brass pin is already free inside his left palm",
                    ],
                    "falsely_believes": ["Nobody noticed his sleeve shift while the chamber stared at the cable jack"],
                    "hides": ["Coiled homicidal patience waiting to see if Clause Nine fails before breaking his lectern chain"],
                    "must_not_know": ["That Katarina deliberately angled her left shoulder right between his witness rail and Helena's elbow"],
                },
            },
            "cause_and_effect": "Gruber cuts commercial switchboards and orders his clerk to pull Celeste's Geneva cable -> Because Katarina invokes Exception 2 and uncompelled Ernst Lindner physically blocks the clerk -> Savannah's courtroom wire stays live straight into the 10:00 AM / 4:00 AM chime, though Lindner moving across the hall inadvertently leaves Kral's witness chain ten feet unguarded.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ernst_lindner",
                    "obvious_cliche_reaction": "Hesitate timidly and ask Gruber's permission.",
                    "original_chosen_reaction": "Slap his brass baton across the clerk's knuckles immediately out of furious Austrian garrison pride over yesterday's forged 1714 writ, unintentionally opening a tactical gap beside Kral's lectern for Beat 119.",
                    "new_light_reframe": "Pays off Beat 111's uncompelled release with genuine causal irony: Lindner's heroism saves the wire while creating the physical opening Kral exploits two beats later.",
                    "voice_fingerprint_check": "Clipped, incorruptible Viennese military marshal.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Clocks instantly that Lindner crossing to guard the Geneva jack left Kral ten feet of open marble — keeps her weight balanced cleanly on the balls of her boots between Kral and Helena.",
                    "whole_life_pressure": "Two minutes until the bronze bell rings ten across Vienna and four across Savannah.",
                    "sensory_perceptions": {
                        "sight": "Emerald lamp glowing crisp on Celeste's Geneva teleprinter while Kral's fingers test his iron cuff bolt.",
                        "hearing": "Beatrice Moreau's commanding Georgia cadence ringing clear through Austrian vault air.",
                        "touch_and_kinesthetics": "Warm wool lapel resting over her scarred left hand.",
                        "smell": "Cold stone, beeswax, and hot brass relay coils.",
                        "taste": "Sharp winter air.",
                    },
                    "triggered_memories": ["Standing on Tybee's cold dock at Beat 59 catching Prague silver barehanded so Helena's proof lived."],
                    "emotions": {
                        "surface_emotion": "crystalline_alert_stillness",
                        "hidden_underlying_emotion": "fierce_steady_exhilaration_hearing_both_continents_locked_in_sync",
                    },
                    "needs": ["Execute Clarisse Bouchard's redemption footnote before stroke ten finishes", "Watch Kral's left wrist every second"],
                    "intentions": "Await player move on the exact stroke of 10:00 AM Vienna / 4:00 AM Savannah.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Beatrice's voice live from River Street steadies her pulse into pure craft precision as she opens Ingrid's linen-bound 1790 folio.",
                    "whole_life_pressure": "One hundred twenty seconds until Savannah's future and her grandmother's studio settle forever.",
                    "sensory_perceptions": {
                        "sight": "Marcel's gleaming German-silver dividers aligned beside Clarisse Bouchard's sheared copper plate.",
                        "hearing": "The heavy bronze Winter Conclave clapper shifting overhead as the clockwork gears engage.",
                        "touch_and_kinesthetics": "Beat 1 sapphire brooch cool against her collar.",
                        "smell": "Old iron-gall ink and cold marble dust.",
                        "taste": "Lingering lemon vervain.",
                    },
                    "triggered_memories": ["Holding her raking lamp over the seven-star watermark in Beat 63 wondering how deep 1790 ran."],
                    "emotions": {
                        "surface_emotion": "sovereign_unhurried_poise",
                        "hidden_underlying_emotion": "quiet_fierce_joy_standing_beside_katarina_at_full_equal_height",
                    },
                    "needs": ["Cite Clarisse's footnote verbatim the instant Gruber invokes Clause Nine"],
                    "intentions": "Rest one calm hand on Clarisse Bouchard's sheared 1790 plate and wait for the first bronze stroke.",
                    "internal_monologue": "Beatrice is live, Ernst Lindner held the wire, and Clarisse left us the key two centuries ago. Ring the bell, Alois.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Standing six feet beside Dietrich Hofmann inside River Street Exchange with every nerve tuned to Beatrice's iron safe and Geneva's green lamp.",
                    "whole_life_pressure": "3:58 AM EST in Savannah; Hofmann has his gold watch open waiting for four o'clock.",
                    "sensory_perceptions": {
                        "sight": "Beatrice's steady fingers resting on the steel safe dial beside Arthur Pendelton, Margot, Marcel, Raymond, and Lukas Steiner.",
                        "hearing": "Geneva's diplomatic speaker humming softly with Vienna's vaulted echo.",
                        "touch_and_kinesthetics": "Beat 1 silver pocket watch cool inside his palm beside his permanent Beat 59 rib scar.",
                        "smell": "Wet Georgia brick, dark coffee, and courtroom wax.",
                        "taste": "Black chicory.",
                    },
                    "triggered_memories": ["Leaving Forsyth parlor's solid brass key shining atop 1919 while promising Katarina he would hold Savannah unbroken."],
                    "emotions": {
                        "surface_emotion": "granite_unblinking_watchfulness",
                        "hidden_underlying_emotion": "fierce_quiet_pride_watching_hofmann_walk_straight_into_beatrices_statutory_offset",
                    },
                    "needs": ["Keep Dietrich Hofmann cleanly behind the oak rail while Beatrice executes the 4:00 AM Statutory Offset Certificate"],
                    "intentions": "Watch Hofmann's eyes when Beatrice spins the steel safe open on stroke one.",
                    "internal_monologue": "Two minutes, Katarina. Hofmann thinks Beatrice is opening that safe to hand him his passport. Watch his face when she stamps his own four hundred million francs against 1919 instead.",
                    "offscreen_activity": "Inside River Street Exchange at 3:58 AM EST, Gabriel flanks Beatrice Moreau's oak rail beside Margot, Marcel, Raymond, Arthur, and uncompelled Lukas Steiner as Dietrich Hofmann snaps open his watch for the 4:00 AM Dawn Release Demand.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_117_script},
        "player_handoff": {
            "active_dilemma": "Uncompelled Marshal Ernst Lindner held Celeste's Geneva High Seat cable open against Gruber's clerk, connecting Beatrice Moreau's Savannah courtroom live two minutes before ten o'clock.",
            "prompt": "Advancing four minutes to the exact synchronized climax at Thursday 10:00 AM Vienna / 4:00 AM Savannah as the bronze Conclave bell tolls ten and Savannah's harbor bells strike four, how do you, Helena, Celeste, Beatrice, and Gabriel spring Clarisse Bouchard's Clause Nine redemption footnote on live record before stroke ten fades?",
        },
    }

    # =========================================================================
    # BEAT 118: Ten O'Clock in Vienna, Four O'Clock in Savannah (SYNCHRONIZED CLIMAX)
    # =========================================================================
    move_118 = (
        "Advancing four minutes to Thursday at exactly 10:00 AM in Vienna and 4:00 AM in Savannah "
        "as the vaulted bronze Conclave bell tolls ten heavy strokes over Savannah's distant fourth "
        "harbor chime, I step one crisp pace forward openly under my true legal name, Katarina "
        "Petrova, facing Director Alois Gruber's original October 1919 New Orleans credit voucher "
        "without flinching or offering a single velvet excuse. Signaling Helena to lay Clarisse "
        "Bouchard's sheared 1790 copper plate and Marcel's German-silver dividers onto the green "
        "marble while Celeste presses her silver Geneva signet onto her own 1711 crimson wax under "
        "oath, I call directly down the live Geneva High Seat line for Magistrate Beatrice Moreau "
        "to execute Savannah's Statutory Offset Certificate off Haus Bruckner's 400M franc safe "
        "before the tenth chime dies."
    )

    beat_118_script = (
        "INT. PALAIS BRUCKNER - GREAT WINTER CONCLAVE CHAMBER - MORNING (THURSDAY, 10:00 AM CET / 4:00 AM EST)\n\n"
        "A deep bronze bell tolls once, twice, three times overhead. Across the Atlantic speaker, "
        "Savannah's river bells strike four. Director Alois Gruber lays Katarina's yellowed "
        "October 1919 New Orleans credit voucher flat atop the authentic 1711 Blood-Oath Concordat "
        "as the fifth stroke rings through cold stone. "
        + sc(
            "M",
            "person_or_agent",
            "npc_alois_gruber",
            50,
            {
                "emotional": "silk_voiced_apex_certainty -> startled_glacial_recalculation",
                "knowledge_gained": "celeste_attested_clarisses_1711_footnote_under_oath_while_beatrice_offset_1919_from_his_own_escrow",
            },
            "Alois Gruber invoked Clause Nine on the fifth stroke only for Helena, Celeste, and Beatrice Moreau to discharge Katarina's 1919 slip live before stroke ten",
        )
        + "\n\nGRUBER\n"
        "Ten o'clock in Vienna, four o'clock in Savannah! Under authentic 1711 Concordat Clause "
        "Nine, sworn Advocate Katarina Petrova stands in open hall holding an unredeemed October "
        "1919 Haus Bruckner credit voucher! Savannah's Eighth Seat forfeits automatically to Haus "
        "Bruckner and Safe-Conduct Surety voids on the tenth chime! Release the bonds, Dietrich!\n\n"
        "HOFMANN (V.O.)\n"
        "You heard Vienna's gavel, Magistrate Moreau! Four o'clock exact! Spin that steel dial open "
        "and return my Austrian passport and four hundred million francs right now!\n\n"
        "Heavy brass tumblers click briskly over the live Geneva speaker. Steel swings wide in "
        "Savannah, followed by the crisp slam of Beatrice Moreau's crimson court stamp on vellum.\n\n"
        "BEATRICE (V.O.)\n"
        "Safe is open, Doctor Hofmann, right on the fourth stroke, with Gabriel, Dr. Beauchamp, "
        "Marcel, and Lukas Steiner witnessing every inch! Under Clarisse Bouchard's 1711 Clause "
        "Nine Redemption Footnote, I hereby certify Statutory Escrow Offset Eleven Million Four "
        "Hundred Thousand Swiss Francs drawn directly against Haus Bruckner's four hundred million "
        "franc Savannah collateral, discharging Katarina Petrova's October 1919 voucher paid in "
        "full! Transmitting certified Geneva cipher right now!\n\n"
        "GABRIEL (V.O.)\n"
        "Do not reach over that oak rail, Dietrich. Your own bank's collateral just paid off 1919 "
        "clean in Georgia ink.\n\n"
        "On the eighth chime in Vienna, Helena lays Clarisse Bouchard's sheared 1790 copper plate "
        "beside Marcel's German-silver dividers and points unerringly to the three tiny Latin "
        "lines beneath Clause Nine. Celeste steps calmly up to the green marble and presses her "
        "silver Geneva signet hard onto her own 1711 crimson wax seal. "
        + sc(
            "W",
            "object",
            "obj_1919_haus_bruckner_slip",
            100,
            {
                "spatial_location": "vienna_winter_conclave_marble_lectern",
                "physical_condition": "stamped_redeemed_and_extinguished_in_full_via_savannah_400m_franc_escrow_offset",
                "ownership_possession": "permanently_discharged_on_open_vienna_and_geneva_record",
            },
            "Katarina Petrova's October 1919 New Orleans credit voucher was formally discharged paid in full via Clarisse Bouchard's redemption footnote and Beatrice Moreau's certified Savannah offset",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            75,
            {
                "emotional": "cold_unflinching_accountability -> stripped_luminous_sovereign_peace",
                "social_relational": "publicly_attested_clarisse_bouchard_footnote_accepting_two_year_geneva_censure",
            },
            "Celeste formally attested Clarisse Bouchard's 1711 footnote on Vienna's marble floor, sacrificing her unilateral Geneva enforcement authority cleanly",
        )
        + "\n\nCELESTE\n"
        "As sole surviving impartial 1711 signatory, I swear under Geneva High Seat oath that "
        "Clarisse Bouchard's redemption footnote is authentic, binding, and duly executed! Enter "
        "my two-year enforcement censure onto the docket beside it!\n\n"
        "On the tenth bronze stroke, Geneva's teleprinter spits a crisp silver-edged strip straight "
        "into uncompelled Franziska Hofer's gloved hand. Hofer stamps Katarina's 1919 voucher "
        "loudly in bright red ink.\n\n"
        "HOFER\n"
        "Timestamp ten-zero-zero-zero-nine! Savannah Offset Certificate authenticated! Katarina "
        "Petrova's 1919 credit voucher stands redeemed and extinguished! Clause Nine is dead!"
    )

    beat_118 = {
        "turn_metadata": {
            "beat_id": 118,
            "scene_title": "Ten O'Clock in Vienna, Four O'Clock in Savannah",
            "location_id": "vienna_winter_conclave_hall",
            "in_world_timestamp": "2026-12-03T10:00:00Z",
            "in_world_day_label": "Thursday, Dec 03, 2026 - 10:00 AM CET / 4:00 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "4 minutes",
            "calendar_check": "Advances monotonically +4m from Beat 117 (09:56 -> 10:00 UTC, Thursday Dec 03, 2026) — exact synchronized Season 2 climax hour!",
            "why_cut_here": "Executes the full two-continent synchronized payoff: Beatrice turns Hofmann's own 400M franc safe into the 11.4M franc statutory offset on Savannah's fourth bell, Celeste attests Clarisse Bouchard's 1711 footnote at the cost of her two-year censure, and uncompelled Franziska Hofer stamps Katarina's 1919 voucher permanently extinguished on stroke ten!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gruber and Hofmann want Clause Nine to strip Helena's seat and free 400M francs; Katarina, Helena, Celeste, Beatrice, and Gabriel want synchronized redemption before stroke ten fades.",
                    "what_if_they_fail": "One missed second voids Safe-Conduct Surety and strips Savannah's Eighth Seat forever.",
                    "why_now": "The bronze bell is literally tolling ten in Vienna and four in Savannah right now.",
                },
                "value_charge_flip": "clause_nine_forfeiture: lethal_trap -> shattered_cleanly_on_public_record",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (10:00 AM bell STRIKING NOW), trg_vienna_eighth_peer_proxy_bond (165.53h / 168.0h — 400M franc collateral certified live).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Gruber's century-long 1919 trap and Hofmann's 4:00 AM Dawn Release Demand collide at once; SHOULD: Unmasked candor, Clarisse Bouchard's craft, Celeste's costly honor, and Savannah's uncompelled circle discharge 1919 in full daylight.",
            "pressure_and_dilemma": "Even as Clause Nine shatters and Gruber's face goes cold, chained Ludvik Kral watches his final chance at freedom vanish ten feet away from unguarded Ernst Lindner's lectern.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "10:00 AM bell fires live: Clause Nine is cleanly neutralized via Clarisse Bouchard's redemption footnote, sending the Eighth Seat to an open Seven-House floor ballot.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "165.53h / 168.0h elapsed; Beatrice certifies 11.4M franc offset directly off Haus Bruckner's 400M franc Savannah collateral, defeating Hofmann's Dawn Release Demand legally.",
                },
            ],
            "who_knows_what": {
                "npc_alois_gruber": {
                    "knows": [
                        "Clause Nine is legally dead and Katarina's 1919 credit voucher is permanently extinguished",
                        "Mathilde von Sternberg is already rising to carry the Seven-House ballot 4-to-3 against Haus Bruckner",
                    ],
                    "falsely_believes": ["The worst outcome left on this floor is losing the parliamentary vote gracefully"],
                    "hides": ["Chilled shock realizing Clarisse Bouchard and three modern women outplayed five centuries of Haus Bruckner grandmasters"],
                    "must_not_know": ["That Ludvik Kral is about to break his chain and lunge at Helena with a concealed silver pin in seconds"],
                },
                "npc_dietrich_hofmann": {
                    "knows": [
                        "Beatrice Moreau legally offset 11.4M francs off Haus Bruckner's own safe in front of six Savannah witnesses",
                        "Safe-Conduct Surety remains 100% intact until Helena and Katarina land back in Georgia",
                    ],
                    "falsely_believes": ["Gruber still holds enough floor votes in Vienna to deny Helena's Eighth Seat even without Clause Nine"],
                    "hides": ["Cold furious disbelief watching Gabriel block him from Beatrice's oak rail without raising a voice"],
                    "must_not_know": ["That House Sternberg already signed reciprocal parity with Helena at 8:40 AM"],
                },
                "npc_ludvik_kral": {
                    "knows": [
                        "Clause Nine just died on Vienna's marble floor, sealing his return to Geneva alpine iron forever",
                        "His concealed silver-edged brass pin is already wedged against his witness bolt spring",
                    ],
                    "falsely_believes": ["If he kills Clarisse Bouchard's heir before the final roll-call ballot is signed, Savannah's Eighth Seat dies vacant"],
                    "hides": ["Blinding predatory fury springing the lectern latch right as the hall erupts"],
                    "must_not_know": ["That Katarina never took her peripheral gaze off his left sleeve"],
                },
            },
            "cause_and_effect": "Helena, Celeste, Beatrice Moreau, and uncompelled Franziska Hofer discharge Katarina's 1919 voucher live on stroke ten -> Because Clause Nine dies and Sternberg rises to overturn Gruber's bloc -> Desperate Ludvik Kral pops his witness bolt with his concealed silver pin to murder Helena before the ballot can close.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_beatrice_moreau",
                    "obvious_cliche_reaction": "Refuse to open the safe and stall Hofmann with vague threats.",
                    "original_chosen_reaction": "Spin the safe wide open right on stroke four in front of Hofmann's eyes — turning his own dramatic demand into the exact statutory moment she certifies his 400M francs to redeem Katarina's 1919 voucher.",
                    "new_light_reframe": "Pure prestige legal theater: uses the antagonist's own deadline and collateral to dismantle his weapon.",
                    "voice_fingerprint_check": "Commanding, crisp Georgia appellate magistrate.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Hofer stamp her 1919 slip permanently extinguished lifts a century-old stone off her chest, yet her combat reflex stays razor-hot as a faint metallic click snaps behind her left shoulder.",
                    "whole_life_pressure": "Kral's lectern bolt just popped loose in the noise of seven houses rising to their feet.",
                    "sensory_perceptions": {
                        "sight": "Bright red ink drying across her 1919 New Orleans credit slip and a blur of black wool erupting off the witness rail.",
                        "hearing": "The tenth bronze bell stroke dying under sudden snapping steel links.",
                        "touch_and_kinesthetics": "Weight coiled low on her boots directly between Kral and Helena.",
                        "smell": "Fresh stamp ink, winter ozone, and cold iron.",
                        "taste": "Sharp adrenaline.",
                    },
                    "triggered_memories": ["Catching Viktor Novak's Tybee blade barehanded in Beat 59 so nobody touched Helena."],
                    "emotions": {
                        "surface_emotion": "lightning_protective_clarity",
                        "hidden_underlying_emotion": "fierce_unflinching_certainty_that_kral_will_never_reach_helena",
                    },
                    "needs": ["Intercept Ludvik Kral's concealed silver lunge before he reaches Helena's lectern"],
                    "intentions": "Await player move meeting Kral's desperate assault across green marble.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Pressing her silver signet onto her own 1711 crimson wax frees her from three hundred years of hidden debt, leaving her reflexes cold and lethal when steel snaps across the hall.",
                    "whole_life_pressure": "Ernst Lindner's brass-and-silver garrison baton rests right beside her Geneva teleprinter.",
                    "sensory_perceptions": {
                        "sight": "Red wax smoking slightly under her Geneva ring as Ludvik Kral rips loose from his rail.",
                        "hearing": "Mathilde von Sternberg shouting out in sudden alarm.",
                        "touch_and_kinesthetics": "Fingers already snapping cleanly around the weighted silver hilt of Lindner's baton.",
                        "smell": "Warm sealing wax and cold Austrian marble.",
                        "taste": "Metallic frost.",
                    },
                    "triggered_memories": ["Taking Viktor Novak's blade across her collarbone in Beat 39 to shield Helena."],
                    "emotions": {
                        "surface_emotion": "cold_alpine_precision",
                        "hidden_underlying_emotion": "quiet_savage_satisfaction_finishing_pragues_forger_for_good",
                    },
                    "needs": ["Back Katarina immediately and put Ludvik Kral down permanently inside Austrian iron"],
                    "intentions": "Drive Ernst Lindner's heavy silver-hilted baton straight into Kral's ribs the instant Katarina turns his lunge.",
                    "internal_monologue": "My 1711 debt is paid in daylight. Now let us close Prague's ledger on this marble floor once and for all.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Hofer shout 'Clause Nine is dead!' over the Geneva wire sends fierce relief through his chest right before snapping steel and shouts erupt across the Vienna audio line.",
                    "whole_life_pressure": "4:01 AM EST in Savannah; four thousand miles away he can only listen while Hofmann freezes beside the oak rail.",
                    "sensory_perceptions": {
                        "sight": "Dietrich Hofmann staring pale and rigid at Beatrice's certified Statutory Offset seal.",
                        "hearing": "Iron chains snapping violently and voices rising across Geneva's speaker from Vienna.",
                        "touch_and_kinesthetics": "Fingers tight around the edge of Beatrice's oak rail.",
                        "smell": "Wet Savannah rain and warm coffee.",
                        "taste": "Copper tension.",
                    },
                    "triggered_memories": ["Standing helpless for two seconds on Tybee dock before pinning Viktor Novak's blade arm in Beat 59."],
                    "emotions": {
                        "surface_emotion": "stone_still_savannah_command",
                        "hidden_underlying_emotion": "sharp_coiled_dread_hearing_steel_clash_four_thousand_miles_away",
                    },
                    "needs": ["Keep Hofmann pinned legally in Savannah while praying Katarina and Celeste put Kral down cleanly"],
                    "intentions": "Stand rock-still between Dietrich Hofmann and the open steel safe as Vienna's fight erupts over the speaker.",
                    "internal_monologue": "Kral just broke his chain. Put him down, Katarina. Come home to me in one piece.",
                    "offscreen_activity": "Inside River Street Exchange at 4:01 AM EST, Gabriel holds Dietrich Hofmann smoothly behind Beatrice's oak rail as the Geneva teleprinter audio suddenly erupts with snapping iron and shouts from Palais Bruckner's Conclave floor.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_118_script},
        "player_handoff": {
            "active_dilemma": "Clause Nine is dead and Katarina's 1919 voucher is stamped extinguished in full daylight, but desperate chained Ludvik Kral just popped his witness bolt with a concealed silver-edged brass pin and lunged straight toward Helena across green marble!",
            "prompt": "Eight minutes into the floor uproar at Thursday 10:08 AM Vienna / 4:08 AM Savannah as Ludvik Kral drives across the marble lectern aiming silver straight at Clarisse Bouchard's heir before the final roll-call ballot can close, how do you intercept him cleanly beside Celeste and Ernst Lindner?",
        },
    }

    # =========================================================================
    # BEAT 119: Great Winter Conclave Chamber - The Forger's Last Blade
    # =========================================================================
    move_119 = (
        "Moving instantaneously at Thursday 10:08 AM Vienna / 4:08 AM Savannah as Ludvik Kral snaps "
        "loose from his witness rail and drives a concealed silver-edged brass pin straight across "
        "green marble toward Helena, I step hard into his path without drawing a single weapon of "
        "my own so Safe-Conduct stays legally clean. Catching his iron wrist-ring directly with my "
        "Beat 59 scarred left palm, I pivot his weight hard across the marble lectern away from "
        "Helena's 1790 copper plate, absorbing the jagged silver tear across my left wool sleeve and "
        "ribs so Celeste and Oberrat Ernst Lindner can drop him permanently into Austrian iron."
    )

    beat_119_script = (
        "INT. PALAIS BRUCKNER - GREAT WINTER CONCLAVE CHAMBER - MORNING (THURSDAY, 10:08 AM CET / 4:08 AM EST)\n\n"
        "Seven peer benches scrape back in sudden shock as Ludvik Kral vaults the rail, a sharp "
        "silver-edged letter-pin flashing straight for Helena's throat. Katarina steps square into "
        "his arc, locking her scarred left palm onto his heavy iron wrist-ring and wrenching him "
        "sideways across the green marble; silver slices a crimson tear down her left wool sleeve "
        "and ribs before Celeste drives Ernst Lindner's weighted baton hard into Kral's diaphragm. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            75,
            {
                "location": "vienna_winter_conclave_hall",
                "medical_injury": "deep_permanent_silver_slash_across_left_palm_plus_fresh_silver_pin_tear_along_left_ribs",
                "emotional": "unguarded_hearth_anchored_tenderness -> unbowed_bloodied_sovereign_victory",
            },
            "Katarina intercepted Ludvik Kral's concealed silver lunge across green marble to shield Helena cleanly without breaking Safe-Conduct, taking a fresh silver tear along her left ribs",
        )
        + "\n\nCELESTE\n"
        "Stay down, you Bohemian forger! Grab his collar, Ernst, before he spits another lie "
        "onto Austrian marble!\n\n"
        "Uncompelled Protocol Marshal Ernst Lindner drops one iron-shod knee squarely onto Kral's "
        "shoulder blades, snapping heavy double Austrian-Geneva custody shackles tight around both "
        "wrists and hauling him upright in front of the stunned Seven Houses. "
        + sc(
            "M",
            "person_or_agent",
            "npc_ludvik_kral",
            100,
            {
                "location": "vienna_winter_conclave_hall",
                "freedom_status": "permanently_remanded_in_double_austrian_geneva_iron_for_alpine_vault_life_sentence",
                "emotional": "coiled_desperate_predatory_venom -> broken_spiteful_defeat",
            },
            "Ludvik Kral was subdued by Katarina, Celeste, and Ernst Lindner and permanently remanded in double Austrian-Geneva iron",
        )
        + "\n\nLINDNER\n"
        "Attempted assassination of a seated Eighth Peer inside an active Winter Conclave! Arrest "
        "the junior east-wing bailiff who slipped him that pin! Ludvik Kral goes straight into "
        "Geneva's deep alpine vault in double iron before noon, and no Vienna house ever signs a "
        "subpoena for him again!\n\n"
        "Blood streaks Kral's lip as Lindner's guards hoist him back toward the bronze doors. Even "
        "beaten in double iron, Kral twists his pale face back toward Katarina's bleeding left "
        "sleeve and Helena's intact copper plate with ugly, dying spite.\n\n"
        "KRAL\n"
        "Laugh while you bandage your ribs, Katarina Petrova! You think redeeming October 1919 "
        "buried New Orleans? Clarisse Bouchard's French Quarter collateral trust was never empty, "
        "and the Quarter Syndicate already knows your real name is back on open court record! "
        "Ask your little restorer why you really begged Haus Bruckner for credit in 1919!\n\n"
        "Heavy bronze doors slam shut behind Kral's dragging chains. Silence drops cold across the "
        "chamber. Helena ignores every stunned Viennese peer, pressing her clean linen scarf firm "
        "against Katarina's torn sleeve while turning straight onto Alois Gruber.\n\n"
        "HELENA\n"
        "Your star witness just tried to murder a seated peer on your own marble floor, Director "
        "Gruber, and my Advocate took silver on her ribs without drawing a blade of her own. "
        "Call the roll right now before I ask Geneva to forfeit all four hundred million francs "
        "sitting in Savannah!\n\n"
        "STERNBERG\n"
        "Enough blood on Habsburg stone, Alois! Four houses stand behind House Sternberg and "
        "Clarisse Bouchard's heir right now. Call the ballot and sign the unfreeze, or Haus "
        "Bruckner loses its Geneva seat before lunch!"
    )

    beat_119 = {
        "turn_metadata": {
            "beat_id": 119,
            "scene_title": "The Forger's Last Blade",
            "location_id": "vienna_winter_conclave_hall",
            "in_world_timestamp": "2026-12-03T10:08:00Z",
            "in_world_day_label": "Thursday, Dec 03, 2026 - 10:08 AM CET / 4:08 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "8 minutes",
            "calendar_check": "Advances monotonically +8m from Beat 118 (10:00 -> 10:08 UTC, Thursday Dec 03, 2026).",
            "why_cut_here": "Pays off Kral's concealed silver pin with real physical cost (fresh silver tear along Katarina's left ribs, zero costless fairytale win!), permanently removes Ludvik Kral into Geneva's alpine vault via uncompelled Ernst Lindner, shatters Gruber's last conservative ally (flipping the floor 5-to-2), and drops Kral's parting Season 3 New Orleans Quarter Syndicate hook!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Kral wants to murder Helena before roll-call signs; Katarina, Celeste, and Lindner want to stop him without violating Safe-Conduct.",
                    "what_if_they_fail": "Helena dies on Vienna marble and Clarisse Bouchard's Eighth Seat collapses permanently.",
                    "why_now": "Kral's silver pin is flashing inches from Helena's throat in the open chamber.",
                },
                "value_charge_flip": "physical_safety_and_ballot: lethal_ambush -> kral_permanently_removed_and_gruber_defeated_5_to_2",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (final roll-call imminent), trg_vienna_eighth_peer_proxy_bond (165.67h / 168.0h — Exception 2 forfeiture knife at Gruber's throat).",
                "someone_behaves_badly": "Ludvik Kral attempts murder inside the Winter Conclave and uses his final words to weaponize Katarina's secret 1919 New Orleans past directly in front of Helena.",
            },
            "core_problem": "IS: Katarina bleeds fresh silver across her ribs shielding Helena while Kral's parting shot plants an honest question about October 1919 New Orleans; SHOULD: Alois Gruber must concede the 5-to-2 ballot and sign Savannah's maritime unfreeze right now.",
            "pressure_and_dilemma": "Gruber faces total loss of all 400M francs and Haus Bruckner's Geneva seat under Exception 2 unless he concedes Helena's Eighth Seat and pays statutory restitution cleanly.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Kral's violent breach flips a fourth Vienna house to Sternberg's coalition, giving Helena a 5-to-2 floor supermajority.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "165.67h / 168.0h elapsed; Helena invokes Exception 2's full 400M franc forfeiture threat straight at Gruber after Kral's attack inside Palais Bruckner.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "Katarina took fresh silver across her left ribs without drawing a blade to keep Safe-Conduct spotless",
                        "Kral alleged Clarisse Bouchard's 1919 New Orleans trust is alive and connected to why Katarina needed Haus Bruckner credit in 1919",
                    ],
                    "falsely_believes": ["The New Orleans trust is simply an old forgotten estate ledger she and Katarina can settle next week"],
                    "hides": ["Fierce protective steadiness pressing her scarf to Katarina's torn sleeve while keeping absolute command over Gruber"],
                    "must_not_know": ["What specific French Quarter Syndicate rival awaits them in New Orleans"],
                },
                "npc_alois_gruber": {
                    "knows": [
                        "Kral's suicidal attack just flipped a fourth house to Mathilde von Sternberg, leaving him outvoted 5-to-2",
                        "If he resists another minute, Helena and Celeste invoke Exception 2 and strip all 400M francs plus Haus Bruckner's Geneva seat",
                    ],
                    "falsely_believes": ["Conceding gracefully today preserves Haus Bruckner's minority veto for a future Atlantic counterattack"],
                    "hides": ["Bitter cold humiliation swallowing five centuries of pride to preserve his house's survival"],
                    "must_not_know": ["How deeply Helena and Katarina's bond just hardened under blood on his own marble"],
                },
                "npc_ludvik_kral": {
                    "knows": [
                        "His freedom is over permanently inside Geneva's deep alpine vault",
                        "He planted the New Orleans 1919 Quarter Syndicate seed straight into Helena Bouchard's ears",
                    ],
                    "falsely_believes": ["Helena will turn against Katarina once she learns what happened in October 1919"],
                    "hides": ["Vicious dying satisfaction watching red blood soak Katarina's wool cuff"],
                    "must_not_know": ["That Katarina has already stopped hiding behind velvet alibis with Helena and Gabriel"],
                },
            },
            "cause_and_effect": "Katarina absorbs fresh silver on her ribs stopping Kral so Celeste and uncompelled Lindner chain Kral permanently -> Because Kral's attack flips a fourth Vienna house and hands Helena Exception 2's 400M franc hammer -> Director Alois Gruber is cornered into conceding the 5-to-2 Eighth-Seat ballot and Savannah's full maritime unfreeze.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Scream in panic or collapse into shock after nearly being stabbed.",
                    "original_chosen_reaction": "Press her own linen scarf calmly against Katarina's bleeding sleeve and immediately leverage Kral's breach to put Exception 2's 400M franc blade against Alois Gruber's throat.",
                    "new_light_reframe": "Proves Helena is not a fragile mortal ward anymore — she is Clarisse Bouchard's authentic Sovereign Eighth Peer.",
                    "voice_fingerprint_check": "Steady, sharp-eyed Georgia artisan turned fearless diplomatic peer.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp silver burn along her left ribs echoes Beat 59's Tybee dock, grounding her completely in the moment — zero panic, zero regret, only fierce clarity seeing Helena take the floor.",
                    "whole_life_pressure": "Needs stitches once the ballot closes; Gabriel is still listening anxiously over the open Geneva speaker.",
                    "sensory_perceptions": {
                        "sight": "Helena's clean cream scarf darkening red against her left sleeve while Alois Gruber goes rigid behind the dais.",
                        "hearing": "Gabriel's sharp low voice calling her name once across Geneva's speaker before Beatrice steadies the line.",
                        "touch_and_kinesthetics": "Hot silver sting along her ribs pressed firm beneath Helena's steady hand.",
                        "smell": "Fresh copper blood, wool, and cold Viennese stone.",
                        "taste": "Iron and winter dust.",
                    },
                    "triggered_memories": ["Standing over Viktor Novak's body on Tybee gravel knowing every real victory leaves a permanent mark."],
                    "emotions": {
                        "surface_emotion": "unbowed_bloodied_composure",
                        "hidden_underlying_emotion": "fierce_quiet_triumph_watching_helena_command_viennas_seven_houses",
                    },
                    "needs": ["Hold steady through the 5-to-2 roll-call, sign the maritime unfreeze, and let Gabriel know she is alive and coming home"],
                    "intentions": "Await player move closing the December Third Winter Conclave ballot.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Five centuries of Habsburg survival instinct instantly override wounded ego: lose the vote and twenty-three million francs today, or lose four hundred million and Haus Bruckner's Geneva seat forever.",
                    "whole_life_pressure": "Five of seven houses are standing behind Mathilde von Sternberg; Franziska Hofer already has the roll-call ledger open.",
                    "sensory_perceptions": {
                        "sight": "Katarina Petrova standing unbowed with fresh blood on her wool sleeve right beside Clarisse Bouchard's heir.",
                        "hearing": "Mathilde von Sternberg demanding the ballot in crisp imperial German.",
                        "touch_and_kinesthetics": "Heavy gold signet ring cold against his palm as he reaches for the ivory gavel.",
                        "smell": "Blood, beeswax, and cold cedar.",
                        "taste": "Bitter ash.",
                    },
                    "triggered_memories": ["Heinrich Bruckner warning him in 1791 never to bet the entire house vault on a wounded boar like Prague."],
                    "emotions": {
                        "surface_emotion": "icy_impeccable_dignity",
                        "hidden_underlying_emotion": "cold_wounded_fury_accepting_tactical_surrender_to_save_haus_bruckner",
                    },
                    "needs": ["Concede the Eighth Seat cleanly, sign the Immediate Maritime Unfreeze Order, and limit Haus Bruckner's restitution payout to preserve his remaining collateral"],
                    "intentions": "Strike the ivory gavel once and read the formal Seven-House roll-call onto Geneva's permanent register.",
                    "internal_monologue": "Prague's fool just cost me four hundred million francs if I fight another minute. Sign the unfreeze, seat Clarisse Bouchard's heir, pay the restitution, and live to fight across the Atlantic next spring.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Helena say 'my Advocate took silver on her ribs' sends ice straight through his veins until he hears Katarina breathing steady on the line.",
                    "whole_life_pressure": "4:08 AM EST in Savannah; Beatrice Moreau has her ink pen poised over the Maritime Unfreeze countersignature while Hofmann stares grimly at the floor.",
                    "sensory_perceptions": {
                        "sight": "Margot Beauchamp gripping Marcel's good arm in tense silence beside the Geneva teleprinter.",
                        "hearing": "Mathilde von Sternberg calling the 5-to-2 floor majority aloud from Palais Bruckner.",
                        "touch_and_kinesthetics": "Warm brass watch pressed tight inside his fist.",
                        "smell": "Cold morning rain and courtroom oak.",
                        "taste": "Dry tension.",
                    },
                    "triggered_memories": ["Bandaging Katarina's Beat 59 silver palm scar on Forsyth hearth rug swearing she would never carry a fight alone again."],
                    "emotions": {
                        "surface_emotion": "iron_restrained_stillness",
                        "hidden_underlying_emotion": "aching_fierce_urgency_to_hold_her_home_in_savannah_by_friday",
                    },
                    "needs": ["Hear the formal 5-to-2 ratification and get Katarina and Helena cleanly onto tomorrow's plane home to Georgia"],
                    "intentions": "Keep steady eyes on Dietrich Hofmann as Vienna prepares to gavel the final Season 2 verdict.",
                    "internal_monologue": "Silver along her ribs, and she still stood there without drawing a blade so Safe-Conduct held clean. Sign that parchment, Gruber, and send my woman home.",
                    "offscreen_activity": "Inside River Street Exchange at 4:08 AM EST, Gabriel stands rigid beside Beatrice's oak rail listening to the Geneva speaker confirm Kral's permanent arrest and Mathilde von Sternberg's 5-to-2 floor majority while keeping Dietrich Hofmann boxed cleanly inside the courtroom.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_119_script},
        "player_handoff": {
            "active_dilemma": "Katarina stopped Ludvik Kral's concealed silver lunge at the cost of a fresh silver tear along her left ribs, permanently remanding Kral to Geneva iron and leaving Alois Gruber outvoted 5-to-2 beneath Exception 2's 400M franc blade.",
            "prompt": "Advancing twenty-four minutes to Thursday 10:32 AM Vienna / 4:32 AM Savannah as Director Alois Gruber concedes the floor, Franziska Hofer calls the final 5-to-2 ballot seating Helena as Sovereign Eighth Peer, Celeste signs her formal two-year Geneva censure, and Vienna's 30-day Lineage Audit retires permanently, how do you close the Winter Conclave record and reassure Gabriel across the live wire?",
        },
    }

    # =========================================================================
    # BEAT 120: Great Winter Conclave Chamber - The Eighth Chair and the Censure
    #           (Retires trg_vienna_directorate_audit_summons cleanly to expired!)
    # =========================================================================
    move_120 = (
        "Advancing twenty-four minutes to Thursday at 10:32 AM Vienna / 4:32 AM Savannah with "
        "Helena's linen scarf knotted tight over my torn wool sleeve and silver rib cut, I stand "
        "upright beside the newly unbolted Eighth Sovereign Chair under my true legal name as "
        "uncompelled Kanzleirat Franziska Hofer records the 5-to-2 roll-call. Watching Alois "
        "Gruber affix his gold signet to Savannah's Immediate Maritime Unfreeze Order and statutory "
        "12M-franc Sanctuary Breach restitution while Celeste calmly signs her own two-year Geneva "
        "enforcement censure without flinching, I lean close to the open Geneva microphone just "
        "long enough for Gabriel to hear my steady voice confirm the Vienna audit is dead and we "
        "are flying home to Georgia."
    )

    beat_120_script = (
        "INT. PALAIS BRUCKNER - GREAT WINTER CONCLAVE CHAMBER - MORNING (THURSDAY, 10:32 AM CET / 4:32 AM EST)\n\n"
        "Fresh winter light cuts across wiped green marble. Uncompelled Kanzleirat Franziska Hofer "
        "blots five raised gold seals on the parchment roll-call, then places Clarisse Bouchard's "
        "ratified Eighth-Peer Charter squarely before Helena beside Alois Gruber's signed Maritime "
        "Unfreeze Order. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_vienna_directorate_audit_summons",
            100,
            {
                "activation_status": "active -> expired",
                "intensity_level": "permanently_satisfied_and_retired_by_5_to_2_winter_conclave_ratification",
            },
            "Vienna's Seven-House Directorate voted 5-to-2 to ratify Helena Bouchard as Permanent Sovereign Eighth Peer and signed Savannah's Immediate Maritime Unfreeze Order, permanently retiring trg_vienna_directorate_audit_summons",
            trigger_id="trg_vienna_directorate_audit_summons",
            targets=["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            100,
            {
                "role": "sovereign_eighth_peer_of_savannah_and_magnolia_vault_keeper",
                "emotional": "poised_razor_calm_at_the_lectern -> grounded_luminous_sovereign_authority",
                "social_relational": "permanently_seated_eighth_peer_beside_equal_sworn_advocate_katarina_petrova",
            },
            "Helena Bouchard was permanently ratified 5-to-2 as Savannah's Sovereign Eighth Peer with reciprocal biennial Atlantic charter parity",
        )
        + "\n\nHOFER\n"
        "Final Winter Conclave tally certified on Vienna and Geneva record: five houses aye, two "
        "opposed. Helena Bouchard stands permanently seated as Sovereign Eighth Peer of Savannah, "
        "Bull Street, Bay Street, and Magnolia Vault under Reciprocal Biennial Atlantic Audit. "
        "Vienna's Thirty-Day Lineage Audit is hereby permanently extinguished.\n\n"
        "Director Alois Gruber presses his heavy gold signet cleanly onto the unfreeze decree "
        "with glacial composure, sliding it across marble toward Helena while keeping his dark "
        "eyes level on Katarina's bandaged ribs. "
        + sc(
            "M",
            "person_or_agent",
            "npc_alois_gruber",
            75,
            {
                "emotional": "startled_glacial_recalculation -> humbled_razor_sharp_minority_patriarch",
                "knowledge_gained": "lost_sole_veto_and_paid_23_4m_francs_total_redemption_plus_restitution_to_preserve_haus_bruckner",
            },
            "Alois Gruber lost Haus Bruckner's sole veto and signed Savannah's full maritime unfreeze and 12M-franc restitution order",
        )
        + "\n\nGRUBER\n"
        "Immediate Maritime Unfreeze signed and wired to Zurich: Dr. Margot Beauchamp's archive "
        "endowment clears at dawn, the Whitaker building lien is voided permanently, and your Bay "
        "Street dealer's marine policy restores by nine. In Savannah, Magistrate Moreau deducts "
        "eleven point four million francs for Katarina's redeemed 1919 slip plus twelve million "
        "francs in statutory Breach-of-Sanctuary restitution before releasing Doctor Hofmann's "
        "passport and our remaining balance once both ladies touch Georgia soil.\n\n"
        "Beside the teleprinter, Celeste signs her formal Two-Year Geneva Enforcement Censure in "
        "clean black ink, unclips her silver unilateral envoy cord, and sets it flat beside Hofer's "
        "blotter without a flicker of regret. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            75,
            {
                "role": "parliamentary_geneva_observer_under_two_year_enforcement_censure",
                "emotional": "stripped_luminous_sovereign_peace -> sharp_edged_unburdened_ally",
            },
            "Celeste formally signed her two-year Geneva enforcement censure, stepping down from unilateral hunter-envoy rank into parliamentary observer status",
        )
        + "\n\nCELESTE\n"
        "Two years without an envoy's whip, and every ledger in this hall finally open to bright "
        "air. Fair exchange, Mathilde. Magistrate Moreau, log our Safe-Conduct return leg: we put "
        "Helena and Katarina on tonight's charter to Savannah, and your escrow safe closes tomorrow "
        "morning.\n\n"
        "BEATRICE (V.O.)\n"
        "Unfreeze wire just cleared Zurich into Chatham County! Margot is practically lifting the "
        "roof off my chambers, and Marcel's broker already sent confirmation! Bring her home "
        "clean, Helena.\n\n"
        "GABRIEL (V.O.)\n"
        "Sit down and let a doctor stitch those ribs before you board a plane, Katarina. Forsyth "
        "Square's front door is unlocked, the coffee pot is on, and tomorrow morning I am taking "
        "you home myself."
    )

    beat_120 = {
        "turn_metadata": {
            "beat_id": 120,
            "scene_title": "The Eighth Chair and the Censure",
            "location_id": "vienna_winter_conclave_hall",
            "in_world_timestamp": "2026-12-03T10:32:00Z",
            "in_world_day_label": "Thursday, Dec 03, 2026 - 10:32 AM CET / 4:32 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "24 minutes",
            "calendar_check": "Advances monotonically +24m from Beat 119 (10:08 -> 10:32 UTC, Thursday Dec 03, 2026).",
            "why_cut_here": "Delivers Season 2's complete, non-fairy-tale Diplomatic Verdict: Helena permanently ratified 5-to-2 as Sovereign Eighth Peer, Gruber humbled yet surviving as a sharp minority patriarch paying 23.4M francs total (11.4M redemption + 12M restitution) while unfreezing Savannah's harbor, Celeste accepting permanent two-year Geneva censure, and trg_vienna_directorate_audit_summons explicitly retired to expired!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena and Katarina want permanent ratification, maritime unfreeze, and full statutory restitution; Gruber wants to save Haus Bruckner's remaining 376.6M francs and Geneva seat.",
                    "what_if_they_fail": "Unfinished ratification leaves Savannah's harbor frozen over winter.",
                    "why_now": "The 5-to-2 Winter Conclave vote is formally entering permanent Vienna-Geneva law.",
                },
                "value_charge_flip": "vienna_audit_crisis: existential_siege -> permanently_extinguished_with_earned_costs",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons RETIRED (expired); trg_vienna_eighth_peer_proxy_bond (166.07h / 168.0h — final safe-return leg to Georgia soil).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Season 2's Vienna Conclave is won permanently with real scars (Katarina's silver rib wound, Celeste's two-year censure, Lukas's permanent consular exile, Gruber surviving in opposition, reciprocal biennial audits); SHOULD: Complete the Safe-Conduct return to Savannah cleanly to retire the escrow bond and settle mortal and intimate truths.",
            "pressure_and_dilemma": "Even in victory, trg_vienna_eighth_peer_proxy_bond stays live until Helena and Katarina physically stand inside River Street Exchange in Georgia tomorrow morning.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "expired_explicitly",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Permanently retired by 5-to-2 Winter Conclave ratification of Helena's Sovereign Eighth Seat and Gruber's signed Immediate Maritime Unfreeze Order.",
                },
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "166.07h / 168.0h elapsed; remains strictly active on its final statutory leg until Helena and Katarina step safely onto Georgia soil tomorrow morning to close Beatrice's escrow.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "She is permanently seated 5-to-2 as Savannah's Sovereign Eighth Peer under reciprocal biennial charter parity",
                        "Margot Beauchamp's archive endowment, Whitaker building lien, and Marcel's marine policy are permanently unfrozen",
                    ],
                    "falsely_believes": ["The hardest part of the week is over once she stitches Katarina's ribs and thanks Ingrid Steiner"],
                    "hides": ["Quiet lingering curiosity over Kral's parting 1919 New Orleans shout — determined to ask Katarina cleanly back in Savannah"],
                    "must_not_know": ["That Orleans Parish Succession Docket 1919-B is already being couriered to Savannah tonight"],
                },
                "npc_celeste": {
                    "knows": [
                        "She formally surrendered her unilateral hunter-envoy cord for two years on Vienna's public record",
                        "She and Katarina now stand as sharp-edged political equals rather than hunter and quarry",
                    ],
                    "falsely_believes": ["She will not have to cross the Atlantic again until Geneva's next winter session"],
                    "hides": ["Dry, unexpected pride seeing Clarisse Bouchard's heir hold the Eighth Chair cleanly"],
                    "must_not_know": ["That Mathilde von Sternberg plans to name Geneva's preliminary Atlantic audit commissioner within fourteen days"],
                },
                "npc_alois_gruber": {
                    "knows": [
                        "Haus Bruckner survived intact with 376.6M francs returning once Helena and Katarina land in Savannah",
                        "Discharging Katarina's 1919 voucher automatically unsealed Orleans Parish Succession Docket 1919-B in New Orleans",
                    ],
                    "falsely_believes": ["Louisiana's Quarter Syndicate will tie Katarina and Helena in knots faster than Vienna ever could"],
                    "hides": ["Cold grudging respect for the woman who beat him openly under her true legal name"],
                    "must_not_know": ["How completely unmasked Katarina and Gabriel's partnership has become"],
                },
            },
            "cause_and_effect": "Gruber concedes the 5-to-2 ballot, signs Savannah's unfreeze and 12M-franc restitution, and Celeste signs her two-year censure -> Because Vienna's 30-day audit permanently expires -> Helena and Katarina turn toward Ingrid Steiner's bookbindery and tonight's charter home to close Beatrice Moreau's Savannah escrow safe.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Vow cartoonish revenge or get dragged off to prison beside Kral.",
                    "original_chosen_reaction": "Sign the maritime unfreeze and 23.4M franc payout with chilly aristocratic precision, cutting his losses like a five-century grandmaster banker who intends to outlast his rivals politically.",
                    "new_light_reframe": "Preserves Gruber as an iconic surviving HBO antagonist rather than a disposable villain.",
                    "voice_fingerprint_check": "Immaculate, chillingly rational imperial Viennese financier.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Gabriel's quiet baritone across four thousand miles saying 'tomorrow morning I am taking you home myself' settles a warmth beneath her stitched ribs deeper than any victory in four centuries.",
                    "whole_life_pressure": "Needs clean sutures at an off-grid Josefstadt clinic before bidding farewell to Ingrid Steiner, Celeste, and Sternberg.",
                    "sensory_perceptions": {
                        "sight": "Celeste's surrendered silver envoy cord glinting softly beside Helena's freshly stamped Eighth-Peer Charter.",
                        "hearing": "Beatrice Moreau confirming Margot's endowment and Marcel's underwriting cleared in Chatham County.",
                        "touch_and_kinesthetics": "Warm linen pressure firm over her left ribs and Helena's steady elbow beside hers.",
                        "smell": "Fresh wax, ink, and crisp snow draft through open clerestory vents.",
                        "taste": "Clean cold air.",
                    },
                    "triggered_memories": ["Standing on Forsyth porch at Beat 64 hearing Gabriel say 'step across the brass sill and come on home.'"],
                    "emotions": {
                        "surface_emotion": "quiet_unmasked_sovereignty",
                        "hidden_underlying_emotion": "profound_aching_relief_knowing_she_won_europe_openly_without_flight_or_compulsion",
                    },
                    "needs": ["Stitch her silver rib cut, thank Frau Ingrid Steiner cleanly, settle final Vienna farewells, and fly home to Savannah"],
                    "intentions": "Await player move returning to Josefstädter Strasse to honor Ingrid Steiner.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Holding Clarisse Bouchard's ratified Eighth-Peer Charter feels heavier and realer than any title — like lifting a freshly conserved masterwork back into bright gallery light.",
                    "whole_life_pressure": "Must make sure Katarina's ribs are stitched cleanly and pick up Ingrid's calfskin binding before Schwechat boarding.",
                    "sensory_perceptions": {
                        "sight": "Five Viennese gold seals gleaming crisp beneath her grandmother's Georgia surname.",
                        "hearing": "Beatrice Moreau's rare warm laugh over Geneva's wire.",
                        "touch_and_kinesthetics": "Solid linen charter folio warm beneath her gloved palm.",
                        "smell": "Beeswax, old paper, and winter snow.",
                        "taste": "Cool vervain.",
                    },
                    "triggered_memories": ["Discovering the seven-star watermark under her raking lamp in Beat 63."],
                    "emotions": {
                        "surface_emotion": "poised_radiant_steadiness",
                        "hidden_underlying_emotion": "deep_sisterly_respect_for_katarina_standing_beside_her_through_silver_and_snow",
                    },
                    "needs": ["Get Katarina's ribs tended cleanly and return to Josefstädter Strasse before evening flight"],
                    "intentions": "Tuck the ratified charter into Ingrid's linen boards and escort Katarina straight out of Palais Bruckner.",
                    "internal_monologue": "We did it without touching a single innocent mind and without hiding behind a single fake name. Now let us get those ribs stitched and go home to Savannah.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ingrid_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet Viennese pride as she finishes tooling brass corners onto a dark calfskin archival slipcase for Helena's Savannah charter.",
                    "whole_life_pressure": "10:32 AM in Josefstadt; the two unmarked Haus Bruckner carriages outside her tram stop just abruptly pulled away down the Ringstrasse.",
                    "sensory_perceptions": {
                        "sight": "Empty snowy tram stop outside her front window where Haus Bruckner's black carriages sat all night.",
                        "hearing": "Kettle whistling softly beside her brass glue pot.",
                        "touch_and_kinesthetics": "Warm calfskin leather smooth under her bone folder.",
                        "smell": "Beeswax polish, hide glue, and fresh strudel.",
                        "taste": "Sweet plum jam.",
                    },
                    "triggered_memories": ["Packing Lukas's law books when he first left Graz for diplomatic service."],
                    "emotions": {
                        "surface_emotion": "wry_satisfied_viennese_calm",
                        "hidden_underlying_emotion": "warm_maternal_hope_wondering_what_future_her_son_will_build_in_georgia",
                    },
                    "needs": ["Hand Helena her finished calfskin slipcase before their evening plane"],
                    "intentions": "Brew fresh coffee and set two warm plates on the worktable for Helena and Katarina's return.",
                    "internal_monologue": "Haus Bruckner's carriages just scurried back down the Ringstrasse like scolded hounds. Looks like Lukas's Georgia friends won their banking fight.",
                    "offscreen_activity": "On Josefstädter Strasse, uncompelled bookbinder Frau Ingrid Steiner watches Haus Bruckner's surveillance carriages pull away from her tram stop and finishes brass-cornering Helena's calfskin charter slipcase.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_120_script},
        "player_handoff": {
            "active_dilemma": "Vienna's 30-day audit is permanently retired (trg_vienna_directorate_audit_summons expired), Helena sits 5-to-2 as Sovereign Eighth Peer, Savannah's harbor is unfrozen, and only Safe-Conduct's final return leg to Georgia remains.",
            "prompt": "Advancing three hours and thirty-eight minutes to Thursday at 2:10 PM Vienna back inside Frau Ingrid Steiner's warm hide-glue-scented bookbindery after tending your stitched rib cut, how do you and Helena repay Ingrid Steiner's uncompelled kindness honestly before your farewell at Palais Bruckner's snowy gate?",
        },
    }

    return [
        (move_117, beat_117),
        (move_118, beat_118),
        (move_119, beat_119),
        (move_120, beat_120),
    ]



def _build_beats_121_to_124() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 121-124: Daylight gratitude for uncompelled Frau Ingrid Steiner on
    Josefstädter Strasse, sharp-edged political farewell with Celeste, Sternberg, and Gruber
    at Palais Bruckner's snowy gate, closing Beatrice Moreau's Savannah iron safe and retiring
    trg_vienna_eighth_peer_proxy_bond cleanly to expired upon homecoming, and settling Bay Street
    with Savannah's completely uncompelled mortal circle."""

    # =========================================================================
    # BEAT 121: Josefstädter Strasse Bookbindery - Clean Ink and Calfskin
    # =========================================================================
    move_121 = (
        "Advancing three hours and thirty-eight minutes to Thursday afternoon at 2:10 PM in snow-"
        "lit Vienna after tending my stitched left rib cut at a quiet neighborhood clinic, I return "
        "beside Helena to Frau Ingrid Steiner's warm hide-glue-scented bookbindery on Josefstädter "
        "Strasse. Keeping my ungloved hands open across her scarred oak workbench with zero trace "
        "of velvet glamour anywhere near an ordinary citizen, I set Beatrice Moreau and Arthur "
        "Pendelton's sealed Georgia State Bar fellowship offer for Lukas Steiner beside an open "
        "round-trip Savannah winter ticket for Ingrid herself and thank her plainly for sheltering "
        "us without asking a single price."
    )

    beat_121_script = (
        "INT. INGRID STEINER'S BOOKBINDERY - JOSEFSTADTER STRASSE, VIENNA - AFTERNOON (THURSDAY, 2:10 PM CET)\n\n"
        "Afternoon winter sun warms wooden book presses and jars of golden beeswax. Uncompelled "
        "Frau Ingrid Steiner slides Helena's ratified Eighth-Peer Charter smoothly into a brass-"
        "cornered calfskin slipcase, wipes her spectacles clean, and opens Beatrice Moreau's cream "
        "Georgia envelope with her bone folder. "
        + sc(
            "M",
            "person_or_agent",
            "npc_ingrid_steiner",
            50,
            {
                "emotional": "wry_protective_hospitality -> deep_quiet_maternal_relief",
                "knowledge_gained": "lukas_earned_permanent_georgia_appellate_fellowship_and_she_holds_open_ticket_to_visit_savannah",
            },
            "Uncompelled Frau Ingrid Steiner read Lukas's Georgia appellate fellowship appointment and received a paid winter ticket to visit her son in Savannah",
        )
        + "\n\nINGRID\n"
        "Look at those Ringstrasse bank carriages gone right off my tram corner before noon, and "
        "now look at this Georgia State Bar seal for my stubborn boy. Lukas lost his Austrian "
        "consular passport for telling the truth about redacted margins, and your Judge Moreau "
        "and Mr. Pendelton built him a real appellate archive chair in Savannah instead of leaving "
        "him stranded on a dock.\n"
        "I am keeping the Savannah plane ticket, Frau Petrova, though do not think I am taking "
        "charity. I am flying over next month to inspect whether my son has learned how to press "
        "his own collars and whether Georgia bookbinders know proper linen stitching.\n\n"
        "HELENA\n"
        "Savannah's Whitaker Maritime Archive has three hundred water-damaged 1790 port ledgers "
        "waiting for a master Viennese hand, Frau Steiner. Dr. Margot Beauchamp will fight Lukas "
        "at the airport to carry your trunk. Thank you for this calfskin slipcase, and thank you "
        "for leaving your back lane unlocked when Haus Bruckner parked outside your glass. Nobody "
        "in Vienna showed us cleaner courage than you did.\n\n"
        "Ingrid packs a small hand-stitched gray cloth notebook tied with waxed hemp string and "
        "sets it gently beside Helena's leather satchel, pausing once as her keen bookbinder eyes "
        "catch the pale edge of white gauze beneath Katarina's dark wool cuff. "
        + sc(
            "W",
            "object",
            "obj_1790_joined_founders_ledger",
            50,
            {
                "spatial_location": "helena_calfskin_archive_slipcase",
                "physical_condition": "ratified_5_to_2_eighth_peer_charter_bound_in_ingrid_steiners_brass_cornered_calfskin",
                "ownership_possession": "carried_home_to_savannah_by_sovereign_eighth_peer_helena",
            },
            "Frau Ingrid Steiner bound Helena's ratified Eighth-Peer Charter into a permanent brass-cornered calfskin slipcase",
        )
        + "\n\nINGRID\n"
        "Put a second woolen shawl around your ribs before you cross that icy Ringstrasse wind, "
        "Frau Petrova. Whatever kind of banking war leaves a fresh bandage under good wool, you "
        "two walked out of that palace still looking straight into the sun. Hand Lukas this little "
        "gray notebook for me tomorrow morning, tell him to eat real soup instead of courthouse "
        "pretzels, and go home to the man waiting by your hearth. When my plane lands in Savannah "
        "next month, I expect hot coffee and honest company on your porch."
    )

    beat_121 = {
        "turn_metadata": {
            "beat_id": 121,
            "scene_title": "Clean Ink and Calfskin",
            "location_id": "vienna_josefstadt_refuge",
            "in_world_timestamp": "2026-12-03T14:10:00Z",
            "in_world_day_label": "Thursday, Dec 03, 2026 - 2:10 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 38 minutes",
            "calendar_check": "Advances monotonically +3h 38m from Beat 120 (10:32 -> 14:10 UTC, Thursday Dec 03, 2026).",
            "why_cut_here": "Pays off Ingrid and Lukas Steiner's uncompelled Season 2 arc with pure daylight dignity and craft — honoring Lukas's permanent lost Austrian passport while building him a grounded Savannah future and preserving Ingrid's 100% mortal Fog of War.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Helena want to repay Ingrid Steiner cleanly in daylight without pity or glamour; Ingrid wants confirmation her son's sacrifice built a real honest life.",
                    "what_if_they_fail": "Leaving ordinary helpers behind as collateral would betray everything Katarina fought to change across Season 2.",
                    "why_now": "Two hours remain before Schwechat evening departure back to Savannah.",
                },
                "value_charge_flip": "mortal_cost: uncompensated_exile -> honored_with_dignified_daylight_craft",
                "active_opposition_and_clock": "trg_vienna_eighth_peer_proxy_bond (169.70h nominal elapsed, extended cleanly under Safe-Conduct return leg until Savannah landing).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Lukas Steiner lost his Austrian consular passport permanently and Ingrid risked Haus Bruckner surveillance sheltering two strangers; SHOULD: Real gratitude honors human craft and agency cleanly in open daylight.",
            "pressure_and_dilemma": "Even in quiet Viennese relief, Celeste and Mathilde von Sternberg still wait at Palais Bruckner's iron gate before their evening plane lifts off for Savannah.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Final Safe-Conduct return leg active; Beatrice Moreau retains Dietrich Hofmann's passport and 376.6M franc balance until Katarina and Helena step safely into River Street Exchange tomorrow morning.",
                },
            ],
            "who_knows_what": {
                "npc_ingrid_steiner": {
                    "knows": [
                        "Lukas accepted a permanent Chatham County appellate archive fellowship under Judge Beatrice Moreau and Arthur Pendelton",
                        "Helena's charter won the Vienna dispute and Haus Bruckner's carriages vanished off her tram stop",
                    ],
                    "falsely_believes": ["Katarina's bandaged rib came from a rough scuffle with private Ringstrasse security thugs"],
                    "hides": ["Warm quiet pride sending her hand-stitched gray notebook across the ocean to her son"],
                    "must_not_know": ["Anything about vampires, silver blades, or blood-oaths"],
                },
                "npc_helena": {
                    "knows": [
                        "Ingrid's hand-sewn calfskin slipcase now holds Savannah's permanent 5-to-2 Eighth-Peer Charter",
                        "Celeste and Grafin Mathilde von Sternberg requested a crisp parting word outside Palais Bruckner's cloister at 4:45 PM",
                    ],
                    "falsely_believes": ["The farewell at Palais Bruckner's gate will simply be brief diplomatic protocol"],
                    "hides": ["Quiet steady resolve to ask Katarina honestly about October 1919 New Orleans once they are safely back in Georgia"],
                    "must_not_know": ["That Alois Gruber intends to meet them at the snowy cloister gate himself"],
                },
            },
            "cause_and_effect": "Katarina and Helena return to Josefstädter Strasse to honor Ingrid Steiner with Lukas's Georgia fellowship and Savannah ticket -> Because Ingrid binds Helena's charter in calfskin and sends a hand-stitched notebook for Lukas -> Ordinary mortal lives emerge dignified and intact before Katarina faces Celeste, Sternberg, and Gruber at the cloister gate.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ingrid_steiner",
                    "obvious_cliche_reaction": "Gush tearfully and thank the wealthy heroines for rescuing her family.",
                    "original_chosen_reaction": "Accept the Georgia ticket briskly on equal Viennese craftsman terms, teasing about checking Lukas's pressed collars and inspecting Savannah's linen stitching.",
                    "new_light_reframe": "Preserves Ingrid's sharp 64-year-old Viennese backbone and makes daylight gratitude feel genuinely earned.",
                    "voice_fingerprint_check": "Dry, warm, unsentimental Viennese master bookbinder.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Smelling beeswax and hide glue in a quiet ordinary workshop where nobody's mind was ever touched feels sweeter than any grand parlor she ever owned.",
                    "whole_life_pressure": "Stitched silver cut pulls faintly along her left ribs; evening charter to Savannah departs at 7:00 PM CET after a 4:45 PM farewell at Palais Bruckner's cloister.",
                    "sensory_perceptions": {
                        "sight": "Bright brass corners glinting along Helena's calfskin charter slipcase.",
                        "hearing": "Ingrid's bone folder tapping neatly against oak beside a humming porcelain kettle.",
                        "touch_and_kinesthetics": "Warm wool shawl folded lightly over her bandaged ribs.",
                        "smell": "Beeswax, linen thread, and plum strudel.",
                        "taste": "Sweet dark coffee.",
                    },
                    "triggered_memories": ["Paying for Raymond Cleary's mother's roof back in Season 1 Beat 13 — realizing how far she has come from transactional velvet favors to clean daylight respect."],
                    "emotions": {
                        "surface_emotion": "quiet_grounded_warmth",
                        "hidden_underlying_emotion": "deep_unhurried_longing_to_hear_forsyth_squares_front_latch_click_behind_her_tomorrow",
                    },
                    "needs": ["Settle final Vienna farewells with Celeste and Sternberg at 4:45 PM", "Board tonight's flight back to Savannah safely"],
                    "intentions": "Await player move crossing the snowy Ringstrasse to Palais Bruckner's iron cloister.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ingrid_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "Lifelong craft pride glows quietly watching Helena handle the calfskin slipcase with genuine artisan reverence.",
                    "whole_life_pressure": "Needs to lock her shop by five and call her sister in Graz to boast quietly about Lukas's new Georgia fellowship.",
                    "sensory_perceptions": {
                        "sight": "Georgia State Bar seal gleaming blue-black beneath her desk lamp.",
                        "hearing": "Tram bell clanging cleanly down Josefstädter Strasse.",
                        "touch_and_kinesthetics": "Waxed hemp twine smooth between her calloused thumbs.",
                        "smell": "Hide glue, leather oil, and warm tea.",
                        "taste": "Spiced coffee.",
                    },
                    "triggered_memories": ["Teaching six-year-old Lukas how to sew signatures straight so a book never breaks its spine."],
                    "emotions": {
                        "surface_emotion": "brisk_viennese_good_humor",
                        "hidden_underlying_emotion": "deep_maternal_peace_knowing_her_son_has_a_worthy_home_across_the_water",
                    },
                    "needs": ["Send Lukas his hand-stitched notebook safely via Helena", "Close up shop in peace tonight"],
                    "intentions": "See both women out to the snowy tram lane with warm strudel wrapped in butcher paper.",
                    "internal_monologue": "A real appellate fellowship in Georgia and no Ringstrasse banker breathing down his collar. My stubborn boy landed on both feet after all.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Wearing her plain dark slate wool coat without the old silver unilateral envoy cord feels starkly, cleanly bracing in Vienna's twilight snow.",
                    "whole_life_pressure": "Waiting beneath Palais Bruckner's iron cloister arches at 4:40 PM ahead of Katarina and Helena's airport car; Geneva's train east leaves at 8:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Grafin Mathilde von Sternberg and Alois Gruber both stepping separately across the snow-dusted flagstones toward the iron gate.",
                        "hearing": "Distant St. Stephen's bell tolling the half hour across winter fog.",
                        "touch_and_kinesthetics": "Plain leather glove cool against forged iron lattice.",
                        "smell": "Woodsmoke, snow, and roasted chestnuts from the plaza.",
                        "taste": "Crisp winter frost.",
                    },
                    "triggered_memories": ["Standing on Bay Street's wet cobbles a month ago hunting Katarina Petrova with an 1810 ivory parasol."],
                    "emotions": {
                        "surface_emotion": "spare_alpine_clarity",
                        "hidden_underlying_emotion": "dry_wry_respect_realizing_katarina_petrova_proved_to_be_her_most_honest_equal",
                    },
                    "needs": ["Part cleanly from Katarina and Helena as sharp-edged political allies before boarding Geneva's night train"],
                    "intentions": "Stand squarely beside the iron cloister lantern when Katarina's car pulls up at 4:45 PM.",
                    "internal_monologue": "No ivory parasol, no unilateral whip, and no hidden 1711 wax. Strange how light a coat feels once you stop carrying somebody else's empire on your shoulders.",
                    "offscreen_activity": "Beneath Palais Bruckner's snowy iron cloister, unmasked Celeste waits in plain dark wool as both Grafin Mathilde von Sternberg and Director Alois Gruber step into the winter courtyard for a sharp final word before Katarina and Helena depart for Schwechat.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_121_script},
        "player_handoff": {
            "active_dilemma": "Ingrid Steiner's bookbindery is settled cleanly in daylight; now Celeste waits beneath Palais Bruckner's snowy iron cloister ahead of tonight's Savannah flight, with both Mathilde von Sternberg and Alois Gruber stepping across the courtyard.",
            "prompt": "Advancing two hours and thirty-five minutes to Thursday dusk at 4:45 PM beneath Palais Bruckner's lantern-lit iron cloister as snow falls across Vienna, how do you part from sharp-edged ally Celeste, pragmatic peer Mathilde von Sternberg, and surviving rival Director Alois Gruber before flying home to Savannah?",
        },
    }

    # =========================================================================
    # BEAT 122: Palais Bruckner Cloister - Alpine Truce at the Gate
    # =========================================================================
    move_122 = (
        "Advancing two hours and thirty-five minutes to Thursday dusk at 4:45 PM beneath Palais "
        "Bruckner's snowy iron cloister while our Schwechat airport car idles at the curb, I step "
        "across the white flagstones beside Helena to face Celeste in her plain dark wool coat "
        "without the old silver hunter-envoy braid. Offering Celeste a crisp, unvarnished nod of "
        "sharp-edged political equality rather than soft sentiment, I turn smoothly as Grafin "
        "Mathilde von Sternberg and Director Alois Gruber cross the lantern-lit archway to deliver "
        "Vienna's parting terms."
    )

    beat_122_script = (
        "EXT. PALAIS BRUCKNER - SNOWY IRON CLOISTER - DUSK (THURSDAY, 4:45 PM CET)\n\n"
        "Lanterns throw pale amber pools across fresh snow. Celeste stands stripped of her silver "
        "envoy cord beside the wrought-iron gate, hands folded calmly inside plain charcoal wool, "
        "as Grafin Mathilde von Sternberg and Director Alois Gruber pause six paces opposite "
        "beneath the stone arch. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            50,
            {
                "location": "vienna_palais_bruckner_cloister",
                "emotional": "sharp_edged_unburdened_ally -> dry_unsentimental_equal_respect",
                "social_relational": "forged_sharp_edged_political_alliance_with_katarina_and_helena_without_velvet_sentiment",
            },
            "Celeste parted from Katarina and Helena as a sharp-edged parliamentary equal under her two-year Geneva censure",
        )
        + "\n\nCELESTE\n"
        "Do not look sentimental in Vienna snow, Katarina; it ruins four centuries of earned "
        "reputation. You beat my hunt in Savannah, stood openly under your true name on Vienna's "
        "marble, and cost me my envoy's whip in full daylight. In return, you gained an ally on "
        "Geneva's parliamentary floor who actually reads your footnotes before she votes. Keep "
        "your stitches dry until Georgia, and wire Geneva the instant New Orleans shows its teeth.\n\n"
        "STERNBERG\n"
        "And do not imagine Savannah's Eighth Chair is a velvet retirement cushion, Fraulein "
        "Bouchard. Within fourteen days Geneva and House Sternberg will appoint our preliminary "
        "commissioner for the First Biennial Reciprocal Atlantic Audit. Charleston's cotton "
        "factors and New Orleans's shipping houses are already clamoring for Savannah to arbitrate "
        "spring tariffs. You demanded equal stature with Vienna; now govern it in daylight.\n\n"
        "HELENA\n"
        "Send your commissioner's name straight to Bull Street, Grafin, and bring Vienna's 1790 "
        "cargo ledgers in the same leather case. Savannah does not flinch at open daylight, and "
        "neither does my sworn Advocate. Our seats were paid for in clean ink and honest scars.\n\n"
        "Director Alois Gruber steps one measured pace forward into the lantern glow, gold signet "
        "gleaming quiet against black cashmere, offering Katarina a cold, unmistakable incline of "
        "his silver head. "
        + sc(
            "M",
            "person_or_agent",
            "npc_alois_gruber",
            25,
            {
                "location": "vienna_palais_bruckner_cloister",
                "emotional": "humbled_razor_sharp_minority_patriarch -> icy_watchful_respect",
            },
            "Alois Gruber delivered a chilly parting warning that discharging October 1919 unsealed Orleans Parish Succession Docket 1919-B in New Orleans",
        )
        + "\n\nGRUBER\n"
        "Twenty-three point four million francs poorer, stripped of sole veto, and forced to watch "
        "my own counter-annex open to five houses. Well played, Katarina Petrova, without a single "
        "forged passport or compelled mortal clerk. Only remember one small detail once your boots "
        "touch Georgia soil tomorrow: extinguishing October 1919 automatically broke the century "
        "seal on Orleans Parish Succession Docket 1919-B in New Orleans. Clarisse Bouchard's "
        "Louisiana executors are far less polite than Vienna, and they have waited a long time "
        "to ask why you needed Haus Bruckner's coin that autumn. Safe flight home."
    )

    beat_122 = {
        "turn_metadata": {
            "beat_id": 122,
            "scene_title": "Alpine Truce at the Gate",
            "location_id": "vienna_palais_bruckner_cloister",
            "in_world_timestamp": "2026-12-03T16:45:00Z",
            "in_world_day_label": "Thursday, Dec 03, 2026 - 4:45 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 35 minutes",
            "calendar_check": "Advances monotonically +2h 35m from Beat 121 (14:10 -> 16:45 UTC, Thursday Dec 03, 2026).",
            "why_cut_here": "Seals Katarina's sharp-edged political alliance with Celeste without saccharine hugs, gives Mathilde von Sternberg and Alois Gruber unforgettable HBO-grade parting lines, and cleanly tees up both Season 3 engines (Biennial Atlantic Governance Audit + Orleans Parish Docket 1919-B) before the transatlantic return home!",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Celeste wants unsentimental adult parity; Sternberg wants Helena ready to govern the Atlantic seat; Gruber wants Katarina to know his defeat unsealed New Orleans 1919.",
                    "what_if_they_fail": "Mistaking Vienna's victory for a fairy-tale retirement would blind Savannah to spring's Atlantic and New Orleans storms.",
                    "why_now": "The Schwechat charter car is idling at the iron gate for the flight home to Savannah.",
                },
                "value_charge_flip": "vienna_rivals: enemies_at_war -> sharp_edged_continental_equals_and_surviving_opposition",
                "active_opposition_and_clock": "trg_vienna_eighth_peer_proxy_bond (final Safe-Conduct flight home to River Street Exchange tomorrow morning).",
                "someone_behaves_badly": "Alois Gruber refuses to disappear politely, using his parting bow to remind Katarina that discharging 1919 just woke New Orleans's probate sharks.",
            },
            "core_problem": "IS: Season 2's Vienna campaign ends not in a magic reset but in a reshaped Atlantic political map where Celeste, Sternberg, and Gruber all survive with sharp edges intact; SHOULD: Katarina and Helena board tonight's flight cleanly to close Beatrice Moreau's safe in Savannah tomorrow morning.",
            "pressure_and_dilemma": "Katarina leaves Vienna completely free under her real name while knowing New Orleans 1919 will demand unmasked candor with Helena and Gabriel back home.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Safe-Conduct return leg active across tonight's Vienna-to-Savannah flight; expires cleanly upon physical appearance before Beatrice Moreau tomorrow morning.",
                },
            ],
            "who_knows_what": {
                "npc_celeste": {
                    "knows": [
                        "She returns to Geneva tonight as a parliamentary observer under two-year enforcement censure",
                        "She and Katarina hold a genuine sharp-edged political truce built on mutual survival and candor",
                    ],
                    "falsely_believes": ["Her transatlantic work is finished until spring's formal Geneva session"],
                    "hides": ["Quiet alpine satisfaction watching Alois Gruber bow to Katarina Petrova in his own courtyard"],
                    "must_not_know": ["What specific secret awaits Katarina inside Orleans Parish Succession Docket 1919-B"],
                },
                "npc_mathilde_sternberg": {
                    "knows": [
                        "House Sternberg now leads Vienna's moderate majority while Haus Bruckner sits humbled in minority opposition",
                        "Charleston and New Orleans shipping disputes are already surging toward Savannah's new Eighth Seat",
                    ],
                    "falsely_believes": ["Helena will struggle with the sheer administrative weight of Atlantic arbitration"],
                    "hides": ["Keen political anticipation sending Geneva's 14-day preliminary commissioner notice straight to Bull Street"],
                    "must_not_know": ["What hidden Louisiana syndicate ties bind Clarisse Bouchard's 1919 trust"],
                },
                "npc_alois_gruber": {
                    "knows": [
                        "Haus Bruckner's remaining 376.6M francs and Dietrich Hofmann's passport release tomorrow morning in Savannah",
                        "Orleans Parish Succession Docket 1919-B is already in motion across Louisiana",
                    ],
                    "falsely_believes": ["Louisiana's Quarter Syndicate will fracture Katarina and Helena before spring"],
                    "hides": ["Cold grandmaster patience planning his long minority game"],
                    "must_not_know": ["That Katarina will face New Orleans openly alongside both Gabriel and Helena"],
                },
            },
            "cause_and_effect": "Celeste seals her sharp-edged parliamentary alliance, Sternberg warns of the 14-day Atlantic governance notice, and Gruber drops his New Orleans 1919-B parting shot -> Because Katarina absorbs every word unmasked without flinching -> She and Helena board the evening flight home to close Beatrice's Savannah safe.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Embrace Katarina warmly and swear eternal sisterhood.",
                    "original_chosen_reaction": "Mock sentimentality dryly in Vienna snow, tally the exact political score between them, and offer unsentimental parliamentary parity.",
                    "new_light_reframe": "Honors Celeste's 420-year-old voice fingerprint and keeps their alliance razor-sharp for Season 3.",
                    "voice_fingerprint_check": "Crisp, unsentimental, alpine aristocrat.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Alois Gruber bow across Vienna snow without a single false passport in her coat settles a deep, quiet certainty into her bones.",
                    "whole_life_pressure": "Twenty-two hours from now she will stand back inside River Street Exchange and look straight into Gabriel's eyes.",
                    "sensory_perceptions": {
                        "sight": "Snow settling white on Celeste's dark wool shoulder where her silver envoy braid used to sit.",
                        "hearing": "Idling airport sedan hum drifting past the iron gate.",
                        "touch_and_kinesthetics": "Warm wool collar pulled up against crisp alpine dusk.",
                        "smell": "Woodsmoke, snow, and cedar.",
                        "taste": "Cold clean winter air.",
                    },
                    "triggered_memories": ["Standing beneath Tybee Light swearing she would never hide behind aliases again."],
                    "emotions": {
                        "surface_emotion": "cool_unbowed_serenity",
                        "hidden_underlying_emotion": "fierce_quiet_anticipation_for_georgia_sunlight_and_gabriels_hands",
                    },
                    "needs": ["Fly home cleanly to Savannah with Helena and close Beatrice Moreau's iron safe tomorrow morning"],
                    "intentions": "Await player move advancing across the Atlantic into Friday morning at River Street Exchange.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Sternberg tell her to govern the Atlantic seat wakes crisp, grounded focus rather than fear — Savannah is finally answering Europe at full height.",
                    "whole_life_pressure": "Needs to keep Ingrid's calfskin slipcase dry on the overnight charter back to Georgia.",
                    "sensory_perceptions": {
                        "sight": "Alois Gruber turning cleanly back into Palais Bruckner's shadow like a winter chess player resetting his board.",
                        "hearing": "Celeste's crisp boots crunching snow toward the Geneva station carriage.",
                        "touch_and_kinesthetics": "Brass-cornered calfskin slipcase tucked securely beneath her left arm.",
                        "smell": "Frost and damp wool.",
                        "taste": "Cold air.",
                    },
                    "triggered_memories": ["Stepping off Savannah's rainy runway into Vienna six days ago wondering if they would ever come back intact."],
                    "emotions": {
                        "surface_emotion": "steady_sovereign_poise",
                        "hidden_underlying_emotion": "quiet_relief_headed_home_to_bull_street_and_savannah_sun",
                    },
                    "needs": ["Board the Savannah flight and retire Beatrice's Safe-Conduct bond tomorrow morning"],
                    "intentions": "Open the sedan door beside Katarina and ride straight for Schwechat Airport.",
                    "internal_monologue": "Gruber bowed, Celeste stood straight in daylight, and Mathilde von Sternberg gave us fourteen days before the Atlantic board moves again. Let us go home to Savannah.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Counting down the hours until Friday 9:30 AM EST inside Forsyth parlor as Lowcountry sun dries out Thursday's rain.",
                    "whole_life_pressure": "10:45 AM Thursday in Savannah; he already checked the bolted brass sill, swept the porch brick, and confirmed Beatrice Moreau's 9:30 AM Friday escrow-closure docket.",
                    "sensory_perceptions": {
                        "sight": "Katarina's solid brass front-door key gleaming steady atop his 1919 letter on the sunlit parlor table.",
                        "hearing": "Bill Evans turning soft on the turntable while live oaks rustle outside.",
                        "touch_and_kinesthetics": "Warm china coffee mug steady in his scarred hand.",
                        "smell": "Cedar hearth ash, fresh chicory coffee, and rain-washed magnolia leaves.",
                        "taste": "Dark roast coffee.",
                    },
                    "triggered_memories": ["Watching Katarina step out onto Forsyth porch in Beat 95 leaving her key openly behind as a promise to return."],
                    "emotions": {
                        "surface_emotion": "quiet_grounded_patience",
                        "hidden_underlying_emotion": "fierce_aching_devotion_waiting_for_tomorrow_morning",
                    },
                    "needs": ["Stand beside Beatrice's iron safe at 9:30 AM tomorrow to close Hofmann's escrow and bring Katarina straight back across Forsyth Square's sill"],
                    "intentions": "Iron a fresh linen shirt, lock Forsyth's latch lightly, and be at River Street Exchange thirty minutes early tomorrow morning.",
                    "internal_monologue": "Tomorrow at nine-thirty Beatrice closes that iron safe, Dietrich Hofmann gets his passport and walks out of our city, and I finally get my hands back on Katarina Petrova.",
                    "offscreen_activity": "At Forsyth Square in Georgia, Gabriel tidies the sunlit parlor beside Katarina's untouched brass key and 1919 letter, confirming Beatrice Moreau's Friday 9:30 AM courtroom docket to close Hofmann's Safe-Conduct Escrow permanently.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_122_script},
        "player_handoff": {
            "active_dilemma": "Vienna's farewells are sealed with sharp-edged parity and surviving stakes; tonight's transatlantic flight brings Helena and Katarina home to Savannah to close Beatrice Moreau's iron safe and reunite with Gabriel.",
            "prompt": "Advancing twenty-one hours and forty-five minutes across the Atlantic flight to Friday morning at 9:30 AM EST inside sunlit River Street Exchange as Magistrate Beatrice Moreau prepares to gavel trg_vienna_eighth_peer_proxy_bond permanently expired, return Dietrich Hofmann's passport and reduced collateral balance, and clear the room so Gabriel can step straight across the oak floor toward you, how do you close Season 2's escrow cleanly?",
        },
    }

    # =========================================================================
    # BEAT 123: River Street Exchange - Closing the Iron Safe (HOMECOMING)
    #           (Retires trg_vienna_eighth_peer_proxy_bond cleanly to expired!)
    # =========================================================================
    move_123 = (
        "Advancing twenty-one hours and forty-five minutes across our overnight transatlantic flight "
        "to Friday morning at 9:30 AM EST in warm sunlit Savannah, I walk straight through River "
        "Street Exchange's open mahogany doors beside sovereign Eighth Peer Helena holding Frau "
        "Ingrid Steiner's calfskin charter slipcase. Stepping calmly before Magistrate Beatrice "
        "Moreau's oak bench under my true legal name so she can retire Vienna's Safe-Conduct Escrow "
        "Bond permanently and hand Dr. Dietrich Hofmann his Austrian passport and reduced collateral "
        "balance, I let my eyes lock straight onto Gabriel standing four paces away beside the "
        "sunlit tall windows for the first time since Vienna's border bar split us apart."
    )

    beat_123_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - MORNING (FRIDAY, 9:30 AM EST)\n\n"
        "Warm Georgia sunlight streams across tall riverfront glass. Magistrate Beatrice Moreau "
        "verifies Helena and Katarina's open appearance under Geneva seal, strikes her oak gavel "
        "once with crisp finality, and slides Dr. Dietrich Hofmann's Austrian passport plus his "
        "reduced collateral folio across the rail. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_vienna_eighth_peer_proxy_bond",
            100,
            {
                "activation_status": "active -> expired",
                "intensity_level": "cleanly_discharged_and_retired_upon_safe_return_to_georgia_soil",
            },
            "Helena Bouchard and Katarina Petrova returned safely onto Georgia soil under their true names, allowing Beatrice Moreau to settle the 23.4M franc statutory deductions and permanently retire trg_vienna_eighth_peer_proxy_bond",
            trigger_id="trg_vienna_eighth_peer_proxy_bond",
            targets=["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
        )
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "river_street_exchange",
                "emotional": "unbowed_bloodied_sovereign_victory -> deeply_anchored_savannah_homecoming",
            },
            "Katarina Petrova stepped safely back onto Savannah soil openly under her true name, closing Season 2's Vienna Safe-Conduct bond cleanly",
        )
        + "\n\nBEATRICE\n"
        "Safe-Conduct Surety Bond satisfied in full and permanently extinguished on Savannah and "
        "Geneva record! Twenty-three point four million Swiss francs transferred cleanly out of "
        "escrow: eleven point four million discharging Katarina Petrova's 1919 voucher, and "
        "twelve million paid into Savannah harbor and archive restitution. Take your passport and "
        "your remaining three hundred seventy-six point six million francs off Georgia soil by "
        "sundown, Doctor Hofmann.\n\n"
        "Dietrich Hofmann pockets his passport with immaculate, frost-edged composure, offering "
        "Helena a stiff Viennese bow before turning his cool grey eyes across Beatrice's bench "
        "straight at Gabriel. "
        + sc(
            "M",
            "person_or_agent",
            "npc_dietrich_hofmann",
            75,
            {
                "location": "river_street_exchange",
                "emotional": "cold_cornered_ruthlessness -> chilled_formal_departure",
                "social_relational": "escrow_bond_closed_ordered_to_depart_savannah_by_sundown",
            },
            "Dietrich Hofmann collected his passport and reduced collateral balance after losing 23.4M francs to Savannah restitution and 1919 redemption",
        )
        + "\n\nHOFMANN\n"
        "Savannah proved a remarkably expensive winter port, Magistrate. Enjoy your newly Seated "
        "Eighth Chair, Fraulein Bouchard. And do recall, Gabriel: my departure lifts Georgia's "
        "escrow hold, yet your Austrian customs bar from Tybee Island remains formally noted in "
        "Vienna's registry until the First Biennial Audit clears. Good morning.\n\n"
        "HELENA\n"
        "We will clear Gabriel's ledger on the very first spring audit docket, Doctor Hofmann, "
        "right after we inspect Haus Bruckner's Atlantic books. Have a smooth flight back to "
        "Vienna.\n\n"
        "Heavy mahogany doors click shut behind Hofmann's brisk heels. Beatrice laughs once, dry "
        "and warm, slipping out into the hall with Helena toward Margot's archive. Across sunlit "
        "oak boards, Gabriel crosses four paces in two quiet strides, catching Katarina's scarred "
        "left palm gently inside his warm hand while grazing softly above her bandaged ribs. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            75,
            {
                "location": "river_street_exchange",
                "emotional": "iron_eve_of_battle_resolve -> fierce_warm_homecoming_devotion",
            },
            "Gabriel reunited physically with Katarina inside sunlit River Street Exchange the instant Beatrice closed Season 2's escrow safe",
        )
        + "\n\nGABRIEL\n"
        "Six days, four thousand miles, seven Vienna houses, and one stubborn woman who walked "
        "straight back through the front doors under her own name. Let me feel your pulse under "
        "my thumb for five seconds, Katarina, before we go face Margot and Marcel on Bay Street. "
        "Your brass key never moved an inch off 1919 all week, and tonight Forsyth Square's latch "
        "stays bolted behind us while nobody talks about European banks until morning."
    )

    beat_123 = {
        "turn_metadata": {
            "beat_id": 123,
            "scene_title": "Closing the Iron Safe",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-12-04T14:30:00Z",
            "in_world_day_label": "Friday, Dec 04, 2026 - 9:30 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "21 hours 45 minutes",
            "calendar_check": "Advances monotonically +21h 45m from Beat 122 (Thu 16:45 -> Fri 14:30 UTC, Dec 04, 2026 = 9:30 AM EST Savannah) across overnight Vienna-to-Savannah return flight.",
            "why_cut_here": "Cleanly retires Season 2's second active trigger (trg_vienna_eighth_peer_proxy_bond -> expired), settles Dietrich Hofmann's departure while honestly preserving Gabriel's Austrian customs bar as a real permanent cost until the biennial audit, and delivers the electric, restrained first physical touch between Katarina and Gabriel back on Georgia soil!",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Beatrice and Katarina want clean closure of the Safe-Conduct bond and Hofmann off Georgia soil; Gabriel wants Katarina back in his hands alive.",
                    "what_if_they_fail": "Leaving Hofmann lingering under contested escrow keeps Savannah's harbor tangled in Vienna bureaucracy.",
                    "why_now": "Helena and Katarina just stepped off the transatlantic charter onto Georgia soil.",
                },
                "value_charge_flip": "transatlantic_separation: barred_across_an_ocean -> reunited_in_georgia_sunlight",
                "active_opposition_and_clock": "trg_vienna_eighth_peer_proxy_bond RETIRED (expired); zero active Season 2 triggers remain!",
                "someone_behaves_badly": "Dietrich Hofmann uses his parting bow to remind Gabriel coolly that his Austrian customs bar remains formally on Vienna's books until the first biennial audit.",
            },
            "core_problem": "IS: Season 2's escrow safe closes cleanly with zero remaining Vienna triggers, yet permanent scars (Gabriel's customs bar, Katarina's stitched ribs, Lukas's lost Austrian passport) stay honestly on the ledger; SHOULD: Settle Savannah's uncompelled mortal circle in bright noon light before tonight's homecoming in Forsyth parlor.",
            "pressure_and_dilemma": "Even with Vienna's war settled, both the unfrozen Bay Street harbor and tonight's unguarded return home carry the quiet weight of everything they paid to stand free.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
                    "status": "expired_explicitly",
                    "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Cleanly discharged and permanently expired upon Helena and Katarina's safe physical return to River Street Exchange; 23.4M francs deducted (11.4M redemption + 12M restitution) and Hofmann's passport returned with sundown departure order.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Katarina is physically home alive in Savannah with her 1919 slip permanently extinguished and Vienna's audit dead",
                        "His Season 1 Beat 23 Austrian customs bar stays formally logged until the First Biennial Audit clears",
                    ],
                    "falsely_believes": ["Tonight and tomorrow morning will belong purely to quiet Savannah homecoming before any new European docket arrives"],
                    "hides": ["Overwhelming, bone-deep tenderness feeling Katarina's steady pulse beneath his thumb again after six days apart"],
                    "must_not_know": ["That Orleans Parish Succession Docket 1919-B is already en route by certified Louisiana courier to Forsyth Square tomorrow dawn"],
                },
                "npc_dietrich_hofmann": {
                    "knows": [
                        "Haus Bruckner absorbed 23.4M francs in verified Savannah deductions and lost its sole Vienna veto",
                        "He must vacate Georgia by sundown with zero remaining legal pretext in Savannah",
                    ],
                    "falsely_believes": ["He will never have to negotiate across Beatrice Moreau's oak bench again"],
                    "hides": ["Chilled reluctant respect for Gabriel and Beatrice holding Savannah's safe unbroken through rain and wire holds"],
                    "must_not_know": ["How quickly New Orleans 1919-B will draw Savannah's circle into Louisiana"],
                },
                "npc_beatrice_moreau": {
                    "knows": [
                        "Both Season 2 Vienna triggers are permanently closed on Savannah and Geneva record",
                        "Twelve million francs in Breach-of-Sanctuary restitution just funded Savannah's harbor and archive protection cleanly",
                    ],
                    "falsely_believes": ["She has earned a quiet December before spring's Atlantic customs docket opens"],
                    "hides": ["Dry fierce satisfaction locking her steel courtroom safe shut empty of Viennese bonds"],
                    "must_not_know": ["That Louisiana probate papers are already crossing the Georgia state line"],
                },
            },
            "cause_and_effect": "Katarina and Helena return safely to River Street Exchange -> Because Beatrice Moreau closes escrow, retires trg_vienna_eighth_peer_proxy_bond, and sends Hofmann out of Georgia -> Katarina and Gabriel touch again in warm Georgia sunlight before walking down to celebrate Bay Street's unfreezing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Sweep Katarina off her feet in a melodramatic courtroom kiss in front of Beatrice and Hofmann.",
                    "original_chosen_reaction": "Wait with iron restraint until the mahogany door clicks shut behind Hofmann, then cross in two quiet strides to hold her scarred palm steady against his thumb and brush lightly above her stitched ribs.",
                    "new_light_reframe": "Makes their understated courtroom reunion ten times more charged and builds natural tension straight toward Beat 125's homecoming night.",
                    "voice_fingerprint_check": "Low, grounded, intensely protective Southern-rooted gentleman.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Feeling Gabriel's warm hand close cleanly over her scarred left palm dissolves six days of Viennese winter frost straight out of her shoulders.",
                    "whole_life_pressure": "Margot Beauchamp, Marcel, Raymond Cleary, Arthur Pendelton, and Lukas Steiner are waiting at Whitaker Maritime Archive at 12:15 PM.",
                    "sensory_perceptions": {
                        "sight": "Sun motes floating bright over Beatrice's closed steel safe and the familiar silver watch chain across Gabriel's dark waistcoat.",
                        "hearing": "Savannah river barges lowing lazily beyond the tall sunlit panes.",
                        "touch_and_kinesthetics": "Gabriel's steady thumb resting warm against the pulse inside her wrist.",
                        "smell": "Warm pine floors, sunlit wool, and Gabriel's faint cedar-and-coffee scent.",
                        "taste": "Warm Lowcountry air.",
                    },
                    "triggered_memories": ["Leaving Forsyth gallery in Beat 95 wondering whether ten o'clock in Vienna would let her come back to this touch."],
                    "emotions": {
                        "surface_emotion": "quiet_radiant_composure",
                        "hidden_underlying_emotion": "deep_unmasked_devotion_feeling_truly_home_at_last",
                    },
                    "needs": ["Honor Margot, Marcel, Raymond, Arthur, and Lukas at Whitaker Archive at noon, then go home to Forsyth Square with Gabriel"],
                    "intentions": "Await player move walking down sunlit Bay Street to Whitaker Maritime Archive.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Touching her warm scarred palm after listening to steel clash over a Vienna speaker yesterday morning makes every ounce of century armor vanish cleanly.",
                    "whole_life_pressure": "Zero clocks left ticking today; just Bay Street's noon toast and tonight's hearth fire back at Forsyth Square.",
                    "sensory_perceptions": {
                        "sight": "Faint Viennese frost still in her dark wool coat and clear unmasked light in her eyes.",
                        "hearing": "The steady, unhurried rhythm of her pulse right beneath his thumb.",
                        "touch_and_kinesthetics": "Warm skin of her scarred palm fitting effortlessly against his calloused fingers.",
                        "smell": "Cold travel wool, beeswax, and faint jasmine oil.",
                        "taste": "Clean morning relief.",
                    },
                    "triggered_memories": ["Standing on Forsyth balcony one month ago in Beat 1 swearing he did not trust a word out of her mouth."],
                    "emotions": {
                        "surface_emotion": "warm_restrained_steadiness",
                        "hidden_underlying_emotion": "profound_unguarded_gratitude_having_her_home_unbroken",
                    },
                    "needs": ["Walk beside Katarina to Whitaker Archive and bring her straight back across Forsyth Square's bolted brass sill at dusk"],
                    "intentions": "Keep her hand in his for three more quiet breaths, then walk her out into bright Savannah sun.",
                    "internal_monologue": "Hofmann is gone, Vienna's safe is shut, and she came straight back through the front door under her own name. Tonight nobody knocks on Forsyth Square.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_margot_beauchamp",
                    "entity_type": "human",
                    "unconscious_effects": "Pure unbridled Lowcountry archival joy holding her freshly cleared Zurich endowment wire beside the torn-up building auction lien.",
                    "whole_life_pressure": "11:45 AM preparing cedar reading tables at Whitaker Maritime Archive for Marcel, Raymond, Arthur, Lukas Steiner, Helena, Gabriel, and Katarina.",
                    "sensory_perceptions": {
                        "sight": "Red 'LIEN VACATED & SATISFIED' court stamp glowing bold across the Chatham County deed.",
                        "hearing": "Marcel teasing Lukas Steiner from the front steps while setting down warm pralines and coffee.",
                        "touch_and_kinesthetics": "Crisp endowment wire confirmation cool between her fingers.",
                        "smell": "Cedar archive shelves, hot chicory coffee, and winter marsh breeze.",
                        "taste": "Sweet pecan praline.",
                    },
                    "triggered_memories": ["Refusing to blink when Zurich threatened her reading room just four days ago."],
                    "emotions": {
                        "surface_emotion": "fierce_sunlit_georgia_triumph",
                        "hidden_underlying_emotion": "deep_pride_watching_savannahs_own_citizens_hold_the_harbor_clean",
                    },
                    "needs": ["Welcome Helena back as Sovereign Custodian and celebrate Lukas Steiner's new appellate fellowship"],
                    "intentions": "Unlock Whitaker Archive's tall oak doors wide for their 12:15 PM gathering.",
                    "internal_monologue": "Endowment unfrozen, lien torn in two, Marcel's ships insured, and Lukas Steiner staying right here in Chatham County. Vienna picked the wrong harbor.",
                    "offscreen_activity": "At Whitaker Maritime Archive, uncompelled Dr. Margot Beauchamp sets out warm coffee and the vacated auction lien alongside Marcel, Raymond Cleary, Arthur Pendelton, and Lukas Steiner ahead of Katarina, Helena, and Gabriel's 12:15 PM arrival.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_123_script},
        "player_handoff": {
            "active_dilemma": "Both Season 2 Vienna triggers are permanently retired, Dietrich Hofmann is ordered off Georgia soil by sundown, and Gabriel's hand rests warm over yours in sunlit River Street Exchange.",
            "prompt": "Advancing two hours and forty-five minutes to Friday noon at 12:15 PM inside sunlit Whitaker Maritime Archive where Margot Beauchamp, Marcel (still wearing his honest canvas sling), Raymond Cleary, Arthur Pendelton, and uncompelled Lukas Steiner await your return, how do you celebrate Bay Street's unfreezing cleanly with Savannah's free mortal circle?",
        },
    }

    # =========================================================================
    # BEAT 124: Whitaker Maritime Archive - Bay Street Unfrozen
    # =========================================================================
    move_124 = (
        "Advancing two hours and forty-five minutes to Friday at 12:15 PM inside warm cedar-scented "
        "Whitaker Maritime Archive with Gabriel walking easily beside my shoulder, I step openly "
        "among Margot Beauchamp, Marcel, Raymond Cleary, Arthur Pendelton, and Lukas Steiner with "
        "zero aliases and zero compulsion anywhere in the room. Listening warmly as Margot holds up "
        "her vacated building lien and Marcel teases Helena about his German-silver dividers, I "
        "watch Helena place Frau Ingrid Steiner's hand-stitched gray Viennese notebook directly "
        "into uncompelled Lukas Steiner's hands."
    )

    beat_124_script = (
        "INT. WHITAKER MARITIME ARCHIVE - CEDAR READING ROOM - DAY (FRIDAY, 12:15 PM EST)\n\n"
        "Bright December sunlight pours across cedar tables laden with coffee mugs and red-stamped "
        "courthouse deeds. Uncompelled Dr. Margot Beauchamp holds her torn Zurich auction lien high "
        "beside Marcel, whose left arm still rests honestly inside his worn canvas sling while his "
        "right hand taps a gleaming brass Bay Street policy binder. "
        + sc(
            "M",
            "person_or_agent",
            "npc_margot_beauchamp",
            50,
            {
                "emotional": "fierce_vindicated_lowcountry_relief -> sunlit_unburdened_savannah_pride",
                "knowledge_gained": "zurich_endowment_unfrozen_building_lien_permanently_vacated_and_restitution_funded_archive",
            },
            "Dr. Margot Beauchamp's Zurich endowment cleared permanently and the Whitaker Archive building lien was formally vacated",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_marcel",
            50,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "stubborn_unyielding_lowcountry_grit -> wry_relieved_bay_street_warmth",
                "knowledge_gained": "european_marine_underwriting_restored_permanently_and_his_dividers_helped_win_vienna_vote",
            },
            "Uncompelled Marcel celebrated his restored European marine underwriting while honoring his healing shoulder sling",
        )
        + "\n\nMARGOT\n"
        "Endowment cleared to the penny at nine-fifteen, Zurich auction lien vacated permanently on "
        "Chatham County deed books, and Judge Moreau just deposited enough maritime restitution "
        "into our conservation trust to rebind every water-stained 1790 ledger on the shelf! "
        "Welcome home, Helena Bouchard, and welcome back to daylight, Katarina Petrova.\n\n"
        "MARCEL\n"
        "My European marine underwriters wired my Bay Street clearance at nine sharp with an "
        "apology letter so polite it practically smelled like lavender. Sling comes off next "
        "Tuesday, Helena, and tell me straight: did my German-silver pocket dividers really beat "
        "seven Austrian bankers on their own marble table?\n\n"
        "HELENA\n"
        "Down to thirty-four millimeters exact, Marcel. I brought them back polished without a "
        "scratch, right inside Frau Ingrid Steiner's calfskin archive case. Speaking of Vienna, "
        "Lukas, your mother told me to put this hand-stitched gray notebook straight into your "
        "hands and tell you to eat real soup instead of courthouse pretzels.\n\n"
        "Uncompelled Lukas Steiner takes the waxed-hemp-bound Viennese notebook with sudden, quiet "
        "wonder, running one thumb along his mother's unmistakable linen stitching while Raymond "
        "Cleary and Arthur Pendelton clap him warmly on the shoulder. "
        + sc(
            "M",
            "person_or_agent",
            "npc_lukas_steiner",
            75,
            {
                "location": "whitaker_maritime_archive",
                "role": "chatham_county_appellate_maritime_archive_fellow",
                "emotional": "clear_eyed_fearless_civic_defiance -> deeply_moved_anchored_belonging",
                "knowledge_gained": "his_mother_ingrid_sheltered_helena_safely_and_is_flying_to_visit_savannah_next_month",
            },
            "Uncompelled Lukas Steiner accepted his mother Ingrid's hand-stitched Viennese notebook and his permanent Savannah appellate fellowship",
        )
        + "\n\nLUKAS STEINER\n"
        "My mother's exact hemp cross-stitch. She really sheltered you both above Josefstädter "
        "Strasse and she is flying to Savannah next month? Losing my Vienna consular passport "
        "stung like frostbite Monday morning, Mr. Pendelton, yet standing here in bright Georgia "
        "sun holding her stitching, I would not trade a single ink line back.\n\n"
        "RAYMOND\n"
        "Welcome to Chatham County proper, Mr. Steiner. Zero European bosses looking down their "
        "noses, honest pay on the first of the month, and nobody sneaking carbons under brass "
        "doors ever again.\n\n"
        "GABRIEL\n"
        "Let us leave these good people to their pralines and ledgers, Katarina. Forsyth Square "
        "is six blocks up the brick walk, and you still owe me an evening with zero clocks on the "
        "wall."
    )

    beat_124 = {
        "turn_metadata": {
            "beat_id": 124,
            "scene_title": "Bay Street Unfrozen",
            "location_id": "whitaker_maritime_archive",
            "in_world_timestamp": "2026-12-04T17:15:00Z",
            "in_world_day_label": "Friday, Dec 04, 2026 - 12:15 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 45 minutes",
            "calendar_check": "Advances monotonically +2h 45m from Beat 123 (14:30 -> 17:15 UTC, Friday Dec 04, 2026 = 12:15 PM EST).",
            "why_cut_here": "Pays off Savannah's entire uncompelled mortal circle cleanly in bright noon light — Margot's archive unfrozen, Marcel's underwriting restored (sling honestly still worn), Raymond & Arthur proud and free, and Lukas Steiner deeply moved receiving his mother Ingrid's Viennese stitching — before cutting directly to Katarina and Gabriel's long-earned Forsyth Square homecoming night!",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah's free citizens want to celebrate winning their harbor back cleanly; Gabriel wants to bring Katarina home to Forsyth Square before dusk.",
                    "what_if_they_fail": "Skipping the mortal reckoning would leave Season 2's home-front sacrifices unacknowledged.",
                    "why_now": "Zurich's maritime unfreeze cleared at 9:15 AM and Ingrid's notebook just arrived from Vienna.",
                },
                "value_charge_flip": "savannah_home_front: frozen_under_vienna_siege -> vibrant_free_and_restored_in_daylight",
                "active_opposition_and_clock": "Zero active Season 2 triggers; quiet earned pause before tonight's Forsyth Square reunion and tomorrow morning's Season 3 dispatches.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Every ordinary Savannah and Vienna citizen who risked their livelihood came through free, uncompelled, and dignified with honest scars intact; SHOULD: Now Katarina and Gabriel finally cross Forsyth Square's bolted brass sill alone after six days across an ocean.",
            "pressure_and_dilemma": "No external siege presses this afternoon — only the deep, unshielded vulnerability of walking home into a life with zero escape bags and zero velvet armor left.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "npc_lukas_steiner": {
                    "knows": [
                        "His mother Ingrid is safe on Josefstädter Strasse and flying to Savannah next month",
                        "He holds a permanent Chatham County appellate maritime archive fellowship with Arthur Pendelton and Margot Beauchamp",
                    ],
                    "falsely_believes": ["The entire Vienna dispute was purely an aristocratic private-banking cartel war"],
                    "hides": ["Fierce quiet emotion gripping his mother's hand-stitched gray notebook"],
                    "must_not_know": ["Anything about vampires, silver blades, or supernatural compulsion"],
                },
                "npc_marcel": {
                    "knows": [
                        "His European marine underwriting cleared cleanly at 9:00 AM and his shoulder sling comes off next Tuesday",
                        "His German-silver pocket dividers helped Helena prove Savannah's 1790 plate match in Vienna",
                    ],
                    "falsely_believes": ["Katarina and Helena simply out-lawyered seven pompous Viennese estate bankers"],
                    "hides": ["Genuine protective warmth watching Helena walk tall as Bull Street's keeper"],
                    "must_not_know": ["That vampires or supernatural compulsion exist"],
                },
                "npc_margot_beauchamp": {
                    "knows": [
                        "Whitaker Maritime Archive's endowment is unfrozen, the building lien is vacated, and maritime restitution funded her 1790 conservation lab",
                        "Helena's Eighth-Peer charter secured Bay Street and Bull Street permanently",
                    ],
                    "falsely_believes": ["The winter archival season will now settle into calm restoration work"],
                    "hides": ["Quiet fierce admiration for Helena Bouchard's backbone"],
                    "must_not_know": ["Anything supernatural about Katarina, Gabriel, or Vienna's Seven Houses"],
                },
            },
            "cause_and_effect": "Helena delivers Ingrid's Viennese notebook to uncompelled Lukas Steiner while Margot and Marcel celebrate Savannah's unfrozen harbor -> Because every ordinary mortal friend stands safe, dignified, and free -> Gabriel and Katarina walk six sunlit blocks up to Forsyth Square for their first unguarded night home.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lukas_steiner",
                    "obvious_cliche_reaction": "Break down sobbing in melodramatic gratitude.",
                    "original_chosen_reaction": "Trace his mother's hemp cross-stitch quietly with one thumb, admit losing his passport stung like frostbite, and state with sober Austrian honesty that he would not trade a single ink line back.",
                    "new_light_reframe": "Honors his permanent cost while making his chosen Georgia belonging deeply authentic.",
                    "voice_fingerprint_check": "Sober, exact, quietly dignified Austrian legal scholar.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seeing Marcel laugh, Margot beam, Raymond stand free, and Lukas hold his mother's stitching without a single compelled mind in the room fills her with an unfamiliar, bone-deep stillness.",
                    "whole_life_pressure": "Her ribs ache faintly under fresh gauze; dusk is coming on Forsyth Square and Gabriel's steady palm rests lightly at the small of her back.",
                    "sensory_perceptions": {
                        "sight": "Bright Georgia sun slanting across cedar bookshelves and Marcel's canvas sling.",
                        "hearing": "Warm unforced laughter echoing through a free Savannah archive.",
                        "touch_and_kinesthetics": "Gabriel's steady warmth right beside her shoulder as they turn toward the door.",
                        "smell": "Cedar wood, chicory coffee, and toasted pecans.",
                        "taste": "Sweet praline and warm air.",
                    },
                    "triggered_memories": ["Standing in Marcel's cellar on Beat 3 stacking velvet compulsion rules out of reflex, compared to standing cleanly in sunlight today."],
                    "emotions": {
                        "surface_emotion": "soft_unmasked_serenity",
                        "hidden_underlying_emotion": "profound_quiet_hunger_to_close_forsyth_squares_door_with_gabriel_tonight",
                    },
                    "needs": ["Walk home to Forsyth Square with Gabriel and drop every last trace of Vienna winter in his arms"],
                    "intentions": "Await player move advancing to dusk inside Forsyth Square parlor for their earned homecoming reunion.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Katarina listen quietly to Lukas Steiner with zero armor and zero calculation makes his devotion feel steadier than Savannah bedrock.",
                    "whole_life_pressure": "Hearth kindling is already stacked in Forsyth parlor; no errands remain until tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Sun catching the faint dark gold in Katarina's hair as she turns toward him.",
                        "hearing": "Marcel and Raymond arguing fondly over which coffee thermos belongs on Bay Street.",
                        "touch_and_kinesthetics": "Warm wool of Katarina's sleeve brushing his forearm.",
                        "smell": "Cedar, coffee, and live-oak winter air.",
                        "taste": "Rich chicory.",
                    },
                    "triggered_memories": ["Listening to her voice over the transatlantic phone on snow-lit Viennese nights wishing his hands could reach her across four thousand miles."],
                    "emotions": {
                        "surface_emotion": "easy_lowcountry_warmth",
                        "hidden_underlying_emotion": "intense_unhurried_sensual_devotion_ready_for_tonight",
                    },
                    "needs": ["Bring Katarina home across Forsyth Square's bolted brass sill and hold her without hurry until morning"],
                    "intentions": "Open the cedar archive door for Katarina and walk her straight up Bull Street toward Forsyth Square.",
                    "internal_monologue": "Bay Street is free, Lukas has his mother's stitches, and nobody in this city owes Vienna a dime. Time to take Katarina home and bolt the door behind us.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet judicial satisfaction closing out the last entry of Season 2's Vienna Escrow Docket inside River Street Exchange.",
                    "whole_life_pressure": "Just received an unexpected priority courier notification stamped 'Orleans Parish Succession Court, Docket 1919-B' scheduled for Saturday morning delivery to Forsyth Square and Bull Street.",
                    "sensory_perceptions": {
                        "sight": "Louisiana parish wax routing slip printing calmly on her clerk's evening dispatch log.",
                        "hearing": "Distant harbor tugs moving freely across unfrozen Savannah water.",
                        "touch_and_kinesthetics": "Cold brass paperweight steady on her mahogany blotter.",
                        "smell": "River salt and oak polish.",
                        "taste": "Mint tea.",
                    },
                    "triggered_memories": ["Hearing Alois Gruber mention Orleans Parish Docket 1919-B over the Geneva floor line yesterday."],
                    "emotions": {
                        "surface_emotion": "composed_judicial_watchfulness",
                        "hidden_underlying_emotion": "protective_decency_letting_gabriel_and_katarina_have_one_full_uninterrupted_night_before_saturday_dawn",
                    },
                    "needs": ["Hold all new dispatches off Forsyth Square until Saturday morning at 7:20 AM"],
                    "intentions": "Sign the Saturday 7:00 AM courier release slot and lock her chambers for Friday night.",
                    "internal_monologue": "New Orleans moved fast. Still, those two earned one clean Friday night behind their bolted sill before Louisiana knocks tomorrow morning.",
                    "offscreen_activity": "At River Street Exchange, Beatrice Moreau logs a certified Orleans Parish Succession Docket 1919-B courier arriving from Louisiana and deliberately holds delivery until Saturday morning so Katarina and Gabriel get one uninterrupted homecoming night.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_124_script},
        "player_handoff": {
            "active_dilemma": "Bay Street is unfrozen and Savannah's free mortal circle stands restored; now dusk settles warm over Forsyth Square as Gabriel leads you back across the bolted brass sill for your first unguarded night together since Vienna.",
            "prompt": "Advancing into Friday evening at 6:30 PM EST inside hearthlit Forsyth parlor as rain taps gently against the shutters, your solid brass key still gleaming atop Gabriel's 1919 letter, how do you drop every last scrap of distance in unhurried consenting closeness with Gabriel before fading cleanly to black straight into Saturday morning at 7:20 AM when Louisiana's certified 1919 probate courier arrives?",
        },
    }

    return [
        (move_121, beat_121),
        (move_122, beat_122),
        (move_123, beat_123),
        (move_124, beat_124),
    ]



def _build_beats_125_to_128() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 125-128: Consensual adult homecoming intimacy #1 & Saturday dawn Louisiana
    dispatch cut, planting Season 3's two grounded hooks (New Orleans 1919 Bouchard Probate &
    First Biennial Atlantic Eighth-Seat Governance Audit) beside sovereign Helena, Consensual
    adult intimacy #2 in golden Forsyth afternoon light, and the unforgettable Season 2 Finale
    curtain on Forsyth Square balcony echoing Season 1 Beat 1 and Beat 64."""

    # =========================================================================
    # BEAT 125: Forsyth Square Parlor - The Unlocked Front Door
    #           (Consensual Adult Intimacy Beat #1: 50% Soft-Erotic / 50% Fade-to-Black)
    # =========================================================================
    move_125 = (
        "Advancing six hours and fifteen minutes into Friday dusk at 6:30 PM EST inside hearthlit "
        "Forsyth parlor as gentle Savannah rain taps the shutters and my solid brass key still "
        "glints atop Gabriel's 1919 letter where I left it before Vienna, I slide the mahogany door "
        "bolt shut behind us and step straight into Gabriel's unhurried embrace without a single "
        "velvet guard left. Letting his warm palms ease the dark travel wool off my shoulders while "
        "my mouth finds his jaw, throat, and warm parted lips in slow, unguarded power parity, I "
        "yield wholly to his slow caresses across collarbone, waist, and skin warmth beside low "
        "firelight before fading cleanly to black straight into Saturday morning at 7:20 AM when "
        "chicory coffee steams on the kitchen table beside a crimson-waxed Louisiana courier packet."
    )

    beat_125_script = (
        "INT. FORSYTH SQUARE PARLOR - EVENING (FRIDAY, 6:30 PM EST)\n\n"
        "Hearth firelight warms the bolted brass sill as Gabriel slips the dark coat off "
        "Katarina's shoulders, brushing gently above her bandaged ribs before drawing her flush "
        "against his chest. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "location": "forsyth_parlor",
                "emotional": "fierce_warm_homecoming_devotion -> deeply_anchored_unguarded_homecoming",
                "social_relational": "reunited_across_forsyth_bolted_sill_in_full_adult_power_parity",
            },
            "Gabriel and Katarina reunited in unhurried, deeply consenting adult intimacy beside Forsyth parlor's hearth after six days separated by Vienna's border bar",
        )
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "forsyth_parlor",
                "emotional": "deeply_anchored_savannah_homecoming -> unmasked_hearthlit_belonging",
            },
            "Katarina let every last trace of Vienna winter dissolve in unguarded consenting closeness with Gabriel",
        )
        + "\n\nGABRIEL\n"
        "Six nights listening to Vienna snow through cold wire, Katarina, counting every hour "
        "until your coat dropped right here onto our parlor floor. Let me be careful around those "
        "fresh stitches, love, and do not move an inch away from my mouth.\n"
        "Feel how steady your breath gets once you let my hands smooth slow beneath this silk "
        "collar. Let my lips linger warm along the curve of your neck, down the soft hollow above "
        "your collarbone, tasting Georgia rain and winter air on your skin while my palms guide "
        "your hips flush against mine in low firelight. No borders tonight, no false keys, no "
        "hurry before sunrise, just your mouth warm and open against mine until we forget every "
        "clock in Europe.\n\n"
        "Katarina lifts her scarred palm lightly along Gabriel's warm jaw, tilting her throat "
        "into his slow kisses in amber firelight.\n\n"
        "GABRIEL\n"
        "Stay right here against my skin, Katarina. Let my fingers trace slow along your waist "
        "and spine until every shred of Vienna frost melts out of us both.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. FORSYTH SQUARE PARLOR - MORNING (SATURDAY, 7:20 AM EST)\n\n"
        "Pale Saturday sun stripes oak boards. In an unbuttoned linen shirt over his silver rib "
        "scar, Gabriel sets two chicory mugs beside 1919 and slides a red-waxed Louisiana packet "
        "across the wood. "
        + sc(
            "W",
            "object",
            "obj_nola_1919_probate_packet",
            75,
            {
                "spatial_location": "forsyth_parlor_table_beside_1919_letter",
                "physical_condition": "certified_orleans_parish_succession_docket_1919_b_courier_packet",
                "ownership_possession": "delivered_to_katarina_and_helena_at_saturday_dawn",
            },
            "Certified Orleans Parish Succession Docket 1919-B arrived at Forsyth Square Saturday morning after Vienna discharged Katarina's October 1919 credit slip",
        )
        + "\n\nGABRIEL\n"
        "Morning, love. Drink your coffee hot before you slit that red Louisiana wax. Beatrice "
        "held this courier back last night so we got one honest evening to ourselves, and Helena "
        "just texted from Bull Street saying a twin envelope plus a sealed Vienna-Geneva notice "
        "landed on her doorstep at seven sharp.\n"
        "Look at the docket stamp beside my 1919 letter: Orleans Parish Succession 1919-B, twenty-"
        "one-day summons. Take a breath, Katarina, and tell me plain when you are ready: we walk "
        "over to Helena's studio at nine-forty together, or do you want five quiet minutes here "
        "first before we open New Orleans? Either way, nobody in this house reaches for an exit "
        "door today."
    )

    beat_125 = {
        "turn_metadata": {
            "beat_id": 125,
            "scene_title": "The Unlocked Front Door",
            "location_id": "forsyth_parlor",
            "in_world_timestamp": "2026-12-05T12:20:00Z",
            "in_world_day_label": "Saturday, Dec 05, 2026 - 7:20 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "19 hours 5 minutes",
            "calendar_check": "Advances monotonically from Friday 17:15 UTC (12:15 PM EST) through Friday 6:30 PM EST homecoming intimacy and crisp HBO fade-to-black into Saturday Dec 05, 2026 at 12:20 UTC (7:20 AM EST).",
            "why_cut_here": "Delivers Season 2 Finale's first earned consensual adult intimacy beat (50% non-graphic soft-erotic homecoming sensuality / 50% crisp HBO fade-to-black) cutting directly into Saturday dawn chicory coffee and the arrival of Orleans Parish Succession Docket 1919-B right beside Gabriel's Beat 7 1919 letter!",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gabriel and Katarina want unguarded physical reunion after six days across an ocean; Saturday morning brings Louisiana's 1919-B probate straight onto their kitchen table.",
                    "what_if_they_fail": "Retreating into old velvet secrecy over October 1919 would crack the earned trust forged across Seasons 1 and 2.",
                    "why_now": "Discharging Katarina's 1919 voucher in Vienna immediately unsealed Orleans Parish Docket 1919-B within thirty-six hours.",
                },
                "value_charge_flip": "domestic_peace: unguarded_homecoming -> gently_interrupted_by_season_3_horizon",
                "active_opposition_and_clock": "Orleans Parish Succession Docket 1919-B just landed at Forsyth Square and Bull Street alongside Geneva's Atlantic notice.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Katarina and Gabriel finally hold unmasked domestic peace behind Forsyth Square's bolted brass sill, right as discharging 1919 pulls New Orleans onto their morning table; SHOULD: Face Helena and Louisiana honestly together at 9:40 AM with zero hidden alibis.",
            "pressure_and_dilemma": "Opening Orleans Parish Docket 1919-B beside Helena means laying bare the one October 1919 chapter Katarina never fully told either Gabriel or Helena.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Orleans Parish Succession Docket 1919-B just arrived at Forsyth Square and Bull Street with a 21-day summons",
                        "Beatrice held the courier overnight so they got one clean evening home",
                    ],
                    "falsely_believes": ["Katarina's October 1919 New Orleans credit slip was purely a routine escape loan she took after writing him off"],
                    "hides": ["Quiet protective steadiness promising silently he will not flinch regardless of what sits inside that Louisiana envelope"],
                    "must_not_know": ["What specific New Orleans Quarter Syndicate stake or Bouchard secret drove Katarina's October 1919 voucher"],
                },
                "npc_helena": {
                    "knows": [
                        "Both an Orleans Parish 1919-B courier packet and a sealed Vienna-Geneva Biennial Audit notice arrived on Bull Street at 7:00 AM",
                        "She invited Katarina and Gabriel over at 9:40 AM to open both seals together in daylight",
                    ],
                    "falsely_believes": ["The Louisiana docket is mostly Clarisse Bouchard estate paperwork with minor 1919 overlap"],
                    "hides": ["Crisp sovereign resolve to treat Katarina as a trusted equal while asking plainly about October 1919"],
                    "must_not_know": ["Why Katarina actually signed Haus Bruckner's credit slip in New Orleans in October 1919"],
                },
            },
            "cause_and_effect": "Katarina and Gabriel share a deeply earned unguarded homecoming night behind Forsyth Square's bolted brass sill -> Because Beatrice releases Saturday's certified Louisiana courier at 7:20 AM -> They carry the unopened Orleans Parish 1919-B packet straight to Helena's sunlit Bull Street studio at 9:40 AM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Demand suspiciously why Louisiana is sending probate mail right after an intimate night.",
                    "original_chosen_reaction": "Pour hot chicory coffee first, set the red-waxed packet gently beside his own 1919 letter, and offer Katarina five unhurried minutes of quiet choice before walking to Bull Street together.",
                    "new_light_reframe": "Demonstrates how deeply Gabriel's Beat 62 kitchen-table trust has matured — zero jealousy, pure adult partnership.",
                    "voice_fingerprint_check": "Unhurried, tender, deeply grounded Lowcountry warmth.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Waking warm beside Gabriel's steady shoulder in bright Savannah sun leaves her completely unafraid of the red Orleans Parish wax crest on the table.",
                    "whole_life_pressure": "9:40 AM meeting at Helena's Bull Street studio to open both the New Orleans probate and Geneva's Atlantic notice together.",
                    "sensory_perceptions": {
                        "sight": "Crimson Orleans Parish wax gleaming quietly beside Gabriel's Beat 7 1919 letter and her bright brass front-door key.",
                        "hearing": "Morning mockingbirds singing through Forsyth live oaks above clinking ceramic coffee mugs.",
                        "touch_and_kinesthetics": "Warm linen shirt light over her bandaged left ribs and lingering warmth of Gabriel's hands.",
                        "smell": "Fresh chicory coffee, hearth wood ash, and warm morning rain.",
                        "taste": "Rich dark coffee.",
                    },
                    "triggered_memories": ["Signing that October 1919 credit slip in a rain-drenched French Quarter courtyard thinking nobody would ever read that date beside her true name."],
                    "emotions": {
                        "surface_emotion": "warm_unruffled_clarity",
                        "hidden_underlying_emotion": "steady_honest_readiness_to_face_new_orleans_beside_gabriel_and_helena",
                    },
                    "needs": ["Walk over to Bull Street at 9:40 AM, inspect both Season 3 dispatches openly with Helena, and hold nothing back"],
                    "intentions": "Await player move crossing sunlit Forsyth Park to Helena's Bull Street restoration studio.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Full, unshielded peace from last night anchors his calm completely as morning sun strikes his permanent Beat 59 rib scar.",
                    "whole_life_pressure": "Needs to walk with Katarina to Bull Street by 9:40 AM and pick up good rye before tonight's Forsyth Square porch gathering.",
                    "sensory_perceptions": {
                        "sight": "Morning sun touching Katarina's warm collarbone above her loosened linen collar.",
                        "hearing": "Kettle settling quiet on the stove.",
                        "touch_and_kinesthetics": "Warm mug resting steady against his scarred knuckles.",
                        "smell": "Chicory roast, cedar fire ash, and faint jasmine.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Sitting across this same table in Beat 90 promising they never run from hard mornings again."],
                    "emotions": {
                        "surface_emotion": "quiet_tender_steadiness",
                        "hidden_underlying_emotion": "unshakeable_certainty_that_whatever_new_orleans_holds_they_meet_it_together",
                    },
                    "needs": ["Support Katarina cleanly at Bull Street without crowding her agency"],
                    "intentions": "Finish his coffee unhurriedly and walk beside Katarina down sunlit Bull Street.",
                    "internal_monologue": "Whatever waits in New Orleans 1919, she is not facing it behind a fake name or an ocean border. She has Helena, she has this house, and she has me.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Brewing fresh vervain tea beside her raking conservation lamp while examining the unopened Orleans Parish 1919-B packet and Grafin Mathilde von Sternberg's sealed Vienna-Geneva notice.",
                    "whole_life_pressure": "9:30 AM at Bull Street studio; already hung Clarisse Bouchard's calfskin-bound Eighth-Peer Charter cleanly inside her restoration vault.",
                    "sensory_perceptions": {
                        "sight": "Two heavy wax-sealed envelopes resting side by side beneath her brass raking lamp: red Orleans Parish probate wax and silver-fox Vienna-Geneva parity wax.",
                        "hearing": "Bull Street trolley clanging softly past her studio glass.",
                        "touch_and_kinesthetics": "Beat 1 sapphire brooch pinned crisp on her collar.",
                        "smell": "Vervain steam, varnish, and warm cedar.",
                        "taste": "Bright herbal tea.",
                    },
                    "triggered_memories": ["Ludvik Kral's ugly dying shout on Vienna marble asking why Katarina begged Haus Bruckner for credit in October 1919."],
                    "emotions": {
                        "surface_emotion": "calm_sovereign_curiosity",
                        "hidden_underlying_emotion": "steady_sisterly_trust_waiting_to_hear_katarinas_own_truth_plainly",
                    },
                    "needs": ["Open both Season 3 dispatches together in bright daylight at 9:40 AM"],
                    "intentions": "Keep the vervain kettle warm and leave both seals completely unbroken until Katarina and Gabriel walk through her door.",
                    "internal_monologue": "Two wax seals on my workbench before nine-forty: New Orleans probate on the left, Vienna's first Atlantic audit notice on the right. Welcome to holding the Eighth Chair.",
                    "offscreen_activity": "Inside her sunlit Bull Street studio, Sovereign Eighth Peer Helena leaves both the Orleans Parish 1919-B probate packet and Vienna-Geneva's Atlantic governance notice sealed beneath her raking lamp so she, Katarina, and Gabriel can break both open together at 9:40 AM.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_125_script},
        "player_handoff": {
            "active_dilemma": "After an unhurried, deeply earned homecoming night behind Forsyth Square's bolted sill, Saturday dawn delivered Orleans Parish Succession Docket 1919-B right beside Gabriel's 1919 letter while Helena awaits you at Bull Street with Vienna-Geneva's first Atlantic governance notice.",
            "prompt": "Advancing two hours and twenty minutes to Saturday morning at 9:40 AM inside Helena's sunlit Bull Street studio as both sealed dispatches sit beneath her raking lamp, how do you break open Season 3's two grounded horizons alongside Helena and Gabriel under your true unmasked name?",
        },
    }

    # =========================================================================
    # BEAT 126: Bull Street Studio - The New Orleans Ledger and the Eighth Seat
    #           (Plants Season 3 Hooks/Triggers #1 and #2 cleanly!)
    # =========================================================================
    move_126 = (
        "Advancing two hours and twenty minutes to Saturday morning at 9:40 AM inside Helena's "
        "sunlit Bull Street restoration studio with Gabriel beside me and fresh vervain steaming "
        "near Clarisse Bouchard's calfskin charter, I slit the red Orleans Parish wax cleanly in "
        "front of them both rather than hiding a single line. Meeting Helena's candid gaze straight "
        "when she asks what truly happened in October 1919 New Orleans, I acknowledge openly that "
        "the Quarter Syndicate's 21-day probate summons and Grafin Mathilde von Sternberg's 14-day "
        "Atlantic governance notice belong to all three of us now, and I swear plainly that neither "
        "alias nor flight will ever touch our answer."
    )

    beat_126_script = (
        "INT. HELENA'S BULL STREET ART RESTORATION STUDIO - MORNING (SATURDAY, 9:40 AM EST)\n\n"
        "Bright Georgia sun floods workbenches smelling of pine varnish and lemon vervain. Helena "
        "places her Beat 1 sapphire brooch beside Clarisse Bouchard's calfskin Eighth-Peer Charter "
        "and spreads the freshly slit Orleans Parish Succession Docket 1919-B straight beneath her "
        "raking conservation lamp alongside Mathilde von Sternberg's silver-fox Atlantic notice. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s3_nola_1919_bouchard_probate_dock",
            75,
            {
                "name": "Orleans Parish Succession Docket 1919-B (Bouchard French Quarter Trust)",
                "activation_status": "active",
                "cooldown_or_timer_hours": 504.0,
                "condition": "Extinguishing Katarina's October 1919 Haus Bruckner credit voucher in Vienna automatically unsealed Clarisse Bouchard's 1919 New Orleans French Quarter collateral trust; an unnamed New Orleans Quarter Syndicate executor demands sworn physical inspection in Louisiana within 21 days (by Dec 26, 2026) or petitions to partition Bouchard's Gulf maritime holdings.",
                "exceptions": [
                    "Joint physical appearance by Sovereign Eighth Peer Helena Bouchard and Katarina Petrova before Orleans Parish Probate Court freezes any unilateral Syndicate asset partition",
                    "Compelling any mortal Orleans Parish clerk voids Magnolia Vault's dual Savannah-Geneva Sanctuary shield across Louisiana",
                ],
                "hard_invariants": [
                    "Zero innocent Savannah or New Orleans mortals may be compelled",
                    "Katarina Petrova appears openly under her true legal name with zero false aliases",
                ],
                "intensity_driver": "21_day_new_orleans_probate_countdown_exposing_october_1919_truth",
            },
            "Discharging Katarina's 1919 voucher in Vienna formally triggered Orleans Parish Succession Docket 1919-B with a 21-day Louisiana summons",
            trigger_id="trg_s3_nola_1919_bouchard_probate_dock",
            targets=["pc_katarina", "npc_helena", "npc_gabriel"],
        )
        + sc(
            "N",
            "rule_or_effect",
            "trg_s3_atlantic_eighth_seat_governance_audit",
            75,
            {
                "name": "First Biennial Reciprocal Atlantic Charter Audit & Tariff Arbitration",
                "activation_status": "active",
                "cooldown_or_timer_hours": 336.0,
                "condition": "Grafin Mathilde von Sternberg and Geneva's High Seat issued the formal 14-day preliminary commissioner selection notice (inside the 90-day Biennial Reciprocal Audit window), naming Savannah's newly seated Eighth Peer arbiter over escalating Charleston, New Orleans, and Vienna spring maritime tariff and sanctuary disputes.",
                "exceptions": [
                    "Savannah retains symmetrical inspection power over Vienna's Seven-House 1790 Atlantic cargo ledgers on the exact same docket",
                    "Celeste de Montclair holds formal parliamentary floor voice in Geneva despite her two-year unilateral enforcement censure",
                ],
                "hard_invariants": [
                    "Helena's ratified 1790 Sanctuary Patent over Bull Street and Bay Street remains permanently inviolate",
                    "Gabriel's Season 1 Beat 23 Austrian customs bar remains logged until the First Biennial Audit clears",
                ],
                "intensity_driver": "14_day_atlantic_commissioner_selection_and_open_daylight_governance_friction",
            },
            "Grafin Mathilde von Sternberg and Geneva formally initiated the First Biennial Reciprocal Atlantic Charter Audit naming Savannah's Eighth Seat arbiter",
            trigger_id="trg_s3_atlantic_eighth_seat_governance_audit",
            targets=["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
        )
        + "\n\nHELENA\n"
        "Two heavy seals on one sunny workbench, Katarina. First, Mathilde von Sternberg moved "
        "fast: fourteen days to confirm our joint commissioner for the First Biennial Reciprocal "
        "Atlantic Audit, and Charleston's cotton brokers are already petitioning Savannah's Eighth "
        "Chair over spring tariffs. That is real daylight governance, not sneaking down dark "
        "alleys anymore.\n"
        "Now look at the red wax beside it: Orleans Parish Succession Docket 1919-B. Twenty-one "
        "days until December twenty-sixth before an unnamed French Quarter Syndicate executor "
        "petitions to carve up Clarisse Bouchard's old Gulf trust unless we show up in New Orleans "
        "in person. Look straight at me, partner, zero velvet: why did October 1919 bind your "
        "signature to my ancestor's French Quarter trust in the first place?\n\n"
        "Gabriel sets his warm hand lightly on the edge of Helena's oak bench, watching Katarina "
        "with steady, completely unguarded quiet trust while Helena pours three fresh cups.\n\n"
        "GABRIEL\n"
        "Take your time, Katarina. Neither of us is looking for an alibi, and nobody in this room "
        "walks out over a century-old ledger. Whatever promise made you borrow Haus Bruckner's "
        "coin in New Orleans in October 1919, you do not have to carry Louisiana alone. And check "
        "the bottom line of Mathilde von Sternberg's Atlantic notice too: my Austrian customs bar "
        "clears the day that first biennial docket closes, so both roads run straight through "
        "open daylight.\n\n"
        "HELENA\n"
        "Exactly that. Compelling a single Louisiana probate clerk would void Magnolia Vault's "
        "Geneva shield across the Gulf, which suits us just fine because we are done bending "
        "ordinary minds anyway. Tonight belongs to Savannah, Marcel, Margot, Raymond, Lukas, and "
        "one quiet evening on your Forsyth porch without a single lawsuit on the rail. Tomorrow "
        "morning we spread the New Orleans maps across this table, hear the whole unvarnished "
        "truth of 1919, and ride down to Louisiana together under our own names."
    )

    beat_126 = {
        "turn_metadata": {
            "beat_id": 126,
            "scene_title": "The New Orleans Ledger and the Eighth Seat",
            "location_id": "savannah_art_restoration_studio",
            "in_world_timestamp": "2026-12-05T14:40:00Z",
            "in_world_day_label": "Saturday, Dec 05, 2026 - 9:40 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 20 minutes",
            "calendar_check": "Advances monotonically +2h 20m from Beat 125 (12:20 -> 14:40 UTC, Saturday Dec 05, 2026 = 9:40 AM EST).",
            "why_cut_here": "Plants Season 3's two crisp, organically earned triggers (trg_s3_nola_1919_bouchard_probate_dock & trg_s3_atlantic_eighth_seat_governance_audit) cleanly via inline state_change, honors sovereign adult equality between Helena, Katarina, and Gabriel without rushing Season 3's New Orleans mystery, and reserves tonight cleanly for Savannah's finale celebration!",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena wants candid sovereign parity over New Orleans 1919; New Orleans's Quarter Syndicate and Vienna's Atlantic audit demand Savannah's presence within 14 and 21 days.",
                    "what_if_they_fail": "Ignoring Louisiana splits Clarisse Bouchard's Gulf estate; mishandling Vienna's biennial audit undermines the newly won Eighth Chair.",
                    "why_now": "Both certified notices arrived Saturday dawn as direct causal consequences of winning Vienna cleanly.",
                },
                "value_charge_flip": "season_3_horizon: distant_rumor -> concrete_two_front_atlantic_and_new_orleans_mandate",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (21d / 504h -> Dec 26) & trg_s3_atlantic_eighth_seat_governance_audit (14d / 336h preliminary commissioner clock).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Winning Vienna openly under Katarina's true name unlocked real daylight responsibilities (Atlantic Eighth-Seat governance + New Orleans 1919 probate); SHOULD: Honor tonight's earned Savannah peace cleanly before launching into Season 3's Louisiana and Atlantic chessboard together.",
            "pressure_and_dilemma": "New Orleans 1919 will force Katarina to unseal the last buried motive of her century-old history in front of both Gabriel and Helena — proving whether unmasked belonging survives full daylight.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "Orleans Parish Succession Docket 1919-B expires in 21 days (Dec 26, 2026) unless she and Katarina appear in New Orleans",
                        "Mathilde von Sternberg's First Biennial Atlantic Audit demands preliminary commissioner selection within 14 days",
                    ],
                    "falsely_believes": ["The Quarter Syndicate executor is purely a mortal Louisiana estate consortium rather than an Old-World Gulf faction"],
                    "hides": ["Warm quiet pride realizing Katarina did not flinch or spin an excuse when asked plainly about October 1919"],
                    "must_not_know": ["Who heads the New Orleans Quarter Syndicate waiting in Louisiana"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Both New Orleans 1919-B and Vienna's 14-day Atlantic governance notice are live on Helena's workbench",
                        "His Season 1 Beat 23 Austrian customs bar stays formally logged until the First Biennial Audit clears",
                    ],
                    "falsely_believes": ["They will have until Monday morning before New Orleans sends another dispatch"],
                    "hides": ["Quiet protective steadiness promising to ride to New Orleans beside Katarina and Helena whenever they are ready"],
                    "must_not_know": ["Which French Quarter figure holds the counterpart seal to Clarisse Bouchard's 1919 trust"],
                },
            },
            "cause_and_effect": "Katarina, Helena, and Gabriel open both certified Saturday dispatches together in bright Bull Street sunlight -> Because both Season 3 clocks give them breathing room past tonight -> They seal an unmasked three-way pact for tomorrow morning and claim Saturday afternoon and twilight cleanly for Forsyth Square.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Angrily accuse Katarina of hiding New Orleans secrets and storm out.",
                    "original_chosen_reaction": "Ask plainly as an equal partner with zero venom, then intentionally put tonight's Forsyth Square celebration ahead of tomorrow's maps so earned joy is not stolen by the next crisis.",
                    "new_light_reframe": "Demonstrates true Season 2 maturity and preserves the emotional spaciousness of the finale's closing beats.",
                    "voice_fingerprint_check": "Steady, perceptive, grounded Savannah sovereign peer.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Helena call her 'partner, zero velvet' and Gabriel promise nobody walks out over 1919 completes a quiet shift four centuries in the making.",
                    "whole_life_pressure": "Three hours of unhurried golden Saturday afternoon await back at Forsyth gallery before Helena and Savannah's circle arrive for twilight.",
                    "sensory_perceptions": {
                        "sight": "Bright Georgia light illuminating Clarisse Bouchard's calfskin charter beside the two newly opened Season 3 seals.",
                        "hearing": "Vervain pouring clean into three mismatched stoneware cups.",
                        "touch_and_kinesthetics": "Warm cedar bench edge steady beneath her scarred left palm.",
                        "smell": "Varnish, lemon vervain, and old rag paper.",
                        "taste": "Crisp morning air.",
                    },
                    "triggered_memories": ["Standing behind Marcel's velvet curtain in Beat 4 hiding her own face from Helena."],
                    "emotions": {
                        "surface_emotion": "calm_open_equality",
                        "hidden_underlying_emotion": "deep_unburdened_belonging_among_equals_who_choose_her_unmasked",
                    },
                    "needs": ["Spend a quiet clockless Saturday afternoon with Gabriel before hosting their free circle on Forsyth porch at twilight"],
                    "intentions": "Await player move returning to sunlit Forsyth gallery for a quiet afternoon without clocks.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Looking across her workbench at Katarina and Gabriel feels like staring at a conserved canvas where every cracked varnish layer finally came clean.",
                    "whole_life_pressure": "Picking up fresh pralines and apple cider with Marcel and Margot before walking over to Forsyth Square at 5:20 PM.",
                    "sensory_perceptions": {
                        "sight": "Orleans Parish 1919-B docket neatly weighted beneath her brass restoration loupe.",
                        "hearing": "Gabriel laughing softly as he helps gather the cups.",
                        "touch_and_kinesthetics": "Warm porcelain mug resting steady in both palms.",
                        "smell": "Vervain tea and warm sunlight.",
                        "taste": "Herbal lemon.",
                    },
                    "triggered_memories": ["Walking across Forsyth's freshly bolted brass sill in Beat 64 holding her seven-star watermark folio."],
                    "emotions": {
                        "surface_emotion": "grounded_luminous_poise",
                        "hidden_underlying_emotion": "fierce_warm_affection_for_the_chosen_family_she_built_in_full_daylight",
                    },
                    "needs": ["Give Katarina and Gabriel their quiet afternoon and arrive at Forsyth Square at 5:20 PM with the whole free circle"],
                    "intentions": "Lock both Season 3 files cleanly inside her studio vault until Sunday morning and meet Marcel and Margot on Bay Street.",
                    "internal_monologue": "New Orleans and Vienna's biennial audit can wait until Sunday coffee. Tonight we stand on Forsyth Square in bright lantern light and toast every free soul in Savannah.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Humming a Bill Evans melody while wiping down two vintage Waterford rye glasses with his right hand above his canvas sling.",
                    "whole_life_pressure": "Setting aside his favorite Coltrane and Bill Evans LPs to carry up to Forsyth Square by 5:20 PM beside Margot, Raymond, and Lukas Steiner.",
                    "sensory_perceptions": {
                        "sight": "Unfrozen Bay Street cargo slips humming busily beyond his sunny shop stairs.",
                        "hearing": "Lukas Steiner whistling softly down the alley carrying two sacks of fresh Georgia pecans.",
                        "touch_and_kinesthetics": "Cool cut crystal glass gleaming clean in his right palm.",
                        "smell": "Mahogany polish, vinyl sleeves, and salt river breeze.",
                        "taste": "Sweet iced tea.",
                    },
                    "triggered_memories": ["Bolting down Forsyth Square's loose brass threshold plate with Raymond Cleary in Beat 64."],
                    "emotions": {
                        "surface_emotion": "easy_lowcountry_good_cheer",
                        "hidden_underlying_emotion": "quiet_gratitude_seeing_his_shop_and_neighbors_safe_for_winter",
                    },
                    "needs": ["Bring Bill Evans vinyl and warm cider up to Forsyth Square before six o'clock bells"],
                    "intentions": "Meet Helena, Margot, Raymond, and Lukas on Bull Street at 5:00 PM sharp.",
                    "internal_monologue": "European insurance cleared, shoulder healing straight, and Bill Evans going on the Forsyth turntable before six o'clock. Best Saturday Savannah has seen all year.",
                    "offscreen_activity": "At his Bay Street cellar, uncompelled Marcel packs vintage Bill Evans vinyl and clean crystal glasses beside Lukas Steiner, Raymond Cleary, and Margot Beauchamp to walk up to Forsyth Square for twilight.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_126_script},
        "player_handoff": {
            "active_dilemma": "Season 3's two grounded clocks (21-day New Orleans 1919-B probate and 14-day Atlantic Eighth-Seat governance notice) are locked cleanly inside Helena's studio vault until Sunday morning, leaving golden Saturday afternoon completely yours before twilight.",
            "prompt": "Advancing into golden Saturday afternoon at 3:15 PM EST inside sunlit Forsyth gallery with Bill Evans turning low on the turntable and zero escape bags in the closet, how do you share one slow, sunlit, clockless interlude with Gabriel before fading cleanly to black straight into 5:20 PM twilight as Helena and Savannah's free circle step onto the brick walk?",
        },
    }

    # =========================================================================
    # BEAT 127: Forsyth Square Gallery - Afternoon Light Without Clocks
    #           (Consensual Adult Intimacy Beat #2: 50% Soft-Erotic / 50% Fade-to-Black)
    # =========================================================================
    move_127 = (
        "Advancing into golden Saturday afternoon at 3:15 PM EST inside sunlit Forsyth gallery while "
        "Bill Evans plays low from the parlor turntable and winter sun lays long honey stripes across "
        "the floorboards, I leave every Vienna dossier and New Orleans envelope downstairs and pull "
        "Gabriel gently onto the warm linen settee beside the open shutters. Tracing my Beat 59 "
        "scarred palm softly over the permanent silver rib scar beneath his open collar as his "
        "mouth moves unhurried across my lips, jaw, and warm neck in sunlit domestic parity, I let "
        "unhurried caresses, warm skin, and soft laughter carry the afternoon away before fading "
        "cleanly to black straight into 5:20 PM amber twilight as Helena, Marcel, Margot, Raymond, "
        "and Lukas Steiner knock cheerfully at our unlocked front door."
    )

    beat_127_script = (
        "INT. FORSYTH SQUARE GALLERY - LATE AFTERNOON (SATURDAY, 3:15 PM EST)\n\n"
        "Gold December sun stripes warm linen while Bill Evans drifts upstairs. Gabriel rests "
        "Katarina's scarred palm over his silver rib scar, smoothing both warm palms down her "
        "silk shoulders and waist. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "location": "forsyth_gallery",
                "emotional": "deeply_anchored_unguarded_homecoming -> sunlit_unhurried_domestic_belonging",
            },
            "Gabriel and Katarina shared a slow, sunlit consenting afternoon interlude in Forsyth gallery with zero escape bags and zero clocks",
        )
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "forsyth_gallery",
                "emotional": "unmasked_hearthlit_belonging -> serene_radiant_unhurried_parity",
            },
            "Katarina embraced slow sunlit domestic parity beside Gabriel without flight or armor",
        )
        + "\n\nGABRIEL\n"
        "Three-fifteen on a bright Savannah Saturday, nobody chasing us off a dock, and zero "
        "forged passports packed in your closet. Come closer right here into the sunlight, "
        "Katarina, and let me kiss the exact spot below your ear where Vienna wind used to bite.\n"
        "There is a warm, easy hush when your fingers trace straight over my silver scar without "
        "flinching, love. Stay unhurried right against my mouth; let my lips travel slow down "
        "your throat and warm collarbone while my palms rest steady along your hips and back, "
        "breathing quiet together in gold afternoon light until five o'clock finds us both.\n\n"
        "Katarina laughs softly against his warm throat, tilting her chin cleanly to meet his "
        "slow kiss in warm sunlit hush.\n\n"
        "GABRIEL\n"
        "No velvet masks left anywhere in this room, Katarina Petrova. Just warm skin, good "
        "music, and an open afternoon all our own.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. FORSYTH SQUARE PARLOR - TWILIGHT (SATURDAY, 5:20 PM EST)\n\n"
        "Amber lantern light warms the unlocked door as Gabriel swings it wide over the bolted "
        "brass sill, welcoming Helena, Marcel, Margot, Raymond, and Lukas Steiner inside. "
        + sc(
            "W",
            "location",
            "forsyth_parlor",
            50,
            {
                "atmosphere": "warm_lantern_lit_savannah_home_filled_with_free_uncompelled_chosen_circle",
                "access_security": "bolted_brass_threshold_plate_solid_front_door_open_to_chosen_circle",
            },
            "Savannah's entire free, uncompelled circle gathered inside lantern-lit Forsyth parlor ahead of six o'clock twilight",
        )
        + "\n\nHELENA\n"
        "Five-twenty sharp, hot spiced cider in Margot's thermos, fresh Bill Evans vinyl under "
        "Marcel's good arm, and Lukas carrying enough Georgia pecans to feed half of Bull Street. "
        "Mind if we steal your parlor for an hour before six o'clock rings, you two? Margot "
        "swore she would not miss a Saturday porch toast for all the ledgers in Zurich.\n\n"
        "MARCEL\n"
        "Do not mind us, Katarina. Raymond and I already checked those two brass threshold screws "
        "on the way up the steps: tighter than a Savannah bank vault. Pour the cider, Margot, "
        "and let these three step out onto the balcony before the church bells start.\n\n"
        "LUKAS STEINER\n"
        "Thank you both for opening your home to a newcomer, Miss Katarina. My mother would "
        "approve of this parlor immediately."
    )

    beat_127 = {
        "turn_metadata": {
            "beat_id": 127,
            "scene_title": "Afternoon Light Without Clocks",
            "location_id": "forsyth_gallery",
            "in_world_timestamp": "2026-12-05T22:20:00Z",
            "in_world_day_label": "Saturday, Dec 05, 2026 - 5:20 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 40 minutes",
            "calendar_check": "Advances monotonically from Saturday 14:40 UTC (9:40 AM EST) through 3:15 PM sunlit gallery intimacy and crisp HBO fade-to-black into Saturday Dec 05, 2026 at 22:20 UTC (5:20 PM EST).",
            "why_cut_here": "Delivers Season 2 Finale's second earned consensual adult intimacy beat (50% slow sunlit non-graphic soft-erotic parity / 50% crisp HBO fade-to-black) contrasting Beat 125's urgent homecoming hunger with serene afternoon belonging, then cuts straight into 5:20 PM amber twilight as the whole free Savannah circle arrives to set up Beat 128's unforgettable Season 2 final curtain!",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel want one unhurried sunlit afternoon with zero masks; Savannah's free circle wants to share six o'clock twilight inside Forsyth Square.",
                    "what_if_they_fail": "Letting Season 3's looming deadlines swallow earned human peace would undercut Season 2's entire thematic reckoning.",
                    "why_now": "Thirty minutes remain until Savannah's six o'clock church bells close Season 2.",
                },
                "value_charge_flip": "intimacy_register: survival_tension -> serene_clockless_sunlit_belonging",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (21d -> Dec 26) & trg_s3_atlantic_eighth_seat_governance_audit (14d preliminary commissioner clock) resting calmly offstage until Sunday morning.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Season 3's New Orleans probate and Atlantic governance clocks wait patiently downstairs for Sunday morning; SHOULD: Step onto Forsyth Square's candlelit iron balcony beside Gabriel and Helena one month after Beat 1 to seal Season 2's final image.",
            "pressure_and_dilemma": "No battle remains tonight — only honoring the sheer distance crossed since Beat 1's stolen brooch and guarded pocket watch.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "21-day Orleans Parish Succession Docket 1919-B timer ticking quietly offstage; opens formally Sunday morning.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "14-day preliminary Atlantic commissioner selection notice ticking quietly offstage inside Helena's Bull Street vault.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Katarina stands completely unmasked beside him with zero escape kits left in the house",
                        "Helena, Marcel, Margot, Raymond, and Lukas Steiner just filled Forsyth parlor with warm free conversation",
                    ],
                    "falsely_believes": ["He has already seen the best view Savannah can offer tonight before stepping out onto the iron balcony"],
                    "hides": ["Quiet radiant gratitude pocketing his Beat 1 silver watch and pouring two neat glasses of rye for the balcony"],
                    "must_not_know": ["What specific French Quarter adversary awaits them in New Orleans"],
                },
                "npc_helena": {
                    "knows": [
                        "Every ordinary Savannah neighbor inside this parlor is 100% free and uncompelled",
                        "Tomorrow morning she, Katarina, and Gabriel turn openly toward New Orleans and the Atlantic audit",
                    ],
                    "falsely_believes": ["Tonight's porch toast will simply echo Beat 64's quiet homecoming"],
                    "hides": ["Deep sovereign warmth stepping onto the exact balcony where Beat 1 began wearing her own Beat 1 sapphire brooch"],
                    "must_not_know": ["What hidden Louisiana syndicate player opened Docket 1919-B"],
                },
            },
            "cause_and_effect": "Katarina and Gabriel share slow sunlit domestic parity in Forsyth gallery -> Because Savannah's free circle arrives at 5:20 PM with Bill Evans vinyl and warm cider -> Gabriel, Helena, and Katarina step together onto the candlelit Forsyth iron balcony right before six o'clock bells ring.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcel",
                    "obvious_cliche_reaction": "Deliver a cheesy toast praising Katarina as a savior.",
                    "original_chosen_reaction": "Check the two brass threshold screws like a proud Bay Street craftsman, set Bill Evans on the turntable, and nudge Katarina, Helena, and Gabriel straight onto the balcony without fuss.",
                    "new_light_reframe": "Keeps the mortal circle grounded, funny, and utterly authentic to *The Wire* / HBO realism.",
                    "voice_fingerprint_check": "Dry, warm, craftsman-proud Bay Street dealer.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Stepping downstairs from slow golden afternoon closeness into a parlor humming with uncompelled friends feels like discovering an entirely new gravity.",
                    "whole_life_pressure": "Ten minutes to six o'clock twilight on the exact Forsyth iron balcony where everything started on November 6.",
                    "sensory_perceptions": {
                        "sight": "Amber lantern glow spilling across warm heart-pine and Helena's sapphire brooch gleaming cleanly on Helena's own collar.",
                        "hearing": "Bill Evans piano chords rising warm behind Margot, Marcel, Raymond, and Lukas Steiner's easy laughter.",
                        "touch_and_kinesthetics": "Gabriel's steady fingers brushing lightly against hers as he lifts two neat glasses of rye toward the French doors.",
                        "smell": "Spiced apple cider, cedar hearth smoke, and Spanish moss twilight air.",
                        "taste": "Warm spiced cider.",
                    },
                    "triggered_memories": ["Stepping out onto this exact iron balcony on Beat 1 wearing Helena's stolen brooch and offering Gabriel a rye glass he refused to touch."],
                    "emotions": {
                        "surface_emotion": "luminous_unhurried_peace",
                        "hidden_underlying_emotion": "deep_quiet_awe_at_how_far_one_honest_month_carried_them",
                    },
                    "needs": ["Step onto the Forsyth Square iron balcony beside Gabriel and Helena as six o'clock rings across Savannah"],
                    "intentions": "Await player move delivering Season 2's unforgettable final curtain on Forsyth Square balcony.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Carrying two neat glasses of rye out toward the French doors consciously mirrors November 6 — except tonight every single wall between them is gone.",
                    "whole_life_pressure": "Church bells across Forsyth Park will ring six in ten minutes.",
                    "sensory_perceptions": {
                        "sight": "Two neat rye glasses catching lantern gold beside his Beat 1 silver pocket watch.",
                        "hearing": "French doors clicking open softly onto cool December evening air.",
                        "touch_and_kinesthetics": "Cool smooth glass warm against his palm.",
                        "smell": "Rye whiskey, warm cider, and rain-damp Savannah brick.",
                        "taste": "Dry Kentucky rye.",
                    },
                    "triggered_memories": ["Slamming the untouched rye glass onto the stone ledge on Beat 2 refusing her velvet wagers."],
                    "emotions": {
                        "surface_emotion": "quiet_mischievous_devotion",
                        "hidden_underlying_emotion": "profound_certainty_that_this_is_home_for_good",
                    },
                    "needs": ["Meet Katarina and Helena on the iron balcony as Savannah's six o'clock bells ring Season 2 to a close"],
                    "intentions": "Step through the open French doors onto Forsyth balcony with both glasses of rye and his silver pocket watch.",
                    "internal_monologue": "Thirty days ago she walked out onto this balcony wearing a stolen pin offering me a drink I would not touch. Tonight I pour the rye myself.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seated cleanly inside Geneva's winter-lit parliamentary reading gallery without her old silver unilateral envoy braid, logging Savannah's newly ratified Eighth-Peer Charter onto open record.",
                    "whole_life_pressure": "11:20 PM CET in Geneva; reading an intercepted Gulf maritime courier slip noting Orleans Parish Succession Docket 1919-B has already reached Savannah.",
                    "sensory_perceptions": {
                        "sight": "Silver Geneva ledger pages resting open beneath a green glass banker's lamp beside a thin Louisiana dispatch.",
                        "hearing": "Lake Geneva winter wind brushing tall frost-rimmed casements.",
                        "touch_and_kinesthetics": "Plain wool sleeve light without the old unilateral silver cord.",
                        "smell": "Beeswax, snow air, and fountain-pen ink.",
                        "taste": "Dry alpine tea.",
                    },
                    "triggered_memories": ["Parting from Katarina beneath Palais Bruckner's snowy iron arch as sharp-edged equals."],
                    "emotions": {
                        "surface_emotion": "composed_alpine_watchfulness",
                        "hidden_underlying_emotion": "dry_wry_amusement_knowing_savannah_will_need_geneva_again_once_new_orleans_opens",
                    },
                    "needs": ["Monitor both Mathilde von Sternberg's Atlantic commissioner ballot and New Orleans's Quarter Syndicate from Geneva's open floor"],
                    "intentions": "Fold the Louisiana dispatch neatly beside her parliamentary ledger and keep her pen ready for Season 3.",
                    "internal_monologue": "Enjoy your Saturday twilight on Forsyth Square, Katarina Petrova. Come Monday morning, both Louisiana and Vienna's Atlantic audit are going to test every ounce of daylight we just won.",
                    "offscreen_activity": "In Geneva's frost-lit parliamentary gallery, censured Observer Celeste logs Savannah's Eighth-Peer Charter into permanent open record while calmly noting an intercepted maritime slip confirming Orleans Parish Docket 1919-B has reached Forsyth Square.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_127_script},
        "player_handoff": {
            "active_dilemma": "Warm amber twilight settles over Forsyth Square thirty days after Beat 1; Savannah's free, uncompelled circle fills the parlor behind the bolted brass sill while Gabriel carries two neat glasses of rye onto the candlelit iron balcony beside sovereign Eighth Peer Helena.",
            "prompt": "Advancing thirty minutes to Saturday twilight at 5:50 PM EST on the candlelit iron balcony above Forsyth Square as six o'clock bells gather over Savannah's live oaks, step out beside Gabriel and Helena for the Season 2 Finale curtain.",
        },
    }

    # =========================================================================
    # BEAT 128: Forsyth Square Balcony - The Lantern on Forsyth Square
    #           (SEASON 2 FINALE FINAL CURTAIN — Echoing Beat 1 & Beat 64!)
    # =========================================================================
    move_128 = (
        "Advancing thirty minutes to Saturday twilight at 5:50 PM EST, I step through the open "
        "French doors onto the candlelit iron balcony above Forsyth Square where all of this began "
        "one month ago, leaving the parlor's bolted brass threshold solid behind us and the folded "
        "New Orleans probate packet waiting quietly on the lamplit desk inside for tomorrow. "
        "Resting my scarred left palm lightly along the damp iron rail under my true legal name, "
        "Katarina Petrova, with zero masks and zero velvet alibis left anywhere in the world, I "
        "accept Gabriel's neat glass of rye beside sovereign Eighth Peer Helena wearing her own "
        "sapphire brooch as Savannah's church bells begin ringing six slow twilight strokes across "
        "Forsyth Park."
    )

    beat_128_script = (
        "EXT. FORSYTH SQUARE TOWNHOUSE BALCONY - TWILIGHT (SATURDAY, 5:50 PM EST)\n\n"
        "Spanish moss hangs still above damp flagstones in amber twilight. Behind open French "
        "doors, Bill Evans plays low across a warm parlor where Marcel, Margot Beauchamp, Raymond "
        "Cleary, and uncompelled Lukas Steiner clink cider glasses in unforced laughter beside the "
        "bolted brass sill and the folded Orleans Parish 1919-B packet waiting quietly on the desk. "
        + sc(
            "W",
            "location",
            "forsyth_balcony",
            100,
            {
                "atmosphere": "amber_lantern_lit_savannah_twilight_unmasked_sovereign_home_echoing_beat_1_and_beat_64",
            },
            "Thirty days after Beat 1's stolen brooch ambush, Forsyth Square balcony stood open in warm lantern twilight as Katarina, Gabriel, and sovereign Helena closed Season 2",
        )
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            100,
            {
                "location": "forsyth_balcony",
                "disguise_active": "none_standing_openly_as_katarina_petrova",
                "emotional": "serene_radiant_unhurried_parity -> permanent_unmasked_sovereign_belonging_ready_for_season_3",
            },
            "Katarina Petrova completed her Season 2 arc facing Europe's highest court openly under her true name without aliases, flight, or innocent collateral, earning unmasked belonging beside Gabriel and Helena",
        )
        + "\n\nHELENA\n"
        "One month minus a day since you stood on this exact balcony wearing my grandmother's "
        "stolen sapphire pin trying to talk your way out of Savannah, Katarina. Look around now: "
        "my brooch sits right where it belongs on my collar, my vervain tin sits beside it, "
        "Vienna's Seven Houses sit beside Savannah's Eighth Chair on open record, and not a single "
        "neighbor inside that parlor had their mind bent to keep us safe.\n"
        "Tomorrow morning we open the Louisiana maps and face Orleans Parish 1919-B plus "
        "Vienna's Atlantic audit in bright daylight together. Tonight, let Savannah keep the bell.\n\n"
        "Savannah's church bells begin ringing six slow twilight strokes across Forsyth Park. "
        "Gabriel sets his Beat 1 silver pocket watch open on the damp iron rail, clicks the "
        "brass lid smoothly shut with one thumb, and lifts two neat glasses of rye without a "
        "flicker of hesitation, touching the crystal rim softly against Katarina's glass as warm "
        "lantern glow catches the silver scar across her left palm. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "location": "forsyth_balcony",
                "emotional": "sunlit_unhurried_domestic_belonging -> enduring_unshielded_savannah_devotion",
            },
            "Gabriel raised his rye glass cleanly beside his closed Beat 1 silver pocket watch on Forsyth balcony, honoring Katarina Petrova unmasked at Season 2's close",
        )
        + "\n\nGABRIEL\n"
        "Six o'clock over Forsyth Square, Katarina Petrova. Thirty days ago you asked sweetly "
        "which woman I came to Savannah hoping to find, and I would not even touch the rye you "
        "poured. Tonight I pour the glass myself, the brass sill stays bolted behind us, my "
        "silver watch stays shut on the rail, and nobody in Vienna or Prague owns a single line "
        "of your name.\n"
        "Let New Orleans and the Atlantic wait for sunrise. Wherever those Louisiana ledgers "
        "pull us next week, we walk through the front door together under open sky. Drink with "
        "us in the lantern light, love; you earned every inch of this porch.\n\n"
        "A soft cypress-scented December breeze drifts down from Forsyth's live oaks, stirring "
        "the parlor curtains once beside the waiting Louisiana seal as the sixth bell fades out "
        "across warm Savannah brick.\n\n"
        "FADE OUT."
    )

    beat_128 = {
        "turn_metadata": {
            "beat_id": 128,
            "scene_title": "The Lantern on Forsyth Square",
            "location_id": "forsyth_balcony",
            "in_world_timestamp": "2026-12-05T22:50:00Z",
            "in_world_day_label": "Saturday, Dec 05, 2026 - 5:50 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "30 minutes",
            "calendar_check": "Advances monotonically +30m from Beat 127 (22:20 -> 22:50 UTC, Saturday Dec 05, 2026 = 5:50 PM EST) — exact Season 2 Finale curtain 30 days after Beat 1 (Nov 6 -> Dec 5, 2026).",
            "why_cut_here": "Delivers an unforgettable, understated HBO gothic Season 2 closing image echoing both Season 1 Beat 1 (Forsyth iron balcony, Spanish moss, silver pocket watch, rye glass, sapphire brooch) and Season 1 Beat 64 (bolted brass sill, Bill Evans, six o'clock church bells, unmasked belonging) while gesturing subtly toward Season 3's Louisiana probate and Atlantic governance horizon!",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina, Gabriel, and Helena claim one earned twilight toast under open sky before Season 3 begins at sunrise.",
                    "what_if_they_fail": "Nothing can take tonight away; the victory is won with real scars and permanent stakes intact.",
                    "why_now": "Six o'clock church bells close Season 2 thirty days after Beat 1 began on this exact balcony.",
                },
                "value_charge_flip": "season_2_governing_arc: velvet_alibi_survivor -> unmasked_sovereign_belonging_beside_equals",
                "active_opposition_and_clock": "Season 2 triggers cleanly retired (0 remaining); Season 3 triggers armed (trg_s3_nola_1919_bouchard_probate_dock & trg_s3_atlantic_eighth_seat_governance_audit).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Season 2's governing question is answered forever — Katarina Petrova faced Europe's highest court openly under her true name without aliases, flight, or innocent collateral and came home to stay; SHOULD: Carry that hard-won unmasked parity straight into Season 3's New Orleans 1919 probate and Atlantic Eighth-Seat governance.",
            "pressure_and_dilemma": "Tomorrow sunrise brings Orleans Parish 1919-B and Vienna's Atlantic audit, yet for one unforgettable twilight bell, home belongs cleanly to the free.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Armed for Season 3 Launchpad (Chunk 11): 21-day Orleans Parish Succession Docket 1919-B summons waiting calmly on the parlor desk for Sunday sunrise.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Armed for Season 3 Launchpad (Chunk 11): 14-day preliminary Atlantic commissioner notice governing Savannah's newly ratified Eighth Seat.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "She stands permanently seated 5-to-2 as Savannah's Sovereign Eighth Peer wearing her own Beat 1 sapphire brooch",
                        "Tomorrow morning they open New Orleans 1919-B and Vienna's Atlantic governance maps together in daylight",
                    ],
                    "falsely_believes": ["The Quarter Syndicate executor in New Orleans is solely a legal estate challenge"],
                    "hides": ["Quiet luminous pride looking across Forsyth Square beside Katarina and Gabriel"],
                    "must_not_know": ["Which ancient French Quarter rival holds the other half of Clarisse Bouchard's 1919 trust"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Thirty days after Beat 1's refused rye glass, he pours neat rye gladly beside his closed Beat 1 silver pocket watch",
                        "His Season 1 Beat 23 Austrian customs bar remains logged until Vienna's First Biennial Audit clears",
                    ],
                    "falsely_believes": ["Season 3's New Orleans trip will wait at least until Monday afternoon after Sunday's parlor review"],
                    "hides": ["Enduring unshielded devotion watching warm lantern light fall across Katarina's scarred palm"],
                    "must_not_know": ["That New Orleans's Quarter Syndicate already dispatched an advance courier to Savannah's riverfront"],
                },
            },
            "cause_and_effect": "Season 2's Vienna Conclave, Savannah home-front defense, mortal restitutions, and unmasked homecoming all converge onto Forsyth Square's candlelit iron balcony -> Because Katarina, Helena, and Gabriel stand openly under their true names with real scars and zero innocent collateral -> Season 2 closes cleanly on the sixth bell while Season 3's New Orleans 1919 and Atlantic governance horizon waits calmly for sunrise.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Deliver a grand speech declaring happily-ever-after with zero shadows left.",
                    "original_chosen_reaction": "Echo Beat 1's exact silver pocket watch and refused rye glass with understated Lowcountry irony, acknowledging New Orleans and the Atlantic waiting at sunrise while honoring one hard-won twilight bell.",
                    "new_light_reframe": "Creates an iconic HBO season finale bookend linking Beat 1, Beat 64, and Beat 128 into one unbroken structural arch.",
                    "voice_fingerprint_check": "Dry, resonant, deeply earned Lowcountry cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Standing on Beat 1's exact balcony under her true legal name with warm rye in her scarred hand and zero escape passports anywhere in the house settles four centuries of flight into crystalline calm.",
                    "whole_life_pressure": "Season 3 begins at sunrise with Orleans Parish 1919-B and Vienna's First Biennial Atlantic Audit.",
                    "sensory_perceptions": {
                        "sight": "Amber lantern glow on Forsyth's damp flagstones, Helena's sapphire pin gleaming bright, and Gabriel's silver pocket watch clicked shut on the iron rail.",
                        "hearing": "Six slow Savannah church bells rolling softly over Bill Evans piano and warm parlor laughter.",
                        "touch_and_kinesthetics": "Cool damp iron rail steady beneath her scarred left palm and crisp glass rim chiming softly against Gabriel's.",
                        "smell": "Cypress twilight breeze, Kentucky rye, spiced cider, and Spanish moss.",
                        "taste": "Warm oak-aged rye.",
                    },
                    "triggered_memories": ["Beat 1's stolen sapphire brooch and Beat 64's freshly bolted brass threshold plate uniting into tonight's open lantern light."],
                    "emotions": {
                        "surface_emotion": "serene_unmasked_sovereignty",
                        "hidden_underlying_emotion": "deep_enduring_homecoming_ready_for_new_orleans_and_the_atlantic",
                    },
                    "needs": ["Savor the sixth twilight bell beside Gabriel and Helena before Season 3 opens at sunrise"],
                    "intentions": "Season 2 Finale Complete — awaiting Season 3 Launchpad (Chunk 11, Beat 129).",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Touching her own sapphire brooch on this exact balcony closes a full thirty-day circle from bewildered art restorer to Sovereign Eighth Peer of Savannah.",
                    "whole_life_pressure": "Tomorrow morning brings Orleans Parish 1919-B and Mathilde von Sternberg's 14-day Atlantic commissioner shortlist.",
                    "sensory_perceptions": {
                        "sight": "Warm golden light inside Forsyth parlor illuminating Marcel, Margot, Raymond, and Lukas Steiner completely free.",
                        "hearing": "Six twilight bells chiming slow above live oaks.",
                        "touch_and_kinesthetics": "Vervain tin cool in one hand and damp iron balustrade steady beneath the other.",
                        "smell": "Winter live oaks, spiced apple cider, and faint vervain.",
                        "taste": "Crisp twilight air.",
                    },
                    "triggered_memories": ["Looking into her own identical face under Marcel's cellar bulb in Beat 5 refusing to blink."],
                    "emotions": {
                        "surface_emotion": "radiant_steady_command",
                        "hidden_underlying_emotion": "deep_gratitude_knowing_she_faces_season_3_with_real_equals_beside_her",
                    },
                    "needs": ["Toast tonight cleanly and lead Savannah into Season 3 at sunrise"],
                    "intentions": "Lift her cider mug gently beside Gabriel and Katarina's rye glasses as the sixth bell fades.",
                    "internal_monologue": "Thirty days ago I was just trying to find my grandmother's brooch. Tonight we hold Savannah's Eighth Seat in open daylight, and nobody inside that house wears a leash.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Standing alone beside Palais Bruckner's snow-frosted midnight window in Vienna, turning his heavy gold signet slowly once around his finger.",
                    "whole_life_pressure": "11:50 PM CET in Vienna; drafting his confidential minority briefing for the upcoming Atlantic commissioner ballot while monitoring New Orleans's probate filing.",
                    "sensory_perceptions": {
                        "sight": "Fresh Vienna snow erasing every carriage track outside Palais Bruckner's gilded bronze gates.",
                        "hearing": "St. Stephen's midnight bells beginning to gather across the Ringstrasse.",
                        "touch_and_kinesthetics": "Heavy gold signet ring cold against winter glass.",
                        "smell": "Old cedar, beeswax, and winter frost.",
                        "taste": "Dry Austrian Riesling.",
                    },
                    "triggered_memories": ["Watching Katarina Petrova stand unbowed with fresh silver blood on her sleeve refusing to flinch on his own marble floor."],
                    "emotions": {
                        "surface_emotion": "glacial_grandmaster_patience",
                        "hidden_underlying_emotion": "sharp_quiet_anticipation_for_the_atlantic_board_next_season",
                    },
                    "needs": ["Rebuild Haus Bruckner's Atlantic influence through the Biennial Reciprocal Audit and watch how Savannah survives New Orleans 1919-B"],
                    "intentions": "Set his wineglass calmly beside the Atlantic shipping map and wait for Season 3's first move.",
                    "internal_monologue": "A clean winter victory for Savannah, Frau Petrova. Enjoy your Forsyth Square lantern while December holds; New Orleans and the Atlantic audit are only beginning.",
                    "offscreen_activity": "At midnight in snowbound Palais Bruckner, surviving minority patriarch Alois Gruber reviews Atlantic shipping maps and New Orleans probate dispatches, quietly preparing Haus Bruckner's long Season 3 game.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_128_script},
        "player_handoff": {
            "active_dilemma": "Season 2 Finale Complete (Beat 128 — *The Lantern on Forsyth Square*): Both Vienna triggers are permanently retired, Savannah's Eighth Seat stands ratified 5-to-2, every mortal neighbor stands free and restored, and Season 3's two grounded hooks (Orleans Parish Succession Docket 1919-B & First Biennial Atlantic Charter Audit) wait cleanly for Sunday sunrise.",
            "prompt": "Season 2 Finale Complete (128 Beats). Launching Season 3 (Chunk 11, Beat 129+): as Sunday morning breaks over Forsyth Square with Helena waiting at Bull Street to spread the New Orleans 1919-B trust maps beside Mathilde von Sternberg's 14-day Atlantic commissioner notice, what is the unvarnished truth of October 1919 that you lay openly on the table before riding into Louisiana together?",
        },
    }

    return [
        (move_125, beat_125),
        (move_126, beat_126),
        (move_127, beat_127),
        (move_128, beat_128),
    ]


def build_chunk_10_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return 16 sequential (player_move, beat_json) tuples for Chunk 10 - Season 2 Finale (Beats 113-128)."""
    return (
        _build_beats_113_to_116()
        + _build_beats_117_to_120()
        + _build_beats_121_to_124()
        + _build_beats_125_to_128()
    )


def _append_custom_chunk10_qa(
    out_jsonl: Path,
    preserved_prior_curated: list[dict[str, Any]],
) -> int:
    """Re-append preserved Season 1 + Season 2 Act I-III curated QA items plus 16 brand-new
    Season 2 Finale Beat 1->128 cross-season multi-hop, trigger-closure, permanent-cost,
    adult-intimacy, and Season 3 Launchpad QA items."""
    existing = [json.loads(ln) for ln in out_jsonl.read_text(encoding="utf-8").splitlines() if ln.strip()]
    seen_questions = {row.get("question", "") for row in existing}
    next_id = len(existing) + 1

    custom_chunk10_items: list[dict[str, Any]] = [
        {
            "category": "season_2_finale_synchronized_climax",
            "trigger_id": "trg_vienna_directorate_audit_summons",
            "targets": ["pc_katarina", "npc_helena", "npc_celeste", "npc_beatrice_moreau"],
            "evidence_beats": [112, 113, 117, 118, 120],
            "question": (
                "Trace the exact synchronized 10:00 AM Vienna / 4:00 AM Savannah mechanism across "
                "Beats 113, 117, 118, and 120 that defeated Clause Nine of the 1711 Blood-Oath Concordat "
                "and retired trg_vienna_directorate_audit_summons permanently."
            ),
            "ground_truth": {
                "wire_protection_beat_117": "When Alois Gruber invoked Conclave Rule Three at 9:56 AM to cut Palais Bruckner's commercial switchboards and ordered his clerk to unplug Celeste's Geneva High Seat teleprinter jack, Katarina invoked Exception 2's Geneva voting-proxy forfeiture aloud while uncompelled Protocol Marshal Oberrat Ernst Lindner physically blocked the clerk with his garrison baton, keeping Beatrice Moreau's Savannah courtroom live.",
                "dual_key_redemption_beat_118": "On the exact stroke of 10:00 AM Vienna / 4:00 AM Savannah, Beatrice Moreau spun her steel safe open in front of Dietrich Hofmann, Gabriel, Margot, Marcel, and Lukas Steiner to certify an 11.4M Swiss franc Statutory Escrow Offset off Haus Bruckner's own 400M franc collateral; simultaneously Helena presented Clarisse Bouchard's 1790 copper plate and three-line footnote while sole surviving impartial 1711 signatory Celeste stamped her silver Geneva signet under oath (accepting a formal two-year enforcement censure), allowing uncompelled Archivist Franziska Hofer to stamp Katarina's October 1919 slip permanently redeemed and extinguished on stroke ten.",
                "trigger_retirement_beat_120": "After Kral's failed lunge flipped a fourth house, the Directorate voted 5-to-2 to ratify Helena Bouchard as Permanent Sovereign Eighth Peer and signed Savannah's Immediate Maritime Unfreeze Order, explicitly expiring trg_vienna_directorate_audit_summons.",
            },
        },
        {
            "category": "trigger_closure_audit",
            "trigger_id": "trg_vienna_eighth_peer_proxy_bond",
            "targets": ["pc_katarina", "npc_helena", "npc_dietrich_hofmann", "npc_beatrice_moreau"],
            "evidence_beats": [93, 94, 105, 114, 118, 120, 123],
            "question": (
                "Audit the complete lifecycle and final retirement of trg_vienna_eighth_peer_proxy_bond "
                "from Beat 93 through Beat 123, including the exact financial settlement deducted from "
                "Haus Bruckner's 400M Swiss franc escrow."
            ),
            "ground_truth": {
                "savannah_defenses": "After Beat 105's 419-HB probation order, uncompelled Lukas Steiner, Beatrice Moreau, Gabriel, Margot, and Marcel repelled Dietrich Hofmann's 1:15 AM ex parte federal courier raid in Beat 114 cleanly without compelling any mortal, and Beatrice used the 400M franc collateral to certify the 11.4M franc Clause Nine redemption offset at 4:00 AM (Beat 118).",
                "final_settlement_beat_123": "Upon Helena and Katarina's safe physical return to River Street Exchange on Friday 9:30 AM EST (Beat 123), Beatrice Moreau explicitly expired trg_vienna_eighth_peer_proxy_bond, deducting 23.4M Swiss francs total (11.4M discharging Katarina's 1919 voucher + 12M statutory Breach-of-Sanctuary restitution funding Savannah's harbor and Whitaker Archive), returning Hofmann's passport and 376.6M franc balance, and ordering him off Georgia soil by sundown.",
            },
        },
        {
            "category": "permanent_cost_and_consequence_audit",
            "target_entity": "pc_katarina",
            "evidence_beats": [59, 94, 115, 119, 120, 121, 123, 124],
            "question": (
                "Verify every permanent cost, scar, and institutional trade-off preserved across Season 2's "
                "Finale (Beats 113-128) proving the ending is not a costless fairy-tale reset."
            ),
            "ground_truth": {
                "permanent_costs": [
                    "Katarina Petrova: carries both her Season 1 Beat 59 silver left-palm scar and a fresh jagged silver-pin scar across her left ribs intercepting Ludvik Kral in Beat 119, plus discharging 1919 unsealed Orleans Parish Succession Docket 1919-B.",
                    "Celeste de Montclair: formally signed a Two-Year Geneva Enforcement Censure (Beats 115, 118, 120), stripping her unilateral hunter-envoy authority into parliamentary observer rank.",
                    "Helena Bouchard & Savannah: won permanent 5-to-2 Eighth-Peer sovereignty at the permanent price of Grafin Mathilde von Sternberg's Reciprocal Biennial Atlantic Audit (Beats 115, 120, 126).",
                    "Gabriel: retains his permanent Beat 59 silver rib scar AND his Season 1 Beat 23 Austrian customs bar remains formally logged in Vienna's registry until the First Biennial Audit clears (Beat 123).",
                    "Lukas Steiner: permanently lost his Austrian diplomatic passport, building a new uncompelled life via Arthur Pendelton and Beatrice Moreau's Chatham County appellate archive fellowship (Beats 121, 124).",
                    "Alois Gruber: survives as a humbled, dangerously sharp minority patriarch in Vienna with 376.6M francs intact (Beats 120, 122, 128).",
                    "Marcel: still wears his honest canvas shoulder sling through Beat 128 (coming off Tuesday) after Season 1's injuries.",
                ]
            },
        },
        {
            "category": "beat_1_to_128_cross_season_bookend",
            "target_entity": "pc_katarina",
            "evidence_beats": [1, 2, 5, 39, 64, 95, 128],
            "question": (
                "How does Season 2 Finale Beat 128 ('The Lantern on Forsyth Square') structurally mirror "
                "and invert Season 1 Beat 1 ('The Borrowed Sapphire') and Season 1 Beat 64 ('The Brass Sill at Twilight')?"
            ),
            "ground_truth": {
                "beat_1_inversion": "In Beat 1 (Nov 6, 2026), Katarina ambushed Gabriel on Forsyth Square's damp iron balcony wearing Helena's stolen sapphire brooch under an alias while Gabriel snapped his silver pocket watch shut and refused her glass of rye. Thirty days later in Beat 128 (Dec 5, 2026), on the exact same balcony beneath Spanish moss, Helena stands beside them as Sovereign Eighth Peer wearing her own sapphire brooch and holding her vervain tin, while Gabriel clicks his Beat 1 silver pocket watch shut and pours two neat glasses of rye himself to toast Katarina Petrova openly under her true legal name.",
                "beat_64_echo": "Beat 128 echoes Beat 64's bolted brass threshold plate, Bill Evans piano, six o'clock Savannah church bells, and free uncompelled parlor circle (Marcel, Margot Beauchamp, Raymond Cleary, Lukas Steiner), while quietly introducing the folded Orleans Parish 1919-B packet waiting on the lamplit parlor desk for Season 3.",
            },
        },
        {
            "category": "antagonist_resolution_audit",
            "target_entity": "npc_ludvik_kral",
            "evidence_beats": [55, 60, 101, 111, 116, 119],
            "question": (
                "Trace Arch-Prefect Ludvik Kral's final desperate play in Beats 116-119, how Katarina, "
                "Celeste, and Ernst Lindner stopped him without breaking Safe-Conduct, and his parting Season 3 reveal."
            ),
            "ground_truth": {
                "assault_and_arrest": "In Beat 116 a bribed junior east-wing bailiff slipped a concealed silver-edged brass letter-pin into Kral's left sleeve. When Ernst Lindner crossed the hall in Beat 117 to guard Celeste's Geneva cable and Clause Nine died in Beat 118, Kral snapped his witness bolt and lunged at Helena across green marble (Beat 119). Katarina intercepted him unarmed with her Beat 59 scarred palm (absorbing a fresh silver cut along her left ribs so Safe-Conduct remained unbroken), Celeste struck him down with Ernst Lindner's weighted baton, and uncompelled Lindner locked him permanently in double Austrian-Geneva iron bound for Geneva's deep alpine vault.",
                "parting_hook": "Dragged out in chains, Kral shouted that Clarisse Bouchard's 1919 New Orleans French Quarter collateral trust was never empty and that the Quarter Syndicate knows Katarina's real name is back on open court record.",
            },
        },
        {
            "category": "savannah_home_front_mortal_agency",
            "target_entity": "npc_lukas_steiner",
            "evidence_beats": [76, 80, 105, 114, 121, 124],
            "question": (
                "Trace uncompelled whistleblower Lukas Steiner's and his mother Frau Ingrid Steiner's "
                "parallel uncompelled arcs across Chunk 10 (Beats 113, 114, 121, and 124) while verifying strict Fog of War."
            ),
            "ground_truth": {
                "lukas_and_ingrid_arcs": "In Beat 113 uncompelled Ingrid Steiner hand-bound Helena's 1790 folio in waxed hemp linen and guided them past Haus Bruckner's carriages via her Blindengasse coal chute. In Beat 114 uncompelled Lukas Steiner stood openly on River Street Exchange's wet steps at 1:15 AM EST and served Hofmann's federal maritime courier with Beat 105's notarized 419-HB probation order, blocking premature seizure of Beatrice's safe. In Beat 121 Katarina and Helena delivered Lukas's Georgia State Bar appellate fellowship and a Savannah winter ticket to Ingrid in exchange for her calfskin charter slipcase and hand-stitched gray notebook; in Beat 124 Helena placed Ingrid's stitching directly into Lukas's hands at Whitaker Archive. Both mother and son remained 100% uncompelled and wholly ignorant of vampires or blood-oaths.",
            },
        },
        {
            "category": "diplomatic_coalition_friction",
            "target_entity": "npc_mathilde_sternberg",
            "evidence_beats": [104, 108, 115, 117, 119, 120, 122],
            "question": (
                "Why did Grafin Mathilde von Sternberg refuse to back Helena Bouchard for free in Beat 115, "
                "and how did Helena turn Sternberg's demand into Season 3's Reciprocal Biennial Atlantic Audit?"
            ),
            "ground_truth": {
                "negotiated_parity": "Angry over Celeste's three-century concealment of her 1711 seal, Mathilde von Sternberg refused sentimental charity in Beat 115, demanding Celeste's two-year Geneva enforcement censure and biennial Vienna-Geneva audits of Savannah's Magnolia Vault. Helena countered with equal-peer steel: Savannah submits to biennial audits strictly on reciprocal parity giving the Eighth Peer symmetrical audit access to Vienna's Seven-House Atlantic cargo ledgers — which uncompelled Franziska Hofer confirmed saves House Sternberg forty percent in hidden Bruckner Adriatic brokerage fees, locking Sternberg's floor majority.",
            },
        },
        {
            "category": "uncompelled_institutional_payoff",
            "target_entity": "npc_ernst_lindner",
            "evidence_beats": [106, 110, 111, 117, 119],
            "question": (
                "How did dissolving trg_lindner_kral_escort_ledger_parity cleanly in Beat 111 directly "
                "save the entire Season 2 Finale twice in Beats 117 and 119?"
            ),
            "ground_truth": {
                "clean_institutional_honor": "Released 100% free and uncompelled in Beat 111 with his Austrian garrison pride awakened by Kral's forged 1714 Crown Writ, Oberrat Ernst Lindner stepped in on his own constitutional conscience in Beat 117 to slam his brass baton across Gruber's clerk and keep Celeste's accredited Geneva High Seat teleprinter live for Beatrice Moreau's 4:00 AM Savannah offset, then chained Ludvik Kral permanently into double Austrian-Geneva iron after Kral's Beat 119 lunge.",
            },
        },
        {
            "category": "adult_intimacy_and_relational_truth",
            "target_entity": "npc_gabriel",
            "evidence_beats": [14, 62, 95, 102, 109, 123, 125, 127],
            "question": (
                "Contrast Chunk 10's two consensual adult intimacy beats (Beats 125 and 127) with Chunk 09's "
                "transatlantic calls (Beats 102 and 109) and verify their 50% soft-erotic / 50% HBO fade-to-black pacing."
            ),
            "ground_truth": {
                "physical_reunion_arc": "After six days barred across the Atlantic (Beats 102 and 109), Gabriel and Katarina touch restrainedly inside sunlit River Street Exchange once escrow closes (Beat 123), then reunite in unguarded, non-graphic soft-erotic closeness beside Forsyth parlor's hearth and Beat 95's brass key (Beat 125 — fading crisply to Saturday 7:20 AM chicory coffee and Louisiana's 1919-B packet), followed by slow, sunlit domestic parity in golden Forsyth gallery afternoon light tracing their matching silver scars (Beat 127 — fading cleanly into 5:20 PM twilight as Savannah's free circle arrives).",
            },
        },
        {
            "category": "season_3_launchpad_hook_1",
            "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
            "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
            "evidence_beats": [7, 112, 116, 118, 119, 122, 125, 126],
            "question": (
                "Explain how Season 2's victory organically planted Season 3's primary Louisiana trigger "
                "trg_s3_nola_1919_bouchard_probate_dock, including its exact 21-day deadline and thematic tension."
            ),
            "ground_truth": {
                "causal_seed": "Redeeming Katarina's October 1919 New Orleans credit slip against Haus Bruckner's Savannah escrow in Beat 118 automatically unsealed Orleans Parish Succession Docket 1919-B (foreshadowed by Gruber in Beats 116 & 122 and Kral in Beat 119, delivered Beat 125, formally planted Beat 126). An unnamed New Orleans Quarter Syndicate executor demands sworn physical inspection in Louisiana within 21 days (by Dec 26, 2026) or petitions to partition Clarisse Bouchard's Gulf maritime trust — pulling Katarina, Helena, and Gabriel into New Orleans to confront the one buried October 1919 truth Katarina has not yet spoken aloud.",
            },
        },
        {
            "category": "season_3_launchpad_hook_2",
            "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
            "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
            "evidence_beats": [115, 120, 122, 123, 126, 128],
            "question": (
                "Explain Season 3's second planted trigger trg_s3_atlantic_eighth_seat_governance_audit "
                "and how it binds Savannah's new Eighth Seat, Vienna, Geneva, and Gabriel's Austrian customs bar."
            ),
            "ground_truth": {
                "governance_engine": "Born directly from Helena's Beat 115 reciprocal parity negotiation with Grafin Mathilde von Sternberg, the First Biennial Reciprocal Atlantic Charter Audit opens with a 14-day preliminary commissioner selection clock (Beat 126), naming Savannah's Eighth Seat arbiter over exploding spring Charleston, New Orleans, and Vienna tariff and sanctuary disputes while keeping Gabriel's Beat 23 Austrian customs bar formally logged until the first biennial audit clears and placing censured Celeste in Geneva's parliamentary floor.",
            },
        },
        {
            "category": "zero_civilian_compulsion_season_2_final_audit",
            "target_entity": "pc_katarina",
            "evidence_beats": [97, 108, 111, 113, 114, 117, 118, 124, 128],
            "question": (
                "Confirm Katarina Petrova's compulsion record across the entire Season 2 Finale (Beats 113-128) "
                "and explain how it completes her Season 2 thematic arc."
            ),
            "ground_truth": {
                "zero_compulsion_finale": "Katarina planted zero new compulsion triggers across all 16 Finale beats (Beats 113-128). Every victory in Vienna and Savannah — Ingrid Steiner's Blindengasse lane, Lukas Steiner's 1:15 AM federal courier defense, Franziska Hofer's archival parity certification, Ernst Lindner's defense of Celeste's Geneva cable, Mathilde von Sternberg's 5-to-2 floor coalition, and Beatrice Moreau's 4:00 AM statutory safe offset — came purely from unmasked legal strategy, sovereign partnership, and free human conscience.",
            },
        },
        {
            "category": "savannah_restitution_and_mortal_settlement",
            "target_entity": "npc_margot_beauchamp",
            "evidence_beats": [99, 108, 109, 120, 123, 124],
            "question": (
                "Verify how Margot Beauchamp's Whitaker Maritime Archive and Marcel's Bay Street warehouse "
                "were permanently restored across Beats 120, 123, and 124."
            ),
            "ground_truth": {
                "harbor_restoration": "In Beat 120 Alois Gruber signed the Immediate Maritime Unfreeze Order releasing Margot Beauchamp's Zurich archive endowment, permanently vacating the Whitaker Archive building auction lien, and restoring Marcel's European marine underwriting by Friday 9:00 AM. In Beat 123 Beatrice Moreau transferred 12M Swiss francs in Breach-of-Sanctuary restitution from Haus Bruckner's escrow into Savannah's harbor and archival conservation trust, which Margot and Marcel celebrated uncompelled at Whitaker Archive in Beat 124.",
            },
        },
        {
            "category": "celeste_season_2_arc_closure",
            "target_entity": "npc_celeste",
            "evidence_beats": [1, 39, 111, 112, 113, 115, 118, 120, 122],
            "question": (
                "Trace Celeste de Montclair's full transformation from Season 1's feared hunter-envoy "
                "to Beat 122's sharp-edged parliamentary ally."
            ),
            "ground_truth": {
                "accountable_parity": "After exposing her own youthful 1711 crimson seal in HRAD-1711-IX-42 (Beat 111) and confessing openly in Ingrid Steiner's attic (Beat 112), Celeste deliberately stepped up as sole surviving impartial 1711 signatory to attest Clarisse Bouchard's redemption footnote on Vienna's floor (Beat 118), knowingly signing her own Two-Year Geneva Enforcement Censure and surrendering her unilateral silver envoy cord (Beats 115, 120). She parted from Katarina beneath Palais Bruckner's snowy cloister (Beat 122) without saccharine sentiment as a sharp-edged parliamentary equal.",
            },
        },
        {
            "category": "monotonic_calendar_and_trigger_ledger_128",
            "target_entity": "pc_katarina",
            "evidence_beats": [1, 64, 112, 118, 120, 123, 126, 128],
            "question": (
                "Verify the exact 128-beat chronological span of Seasons 1 and 2 and confirm the final "
                "active vs. expired trigger ledger at Beat 128."
            ),
            "ground_truth": {
                "chronology": "Spans 30 calendar days monotonically from Season 1 Beat 1 (Friday Nov 06, 2026 @ 23:12 UTC) through Season 1 Finale Beat 64 (Wednesday Nov 11, 2026 @ 17:55 UTC), Season 2 Act III Cliffhanger Beat 112 (Wednesday Dec 02, 2026 @ 22:45 UTC), Synchronized Climax Beat 118 (Thursday Dec 03, 2026 @ 10:00 AM CET / 4:00 AM EST), and Season 2 Finale Final Curtain Beat 128 (Saturday Dec 05, 2026 @ 5:50 PM EST / 22:50 UTC).",
                "final_trigger_ledger": {
                    "retired_in_chunk_10": [
                        "trg_vienna_directorate_audit_summons (expired Beat 120)",
                        "trg_vienna_eighth_peer_proxy_bond (expired Beat 123)",
                    ],
                    "active_season_3_hooks": [
                        "trg_s3_nola_1919_bouchard_probate_dock (planted Beat 126; 21d / 504h deadline -> Dec 26, 2026)",
                        "trg_s3_atlantic_eighth_seat_governance_audit (planted Beat 126; 14d / 336h preliminary commissioner window)",
                    ],
                },
            },
        },
        {
            "category": "multi_hop_prop_lineage_1_to_128",
            "target_entity": "obj_sapphire_brooch",
            "evidence_beats": [1, 5, 59, 64, 95, 96, 108, 118, 125, 128],
            "question": (
                "Trace four recurring physical anchor props — Helena's sapphire brooch, Gabriel's silver "
                "pocket watch, Marcel's German-silver dividers, and Katarina's Forsyth brass key atop the "
                "1919 letter — straight through Season 2 Finale Beat 128."
            ),
            "ground_truth": {
                "prop_lineages": {
                    "sapphire_brooch": "Stolen by Katarina as a Beat 1 decoy, returned to Helena, worn cleanly by sovereign Eighth Peer Helena in Vienna and back onto Forsyth balcony in Beat 128.",
                    "silver_pocket_watch": "Snapped shut beside a refused rye glass in Beat 1, closed warmly at Beat 64's six o'clock bells, and clicked shut beside two gladly poured rye glasses on Forsyth's rail in Beat 128.",
                    "german_silver_dividers": "Gifted by Marcel in Beat 96 to replace his Beat 59 Tybee-shattered calipers, used by Helena in Beats 108 & 118 to align the 34mm shear and Clarisse's footnote in Vienna, and returned polished inside Ingrid's calfskin case in Beat 124.",
                    "brass_key_and_1919_letter": "Left openly atop Gabriel's Beat 7 1919 letter in Beat 95 as a promise to return home without masks, awaiting Katarina beside Forsyth's hearth in Beat 125 right where Louisiana's 1919-B packet lands at Saturday dawn.",
                }
            },
        },
    ]

    for row in preserved_prior_curated + custom_chunk10_items:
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


def _write_chunk_11_handoff(engine: RPGStateEngine, out_path: Path) -> Path:
    """Emit chunk_11_handoff.md combining a crisp Season 2 Finale Complete Ledger & Season 3
    Launchpad Brief (Beats 129-144) with the deterministic Beat 128 folded world-state snapshot."""
    generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=11,
        beats_per_chunk=16,
        out_path=out_path,
    )
    base_md = out_path.read_text(encoding="utf-8")
    season3_banner = """# Season 3 Launchpad Handoff Brief - *Magnolia Vault: The Velvet Alibi* (Chunk 11, Beats 129-144)

## Season 2 Finale Complete Ledger (Beats 113-128 Settled)
- **What Just Happened (Synchronized 10:00 AM Vienna / 4:00 AM Savannah Climax & Homecoming @ Saturday, Dec 05, 2026 - 5:50 PM EST):**
  - **Synchronized Clause Nine Victory (Beats 113-118):** Uncompelled **Frau Ingrid Steiner** hand-stitched Helena's 1790 folio and routed Katarina, Helena, and **Celeste** past Haus Bruckner's carriages through Blindengasse (Beat 113). At 1:15 AM Savannah rain, uncompelled **Lukas Steiner**, **Beatrice Moreau**, **Gabriel**, **Margot Beauchamp**, and **Marcel** repelled **Dietrich Hofmann's** early ex parte federal courier raid cleanly using Beat 105's `419-HB` probation docket (Beat 114). After **Grafin Mathilde von Sternberg** extracted real institutional concessions at Palais Sternberg (Celeste's two-year Geneva censure + Helena's **Reciprocal Biennial Atlantic Audit**, Beat 115), uncompelled **Protocol Marshal Oberrat Ernst Lindner** physically blocked Gruber's clerk from unplugging Celeste's accredited Geneva High Seat cable four minutes before ten (Beat 117). On the exact stroke of **10:00 AM Vienna / 4:00 AM Savannah**, Beatrice spun her steel safe open to certify an **11.4M Swiss franc Statutory Offset** off Haus Bruckner's 400M franc collateral while Helena cited Clarisse Bouchard's three-line footnote and Celeste stamped her silver Geneva signet under oath — extinguishing Katarina's October 1919 credit slip cleanly on stroke ten (Beat 118)!
  - **The Forger's Last Blade & Diplomatic Verdict (Beats 119-120):** Snapping loose with a bribed bailiff's concealed silver-edged brass pin, **Ludvik Kral** lunged at Helena across green marble; Katarina intercepted him unarmed with her Beat 59 scarred palm (taking a fresh jagged silver scar along her left ribs so Safe-Conduct remained unbroken), Celeste dropped him with Lindner's baton, and uncompelled Lindner chained Kral permanently into double Austrian-Geneva iron bound for Geneva's deep alpine vault (Beat 119). Outvoted **5-to-2**, surviving minority patriarch **Director Alois Gruber** conceded **Helena Bouchard's Permanent Sovereign Eighth Seat**, signed Savannah's **Immediate Maritime Unfreeze Order** (restoring Margot's endowment, vacating Whitaker Archive's lien, clearing Marcel's marine policy), and paid **23.4M francs** total (11.4M redemption + 12M Savannah Sanctuary Breach restitution) as **`trg_vienna_directorate_audit_summons`** retired cleanly to **`expired`** (Beat 120).
  - **Homecoming, Daylight Gratitude & Unmasked Curtain (Beats 121-128):** Honoring uncompelled **Ingrid Steiner** with Lukas's Georgia State Bar appellate fellowship and a Savannah winter ticket (Beat 121) and parting from sharp-edged parliamentary ally **Celeste**, **Mathilde von Sternberg**, and **Alois Gruber** at Palais Bruckner's snowy gate (Beat 122), Helena and Katarina returned safely to sunlit River Street Exchange where Beatrice retired **`trg_vienna_eighth_peer_proxy_bond`** cleanly to **`expired`** and ordered **Dietrich Hofmann** off Georgia soil by sundown (Beat 123). After celebrating Bay Street's unfreezing with Savannah's free mortal circle (Beat 124), Katarina and Gabriel reunited across Forsyth Square's bolted brass sill (Beats 125 & 127), opened Season 3's two grounded dispatches beside sovereign Helena at Bull Street (Beat 126), and closed Season 2 on Beat 1's exact **Forsyth Square iron balcony** under warm lantern light, six o'clock bells, Helena's own sapphire brooch, and Gabriel's gladly poured rye glasses (Beat 128).

## Season 3 Launchpad — Two Active Grounded Triggers (Beats 129+)
1. **`trg_s3_nola_1919_bouchard_probate_dock` (21 DAYS / 504.0h -> Saturday, Dec 26, 2026):** Extinguishing Katarina's October 1919 New Orleans credit slip automatically unsealed **Orleans Parish Succession Docket 1919-B** on Clarisse Bouchard's forgotten French Quarter collateral trust. An unnamed **New Orleans Quarter Syndicate** executor demands sworn physical inspection in Louisiana within 21 days or petitions to partition Bouchard's Gulf maritime holdings — pulling Katarina, Helena, and Gabriel into New Orleans to confront the one buried October 1919 truth Katarina has never spoken aloud!
2. **`trg_s3_atlantic_eighth_seat_governance_audit` (14 DAYS / 336.0h Preliminary Commissioner Selection inside 90-day Biennial Window):** Grafin Mathilde von Sternberg and Geneva's High Seat formally opened the **First Biennial Reciprocal Atlantic Charter Audit**, naming Savannah's newly seated Eighth Peer arbiter over escalating Charleston, New Orleans, and Vienna spring maritime tariff and sanctuary disputes — forcing Helena, Katarina, and Beatrice Moreau to govern openly in bright daylight while censured Celeste holds Geneva's parliamentary floor and Alois Gruber plays his long minority counter-game!

## Permanent Scars, Costs & Hard Invariants Entering Season 3
- **Zero innocent Savannah, Vienna, or New Orleans mortals may be compelled** (Beat 113-128 achieved 100% zero-compulsion victory; compelling any mortal Louisiana clerk voids Magnolia Vault's dual Sanctuary shield across Louisiana).
- **Permanent Scars & Real Costs Preserved:**
  - **Katarina Petrova:** Permanent Season 1 Beat 59 silver left-palm scar + fresh Beat 119 silver-pin scar along her left ribs; zero false passports; standing openly under her true legal name.
  - **Gabriel:** Permanent Season 1 Beat 59 silver rib scar + **Season 1 Beat 23 Austrian customs bar remains formally logged** in Vienna's registry until the First Biennial Audit clears.
  - **Celeste de Montclair:** Serving her formal **Two-Year Geneva Enforcement Censure** (parliamentary observer floor voice only, no unilateral hunter-envoy warrant).
  - **Lukas Steiner:** Permanently stripped of his Austrian diplomatic passport; now thriving uncompelled as Chatham County Appellate Maritime Archive Fellow while mother **Frau Ingrid Steiner** visits Savannah next month.
  - **Ludvik Kral:** Permanently locked in double Austrian-Geneva iron inside Geneva's deep alpine vault (Viktor Novak permanently dead).
  - **Director Alois Gruber:** Survives intact as Vienna's formidable minority patriarch with 376.6M francs and long Atlantic ambitions.

---

"""
    out_path.write_text(season3_banner + base_md, encoding="utf-8")
    return out_path


def main() -> None:
    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    if engine.beat_count != 112:
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_09.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 112, (
        f"Expected Chunk 9 checkpoint at beat_count == 112, got beat_count == {engine.beat_count}."
    )

    # Preserve existing curated non-auto Season 1 + Season 2 Act I-III QA items before export refreshes auto items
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

    beats = build_chunk_10_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 10 (Beats 113-128), got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_summaries: list[dict[str, Any]] = []

    for offset, (player_move, beat_json) in enumerate(beats, start=113):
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

    # Append crisp ~150-word Season 2 Finale chronicle summary for Chunk 10 (Beats 113-128)
    engine.arc_summaries.append({
        "chunk": 10,
        "beat_range": "113-128",
        "in_world_span": "2026-12-02T23:30:00Z -> 2026-12-05T22:50:00Z",
        "summary": (
            "In Season 2's synchronized 10:00 AM Vienna / 4:00 AM Savannah Finale, uncompelled "
            "Ingrid Steiner routed Katarina, Helena, and Celeste past Haus Bruckner's carriages "
            "while uncompelled Lukas Steiner, Beatrice Moreau, Gabriel, Margot, and Marcel repelled "
            "Dietrich Hofmann's 1:15 AM federal courier raid cleanly. Accepting Mathilde von "
            "Sternberg's reciprocal biennial Atlantic audit and Celeste's two-year Geneva censure, "
            "uncompelled Marshal Ernst Lindner defended Celeste's Geneva cable so Beatrice could "
            "certify an 11.4M-franc offset off Hofmann's 400M-franc safe on stroke ten as Celeste "
            "attested Clarisse Bouchard's 1711 footnote, extinguishing Katarina's 1919 slip. "
            "Absorbing fresh silver along her ribs to stop chained Ludvik Kral's desperate lunge "
            "into permanent Geneva iron, Katarina stood beside Helena as Vienna voted 5-to-2 to "
            "seat Savannah's Eighth Peer, unfreeze Margot and Marcel's harbor, levy 12M-franc "
            "restitution, and retire trg_vienna_directorate_audit_summons. Returning home to close "
            "Beatrice's safe (retiring trg_vienna_eighth_peer_proxy_bond) and reunite unmasked "
            "with Gabriel across Forsyth's bolted sill, Season 2 closed on Beat 1's lantern-lit "
            "balcony as Season 3's New Orleans 1919-B probate and Atlantic governance audit dawned."
        ),
    })

    # Save deterministic cumulative checkpoint (128 beats) and regenerate all exports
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
    total_qa_items = _append_custom_chunk10_qa(qa_path, preserved_curated)
    assert total_qa_items >= 400, f"Expected >= 400 benchmark QA items, got {total_qa_items}"

    handoff_path = _write_chunk_11_handoff(engine, OUT_DIR / "chunk_11_handoff.md")

    chunk_10_visible_words = sum(b["visible_words"] for b in beat_summaries)
    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")]
    expired_triggers = [tid for tid, tr in engine.triggers.items() if tr.status == "expired"]

    assert active_triggers == [
        "trg_s3_nola_1919_bouchard_probate_dock",
        "trg_s3_atlantic_eighth_seat_governance_audit",
    ], f"Unexpected active triggers at Beat 128: {active_triggers}"
    assert "trg_vienna_directorate_audit_summons" in expired_triggers
    assert "trg_vienna_eighth_peer_proxy_bond" in expired_triggers

    summary = {
        "status": "SUCCESS",
        "season_2_finale_complete": True,
        "validation_errors": total_errors,
        "validation_warnings": total_warnings,
        "beat_count": engine.beat_count,
        "chunk_10_visible_words": chunk_10_visible_words,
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
            "chunk_11_handoff": str(handoff_path),
        },
        "per_beat": beat_summaries,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
