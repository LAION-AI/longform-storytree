#!/usr/bin/env python3
"""Build, validate, fold, and export Chunk 17 - Season 4 Act III (Beats 225-240) of:
Magnolia Vault: The Velvet Alibi (05_savannah_katherine_double_life).

Season 4 Act III: The Old Scheldt Customs Vault & The Tri-Port Reckoning.
Resumes deterministically from the verified Chunk 16 Season 4 Act II checkpoint
(beat_count == 224) via RPGStateEngine.load_checkpoint(OUT_DIR) (auto-rebuilding via
build_chunk_16.py if beat_count != 224 for 100% reproducibility), advances 16 sequential
HBO-grade beats (Beats 225-240) with strictly monotonic ISO timestamps from Tuesday
Jan 12, 2027 7:30 PM CET into Saturday Jan 16, 2027 11:15 AM CET across Rotterdam,
Antwerp (Centraal, Felixpakhuis Dock Archive, Scheldt Guildhouse, Old Town Inn, Berth
Seven Quay, Old Scheldt Customs Vault), Charleston, Savannah, New Orleans, and Lake
Geneva, validates every beat with 0 errors, 0 warnings, 0 em-dashes, and 0 en-dashes,
keeps zero innocent mortals compelled across all 240 beats, plants and cleanly resolves
trg_s4_vermeulen_scheldt_manifest_echo on culpable 290-year-old immortal Cornelis
Vermeulen, plants two new Season 4 Act III conditional triggers
(trg_s4_antwerp_1791_safe_conduct_bond_escrow and
trg_s4_triport_1791_charleston_restitution_convergence) feeding directly into the Tue
Jan 19 noon CET Season 4 Finale (Chunk 18), exports chunk_17_beats.jsonl, saves
cumulative world_state.json and beats.jsonl (240 beats), and exports
FULL_SCREENPLAY.fountain, benchmark_qa.jsonl, and chunk_18_handoff.md.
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


def _build_beats_225_to_228() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 225-228: Veerhaven parlor argument with Celeste over risking Paris
    for Antwerp; earned unmasked night before the southbound rail fading into dawn;
    confrontation with censured Sebastian Rochefort beneath Antwerp Centraal's dome; and
    uncompelled Archivist Mevrouw Lieve Peeters opening Antwerp's 1791 Berth Seven Roll."""

    # =========================================================================
    # BEAT 225: Veerhaven Canal Inn Parlor - The Scheldt Telegraph on Oak
    # =========================================================================
    move_225 = (
        "Advancing forty-five minutes from our winter balcony into our lamplit Veerhaven Canal "
        "Inn parlor at Tuesday 7:30 PM CET (1:30 PM EST), I spread wholly uncompelled Hendrikus "
        "de Groot's private 1791 De Schelde docking log and overnight Belgian telegraph flat "
        "beside Camille's Delfshaven ironwork rubbing and Helena's live Savannah speaker. Keeping "
        "my Beat 59 scarred left palm resting calmly on oak as Celeste bristles over risking her "
        "newly freed 1919 Paris bank inside Sebastian Rochefort's home city, I ask Helena and "
        "Camille straight whether the 1791 Berth Seven unloading entry matches Savannah's foundry "
        "deeds before we book dawn rail south to Antwerp."
    )

    beat_225_script = (
        "INT. VEERHAVEN CANAL INN PARLOR - ROTTERDAM - EVENING (TUESDAY, JAN 12, 2027 - 7:30 PM CET / 1:30 PM EST)\n\n"
        "Brass lamplight pools across De Groot's salt-spotted 1791 logbook and the folded Belgian "
        "telegraph beside Helena's glowing Savannah speaker. Celeste drops her wool coat hard onto "
        "a chair back, her un-signeted Beat 120 lapel sharp in the warm light. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            25,
            {
                "location": "rotterdam_veerhaven_inn_parlor",
                "emotional": "razor_sharp_appellate_readiness -> bristling_parisian_self_defense",
                "knowledge_gained": "de_groot_log_places_de_schelde_cargo_in_antwerp_berth_seven_vault",
            },
            "Celeste balked sharply at risking her 36-hour-free 1919 Paris bank inside Sebastian Rochefort's home city",
        )
        + "\n\nCELESTE\n"
        "Stop packing travel satchels for ten seconds and hear plain French sense, both of you! "
        "Thirty-six hours ago my 1919 Paris Merchant Bank finally shook off Dutch admiralty wax "
        "while my Beat One-Twenty censure stays nailed to Geneva's wall. Now an angry Dutch vault "
        "keeper tosses a damp diary off a canal bank naming Antwerp's Old Scheldt Customs Vault, "
        "and you want me boarding a dawn train straight into Sebastian Rochefort's backyard to "
        "chase a two-hundred-thirty-six-year-old Dover souvenir you two signed before you even "
        "liked each other?!\n\n"
        "GABRIEL\n"
        "Careful, Celeste. That Dover souvenir sits bolted straight onto half of Clarisse Bouchard's "
        "Savannah foundry deeds AND Vienna's North Sea Appellate Seat petition. If Alois Gruber and "
        "Rochefort spirit Chest ANT-1791-07 out of Antwerp Thursday morning at ten sharp, your "
        "precious Paris bank wakes up next Tuesday staring down a joint Vienna-Rotterdam appellate "
        "bench.\n\n"
        "HELENA (V.O.)\n"
        "Hold the fireworks in Rotterdam and listen to Whitaker Archive! Frau Ingrid Steiner and "
        "Doctor Beauchamp just cross-checked De Groot's Berth Seven unloading date against our "
        "1790 Savannah ballast rolls. Sister brigantine De Schelde really did offload Clarisse's "
        "second foundry deed packet at Antwerp Berth Seven in April 1791! "
        + sc(
            "W",
            "object",
            "obj_1791_deschelde_docking_log",
            50,
            {
                "spatial_location": "katarina_veerhaven_parlor_table",
                "physical_condition": "authenticated_by_whitaker_and_gulf_records_naming_antwerp_berth_seven_chest_ant_1791_07",
                "ownership_possession": "delivered_autonomously_by_uncompelled_hendrikus_de_groot",
            },
            "Whitaker Archive and Camille's records corroborated De Groot's 1791 Antwerp Berth Seven entry",
        )
        + "\n\nCAMILLE (V.O.)\n"
        "And my grandfather's New Orleans ironwork ledger lists a four-notch sister stamp marked "
        "Scheldt Berth Seven! That is not a trap invented by De Groot; that is the missing half "
        "of Clarisse's 1791 discharge! Plus remember who already lives in Antwerp and hates "
        "Sebastian Rochefort's guts since Savannah: former Chief Notary Pieter De Vries!\n\n"
        "BEATRICE (V.O.)\n"
        "Thirty-eight hours and thirty minutes until Thursday morning's ten o'clock transfer in "
        "Antwerp, Katarina. Zero innocent Belgian mortals touched, zero breached sanctuaries, and "
        "keep our Savannah wire live the instant your boots hit Flemish stone.\n\n"
        "Celeste exhales crisp and dry, snatching three train timetable cards off the console and "
        "tapping her un-signeted wrist once. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "rotterdam_veerhaven_inn_parlor",
                "emotional": "deeply_anchored_1791_reconciled_devotion -> taut_antwerp_intercept_focus",
                "knowledge_gained": "antwerp_chest_ant_1791_07_holds_clarisse_foundry_deeds_and_joint_1791_bond",
            },
            "Gabriel locked onto Antwerp Berth Seven's 38-hour countdown beside Katarina and Celeste",
        )
        + "\n\nCELESTE\n"
        "Fine. First southbound Intercity leaves Rotterdam Centraal at eight-fifteen tomorrow "
        "morning, putting us inside Antwerp Centraal by ten-fifty. Pieter De Vries will probably "
        "slam his guild door in your face after Savannah, Katarina, yet he still hates Austrian "
        "wax more than he resents you. Sleep while you can; Thursday morning comes fast."
    )

    beat_225 = {
        "turn_metadata": {
            "beat_id": 225,
            "scene_title": "The Scheldt Telegraph on Oak",
            "location_id": "rotterdam_veerhaven_inn_parlor",
            "in_world_timestamp": "2027-01-12T18:30:00Z",
            "in_world_day_label": "Tuesday, Jan 12, 2027 - 7:30 PM CET / 1:30 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "45 minutes",
            "calendar_check": "Advances monotonically +45m from Beat 224 (2027-01-12T17:45:00Z -> 2027-01-12T18:30:00Z, Tue Jan 12, 7:30 PM CET / 1:30 PM EST).",
            "why_cut_here": "Turns Beat 224's balcony cliffhanger directly into Season 4 Act III's concrete 38.5-hour race to Antwerp's Old Scheldt Customs Vault while letting Celeste express genuine, earned self-protective friction rather than meek compliance.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel want Celeste's parliamentary backing and Savannah's archival verification to intercept Antwerp's Thursday vault transfer; Celeste wants proof they are not gambling her newly freed 1919 Paris bank on a sentimental Dover ghost.",
                    "what_if_they_fail": "Gruber and Rochefort remove Chest ANT-1791-07 from Antwerp Thursday morning, sealing Vienna's Joint North Sea Appellate Seat by Jan 19.",
                    "why_now": "Only 38.5 hours remain until Thursday 10:00 AM CET, and the first southbound express to Antwerp departs tomorrow at 8:15 AM.",
                },
                "value_charge_flip": "antwerp_lead_uncertainty: contested -> corroborated_38h_sprint",
                "active_opposition_and_clock": "38.5h to Thu Jan 14 10:00 AM CET Antwerp closed-door transfer; 163.5h to Tue Jan 19 noon CET Appellate Seat & Charleston Marine Safety Fund gavel.",
                "someone_behaves_badly": "Celeste snaps acidly at Katarina and Gabriel, dismissing their March 1791 Dover bond as a sentimental souvenir endangering her 36-hour-free Paris bank.",
            },
            "core_problem": "IS: Celeste just rescued her 1919 Paris bank and resents walking straight into Sebastian Rochefort's Antwerp stronghold; SHOULD: Corroborating De Groot's log across Savannah and New Orleans proves Antwerp is the only path to stop Gruber's Appellate Seat.",
            "pressure_and_dilemma": "Stay cautious in Rotterdam and lose Antwerp's vault before Thursday noon, or step openly into Rochefort's home port under zero-mortal-compulsion rules.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "The 90-day North Sea audit now focuses squarely on Antwerp Berth Seven Chest #ANT-1791-07.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Harriet Hollis's merged Charleston Marine Safety Fund treble-interest claim rides directly on proving De Schelde's 1791 discharge.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Preserves Katarina and Gabriel's joint European safe-conduct across the Dutch-Belgian border while barring innocent mortal compulsion.",
                },
                {
                    "trigger_id": "trg_s4_deschelde_1791_appellate_seat_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_willem_van_dijk", "npc_alois_gruber"],
                    "interaction_or_collision": "163.5 hours remain to Tue Jan 19 noon CET; Gruber and Rochefort's Thursday Antwerp transfer is designed to bury De Schelde's proof five days early.",
                },
            ],
            "who_knows_what": {
                "npc_celeste": {
                    "knows": [
                        "Whitaker Archive and Camille corroborated De Groot's 1791 Antwerp Berth Seven entry",
                        "Pieter De Vries sits uncompelled in Antwerp since Savannah Beat 155",
                    ],
                    "falsely_believes": ["Pieter De Vries will probably slam his guild door on Katarina on sight"],
                    "hides": ["Lingering fear that another European trap could re-attach her 1919 Paris bank while her Beat 120 censure stays active"],
                    "must_not_know": ["That Sebastian Rochefort already expects their morning train at Antwerp Centraal"],
                    "nested_tom": ["Celeste thinks Gabriel underestimates how dangerous Rochefort is on Flemish soil"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Chest #ANT-1791-07 holds Clarisse's missing foundry deeds and his joint 1791 bond with Katarina",
                        "First Intercity south to Antwerp leaves at 8:15 AM CET tomorrow",
                    ],
                    "falsely_believes": ["They will reach Antwerp's archives ahead of Rochefort's notice"],
                    "hides": ["Quiet protective edge watching Celeste needle Katarina over 1791 Dover"],
                    "must_not_know": ["What specific Imperial customs clause Gruber intends to read off their 1791 bond"],
                },
                "npc_helena": {
                    "knows": [
                        "Frau Ingrid Steiner and Margot verified De Schelde's April 1791 Antwerp landing against Whitaker rolls",
                        "Katarina, Gabriel, and Celeste leave for Antwerp tomorrow morning",
                    ],
                    "falsely_believes": ["Antwerp's municipal archives will be straightforward once they present Camille's rubbing"],
                    "hides": ["Quiet worry that Antwerp brings Katarina back face-to-face with both Alois Gruber and Sebastian Rochefort"],
                    "must_not_know": ["That Frau Ingrid Steiner will uncover a matching three-petal Flemish brass mark inside Whitaker's 1790 spine tomorrow"],
                },
            },
            "cause_and_effect": "Beat 224 saw uncompelled De Groot toss his 1791 De Schelde log and Antwerp telegraph onto Veerhaven balcony -> Because Whitaker Archive and Camille corroborate Berth Seven while Celeste reluctantly commits her parliamentary standing -> All three lock onto tomorrow's 8:15 AM southbound train to Antwerp.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Cheerfully agree to follow Katarina into Antwerp like a loyal sidekick.",
                    "original_chosen_reaction": "Snap sharply at both of them over gambling her 36-hour-free Paris bank on a 1791 Dover ghost, then pivot only when hard archival math proves Antwerp controls Geneva's appellate bench.",
                    "new_light_reframe": "Preserves Celeste's four-century prickly independence and self-interest.",
                    "voice_fingerprint_check": "Acidic, banking-sharp Parisian cadence grounded in real risk.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Apologize defensively for 1791 Dover.",
                    "original_chosen_reaction": "Cut straight past Celeste's jab to the hard institutional math linking Chest ANT-1791-07 to Paris's survival.",
                    "new_light_reframe": "Shows Gabriel's mature, unruffled strategic parity.",
                    "voice_fingerprint_check": "Dry, grounded, unsentimental precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Razor strategic adrenaline tempered by grounded calm under her sole legal name.",
                    "whole_life_pressure": "Packing warm Flemish wool and double-checking Camille's rubbing before an 8:15 AM train.",
                    "sensory_perceptions": {
                        "sight": "Salt-spotted 1791 iron-gall handwriting glowing under brass lamplight beside Camille's rubbing.",
                        "hearing": "Celeste's sharp heels on timber boards and Helena's clear Georgia voice over the wire.",
                        "touch_and_kinesthetics": "Beat 59 silver palm cool on waxed oak; Beat 182 healed forearm steady beneath dark wool.",
                        "smell": "Wet wool, old paper, canal mist.",
                        "taste": "Dry winter tea.",
                    },
                    "triggered_memories": ["Crossing Channel sleet off Dover in March 1791 without trusting anyone on deck."],
                    "emotions": {
                        "surface_emotion": "composed_tactical_resolve",
                        "hidden_underlying_emotion": "fierce_determination_to_protect_both_savannah_and_paris",
                    },
                    "needs": ["Keep Celeste aligned without manipulating her", "Reach Antwerp before Thursday 10:00 AM CET"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Protective steadiness refusing to let Celeste rattle their hard-won 1791 honesty.",
                    "whole_life_pressure": "Checking Marcel's German-silver folding loupe and ensuring his passport rides dry in his breast pocket.",
                    "sensory_perceptions": {
                        "sight": "Celeste slapping train timetables onto oak beside De Groot's brass-clipped log.",
                        "hearing": "Camille naming Pieter De Vries across the transatlantic static.",
                        "touch_and_kinesthetics": "Closed Beat 1 silver pocket watch solid against his ribs.",
                        "smell": "Coal smoke from Maas barges and damp cashmere.",
                        "taste": "Bitter Dutch coffee.",
                    },
                    "triggered_memories": ["Watching Pieter De Vries snap clear-headed in Savannah in Beat 155 after Lukas read his mother's notebook."],
                    "emotions": {
                        "surface_emotion": "dry_steady_focus",
                        "hidden_underlying_emotion": "quiet_pride_walking_into_antwerp_beside_katarina_unbarred",
                    },
                    "needs": ["Keep Katarina's flank clear tomorrow", "Test whether Pieter De Vries values Scheldt honor over Rochefort"],
                    "intentions": "Confirm their 8:15 AM rail departure and give Katarina one quiet night before Antwerp's storm hits.",
                    "internal_monologue": "Celeste is right to snap; Antwerp is Rochefort's chessboard, not ours. Still, we have De Groot's ink, Camille's stamp, and zero border bars left on my name. Let us see how Sebastian likes company on his own quay.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four-century Parisian caution flaring now that her 1919 bank is finally safe again.",
                    "whole_life_pressure": "Her Paris bank trustees expect a 9:00 AM Wednesday liquidity sign-off while she rides south on a Belgian train.",
                    "sensory_perceptions": {
                        "sight": "Three southbound Intercity timetable cards crisp beneath brass lamplight.",
                        "hearing": "Helena confirming De Schelde's April 1791 Antwerp Berth Seven discharge.",
                        "touch_and_kinesthetics": "Un-signeted Beat 120 lapel rubbing cold against her wrist.",
                        "smell": "Old harbor ink and wet wool.",
                        "taste": "Sharp Parisian impatience.",
                    },
                    "triggered_memories": ["Pieter De Vries glaring at Sebastian Rochefort's hidden Zurich ribbon inside Savannah's Exchange."],
                    "emotions": {
                        "surface_emotion": "acidic_pragmatic_annoyance",
                        "hidden_underlying_emotion": "reluctant_respect_for_savannahs_archival_precision",
                    },
                    "needs": ["Keep her 1919 Paris bank shielded while stopping Gruber's Appellate Seat"],
                    "intentions": "Book three first-class seats on the 8:15 AM Antwerp train and wire her Paris trustees before midnight.",
                    "internal_monologue": "Thirty-six hours of clean Paris air and already they drag me into Sebastian Rochefort's damp Flemish backyard. Worse, Gabriel's math is right: if Gruber steals that Berth Seven chest Thursday, Paris bleeds Tuesday anyway.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sebastian_rochefort",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cold, wounded Flemish vengeance simmering under Beat 187's public Geneva censure.",
                    "whole_life_pressure": "Coordinating customs lockouts across Antwerp's Old Scheldt Vault before Alois Gruber's Vienna coach arrives at dawn.",
                    "sensory_perceptions": {
                        "sight": "Rain streaking Antwerp's Scheldt warehouse windows.",
                        "hearing": "Rotterdam railway informant reporting three morning tickets booked to Antwerp Centraal.",
                        "touch_and_kinesthetics": "Heavy gold cufflinks tight at his wrists.",
                        "smell": "Wet slate and Belgian tobacco.",
                        "taste": "Cold claret.",
                    },
                    "triggered_memories": ["Being stripped of Provisional Co-Chair standing on Lake Geneva's camera in Beat 187."],
                    "emotions": {
                        "surface_emotion": "iced_anticipation",
                        "hidden_underlying_emotion": "burning_desire_to_humiliate_katarina_and_celeste_on_home_ground",
                    },
                    "needs": ["Intercept Katarina, Gabriel, and Celeste openly at Antwerp Centraal tomorrow morning"],
                    "intentions": "Meet the 10:50 AM train at Antwerp Centraal with two customs notaries to establish Belgian legal dominance early.",
                    "internal_monologue": "They took the bait off De Groot's balcony faster than I expected. Let them step off the 10:50 express thinking Antwerp bends like Savannah brick.",
                    "offscreen_activity": "Confirms Katarina, Gabriel, and Celeste's morning train booking through a Rotterdam rail clerk and briefs two Antwerp customs notaries for 10:50 AM at Antwerp Centraal.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_225_script},
        "player_handoff": {
            "active_dilemma": "With 38.5 hours until Gruber and Rochefort's Thursday closed-door vault transfer in Antwerp, Celeste has reluctantly committed to tomorrow's 8:15 AM train while her sting over March 1791 Dover still hangs in the lamplit room.",
            "prompt": "How do you close the night beside Gabriel inside Veerhaven Canal Inn before boarding the first morning train south to Antwerp?",
        },
    }

    # =========================================================================
    # BEAT 226: Veerhaven Canal Inn Parlor - Before the Southbound Rail
    # (50% non-graphic soft-erotic adult prose / 50% crisp HBO fade-to-black)
    # =========================================================================
    move_226 = (
        "Advancing three hours and ten minutes to Tuesday night at 10:40 PM CET inside our quiet, "
        "candlelit Veerhaven Canal Inn parlor after Celeste retires down the corridor to wire her "
        "Paris trustees, I lay De Groot's brass-clipped 1791 log neatly beside Gabriel's closed "
        "Beat 1 silver pocket watch and our two unmasked passports. Turning straight into Gabriel's "
        "arms without letting Celeste's jab about 1791 Dover or Antwerp's 38-hour clock put a "
        "single wall between us, I guide his warm hands beneath my silk collar as slow kisses trace "
        "jaw, throat, collarbone, and parted lips in quiet shared breath and equal parity, before "
        "fading cleanly to black straight into Wednesday morning at 7:15 AM CET as Celeste raps "
        "briskly on our oak door carrying steaming Dutch coffee and three Antwerp express tickets."
    )

    beat_226_script = (
        "INT. VEERHAVEN CANAL INN PARLOR - ROTTERDAM - NIGHT (TUESDAY, JAN 12, 2027 - 10:40 PM CET)\n\n"
        "Low beeswax light warms frosted canal glass beside Gabriel's closed silver pocket watch "
        "and De Groot's brass-clipped 1791 log. Gabriel eases dark wool off Katarina's shoulders, "
        "warm palms framing her face as his thumb brushes softly beneath her ear. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "rotterdam_veerhaven_inn_parlor",
                "emotional": "taut_antwerp_intercept_focus -> deeply_tender_unmasked_resolve",
                "social_relational": "unshaken_equal_intimacy_ahead_of_antwerp_crossing",
            },
            "Gabriel met Katarina in unhurried consenting closeness before their morning departure for Antwerp",
        )
        + "\n\nGABRIEL\n"
        "Let Celeste grumble down the hall about 1791 souvenirs, Katarina. Back off Dover we "
        "barely trusted each other to hold a lantern straight, and tonight our real names sit "
        "side by side on oak with zero European iron left between us.\n"
        "Leave Sebastian Rochefort and Antwerp outside that bolted door until seven o'clock, love. "
        "Come flush into my reach while the candle burns steady. Let my lips linger warm along "
        "your jaw and down the soft line of your throat, kissing slowly across the hollow above "
        "your collarbone while my palms glide warm along your waist, hips, and back beneath dark "
        "silk. Easy across your Beat One-Nineteen left ribs and your healed Bayou forearm; feel "
        "how quiet and steady your breath runs against my parted lips when every mask is gone.\n\n"
        "Katarina rests her Beat 59 scarred left palm warm across his chest over his permanent "
        "silver rib line as unhurried kisses and gentle caresses deepen in golden candlelight. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "rotterdam_veerhaven_inn_parlor",
                "emotional": "electric_antwerp_act_2_curtain_resolve -> centered_unarmored_closeness_before_antwerp",
            },
            "Katarina met Gabriel in unguarded adult parity before fading cleanly into Antwerp departure dawn",
        )
        + "\n\nGABRIEL\n"
        "No fire escapes on the Maas, no shadows left from Dover. Stay warm right here against "
        "me until morning calls the southward train.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. VEERHAVEN CANAL INN PARLOR - ROTTERDAM - MORNING (WEDNESDAY, JAN 13, 2027 - 7:15 AM CET / 1:15 AM EST)\n\n"
        "Gray winter dawn stripes steaming black coffee mugs as Celeste steps briskly inside "
        "setting three crisp southbound rail tickets beside a fresh Geneva telegraph slip. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            25,
            {
                "location": "rotterdam_veerhaven_inn_parlor",
                "emotional": "bristling_parisian_self_defense -> crisp_dawn_operational_readiness",
                "knowledge_gained": "alois_gruber_diplomatic_coach_crossed_into_belgium_at_dawn",
            },
            "Celeste delivered southbound Antwerp tickets and Sternberg's dawn confirmation of Gruber's Belgian border crossing",
        )
        + "\n\nCELESTE\n"
        "Drink hot and skip breakfast rolls, you two; train boards Track Four in sixty minutes! "
        "My Paris bank trustees cleared their nine o'clock solvency vote untouched, and Grafin "
        "Mathilde von Sternberg just wired from Vienna: Director Alois Gruber's black diplomatic "
        "coach cleared the Belgian border at five-thirty this morning heading straight for "
        "Antwerp's Old Scheldt Vault! Bring Camille's rubbing, De Groot's log, and your sharpest "
        "nerve; Vienna is already on Flemish cobbles.\n\n"
        "GABRIEL\n"
        "Good. Gruber crossing Belgium before dawn tells us Berth Seven really does hold what "
        "De Groot swore. Give us five minutes to pull on wool and lock these tubes dry, Celeste; "
        "Track Four will not leave without us."
    )

    beat_226 = {
        "turn_metadata": {
            "beat_id": 226,
            "scene_title": "Before the Southbound Rail",
            "location_id": "rotterdam_veerhaven_inn_parlor",
            "in_world_timestamp": "2027-01-13T06:15:00Z",
            "in_world_day_label": "Wednesday, Jan 13, 2027 - 7:15 AM CET / 1:15 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 45 minutes",
            "calendar_check": "Advances monotonically +11h45m across Tue Jan 12 night (10:40 PM CET) -> FADE OUT/IN -> Wed Jan 13 morning (7:15 AM CET / 2027-01-13T06:15:00Z).",
            "why_cut_here": "Delivers Season 4 Act III's first earned 50% non-graphic soft-erotic sensual prose / 50% crisp HBO fade-to-black sequence before cutting directly into Gruber's Belgian border crossing alarm.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel want one unhurried, unmasked night of chosen closeness before entering Antwerp's shark tank; Celeste wants them on Track Four in sixty minutes now that Alois Gruber crossed into Belgium.",
                    "what_if_they_fail": "Missing the 8:15 AM express surrenders Antwerp's archives and Pieter De Vries to Gruber and Rochefort all Wednesday.",
                    "why_now": "Alois Gruber's diplomatic coach crossed into Belgium at 5:30 AM CET, compressing the 48-hour race.",
                },
                "value_charge_flip": "hearth_stillness: + -> sharp_belgian_countdown",
                "active_opposition_and_clock": "Director Alois Gruber just entered Belgium; 26h 45m remain until Thursday 10:00 AM CET Old Scheldt Vault transfer.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Chosen domestic parity and skin warmth hold steady against four centuries of survivalist habits, YET Alois Gruber is already on Belgian roads ahead of them; SHOULD: Carry that grounded trust straight onto Track Four without reverting to velvet secrets.",
            "pressure_and_dilemma": "Step out of morning warmth into an adversarial European port where both Alois Gruber and censured Sebastian Rochefort are waiting.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Gruber's Belgian entry signals direct Vienna-Antwerp alignment on the 1790-1791 salvage audit.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Harriet Hollis's Charleston Marine Safety Fund rests cleanly linked to Jan 19 with zero mortals compelled.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Celeste's 1919 Paris bank cleared morning solvency unencumbered (Beat 120 censure intact) while safe-conduct covers Katarina and Gabriel's rail crossing.",
                },
                {
                    "trigger_id": "trg_s4_deschelde_1791_appellate_seat_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_willem_van_dijk", "npc_alois_gruber"],
                    "interaction_or_collision": "151 hours remain to Tue Jan 19 noon CET; Antwerp's Thursday morning transfer is now under 27 hours away.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Alois Gruber crossed the Belgian border at 5:30 AM CET",
                        "Celeste's Paris bank cleared solvency untouched",
                    ],
                    "falsely_believes": ["Gruber will stay hidden inside the customs vault until Thursday morning"],
                    "hides": ["Quiet resolve to keep Katarina off any solo gambit once Gruber is in the same city"],
                    "must_not_know": ["That Sebastian Rochefort will meet their train directly at Antwerp Centraal"],
                },
                "npc_celeste": {
                    "knows": [
                        "Her Paris bank trustees confirmed clean solvency this morning",
                        "Mathilde von Sternberg tracked Gruber's coach into Belgium at 5:30 AM",
                    ],
                    "falsely_believes": ["They have a quiet morning in Antwerp before encountering Rochefort"],
                    "hides": ["Dry amusement seeing Katarina and Gabriel visibly settled before a European storm"],
                    "must_not_know": ["That Rochefort has already stationed two customs notaries at Antwerp Centraal"],
                },
            },
            "cause_and_effect": "Beat 225 locked in the 8:15 AM southbound rail -> Because Katarina and Gabriel spend the night unmasked while Sternberg tracks Gruber into Belgium -> All three race for Track Four knowing Vienna's Director is already on Antwerp soil.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Brood melodramatically over Dover 1791.",
                    "original_chosen_reaction": "Reframe Dover warmly as proof they kept circling back to equal ground, honoring every scar without armor.",
                    "new_light_reframe": "Anchors sensual intimacy in shared earned history rather than hollow thrill.",
                    "voice_fingerprint_check": "Unhurried, steady, tactile lowcountry-European warmth.",
                },
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Tease them coyly about their night.",
                    "original_chosen_reaction": "Skip personal banter entirely and slap Track Four tickets beside Sternberg's dawn wire on Gruber.",
                    "new_light_reframe": "Keeps HBO pacing crisp across the fade-in.",
                    "voice_fingerprint_check": "Brisk, impatient Parisian diplomat.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep grounded stillness beside Gabriel shifting seamlessly into sharp dawn readiness.",
                    "whole_life_pressure": "Sixty minutes to clear Veerhaven Inn and catch the 8:15 AM Antwerp Intercity.",
                    "sensory_perceptions": {
                        "sight": "Beeswax glow softening frost glass at night, replaced by gray dawn across steaming black coffee.",
                        "hearing": "Canal bells at night; Celeste's brisk knock at 7:15 AM.",
                        "touch_and_kinesthetics": "Warmth lingering across Beat 59 palm, Beat 119 left ribs, and healed Beat 182 forearm.",
                        "smell": "Beeswax, linen, hot Dutch coffee.",
                        "taste": "Warm dark roast.",
                    },
                    "triggered_memories": ["Morning light across Forsyth Square gallery before flying to Vienna."],
                    "emotions": {
                        "surface_emotion": "steady_grounded_alertness",
                        "hidden_underlying_emotion": "deep_unarmored_belonging_with_gabriel",
                    },
                    "needs": ["Board the 8:15 AM express on time", "Stay ahead of Alois Gruber in Antwerp"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Anchored devotion paired with cool strategic awareness that Gruber is already in Belgium.",
                    "whole_life_pressure": "Grabbing both travel satchels and Marcel's folding loupe before 8:00 AM.",
                    "sensory_perceptions": {
                        "sight": "Three southbound Intercity tickets lying beside Sternberg's Vienna wire.",
                        "hearing": "Celeste counting down sixty minutes to Track Four.",
                        "touch_and_kinesthetics": "Warm linen collar over his Beat 59 silver rib scar.",
                        "smell": "Dark coffee and crisp Dutch morning air.",
                        "taste": "Black roast.",
                    },
                    "triggered_memories": ["Standing on Savannah tarmac in Beat 209 holding two clean boarding passes."],
                    "emotions": {
                        "surface_emotion": "calm_focused_readiness",
                        "hidden_underlying_emotion": "quiet_gratitude_for_zero_masks_between_them",
                    },
                    "needs": ["Keep Katarina and Celeste moving cleanly onto the Antwerp express"],
                    "intentions": "Drain his coffee, lift both satchels, and get them to Track Four fifteen minutes early.",
                    "internal_monologue": "Alois Gruber crossed into Belgium at five-thirty, which means he is taking Berth Seven dead seriously. Good. Neither of us is walking into Antwerp alone anymore.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp relief over Paris's morning solvency vote channeled immediately into brisk tactical speed.",
                    "whole_life_pressure": "Keeping her dry 1791 Paris Stub #NL-1791-09 sealed inside her leather folio in damp Belgian weather.",
                    "sensory_perceptions": {
                        "sight": "Two rumpled coats beside a tidy stack of archival tubes.",
                        "hearing": "Distant Rotterdam streetcar bells below Veerhaven.",
                        "touch_and_kinesthetics": "Cold leather folio strap tight over her glove.",
                        "smell": "Fresh coffee and melted candle wax.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Facing Alois Gruber in Vienna snow knowing he never travels without a counter-clause."],
                    "emotions": {
                        "surface_emotion": "brisk_european_urgency",
                        "hidden_underlying_emotion": "guarded_appreciation_that_katarina_kept_her_word",
                    },
                    "needs": ["Reach Antwerp by 10:50 AM", "Find Antwerp's public municipal roll before Gruber seals everything"],
                    "intentions": "March Katarina and Gabriel straight onto Track Four ahead of rush hour.",
                    "internal_monologue": "Paris cleared solvency clean at nine, and Gruber is already rolling through Belgian fog. Let us see what Antwerp's municipal archives actually hold before Sebastian starts crowing.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_226_script},
        "player_handoff": {
            "active_dilemma": "Alois Gruber's diplomatic coach crossed into Belgium at dawn, putting Vienna on Antwerp cobbles hours ahead of your 8:15 AM southbound train.",
            "prompt": "Board the Antwerp express with Gabriel and Celeste and decide how to handle whoever meets you beneath Antwerp Centraal's dome at 10:50 AM.",
        },
    }

    # =========================================================================
    # BEAT 227: Antwerp Centraal Concourse - Antwerp Centraal and the Censured Banker
    # =========================================================================
    move_227 = (
        "Advancing three hours and thirty-five minutes across our southbound rail crossing from "
        "Rotterdam into Belgium to Wednesday morning, January 13, 2027 at 10:50 AM CET (4:50 AM "
        "EST), I step openly off the international coach under the soaring stone-and-iron dome "
        "of Antwerp Centraal beside Gabriel and censured Celeste carrying zero forged papers. "
        "Halting calmly near the grand marble staircase as censured Sebastian Rochefort steps "
        "into our path flanked by two silent Antwerp customs notaries, I keep my Beat 59 scarred "
        "left palm clearly visible and ask him dryly whether Geneva's Beat 187 censure really "
        "left him reduced to greeting trains."
    )

    beat_227_script = (
        "INT. ANTWERP CENTRAAL RAIL CONCOURSE - MORNING (WEDNESDAY, JAN 13, 2027 - 10:50 AM CET / 4:50 AM EST)\n\n"
        "Winter sun strikes through towering iron vaulting onto Belgian marble stairs. Censured "
        "Sebastian Rochefort stands immaculate in dark Flemish cashmere flanked by two silent "
        "customs notaries, zero mortal commuters within twenty feet. He lifts one gloved hand "
        "holding a blue-ribboned Belgian customs relocation notice. "
        + sc(
            "M",
            "person_or_agent",
            "npc_sebastian_rochefort",
            50,
            {
                "location": "antwerp_centraal_concourse",
                "emotional": "bloodless_flemish_stiffness -> venomous_home_turf_swagger",
                "knowledge_gained": "katarina_gabriel_and_celeste_arrived_openly_on_1050_rotterdam_express",
            },
            "Censured Sebastian Rochefort intercepted Katarina, Gabriel, and Celeste openly beneath Antwerp Centraal's dome",
        )
        + "\n\nROCHEFORT\n"
        "Welcome to Antwerp, Katarina Petrova, Monsieur Gabriel, and Madame Celeste. How touching "
        "to watch two censured European peers greet each other beneath Flemish marble, Celeste! "
        "Your Beat One-Twenty lapel looks terribly drafty without your silver hunter cord, and "
        "do not flatter yourself over Savannah's little December gavel, Katarina. Censure strips "
        "a Geneva chair, not three centuries of Scheldt port charter.\n\n"
        "CELESTE\n"
        "Careful, Sebastian; my Beat One-Twenty censure left my 1919 Paris bank untouched and my "
        "parliamentary floor vote intact, whereas Geneva caught you pocketing eight million "
        "unlisted Zurich francs from Alois Gruber. Still carrying Vienna's briefcase on your own "
        "riverfront?\n\n"
        "Rochefort's polished smile tightens a millimeter as he taps the blue Belgian ribbon "
        "smoothly against his gold cufflink. "
        + sc(
            "W",
            "object",
            "obj_antwerp_relocation_notice",
            50,
            {
                "spatial_location": "rochefort_gloved_hand_antwerp_centraal",
                "physical_condition": "lawful_flemish_habsburg_archival_relocation_notice_for_thursday_10am",
                "ownership_possession": "served_openly_by_sebastian_rochefort",
            },
            "Sebastian Rochefort served formal notice of Thursday 10:00 AM CET's closed-door Antwerp vault relocation",
        )
        + "\n\nROCHEFORT\n"
        "Courtesy service on open Belgian marble, zero sanctuaries crossed, zero mortal minds "
        "touched: tomorrow morning at ten o'clock sharp inside Antwerp's Old Scheldt Customs "
        "Vault, Director Alois Gruber and Antwerp's Port Comptroller execute a wholly lawful "
        "1791 Habsburg-Flemish Archival Relocation moving unindexed colonial chests to neutral "
        "Zurich storage! Notice paragraph three, Gabriel: Antwerp's Old Scheldt Vault is a "
        "closed guild chamber. Unless Savannah produces an active Antwerp Guild Observer Pass "
        "countersigned by a sitting Scheldt notary, your boots stop at the outer iron gate while "
        "our carriage rolls east!\n\n"
        "GABRIEL\n"
        "Good of you to hand us the exact lock you are hiding behind twenty-three hours early, "
        "Sebastian. Funny how every time Alois Gruber books a closed room, somebody in the guild "
        "already remembers how clean daylight smells. Enjoy the morning train fumes; we have "
        "public Antwerp archives to read before lunch.\n\n"
        "Rochefort inclines his head with chilled Belgian hauteur, stepping aside beside his "
        "two notaries as the cathedral clock chimes eleven. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "antwerp_centraal_concourse",
                "emotional": "centered_unarmored_closeness_before_antwerp -> razor_antwerp_tactical_focus",
                "knowledge_gained": "old_scheldt_vault_requires_antwerp_guild_observer_pass_to_enter_thursday_10am",
            },
            "Katarina clocked Rochefort's Guild Observer Pass gatekeeping rule ahead of Thursday 10:00 AM",
        )
        + "\n\nROCHEFORT\n"
        "Try knocking on Pieter De Vries's oak door if you dare, Katarina Petrova! Ask him how "
        "warmly he remembers Savannah's hotel corridor before you beg him for a guild pass! "
        "Tomorrow at ten sharp, outside the iron gate."
    )

    beat_227 = {
        "turn_metadata": {
            "beat_id": 227,
            "scene_title": "Antwerp Centraal and the Censured Banker",
            "location_id": "antwerp_centraal_concourse",
            "in_world_timestamp": "2027-01-13T09:50:00Z",
            "in_world_day_label": "Wednesday, Jan 13, 2027 - 10:50 AM CET / 4:50 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 35 minutes",
            "calendar_check": "Advances monotonically +3h35m from Beat 226 (2027-01-13T06:15:00Z -> 2027-01-13T09:50:00Z, Wed Jan 13, 10:50 AM CET / 4:50 AM EST).",
            "why_cut_here": "Brings censured Sebastian Rochefort back onto center stage on his home turf with a concrete institutional barrier: without an active Antwerp Guild Observer Pass, Katarina, Gabriel, and Celeste are legally locked outside Thursday's Old Scheldt Customs Vault transfer!",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Rochefort wants to bar Katarina, Gabriel, and Celeste legally outside the Old Scheldt Customs Vault tomorrow morning; Katarina wants the exact statutory lock needed to force Geneva's camera inside.",
                    "what_if_they_fail": "Locked behind outer iron gates tomorrow at 10:00 AM, they watch Chest #ANT-1791-07 leave Belgium for Zurich.",
                    "why_now": "Twenty-three hours and ten minutes remain until Thursday 10:00 AM CET.",
                },
                "value_charge_flip": "antwerp_arrival: open -> legally_locked_outside_vault",
                "active_opposition_and_clock": "Censured Sebastian Rochefort + Antwerp's closed-guild statute; 23h 10m to Thu Jan 14 10:00 AM CET relocation.",
                "someone_behaves_badly": "Sebastian Rochefort publicly ambushes them at Antwerp Centraal, mocking Celeste's Beat 120 censure and taunting Katarina over Pieter De Vries's lingering anger from Beat 152.",
            },
            "core_problem": "IS: Rochefort legally bars outsiders from Antwerp's Old Scheldt Customs Vault without a Guild Observer Pass, betting Pieter De Vries hates Katarina too much to sign one; SHOULD: Verify Antwerp's public Felixpakhuis municipal roll first and face Pieter De Vries honestly without compulsion.",
            "pressure_and_dilemma": "Win an uncompelled Flemish notary whom Katarina once bent in Savannah (Beat 152), or stay locked out of the vault tomorrow morning.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Rochefort uses Antwerp's closed guild vault rules to try removing 1791 audit evidence legally to Zurich.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Charleston's merged docket depends directly on Antwerp's Berth Seven proof surviving Thursday.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Safe-conduct protects Katarina and Gabriel openly in Antwerp Centraal; zero mortals touched.",
                },
                {
                    "trigger_id": "trg_s4_deschelde_1791_appellate_seat_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_willem_van_dijk", "npc_alois_gruber"],
                    "interaction_or_collision": "Rochefort's Guild Pass barrier directly threatens the 168-hour Tue Jan 19 Appellate Seat lock.",
                },
            ],
            "who_knows_what": {
                "npc_sebastian_rochefort": {
                    "knows": [
                        "Katarina, Gabriel, and Celeste just arrived openly in Antwerp",
                        "Old Scheldt Vault bars outsiders without a sitting notary's Guild Observer Pass",
                        "Pieter De Vries deeply resented Katarina's Beat 152 Savannah compulsion",
                    ],
                    "falsely_believes": ["Pieter De Vries will refuse Katarina an Antwerp Guild Observer Pass out of pride"],
                    "hides": ["Nervous awareness that Pieter De Vries already lodged an internal guild objection against Gruber's transfer"],
                    "must_not_know": ["That Katarina carries Hendrikus de Groot's private 1791 De Schelde docking log"],
                    "nested_tom": ["Rochefort believes Katarina thinks Antwerp bends to Geneva cameras alone"],
                },
                "npc_gabriel": {
                    "knows": [
                        "They need an Antwerp Guild Observer Pass from a sitting Scheldt notary by tomorrow 10:00 AM",
                        "Rochefort is taunting them with Pieter De Vries's Savannah grudge",
                    ],
                    "falsely_believes": ["Rochefort's two silent notaries are the only officials guarding the vault"],
                    "hides": ["Cool calculation measuring how badly Rochefort still fears Pieter De Vries's guild honesty"],
                    "must_not_know": ["Who holds the physical inner iron key to Chest #ANT-1791-07"],
                },
                "npc_celeste": {
                    "knows": [
                        "Rochefort's relocation notice cites lawful 1791 Habsburg-Flemish archival transfer rules",
                        "They must hit Antwerp's public municipal maritime archive before confronting Pieter De Vries",
                    ],
                    "falsely_believes": ["Pieter De Vries may still be loyal to Rochefort's brokerage"],
                    "hides": ["Stinging irritation at Rochefort mocking her Beat 120 lapel in public"],
                    "must_not_know": ["That Comptroller Cornelis Vermeulen took Gruber's retainer"],
                },
            },
            "cause_and_effect": "Beat 226 put them on the 8:15 AM Antwerp train -> Because Rochefort intercepts them at Antwerp Centraal and serves a closed-guild relocation barrier -> Katarina, Gabriel, and Celeste must secure municipal Berth Seven proof at Felixpakhuis and confront uncompelled Pieter De Vries for a Guild Observer Pass.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_sebastian_rochefort",
                    "obvious_cliche_reaction": "Threaten violence or hire thugs in an alley.",
                    "original_chosen_reaction": "Serve spotless Belgian guild relocation paperwork in broad daylight under Antwerp Centraal's dome and weaponize Katarina's own Beat 152 history with Pieter De Vries.",
                    "new_light_reframe": "Makes Rochefort genuinely formidable again after his Season 3 defeat without breaking Geneva's Exception One.",
                    "voice_fingerprint_check": "Silk-dry Flemish banker weaponizing guild procedure and social sting.",
                },
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Lose her temper over her Beat 120 censure.",
                    "original_chosen_reaction": "Throw Rochefort's eight-million-franc Zurich scandal straight back across the marble without flinching.",
                    "new_light_reframe": "Shows Celeste owning her Beat 120 censure as clean armor.",
                    "voice_fingerprint_check": "Razor-edged Parisian parliamentary repartee.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cold, lucid pleasure reading Rochefort's exact statutory choke point right out of his own mouth.",
                    "whole_life_pressure": "Twenty-three hours to secure both municipal Berth Seven ink and an Antwerp Guild Observer Pass without touching one innocent mortal.",
                    "sensory_perceptions": {
                        "sight": "Soaring glass-and-iron railway dome above Rochefort's blue Belgian customs ribbon.",
                        "hearing": "Echoing Flemish station announcements and the distant chime of eleven.",
                        "touch_and_kinesthetics": "Heavy leather satchel strap balanced cleanly across her wool coat.",
                        "smell": "Cold stone, wet train steel, winter air.",
                        "taste": "Sharp Belgian frost.",
                    },
                    "triggered_memories": ["Pieter De Vries blinking free in Beatrice Moreau's Savannah courtroom in Beat 155."],
                    "emotions": {
                        "surface_emotion": "icy_amused_poise",
                        "hidden_underlying_emotion": "sharp_awareness_that_past_compulsions_carry_real_social_costs",
                    },
                    "needs": ["Verify Antwerp's public 1791 Berth Seven Roll at Felixpakhuis", "Win Pieter De Vries's guild pass honestly"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Protective alertness scanning Rochefort's two silent customs notaries while admiring how little Sebastian rattled Katarina.",
                    "whole_life_pressure": "Hauling two travel valises across wet Antwerp tram cobbles to Old Town Inn before Felixpakhuis breaks for midday.",
                    "sensory_perceptions": {
                        "sight": "Rochefort's immaculate dark cashmere and gold cufflinks gleaming on the marble steps.",
                        "hearing": "Celeste's crisp French parry cutting straight through Rochefort's smugness.",
                        "touch_and_kinesthetics": "Leather handles warm in his grip beside Katarina's shoulder.",
                        "smell": "Station iron and damp Belgian wool.",
                        "taste": "Cool morning air.",
                    },
                    "triggered_memories": ["Bayou St. John cistern rain when Rochefort swung for Helena's lead cylinder."],
                    "emotions": {
                        "surface_emotion": "dry_unbothered_calm",
                        "hidden_underlying_emotion": "sharp_tactical_focus_on_pieter_de_vries",
                    },
                    "needs": ["Drop bags quickly and reach Felixpakhuis Municipal Archive before 1:00 PM"],
                    "intentions": "Guide Katarina and Celeste straight out to the tram toward Old Scheldt Dock Archive.",
                    "internal_monologue": "Rochefort showed up at the station specifically to warn us off Pieter De Vries, which means De Vries is the exact door he is afraid we will open. First Felixpakhuis for municipal ink, then straight to the Guildhouse.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Stung pride over her Beat 120 lapel immediately converted into icy parliamentary focus.",
                    "whole_life_pressure": "Keeping her damp cashmere hem clean across Antwerp tram slush.",
                    "sensory_perceptions": {
                        "sight": "Rochefort retreating calmly with his blue relocation notice.",
                        "hearing": "Eleven strokes from the station clock.",
                        "touch_and_kinesthetics": "Paris folio gripped firm against her ribs.",
                        "smell": "Cold stone and coal smoke.",
                        "taste": "Metallic irritation.",
                    },
                    "triggered_memories": ["Standing on Geneva's floor watching Henrik Lindholm strip Rochefort's chair."],
                    "emotions": {
                        "surface_emotion": "aristocratic_frost",
                        "hidden_underlying_emotion": "burning_determination_to_humiliate_rochefort_again",
                    },
                    "needs": ["Get into Antwerp's municipal archive before lunch", "Obtain a lawful Guild Observer Pass"],
                    "intentions": "Walk straight to the historic docks archive beside Katarina and Gabriel.",
                    "internal_monologue": "Mock my Beat One-Twenty lapel on Antwerp stone, Sebastian? We shall see who stands outside the iron gate tomorrow at ten.",
                },
                {
                    "character_id": "npc_sebastian_rochefort",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Vindictive satisfaction reasserting Flemish legal dominance on home soil.",
                    "whole_life_pressure": "Briefing Director Alois Gruber at noon inside Old Scheldt Customs Vault before Cornelis Vermeulen seals the outer ledger.",
                    "sensory_perceptions": {
                        "sight": "Katarina Petrova's Beat 59 scarred palm resting calm and unhurried in open view.",
                        "hearing": "Gabriel's dry dismissal echoing beneath the station vault.",
                        "touch_and_kinesthetics": "Blue customs ribbon crisp between gloved fingers.",
                        "smell": "Wet marble and winter rain.",
                        "taste": "Cold triumph.",
                    },
                    "triggered_memories": ["Savannah's Exchange courtroom when Lukas Steiner's gray notebook blew his Zurich indemnity wide open."],
                    "emotions": {
                        "surface_emotion": "silky_flemish_hauteur",
                        "hidden_underlying_emotion": "watchful_unease_about_pieter_de_vries",
                    },
                    "needs": ["Keep Vermeulen's inner key locked until Gruber invokes Thursday's relocation"],
                    "intentions": "Return straight to Old Scheldt Customs Vault and verify Comptroller Vermeulen's retainer holds.",
                    "internal_monologue": "She did not even flinch when I named Pieter De Vries. Fine; let her spend Wednesday begging an angry notary while Alois and I lock Berth Seven tight.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_227_script},
        "player_handoff": {
            "active_dilemma": "Sebastian Rochefort just locked Thursday's 10:00 AM vault transfer behind Antwerp's closed-guild rule requiring an active Scheldt Guild Observer Pass, betting Pieter De Vries still resents your Beat 152 Savannah compulsion.",
            "prompt": "Head straight to Antwerp's public Felixpakhuis Maritime Archive to authenticate De Groot's 1791 Berth Seven log cleanly on archival merit before facing Pieter De Vries.",
        },
    }

    # =========================================================================
    # BEAT 228: Antwerp Felixpakhuis Dock Archive - The Felixpakhuis Dock Roll
    # =========================================================================
    move_228 = (
        "Advancing one hour and fifty-five minutes after dropping our travel valises at Antwerp "
        "Old Town Inn to Wednesday midday at 12:45 PM CET (6:45 AM EST), I walk openly under my "
        "sole true legal name beside Gabriel and Celeste into the brick-vaulted public reading "
        "room of Antwerp's Felixpakhuis Old Scheldt Dock Archive. Keeping both hands resting "
        "calmly on the pine counter with zero eye-contact glamour anywhere near an innocent "
        "Belgian archivist, I present Hendrikus de Groot's 1791 De Schelde docking log and "
        "Camille's certified Delfshaven rubbing strictly on archival merit to Senior Archivist "
        "Mevrouw Lieve Peeters, asking what Antwerp's public 1791 Berth Seven Roll records."
    )

    beat_228_script = (
        "INT. ANTWERP FELIXPAKHUIS OLD SCHELDT DOCK ARCHIVE - MIDDAY (WEDNESDAY, JAN 13, 2027 - 12:45 PM CET / 6:45 AM EST)\n\n"
        "High arched warehouse windows spill pale river light over iron columns and cedar map "
        "chests. Wholly uncompelled Senior Archivist Mevrouw Lieve Peeters, fifty-eight in crisp "
        "burgundy wool and brass reading spectacles, ignores Celeste's aristocratic flourish and "
        "leans straight over Camille's four-notch rubbing beside De Groot's 1791 docking log. "
        + sc(
            "M",
            "person_or_agent",
            "npc_lieve_peeters",
            50,
            {
                "location": "antwerp_felixpakhuis_archive",
                "age": 58,
                "role": "uncompelled_antwerp_senior_municipal_maritime_archivist",
                "emotional": "crisp_flemish_skepticism -> fascinated_archival_indignation",
                "knowledge_gained": "de_schelde_berth_seven_1791_unloading_matches_camille_rubbing_and_de_groot_log",
            },
            "Wholly uncompelled Archivist Mevrouw Lieve Peeters authenticated De Schelde's April 1791 Berth Seven discharge on pure archival merit",
        )
        + "\n\nPEETERS\n"
        "Keep your Parisian silk sleeves clear of my ink desk, please, and hold still while I "
        "pull Folio Seven from the 1791 Scheldt Berth Roll. Look right here under the window "
        "glass: April fourth, 1791, sister brigantine De Schelde cleared Berth Seven lawfully "
        "under Municipal Stamp ANT-1791-07! Paid full harbor pilotage, offloaded Clarisse "
        "Bouchard's Savannah foundry deeds AND one sealed Dutch Safe-Conduct Bond into Chest "
        "ANT-1791-07! Zero unpaid salvage lien, zero wreck in Channel fog!\n\n"
        "GABRIEL\n"
        "Public Antwerp municipal ink proving clean discharge in April 1791! Mevrouw Peeters, if "
        "this Berth Seven Roll has sat right here in plain sight for two centuries, why did "
        "Antwerp's Customs Vault claim this morning that Chest ANT-1791-07 is unindexed?\n\n"
        "Lieve Peeters taps a neat iron-gall redaction slash along the bottom margin with dry, "
        "sharp Flemish disapproval. "
        + sc(
            "W",
            "object",
            "obj_antwerp_1791_berth_seven_roll",
            50,
            {
                "spatial_location": "antwerp_felixpakhuis_reading_table",
                "physical_condition": "certified_public_municipal_roll_confirming_de_schelde_april_1791_clean_discharge_ant_1791_07",
                "ownership_possession": "held_in_public_custody_by_uncompelled_mevrouw_lieve_peeters",
            },
            "Mevrouw Peeters authenticated Antwerp's public 1791 Berth Seven Roll proving De Schelde discharged cleanly",
        )
        + "\n\nPEETERS\n"
        "Because in 1792 the Scheldt Port Comptroller suppressed our duplicate counterfoil and "
        "locked the chest inside the private customs chamber! Funny coincidence, look at the "
        "comptroller's 1715 brass motto stamped right into the bottom margin: 'Schelde Tolls Bow "
        "to No Foreign Wax, C. Vermeulen.' Antwerp's current Scheldt Port Comptroller carries "
        "that exact same name and stiff neck! Every Wednesday dusk at six-twenty sharp he walks "
        "deserted Old Scheldt Quay Berth Seven strictly alone to inspect the winter tide sluice; "
        "not a dockworker goes near that icy cobble after six.\n\n"
        "CELESTE\n"
        "Mevrouw Peeters, will you bring a certified municipal copy of Folio Seven into the Old "
        "Scheldt Vault gallery tomorrow morning at ten sharp as an independent public historian? "
        "Zero politics, strictly Antwerp civic truth.\n\n"
        "PEETERS\n"
        "Gladly, provided you hold a valid Guild Observer Pass to get past those pompous customs "
        "guards! Speaking of which, former Scheldt Chief Notary Pieter De Vries works two blocks "
        "south at the Maritime Guildhouse, and he lodged a furious guild protest yesterday "
        "against Sebastian Rochefort hauling Antwerp's 1791 chests off to Zurich! Go speak to "
        "him now before three-fifteen; I will stamp my certified Folio Seven copy while you walk."
    )

    beat_228 = {
        "turn_metadata": {
            "beat_id": 228,
            "scene_title": "The Felixpakhuis Dock Roll",
            "location_id": "antwerp_felixpakhuis_archive",
            "in_world_timestamp": "2027-01-13T11:45:00Z",
            "in_world_day_label": "Wednesday, Jan 13, 2027 - 12:45 PM CET / 6:45 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 55 minutes",
            "calendar_check": "Advances monotonically +1h55m from Beat 227 (2027-01-13T09:50:00Z -> 2027-01-13T11:45:00Z, Wed Jan 13, 12:45 PM CET / 6:45 AM EST).",
            "why_cut_here": "Rewards zero-mortal-compulsion archival craft with three simultaneous breakthroughs: public Antwerp Berth Seven proof (#ANT-1791-07), Comptroller Cornelis Vermeulen's 1715 motto and solitary Wednesday 6:20 PM quay routine, AND news that uncompelled Pieter De Vries already protested Rochefort's transfer!",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina, Gabriel, and Celeste want public Antwerp municipal proof of De Schelde's 1791 landing without touching a mortal mind; Mevrouw Peeters wants genuine historical proof rather than wealthy tourist theatrics.",
                    "what_if_they_fail": "Without certified municipal Folio Seven ink, Antwerp's vault claims stay unchallenged even if they enter the room.",
                    "why_now": "Twenty-one hours remain before Thursday 10:00 AM CET, and Pieter De Vries holds guild hours at 3:15 PM.",
                },
                "value_charge_flip": "antwerp_blindness: - -> verified_municipal_proof_and_two_leads",
                "active_opposition_and_clock": "21h 15m to Thu Jan 14 10:00 AM CET vault relocation; 5h 35m to Vermeulen's solitary 6:20 PM Berth Seven walk.",
                "someone_behaves_badly": "Mevrouw Lieve Peeters brusquely tells Celeste to keep her Parisian silk sleeves off her ink desk before agreeing to testify strictly for civic history.",
            },
            "core_problem": "IS: Public Antwerp ink proves De Schelde discharged cleanly in April 1791, YET entry to tomorrow's vault still depends on uncompelled Pieter De Vries AND opening Chest #ANT-1791-07 depends on culpable Comptroller Cornelis Vermeulen; SHOULD: Win De Vries honestly first, then put open cards on Helena's Savannah wire before approaching Vermeulen at dusk.",
            "pressure_and_dilemma": "Face Pieter De Vries without a single mind-trick while balancing the open-cards oath ahead of 6:20 PM on deserted Berth Seven.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Public municipal stamp #ANT-1791-07 directly undercuts Rotterdam and Antwerp's 1790-1791 unpaid-salvage claim.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Zero innocent mortals compelled in Antwerp; Mevrouw Peeters acts 100% autonomously.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Strict zero-mortal-compulsion covenant upheld completely inside Felixpakhuis Archive.",
                },
                {
                    "trigger_id": "trg_s4_deschelde_1791_appellate_seat_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_willem_van_dijk", "npc_alois_gruber"],
                    "interaction_or_collision": "Municipal Folio Seven confirms De Schelde's clean 1791 Berth Seven landing, bringing the Jan 19 Appellate Seat reversal within reach.",
                },
            ],
            "who_knows_what": {
                "npc_lieve_peeters": {
                    "knows": [
                        "Folio Seven proves De Schelde discharged Clarisse's foundry deeds and a Dutch Safe-Conduct Bond in April 1791",
                        "Pieter De Vries protested Rochefort's Zurich relocation yesterday",
                        "Comptroller Cornelis Vermeulen walks Berth Seven alone at 6:20 PM Wednesdays",
                    ],
                    "falsely_believes": ["The 1791 Dutch Safe-Conduct signatories are eighteenth-century ancestors of her visitors"],
                    "hides": ["Fierce Antwerp civic pride at catching private shipping bankers erasing public harbor rolls"],
                    "must_not_know": ["That Katarina, Gabriel, Celeste, and Vermeulen are centuries-old immortals"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Mevrouw Peeters will certify Folio Seven and attend tomorrow's 10:00 AM gallery voluntarily",
                        "Pieter De Vries already protested Rochefort's transfer at the Scheldt Guildhouse",
                        "Culpable immortal Cornelis Vermeulen walks deserted Berth Seven alone at 6:20 PM tonight",
                    ],
                    "falsely_believes": ["Pieter De Vries may welcome them once he hears they oppose Rochefort"],
                    "hides": ["Quiet vigilance knowing they must wire Helena first before touching Vermeulen"],
                    "must_not_know": ["How coldly Pieter De Vries still resents Katarina's Beat 152 Savannah compulsion"],
                },
                "npc_celeste": {
                    "knows": [
                        "Municipal Folio Seven matches De Groot's log and Camille's rubbing",
                        "They need Pieter De Vries's Guild Observer Pass at 3:15 PM",
                    ],
                    "falsely_believes": ["Mevrouw Peeters's testimony alone will rattle Alois Gruber tomorrow"],
                    "hides": ["Mild indignation at having her Parisian sleeves scolded by an archivist"],
                    "must_not_know": ["That Gruber carries an Article Six reciprocity clause hidden inside the 1791 Safe-Conduct Bond"],
                },
            },
            "cause_and_effect": "Beat 227 left them needing municipal proof and a Guild Observer Pass -> Because uncompelled Mevrouw Peeters matches Camille's rubbing and De Groot's log to Folio Seven while revealing Pieter De Vries's protest and Vermeulen's 6:20 PM quay walk -> They move straight to the Scheldt Maritime Guildhouse to confront Pieter De Vries.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lieve_peeters",
                    "obvious_cliche_reaction": "Gasp in awe and eagerly pledge allegiance to the glamorous visitors.",
                    "original_chosen_reaction": "Snap at Celeste's silk sleeves over her ink table and volunteer strictly because she despises private shipping bankers altering Antwerp civic history.",
                    "new_light_reframe": "Grounds Antwerp's mortal world in crisp, dignified professional craft.",
                    "voice_fingerprint_check": "Tart, no-nonsense Flemish municipal archivist.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet satisfaction seeing honest craft beat velvet shortcuts across yet another European archive.",
                    "whole_life_pressure": "Two and a half hours until 3:15 PM at Pieter De Vries's Guildhouse and five hours until Vermeulen's quay walk.",
                    "sensory_perceptions": {
                        "sight": "Crisp 1791 iron-gall Berth Seven entries glowing beside Camille's charcoal four-notch stamp.",
                        "hearing": "Mevrouw Peeters snapping her brass spectacles shut over Celeste's sleeve.",
                        "touch_and_kinesthetics": "Warm pine reading rail steady under her ungloved fingertips.",
                        "smell": "Aged rag paper, cedar chests, wet harbor brick.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Mevrouw Verhoeven's Delfshaven museum desk matching Camille's rubbing six days ago."],
                    "emotions": {
                        "surface_emotion": "composed_archival_focus",
                        "hidden_underlying_emotion": "quiet_respect_for_fearless_mortal_archivists",
                    },
                    "needs": ["Obtain Pieter De Vries's Guild Observer Pass without compulsion", "Honor Beat 163's open-cards oath before 6:20 PM"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Grounded admiration watching uncompelled archivists dismantle a three-century syndicate wall.",
                    "whole_life_pressure": "Checking the wet slate cobblestones outside toward the Scheldt Guildhouse.",
                    "sensory_perceptions": {
                        "sight": "Redaction slash beside C. Vermeulen's 1715 motto on Folio Seven.",
                        "hearing": "Peeters revealing Pieter De Vries's guild protest against Rochefort.",
                        "touch_and_kinesthetics": "Marcel's folding loupe tucked secure inside his coat pocket.",
                        "smell": "Old vellum and harbor iron.",
                        "taste": "Crisp Antwerp air.",
                    },
                    "triggered_memories": ["Holding Delfshaven's footbridge in Beat 215 so zero mortals came near De Groot."],
                    "emotions": {
                        "surface_emotion": "sharp_strategic_clarity",
                        "hidden_underlying_emotion": "relief_that_de_vries_already_opposed_rochefort",
                    },
                    "needs": ["Face Pieter De Vries honestly at 3:15 PM", "Wire Helena before 6:20 PM"],
                    "intentions": "Walk Katarina and Celeste two blocks south to the Maritime Guildhouse.",
                    "internal_monologue": "Two honest archivists in two countries, zero minds touched. Now let us see whether Pieter De Vries lets his anger at Katarina outweigh his pride in Scheldt law.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Mildly ruffled by Peeters's sleeve remark, instantly outweighed by delight at the Folio Seven match.",
                    "whole_life_pressure": "Making sure Peeters's certified copy reaches Geneva's camera tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Stamp #ANT-1791-07 clear across Flemish rag paper.",
                        "hearing": "Peeters promising to attend tomorrow's 10:00 AM gallery voluntarily.",
                        "touch_and_kinesthetics": "Gloves adjusted cleanly back off the ink counter.",
                        "smell": "Beeswax polish and dry vellum.",
                        "taste": "Crisp satisfaction.",
                    },
                    "triggered_memories": ["Mevrouw Verhoeven dismantling Konrad Weiss on Rotterdam camera."],
                    "emotions": {
                        "surface_emotion": "cool_parisian_triumph",
                        "hidden_underlying_emotion": "curiosity_about_vermeulens_1715_motto",
                    },
                    "needs": ["Secure Pieter De Vries's Guild Observer Pass"],
                    "intentions": "Collect Peeters's certified Folio Seven stamp later today after meeting De Vries.",
                    "internal_monologue": "Scolded over my cuffs by a Flemish archivist, and worth every syllable. Now let us walk into Pieter De Vries's guildhouse and see if he slams oak in our faces.",
                },
                {
                    "character_id": "npc_lieve_peeters",
                    "entity_type": "human",
                    "unconscious_effects": "100% uncompelled civic dedication; genuine historical anger at private customs vaults concealing public 1791 records.",
                    "whole_life_pressure": "Her afternoon municipal cataloging assistant is out sick with flu, leaving her to stamp Folio Seven herself.",
                    "sensory_perceptions": {
                        "sight": "Crisp four-notch Louisiana foundry rubbing matching Antwerp's 1791 iron-gall roll.",
                        "hearing": "Rain ticking against Felixpakhuis warehouse glass.",
                        "touch_and_kinesthetics": "Heavy calfskin ledger spines familiar under her hands.",
                        "smell": "Rag paper, cedar, winter river damp.",
                        "taste": "Warm fennel tea.",
                    },
                    "triggered_memories": ["Her late mentor teaching her in 1994 never to let private port syndicates redact municipal history."],
                    "emotions": {
                        "surface_emotion": "tart_civic_authority",
                        "hidden_underlying_emotion": "quiet_thrill_solving_a_two_century_archival_mystery",
                    },
                    "needs": ["Certify Folio Seven cleanly", "Attend tomorrow's 10:00 AM vault gallery as public historian"],
                    "intentions": "Prepare certified municipal plates of Folio Seven and double-check Berth Seven's brass lintel record.",
                    "internal_monologue": "First Rotterdam's foundry, now Louisiana's ironwork matching our own suppressed 1791 Berth Seven Roll. Let Sebastian Rochefort explain to Antwerp's municipal press why he tried shipping our history to Zurich.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_228_script},
        "player_handoff": {
            "active_dilemma": "Uncompelled Mevrouw Lieve Peeters just authenticated Antwerp's public 1791 Berth Seven Roll (#ANT-1791-07), tipped culpable Comptroller Cornelis Vermeulen's 6:20 PM quay walk, and revealed that uncompelled Pieter De Vries lodged a guild protest against Rochefort.",
            "prompt": "Walk two blocks south to the Scheldt Maritime Guildhouse at 3:15 PM and face wholly uncompelled Pieter De Vries without a single mind-trick to earn an Antwerp Guild Observer Pass.",
        },
    }

    return [
        (move_225, beat_225),
        (move_226, beat_226),
        (move_227, beat_227),
        (move_228, beat_228),
    ]


def _build_beats_229_to_232() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 229-232: Cold, uncompelled clash with Pieter De Vries at Antwerp's
    Scheldt Maritime Guildhouse earning a lawful Guild Observer Pass; Beat 163 open-cards
    Savannah wire where Frau Ingrid Steiner reveals a 1790 spine brass mark; planting
    trg_s4_vermeulen_scheldt_manifest_echo strictly on culpable 290-year-old immortal
    Cornelis Vermeulen on deserted Berth Seven Quay; and meeting Director Alois Gruber
    face-to-face beneath Antwerp's cathedral floodlights on Groenplaats."""

    # =========================================================================
    # BEAT 229: Antwerp Scheldt Maritime Guildhouse - The Uncompelled Notary of the Scheldt
    # =========================================================================
    move_229 = (
        "Advancing two hours and thirty minutes to Wednesday afternoon at 3:15 PM CET (9:15 AM "
        "EST), I step openly under my sole true legal name beside Gabriel and Celeste into the "
        "dark-oak chamber of Antwerp's Scheldt Maritime Guildhouse. Keeping my Beat 59 scarred "
        "left palm clearly resting on the wooden visitor rail and refusing to reach for a single "
        "glamour or velvet apology, I meet wholly uncompelled Chief Notary Pieter De Vries "
        "straight across his blotter, lay Hendrikus de Groot's 1791 log beside Mevrouw Peeters's "
        "Berth Seven citation, and ask on pure Scheldt guild law whether he will let Vienna and "
        "censured Sebastian Rochefort haul Antwerp's 1791 chest off to Zurich behind locked iron."
    )

    beat_229_script = (
        "INT. ANTWERP SCHELDT MARITIME GUILDHOUSE - AFTERNOON (WEDNESDAY, JAN 13, 2027 - 3:15 PM CET / 9:15 AM EST)\n\n"
        "Rain beads high leaded windows overlooking dark oak guild panels. Wholly uncompelled "
        "Chief Notary Pieter De Vries, free since Savannah Beat 155, keeps his spectacles pointed "
        "rigidly at his ledger without offering a chair, a cup, or a handshake. "
        + sc(
            "M",
            "person_or_agent",
            "npc_pieter_de_vries",
            50,
            {
                "location": "antwerp_scheldt_guildhouse",
                "emotional": "chilled_clear_headed_flemish_dismay -> glacial_unforgiving_guild_dignity",
                "knowledge_gained": "gruber_and_rochefort_plan_to_remove_chest_ant_1791_07_to_zurich_tomorrow_10am",
            },
            "Wholly uncompelled Pieter De Vries rejected warm reconciliation yet weighed Antwerp's guild honor against Gruber and Rochefort",
        )
        + "\n\nDE VRIES\n"
        "Keep your hand off my desk rail, Madame Petrova, and spare me Savannah charm. Three "
        "weeks ago in a Georgia hotel corridor you reached straight inside my guild pride and "
        "turned me into a speaking trumpet before Judge Moreau. Yes, you freed me cleanly two "
        "hours later on Lukas Steiner's hemp-bound notebook, and yes, Sebastian Rochefort lied "
        "to my face over eight million Zurich francs. Do not confuse despising Sebastian with "
        "forgiving you.\n\n"
        "GABRIEL\n"
        "Nobody walked up your stairs asking for absolution, Pieter. Look at Hendrikus de Groot's "
        "1791 Rotterdam docking log and Mevrouw Peeters's public Felixpakhuis Folio Seven sitting "
        "on your blotter. Tomorrow at ten sharp, Alois Gruber and censured Sebastian Rochefort "
        "intend to strip Chest ANT-1791-07 out of Antwerp's Old Scheldt Customs Vault and ship "
        "Flemish 1791 deeds straight to Zurich behind closed gates.\n\n"
        "Pieter De Vries lifts De Groot's salt-spotted page two inches into the desk lamp, his "
        "silver spectacles glinting cold as he reads the suppressed 1792 marginal slash. "
        + sc(
            "W",
            "object",
            "obj_antwerp_guild_observer_pass",
            50,
            {
                "spatial_location": "celeste_gloved_hand_antwerp",
                "physical_condition": "wet_ink_sealed_antwerp_guild_observer_pass_authorizing_geneva_camera_and_gallery_entry",
                "ownership_possession": "issued_autonomously_by_uncompelled_pieter_de_vries_to_celeste",
            },
            "Wholly uncompelled Pieter De Vries issued an official Antwerp Guild Observer Pass admitting Celeste, Katarina, Gabriel, and Mevrouw Peeters",
        )
        + "\n\nDE VRIES\n"
        "Scheldt Double-Entry, Zero Unlisted Principals. Two hundred and sixty years I kept "
        "Antwerp's guild books spotless, and Sebastian Rochefort dares sneak Austrian relocation "
        "warrants past my chamber after Geneva censured his name! Madame Celeste, take this "
        "sealed Antwerp Guild Observer Pass straight into your own glove, NOT Katarina's. It "
        "admits you, your Savannah companions, Senior Assessor Lindholm's live Geneva camera, and "
        "Archivist Lieve Peeters past the outer iron gates at ten sharp tomorrow.\n\n"
        "CELESTE\n"
        "A gentleman of real ledger rigor, Pieter. Only tell us one plain fact before we leave "
        "your floorboards: who turns the physical brass bolt on Chest ANT-1791-07 once those "
        "outer gates swing wide?\n\n"
        "DE VRIES\n"
        "Port Comptroller Cornelis Vermeulen, two hundred and ninety years of prickly Flemish "
        "customs ink. He accepted an Austrian storage retainer from Alois Gruber six months ago, "
        "and he will smile straight through my Observer Pass while locking the inner lid shut. "
        "I will attend the gallery myself tomorrow strictly for Antwerp's honor, Katarina "
        "Petrova. Do not mistake that for friendship; clear my floorboards now."
    )

    beat_229 = {
        "turn_metadata": {
            "beat_id": 229,
            "scene_title": "The Uncompelled Notary of the Scheldt",
            "location_id": "antwerp_scheldt_guildhouse",
            "in_world_timestamp": "2027-01-13T14:15:00Z",
            "in_world_day_label": "Wednesday, Jan 13, 2027 - 3:15 PM CET / 9:15 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 30 minutes",
            "calendar_check": "Advances monotonically +2h30m from Beat 228 (2027-01-13T11:45:00Z -> 2027-01-13T14:15:00Z, Wed Jan 13, 3:15 PM CET / 9:15 AM EST).",
            "why_cut_here": "Pays off Beat 155's clean dissolution of Pieter De Vries with sharp, unsentimental HBO friction: he does NOT forgive Katarina for Beat 152, hands the Guild Observer Pass to Celeste instead of Katarina, and confirms Vermeulen took Gruber's retainer.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina, Gabriel, and Celeste want a lawful Antwerp Guild Observer Pass from uncompelled Pieter De Vries; De Vries wants to defend Antwerp's guild honor against Rochefort and Gruber without giving Katarina cheap forgiveness.",
                    "what_if_they_fail": "Without the Guild Observer Pass, tomorrow's 10:00 AM transfer happens behind closed doors out of Geneva's camera view.",
                    "why_now": "Less than 19 hours remain before Thursday 10:00 AM CET, and Vermeulen walks Berth Seven in three hours.",
                },
                "value_charge_flip": "vault_access: locked_out -> lawful_entry_won_with_inner_lock_remaining",
                "active_opposition_and_clock": "18h 45m to Thu Jan 14 10:00 AM CET vault transfer; Comptroller Cornelis Vermeulen sits on Gruber's six-month retainer.",
                "someone_behaves_badly": "Pieter De Vries flatly refuses to shake Katarina's hand, orders her palm off his desk rail, hands the sealed Guild Pass strictly to Celeste instead of Katarina, and tells her never to mistake guild rigor for friendship.",
            },
            "core_problem": "IS: Pieter De Vries breaks Rochefort's outer-gate lock honestly without forgiving Katarina, YET culpable immortal Comptroller Vermeulen still holds the inner iron key on Gruber's retainer; SHOULD: Honor Beat 163's open-cards oath with Savannah first before testing Vermeulen's 1715 pride at 6:20 PM.",
            "pressure_and_dilemma": "Even with lawful gallery admission and Henrik Lindholm's camera, Chest #ANT-1791-07 stays bolted shut unless Vermeulen opens it himself under daylight law.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Uncompelled Pieter De Vries counter-strikes Rochefort's closed-guild lockout using authentic Antwerp double-entry law.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Zero innocent mortals compelled across Antwerp; De Vries acts wholly autonomously.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Maintains clean safe-conduct and zero-mortal-compulsion bounds across Antwerp's guild chamber.",
                },
                {
                    "trigger_id": "trg_s4_deschelde_1791_appellate_seat_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_willem_van_dijk", "npc_alois_gruber"],
                    "interaction_or_collision": "Observer Pass puts Henrik Lindholm's live Geneva camera directly inside Antwerp's Old Scheldt Customs Vault tomorrow morning.",
                },
            ],
            "who_knows_what": {
                "npc_pieter_de_vries": {
                    "knows": [
                        "Hendrikus de Groot's log and Mevrouw Peeters's Folio Seven prove De Schelde discharged cleanly in April 1791",
                        "Comptroller Cornelis Vermeulen took a six-month Austrian storage retainer from Gruber",
                        "His Guild Observer Pass puts Henrik Lindholm's live camera inside Old Scheldt Vault tomorrow at 10:00 AM",
                    ],
                    "falsely_believes": ["Katarina came expecting easy forgiveness after Beat 155"],
                    "hides": ["Grudging respect that she kept her hands open and did not attempt a second compulsion"],
                    "must_not_know": ["That Katarina plans to meet Cornelis Vermeulen alone on Berth Seven Quay at 6:20 PM"],
                    "nested_tom": ["De Vries believes Rochefort thinks his old notary will stay quiet out of embarrassment"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Celeste now holds a valid Antwerp Guild Observer Pass admitting all three plus Mevrouw Peeters and Geneva's camera",
                        "Vermeulen took Gruber's retainer six months ago and holds the inner iron key",
                    ],
                    "falsely_believes": ["Gruber has not yet brought additional 1791 Dover documents from Vienna"],
                    "hides": ["Quiet relief watching Katarina absorb De Vries's cold rebuke without reaching for charm"],
                    "must_not_know": ["What specific Exception One documents Gruber will bring into Antwerp tonight"],
                },
                "npc_celeste": {
                    "knows": [
                        "She holds the wet-ink Antwerp Guild Observer Pass in her own glove",
                        "De Vries will attend tomorrow's vault sitting voluntarily as a Scheldt witness",
                    ],
                    "falsely_believes": ["Vermeulen will be easy to rattle once Henrik Lindholm's camera goes live"],
                    "hides": ["Dry satisfaction that Pieter De Vries trusted her glove over Katarina's"],
                    "must_not_know": ["What Frau Ingrid Steiner just discovered sewn inside Whitaker Archive's 1790 spine"],
                },
            },
            "cause_and_effect": "Beat 228 gave them Folio Seven and pointed them to the Scheldt Guildhouse -> Because Katarina faces uncompelled Pieter De Vries without compulsion or excuses while presenting De Groot's log -> De Vries issues a lawful Guild Observer Pass to Celeste and reveals Vermeulen's Austrian retainer.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_pieter_de_vries",
                    "obvious_cliche_reaction": "Warmly forgive Katarina and become an eager ally.",
                    "original_chosen_reaction": "Stay icy and unforgiving about Beat 152, hand the Guild Pass strictly to Celeste instead of Katarina, and act purely from his fierce 1690 Scheldt double-entry pride.",
                    "new_light_reframe": "Proves psychological compulsion leaves real relational scars even when cleanly dissolved, elevating the story's moral realism.",
                    "voice_fingerprint_check": "Stiff, exacting Flemish notary with clipped guild cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, unsentimental acceptance of Pieter De Vries's earned resentment paired with sharp focus on Vermeulen's inner bolt.",
                    "whole_life_pressure": "Three hours until Vermeulen's 6:20 PM quay walk, with Helena's open-cards wire required first.",
                    "sensory_perceptions": {
                        "sight": "Wet crimson guild wax drying on the Observer Pass inside Celeste's glove.",
                        "hearing": "De Vries's clipped Flemish baritone ordering her palm off his rail.",
                        "touch_and_kinesthetics": "Cold oak rail leaving her Beat 59 scarred palm steady.",
                        "smell": "Beeswax, old oak, damp Antwerp wool.",
                        "taste": "Dry honesty.",
                    },
                    "triggered_memories": ["Marcel saying in Beat 25 that unlocking a cage does not buy instant forgiveness."],
                    "emotions": {
                        "surface_emotion": "cool_unblinking_composure",
                        "hidden_underlying_emotion": "sober_respect_for_de_vriess_boundaries",
                    },
                    "needs": ["Honor Beat 163's open-cards oath with Helena before 6:20 PM", "Crack Vermeulen's inner bolt cleanly"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet pride seeing Katarina take De Vries's blunt truth without a flicker of defensive velvet.",
                    "whole_life_pressure": "Returning to Old Town Inn before 4:40 PM for Savannah's transatlantic wire.",
                    "sensory_perceptions": {
                        "sight": "De Vries refusing Katarina's hand while stamping Celeste's Guild Observer Pass.",
                        "hearing": "Rain drumming steady on leaded Flemish glass.",
                        "touch_and_kinesthetics": "De Groot's log tucked dry inside his wool lapel.",
                        "smell": "Aged parchment and cedar polish.",
                        "taste": "Crisp winter air.",
                    },
                    "triggered_memories": ["Harriet Hollis refusing Katarina's handshake on King Street Wharf while handing Helena her father's tally book."],
                    "emotions": {
                        "surface_emotion": "steady_pragmatic_focus",
                        "hidden_underlying_emotion": "deep_admiration_for_katarinas_earned_restraint",
                    },
                    "needs": ["Wire Helena and Ingrid Steiner at 4:40 PM", "Lock down zero mortals on Berth Seven Quay at 6:20 PM"],
                    "intentions": "Escort Katarina and Celeste straight back to Old Town Inn to open Savannah's live speaker.",
                    "internal_monologue": "Pieter De Vries did not forgive a single second of Savannah, and he still handed us the key past Rochefort's gate because honest ledger law outlasts grudges. Now let us get Helena on the wire.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp aristocratic amusement at receiving the Observer Pass directly while Rochefort's lockout collapses.",
                    "whole_life_pressure": "Notifying Henrik Lindholm's Geneva camera crew immediately so the feed locks in for 10:00 AM tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Antwerp Guild Observer Pass sealed crisp in her leather glove.",
                        "hearing": "De Vries naming Cornelis Vermeulen's six-month Austrian retainer.",
                        "touch_and_kinesthetics": "Heavy linen pass stock crisp against her fingers.",
                        "smell": "Warm sealing wax and oak varnish.",
                        "taste": "Sweet vindication.",
                    },
                    "triggered_memories": ["Rochefort's smug grin beneath Antwerp Centraal's dome four hours ago."],
                    "emotions": {
                        "surface_emotion": "dry_victorious_poise",
                        "hidden_underlying_emotion": "respect_for_pieter_de_vries",
                    },
                    "needs": ["Confirm Geneva camera credentials with Lindholm", "Verify Katarina's written Exception Two card before 6:20 PM"],
                    "intentions": "Step briskly back to Old Town Inn to wire Lake Geneva and Savannah.",
                    "internal_monologue": "Rochefort thought Pieter De Vries would lock us out on pride; instead Pieter handed me the pass and promised to sit in the gallery himself. Enjoy your last quiet evening, Sebastian.",
                },
                {
                    "character_id": "npc_pieter_de_vries",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "100% uncompelled Flemish guild pride; bitter memory of Beat 152 colliding with deeper revulsion at Gruber buying Vermeulen.",
                    "whole_life_pressure": "Drafting his official Scheldt Guild Chamber attendance notice before the 5:00 PM clerk cutoff.",
                    "sensory_perceptions": {
                        "sight": "Katarina stepping back cleanly off his oak rail without arguing or testing his gaze.",
                        "hearing": "Heavy oak guild door closing behind three pairs of winter boots.",
                        "touch_and_kinesthetics": "Brass guild seal still warm in his fingers.",
                        "smell": "Red sealing wax and rainwater.",
                        "taste": "Dry, unsweetened dignity.",
                    },
                    "triggered_memories": ["Lukas Steiner holding his mother's gray Viennese notebook in Savannah while Beatrice struck the bell twice."],
                    "emotions": {
                        "surface_emotion": "stiff_impersonal_rectitude",
                        "hidden_underlying_emotion": "fierce_resolve_to_keep_vienna_out_of_antwerp_vaults",
                    },
                    "needs": ["Notify Antwerp's guild bailiff of tomorrow's live Geneva observer feed", "Inspect the outer lock logs before 10:00 AM"],
                    "intentions": "File his formal gallery attendance writ and pull Antwerp's 1791 chest lid templates tonight.",
                    "internal_monologue": "I owe Katarina Petrova zero warmth. Yet Alois Gruber paying Cornelis Vermeulen to smuggle 1791 Antwerp deeds to Zurich is treason against the Scheldt. Tomorrow morning I sit in that gallery with my own eyes wide open.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_229_script},
        "player_handoff": {
            "active_dilemma": "Uncompelled Pieter De Vries just handed Celeste a lawful Antwerp Guild Observer Pass admitting Geneva's camera tomorrow at 10:00 AM, yet culpable Comptroller Cornelis Vermeulen still guards the inner iron bolt on Gruber's retainer.",
            "prompt": "Return to Antwerp Old Town Inn to open your Savannah-New Orleans wire, honor Beat 163's open-cards oath in wet ink, and prepare for Vermeulen's 6:20 PM walk on deserted Berth Seven Quay.",
        },
    }

    # =========================================================================
    # BEAT 230: Antwerp Old Town Inn Parlor - Open Cards Over the Scheldt
    # =========================================================================
    move_230 = (
        "Advancing one hour and twenty-five minutes to Wednesday late afternoon at 4:40 PM CET "
        "(10:40 AM EST / 9:40 AM CST) inside our lamplit Antwerp Old Town Inn parlor beside "
        "Gabriel and Celeste, I switch our encrypted transatlantic speaker live to Sovereign "
        "Eighth Peer Helena, Magistrate Beatrice Moreau, uncompelled Frau Ingrid Steiner, Dr. "
        "Margot Beauchamp, and Lukas Steiner at Whitaker Archive plus Dr. Camille Bouchard-Dupre "
        "in New Orleans. After hearing what Frau Ingrid Steiner just uncovered sewn inside "
        "Whitaker's 1790 Savannah spine, I honor Helena's Beat 163 open-cards oath in full "
        "daylight: writing my exact Exception Two release phrase in crisp black ink, 'Scheldt "
        "Berth Seven, April 1791, Clean Discharge,' reading every word aloud onto Savannah's "
        "wire, and handing physical custody straight to Gabriel and Celeste before 6:20 PM."
    )

    beat_230_script = (
        "INT. ANTWERP OLD TOWN INN PARLOR - LATE AFTERNOON (WEDNESDAY, JAN 13, 2027 - 4:40 PM CET / 10:40 AM EST / 9:40 AM CST)\n\n"
        "Warm hearth light flickers across Antwerp's tiled stove beside Pieter De Vries's Guild "
        "Observer Pass and Katarina's fresh black-ink Exception Two card. Across the glowing "
        "transatlantic speaker, crisp Georgia morning sun frames Whitaker Archive's binding bench. "
        + sc(
            "M",
            "person_or_agent",
            "npc_ingrid_steiner",
            50,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "focused_viennese_craft_pride -> sharp_archival_breakthrough",
                "knowledge_gained": "whitaker_1790_savannah_spine_hides_three_petal_flemish_brass_rubbing_matching_berth_seven",
            },
            "Uncompelled Frau Ingrid Steiner discovered a hidden three-petal Flemish brass mark sewn inside Whitaker's 1790 Savannah spine",
        )
        + "\n\nINGRID (V.O.)\n"
        "Good afternoon, Antwerp, and put down your teacups for thirty seconds! While I lifted "
        "the rotten 1790 leather spine off Whitaker's founding shipping ledger this morning using "
        "my new unfrozen linen thread, look what fell straight out of Clarisse Bouchard's inner "
        "linen lining: a thin waxed rubbing of a three-petal Flemish brass corner mark stamped "
        "BERTH SEVEN, 1791! Whoever sealed De Schelde's final discharge cut a three-corner brass "
        "die across multiple ports so no banker could forge it alone!\n\n"
        "CAMILLE (V.O.)\n"
        "Hold everything, Frau Steiner! My grandfather's New Orleans ironwork ledger mentions a "
        "matching triangular corner notch beside the four-notch Delfshaven crown! Scan that "
        "three-petal rubbing straight to Beatrice and Antwerp tonight; if Alois Gruber pulls "
        "another trick inside that vault tomorrow, we are going to need every corner of 1791!\n\n"
        "HELENA (V.O.)\n"
        "Scanning Frau Steiner's spine rubbing right now, Camille! Now stop admiring 1791 craft "
        "for one minute, Katarina, and honor our Savannah tarmac oath before dusk hits Antwerp. "
        "Read every single word of your Exception Two card aloud onto my wire and confirm Gabriel "
        "and Celeste hold physical custody before you step onto Berth Seven Quay.\n\n"
        "Katarina slides the dried black-ink cream card squarely between Gabriel and Celeste "
        "beside De Groot's 1791 log and Pieter De Vries's sealed Observer Pass. "
        + sc(
            "W",
            "object",
            "obj_antwerp_exception_two_card",
            50,
            {
                "spatial_location": "gabriel_and_celeste_custody_antwerp",
                "physical_condition": "wet_ink_cream_card_reading_scheldt_berth_seven_april_1791_clean_discharge",
                "ownership_possession": "delivered_openly_by_katarina_under_beat_163_oath",
            },
            "Katarina fulfilled Beat 163's open-cards oath by placing the written Exception Two release card directly in Gabriel and Celeste's custody",
        )
        + "\n\nCELESTE\n"
        "Entered verbatim onto Savannah's morning wire, Helena: 'Scheldt Berth Seven, April "
        "1791, Clean Discharge.' Coupled straight to Hendrikus de Groot's 1791 log and Mevrouw "
        "Lieve Peeters's certified Felixpakhuis Folio Seven, zero innocent Belgian mortals within "
        "four blocks, strictly targeting culpable two-hundred-ninety-year-old Comptroller "
        "Cornelis Vermeulen who pocketed Alois Gruber's retainer. And Henrik Lindholm just "
        "confirmed Geneva's live camera links into Old Scheldt Vault tomorrow at ten sharp.\n\n"
        "GABRIEL\n"
        "I am holding the cobble sluice arch on Berth Seven myself at six-twenty, Helena; not "
        "one innocent Flemish soul walks within four blocks. Beatrice, how is Charleston holding?\n\n"
        "BEATRICE (V.O.)\n"
        "Eleanor Rutledge locked Harriet Hollis's Marine Safety Fund docket cleanly onto Tuesday "
        "January nineteenth, Gabriel. Keep your boots dry on that quay tonight; tomorrow morning "
        "at ten we meet Alois Gruber in daylight."
    )

    beat_230 = {
        "turn_metadata": {
            "beat_id": 230,
            "scene_title": "Open Cards Over the Scheldt",
            "location_id": "antwerp_old_town_inn_parlor",
            "in_world_timestamp": "2027-01-13T15:40:00Z",
            "in_world_day_label": "Wednesday, Jan 13, 2027 - 4:40 PM CET / 10:40 AM EST / 9:40 AM CST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 25 minutes",
            "calendar_check": "Advances monotonically +1h25m from Beat 229 (2027-01-13T14:15:00Z -> 2027-01-13T15:40:00Z, Wed Jan 13, 4:40 PM CET / 10:40 AM EST / 9:40 AM CST).",
            "why_cut_here": "Pays off Frau Ingrid Steiner's Savannah restoration work with a crucial physical clue (the three-petal Flemish brass corner mark sewn inside Whitaker's 1790 spine!) while strictly honoring Beat 163 and Beat 209's open-cards written Exception Two oath ahead of Berth Seven Quay.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena wants verbatim open-cards accountability before Katarina approaches Vermeulen; Katarina wants Savannah, New Orleans, and Geneva synchronized around tomorrow's 10:00 AM vault sitting.",
                    "what_if_they_fail": "Any unlogged compulsion or mortal breach would shatter Savannah's alliance and void Geneva's Exception Two protection.",
                    "why_now": "One hour and forty minutes remain until Comptroller Vermeulen walks deserted Berth Seven Quay at 6:20 PM CET.",
                },
                "value_charge_flip": "cross_atlantic_alignment: scattered -> locked_with_three_petal_clue",
                "active_opposition_and_clock": "1h 40m to Vermeulen's 6:20 PM Berth Seven walk; 17h 20m to Thu Jan 14 10:00 AM CET vault transfer.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Honest craft in Savannah just uncovered a three-petal 1791 Flemish corner mark proving the full discharge die was split across ports, while Antwerp's inner vault still waits behind Vermeulen's key; SHOULD: Maintain zero mortal compulsion and iron open-cards discipline tonight.",
            "pressure_and_dilemma": "Commit to a transparent, self-dissolving guild trigger strictly on culpable immortal Vermeulen without letting Alois Gruber anticipate the release.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Frau Ingrid Steiner's three-petal spine rubbing links Savannah's 1790 ledger straight into Antwerp Berth Seven.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Beatrice confirms Commissioner Rutledge holds Harriet Hollis's docket locked cleanly onto Jan 19.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Zero innocent mortals touched across Savannah, New Orleans, Charleston, Rotterdam, or Antwerp.",
                },
                {
                    "trigger_id": "trg_s4_deschelde_1791_appellate_seat_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_willem_van_dijk", "npc_alois_gruber"],
                    "interaction_or_collision": "Henrik Lindholm's live Geneva camera is officially linked into tomorrow's 10:00 AM Antwerp vault gallery.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "Katarina honored Beat 163's open-cards oath verbatim on Savannah's wire",
                        "Frau Ingrid Steiner uncovered a 1791 Berth Seven three-petal Flemish brass rubbing inside Whitaker's 1790 spine",
                    ],
                    "falsely_believes": ["Opening Chest #ANT-1791-07 tomorrow will end Vienna's appellate bid outright"],
                    "hides": ["Quiet awe watching Ingrid Steiner's linen-thread craft crack centuries-old secrets"],
                    "must_not_know": ["That Alois Gruber is already waiting in Antwerp with Article Six"],
                },
                "npc_ingrid_steiner": {
                    "knows": [
                        "Whitaker's 1790 leather spine concealed a waxed rubbing of a three-petal Flemish brass corner mark stamped BERTH SEVEN 1791",
                        "Savannah's unfrozen linen thread let her finish rebinding safely in daylight",
                    ],
                    "falsely_believes": ["The three-petal mark is purely a historic guild counter-stamp from 1791 customs houses"],
                    "hides": ["Warm motherly pride watching Lukas work beside Margot and Helena in Georgia sun"],
                    "must_not_know": ["Anything supernatural about immortals or gothic compulsion"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Exact Exception Two phrase ('Scheldt Berth Seven, April 1791, Clean Discharge') sits inked in his pocket",
                        "Frau Ingrid Steiner found a three-petal 1791 Berth Seven corner rubbing inside Whitaker's ledger",
                    ],
                    "falsely_believes": ["Vermeulen only holds ordinary Antwerp customs warrants"],
                    "hides": ["Taut protective vigilance before walking onto fog-heavy Berth Seven Quay"],
                    "must_not_know": ["That Gruber carries Katarina and Gabriel's own 1791 Dover Privateer Indemnity for Exception One"],
                },
            },
            "cause_and_effect": "Beat 229 won the Guild Observer Pass and identified Vermeulen's retainer -> Because Katarina honors Beat 163's open-cards oath on Helena's wire while Frau Ingrid Steiner uncovers the 1791 Berth Seven three-petal rubbing -> All allies align cleanly ahead of 6:20 PM on deserted Berth Seven Quay.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ingrid_steiner",
                    "obvious_cliche_reaction": "Stay a passive off-screen cameo after arriving in Savannah.",
                    "original_chosen_reaction": "Make a decisive archival breakthrough through hands-on bookbinding craft using the exact European linen thread unfrozen in Beat 221.",
                    "new_light_reframe": "Turns craft and stewardship directly into the physical key to Season 4's Finale.",
                    "voice_fingerprint_check": "Brisk, practical Viennese master bookbinder speaking of hide glue, linen lining, and waxed rubbings.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep grounded poise honoring Helena's Beat 209 tarmac oath down to the last ink stroke.",
                    "whole_life_pressure": "One hour forty minutes until dusk on freezing Old Scheldt Quay.",
                    "sensory_perceptions": {
                        "sight": "Fresh black ink drying on the cream Exception Two card beside Pieter De Vries's Guild Pass.",
                        "hearing": "Frau Ingrid Steiner's delighted Viennese cadence crackling over Savannah's wire.",
                        "touch_and_kinesthetics": "Tiled Flemish stove warmth soaking into her wool cuffs.",
                        "smell": "Coal warmth, black ink, brewed tea.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Standing on Savannah's frost-bright tarmac in Beat 209 swearing open cards to Helena."],
                    "emotions": {
                        "surface_emotion": "steady_transparent_focus",
                        "hidden_underlying_emotion": "quiet_joy_seeing_ingrid_steiners_craft_shine",
                    },
                    "needs": ["Plant Vermeulen's clean guild trigger at 6:20 PM with zero Belgian mortals anywhere near Berth Seven"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Anchored trust watching Katarina place her written off-switch freely into his and Celeste's hands.",
                    "whole_life_pressure": "Checking the sunset tide tables along Antwerp's Old Scheldt embankment before walking out.",
                    "sensory_perceptions": {
                        "sight": "Cream card tucked safe inside his inner wool pocket beside Marcel's folding loupe.",
                        "hearing": "Beatrice confirming Eleanor Rutledge kept Charleston locked onto Jan 19.",
                        "touch_and_kinesthetics": "Warm stove tiles radiating against his back.",
                        "smell": "Wet wool drying and dark tea.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Holding Delfshaven's bridge in Beat 215 while fog hid the brick."],
                    "emotions": {
                        "surface_emotion": "composed_protective_steadiness",
                        "hidden_underlying_emotion": "fierce_gratitude_for_open_cards_trust",
                    },
                    "needs": ["Keep Berth Seven's cobble sluice arch 100% clear of Belgian mortals at 6:20 PM"],
                    "intentions": "Check his coat and walk Katarina down to Berth Seven Quay ten minutes ahead of Vermeulen.",
                    "internal_monologue": "Three-petal brass corner mark sewn right inside Clarisse's 1790 spine. Honest craft keeps beating five centuries of banking vaults. Let us keep Berth Seven clean of mortals tonight.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Grudging admiration for Savannah's open-cards discipline now that she sees how cleanly it kept Pieter De Vries and Ingrid Steiner in play.",
                    "whole_life_pressure": "Coordinating Mevrouw Peeters's 9:45 AM gallery arrival beside Henrik Lindholm's Geneva link.",
                    "sensory_perceptions": {
                        "sight": "Katarina's neat ink card resting beside De Vries's crimson guild wax.",
                        "hearing": "Camille matching Ingrid's three-petal rubbing to New Orleans's ironwork ledger.",
                        "touch_and_kinesthetics": "Gloved fingertips tapping the sealed Observer Pass.",
                        "smell": "Beeswax and stove warmth.",
                        "taste": "Dry anticipation.",
                    },
                    "triggered_memories": ["Being talked down from mugging Konrad Weiss in a Rotterdam alley in Beat 218."],
                    "emotions": {
                        "surface_emotion": "razor_parliamentary_focus",
                        "hidden_underlying_emotion": "genuine_trust_in_katarinas_open_cards_method",
                    },
                    "needs": ["Confirm Mevrouw Peeters's certified Folio Seven stamp tonight", "Keep Exception Two card dry for tomorrow at 10:00 AM"],
                    "intentions": "Collect Mevrouw Peeters's stamped Folio Seven copy while Katarina and Gabriel handle Berth Seven Quay.",
                    "internal_monologue": "Savannah's open-cards discipline looked naive in Rotterdam; watching Frau Steiner's stitching link straight to Antwerp makes me glad I left my leather gloves on the table Sunday night.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_230_script},
        "player_handoff": {
            "active_dilemma": "With Frau Ingrid Steiner's three-petal Berth Seven rubbing wired from Savannah and your written Exception Two card secured in Gabriel and Celeste's hands, Comptroller Cornelis Vermeulen walks deserted Berth Seven Quay in ninety minutes.",
            "prompt": "Step onto fog-wrapped Old Scheldt Quay Berth Seven at 6:20 PM with Gabriel guarding zero Belgian mortals within four blocks, and test Vermeulen's 1715 guild pride cleanly.",
        },
    }

    # =========================================================================
    # BEAT 231: Antwerp Old Scheldt Quay Berth Seven - No Foreign Wax on Berth Seven
    # =========================================================================
    move_231 = (
        "Advancing one hour and forty minutes to Wednesday dusk at 6:20 PM CET along the "
        "fog-wrapped, completely deserted cobble pier of Antwerp's Old Scheldt Quay Berth Seven "
        "while Gabriel secures the stone sluice arch guaranteeing zero Belgian mortals within "
        "four blocks, I step openly into the amber quay-lamp pool under my sole true legal name, "
        "Katarina Petrova, beside culpable 290-year-old immortal Scheldt Port Comptroller "
        "Cornelis Vermeulen. Invoking his genuine 1715 brass-lintel motto, 'Schelde Tolls Bow "
        "to No Foreign Wax,' I hold three surgical seconds of eye contact and plant "
        "trg_s4_vermeulen_scheldt_manifest_echo cleanly onto his Flemish comptroller pride: the "
        "instant Alois Gruber and Sebastian Rochefort invoke Thursday morning's closed-door "
        "relocation inside Old Scheldt Customs Vault to seal or haul Chest #ANT-1791-07 off to "
        "Zurich, Vermeulen's 1715 honor compels him to unbolt Chest #ANT-1791-07 himself and lay "
        "Clarisse's 1791 Savannah foundry deeds plus my joint 1791 Safe-Conduct Bond directly "
        "under Henrik Lindholm's live Geneva lens, suspending immediately under Exception One if "
        "Gruber and Rochefort present the authentic 1791 Habsburg-Antwerp Maritime Transfer "
        "Patent paired with the 1791 Dover Channel Privateer Indemnity bearing my and Gabriel's "
        "wet-ink signatures, and dissolving permanently to expired under Exception Two the "
        "instant Gabriel and Celeste lay Hendrikus de Groot's 1791 docking log beside uncompelled "
        "Archivist Mevrouw Lieve Peeters's certified Folio Seven and speak 'Scheldt Berth Seven, "
        "April 1791, Clean Discharge' aloud."
    )

    beat_231_script = (
        "EXT. ANTWERP OLD SCHELDT QUAY BERTH SEVEN - DUSK (WEDNESDAY, JAN 13, 2027 - 6:20 PM CET / 12:20 PM EST)\n\n"
        "Thick Scheldt river fog drapes empty seventeenth-century cobbles beneath one amber iron "
        "lantern. Comptroller Cornelis Vermeulen, fifty-two in outward years with silver-streaked "
        "Flemish sideburns and heavy brass sluice keys, halts dead beside the brass lintel as "
        "Katarina's calm gaze holds his across three unbroken seconds. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s4_vermeulen_scheldt_manifest_echo",
            75,
            {
                "name": "Scheldt Berth Seven 1715 Comptroller Manifest Echo (Culpable Immortal Only)",
                "activation_status": "active",
                "condition": (
                    "The instant Alois Gruber and Sebastian Rochefort invoke Thursday 10:00 AM "
                    "closed-door archival relocation inside Antwerp's Old Scheldt Customs Vault "
                    "to remove Chest #ANT-1791-07 to Zurich, culpable 290-year-old immortal "
                    "Cornelis Vermeulen's 1715 guild pride ('Schelde Tolls Bow to No Foreign "
                    "Wax') compels him to unbolt Chest #ANT-1791-07 and lay Clarisse's missing "
                    "1791 Savannah foundry deeds plus Katarina and Gabriel's joint 1791 "
                    "Safe-Conduct Bond directly beneath Senior Assessor Henrik Lindholm's live "
                    "Geneva camera."
                ),
                "exceptions": [
                    "Exception 1: Suspends immediately if Gruber and Rochefort display the authentic 1791 Habsburg-Antwerp Maritime Transfer Patent paired with the authentic 1791 Dover Channel Privateer Indemnity bearing Katarina's and Gabriel's wet-ink cursive.",
                    "Exception 2: Dissolves cleanly to expired the instant Gabriel and Celeste place Hendrikus de Groot's 1791 docking log beside uncompelled Mevrouw Lieve Peeters's certified Folio Seven and speak 'Scheldt Berth Seven, April 1791, Clean Discharge' aloud.",
                ],
                "hard_invariants": [
                    "Zero innocent Belgian mortals within four blocks; strictly targets culpable 290-year-old immortal Comptroller Cornelis Vermeulen",
                    "Written Exception Two off-switch card already lodged with Gabriel, Celeste, and Helena on live wire",
                ],
                "intensity_driver": "1715_scheldt_comptroller_pride_vs_vienna_retainer",
            },
            "Katarina planted trg_s4_vermeulen_scheldt_manifest_echo strictly on culpable 290-year-old immortal Cornelis Vermeulen with zero Belgian mortals nearby",
            trigger_id="trg_s4_vermeulen_scheldt_manifest_echo",
            targets=["npc_cornelis_vermeulen"],
        )
        + "\n\nVERMEULEN\n"
        "You actually read the salt-pitted 1715 lintel above Berth Seven in this fog, Mevrouw "
        "Petrova? 'Schelde Tolls Bow to No Foreign Wax.' Two hundred and ninety years keeping "
        "Antwerp's iron sluices square, and an hour ago Sebastian Rochefort marched into my vault "
        "acting as if Vienna's six-month retainer bought my brass key ring lock, stock, and spine!\n"
        "Do not flatter yourself thinking I owe Georgia or Paris one gram of charity tomorrow at "
        "ten sharp! I serve Antwerp's port, not Savannah. Yet if Alois Gruber and that censured "
        "banker expect Cornelis Vermeulen to haul Chest ANT-1791-07 off Flemish stone into Zurich "
        "storage before Lake Geneva even reads its interior, no Austrian wax silences Berth "
        "Seven! I will unbolt that iron chest under Henrik Lindholm's camera myself!\n\n"
        "Vermeulen taps his heavy sluice key sharply against the damp iron rail, eyeing Katarina "
        "with shrewd, flinty Flemish realism. "
        + sc(
            "M",
            "person_or_agent",
            "npc_cornelis_vermeulen",
            50,
            {
                "location": "antwerp_berth_seven_quay",
                "age": 290,
                "role": "culpable_immortal_antwerp_scheldt_port_comptroller",
                "emotional": "stiff_bought_caution -> prickly_flemish_guild_pride",
                "psychological_defense": "compelled_scheldt_manifest_echo_sharp_intellect_intact",
            },
            "Cornelis Vermeulen absorbed the 1715 guild rule while revealing Gruber already locked both Exception One patents inside the vault",
        )
        + "\n\nVERMEULEN\n"
        "Mind you, I am a sworn Habsburg-Flemish comptroller, not a fool. Should Director Gruber "
        "lay Vienna's authentic 1791 Habsburg-Antwerp Maritime Transfer Patent beside that wet-ink "
        "1791 Dover Channel Privateer Indemnity carrying your and Monsieur Gabriel's signatures "
        "straight across my slate rail, Imperial transfer priority locks my wrist on the spot and "
        "that iron lid slams shut! And wipe that cool look off your chin, Mevrouw: Alois Gruber "
        "walked into my vault an hour ago carrying BOTH of those exact papers dry in calfskin. "
        "Now clear my cobbles before the Scheldt fog turns to ice.\n\n"
        "Vermeulen strides briskly away into swirling yellow harbor mist. Ten seconds later "
        "Gabriel steps cleanly out from the empty stone sluice arch beside Katarina, wool collar "
        "turned sharp against river spray. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "antwerp_berth_seven_quay",
                "emotional": "composed_protective_steadiness -> taut_alert_for_1791_dover_indemnity",
                "knowledge_gained": "gruber_carries_1791_habsburg_transfer_patent_and_1791_dover_privateer_indemnity",
            },
            "Gabriel confirmed zero Belgian mortals within four blocks and clocked Gruber's twin Exception One documents",
        )
        + "\n\nGABRIEL\n"
        "Zero mortals within four blocks, three clean seconds on a two-hundred-ninety-year-old "
        "Antwerp shark, and he just confirmed Alois Gruber already brought our 1791 Dover "
        "Privateer Indemnity straight from Vienna for Exception One. Come on back across "
        "Groenplaats to meet Celeste and Mevrouw Peeters; I want that Exception Two card "
        "practiced word for word before sunrise."
    )

    beat_231 = {
        "turn_metadata": {
            "beat_id": 231,
            "scene_title": "No Foreign Wax on Berth Seven",
            "location_id": "antwerp_berth_seven_quay",
            "in_world_timestamp": "2027-01-13T17:20:00Z",
            "in_world_day_label": "Wednesday, Jan 13, 2027 - 6:20 PM CET / 12:20 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 40 minutes",
            "calendar_check": "Advances monotonically +1h40m from Beat 230 (2027-01-13T15:40:00Z -> 2027-01-13T17:20:00Z, Wed Jan 13, 6:20 PM CET / 12:20 PM EST).",
            "why_cut_here": "Plants Season 4 Act III's precision gothic compulsion trigger strictly on culpable 290-year-old immortal Cornelis Vermeulen (zero innocent mortals within four blocks, written Exception Two off-switch already lodged with Gabriel/Celeste/Helena) while escalating stakes with Vermeulen's warning that Gruber already brought both Exception One documents!",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants culpable immortal Vermeulen bound by his own 1715 Flemish honor to open Chest #ANT-1791-07 live under Geneva's camera tomorrow; Vermeulen wants to stay loyal to Antwerp's tolls without betraying Imperial transfer priority.",
                    "what_if_they_fail": "Chest #ANT-1791-07 stays locked and ships to Zurich tomorrow at 10:00 AM CET.",
                    "why_now": "6:20 PM Wednesday is Vermeulen's sole solitary walk on deserted Berth Seven Quay before Thursday 10:00 AM.",
                },
                "value_charge_flip": "inner_vault_key: inaccessible -> primed_with_gruber_exception_1_loaded",
                "active_opposition_and_clock": "15h 40m to Thu Jan 14 10:00 AM CET Old Scheldt Vault transfer; Gruber already holds the 1791 Habsburg Patent + 1791 Dover Privateer Indemnity.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Vermeulen's 1715 pride will open Chest #ANT-1791-07 on camera tomorrow, YET Gruber is already armed with both authentic Exception One documents to slam the lid back down; SHOULD: Ensure Gabriel, Celeste, and uncompelled Mevrouw Peeters fire Exception Two cleanly so both the deeds and Vermeulen's freed conscience land in broad daylight.",
            "pressure_and_dilemma": "Out-time Alois Gruber's authentic 1791 Dover paperwork without losing a single second or touching a single mortal mind.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Zero innocent mortals touched; audit converges directly on tomorrow's Old Scheldt Vault opening.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Harriet Hollis's Charleston Marine Safety Fund remains bound to proving De Schelde's clean 1791 discharge.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Strictly respects Exception Two (zero innocent mortals compelled anywhere in Belgium).",
                },
                {
                    "trigger_id": "trg_s4_deschelde_1791_appellate_seat_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_willem_van_dijk", "npc_alois_gruber"],
                    "interaction_or_collision": "138h 40m remain to Tue Jan 19 noon CET; Chest #ANT-1791-07 is the pivot of the entire appellate contest.",
                },
                {
                    "trigger_id": "trg_s4_vermeulen_scheldt_manifest_echo",
                    "status": "active_latent",
                    "targets": ["npc_cornelis_vermeulen"],
                    "interaction_or_collision": "Newly planted strictly on culpable 290-year-old immortal Cornelis Vermeulen with Exception 1 (Gruber's 1791 Habsburg Patent + Dover Indemnity) and written Exception 2 already lodged with allies.",
                },
            ],
            "who_knows_what": {
                "npc_cornelis_vermeulen": {
                    "knows": [
                        "Alois Gruber arrived an hour ago with the 1791 Habsburg Transfer Patent and 1791 Dover Privateer Indemnity",
                        "He feels an unshakeable 1715 guild conviction to open Chest #ANT-1791-07 before Geneva's camera unless Imperial Transfer priority overrides him",
                    ],
                    "falsely_believes": ["His sudden flare of anti-Vienna pride is wholly his own reflection on Rochefort's arrogance"],
                    "hides": ["Genuine lingering annoyance at Rochefort treating him like an errand boy an hour ago"],
                    "must_not_know": ["That Gabriel and Celeste hold his exact Exception Two dissolution phrase"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Zero Belgian mortals came within four blocks of Berth Seven Quay",
                        "Gruber already brought the 1791 Habsburg Transfer Patent and their 1791 Dover Privateer Indemnity",
                    ],
                    "falsely_believes": ["The 1791 Dover Privateer Indemnity only affects Vermeulen's Exception One"],
                    "hides": ["Cold unease wondering what else Gruber read on their March 1791 Dover bond"],
                    "must_not_know": ["That Alois Gruber is waiting personally across Groenplaats right now"],
                },
            },
            "cause_and_effect": "Beat 230 lodged Katarina's written Exception Two card on Helena's wire -> Because Katarina plants trg_s4_vermeulen_scheldt_manifest_echo strictly on culpable immortal Vermeulen on deserted Berth Seven Quay -> Vermeulen is primed to unbolt Chest #ANT-1791-07 tomorrow while tipping Gruber's loaded Exception One documents.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_cornelis_vermeulen",
                    "obvious_cliche_reaction": "Turn glassy-eyed and robotically hand Katarina his vault keys on the quay.",
                    "original_chosen_reaction": "Keep every ounce of his flinty 290-year-old Flemish realism intact, bristle at Rochefort's arrogance, and warn Katarina wryly that Gruber already brought both Imperial documents.",
                    "new_light_reframe": "Maintains sharp, high-stakes psychological chess rather than cheap puppetry.",
                    "voice_fingerprint_check": "Gruff, salt-worn Flemish port comptroller speaking in tolls, sluices, and imperial wax.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Surgical focus pairing clean psychological craft with iron commitment to free Vermeulen tomorrow morning.",
                    "whole_life_pressure": "Freezing Scheldt mist soaking through her wool gloves as they walk back toward Groenplaats.",
                    "sensory_perceptions": {
                        "sight": "Amber oil lamp catching salt-pitted 1715 brass lettering above Vermeulen's iron sluice.",
                        "hearing": "Vermeulen's boots retreating over wet cobbles and river gulls crying through fog.",
                        "touch_and_kinesthetics": "Cold wind stinging her cheeks beside Gabriel's steady wool shoulder.",
                        "smell": "River brine, wet iron, coal haze.",
                        "taste": "Salt fog.",
                    },
                    "triggered_memories": ["Planting De Groot's clean rule on Delfshaven's tidal quay five days ago."],
                    "emotions": {
                        "surface_emotion": "cool_lucid_precision",
                        "hidden_underlying_emotion": "sharp_curiosity_about_what_gruber_saw_on_dover_1791",
                    },
                    "needs": ["Verify Mevrouw Peeters's certified Folio Seven copy", "Anticipate Gruber's move tomorrow at 10:00 AM"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp vigilance over Gruber bringing their 1791 Dover paper straight from Vienna.",
                    "whole_life_pressure": "Keeping his boots steady on icy harbor cobbles heading back toward Groenplaats.",
                    "sensory_perceptions": {
                        "sight": "Empty river quay stretching four blocks clear in both directions.",
                        "hearing": "Vermeulen confirming Gruber arrived an hour ago with calfskin folios.",
                        "touch_and_kinesthetics": "Cream Exception Two card safe inside his breast pocket.",
                        "smell": "Scheldt river mist and wet slate.",
                        "taste": "Cold damp air.",
                    },
                    "triggered_memories": ["March 1791 off Dover signing that hurried privateer indemnity in freezing rain."],
                    "emotions": {
                        "surface_emotion": "taut_watchful_calm",
                        "hidden_underlying_emotion": "quiet_resolve_to_meet_gruber_without_flinching",
                    },
                    "needs": ["Regroup with Celeste and Mevrouw Peeters cleanly"],
                    "intentions": "Walk Katarina swiftly back toward Antwerp's cathedral square.",
                    "internal_monologue": "Gruber carried our 1791 Dover Privateer Indemnity all the way from Vienna. That man never wastes suitcase weight; tomorrow morning is going to have teeth.",
                },
                {
                    "character_id": "npc_cornelis_vermeulen",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "trg_s4_vermeulen_scheldt_manifest_echo seated seamlessly inside his genuine 290-year-old Flemish guild pride.",
                    "whole_life_pressure": "Checking the outer vault humidity gauge before turning in ahead of Gruber's 9:30 AM pre-inspection.",
                    "sensory_perceptions": {
                        "sight": "Amber lantern glow fading behind him across frozen harbor stones.",
                        "hearing": "Heavy brass sluice keys clinking softly against his thigh.",
                        "touch_and_kinesthetics": "Stiff cold knuckles warming inside leather gloves.",
                        "smell": "Brine and wet iron.",
                        "taste": "Bitter harbor fog.",
                    },
                    "triggered_memories": ["Rochefort dismissing his 1791 berth register like scrap an hour ago."],
                    "emotions": {
                        "surface_emotion": "prickly_flemish_self_respect",
                        "hidden_underlying_emotion": "resentment_at_being_ordered_around_by_austrian_wax",
                    },
                    "needs": ["Keep Berth Seven's books spotless under Antwerp law tomorrow morning"],
                    "intentions": "Return to Old Scheldt Customs Vault and verify Chest #ANT-1791-07's outer brass lock.",
                    "internal_monologue": "Let Sebastian Rochefort and Alois Gruber wave all the Austrian paper they like; unless they show me proper Imperial transfer priority tomorrow, Lake Geneva sees every sheet inside Berth Seven.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_231_script},
        "player_handoff": {
            "active_dilemma": "Comptroller Vermeulen is primed to unbolt Chest #ANT-1791-07 tomorrow on live Geneva camera, yet he just confirmed Alois Gruber arrived an hour ago carrying BOTH authentic Exception One documents.",
            "prompt": "Walk back through Antwerp's snow-dusted Groenplaats arcade with Gabriel and Celeste, and prepare for who awaits beneath the cathedral floodlights.",
        },
    }

    # =========================================================================
    # BEAT 232: Antwerp Groenplaats Arcade - The Winter Wolf on Groenplaats
    # =========================================================================
    move_232 = (
        "Advancing two hours and twenty-five minutes to Wednesday night at 8:45 PM CET (2:45 PM "
        "EST) after meeting Celeste to confirm uncompelled Mevrouw Lieve Peeters locked her "
        "certified Folio Seven copy dry for tomorrow morning, I walk beside Gabriel and Celeste "
        "across Antwerp's snow-dusted Groenplaats arcade beneath the floodlit spire of the "
        "Cathedral of Our Lady. Stopping calmly twelve paces from Director Alois Gruber as he "
        "steps alone out of the vaulted portico in immaculate black Viennese cashmere with zero "
        "guards and zero theatrics, I rest my Beat 59 scarred left palm openly outside my coat "
        "and invite Vienna's Director to state whatever quiet settlement he walked into Belgian "
        "snow to propose."
    )

    beat_232_script = (
        "EXT. ANTWERP GROENPLAATS CATHEDRAL ARCADE - NIGHT (WEDNESDAY, JAN 13, 2027 - 8:45 PM CET / 2:45 PM EST)\n\n"
        "Floodlights turn falling snow silver beneath Antwerp's Gothic spire. Director Alois "
        "Gruber stands completely alone beneath a limestone arch, silver beard neat above black "
        "cashmere, hands folded serenely atop an ebony walking stick with zero mortal passersby "
        "within earshot. "
        + sc(
            "M",
            "person_or_agent",
            "npc_alois_gruber",
            50,
            {
                "location": "antwerp_groenplaats_arcade",
                "emotional": "unbowed_glacial_composure -> razor_pragmatic_testing",
                "knowledge_gained": "katarina_gabriel_and_celeste_secured_de_vries_pass_and_peeters_folio_seven",
            },
            "Director Alois Gruber confronted Katarina, Gabriel, and Celeste alone beneath Antwerp's cathedral floodlights offering a surgical private off-ramp",
        )
        + "\n\nGRUBER\n"
        "Good evening, Katarina Petrova, Monsieur Gabriel, and Madame Celeste. Allow an old "
        "Viennese banker genuine admiration: Schiphol crossed cleanly under two real names, "
        "Hendrikus de Groot freed with surgical grace, Pieter De Vries persuaded to issue a "
        "Guild Observer Pass without forgiving you an inch, and uncompelled Archivist Peeters "
        "holding Folio Seven dry for ten o'clock. Truly, Savannah gave you sharper craft than "
        "three centuries of hiding ever did.\n\n"
        "CELESTE\n"
        "Skip the Austrian applause, Alois; you did not stroll into Belgian snow at nine o'clock "
        "to praise Katarina's travel itinerary. State your offer before my boots freeze.\n\n"
        "Gruber inclines his silver head once, voice dropping silk-smooth and formidably lucid "
        "across the quiet stone. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "antwerp_groenplaats_arcade",
                "emotional": "taut_alert_for_1791_dover_indemnity -> flint_steady_antwerp_resolve",
                "knowledge_gained": "gruber_offers_to_drop_appellate_seat_if_savannah_abandons_harriet_hollis_treble_fund",
            },
            "Gabriel recognized Gruber's surgical bid to divide Charleston's working harbor fund from Savannah's European victory",
        )
        + "\n\nGRUBER\n"
        "Always direct, Celeste. Here sits one final civilized settlement before ten o'clock "
        "tomorrow opens a door neither of you has read since March 1791 off Dover. Drop Savannah's "
        "demand to treble-fine Rotterdam's Maas Exchange for that Charleston surveyor's Marine "
        "Safety Fund, accept quiet release of Clarisse's Berth Seven foundry deeds, and Haus "
        "Bruckner withdraws its Joint North Sea Appellate Seat petition tonight. Zero peril to "
        "your newly won European safe-conduct, Gabriel. Walk away clean, keep Savannah and Paris "
        "intact, and let Charleston settle for your sixty-four thousand.\n\n"
        "GABRIEL\n"
        "There it is, Katarina. First Christmas night in New Orleans he offered my passport for "
        "keeping Vienna's books dark; tonight he offers peace in Europe for throwing Harriet "
        "Hollis's Charleston dockworkers overboard. Tell him no, or wait: you already know our "
        "answer without my saying a syllable.\n\n"
        "CELESTE\n"
        "And notice WHY you suddenly want a sidewalk treaty at eight forty-five, Alois: if "
        "Rotterdam's Maas Exchange pays treble 1986 marine-fraud damages in Charleston, Eleanor "
        "Rutledge's audit opens every Antwerp-Rotterdam reinsurance sheet back to 1790! Keep your "
        "private deal dry; we are walking through Pieter De Vries's iron gate at ten sharp.\n\n"
        "Not a flicker of anger crosses Alois Gruber's dignified features. He taps his ebony "
        "stick once on wet slate with chilling, formidable courtesy. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "antwerp_groenplaats_arcade",
                "emotional": "razor_antwerp_tactical_focus -> unyielding_pre_vault_conviction",
                "knowledge_gained": "gruber_hinted_at_an_unseen_clause_inside_their_march_1791_dover_bond",
            },
            "Katarina refused Gruber's velvet off-ramp flatly, committing to open daylight inside Antwerp's Old Scheldt Customs Vault",
        )
        + "\n\nGRUBER\n"
        "Splendid consistency, Katarina Petrova; not one scrap of velvet left in your bones. "
        "Then do read Article Six of your own March 1791 Safe-Conduct Bond very carefully "
        "tomorrow morning before Henrik Lindholm's camera. Sleep well, all three of you; ten "
        "o'clock sharp at the Old Scheldt Customs Vault."
    )

    beat_232 = {
        "turn_metadata": {
            "beat_id": 232,
            "scene_title": "The Winter Wolf on Groenplaats",
            "location_id": "antwerp_groenplaats_arcade",
            "in_world_timestamp": "2027-01-13T19:45:00Z",
            "in_world_day_label": "Wednesday, Jan 13, 2027 - 8:45 PM CET / 2:45 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 25 minutes",
            "calendar_check": "Advances monotonically +2h25m from Beat 231 (2027-01-13T17:20:00Z -> 2027-01-13T19:45:00Z, Wed Jan 13, 8:45 PM CET / 2:45 PM EST).",
            "why_cut_here": "Keeps Alois Gruber formidably intelligent, never cartoonish: he anticipates every move they made in Antwerp, offers a genuinely tempting rational off-ramp that sacrifices only Harriet Hollis's Charleston treble-fine fund, and drops the chilling foreshadowing of Article Six inside their 1791 bond!",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gruber wants Katarina to trade away Harriet Hollis's Charleston Marine Safety Fund in exchange for instant European peace; Katarina refuses to buy safety by abandoning an honest mortal dockworker's cause.",
                    "what_if_they_fail": "Refusing Gruber's off-ramp forces them straight into his Article Six trap inside Old Scheldt Vault tomorrow at 10:00 AM CET.",
                    "why_now": "Thirteen hours remain before Thursday 10:00 AM CET's vault showdown.",
                },
                "value_charge_flip": "easy_european_exit: offered -> refused_for_daylight_solidarity",
                "active_opposition_and_clock": "Director Alois Gruber armed with Article Six of the March 1791 bond; 13h 15m to Thu Jan 14 10:00 AM CET.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Gruber offers an effortless European win if Katarina quietly abandons Harriet Hollis's Charleston treble-fine fund; SHOULD: Refuse velvet back rooms even when it puts Katarina and Gabriel's own 1791 European safe-conduct directly in Gruber's crosshairs.",
            "pressure_and_dilemma": "Protect themselves cheaply at Harriet Hollis's expense, or walk straight into Gruber's Article Six blade in front of Lake Geneva tomorrow morning.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Celeste pinpoints Gruber's true fear: treble marine-fraud discovery in Charleston exposes Antwerp-Rotterdam's 1790-1986 reinsurance books.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Katarina refuses to sever Harriet Hollis's Charleston Dockworkers' Marine Safety Fund from Europe's verdict.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Gruber implicitly threatens Katarina and Gabriel's European safe-conduct via Article Six tomorrow.",
                },
                {
                    "trigger_id": "trg_s4_deschelde_1791_appellate_seat_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_willem_van_dijk", "npc_alois_gruber"],
                    "interaction_or_collision": "Refusing Gruber's private settlement locks both camps into tomorrow's 10:00 AM Old Scheldt Vault collision.",
                },
                {
                    "trigger_id": "trg_s4_vermeulen_scheldt_manifest_echo",
                    "status": "active_latent",
                    "targets": ["npc_cornelis_vermeulen"],
                    "interaction_or_collision": "Armed and waiting for tomorrow 10:00 AM CET inside Antwerp's Old Scheldt Customs Vault.",
                },
            ],
            "who_knows_what": {
                "npc_alois_gruber": {
                    "knows": [
                        "Katarina secured Pieter De Vries's Guild Observer Pass and Mevrouw Peeters's Folio Seven",
                        "Katarina refused to trade Harriet Hollis's Charleston treble-fine fund for European peace",
                        "Article Six of Katarina and Gabriel's March 1791 Safe-Conduct Bond carries a lethal Tri-Port Discharge claw",
                    ],
                    "falsely_believes": ["The 1791 Tri-Port Brass Discharge Stamp was lost forever in the eighteenth century"],
                    "hides": ["Genuine intellectual respect for Katarina Petrova's transformation since Beat 63"],
                    "must_not_know": ["That Frau Ingrid Steiner just discovered a three-petal 1791 Berth Seven rubbing sewn inside Whitaker Archive's spine"],
                    "nested_tom": ["Gruber believes Katarina thinks opening Chest #ANT-1791-07 tomorrow finishes the appellate battle"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Gruber named Article Six inside their March 1791 Safe-Conduct Bond",
                        "Gruber feared Charleston's treble-fraud audit enough to offer withdrawing the Appellate Seat tonight",
                    ],
                    "falsely_believes": ["Article Six is a routine salvage surcharge rather than a European exclusion weapon"],
                    "hides": ["Sharp protective tension before tomorrow morning's 10:00 AM vault bell"],
                    "must_not_know": ["The exact text of Article Six until Chest #ANT-1791-07 opens tomorrow"],
                },
                "npc_celeste": {
                    "knows": [
                        "Gruber is desperate to keep Rotterdam's Maas Exchange out of Eleanor Rutledge's Charleston discovery",
                        "Mevrouw Peeters's Folio Seven and De Vries's pass are locked in for 10:00 AM sharp",
                    ],
                    "falsely_believes": ["Gruber is bluffing with Article Six to rattle them before bed"],
                    "hides": ["Fierce satisfaction watching Gruber fail to buy Katarina off"],
                    "must_not_know": ["How genuinely binding Article Six is under Imperial-Admiralty law"],
                },
            },
            "cause_and_effect": "Beat 231 primed Vermeulen and exposed Gruber's Exception One documents -> Because Gruber intercepts them on Groenplaats offering to drop the Appellate Seat in exchange for abandoning Harriet Hollis's Charleston fund and Katarina refuses -> Both sides lock onto Thursday 10:00 AM CET's Old Scheldt Customs Vault confrontation.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Monologue angrily and swear vengeance in the snow.",
                    "original_chosen_reaction": "Compliment Katarina's clean European execution with glacial poise, offer a genuinely rational off-ramp sacrificing only Charleston's treble fine, and leave her staring at Article Six.",
                    "new_light_reframe": "Elevates Gruber as an extraordinary HBO antagonist whose respect makes him twice as dangerous.",
                    "voice_fingerprint_check": "Silk-dry Viennese statesman speaking in banking treaties and quiet precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Clear, unshaken certainty refusing a second velvet bargain just as she refused Christmas night in New Orleans.",
                    "whole_life_pressure": "Thirteen hours until the 10:00 AM vault sitting, with snow dampening her wool coat.",
                    "sensory_perceptions": {
                        "sight": "Antwerp's floodlit cathedral spire towering above Gruber's unhurried black cashmere.",
                        "hearing": "Gruber's ebony cane tapping once on snowy slate.",
                        "touch_and_kinesthetics": "Beat 59 scarred palm cool and steady outside her coat.",
                        "smell": "Cold snow, roasted chestnuts fading from the square, wet limestone.",
                        "taste": "Clean frost.",
                    },
                    "triggered_memories": ["Turning down Gruber's Christmas velvet buyout outside Camille's iron gate in Beat 184."],
                    "emotions": {
                        "surface_emotion": "ice_clear_sovereign_refusal",
                        "hidden_underlying_emotion": "sharp_wariness_over_article_six_from_1791",
                    },
                    "needs": ["Enter Old Scheldt Vault at 10:00 AM sharp tomorrow", "Out-execute Gruber's Article Six ambush cleanly"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Steady pride standing shoulder-to-shoulder against Gruber's velvet offer, braced for whatever Article Six holds.",
                    "whole_life_pressure": "Getting Katarina and Celeste dry indoors ahead of tomorrow's 9:30 AM gallery check-in.",
                    "sensory_perceptions": {
                        "sight": "Gruber disappearing unhurriedly through the snow-dusted cathedral arch.",
                        "hearing": "Celeste's crisp laughter slicing through winter hush.",
                        "touch_and_kinesthetics": "Snowflake melting along his collar above his silver rib scar.",
                        "smell": "Wet limestone and freezing mist.",
                        "taste": "Winter chill.",
                    },
                    "triggered_memories": ["Facing Gruber across Camille's iron gate on Christmas night."],
                    "emotions": {
                        "surface_emotion": "granite_quiet_conviction",
                        "hidden_underlying_emotion": "protective_vigilance_regarding_dover_1791",
                    },
                    "needs": ["Keep Exception Two card ready for tomorrow morning", "Read Article Six with clear eyes when the chest opens"],
                    "intentions": "Walk Katarina and Celeste straight back to Old Town Inn to double-check every exhibit for 10:00 AM.",
                    "internal_monologue": "Alois Gruber never walks into snow unless he has a second blade tucked inside the fine print. Whatever Article Six says on our 1791 Dover bond, we read it in daylight together tomorrow at ten.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Exhilarated Parisian sharpness realizing Charleston's treble-fraud threat genuinely rattled Vienna.",
                    "whole_life_pressure": "Checking Geneva's morning camera test link before midnight.",
                    "sensory_perceptions": {
                        "sight": "Floodlights halving Antwerp's cathedral stonework in falling snow.",
                        "hearing": "Gruber's quiet warning about Article Six.",
                        "touch_and_kinesthetics": "Cold leather gloves tightening around her folio.",
                        "smell": "Snow and wet stone.",
                        "taste": "Sharp focus.",
                    },
                    "triggered_memories": ["Harriet Hollis tearing off Bram Vermeer's mask on East Bay Street."],
                    "emotions": {
                        "surface_emotion": "sharp_amused_readiness",
                        "hidden_underlying_emotion": "respect_for_savannah_refusing_to_sell_charleston_out",
                    },
                    "needs": ["Ensure Henrik Lindholm's live Geneva feed is spotless by 9:55 AM tomorrow"],
                    "intentions": "Review Peeters's certified Folio Seven stamp tonight and meet Pieter De Vries at the vault gate at 9:45 AM.",
                    "internal_monologue": "Alois offered peace in Europe to spare Rotterdam's Maas Exchange from Charleston's treble-fraud audit. That means we have his jugular in sight, even if Article Six bites back tomorrow morning.",
                },
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cold, formidable Austrian chess-master poise genuinely admiring an opponent who refuses every velvet shortcut.",
                    "whole_life_pressure": "Reviewing Willem van Dijk's Rotterdam wire tonight before tomorrow's 10:00 AM Scheldt Vault session.",
                    "sensory_perceptions": {
                        "sight": "Katarina Petrova standing unmasked and utterly unmoved beneath Antwerp's spire beside Gabriel.",
                        "hearing": "Celeste citing Charleston's reinsurance discovery right to his face.",
                        "touch_and_kinesthetics": "Polished ebony cane grip steady in cashmere-lined gloves.",
                        "smell": "Cold Flemish snow.",
                        "taste": "Crisp winter steel.",
                    },
                    "triggered_memories": ["Katarina refusing his Christmas buyout behind Camille's forged iron gate."],
                    "emotions": {
                        "surface_emotion": "urbane_winter_courtesy",
                        "hidden_underlying_emotion": "ruthless_confidence_in_article_six_of_the_1791_bond",
                    },
                    "needs": ["Execute Exception One cleanly if Vermeulen wavers", "Force Henrik Lindholm to seal the 1791 bond under Article Six"],
                    "intentions": "Return to Old Scheldt Vault's diplomatic suite and prepare both the 1791 Habsburg Transfer Patent and Article Six briefing for 10:00 AM.",
                    "internal_monologue": "She will not sell out a single Charleston dockworker to save her own skin. Admirable, and fatally predictable. Tomorrow at ten o'clock, Article Six turns her own 1791 signature into a blade pointed straight at Tuesday noon.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_232_script},
        "player_handoff": {
            "active_dilemma": "You turned down Director Alois Gruber's velvet off-ramp refusing to abandon Harriet Hollis's Charleston fund, and Gruber warned you calmly to read Article Six of your own March 1791 Safe-Conduct Bond tomorrow morning.",
            "prompt": "Step through the iron gates of Antwerp's Old Scheldt Customs Vault on Thursday morning at 10:00 AM CET with Pieter De Vries's Observer Pass and face Gruber and Rochefort on live Geneva camera.",
        },
    }

    return [
        (move_229, beat_229),
        (move_230, beat_230),
        (move_231, beat_231),
        (move_232, beat_232),
    ]


def _build_beats_233_to_236() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 233-236: Thursday 10:00 AM CET Old Scheldt Customs Vault showdown;
    trg_s4_vermeulen_scheldt_manifest_echo firing live vs. Gruber's Exception One
    1791 Habsburg Patent + Dover Indemnity; Exception Two dissolving Vermeulen cleanly
    to expired and killing the Zurich relocation raid while Gruber springs Article Six;
    and planting NEW Trigger #1 (trg_s4_antwerp_1791_safe_conduct_bond_escrow) as
    uncompelled Pieter De Vries hands over the triangular brass mortise rubbing."""

    # =========================================================================
    # BEAT 233: Antwerp Old Scheldt Customs Vault - The Old Scheldt Customs Vault
    # =========================================================================
    move_233 = (
        "Advancing thirteen hours and fifteen minutes to Thursday morning, January 14, 2027 at "
        "10:00 AM CET (4:00 AM EST / 3:00 AM CST) on the exact forty-eighth hour of Hendrikus "
        "de Groot's telegraph warning, I step openly under my sole true legal name, Katarina "
        "Petrova, beside Gabriel and censured Celeste through the iron gates of Antwerp's Old "
        "Scheldt Customs Vault using Pieter De Vries's sealed Guild Observer Pass. Taking lawful "
        "gallery standing beside uncompelled Archivist Mevrouw Lieve Peeters and uncompelled "
        "Pieter De Vries as live monitors unite Lake Geneva, Savannah, and New Orleans, I rest "
        "my Beat 59 scarred left palm flat on the cold slate rail as Director Alois Gruber and "
        "censured Sebastian Rochefort move to relocate Chest #ANT-1791-07 off Flemish soil."
    )

    beat_233_script = (
        "INT. ANTWERP OLD SCHELDT CUSTOMS VAULT - MAIN CHAMBER - MORNING (THURSDAY, JAN 14, 2027 - 10:00 AM CET / 4:00 AM EST / 3:00 AM CST)\n\n"
        "High arched limestone vaults echo with iron latches beneath Antwerp's harbor wall. "
        "Heavy riveted Chest ANT-1791-07 sits chained atop the central slate plinth beside "
        "Comptroller Cornelis Vermeulen, Director Alois Gruber, and censured Sebastian Rochefort. "
        "In the lawful public gallery stand uncompelled Mevrouw Lieve Peeters gripping Folio "
        "Seven and stiff, uncompelled Pieter De Vries beside Lake Geneva's glowing emerald lens. "
        + sc(
            "W",
            "location",
            "antwerp_old_scheldt_customs_vault",
            50,
            {
                "access_security": "guild_observer_pass_admitted_katarina_gabriel_celeste_peeters_and_geneva_camera",
                "atmosphere": "high_stakes_48_hour_antwerp_customs_vault_reckoning",
            },
            "Pieter De Vries's Guild Observer Pass admitted Katarina, Gabriel, Celeste, Mevrouw Peeters, and live Geneva cameras into Old Scheldt Customs Vault",
        )
        + "\n\nROCHEFORT\n"
        "Ten o'clock sharp, Senior Assessor Lindholm, Grafin von Sternberg, and Savannah! "
        "Remarkable persistence from Pieter De Vries's guild ink, though gallery passes do not "
        "unlock private Habsburg-Flemish customs chests. Under Antwerp Port Statute Four, "
        "unindexed colonial chest ANT-1791-07 lacks any surviving local clearance stamp and "
        "hereby transfers under sealed diplomatic carriage straight to neutral Zurich storage "
        "until Tuesday's appellate vote closes! Comptroller Vermeulen, stamp the carriage writ!\n\n"
        "GRUBER\n"
        "Observe how scrupulously Vienna honors every syllable of our January twelfth compact, "
        "Henrik: zero Georgian or Louisiana sanctuaries touched, zero mortal clerks coerced, "
        "strictly lawful European archival relocation signed by Antwerp's own customs desk. "
        "Unless Savannah places primary Berth Seven proof directly across this slate rail, "
        "this chest departs Antwerp at ten-twenty.\n\n"
        "DE VRIES\n"
        "Hold your Viennese watch, Director Gruber! As sitting Antwerp guild witness acting "
        "wholly on my own uncompelled authority, I enter formal Scheldt protest against moving "
        "any 1791 cargo chest off Flemish brick while our municipal historian holds Folio Seven "
        "three feet from your elbow!\n\n"
        "LINDHOLM (V.O.)\n"
        "Protest logged on Lake Geneva's permanent transcript, Chief Notary De Vries! Wait "
        "before touching those chains, Monsieur Rochefort. Sovereign Eighth Peer Bouchard and "
        "Katarina Petrova, Rotterdam and Antwerp claim Chest ANT-1791-07 carries zero local "
        "discharge index. You have eighteen minutes before my Bernese gavel must permit lawful "
        "customs relocation.\n\n"
        "HELENA (V.O.)\n"
        "Look straight behind Sebastian Rochefort's shoulder, Assessor Lindholm! Comptroller "
        "Vermeulen is standing right beside that iron chest wearing the exact 1715 brass key "
        "ring stamped onto Antwerp's municipal roll! Ask him why foreign wax is ordering Berth "
        "Seven out of Belgium!\n\n"
        "CELESTE\n"
        "And notice how quickly Monsieur Rochefort tried skipping past Antwerp's own public "
        "historian sitting three feet from my elbow, Assessor Lindholm! My 1919 Paris bank walks "
        "clean, my Beat One-Twenty censure sits honest on the wall, and not one iron bolt turns "
        "toward Zurich until Lake Geneva reads every sheet inside Chest ANT-1791-07!"
    )

    beat_233 = {
        "turn_metadata": {
            "beat_id": 233,
            "scene_title": "The Old Scheldt Customs Vault",
            "location_id": "antwerp_old_scheldt_customs_vault",
            "in_world_timestamp": "2027-01-14T09:00:00Z",
            "in_world_day_label": "Thursday, Jan 14, 2027 - 10:00 AM CET / 4:00 AM EST / 3:00 AM CST",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 15 minutes",
            "calendar_check": "Advances monotonically +13h15m from Beat 232 (2027-01-13T19:45:00Z -> 2027-01-14T09:00:00Z, Thu Jan 14, 10:00 AM CET / 4:00 AM EST / 3:00 AM CST).",
            "why_cut_here": "Brings every Antwerp, Rotterdam, Vienna, Geneva, Savannah, and New Orleans thread into the exact 48-hour vault room on live camera, cutting right at Henrik Lindholm's 18-minute deadline before Vermeulen's trigger fires.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gruber and Rochefort want Chest #ANT-1791-07 sealed onto a Zurich carriage by 10:20 AM; Katarina, Gabriel, and Celeste want Chest #ANT-1791-07 unbolted live under Henrik Lindholm's camera.",
                    "what_if_they_fail": "Chest #ANT-1791-07 leaves Antwerp for Zurich in 18 minutes, burying Clarisse's foundry deeds past Tuesday Jan 19.",
                    "why_now": "Thursday 10:00 AM CET is the exact 48-hour closed-door transfer hour tipped by Hendrikus de Groot in Beat 224.",
                },
                "value_charge_flip": "antwerp_vault_entry: won -> 18_minute_relocation_countdown",
                "active_opposition_and_clock": "18 minutes to Zurich carriage departure (10:20 AM CET); 122 hours to Tue Jan 19 noon CET Appellate Seat gavel.",
                "someone_behaves_badly": "Alois Gruber calmly cites Savannah's own daylight reciprocity rules while trying to strip Antwerp's 1791 chest off Belgian soil right in front of Pieter De Vries.",
            },
            "core_problem": "IS: Pieter De Vries broke Rochefort's outer lockout cleanly, YET Rochefort and Gruber still hold the inner relocation writ with 18 minutes left on Lindholm's watch; SHOULD: Force Vermeulen's 1715 pride to unbolt Chest #ANT-1791-07 live under Geneva's camera without touching one innocent Belgian mortal.",
            "pressure_and_dilemma": "Trigger Vermeulen cleanly while knowing Alois Gruber stands two paces away ready to slam down both Exception One patents.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "The 90-day North Sea salvage audit physically centers on riveted Chest #ANT-1791-07 inside Old Scheldt Customs Vault.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Zero innocent mortals touched in Antwerp; Harriet Hollis's Charleston Marine Safety Fund rides on this chest opening.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Katarina and Gabriel stand legally in Antwerp under European safe-conduct; Celeste's Paris bank stays free and Beat 120 censure intact.",
                },
                {
                    "trigger_id": "trg_s4_deschelde_1791_appellate_seat_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_willem_van_dijk", "npc_alois_gruber"],
                    "interaction_or_collision": "If Chest #ANT-1791-07 ships to Zurich at 10:20 AM, Savannah cannot prove De Schelde's discharge by Jan 19.",
                },
                {
                    "trigger_id": "trg_s4_vermeulen_scheldt_manifest_echo",
                    "status": "active_latent",
                    "targets": ["npc_cornelis_vermeulen"],
                    "interaction_or_collision": "Poised to fire the instant Katarina invokes Vermeulen's 1715 Berth Seven motto in Beat 234.",
                },
            ],
            "who_knows_what": {
                "npc_alois_gruber": {
                    "knows": [
                        "Pieter De Vries admitted Katarina, Gabriel, Celeste, and Mevrouw Peeters via Guild Observer Pass",
                        "Both Exception One patents and Article Six sit dry inside his leather folio",
                    ],
                    "falsely_believes": ["Katarina did not learn about his Exception One documents before entering"],
                    "hides": ["Patient anticipation waiting to see if Vermeulen breaks so Gruber can pivot straight to Article Six"],
                    "must_not_know": ["That Gabriel and Celeste hold Vermeulen's exact Exception Two release card"],
                },
                "npc_pieter_de_vries": {
                    "knows": [
                        "He entered a formal Scheldt guild protest wholly of his own free will",
                        "Mevrouw Peeters sits right beside him holding certified Folio Seven",
                    ],
                    "falsely_believes": ["Vermeulen will obey Gruber's relocation order out of pure greed"],
                    "hides": ["Fierce Antwerp guild anger watching Rochefort smuggle 1791 Flemish chests out to Zurich"],
                    "must_not_know": ["That Katarina planted a self-dissolving guild echo on Vermeulen last dusk"],
                },
                "npc_lieve_peeters": {
                    "knows": [
                        "Her certified Folio Seven proves Chest #ANT-1791-07 carries lawful 1791 municipal discharge",
                        "Lake Geneva's live cameras are recording every syllable",
                    ],
                    "falsely_believes": ["This is a high-stakes international maritime-heritage custody dispute"],
                    "hides": ["Eager historical curiosity to see the inside of Chest #ANT-1791-07 with her own eyes"],
                    "must_not_know": ["Anything about immortal compulsion or vampires"],
                },
            },
            "cause_and_effect": "Beat 232 saw Katarina refuse Gruber's Groenplaats off-ramp -> Because Pieter De Vries's Observer Pass admits them and Geneva's cameras into Old Scheldt Vault at 10:00 AM sharp -> Rochefort invokes Zurich relocation under an 18-minute Bernese clock, setting the stage for Vermeulen's trigger.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_pieter_de_vries",
                    "obvious_cliche_reaction": "Stay silent in the back row or smile warmly at Katarina.",
                    "original_chosen_reaction": "Stand stiffly aloof from Katarina while entering a blistering formal Scheldt guild protest straight into Gruber's face purely for Antwerp's honor.",
                    "new_light_reframe": "Reinforces his autonomous, unsentimental Flemish dignity.",
                    "voice_fingerprint_check": "Exact, formal Scheldt guild protest cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Ice-clear focus watching Gruber's calm hands resting on his calfskin folio beside Vermeulen.",
                    "whole_life_pressure": "Eighteen minutes on Henrik Lindholm's watch before Zurich carriages pull away.",
                    "sensory_perceptions": {
                        "sight": "Riveted salt-dark Chest #ANT-1791-07 chained atop cold slate under glowing Geneva lamps.",
                        "hearing": "Helena's sharp Savannah voice cutting through the limestone echo.",
                        "touch_and_kinesthetics": "Beat 59 scarred left palm resting steady on cold gallery slate.",
                        "smell": "Cold limestone, lamp oil, wet iron.",
                        "taste": "Crisp vault chill.",
                    },
                    "triggered_memories": ["Standing in Rotterdam's Scheepvaartkwartier Vault three days ago facing Willem van Dijk."],
                    "emotions": {
                        "surface_emotion": "razor_poised_alertness",
                        "hidden_underlying_emotion": "braced_anticipation_for_gruber_and_article_six",
                    },
                    "needs": ["Trigger Vermeulen cleanly without touching a single mortal", "Keep Gabriel and Celeste poised for Exception Two"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Steely readiness with De Groot's log and the Exception Two card poised inside his coat.",
                    "whole_life_pressure": "Keeping his eyes locked on Gruber's leather folio and Vermeulen's brass key ring.",
                    "sensory_perceptions": {
                        "sight": "Gruber's gloved fingers resting serenely beside Rochefort's carriage writ.",
                        "hearing": "Henrik Lindholm granting eighteen minutes on live wire.",
                        "touch_and_kinesthetics": "De Groot's brass-clipped log warm beneath his wool cuff.",
                        "smell": "Limestone damp and iron chain.",
                        "taste": "Sharp anticipation.",
                    },
                    "triggered_memories": ["Stepping forward with Celeste in Beat 221 to free Hendrikus de Groot cleanly."],
                    "emotions": {
                        "surface_emotion": "steady_watchful_command",
                        "hidden_underlying_emotion": "protective_focus_on_what_article_six_hides",
                    },
                    "needs": ["Fire Exception Two cleanly the second Gruber triggers Exception One"],
                    "intentions": "Stand one step behind Katarina ready to step onto the slate rail beside Celeste.",
                    "internal_monologue": "Look how calm Alois Gruber stays even with Pieter De Vries protesting and Lieve Peeters sitting right here. He wants that chest open almost as much as we do. Hold steady.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cool Parisian battle poise enjoying Rochefort's irritation at seeing Pieter De Vries's guild pass work.",
                    "whole_life_pressure": "Keeping her bare Beat 120 wrist steady beside Mevrouw Peeters's stamped Folio Seven.",
                    "sensory_perceptions": {
                        "sight": "Sebastian Rochefort glaring darkly at Pieter De Vries across the vault.",
                        "hearing": "Henrik Lindholm logging De Vries's protest verbatim.",
                        "touch_and_kinesthetics": "Exception Two card crisp inside her leather glove.",
                        "smell": "Wet slate and sealing wax.",
                        "taste": "Cold triumph.",
                    },
                    "triggered_memories": ["Standing in Savannah chambers watching Pieter De Vries expose Rochefort's Zurich bribe."],
                    "emotions": {
                        "surface_emotion": "razor_aristocratic_focus",
                        "hidden_underlying_emotion": "watchful_respect_for_grubers_calm",
                    },
                    "needs": ["Pair Folio Seven and De Groot's log cleanly on Exception Two"],
                    "intentions": "Keep Mevrouw Peeters ready to step forward the instant Vermeulen opens the lid.",
                    "internal_monologue": "Rochefort looks furious; Alois looks serene. Always watch the serene one in the room.",
                },
                {
                    "character_id": "npc_cornelis_vermeulen",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "trg_s4_vermeulen_scheldt_manifest_echo humming directly beneath his genuine Flemish irritation at Rochefort barking orders.",
                    "whole_life_pressure": "Heavy brass Berth Seven key warming inside his fist beside the iron hasp.",
                    "sensory_perceptions": {
                        "sight": "Pieter De Vries and Mevrouw Peeters watching from the public rail.",
                        "hearing": "Rochefort snapping at him to stamp the Zurich carriage writ.",
                        "touch_and_kinesthetics": "Brass key notches sharp against his palm.",
                        "smell": "Iron rust and cold stone.",
                        "taste": "Bitter pride.",
                    },
                    "triggered_memories": ["Last dusk on Berth Seven Quay swearing no Austrian wax silences Antwerp tolls."],
                    "emotions": {
                        "surface_emotion": "tight_jawed_flemish_stiffness",
                        "hidden_underlying_emotion": "simmering_indignation_at_rochefort",
                    },
                    "needs": ["Preserve Antwerp's Berth Seven ledger honor"],
                    "intentions": "Hold his stamp poised waiting to see whether Katarina calls Berth Seven's motto.",
                    "internal_monologue": "Order me around like a carriage groom in front of Pieter De Vries, Sebastian? One more word about foreign storage and I turn this key myself.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_233_script},
        "player_handoff": {
            "active_dilemma": "With 18 minutes left before Rochefort's Zurich carriage writ removes Chest #ANT-1791-07 off Flemish soil, Vermeulen stands beside the riveted iron chest while Gruber watches calmly from two paces away.",
            "prompt": "Invoke Vermeulen's 1715 Berth Seven motto calmly across the vault without glancing near Mevrouw Peeters, and brace for Gruber's Exception One counterstrike.",
        },
    }

    # =========================================================================
    # BEAT 234: Antwerp Old Scheldt Customs Vault - Berth Seven Unbolted
    # =========================================================================
    move_234 = (
        "Holding completely motionless eighteen minutes into the sitting at Thursday 10:18 AM CET "
        "without glancing once toward uncompelled Archivist Mevrouw Lieve Peeters or Pieter De "
        "Vries in the gallery, I keep my Beat 59 scarred left palm flat on the cold slate rail "
        "and ask Port Comptroller Cornelis Vermeulen calmly across the vault whether 'Schelde "
        "Tolls Bow to No Foreign Wax' truly permits Vienna and a censured Belgian banker to haul "
        "Antwerp's paid 1791 Berth Seven chest off to Zurich before Lake Geneva sees its "
        "interior. As trg_s4_vermeulen_scheldt_manifest_echo fires live and Vermeulen unbolts "
        "Chest #ANT-1791-07 under Henrik Lindholm's lens, I stay razor-still watching Director "
        "Alois Gruber and Sebastian Rochefort slam down Vienna's 1791 Habsburg-Antwerp Maritime "
        "Transfer Patent beside our 1791 Dover Privateer Indemnity to trip Exception One."
    )

    beat_234_script = (
        "INT. ANTWERP OLD SCHELDT CUSTOMS VAULT - MAIN CHAMBER - MORNING (THURSDAY, JAN 14, 2027 - 10:18 AM CET / 4:18 AM EST)\n\n"
        "Cornelis Vermeulen's hand freezes dead above Rochefort's carriage writ. Driving his heavy "
        "brass Berth Seven key straight into Chest ANT-1791-07's riveted lock, he wrenches the "
        "salt-dark iron lid wide beneath Geneva's glowing camera and lays two dry oilskin packets "
        "squarely on the slate plinth! "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s4_vermeulen_scheldt_manifest_echo",
            75,
            {
                "activation_status": "firing",
                "intensity_level": "peak_1715_scheldt_pride_collision_with_exception_1",
            },
            "trg_s4_vermeulen_scheldt_manifest_echo fired live forcing Vermeulen to unbolt Chest #ANT-1791-07 before Gruber tripped Exception One",
            trigger_id="trg_s4_vermeulen_scheldt_manifest_echo",
            targets=["npc_cornelis_vermeulen"],
        )
        + "\n\nVERMEULEN\n"
        "No! Schelde Tolls Bow to No Foreign Wax! Nobody ships a paid 1791 Berth Seven chest off "
        "Antwerp stone pretending my register lies empty! Read both packets live, Senior Assessor "
        "Lindholm: Clarisse Bouchard's original 1791 Savannah Foundry Deeds, bearing Antwerp's "
        "April fourth discharge wax, AND the original March 1791 Dutch Safe-Conduct Bond co-signed "
        "in wet ink by Katarina Petrova and Monsieur Gabriel!\n\n"
        "HELENA (V.O.)\n"
        "There they are, Beatrice! Clarisse's missing 1791 Savannah foundry deeds intact down to "
        "the seven-star seal! Look at that April fourth Antwerp discharge stamp right beside "
        "Berth Seven!\n\n"
        "ROCHEFORT\n"
        "Lock that iron lid this instant, Vermeulen! You violated closed-vault custody in front "
        "of Lake Geneva!\n\n"
        "Not a shred of fluster touches Director Alois Gruber's silver-bearded poise. Stepping "
        "smoothly beside the slate plinth, he lays Vienna's heavy black-and-gold 1791 "
        "Habsburg-Antwerp Maritime Transfer Patent directly beside the authentic wet-ink 1791 "
        "Dover Channel Privateer Indemnity bearing Katarina's and Gabriel's unmistakable cursive "
        "straight inside Vermeulen's sightline! "
        + sc(
            "W",
            "object",
            "obj_1791_deschelde_chest_contents",
            75,
            {
                "spatial_location": "old_scheldt_vault_slate_plinth_under_geneva_camera",
                "physical_condition": "exposed_clarisse_1791_savannah_foundry_deeds_plus_joint_katarina_gabriel_1791_safe_conduct_bond",
                "ownership_possession": "laid_on_open_camera_record_by_vermeulen",
            },
            "Vermeulen exposed Clarisse's 1791 Savannah foundry deeds and Katarina and Gabriel's joint 1791 Safe-Conduct Bond live on Geneva camera",
        )
        + "\n\nGRUBER\n"
        "Exquisite Flemish dusk work on Berth Seven Quay, Katarina Petrova, matching Rotterdam "
        "down to the tempo. Now look straight down at the slate, Cornelis: Vienna's authentic "
        "1791 Habsburg-Antwerp Maritime Transfer Patent paired with the wet-ink 1791 Dover "
        "Channel Privateer Indemnity co-signed by Katarina Petrova and Gabriel! Imperial transfer "
        "priority overrides local tolls immediately; seal Chest ANT-1791-07 shut!\n\n"
        "Cornelis Vermeulen snaps board-stiff staring at the Imperial crest beside the Dover "
        "indemnity, both hands clamping mechanically over the exposed oilskin packets to sweep "
        "them back under iron. "
        + sc(
            "M",
            "person_or_agent",
            "npc_cornelis_vermeulen",
            50,
            {
                "location": "antwerp_old_scheldt_customs_vault",
                "emotional": "prickly_flemish_guild_pride -> rigid_exception_one_imperial_suspension",
            },
            "Gruber's twin 1791 documents tripped Exception One suspending Vermeulen's disclosure mid-stride",
        )
        + "\n\nVERMEULEN\n"
        "1791 Habsburg-Antwerp Transfer Patent and Dover Privateer Indemnity verified! Statutory "
        "Imperial custody suspends my disclosure; I retract Chest ANT-1791-07 into sealed transfer!\n\n"
        "GABRIEL\n"
        "Too late to pull Clarisse's foundry deeds off Henrik Lindholm's lens, Alois! Celeste, "
        "step straight onto the slate rail with De Groot's log and Mevrouw Peeters's Folio Seven "
        "right now! Exception Two!"
    )

    beat_234 = {
        "turn_metadata": {
            "beat_id": 234,
            "scene_title": "Berth Seven Unbolted",
            "location_id": "antwerp_old_scheldt_customs_vault",
            "in_world_timestamp": "2027-01-14T09:18:00Z",
            "in_world_day_label": "Thursday, Jan 14, 2027 - 10:18 AM CET / 4:18 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "18 minutes",
            "calendar_check": "Advances monotonically +18m from Beat 233 (2027-01-14T09:00:00Z -> 2027-01-14T09:18:00Z, Thu Jan 14, 10:18 AM CET / 4:18 AM EST).",
            "why_cut_here": "Executes the full mechanical collision of trg_s4_vermeulen_scheldt_manifest_echo: Vermeulen opens Chest #ANT-1791-07 exposing Clarisse's foundry deeds and Katarina + Gabriel's 1791 bond on live Geneva camera, Gruber trips Exception One with chilling speed, and Gabriel cues Exception Two!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants Clarisse's foundry deeds and the 1791 bond on live Geneva camera; Gruber wants to slam Exception One across Vermeulen's wrists and seize procedural momentum.",
                    "what_if_they_fail": "Vermeulen sweeps the 1791 deeds back inside iron and Gruber seals the Zurich transfer.",
                    "why_now": "Two minutes remain before Rochefort's 10:20 AM carriage cutoff.",
                },
                "value_charge_flip": "chest_ant_1791_07: locked -> exposed_then_slammed_by_exception_1",
                "active_opposition_and_clock": "Gruber trips Exception One live; Gabriel and Celeste have seconds to fire Exception Two.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Clarisse's missing 1791 Savannah foundry deeds and Katarina + Gabriel's 1791 bond just hit Geneva's lens, YET Gruber tripped Exception One to snap Vermeulen rigid; SHOULD: Fire Exception Two immediately to free Vermeulen cleanly and let uncompelled Peeters and De Vries lock the deeds into daylight.",
            "pressure_and_dilemma": "Free Vermeulen cleanly on Exception Two while bracing for the Article Six strike Gruber still holds behind his eyes.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Clarisse's authentic 1791 Savannah foundry deeds with April 4 Antwerp discharge wax just entered Geneva camera view.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Zero innocent mortals touched in Antwerp; proof directly supports Harriet Hollis's merged Jan 19 docket.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "All zero-mortal-compulsion bounds scrupulously preserved during Vermeulen's disclosure.",
                },
                {
                    "trigger_id": "trg_s4_deschelde_1791_appellate_seat_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_willem_van_dijk", "npc_alois_gruber"],
                    "interaction_or_collision": "Chest #ANT-1791-07's interior is now visible on Geneva's camera record.",
                },
                {
                    "trigger_id": "trg_s4_vermeulen_scheldt_manifest_echo",
                    "status": "firing",
                    "targets": ["npc_cornelis_vermeulen"],
                    "interaction_or_collision": "Fired live forcing Vermeulen to unbolt Chest #ANT-1791-07, immediately colliding with Gruber's Exception One (1791 Habsburg Patent + Dover Indemnity).",
                },
            ],
            "who_knows_what": {
                "npc_alois_gruber": {
                    "knows": [
                        "Katarina anticipated his 1791 Exception One documents and still forced the chest onto Geneva's camera",
                        "Once Exception Two frees Vermeulen, the 1791 Safe-Conduct Bond stays exposed right where Gruber wants Article Six read aloud",
                    ],
                    "falsely_believes": ["Savannah cannot assemble the three-corner 1791 Tri-Port Discharge Stamp by Jan 19"],
                    "hides": ["Chilled tactical readiness to read Article Six straight onto Henrik Lindholm's permanent docket in Beat 235"],
                    "must_not_know": ["That Frau Ingrid Steiner already found the three-petal Berth Seven spine rubbing in Savannah"],
                },
                "npc_cornelis_vermeulen": {
                    "knows": [
                        "He opened Chest #ANT-1791-07 in front of Lake Geneva's camera",
                        "Gruber's twin 1791 Imperial patents just locked his wrist back over the iron lid",
                    ],
                    "falsely_believes": ["His conflicted impulses are purely statutory tug-of-war between Antwerp tolls and Imperial transfer priority"],
                    "hides": ["Deep professional distress at being caught between Vienna and Antwerp in front of Pieter De Vries"],
                    "must_not_know": ["That Gabriel and Celeste are about to dissolve his trigger cleanly in thirty seconds"],
                },
                "npc_sebastian_rochefort": {
                    "knows": [
                        "Vermeulen exposed Clarisse's foundry deeds before Gruber tripped Exception One",
                        "His Zurich carriage relocation is collapsing on live camera",
                    ],
                    "falsely_believes": ["Exception One still lets him slam the chest shut and carry it out"],
                    "hides": ["Hot Flemish fury realizing Gruber is already pivoting past his relocation scheme"],
                    "must_not_know": ["That uncompelled Pieter De Vries is about to corroborate Mevrouw Peeters against him"],
                },
            },
            "cause_and_effect": "Beat 233 gave them 18 minutes before Zurich relocation -> Because Katarina invokes Vermeulen's 1715 motto firing trg_s4_vermeulen_scheldt_manifest_echo -> Chest #ANT-1791-07 opens onto live Geneva camera before Gruber trips Exception One, cueing Gabriel and Celeste for Beat 235's Exception Two.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Panic when Chest #ANT-1791-07 opens in front of Geneva's camera.",
                    "original_chosen_reaction": "Compliment Katarina's dusk timing with glacial calm while snapping down both 1791 Imperial documents to trip Exception One cleanly.",
                    "new_light_reframe": "Shows Gruber plays two moves deeper than Rochefort at all times.",
                    "voice_fingerprint_check": "Unruffled, razor-precise Austrian aristocrat.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Surge of lucid focus seeing Clarisse's seven-star 1791 foundry deeds and her own March 1791 cursive exposed under bright lamp glow.",
                    "whole_life_pressure": "Watching Gruber's serene eyes instead of Rochefort's anger as Exception Two prepares to land.",
                    "sensory_perceptions": {
                        "sight": "Dry oilskin packets spreading across dark slate beside the black-and-gold 1791 Habsburg Patent.",
                        "hearing": "Helena's triumphant Savannah call over the vault speaker and Gabriel cueing Exception Two.",
                        "touch_and_kinesthetics": "Beat 59 scarred left palm steady on cold stone.",
                        "smell": "Salt-aged vellum, old oilskin, cold iron.",
                        "taste": "Electric clarity.",
                    },
                    "triggered_memories": ["Beat 220 in Rotterdam's Admiralty Vault when Van Dijk slammed down the 1602 VOC Seal."],
                    "emotions": {
                        "surface_emotion": "ice_clear_poise",
                        "hidden_underlying_emotion": "braced_readiness_for_grubers_next_move",
                    },
                    "needs": ["Step cleanly back so Gabriel and Celeste dissolve Vermeulen to expired on Exception Two"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp recognition seeing his own 1791 cursive on the Dover indemnity beside Clarisse's foundry deeds.",
                    "whole_life_pressure": "Moving smoothly onto the slate rail beside Celeste before Vermeulen closes the lid.",
                    "sensory_perceptions": {
                        "sight": "Vermeulen's stiff hands hovering over the open iron chest.",
                        "hearing": "Rochefort shouting and Gruber staying ominously smooth.",
                        "touch_and_kinesthetics": "De Groot's log and the cream Exception Two card solid in his fingers.",
                        "smell": "Cold stone and parchment.",
                        "taste": "Sharp adrenaline.",
                    },
                    "triggered_memories": ["Speaking Exception Two beside Celeste in Rotterdam four days ago."],
                    "emotions": {
                        "surface_emotion": "decisive_tactical_speed",
                        "hidden_underlying_emotion": "quiet_pride_honoring_the_open_cards_oath",
                    },
                    "needs": ["Speak Exception Two cleanly with Celeste and bring uncompelled Mevrouw Peeters forward"],
                    "intentions": "Step straight to the plinth with Celeste to dissolve Vermeulen cleanly to expired.",
                    "internal_monologue": "Gruber barely blinked when those deeds hit the camera. Free Vermeulen clean right now and watch Gruber's hands.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Razor parliamentary thrill watching Clarisse's deeds surface right in Sebastian Rochefort's face.",
                    "whole_life_pressure": "Keeping Mevrouw Peeters's stamped Folio Seven aligned straight beneath Geneva's lens.",
                    "sensory_perceptions": {
                        "sight": "Authentic April 1791 Antwerp discharge wax gleaming on Clarisse's foundry deeds.",
                        "hearing": "Gabriel calling Exception Two across the limestone vault.",
                        "touch_and_kinesthetics": "Leather gloves steady on Folio Seven.",
                        "smell": "Aged wax and harbor iron.",
                        "taste": "Crisp vindication.",
                    },
                    "triggered_memories": ["Freeing Hendrikus de Groot in Beat 221 to save her 1919 Paris bank."],
                    "emotions": {
                        "surface_emotion": "fierce_parliamentary_momentum",
                        "hidden_underlying_emotion": "sharp_suspicion_of_grubers_serene_smile",
                    },
                    "needs": ["Dissolve Vermeulen cleanly and let Peeters and De Vries bury Rochefort's Zurich transfer"],
                    "intentions": "Step onto the slate rail beside Gabriel with Folio Seven.",
                    "internal_monologue": "Your Zurich carriage is dead, Sebastian. Now let us free Vermeulen clean and hear what Alois Gruber is really smiling about.",
                },
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Formidable composure executing his two-layer defense exactly as planned.",
                    "whole_life_pressure": "Timing Article Six for the exact second Henrik Lindholm accepts the 1791 Safe-Conduct Bond onto open record.",
                    "sensory_perceptions": {
                        "sight": "Gabriel and Celeste stepping forward carrying De Groot's log and Folio Seven.",
                        "hearing": "Rochefort's flustered shout contrasting with Lindholm's focused silence.",
                        "touch_and_kinesthetics": "Gloved fingertip resting calmly one inch from Article Six's lower seal.",
                        "smell": "Cold stone and old vellum.",
                        "taste": "Measured precision.",
                    },
                    "triggered_memories": ["Willem van Dijk flipping Acquittance #NL-1791-09 over in Rotterdam three days ago."],
                    "emotions": {
                        "surface_emotion": "glacial_statesman_calm",
                        "hidden_underlying_emotion": "keen_intellectual_anticipation",
                    },
                    "needs": ["Let Geneva authenticate the chest contents, then lock Article Six straight onto Katarina and Gabriel's 1791 bond"],
                    "intentions": "Concede Rochefort's Zurich relocation cleanly the instant Exception Two fires, and pivot straight to Article Six.",
                    "internal_monologue": "Let Sebastian fume over his Zurich carriage; the real lock sits inked across the bottom third of Katarina and Gabriel's own March 1791 Safe-Conduct Bond.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_234_script},
        "player_handoff": {
            "active_dilemma": "Vermeulen exposed Clarisse's missing 1791 Savannah foundry deeds and your joint 1791 Safe-Conduct Bond live on camera before Gruber tripped Exception One to slam the lid shut.",
            "prompt": "Yield the floor to Gabriel, Celeste, uncompelled Mevrouw Peeters, and uncompelled Pieter De Vries to fire Exception Two cleanly, and brace for Director Alois Gruber's Article Six counter-blade.",
        },
    }

    # =========================================================================
    # BEAT 235: Antwerp Old Scheldt Customs Vault - Clean Discharge and Article Six
    # =========================================================================
    move_235 = (
        "Stepping one clean pace back from the slate rail fourteen minutes later at Thursday "
        "10:32 AM CET with both hands open and zero compulsion touching a single mortal in the "
        "gallery, I yield the floor smoothly to Gabriel and Celeste as they lay Hendrikus de "
        "Groot's 1791 docking log flush beside uncompelled Archivist Mevrouw Lieve Peeters's "
        "certified Folio Seven and speak Exception Two aloud, 'Scheldt Berth Seven, April 1791, "
        "Clean Discharge,' dissolving trg_s4_vermeulen_scheldt_manifest_echo cleanly to expired. "
        "Watching uncompelled Mevrouw Peeters and uncompelled Pieter De Vries authenticate "
        "Clarisse's recovered 1791 foundry deeds to kill Rochefort's Zurich relocation raid "
        "permanently, I hold razor-still the instant Director Alois Gruber slides his silver "
        "finger across Article Six at the bottom of my and Gabriel's 1791 Safe-Conduct Bond."
    )

    beat_235_script = (
        "INT. ANTWERP OLD SCHELDT CUSTOMS VAULT - MAIN CHAMBER - MORNING (THURSDAY, JAN 14, 2027 - 10:32 AM CET / 4:32 AM EST)\n\n"
        "Gabriel and Celeste stride cleanly to the slate plinth, pressing Hendrikus de Groot's "
        "1791 docking log flush beside Mevrouw Lieve Peeters's certified Folio Seven beneath "
        "Geneva's bright lens. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s4_vermeulen_scheldt_manifest_echo",
            75,
            {
                "activation_status": "active -> expired",
                "constraints_or_safeguards": "dissolved_cleanly_via_exception_2_zero_innocent_mortals_compelled",
            },
            "Gabriel and Celeste spoke Exception Two beside De Groot's log and Folio Seven, dissolving trg_s4_vermeulen_scheldt_manifest_echo cleanly to expired",
            trigger_id="trg_s4_vermeulen_scheldt_manifest_echo",
            targets=["npc_cornelis_vermeulen"],
        )
        + "\n\nGABRIEL\n"
        "Scheldt Berth Seven, April 1791, Clean Discharge! Keep your 1791 Habsburg wax dry, "
        "Alois; we do not need a comptroller's wrist when Antwerp's own municipal archivist and "
        "sitting guild notary are standing three feet behind us!\n\n"
        "Cornelis Vermeulen blinks twice as every trace of mechanical stiffness drains cleanly "
        "out of his posture. Wholly clear-headed and uncompelled again, he steps back from the "
        "iron chest in stunned, quiet Flemish shock. Uncompelled Mevrouw Lieve Peeters and "
        "uncompelled Pieter De Vries step crisply forward together to the lens. "
        + sc(
            "M",
            "person_or_agent",
            "npc_cornelis_vermeulen",
            50,
            {
                "location": "antwerp_old_scheldt_customs_vault",
                "emotional": "rigid_exception_one_imperial_suspension -> clear_headed_shaken_flemish_autonomy",
                "psychological_defense": "compulsion_dissolved_cleanly_zero_residue_mind_fully_restored",
            },
            "Cornelis Vermeulen snapped 100% free and uncompelled via Exception Two",
        )
        + "\n\nPEETERS\n"
        "Verified under Antwerp municipal seal, Assessor Lindholm! Clarisse Bouchard's 1791 "
        "Savannah foundry deeds match Folio Seven Stamp ANT-1791-07 down to the quill line!\n\n"
        "DE VRIES\n"
        "And authenticated on Scheldt Guild record! Monsieur Rochefort's Zurich relocation writ "
        "is dead fraud! Not one sheet from Chest ANT-1791-07 leaves Antwerp for Zurich!\n\n"
        "LINDHOLM (V.O.)\n"
        "Authenticated! Sebastian Rochefort's closed-door Zurich relocation is PERMANENTLY "
        "DENIED! Clarisse Bouchard's 1791 Savannah foundry deeds stand intercepted and saved on "
        "open Geneva record!\n\n"
        "Across the slate plinth, Sebastian Rochefort goes ash-pale; yet Director Alois Gruber "
        "does not lose one millimeter of glacial poise. Stepping smoothly beneath Henrik "
        "Lindholm's camera, Gruber taps the bottom embossed wax seal of Katarina and Gabriel's "
        "authentic March 1791 joint Safe-Conduct Bond. "
        + sc(
            "M",
            "person_or_agent",
            "npc_alois_gruber",
            50,
            {
                "location": "antwerp_old_scheldt_customs_vault",
                "emotional": "razor_pragmatic_testing -> lethal_article_six_counterstrike",
                "knowledge_gained": "zurich_relocation_killed_while_article_six_entered_on_live_geneva_record",
            },
            "Alois Gruber conceded Rochefort's relocation smoothly and sprang Imperial-Admiralty Article Six straight onto Katarina and Gabriel's 1791 bond",
        )
        + "\n\nGRUBER\n"
        "Haus Bruckner concedes Zurich relocation with compliments, Assessor Lindholm; honest "
        "Antwerp craft wins the morning. Now kindly read Article Six stamped across the lower "
        "third of Katarina Petrova and Monsieur Gabriel's own March 1791 Safe-Conduct Bond: "
        "'Discharged under wartime Imperial Channel seal subject to final Tri-Port Brass "
        "Discharge Counterfoil uniting Savannah, Rotterdam, and Antwerp. Failing physical "
        "presentation of the complete 1791 Tri-Port Discharge Stamp prior to final adjournment, "
        "both named signatories incur Permanent European Maritime Exclusion AND residual salvage "
        "appellate jurisdiction vests in Vienna and Rotterdam!' Five days until Tuesday noon, "
        "Katarina Petrova. Produce the complete 1791 Tri-Port Brass Stamp in Lake Geneva, or "
        "neither you nor Gabriel ever sets boot on European soil again!"
    )

    beat_235 = {
        "turn_metadata": {
            "beat_id": 235,
            "scene_title": "Clean Discharge and Article Six",
            "location_id": "antwerp_old_scheldt_customs_vault",
            "in_world_timestamp": "2027-01-14T09:32:00Z",
            "in_world_day_label": "Thursday, Jan 14, 2027 - 10:32 AM CET / 4:32 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "14 minutes",
            "calendar_check": "Advances monotonically +14m from Beat 234 (2027-01-14T09:18:00Z -> 2027-01-14T09:32:00Z, Thu Jan 14, 10:32 AM CET / 4:32 AM EST).",
            "why_cut_here": "Delivers Season 4 Act III's textbook 'Yes, But At a Steep Cost' climax reversal: Vermeulen dissolves cleanly to expired via Exception Two, uncompelled Peeters + De Vries save Clarisse's foundry deeds and kill Rochefort's Zurich raid forever, AND Gruber turns their own exposed 1791 bond into an Article Six European Exclusion knife aimed straight at Tue Jan 19 noon CET!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina, Gabriel, and Celeste want Vermeulen freed cleanly and Clarisse's foundry deeds saved from Zurich; Gruber wants Article Six locked onto Henrik Lindholm's permanent Geneva record threatening both Katarina and Gabriel with permanent European Exclusion.",
                    "what_if_they_fail": "Failing to assemble the 1791 Tri-Port Brass Discharge Stamp by Tue Jan 19 noon CET bars BOTH Katarina and Gabriel from Europe permanently and awards Vienna + Rotterdam the Joint Appellate Seat.",
                    "why_now": "Chest #ANT-1791-07 just opened on Geneva's live lens, placing Article Six straight into Henrik Lindholm's hands.",
                },
                "value_charge_flip": "zurich_raid_defeated: + -> dual_european_exclusion_threat_via_article_6",
                "active_opposition_and_clock": "Alois Gruber's Article Six Tri-Port Stamp demand; 121.5h to Tue Jan 19 noon CET Season 4 Finale.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Clarisse's 1791 Savannah foundry deeds are rescued from Zurich and Vermeulen walks free with zero innocent mortals compelled, YET Gruber just weaponized Article Six on Katarina and Gabriel's own 1791 bond; SHOULD: Lock the recovered deeds and bond into Neutral Triple-Seal Court Custody today so nobody can tamper with them before Tuesday, and hunt all three corners of the 1791 Tri-Port Brass Stamp.",
            "pressure_and_dilemma": "Even winning Antwerp's vault left their hard-won European safe-conduct dangling by a 236-year-old brass stamp split across three ports.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Clarisse's 1791 Savannah foundry deeds are intercepted and saved on open record; Rochefort's Zurich relocation dies permanently.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Zero innocent mortals compelled across Antwerp; Harriet Hollis's Charleston Marine Safety Fund remains bound to Tue Jan 19.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Article Six now directly tests Katarina and Gabriel's joint European safe-conduct through Tue Jan 19 noon CET.",
                },
                {
                    "trigger_id": "trg_s4_deschelde_1791_appellate_seat_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_willem_van_dijk", "npc_alois_gruber"],
                    "interaction_or_collision": "Gruber ties De Schelde's final discharge directly to presenting the physical 1791 Tri-Port Brass Stamp in Lake Geneva on Jan 19.",
                },
                {
                    "trigger_id": "trg_s4_vermeulen_scheldt_manifest_echo",
                    "status": "expired_explicitly",
                    "targets": ["npc_cornelis_vermeulen"],
                    "interaction_or_collision": "Dissolved cleanly to expired via Exception Two spoken by Gabriel and Celeste beside De Groot's log and Folio Seven; Cornelis Vermeulen is now 100% free and uncompelled.",
                },
            ],
            "who_knows_what": {
                "npc_cornelis_vermeulen": {
                    "knows": [
                        "His mind is 100% clear and free again after Exception Two",
                        "Rochefort's Zurich relocation failed and Gruber pivoted instantly to Article Six",
                    ],
                    "falsely_believes": ["Gruber actually values Antwerp's customs statutes"],
                    "hides": ["Shaken Flemish relief that Antwerp's deeds did not leave for Zurich"],
                    "must_not_know": ["What Pieter De Vries noticed stamped inside the iron lid of Chest #ANT-1791-07"],
                },
                "npc_pieter_de_vries": {
                    "knows": [
                        "Clarisse's foundry deeds are saved from Zurich on open record",
                        "An empty triangular brass mortise sits recessed inside Chest #ANT-1791-07's iron lid",
                    ],
                    "falsely_believes": ["Gruber will win Tuesday unless someone traces all three brass corners of that triangular mortise"],
                    "hides": ["Quiet resolve to take a clean charcoal rubbing of the lid's triangular mortise before sealing the chest into neutral custody"],
                    "must_not_know": ["That Frau Ingrid Steiner already found one three-petal corner rubbing in Savannah"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Clarisse's foundry deeds are saved from Zurich and Vermeulen walked free cleanly",
                        "Article Six threatens both him and Katarina with permanent European Maritime Exclusion unless they produce the 1791 Tri-Port Discharge Stamp by Tue Jan 19",
                    ],
                    "falsely_believes": ["The 1791 Tri-Port Stamp may be buried in another Dutch vault"],
                    "hides": ["Flash of fierce protective grit refusing to let Europe lock a border bar over them again"],
                    "must_not_know": ["That Pieter De Vries just spotted the empty triangular brass mortise inside the chest lid"],
                },
            },
            "cause_and_effect": "Beat 234 saw Gruber trip Exception One over Chest #ANT-1791-07 -> Because Gabriel and Celeste fire Exception Two dissolving Vermeulen cleanly while Peeters and De Vries save Clarisse's foundry deeds -> Rochefort's Zurich raid dies permanently, and Gruber pivots onto Article Six demanding the 1791 Tri-Port Brass Stamp by Tue Jan 19 noon CET.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Shout furiously when his Zurich relocation writ gets rejected.",
                    "original_chosen_reaction": "Concede Rochefort's relocation gracefully and turn the very parchment Katarina fought to expose into a surgical Article Six trap.",
                    "new_light_reframe": "Demonstrates why Alois Gruber is the sharpest antagonist in the entire 240-beat saga.",
                    "voice_fingerprint_check": "Silk-smooth Viennese legal jujitsu.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp relief that Clarisse's foundry deeds are safe and Vermeulen walks free, instantly edged by cold clarity over Gruber's Article Six blade.",
                    "whole_life_pressure": "Securing Neutral Triple-Seal Custody over Chest #ANT-1791-07 before Gruber or Rochefort can touch the oilskin packets again.",
                    "sensory_perceptions": {
                        "sight": "Article Six's embossed Imperial wax gleaming beneath Henrik Lindholm's live Geneva lens.",
                        "hearing": "Lindholm permanently denying Rochefort's Zurich transfer and Gruber reciting European Maritime Exclusion.",
                        "touch_and_kinesthetics": "Beat 59 scarred palm cool beside Gabriel's steady wrist.",
                        "smell": "Cold stone, old oilskin, river damp.",
                        "taste": "Iron resolve.",
                    },
                    "triggered_memories": ["Frau Ingrid Steiner describing a three-petal Flemish brass corner mark sewn inside Whitaker's 1790 spine yesterday."],
                    "emotions": {
                        "surface_emotion": "composed_unflinching_focus",
                        "hidden_underlying_emotion": "electric_connection_to_ingrid_steiners_three_petal_clue",
                    },
                    "needs": ["Lock Chest #ANT-1791-07 into Geneva-Antwerp Neutral Triple-Seal Custody today", "Trace all three corners of the 1791 Tri-Port Brass Stamp"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Fierce, unhurried grit refusing to let Vienna bolt a fresh European border bar onto them two weeks after Beat 187.",
                    "whole_life_pressure": "Making sure Neutral Triple-Seal Custody locks down Chest #ANT-1791-07 at Pieter De Vries's Guildhouse this afternoon.",
                    "sensory_perceptions": {
                        "sight": "Vermeulen stepping back clear-eyed while Rochefort goes ash-pale beside serene Alois Gruber.",
                        "hearing": "Gruber threatening Permanent European Maritime Exclusion on live Geneva wire.",
                        "touch_and_kinesthetics": "Closed Beat 1 silver watch steady inside his coat.",
                        "smell": "Limestone chill and old vellum.",
                        "taste": "Bitter iron.",
                    },
                    "triggered_memories": ["Hearing Henrik Lindholm permanently vacate his Beat 23 Austrian customs bar on Dec 26."],
                    "emotions": {
                        "surface_emotion": "granite_composure",
                        "hidden_underlying_emotion": "fierce_determination_to_keep_europe_open_beside_katarina",
                    },
                    "needs": ["Get Henrik Lindholm to seal Chest #ANT-1791-07 into neutral Triple-Seal Custody", "Find the 1791 Tri-Port Brass Stamp"],
                    "intentions": "Back Katarina's neutral-custody motion immediately and coordinate with Pieter De Vries.",
                    "internal_monologue": "We saved Clarisse's foundry deeds, killed Rochefort's Zurich raid, freed Vermeulen clean, and Alois Gruber still tried bolting a fresh European bar across both our names. Wait until he learns Ingrid Steiner found a three-petal brass rubbing in Savannah.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cold, impressed respect for Gruber's pivot coupled with fierce determination to lock Chest #ANT-1791-07 under Henrik Lindholm's seal.",
                    "whole_life_pressure": "Drafting the Geneva-Antwerp Triple-Seal Custody compact before afternoon court closes.",
                    "sensory_perceptions": {
                        "sight": "Mevrouw Peeters standing proud beside uncompelled Pieter De Vries.",
                        "hearing": "Gruber setting a five-day countdown straight to Lake Geneva.",
                        "touch_and_kinesthetics": "Folio Seven crisp inside her gloved fingers.",
                        "smell": "Cold stone and antique ink.",
                        "taste": "Sharp Parisian grit.",
                    },
                    "triggered_memories": ["Standing on Geneva's back bench drafting neutral Dual-Key Escrow in Beat 174."],
                    "emotions": {
                        "surface_emotion": "icy_parliamentary_focus",
                        "hidden_underlying_emotion": "grudging_respect_for_how_cleanly_katarina_freed_vermeulen",
                    },
                    "needs": ["Co-sign Neutral Triple-Seal Court Custody at the Scheldt Guildhouse this afternoon"],
                    "intentions": "Demand Henrik Lindholm transfer Chest #ANT-1791-07 directly into Pieter De Vries's neutral guild custody until Tuesday's Geneva convoy.",
                    "internal_monologue": "Always the chess master, Alois. Fine: we lock that chest under triple neutral seals at Pieter De Vries's guildhouse this afternoon so neither Vienna nor Antwerp touches a sheet before Tuesday.",
                },
                {
                    "character_id": "npc_pieter_de_vries",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Wholly uncompelled Scheldt guild pride blazing cleanly as he spots the empty triangular brass mortise inside the raised iron lid.",
                    "whole_life_pressure": "Preparing Antwerp's neutral guild vault for Henrik Lindholm's triple-seal transfer at 2:10 PM.",
                    "sensory_perceptions": {
                        "sight": "Empty recessed three-corner brass mortise set flush inside Chest #ANT-1791-07's inner iron lid.",
                        "hearing": "Gruber demanding a three-port brass discharge stamp by Tuesday noon.",
                        "touch_and_kinesthetics": "Fountain pen and wax-rubbing tissue resting crisp inside his waistcoat.",
                        "smell": "Iron salt and antique oilskin.",
                        "taste": "Dry Flemish satisfaction.",
                    },
                    "triggered_memories": ["Inspecting 1791 Scheldt cast-brass guild seals during his first century in Antwerp."],
                    "emotions": {
                        "surface_emotion": "stiff_impartial_rectitude",
                        "hidden_underlying_emotion": "quiet_guild_satisfaction_spotting_the_lid_mortise",
                    },
                    "needs": ["Take a clean charcoal rubbing of the chest lid's empty triangular mortise before sealing Chest #ANT-1791-07"],
                    "intentions": "Host the 2:10 PM Neutral Triple-Seal Custody signing at the Scheldt Guildhouse and hand Gabriel the mortise rubbing without sentimentality.",
                    "internal_monologue": "Look inside that iron lid, Alois Gruber, since your Viennese eyes stayed glued to the parchment: a three-corner recessed brass mortise cut clean into Antwerp iron. One hundred percent impartial guild record demands I log a rubbing of that cavity before we seal the chest.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_235_script},
        "player_handoff": {
            "active_dilemma": "You freed Vermeulen cleanly on Exception Two and killed Rochefort's Zurich raid forever saving Clarisse's foundry deeds, yet Director Alois Gruber just invoked Article Six on your and Gabriel's March 1791 bond threatening permanent European Maritime Exclusion unless you deliver the 1791 Tri-Port Brass Stamp by Tue Jan 19 noon CET.",
            "prompt": "Convene at Antwerp's Scheldt Maritime Guildhouse at 2:10 PM CET under Henrik Lindholm's live Geneva bench to lock Chest #ANT-1791-07 into Neutral Triple-Seal Court Custody and hear what Pieter De Vries spotted inside the iron lid.",
        },
    }

    # =========================================================================
    # BEAT 236: Antwerp Scheldt Maritime Guildhouse - The Triple-Seal Custody Compact
    # (PLANTS NEW SEASON 4 ACT III TRIGGER #1: trg_s4_antwerp_1791_safe_conduct_bond_escrow)
    # =========================================================================
    move_236 = (
        "Advancing three hours and thirty-eight minutes to Thursday afternoon at 2:10 PM CET "
        "(8:10 AM EST / 7:10 AM CST) inside Antwerp's dark-oak Scheldt Maritime Guildhouse while "
        "live monitors unite Senior Assessor Henrik Lindholm and Grafin Mathilde von Sternberg "
        "in Lake Geneva with Sovereign Eighth Peer Helena, Magistrate Beatrice Moreau, Frau "
        "Ingrid Steiner, and Dr. Camille Bouchard-Dupre across the Atlantic, I step openly under "
        "my sole true legal name beside Gabriel and censured Celeste. Co-entering "
        "trg_s4_antwerp_1791_safe_conduct_bond_escrow onto permanent Geneva-Antwerp record on a "
        "118-hour clock expiring Tuesday Jan 19 noon CET, we seal Clarisse's rescued 1791 "
        "Savannah foundry deeds and my joint 1791 Safe-Conduct Bond inside Neutral Triple-Seal "
        "Court Custody held jointly by Lindholm, Sternberg, and uncompelled Pieter De Vries, "
        "watching closely as De Vries slides one crisp charcoal rubbing across the oak rail."
    )

    beat_236_script = (
        "INT. ANTWERP SCHELDT MARITIME GUILDHOUSE - AFTERNOON (THURSDAY, JAN 14, 2027 - 2:10 PM CET / 8:10 AM EST / 7:10 AM CST)\n\n"
        "Three fresh wax ribbons, Bernese crimson, Sternberg silver-fox, and Antwerp Scheldt "
        "gold, lock riveted Chest ANT-1791-07 inside neutral steel straps under live diplomatic "
        "cameras. Uncompelled Pieter De Vries blots his signature dry beside Katarina's and "
        "Gabriel's real names without offering a single smile. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s4_antwerp_1791_safe_conduct_bond_escrow",
            75,
            {
                "name": "Antwerp 1791 Safe-Conduct Bond & Foundry Deeds Triple-Seal Escrow (118-Hour Clock)",
                "activation_status": "active",
                "cooldown_or_timer_hours": 118.0,
                "condition": (
                    "One-hundred-eighteen-hour (118h) Geneva-Antwerp Neutral Triple-Seal Court "
                    "Custody compact expiring Tuesday Jan 19, 2027 at 12:00 PM CET: Clarisse's "
                    "rescued 1791 Savannah foundry deeds and Katarina + Gabriel's March 1791 "
                    "Safe-Conduct Bond ride under neutral Lindholm-Sternberg-De Vries seals to "
                    "Lake Geneva. Delivering the complete interlocking 1791 Tri-Port Brass "
                    "Discharge Stamp by Tue Jan 19 noon CET extinguishes Article Six forever, "
                    "locks permanent European safe-conduct for both Katarina and Gabriel, kills "
                    "Vienna's North Sea Appellate Seat, and triggers Harriet Hollis's treble "
                    "Charleston restitution; failing triggers Article Six Permanent European "
                    "Maritime Exclusion against BOTH Katarina and Gabriel."
                ),
                "exceptions": [
                    "Exception 1: Any tampering with Triple-Seal Court Custody, breach of Bull Street 1790 Patent or Camille's 1842 Gulf Sanctuary Annex, or compulsion of any innocent mortal forfeits the offending party's entire Geneva standing instantly.",
                    "Exception 2: Zero innocent mortals may be compelled anywhere across Georgia, South Carolina, Louisiana, Belgium, the Netherlands, or Switzerland; Celeste's 1919 Paris bank stays free and Beat 120 censure intact.",
                ],
                "hard_invariants": [
                    "Zero innocent mortals may be compelled anywhere",
                    "Bull Street 1790 Patent, Camille's 1842 Gulf Sanctuary Annex, and 18,000 oz Bi-River Public Preservation Endowment remain permanently inviolate",
                    "Celeste's Beat 120 Two-Year Enforcement Censure stays scrupulously intact while her 1919 Paris bank remains unencumbered",
                ],
                "intensity_driver": "118h_article_six_tri_port_brass_stamp_countdown_to_jan_19",
            },
            "Katarina, Gabriel, Celeste, Lindholm, Sternberg, and uncompelled Pieter De Vries co-entered trg_s4_antwerp_1791_safe_conduct_bond_escrow on a 118-hour clock to Tue Jan 19 noon CET",
            trigger_id="trg_s4_antwerp_1791_safe_conduct_bond_escrow",
            targets=["pc_katarina", "npc_gabriel", "npc_celeste", "npc_alois_gruber", "npc_willem_van_dijk"],
        )
        + "\n\nLINDHOLM (V.O.)\n"
        "Neutral Triple-Seal Court Custody entered and logged at two-fourteen Central European! "
        "One hundred and eighteen hours remain until Tuesday January nineteenth at twelve noon "
        "sharp inside Lake Geneva's High Seat Chamber! Neither Alois Gruber nor Sebastian "
        "Rochefort may touch Chest ANT-1791-07 before my gavel strikes. Deliver the complete "
        "1791 Tri-Port Brass Discharge Stamp Tuesday noon, Katarina Petrova and Monsieur "
        "Gabriel, and Article Six dies forever. Fail, and Permanent European Maritime Exclusion "
        "locks both your names off this continent!\n\n"
        "STERNBERG (V.O.)\n"
        "Countersigned by House Sternberg! And hear me plain, Antwerp and Savannah: I am tired "
        "of chasing fragments across three winter ports. Bring me complete physical metal on "
        "Tuesday noon, not clever courtroom footnotes!\n\n"
        "CELESTE\n"
        "Recorded clean from Antwerp with my 1919 Paris bank untouched and my Beat One-Twenty "
        "censure bolted squarely on the wall, Mathilde. Five days to match 1791 brass across "
        "three cities.\n\n"
        "As the Geneva camera dims to standby, wholly uncompelled Pieter De Vries slides one "
        "crisp charcoal tissue rubbing straight across his oak desk strictly toward Gabriel's "
        "hand, refusing to soften his stiff Flemish glare toward Katarina. "
        + sc(
            "W",
            "object",
            "obj_antwerp_lid_triangular_mortise_rubbing",
            50,
            {
                "spatial_location": "gabriel_coat_pocket_antwerp",
                "physical_condition": "charcoal_rubbing_of_recessed_triangular_brass_mortise_inside_chest_ant_1791_07_lid",
                "ownership_possession": "logged_and_shared_impartially_by_uncompelled_pieter_de_vries",
            },
            "Uncompelled Pieter De Vries logged and handed Gabriel a charcoal rubbing of the recessed triangular brass mortise inside Chest #ANT-1791-07's lid",
        )
        + "\n\nDE VRIES\n"
        "Do not thank me, Madame Petrova; impartial guild inventory requires logging every "
        "recessed cavity before sealing an iron lid. Look at that charcoal geometry, Monsieur "
        "Gabriel: a recessed triangular brass mortise milled straight into the underside of "
        "Chest ANT-1791-07's lid, divided into three interlocking corner bevels! Whatever sealed "
        "Savannah, Rotterdam, and Antwerp in 1791 was cast in three separate pieces so no single "
        "harbor ever held all three!\n\n"
        "HELENA (V.O.)\n"
        "Wait a second! Three interlocking brass corners?! Frau Ingrid Steiner's 1790 Whitaker "
        "spine rubbing is a three-petal corner bevel, Camille's Delfshaven ironwork has a "
        "four-notch bevel, AND Mevrouw Peeters holds Antwerp's Berth Seven roll! Fax Pieter's "
        "triangular rubbing straight to Savannah and New Orleans tonight!"
    )

    beat_236 = {
        "turn_metadata": {
            "beat_id": 236,
            "scene_title": "The Triple-Seal Custody Compact",
            "location_id": "antwerp_scheldt_guildhouse",
            "in_world_timestamp": "2027-01-14T13:10:00Z",
            "in_world_day_label": "Thursday, Jan 14, 2027 - 2:10 PM CET / 8:10 AM EST / 7:10 AM CST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 38 minutes",
            "calendar_check": "Advances monotonically +3h38m from Beat 235 (2027-01-14T09:32:00Z -> 2027-01-14T13:10:00Z, Thu Jan 14, 2:10 PM CET / 8:10 AM EST / 7:10 AM CST).",
            "why_cut_here": "Plants NEW Season 4 Act III Trigger #1 (trg_s4_antwerp_1791_safe_conduct_bond_escrow, 118h clock -> Tue Jan 19 noon CET) protecting Clarisse's rescued foundry deeds while raising personal European stakes to the limit, AND rewards zero-mortal-compulsion integrity with Pieter De Vries's triangular mortise rubbing connecting Savannah, New Orleans, and Antwerp!",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina, Gabriel, and Celeste want Chest #ANT-1791-07 locked cleanly out of Gruber's hands under neutral Geneva-Antwerp custody; Sternberg and Lindholm want physical proof of the 1791 Tri-Port Brass Stamp by Tuesday noon.",
                    "what_if_they_fail": "Article Six permanently excludes BOTH Katarina and Gabriel from Europe and hands Vienna + Rotterdam the Appellate Seat on Tue Jan 19.",
                    "why_now": "118 hours remain to Tue Jan 19 noon CET, and Chest #ANT-1791-07 must be sealed for diplomatic transport to Lake Geneva today.",
                },
                "value_charge_flip": "missing_tri_port_stamp: impossible_ghost -> geometric_three_corner_blueprint",
                "active_opposition_and_clock": "118h on trg_s4_antwerp_1791_safe_conduct_bond_escrow (Tue Jan 19 noon CET); Gruber and Van Dijk preparing a transatlantic counterstroke.",
                "someone_behaves_badly": "Pieter De Vries slides the priceless triangular mortise rubbing strictly to Gabriel while frostily telling Katarina not to thank him.",
            },
            "core_problem": "IS: Chest #ANT-1791-07 is safely locked in Triple-Seal Custody and Pieter De Vries just handed them the triangular geometry linking Savannah, New Orleans, and Antwerp, YET they must assemble all three physical corners before Tue Jan 19 noon CET while guarding Charleston; SHOULD: Transmit the rubbing to Savannah and New Orleans tonight and brace for Van Dijk's counter-move.",
            "pressure_and_dilemma": "Hold three cities and two continents together under a 118-hour clock without letting Gruber or Van Dijk peel off Charleston or Savannah.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Rescued 1791 foundry deeds enter neutral Triple-Seal Court Custody headed to Lake Geneva.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Harriet Hollis's treble Charleston fund remains coupled directly into Tuesday Jan 19's Geneva outcome.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Zero innocent mortals compelled across Belgium; Celeste's Paris bank stays free and Beat 120 censure intact.",
                },
                {
                    "trigger_id": "trg_s4_deschelde_1791_appellate_seat_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_willem_van_dijk", "npc_alois_gruber"],
                    "interaction_or_collision": "118h remain to Tue Jan 19 noon CET; now directly linked with the newly planted Triple-Seal Escrow compact.",
                },
                {
                    "trigger_id": "trg_s4_antwerp_1791_safe_conduct_bond_escrow",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_celeste", "npc_alois_gruber", "npc_willem_van_dijk"],
                    "interaction_or_collision": "Newly planted 118-hour Neutral Triple-Seal Court Custody compact locking Chest #ANT-1791-07 en route to Lake Geneva and governing Article Six's European Exclusion stakes through Tue Jan 19 noon CET.",
                },
            ],
            "who_knows_what": {
                "npc_pieter_de_vries": {
                    "knows": [
                        "He holds Antwerp's neutral gold seal on Chest #ANT-1791-07",
                        "His impartial charcoal rubbing gave Gabriel the recessed three-corner brass geometry inside the lid",
                    ],
                    "falsely_believes": ["He has discharged his final duty to Antwerp's guild cleanly"],
                    "hides": ["Quiet Flemish pride knowing his impartial inventory may have just cracked Gruber's 236-year trap"],
                    "must_not_know": ["That Willem van Dijk is already wiring an emergency buyout to Charleston behind their backs"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Chest #ANT-1791-07 is sealed out of Gruber's reach under Lindholm, Sternberg, and De Vries",
                        "The missing 1791 Tri-Port Brass Stamp fits a three-corner interlocking triangular mortise",
                    ],
                    "falsely_believes": ["They have a quiet Friday ahead to cross-match the three corners with Savannah and New Orleans"],
                    "hides": ["Fierce determination refusing to let Article Six lock him out of Europe again"],
                    "must_not_know": ["That Willem van Dijk is about to file an Emergency North Sea-Charleston Cross-Stay tomorrow morning"],
                },
                "npc_helena": {
                    "knows": [
                        "Clarisse's 1791 foundry deeds are safe inside Triple-Seal Custody",
                        "Pieter De Vries's triangular mortise matches Ingrid Steiner's three-petal spine rubbing and Camille's Delfshaven notch",
                    ],
                    "falsely_believes": ["Charleston's docket is quietly settled until Tuesday noon"],
                    "hides": ["Excited craft focus ready to pull Clarisse's 1790 brass seal and Ingrid's rubbing under her Bull Street lamp tonight"],
                    "must_not_know": ["That Van Dijk's Dutch legal counsel is driving onto King Street Wharf tomorrow morning with $140,000 cash"],
                },
            },
            "cause_and_effect": "Beat 235 saved Clarisse's foundry deeds yet exposed Article Six -> Because Katarina, Gabriel, Celeste, Lindholm, Sternberg, and uncompelled De Vries seal Chest #ANT-1791-07 into trg_s4_antwerp_1791_safe_conduct_bond_escrow while De Vries shares the triangular lid mortise rubbing -> Savannah, New Orleans, and Antwerp gain the exact geometric blueprint needed to hunt the 1791 Tri-Port Brass Stamp before Tue Jan 19.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_pieter_de_vries",
                    "obvious_cliche_reaction": "Finally melt and call Katarina a friend.",
                    "original_chosen_reaction": "Stay impeccably stiff toward Katarina and pass the triangular mortise rubbing strictly to Gabriel under impartial guild inventory rules.",
                    "new_light_reframe": "Keeps Pieter De Vries's voice and emotional boundaries 100% consistent across Seasons 3 and 4.",
                    "voice_fingerprint_check": "Dry, exact Flemish guild-record diction.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Clear exhilaration seeing Ingrid Steiner's three-petal spine rubbing click conceptually into Pieter De Vries's triangular mortise.",
                    "whole_life_pressure": "Transmitting De Vries's rubbing cleanly to Savannah and New Orleans before evening.",
                    "sensory_perceptions": {
                        "sight": "Three fresh wax ribbons sealing dark iron straps across Chest #ANT-1791-07.",
                        "hearing": "Helena's spark of recognition ringing over the transatlantic wire.",
                        "touch_and_kinesthetics": "Beat 59 scarred palm cool after setting her wet-ink signature cleanly on the compact.",
                        "smell": "Warm sealing wax, dark oak, winter rain.",
                        "taste": "Sharp triumph mixed with taut focus.",
                    },
                    "triggered_memories": ["Mating Beat 1's sapphire brooch and Adeline's bronze counter-seal into the silver Gulf key in Beat 175."],
                    "emotions": {
                        "surface_emotion": "razor_focused_momentum",
                        "hidden_underlying_emotion": "deep_satisfaction_that_craft_and_restraint_unlocked_de_vries",
                    },
                    "needs": ["Transmit the triangular mortise rubbing tonight", "Check Antwerp's Felixpakhuis brass dies with Mevrouw Peeters"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Grounded pride accepting De Vries's impartial rubbing and realizing Clarisse Bouchard built a three-city lock Gruber never spotted.",
                    "whole_life_pressure": "Getting the rubbing scanned and wired to Helena, Ingrid Steiner, and Camille before 6:00 PM CET.",
                    "sensory_perceptions": {
                        "sight": "Crisp charcoal triangle showing three interlocking corner bevels.",
                        "hearing": "Mathilde von Sternberg demanding complete physical metal in Geneva Tuesday.",
                        "touch_and_kinesthetics": "Tissue rubbing delicate and dry between his fingers.",
                        "smell": "Charcoal dust and melted gold guild wax.",
                        "taste": "Crisp winter resolve.",
                    },
                    "triggered_memories": ["Watching Helena and Marcel match the 34mm diagonal copper bevel in Beat 108."],
                    "emotions": {
                        "surface_emotion": "steady_determined_focus",
                        "hidden_underlying_emotion": "fierce_hope_seeing_article_sixs_weak_point",
                    },
                    "needs": ["Wire the rubbing to Savannah and New Orleans immediately", "Give Katarina one unmasked hearthlit evening tonight"],
                    "intentions": "Escort Katarina and Celeste straight back to Old Town Inn to scan and wire De Vries's rubbing.",
                    "internal_monologue": "Three interlocking brass corners across three ports. Clarisse Bouchard never trusted a single empire with the whole key, and Pieter De Vries just handed us the exact blueprint Gruber missed.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Crisp satisfaction watching Chest #ANT-1791-07 locked cleanly out of Alois Gruber's grasp.",
                    "whole_life_pressure": "Booking their weekend diplomatic rail link from Antwerp straight to Lake Geneva ahead of Tuesday noon.",
                    "sensory_perceptions": {
                        "sight": "Bernese, Sternberg, and Scheldt seals cooling neat across riveted iron.",
                        "hearing": "Henrik Lindholm certifying the 118-hour countdown.",
                        "touch_and_kinesthetics": "Gloved hand tucking her signed copy of the Triple-Seal Compact into her folio.",
                        "smell": "Sealing wax and oak polish.",
                        "taste": "Dry Parisian relish.",
                    },
                    "triggered_memories": ["Co-signing Neutral Dual-Key Escrow in Beat 174 to protect her Paris bank."],
                    "emotions": {
                        "surface_emotion": "cool_commanding_poise",
                        "hidden_underlying_emotion": "quiet_amusement_at_pieter_de_vriess_stiff_decency",
                    },
                    "needs": ["Wire Mevrouw Peeters to inspect Felixpakhuis's 1791 brass harbor dies", "Reserve Lake Geneva rail passes"],
                    "intentions": "Transmit De Vries's rubbing and message Mevrouw Peeters tonight.",
                    "internal_monologue": "One hundred and eighteen hours to Lake Geneva, Clarisse's deeds locked safe, and Pieter De Vries just slipped us the lid geometry right under Alois Gruber's nose. Let us see what Felixpakhuis holds.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_willem_van_dijk",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cold Dutch pragmatism pivoting straight across the Atlantic now that Antwerp's Zurich relocation failed.",
                    "whole_life_pressure": "Coordinating his Charleston maritime counsel overnight to hit Harriet Hollis before Friday 9:00 AM EST.",
                    "sensory_perceptions": {
                        "sight": "Encrypted dispatch confirming Rochefort's Antwerp relocation died while Gruber locked Article Six.",
                        "hearing": "Rain tapping Rotterdam's Scheepvaartkwartier slate windows.",
                        "touch_and_kinesthetics": "Silver fountain pen signing an emergency $140,000 Charleston settlement authorization.",
                        "smell": "Cold river air and black ink.",
                        "taste": "Bitter Dutch tea.",
                    },
                    "triggered_memories": ["Watching Harriet Hollis denounce Bram Vermeer on East Bay Street in Beat 204."],
                    "emotions": {
                        "surface_emotion": "clinical_dutch_calculation",
                        "hidden_underlying_emotion": "sharp_urgency_to_kill_charlestons_treble_audit",
                    },
                    "needs": ["Buy Harriet Hollis out privately tomorrow morning so Eleanor Rutledge severs Charleston from Tuesday's European hearing"],
                    "intentions": "File an Emergency North Sea-Charleston Cross-Stay at sunrise EST backed by a $140,000 private cash waiver aimed at Harriet Hollis.",
                    "internal_monologue": "Alois held the European line with Article Six, yet Rotterdam cannot afford Charleston's treble marine-fraud discovery opening our 1790-1986 books. Offer Miss Hollis double Katarina's money at dawn and split South Carolina cleanly off Tuesday's docket.",
                    "offscreen_activity": "Wires his Charleston maritime counsel an Emergency North Sea-Charleston Cross-Stay and a $140,000 private cash settlement waiver to serve Harriet Hollis and Commissioner Eleanor Rutledge Friday morning.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_236_script},
        "player_handoff": {
            "active_dilemma": "Clarisse's rescued 1791 foundry deeds and your joint Safe-Conduct Bond are locked inside Neutral Triple-Seal Court Custody on a 118-hour clock to Tue Jan 19 noon CET, and Pieter De Vries just slipped Gabriel the triangular lid mortise rubbing.",
            "prompt": "Wire De Vries's triangular rubbing to Savannah and New Orleans tonight, share a quiet unmasked evening above Antwerp's gables with Gabriel, and brace for Friday morning's Atlantic wire.",
        },
    }

    return [
        (move_233, beat_233),
        (move_234, beat_234),
        (move_235, beat_235),
        (move_236, beat_236),
    ]


def _build_beats_237_to_240() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 237-240: Earned unmasked night above Antwerp's gables fading into
    Van Dijk's Charleston Cross-Stay alarm; uncompelled Harriet Hollis tearing up
    Rotterdam's $140,000 private waiver on live four-city camera; planting NEW Trigger
    #2 (trg_s4_triport_1791_charleston_restitution_convergence) locking all four cities
    onto one indivisible Tue Jan 19 noon CET Geneva gavel; and Beat 240's Act III Curtain
    breakthrough assembling the 1791 Tri-Port Brass Stamp blueprint across three cities as
    Gruber, Van Dijk, Rochefort, and Weiss converge early on Lake Geneva."""

    # =========================================================================
    # BEAT 237: Antwerp Old Town Inn Parlor - Hearthlight Above the Scheldt
    # (50% non-graphic soft-erotic adult prose / 50% crisp HBO fade-to-black)
    # =========================================================================
    move_237 = (
        "Advancing eight hours and twenty-five minutes to Thursday night at 10:35 PM CET inside "
        "our quiet, candlelit Antwerp Old Town Inn parlor after wiring Pieter De Vries's "
        "triangular lid mortise rubbing straight to Helena, Frau Ingrid Steiner, and Camille, I "
        "set that crisp charcoal triangle beside Gabriel's closed Beat 1 silver pocket watch "
        "and our signed Triple-Seal Custody compact. Stepping cleanly into Gabriel's unhurried "
        "embrace while winter snow drifts past Flemish gables without letting Alois Gruber's "
        "Article Six threat chill a single inch between us, I guide his warm palms beneath my "
        "silk collar as slow kisses trace jaw, throat, collarbone, and parted lips in quiet "
        "shared breath and equal parity, before fading cleanly to black straight into Friday "
        "morning at 7:30 AM CET as Celeste raps sharply on our door holding steaming black "
        "coffee and Beatrice Moreau's urgent dawn cable from Savannah."
    )

    beat_237_script = (
        "INT. ANTWERP OLD TOWN INN PARLOR - NIGHT (THURSDAY, JAN 14, 2027 - 10:35 PM CET)\n\n"
        "Warm hearth light glows off Flemish oak beside Gabriel's closed Beat 1 silver pocket "
        "watch and Pieter De Vries's charcoal triangle. Gabriel slips dark wool carefully past "
        "Katarina's healed right forearm, cupping her face in both warm palms as his thumb "
        "brushes gently beneath her jawline. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "antwerp_old_town_inn_parlor",
                "emotional": "steady_determined_focus -> deeply_anchored_unmasked_antwerp_devotion",
            },
            "Gabriel met Katarina in unhurried consenting closeness after Antwerp's vault clash without letting Article Six rattle them",
        )
        + "\n\nGABRIEL\n"
        "Clarisse's foundry deeds are locked away from Alois Gruber, Vermeulen walked out "
        "clear-headed, zero Belgian mortals were touched, and Pieter De Vries just handed us "
        "three brass corners Gruber forgot existed. Not a bad Thursday for two people Vienna "
        "tried banning off this continent.\n"
        "Put Tuesday's clock outside our latch until sunrise, love. Come flush into my hands "
        "while the stove holds warmth against the snow. Let my mouth linger slow along your jaw "
        "and down the warm curve of your throat, kissing soft across the hollow above your "
        "collarbone while my palms slide warm down your waist, hips, and back beneath silk. Easy "
        "across your knitted Beat One-Nineteen left ribs and your healed Bayou forearm; feel how "
        "steady your breath runs against my parted lips when neither of us hides a single scar.\n\n"
        "Katarina rests her Beat 59 scarred left palm warm across his chest over his permanent "
        "silver rib line as unhurried kisses and gentle caresses deepen in amber firelight. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "antwerp_old_town_inn_parlor",
                "emotional": "razor_focused_momentum -> centered_unshielded_closeness_in_antwerp",
            },
            "Katarina met Gabriel in unguarded adult parity before fading cleanly into Friday morning's Charleston alarm",
        )
        + "\n\nGABRIEL\n"
        "No Austrian border bars survive this week, Katarina Petrova. Stay warm right here "
        "against me until Belgian morning finds the shutters.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. ANTWERP OLD TOWN INN PARLOR - MORNING (FRIDAY, JAN 15, 2027 - 7:30 AM CET / 1:30 AM EST)\n\n"
        "Pale Friday light stripes two steaming coffee mugs as Celeste steps briskly through "
        "the opened door slapping Beatrice Moreau's crimson-header Savannah cable onto oak. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            25,
            {
                "location": "antwerp_old_town_inn_parlor",
                "emotional": "cool_commanding_poise -> razor_transatlantic_alert",
                "knowledge_gained": "van_dijk_filed_charleston_cross_stay_offering_harriet_hollis_140k_private_buyout",
            },
            "Celeste delivered Beatrice and Arthur's dawn warning of Willem van Dijk's Charleston Cross-Stay and $140,000 buyout bid",
        )
        + "\n\nCELESTE\n"
        "Wake up fast, both of you; Willem van Dijk did not sleep a wink in Rotterdam! One hour "
        "ago his Charleston maritime counsel filed an Emergency North Sea-Charleston Cross-Stay "
        "before Commissioner Eleanor Rutledge AND walked onto King Street Wharf offering Harriet "
        "Hollis one hundred forty thousand cash privately to sign a full waiver dropping her "
        "Charleston Dockworkers' Marine Safety Fund! Rutledge opens a live four-city video "
        "hearing at three-twenty our time today. Let us find out whether Dutch cash can buy "
        "South Carolina grit.\n\n"
        "GABRIEL\n"
        "Willem van Dijk never met Harriet Hollis on burned pilings, Celeste. Pour three cups "
        "while I send Pieter De Vries's triangular rubbing over to Mevrouw Peeters before noon; "
        "we will watch Charleston answer Rotterdam in bright daylight at three-twenty."
    )

    beat_237 = {
        "turn_metadata": {
            "beat_id": 237,
            "scene_title": "Hearthlight Above the Scheldt",
            "location_id": "antwerp_old_town_inn_parlor",
            "in_world_timestamp": "2027-01-15T06:30:00Z",
            "in_world_day_label": "Friday, Jan 15, 2027 - 7:30 AM CET / 1:30 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "17 hours 20 minutes",
            "calendar_check": "Advances monotonically +17h20m across Thu Jan 14 night (10:35 PM CET) -> FADE OUT/IN -> Fri Jan 15 morning (7:30 AM CET / 2027-01-15T06:30:00Z).",
            "why_cut_here": "Delivers Season 4 Act III's second earned 50% non-graphic soft-erotic adult prose / 50% crisp HBO fade-to-black sequence before cutting directly into Willem van Dijk's ruthless $140,000 Charleston Cross-Stay buyout ambush.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel want one unmasked night anchored in equal parity after Antwerp's vault clash; Willem van Dijk wants to peel Harriet Hollis off Tuesday's European hearing with double private cash.",
                    "what_if_they_fail": "If Harriet Hollis accepts $140,000 cash, Charleston severs from Tuesday's Geneva gavel and Rotterdam escapes treble 1986 marine-fraud discovery.",
                    "why_now": "Commissioner Rutledge opens the live four-city video sitting at 3:20 PM CET (9:20 AM EST) today.",
                },
                "value_charge_flip": "hearth_calm: + -> transatlantic_buyout_ambush",
                "active_opposition_and_clock": "Willem van Dijk's $140,000 Charleston Cross-Stay; 100.5h to Tue Jan 19 noon CET Season 4 Finale.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Willem van Dijk tries using clean private cash to buy out Harriet Hollis without touching a single mortal mind; SHOULD: Trust Harriet Hollis's own uncompelled Lowcountry integrity to stand on principle rather than trying to manipulate Charleston.",
            "pressure_and_dilemma": "Watch from four thousand miles away while Van Dijk offers an ordinary working marine surveyor more than double Katarina's restitution to walk away.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Van Dijk's Charleston Cross-Stay aims directly at shielding Rotterdam's 1790-1986 reinsurance books from treble discovery.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Directly under attack by Van Dijk's $140,000 private buyout bid ahead of Friday 9:20 AM EST.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Zero innocent mortals compelled across Charleston, Savannah, or Antwerp.",
                },
                {
                    "trigger_id": "trg_s4_deschelde_1791_appellate_seat_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_willem_van_dijk", "npc_alois_gruber"],
                    "interaction_or_collision": "100.5h remain to Tue Jan 19 noon CET.",
                },
                {
                    "trigger_id": "trg_s4_antwerp_1791_safe_conduct_bond_escrow",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_celeste", "npc_alois_gruber", "npc_willem_van_dijk"],
                    "interaction_or_collision": "Chest #ANT-1791-07 rests secure under Lindholm-Sternberg-De Vries neutral seals while Savannah and New Orleans analyze the triangular rubbing.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Van Dijk filed a Charleston Cross-Stay offering Harriet Hollis $140,000 private cash",
                        "Commissioner Rutledge convened a live four-city sitting at 3:20 PM CET today",
                    ],
                    "falsely_believes": ["Harriet might legitimately consider taking $140,000 for her family's rebuilt brokerage"],
                    "hides": ["Quiet respect for Harriet Hollis whatever choice she freely makes"],
                    "must_not_know": ["That Harriet Hollis already made up her mind the moment she saw Rotterdam's letterhead"],
                },
                "npc_celeste": {
                    "knows": [
                        "Van Dijk is desperate enough to spend $140,000 cash trying to keep Maas Exchange's 1986 books shut",
                        "They have nearly eight hours before the 3:20 PM CET video sitting to let Mevrouw Peeters search Felixpakhuis",
                    ],
                    "falsely_believes": ["Most ordinary mortals take double cash when European bankers wave it"],
                    "hides": ["Genuine skepticism that an unpaid harbor safety fund can outbid $140,000"],
                    "must_not_know": ["How fiercely Harriet Hollis despises Bram Vermeer and Rotterdam's Maas Exchange"],
                },
            },
            "cause_and_effect": "Beat 236 sealed Chest #ANT-1791-07 into neutral custody -> Because Rotterdam realizes Antwerp's relocation failed and strikes across the Atlantic with a $140,000 Charleston buyout Cross-Stay -> Katarina, Gabriel, and Celeste brace for Friday afternoon's live four-city Charleston sitting.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Assume Harriet Hollis will automatically heroically reject the money.",
                    "original_chosen_reaction": "Deliver Beatrice's cable with dry four-century realism wondering straight out loud whether Dutch cash will buy South Carolina grit.",
                    "new_light_reframe": "Makes Harriet Hollis's actual uncompelled choice in Beat 238 land with twice the emotional punch.",
                    "voice_fingerprint_check": "Crisp, unsentimental Parisian banker realism.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep grounded calm from unmasked closeness beside Gabriel shifting into crisp protective alertness over Charleston.",
                    "whole_life_pressure": "Coordinating Mevrouw Peeters's Felixpakhuis brass-die check this morning ahead of Charleston's 3:20 PM CET hearing.",
                    "sensory_perceptions": {
                        "sight": "Hearth light softening snow at night, giving way to gray Friday sun across Beatrice's crimson cable header.",
                        "hearing": "Celeste's sharp morning warning about Van Dijk's $140,000 Charleston offer.",
                        "touch_and_kinesthetics": "Warmth of Gabriel's wrist beside her coffee cup.",
                        "smell": "Oak smoke, linen, strong Belgian coffee.",
                        "taste": "Rich dark coffee.",
                    },
                    "triggered_memories": ["Standing on King Street Wharf planks in Beat 200 watching Harriet Hollis refuse her handshake with unshakeable pride."],
                    "emotions": {
                        "surface_emotion": "steady_watchful_clarity",
                        "hidden_underlying_emotion": "quiet_faith_in_harriet_holliss_backbone",
                    },
                    "needs": ["Attend Charleston's 3:20 PM CET live sitting cleanly with zero manipulation", "Keep Savannah and Antwerp aligned on the triangular rubbing"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep steadiness anchored in Beat 237's unarmored night paired with sharp respect for Harriet Hollis's free choice.",
                    "whole_life_pressure": "Checking whether Helena and Ingrid Steiner matched Pieter De Vries's triangular rubbing overnight.",
                    "sensory_perceptions": {
                        "sight": "Beatrice's cable stamped beside Pieter De Vries's charcoal triangle.",
                        "hearing": "Celeste citing $140,000 cash aimed straight at King Street Wharf.",
                        "touch_and_kinesthetics": "Buttoned white linen crisp over his silver rib scar.",
                        "smell": "Fresh coffee and cool Belgian winter air.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Harriet Hollis looking straight through Katarina's open hands on King Street Wharf."],
                    "emotions": {
                        "surface_emotion": "calm_grounded_readiness",
                        "hidden_underlying_emotion": "quiet_admiration_for_harriet_hollis",
                    },
                    "needs": ["Keep Katarina steady ahead of 3:20 PM CET", "Check in with Mevrouw Peeters this morning"],
                    "intentions": "Pour three cups and send Mevrouw Peeters a copy of De Vries's triangular rubbing before noon.",
                    "internal_monologue": "Willem van Dijk thinks $140,000 buys off a working marine surveyor whose father lost two lighters to Bram Vermeer's lie. Wait until Rotterdam meets Harriet Hollis at three-twenty.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Wary four-century European cynicism testing whether an ordinary mortal actually turns down $140,000.",
                    "whole_life_pressure": "Coordinating Lake Geneva's parliamentary bench for a 6:15 PM CET convergence lock right after Charleston rules.",
                    "sensory_perceptions": {
                        "sight": "Beatrice's crimson Savannah cable lying flat on oak.",
                        "hearing": "Antwerp morning church bells rolling across frosty roofs.",
                        "touch_and_kinesthetics": "Warm coffee porcelain in her ungloved hand.",
                        "smell": "Roast coffee and dry hearth ash.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Seeing Arthur Pendelton endorse her own Emory cashier's check straight back to Geneva in Beat 17."],
                    "emotions": {
                        "surface_emotion": "skeptical_brisk_focus",
                        "hidden_underlying_emotion": "secret_hope_charleston_holds_the_line",
                    },
                    "needs": ["Get Mevrouw Peeters inspecting Felixpakhuis's 1791 brass dies today", "Lock Geneva's 6:15 PM convergence docket"],
                    "intentions": "Send Peeters the triangular rubbing scan and prepare the 3:20 PM CET video bridge.",
                    "internal_monologue": "Arthur Pendelton handed back my cashier's check in Savannah; let us see if Harriet Hollis has that exact same Lowcountry granite when Rotterdam waves $140,000.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_237_script},
        "player_handoff": {
            "active_dilemma": "Willem van Dijk just filed an Emergency North Sea-Charleston Cross-Stay offering Harriet Hollis $140,000 private cash to drop her Charleston Dockworkers' Marine Safety Fund before Tuesday's Geneva gavel.",
            "prompt": "Open the live four-city video bridge at 3:20 PM CET (9:20 AM EST) with zero interference, and watch wholly uncompelled Harriet Hollis and Commissioner Eleanor Rutledge answer Rotterdam's buyout.",
        },
    }

    # =========================================================================
    # BEAT 238: Antwerp Old Town Inn Parlor - Unbought on King Street Wharf
    # =========================================================================
    move_238 = (
        "Advancing seven hours and fifty minutes after delivering Pieter De Vries's triangular "
        "mortise rubbing to uncompelled Mevrouw Lieve Peeters at Felixpakhuis to Friday "
        "afternoon at 3:20 PM CET (9:20 AM EST / 8:20 AM CST), I take my seat openly under my "
        "sole true legal name beside Gabriel and Celeste before the glowing four-city diplomatic "
        "video monitor uniting Antwerp, Charleston Harbor Exchange, Savannah, and New Orleans. "
        "Keeping my Beat 59 scarred left palm flat on oak with zero velvet persuasion and zero "
        "compulsion anywhere near South Carolina, I watch wholly uncompelled Harriet Hollis and "
        "Commissioner Eleanor Rutledge answer Willem van Dijk's $140,000 Cross-Stay in full "
        "daylight."
    )

    beat_238_script = (
        "INT. ANTWERP OLD TOWN INN PARLOR - AFTERNOON (FRIDAY, JAN 15, 2027 - 3:20 PM CET / 9:20 AM EST / 8:20 AM CST)\n\n"
        "Four diplomatic panels glow crisp across the oak table: Antwerp, sunlit Charleston "
        "Harbor Exchange, Savannah's Whitaker gallery (Helena, Beatrice, Arthur, Ingrid Steiner, "
        "Margot, Marcel, Lukas), and Camille's New Orleans ironwork studio. On Charleston's "
        "screen, Willem van Dijk's local admiralty counsel sets a crisp Dutch settlement folder "
        "and certified $140,000 bank draft beside uncompelled Harriet Hollis's weathered oilskin "
        "sleeve. "
        + sc(
            "M",
            "person_or_agent",
            "npc_harriet_hollis",
            50,
            {
                "location": "charleston_harbor_exchange",
                "emotional": "dignified_lowcountry_resolve -> fierce_unbought_working_harbor_pride",
                "knowledge_gained": "rotterdam_offered_140k_private_waiver_to_bury_1986_marine_fraud_discovery",
            },
            "Wholly uncompelled Harriet Hollis rejected Willem van Dijk's $140,000 private buyout on live four-city camera",
        )
        + "\n\nHARRIET (V.O.)\n"
        "Hold your fountain pen right where it sits, counselor. Tell Syndic Willem van Dijk in "
        "Rotterdam I read every single clause of his one-hundred-forty-thousand-dollar private "
        "waiver. Double Miss Petrova's civil restitution, payable before noon today, on one "
        "slimy Dutch condition: I seal Bram Vermeer's Folio Nineteen forever and dissolve my "
        "petition for a Charleston Dockworkers' Marine Safety Fund!\n\n"
        "With unhurried, deliberate salt-crusted hands, Harriet Hollis lifts the crisp Dutch "
        "private waiver straight into the camera frame and tears it cleanly down the middle, "
        "dropping both halves square atop Rotterdam's certified check. "
        + sc(
            "M",
            "person_or_agent",
            "npc_eleanor_rutledge",
            50,
            {
                "location": "charleston_harbor_exchange",
                "emotional": "incorruptible_south_carolina_granite -> crisp_judicial_finality",
                "knowledge_gained": "denied_van_dijks_emergency_cross_stay_keeping_charleston_locked_to_jan_19",
            },
            "Uncompelled Commissioner Eleanor Rutledge denied Willem van Dijk's Cross-Stay permanently on open South Carolina record",
        )
        + "\n\nHARRIET (V.O.)\n"
        "My father spent twenty years hauling honest cargo off King Street Wharf so young "
        "deckhands had dry timbers under their boots. I will NOT pocket hush money from the "
        "exact European syndicate that robbed him in 1986! And stop looking misty-eyed on that "
        "Belgian screen, Miss Katarina Petrova: do NOT mistake this for friendship or "
        "forgiveness. You still lit that match forty years ago, and I am standing on this "
        "docket strictly for Charleston's working waterfront, not your charming portrait!\n\n"
        "RUTLEDGE (V.O.)\n"
        "Well spoken, Miss Hollis! Entered on permanent South Carolina admiralty record at nine "
        "twenty-eight Eastern: Rotterdam's Emergency North Sea-Charleston Cross-Stay is DENIED "
        "WITH PREJUDICE! Folio Nineteen stays impounded, and Harriet Hollis's Charleston "
        "Dockworkers' Marine Safety Fund treble-interest docket remains irrevocably coupled to "
        "Lake Geneva's Tuesday January nineteenth noon verdict! Adjourned!\n\n"
        "MARCEL (V.O.)\n"
        "God almighty, give Harriet Hollis a bronze plaque on Bay Street! Four centuries of "
        "European bankers waving clean cash, and a South Carolina marine surveyor just tore "
        "their check in half on camera!\n\n"
        "CELESTE\n"
        "My sincere apologies to South Carolina, Katarina; not one soul in Paris would have "
        "believed that without seeing her hands tear the paper! And look at Lake Geneva's amber "
        "light blinking right beside Beatrice: Henrik Lindholm and Mathilde von Sternberg just "
        "called our six-fifteen convergence roll-call to bolt all four cities onto one Tuesday "
        "gavel!"
    )

    beat_238 = {
        "turn_metadata": {
            "beat_id": 238,
            "scene_title": "Unbought on King Street Wharf",
            "location_id": "antwerp_old_town_inn_parlor",
            "in_world_timestamp": "2027-01-15T14:20:00Z",
            "in_world_day_label": "Friday, Jan 15, 2027 - 3:20 PM CET / 9:20 AM EST / 8:20 AM CST",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 50 minutes",
            "calendar_check": "Advances monotonically +7h50m from Beat 237 (2027-01-15T06:30:00Z -> 2027-01-15T14:20:00Z, Fri Jan 15, 3:20 PM CET / 9:20 AM EST / 8:20 AM CST).",
            "why_cut_here": "Delivers a powerhouse HBO character beat honoring every hard invariant: wholly uncompelled Harriet Hollis stays dignified, unbought, and unsentimental, tearing Rotterdam's $140,000 waiver in half while still refusing fake warmth toward Katarina, as Eleanor Rutledge locks Charleston onto Tuesday Jan 19!",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Willem van Dijk wants Harriet Hollis to take $140,000 cash and sever Charleston from Geneva; Harriet Hollis wants permanent marine safety for Charleston's working waterfront, refusing both Dutch hush money and easy sentiment toward Katarina.",
                    "what_if_they_fail": "Had Harriet signed, Rotterdam would have escaped treble 1986 marine-fraud restitution and split the four-city coalition.",
                    "why_now": "Commissioner Rutledge just called the emergency Cross-Stay hearing at 9:20 AM EST.",
                },
                "value_charge_flip": "charleston_coalition: threatened_by_buyout -> unbreakable_in_daylight",
                "active_opposition_and_clock": "Van Dijk's Cross-Stay defeated; 2h 55m to 6:15 PM CET Geneva convergence roll-call.",
                "someone_behaves_badly": "Harriet Hollis looks straight through the camera at Katarina and flatly tells her not to mistake principle for forgiveness or friendship, reminding everyone Katarina still lit 1986's fire.",
            },
            "core_problem": "IS: European empires assume every working mortal has a cash price, YET uncompelled craft and harbor dignity outlast both bribery and compulsion; SHOULD: Lock all four cities permanently onto one indivisible Tuesday noon Geneva gavel at 6:15 PM CET.",
            "pressure_and_dilemma": "Hold Harriet Hollis's hard-earned boundary with zero ego while locking Geneva's convergence compact against Gruber and Van Dijk.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Harriet Hollis's refusal keeps Rotterdam's Maas Exchange directly exposed to treble 1986 marine-fraud discovery.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Commissioner Eleanor Rutledge denies Van Dijk's Cross-Stay WITH PREJUDICE, locking Harriet Hollis's Charleston Dockworkers' Marine Safety Fund irrevocably onto Tue Jan 19.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Zero innocent mortals compelled across South Carolina, Georgia, Louisiana, or Europe.",
                },
                {
                    "trigger_id": "trg_s4_deschelde_1791_appellate_seat_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_willem_van_dijk", "npc_alois_gruber"],
                    "interaction_or_collision": "Rotterdam's treble restitution penalty remains locked straight opposite Vienna's Appellate Seat bid.",
                },
                {
                    "trigger_id": "trg_s4_antwerp_1791_safe_conduct_bond_escrow",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_celeste", "npc_alois_gruber", "npc_willem_van_dijk"],
                    "interaction_or_collision": "Neutral Triple-Seal Custody holds steady en route to Lake Geneva while Mevrouw Peeters searches Felixpakhuis's brass dies.",
                },
            ],
            "who_knows_what": {
                "npc_harriet_hollis": {
                    "knows": [
                        "Rotterdam offered her $140,000 hush money to bury Bram Vermeer's Folio 19",
                        "Commissioner Rutledge denied Rotterdam's Cross-Stay with prejudice keeping her Marine Safety Fund coupled to Tuesday Jan 19",
                    ],
                    "falsely_believes": ["Katarina Petrova is purely a ruthless wealthy Savannah broker finally paying for 1986"],
                    "hides": ["Fierce private pride knowing her father would have cheered watching that Dutch waiver rip in half"],
                    "must_not_know": ["Anything supernatural about vampires, 1791, or Old-World High Seats"],
                },
                "npc_eleanor_rutledge": {
                    "knows": [
                        "Rotterdam's Maas Exchange tried using hush money to bury an impounded South Carolina marine-fraud exhibit",
                        "Her order permanently ties Charleston's treble restitution judgment to Tuesday Jan 19's European verdict",
                    ],
                    "falsely_believes": ["Tuesday Jan 19 is a standard Swiss-European commercial maritime arbitration bench"],
                    "hides": ["Quiet satisfaction seeing honest South Carolina maritime law hold against offshore syndicates"],
                    "must_not_know": ["Anything supernatural about immortals or gothic compulsion"],
                },
                "npc_celeste": {
                    "knows": [
                        "Harriet Hollis rejected $140,000 cash completely uncompelled",
                        "Lindholm and Sternberg convened a 6:15 PM CET convergence roll-call",
                    ],
                    "falsely_believes": ["Mevrouw Peeters may take all weekend to match Antwerp's brass dies"],
                    "hides": ["Genuine humbled amazement at Harriet Hollis's incorruptibility"],
                    "must_not_know": ["That Mevrouw Peeters is already lifting Berth Seven's 1791 brass corner die out of Felixpakhuis's basement drawer"],
                },
            },
            "cause_and_effect": "Beat 237 revealed Van Dijk's $140,000 Charleston Cross-Stay -> Because wholly uncompelled Harriet Hollis tears Rotterdam's waiver in half on live camera and Commissioner Rutledge denies the Cross-Stay with prejudice -> Charleston stays unbreakably fused to Tuesday's verdict, setting up Beat 239's indivisible multi-city convergence compact.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_harriet_hollis",
                    "obvious_cliche_reaction": "Tear up the check and warmly tell Katarina she finally forgives her.",
                    "original_chosen_reaction": "Tear Rotterdam's $140,000 waiver in half with quiet Lowcountry fury AND look straight into the camera to tell Katarina sharply never to mistake harbor principle for forgiveness.",
                    "new_light_reframe": "Preserves Harriet's earned dignity and refuses cheap redemption shortcuts.",
                    "voice_fingerprint_check": "Salt-rough, unvarnished Charleston working-waterfront candor.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet respect absorbing Harriet Hollis's sharp boundary without a flicker of vanity or resentment.",
                    "whole_life_pressure": "Two hours and fifty-five minutes until Lake Geneva's 6:15 PM CET multi-city convergence roll-call.",
                    "sensory_perceptions": {
                        "sight": "Two torn halves of Rotterdam's waiver settling onto a $140,000 check on sunlit Charleston oak.",
                        "hearing": "Eleanor Rutledge's brass gavel slamming down with prejudice across four speakers.",
                        "touch_and_kinesthetics": "Beat 59 scarred left palm warm and steady on Belgian oak.",
                        "smell": "Coal warmth and dry winter tea.",
                        "taste": "Clean, sober respect.",
                    },
                    "triggered_memories": ["Standing in Beat 203 under oath in Charleston owning 1986 without asking Harriet for mercy."],
                    "emotions": {
                        "surface_emotion": "grave_unflinching_respect",
                        "hidden_underlying_emotion": "humble_awe_at_uncompelled_mortal_integrity",
                    },
                    "needs": ["Lock all four cities onto one indivisible Tuesday gavel at 6:15 PM CET", "Check Mevrouw Peeters's Felixpakhuis brass search tomorrow morning"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, fierce admiration for Harriet Hollis paired with deep pride watching Katarina take Harriet's blunt truth cleanly.",
                    "whole_life_pressure": "Preparing their convergence language for Henrik Lindholm's 6:15 PM CET roll-call.",
                    "sensory_perceptions": {
                        "sight": "Marcel grinning huge on Savannah's screen beside Ingrid Steiner and Helena.",
                        "hearing": "Celeste admitting Paris never would have believed Harriet's nerve.",
                        "touch_and_kinesthetics": "Warm knuckles brushing Katarina's sleeve briefly beneath the desk.",
                        "smell": "Belgian coffee and stove heat.",
                        "taste": "Crisp satisfaction.",
                    },
                    "triggered_memories": ["Walking past King Street Wharf's charred timbers forty years ago."],
                    "emotions": {
                        "surface_emotion": "warm_sober_vindication",
                        "hidden_underlying_emotion": "deep_pride_in_how_far_katarina_has_come",
                    },
                    "needs": ["Co-lock Tuesday's indivisible Geneva convergence at 6:15 PM CET"],
                    "intentions": "Draft the exact convergence clauses with Celeste and Helena before 6:15 PM CET.",
                    "internal_monologue": "Harriet Hollis tore $140,000 in half without forgiving Katarina a single inch, and Katarina did not even blink. That is what honest daylight looks like.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Genuine four-century Parisian astonishment softened into rare admiration for working Lowcountry stubbornness.",
                    "whole_life_pressure": "Opening Lake Geneva's parliamentary convergence bridge at 6:15 PM CET sharp.",
                    "sensory_perceptions": {
                        "sight": "Amber Lake Geneva docket indicator flashing steady beside the Antwerp console.",
                        "hearing": "Eleanor Rutledge sealing Rotterdam's Cross-Stay denial with prejudice.",
                        "touch_and_kinesthetics": "Gloved hand tapping out Geneva's statutory roll-call citations.",
                        "smell": "Warm paper and winter tea.",
                        "taste": "Sharp respect.",
                    },
                    "triggered_memories": ["Arthur Pendelton returning her Emory check in Beat 17."],
                    "emotions": {
                        "surface_emotion": "humbled_parisian_respect",
                        "hidden_underlying_emotion": "fierce_readiness_to_lock_gruber_and_van_dijk_at_615",
                    },
                    "needs": ["Lock all four harbors onto Tuesday's indivisible gavel at 6:15 PM CET"],
                    "intentions": "Prepare Geneva's parliamentary convergence motion with Grafin Mathilde von Sternberg.",
                    "internal_monologue": "First Arthur Pendelton, then Margot Beauchamp, then Ingrid Steiner, now Harriet Hollis tearing $140,000 in half on camera. Four centuries in Europe never taught me how hard ordinary people fight once nobody tries owning their heads.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_238_script},
        "player_handoff": {
            "active_dilemma": "Wholly uncompelled Harriet Hollis tore Willem van Dijk's $140,000 waiver in half and Eleanor Rutledge denied Rotterdam's Cross-Stay with prejudice; now Henrik Lindholm and Mathilde von Sternberg open Lake Geneva's 6:15 PM CET convergence roll-call.",
            "prompt": "Step before Lake Geneva's multi-city parliamentary wire at 6:15 PM CET to lock Savannah, New Orleans, Antwerp/Rotterdam, and Charleston onto one indivisible Tuesday Jan 19 noon CET Grand Finale gavel.",
        },
    }

    # =========================================================================
    # BEAT 239: Antwerp Old Town Inn Parlor - The Indivisible Tuesday Gavel
    # (PLANTS NEW SEASON 4 ACT III TRIGGER #2: trg_s4_triport_1791_charleston_restitution_convergence)
    # =========================================================================
    move_239 = (
        "Advancing two hours and fifty-five minutes to Friday twilight at 6:15 PM CET (12:15 PM "
        "EST / 11:15 AM CST) inside our lamplit Antwerp Old Town Inn parlor beside Gabriel and "
        "censured Celeste, I step openly under my sole true legal name before the full "
        "multi-city parliamentary wire uniting Senior Assessor Henrik Lindholm, Grafin Mathilde "
        "von Sternberg, Director Alois Gruber, Willem van Dijk, Sovereign Eighth Peer Helena, "
        "Magistrate Beatrice Moreau, and Dr. Camille Bouchard-Dupre. With Charleston's "
        "Cross-Stay dead on public record, I co-enter "
        "trg_s4_triport_1791_charleston_restitution_convergence on a binding 90-hour clock "
        "expiring Tuesday Jan 19 noon CET inside Lake Geneva's High Seat Chamber, fusing all "
        "four cities and every active compact onto one indivisible Grand Finale gavel with zero "
        "side buyouts and zero innocent mortals compelled."
    )

    beat_239_script = (
        "INT. ANTWERP OLD TOWN INN PARLOR - TWILIGHT (FRIDAY, JAN 15, 2027 - 6:15 PM CET / 12:15 PM EST / 11:15 AM CST)\n\n"
        "Emerald Geneva indicator lamps glow across the oak desk beside Katarina's wet-ink "
        "signature, Gabriel's closed Beat 1 silver pocket watch, and Pieter De Vries's charcoal "
        "triangle. Director Alois Gruber and Willem van Dijk appear glacial on opposite split "
        "panels beneath Senior Assessor Henrik Lindholm's Bernese crest. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s4_triport_1791_charleston_restitution_convergence",
            75,
            {
                "name": "Four-City 1791 Tri-Port & Charleston Marine Safety Convergence Compact (90-Hour Finale Clock)",
                "activation_status": "active",
                "cooldown_or_timer_hours": 90.0,
                "condition": (
                    "Ninety-hour (90h) indivisible Grand Finale Convergence Compact expiring "
                    "Tuesday Jan 19, 2027 at 12:00 PM CET inside Lake Geneva's High Seat "
                    "Chamber: fuses Savannah's 1790 Eighth Chair, New Orleans's 1842 Gulf "
                    "Sanctuary Annex, Antwerp/Rotterdam's 1791 De Schelde Tri-Port Brass "
                    "Stamp discharge, Katarina + Gabriel's Article Six European safe-conduct, "
                    "AND Harriet Hollis's Charleston Dockworkers' Marine Safety Fund treble "
                    "restitution onto ONE indivisible gavel. Assembling and proving the "
                    "complete three-corner 1791 Tri-Port Brass Stamp in Geneva on Tuesday "
                    "noon retires all 1790-1791 North Sea claims forever, kills Vienna's "
                    "Appellate Seat permanently, guarantees permanent European safe-conduct "
                    "for Katarina and Gabriel, and mandates Rotterdam's Maas Exchange fund "
                    "Harriet Hollis's Charleston Marine Safety Fund in full; failing awards "
                    "Vienna-Rotterdam the Joint Appellate Seat and triggers Article Six "
                    "European Exclusion."
                ),
                "exceptions": [
                    "Exception 1: Zero private side-buyouts, zero tampering with Triple-Seal Custody Chest #ANT-1791-07, zero breach of Bull Street 1790 Patent or Camille's 1842 Gulf Sanctuary Annex, and zero coercion of any mortal across any city.",
                    "Exception 2: Zero innocent mortals may be compelled anywhere; Celeste's 1919 Paris bank remains unencumbered while her Beat 120 Two-Year Enforcement Censure stays scrupulously intact.",
                ],
                "hard_invariants": [
                    "Zero innocent mortals compelled across all 240+ beats",
                    "Bull Street 1790 Patent, Camille's 1842 Gulf Sanctuary Annex, and all 18,000 oz public Bi-River Endowment bullion remain permanently inviolate",
                    "Celeste's Beat 120 Censure stays intact while her 1919 Paris bank remains free",
                ],
                "intensity_driver": "90h_indivisible_season_4_finale_geneva_gavel_jan_19_noon",
            },
            "Katarina, Helena, Camille, Celeste, Sternberg, Lindholm, Gruber, and Van Dijk co-entered trg_s4_triport_1791_charleston_restitution_convergence locking all four cities onto Tue Jan 19 noon CET in Lake Geneva",
            trigger_id="trg_s4_triport_1791_charleston_restitution_convergence",
            targets=["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_camille_bouchard", "npc_alois_gruber", "npc_willem_van_dijk"],
        )
        + "\n\nLINDHOLM (V.O.)\n"
        "Ninety hours remaining until Tuesday January nineteenth at twelve noon Central European "
        "inside Lake Geneva's High Seat Chamber! Four-City Convergence Compact entered cleanly: "
        "Savannah's 1790 Eighth Chair, New Orleans's 1842 Gulf Sanctuary Annex, Chest "
        "ANT-1791-07's Article Six safe-conduct bond, AND South Carolina's Charleston "
        "Dockworkers' Marine Safety Fund stand fused onto ONE indivisible gavel! Zero side "
        "buyouts, zero sanctuary breaches, zero innocent mortals touched!\n\n"
        "STERNBERG (V.O.)\n"
        "Countersigned by House Sternberg! Bring physical proof of that complete three-corner "
        "1791 Tri-Port Brass Stamp onto Lake Geneva's marble bench Tuesday noon, Savannah, or "
        "my moderate houses cannot save you from Article Six!\n\n"
        "GRUBER (V.O.)\n"
        "Haus Bruckner signs gladly, Henrik. Ninety winter hours to reconstruct a mythical "
        "eighteenth-century three-port brass stamp while standing in open daylight across two "
        "continents. Even Savannah's celebrated craft has limits, Katarina Petrova.\n\n"
        "VAN DIJK (V.O.)\n"
        "Countersigned by Rotterdam! Keep your Charleston surveyor's torn check framed neatly, "
        "Madame Petrova; on Tuesday noon, Article Six settles Europe and South Carolina at once.\n\n"
        "HELENA (V.O.)\n"
        "Save your Alpine toast, Director Gruber and Syndic van Dijk! Bull Street, Camille's "
        "1842 studio, and all eighteen thousand ounces of Clarisse's Bi-River Endowment stay "
        "bolted inviolate, Frau Ingrid Steiner just finished her spine measurements, and "
        "Mevrouw Peeters just texted Antwerp asking you three to meet her on Berth Seven Quay "
        "at eleven-fifteen tomorrow morning with your wire open! Ninety hours to Geneva!\n\n"
        "CAMILLE (V.O.)\n"
        "And enter New Orleans's Gulf Sanctuary Annex right beside Savannah's Eighth Chair on "
        "that ninety-hour compact, Assessor Lindholm! Adeline's bronze bevel and my grandfather's "
        "Delfshaven ironwork rubbings are packed dry on my drafting table ready for whatever "
        "Mevrouw Peeters puts on screen tomorrow morning!\n\n"
        "CELESTE\n"
        "Seconded on Geneva's parliamentary floor with my restored 1919 Paris bank free and my "
        "Beat One-Twenty censure bolted untouched! Enjoy your confident grin tonight, Alois; "
        "ninety hours is plenty of time for three honest archives to finish 1791.\n\n"
        "GABRIEL\n"
        "Eleven-fifteen tomorrow beneath Berth Seven's brass lintel, Helena. Keep Ingrid "
        "Steiner's rubbing and Camille's calipers warm; we are bringing Antwerp straight onto "
        "your lens at sunrise Savannah time."
    )

    beat_239 = {
        "turn_metadata": {
            "beat_id": 239,
            "scene_title": "The Indivisible Tuesday Gavel",
            "location_id": "antwerp_old_town_inn_parlor",
            "in_world_timestamp": "2027-01-15T17:15:00Z",
            "in_world_day_label": "Friday, Jan 15, 2027 - 6:15 PM CET / 12:15 PM EST / 11:15 AM CST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 55 minutes",
            "calendar_check": "Advances monotonically +2h55m from Beat 238 (2027-01-15T14:20:00Z -> 2027-01-15T17:15:00Z, Fri Jan 15, 6:15 PM CET / 12:15 PM EST / 11:15 AM CST).",
            "why_cut_here": "Plants NEW Season 4 Act III Trigger #2 (trg_s4_triport_1791_charleston_restitution_convergence, 90h clock -> Tue Jan 19 noon CET) locking every single Season 4 storyline onto Lake Geneva's indivisible Tuesday Finale gavel while setting up Mevrouw Peeters's Saturday 11:15 AM Berth Seven discovery!",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina, Helena, Camille, and Celeste want all four cities locked onto one indivisible Tuesday Geneva gavel so neither Gruber nor Van Dijk can split off Charleston or New Orleans; Gruber and Van Dijk gladly sign believing the physical 1791 Tri-Port Brass Stamp cannot be assembled in 90 hours.",
                    "what_if_they_fail": "Missing one brass corner on Tuesday noon triggers Article Six European Exclusion against both Katarina and Gabriel, hands Vienna + Rotterdam the Appellate Seat, and starves Harriet Hollis's Charleston Marine Safety Fund.",
                    "why_now": "90 hours remain until Tuesday Jan 19 noon CET inside Lake Geneva's High Seat Chamber.",
                },
                "value_charge_flip": "four_city_stakes: scattered_clocks -> fused_90h_indivisible_finale",
                "active_opposition_and_clock": "90h on trg_s4_triport_1791_charleston_restitution_convergence (Tue Jan 19 noon CET); Gruber and Van Dijk heading straight to Geneva.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: All four cities now ride on one indivisible 90-hour Lake Geneva gavel requiring complete physical proof of the 1791 Tri-Port Brass Stamp; SHOULD: Meet uncompelled Mevrouw Peeters on Berth Seven Quay Saturday morning to test whether Savannah, New Orleans, and Antwerp hold all three physical corners.",
            "pressure_and_dilemma": "Everything won across four seasons now converges onto Tuesday noon in Lake Geneva with zero margin for error or shortcuts.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "90-day North Sea audit now bound irreversibly into Tuesday noon's Lake Geneva finale.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Harriet Hollis's Charleston Dockworkers' Marine Safety Fund stands indivisible from Tuesday's Geneva gavel.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "All zero-mortal-compulsion and sanctuary invariants reinforced across every participating city.",
                },
                {
                    "trigger_id": "trg_s4_deschelde_1791_appellate_seat_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_willem_van_dijk", "npc_alois_gruber"],
                    "interaction_or_collision": "90 hours remaining to Tue Jan 19 noon CET.",
                },
                {
                    "trigger_id": "trg_s4_antwerp_1791_safe_conduct_bond_escrow",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_celeste", "npc_alois_gruber", "npc_willem_van_dijk"],
                    "interaction_or_collision": "Neutral Triple-Seal Custody Chest #ANT-1791-07 transfers under Lindholm-Sternberg-De Vries escort straight to Lake Geneva for Tuesday noon.",
                },
                {
                    "trigger_id": "trg_s4_triport_1791_charleston_restitution_convergence",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_camille_bouchard", "npc_alois_gruber", "npc_willem_van_dijk"],
                    "interaction_or_collision": "Newly planted 90-hour Grand Finale Convergence Compact uniting Savannah, New Orleans, Antwerp/Rotterdam, and Charleston onto Tue Jan 19 noon CET in Lake Geneva.",
                },
            ],
            "who_knows_what": {
                "npc_alois_gruber": {
                    "knows": [
                        "All four cities are now locked onto Tuesday Jan 19 noon CET inside Lake Geneva's High Seat Chamber",
                        "Even Mathilde von Sternberg warned Savannah she needs physical metal, not footnotes",
                    ],
                    "falsely_believes": ["The third Antwerp corner of the 1791 Tri-Port Brass Stamp vanished in 1792"],
                    "hides": ["Immediate plan to cross into Switzerland early tonight with Van Dijk and censured Rochefort to lobby two Alpine swing houses"],
                    "must_not_know": ["That uncompelled Mevrouw Lieve Peeters just asked Katarina to meet her on Berth Seven Quay tomorrow at 11:15 AM"],
                },
                "npc_willem_van_dijk": {
                    "knows": [
                        "Harriet Hollis defeated his $140,000 Charleston Cross-Stay",
                        "Only winning Article Six in Lake Geneva Tuesday noon shields Rotterdam's Maas Exchange from treble 1986 restitution",
                    ],
                    "falsely_believes": ["Savannah cannot assemble all three brass corners before Tuesday"],
                    "hides": ["Urgent agreement to travel straight to Switzerland alongside Gruber and Rochefort tonight"],
                    "must_not_know": ["What Mevrouw Peeters found inside Felixpakhuis's 1791 die box"],
                },
                "npc_helena": {
                    "knows": [
                        "All four cities now converge onto Tuesday noon in Lake Geneva",
                        "Frau Ingrid Steiner finished matching the three-petal Savannah rubbing and Mevrouw Peeters requested an 11:15 AM Saturday Berth Seven check",
                    ],
                    "falsely_believes": ["Gruber and Van Dijk will stay in Vienna and Rotterdam until Monday"],
                    "hides": ["Quiet readiness to fly straight across the Atlantic with Ingrid Steiner and Camille if all three brass corners match tomorrow"],
                    "must_not_know": ["That Gruber, Van Dijk, Rochefort, and Konrad Weiss are already converging on Lake Geneva 72 hours early"],
                },
            },
            "cause_and_effect": "Beat 238 saw Harriet Hollis defeat Van Dijk's Cross-Stay keeping Charleston intact -> Because Katarina, Helena, Camille, Celeste, Sternberg, Lindholm, Gruber, and Van Dijk lock trg_s4_triport_1791_charleston_restitution_convergence onto Lake Geneva's Tue Jan 19 noon CET gavel -> Every Season 4 thread narrows to tomorrow morning's 11:15 AM meeting with uncompelled Mevrouw Peeters on Berth Seven Quay.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Refuse to sign the convergence compact out of fear.",
                    "original_chosen_reaction": "Sign the 90-hour indivisible gavel gladly with chilly composure, confident that a lost 1791 three-port brass stamp puts the math firmly on Vienna's side.",
                    "new_light_reframe": "Raises maximum tension entering Beat 240's Act III Curtain.",
                    "voice_fingerprint_check": "Dry, confident Viennese statesman.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Clear, electric anticipation linking Mevrouw Peeters's Saturday morning summons straight to Pieter De Vries's triangular mortise.",
                    "whole_life_pressure": "Ninety hours to Tuesday noon in Lake Geneva, zero margin for error.",
                    "sensory_perceptions": {
                        "sight": "Emerald Geneva lamps steadying across the oak desk beside wet-ink convergence signatures.",
                        "hearing": "Helena announcing Frau Ingrid Steiner finished measuring the three-petal rubbing.",
                        "touch_and_kinesthetics": "Beat 59 scarred palm cool over the signed compact.",
                        "smell": "Ink, beeswax, winter Antwerp dusk.",
                        "taste": "Sharp anticipation.",
                    },
                    "triggered_memories": ["Standing in Beat 223 co-entering the seven-day appellate lock across Rotterdam's library."],
                    "emotions": {
                        "surface_emotion": "steady_sovereign_command",
                        "hidden_underlying_emotion": "electric_hope_ahead_of_peeterss_saturday_meeting",
                    },
                    "needs": ["Meet Mevrouw Peeters on Berth Seven Quay tomorrow at 11:15 AM with Savannah and New Orleans live on video"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Grounded steadiness ready for the final sprint straight to Lake Geneva.",
                    "whole_life_pressure": "Packing De Vries's triangular rubbing and Marcel's folding loupe cleanly for Berth Seven Quay tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Gruber and Van Dijk signing with cold confidence on twin monitors.",
                        "hearing": "Henrik Lindholm reading all four cities onto one indivisible Tuesday gavel.",
                        "touch_and_kinesthetics": "Closed Beat 1 silver pocket watch heavy and familiar in his palm.",
                        "smell": "Stove warmth and Belgian rain.",
                        "taste": "Crisp focus.",
                    },
                    "triggered_memories": ["Standing beside Katarina on Savannah tarmac boarding legally together for Europe."],
                    "emotions": {
                        "surface_emotion": "quiet_granite_resolve",
                        "hidden_underlying_emotion": "fierce_hope_that_three_honest_cities_beat_gruber",
                    },
                    "needs": ["Verify whether Mevrouw Peeters found Antwerp's third brass corner tomorrow at 11:15 AM"],
                    "intentions": "Confirm their Lake Geneva express schedule with Celeste and walk Berth Seven Quay at 11:15 AM sharp.",
                    "internal_monologue": "Ninety hours to Lake Geneva, all four cities locked onto one gavel, and Mevrouw Peeters wants us on Berth Seven Quay at eleven-fifteen tomorrow morning. Alois Gruber is about to learn what three honest archives look like.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Razor parliamentary thrill as four seasons of European games converge onto Lake Geneva's floor.",
                    "whole_life_pressure": "Checking her Swiss rail alerts overnight to track where Gruber, Van Dijk, and Rochefort move next.",
                    "sensory_perceptions": {
                        "sight": "Signed 90-hour convergence compact resting clean beside her un-signeted Beat 120 lapel.",
                        "hearing": "Sternberg warning them to bring solid physical metal to Geneva Tuesday.",
                        "touch_and_kinesthetics": "Gloves resting poised beside her Geneva telegraph handset.",
                        "smell": "Beeswax and crisp paper.",
                        "taste": "Sharp alpine anticipation.",
                    },
                    "triggered_memories": ["Signing her Beat 120 censure in Vienna knowing open daylight would eventually reach Geneva."],
                    "emotions": {
                        "surface_emotion": "composed_alpine_sharpness",
                        "hidden_underlying_emotion": "watchful_suspicion_of_gruber_moving_early_to_switzerland",
                    },
                    "needs": ["Keep Swiss border watch active overnight", "Meet Mevrouw Peeters at 11:15 AM tomorrow"],
                    "intentions": "Ping her Bern and Geneva rail clerks tonight to track Alois Gruber's movements.",
                    "internal_monologue": "Gruber signed far too smoothly. I am wiring my Swiss railway clerks tonight to watch the Basel border while we meet Mevrouw Peeters tomorrow morning.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_239_script},
        "player_handoff": {
            "active_dilemma": "With all four cities fused onto one indivisible 90-hour Tuesday noon Lake Geneva gavel, uncompelled Mevrouw Lieve Peeters asked to meet you on Berth Seven Quay Saturday morning at 11:15 AM with Savannah and New Orleans live on video.",
            "prompt": "Meet Mevrouw Peeters beneath Berth Seven's 1715 brass lintel on Saturday morning at 11:15 AM CET to close Season 4 Act III and launch the 72-hour sprint to Lake Geneva's Season 4 Finale.",
        },
    }

    # =========================================================================
    # BEAT 240: Antwerp Old Scheldt Quay Berth Seven - Three Corners of One Brass Stamp
    # (SEASON 4 ACT III CURTAIN / SEASON 4 FINALE LAUNCHPAD - 72h 45m TO TUE JAN 19 NOON!)
    # =========================================================================
    move_240 = (
        "Advancing seventeen hours to crisp Saturday morning, January 16, 2027 at 11:15 AM CET "
        "(5:15 AM EST / 4:15 AM CST), exactly seventy-two hours and forty-five minutes before "
        "Tuesday noon's indivisible Season 4 Finale gavel in Lake Geneva, I step openly under my "
        "sole true legal name beside Gabriel and censured Celeste onto sunlit Old Scheldt Quay "
        "Berth Seven beneath its 1715 brass lintel. Holding my Beat 59 scarred left palm clear "
        "beside Gabriel's Beat 1 closed silver pocket watch and Pieter De Vries's triangular lid "
        "mortise rubbing as Helena, uncompelled Frau Ingrid Steiner, Dr. Margot Beauchamp, and "
        "Dr. Camille Bouchard-Dupre link live on screen, I watch wholly uncompelled Archivist "
        "Mevrouw Lieve Peeters open a cedar Felixpakhuis box right as Celeste's Swiss telegraph "
        "pings urgent across the frozen quay."
    )

    beat_240_script = (
        "EXT. ANTWERP OLD SCHELDT QUAY BERTH SEVEN - MORNING (SATURDAY, JAN 16, 2027 - 11:15 AM CET / 5:15 AM EST / 4:15 AM CST)\n\n"
        "Sharp January sunlight glitters off gray Scheldt swells beneath Berth Seven's 1715 "
        "brass lintel. Wholly uncompelled Mevrouw Lieve Peeters lifts a salt-dark triangular "
        "brass corner die from a cedar Felixpakhuis tray and aligns its beveled edge straight "
        "onto Pieter De Vries's charcoal mortise rubbing beside the live transatlantic screen. "
        + sc(
            "W",
            "object",
            "obj_1791_triport_brass_stamp_corner_antwerp",
            75,
            {
                "spatial_location": "antwerp_berth_seven_quay_mevrouw_peeters_cedar_tray",
                "physical_condition": "authentic_1791_berth_seven_brass_corner_die_matching_savannah_and_delfshaven_corners_to_the_millimeter",
                "ownership_possession": "authenticated_under_municipal_loan_seal_by_uncompelled_mevrouw_lieve_peeters",
            },
            "Uncompelled Mevrouw Peeters uncovered Antwerp's 1791 Berth Seven brass corner die completing the three-port discharge stamp geometry",
        )
        + "\n\nPEETERS\n"
        "Look straight down through Monsieur Gabriel's Savannah folding loupe, all of you! "
        "Buried inside Felixpakhuis's uncatalogued 1791 pilotage box sat Antwerp's missing "
        "Berth Seven brass corner die! Measure it right now beside Savannah and New Orleans!\n\n"
        "INGRID (V.O.)\n"
        "Dead match to the tenth of a millimeter! Corner One sits milled straight into "
        "Clarisse's 1790 Savannah brass seal matching my Whitaker spine rubbing; Corner Two "
        "matches Camille's 1791 Delfshaven four-notch ironwork and Adeline's bronze bevel; "
        "and Mevrouw Peeters holds Corner Three right in Antwerp sunlight! Three ports, three "
        "honest archives, ONE complete 1791 Tri-Port Brass Discharge Stamp!\n\n"
        "HELENA (V.O.)\n"
        "Every sanctuary bolted inviolate behind Magistrate Moreau, Marcel, Arthur, Owen, "
        "Raymond, and Lukas! Camille, Frau Ingrid Steiner, and I board Sunday's overnight "
        "diplomatic charter straight to Lake Geneva carrying Clarisse's Savannah brass seal and "
        "Adeline's New Orleans bronze counter-seal! Meet us on Geneva's marble floor Monday "
        "afternoon, Katarina; on Tuesday noon we assemble all three brass corners right under "
        "Alois Gruber's nose!\n\n"
        "Celeste's encrypted Swiss telegraph chimes sharp against the cold iron bollard. Reading "
        "the crisp blue strip twice, her four-century Parisian calm tightens into winter iron. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            50,
            {
                "location": "antwerp_berth_seven_quay",
                "emotional": "razor_transatlantic_alert -> electric_geneva_finale_alarm",
                "knowledge_gained": "gruber_van_dijk_and_rochefort_crossed_into_switzerland_72h_early_while_weiss_watches_geneva_concourse",
            },
            "Celeste's Swiss rail alert warned that Gruber, Van Dijk, and Rochefort crossed into Switzerland 72 hours early with Konrad Weiss watching Geneva station",
        )
        + "\n\nCELESTE\n"
        "Thank you for loaning Antwerp's brass die under municipal seal, Mevrouw Peeters, and "
        "pack fast, both of you! My Bern railway clerk just wired from Basel: Director Alois "
        "Gruber, Willem van Dijk, AND censured Sebastian Rochefort crossed the Swiss border "
        "together two hours ago, seventy-two hours early, to lobby two wavering Alpine swing "
        "houses before Tuesday noon! Worse, Vienna courier Konrad Weiss was just photographed "
        "watching Lake Geneva's central railway concourse waiting for Chest ANT-1791-07's "
        "escort convoy!\n\n"
        "Gabriel clicks his Beat 1 silver pocket watch smoothly shut beside Katarina's scarred "
        "left hand, scanning the freezing Scheldt horizon as Antwerp's Saturday bells strike "
        "eleven-thirty. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "antwerp_berth_seven_quay",
                "emotional": "centered_unshielded_closeness_in_antwerp -> electric_72h_season_4_finale_resolve",
                "knowledge_gained": "all_three_1791_triport_brass_corners_located_and_rivals_converging_early_on_lake_geneva",
            },
            "Katarina Petrova closed Season 4 Act III on Antwerp's Berth Seven Quay poised 72h45m before Lake Geneva's Season 4 Grand Finale",
        )
        + "\n\nGABRIEL\n"
        "Seventy-two hours and forty-five minutes to Tuesday noon, all three 1791 brass corners "
        "found without bending one innocent mind across four seasons, Helena, Camille, and "
        "Ingrid flying straight into Switzerland, and Alois Gruber, Van Dijk, Rochefort, and "
        "Weiss waiting together on Lake Geneva's snow. Express south leaves in ninety minutes, "
        "Katarina Petrova; let us go finish 1791 on the High Seat floor!\n\n"
        "FADE OUT."
    )

    beat_240 = {
        "turn_metadata": {
            "beat_id": 240,
            "scene_title": "Three Corners of One Brass Stamp",
            "location_id": "antwerp_berth_seven_quay",
            "in_world_timestamp": "2027-01-16T10:15:00Z",
            "in_world_day_label": "Saturday, Jan 16, 2027 - 11:15 AM CET / 5:15 AM EST / 4:15 AM CST",
        },
        "author_simulation": {
            "time_step_duration": "17 hours",
            "calendar_check": "Advances monotonically +17h from Beat 239 (2027-01-15T17:15:00Z -> 2027-01-16T10:15:00Z, Sat Jan 16, 11:15 AM CET / 5:15 AM EST / 4:15 AM CST; exactly 72h 45m before Tue Jan 19 noon CET!).",
            "why_cut_here": "Delivers a white-knuckle Season 4 Act III Curtain launching straight into Chunk 18 (Season 4 Finale, Beats 241-256): all three physical brass corners of the 1791 Tri-Port Discharge Stamp are located through uncompelled Savannah, New Orleans, and Antwerp craft, Helena + Ingrid Steiner + Camille fly straight to Lake Geneva, AND Gruber + Van Dijk + Rochefort + Konrad Weiss converge 72 hours early on Switzerland!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina, Gabriel, Celeste, Helena, Camille, and Ingrid want to bring all three interlocking 1791 brass corners safely onto Lake Geneva's floor Tuesday noon; Gruber, Van Dijk, Rochefort, and Konrad Weiss are converging 72 hours early on Switzerland to sway two Alpine swing houses and stalk Chest #ANT-1791-07's escort.",
                    "what_if_they_fail": "If Gruber sways the Alpine houses or blocks any brass corner before Tue Jan 19 noon CET, Article Six triggers Permanent European Exclusion against both Katarina and Gabriel, hands Vienna + Rotterdam the Appellate Seat, and blocks Harriet Hollis's Charleston Marine Safety Fund.",
                    "why_now": "Exactly 72 hours and 45 minutes remain to Tuesday Jan 19 noon CET, and the southbound Swiss express departs in 90 minutes.",
                },
                "value_charge_flip": "tri_port_stamp_discovered: + -> 72h_swiss_convergence_cliffhanger",
                "active_opposition_and_clock": "72h 45m to Tue Jan 19, 2027 12:00 PM CET Grand Finale in Lake Geneva across all 6 active Season 4 triggers; Gruber, Van Dijk, Rochefort, and Konrad Weiss already in Switzerland.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Three uncompelled craft traditions across Savannah, New Orleans, and Antwerp just unlocked the complete 1791 Tri-Port Brass Stamp, YET all four Season 4 antagonists just converged on Lake Geneva 72 hours early; SHOULD: Race south to Switzerland carrying Antwerp's brass corner die to unite with Helena, Camille, and Frau Ingrid Steiner for the indivisible Season 4 Finale.",
            "pressure_and_dilemma": "Protect Antwerp's municipal brass corner die, guard Chest #ANT-1791-07's escort convoy against Konrad Weiss, and assemble all three cities in bright daylight before Tuesday noon without touching a single mortal mind.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "90-day North Sea audit reaches final 72h 45m sprint straight onto Lake Geneva's High Seat floor.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Harriet Hollis's unbought Charleston Dockworkers' Marine Safety Fund rides indivisibly on Tuesday noon's Geneva gavel.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Zero innocent mortals compelled across all 240 beats; Celeste's Paris bank stays free and Beat 120 censure intact.",
                },
                {
                    "trigger_id": "trg_s4_deschelde_1791_appellate_seat_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_willem_van_dijk", "npc_alois_gruber"],
                    "interaction_or_collision": "72h 45m to Tue Jan 19 noon CET; Gruber, Van Dijk, and Rochefort already lobbying Alpine swing houses early.",
                },
                {
                    "trigger_id": "trg_s4_antwerp_1791_safe_conduct_bond_escrow",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_celeste", "npc_alois_gruber", "npc_willem_van_dijk"],
                    "interaction_or_collision": "Konrad Weiss spotted watching Lake Geneva's rail concourse ahead of Chest #ANT-1791-07's neutral triple-seal convoy.",
                },
                {
                    "trigger_id": "trg_s4_triport_1791_charleston_restitution_convergence",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_camille_bouchard", "npc_alois_gruber", "npc_willem_van_dijk"],
                    "interaction_or_collision": "72h 45m launchpad into Chunk 18 Season 4 Finale uniting Savannah, New Orleans, Antwerp, Rotterdam, Charleston, and Lake Geneva.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "All three interlocking 1791 Tri-Port Brass Stamp corners sit in Savannah, New Orleans, and Antwerp",
                        "Helena, Camille, and Frau Ingrid Steiner are flying to Lake Geneva Sunday night",
                        "Gruber, Van Dijk, Rochefort, and Konrad Weiss converged on Switzerland 72 hours early",
                    ],
                    "falsely_believes": ["Konrad Weiss is strictly scouting Chest #ANT-1791-07 rather than laying an Alpine procedural ambush"],
                    "hides": ["Fierce exhilaration knowing every single Season 1-4 ally is converging cleanly in daylight"],
                    "must_not_know": ["What specific parliamentary ambush Gruber is pitching to the two wavering Alpine swing houses"],
                },
                "npc_celeste": {
                    "knows": [
                        "Gruber, Van Dijk, and Rochefort cleared the Swiss border two hours ago",
                        "Konrad Weiss is watching Lake Geneva's main rail concourse",
                        "Mevrouw Peeters loaned Antwerp's 1791 brass corner die under official municipal seal",
                    ],
                    "falsely_believes": ["Henrik Lindholm's neutrality alone will prevent Swiss parliamentary shenanigans before Tuesday"],
                    "hides": ["Electric pride seeing her 400-year home court become the stage for honest daylight parity"],
                    "must_not_know": ["Which two Alpine swing houses Gruber just invited to dinner in Bern"],
                },
                "npc_lieve_peeters": {
                    "knows": [
                        "Antwerp's 1791 Berth Seven brass corner die locks cleanly onto Savannah's and Louisiana's historical measurements",
                        "Her municipal loan seal sends the artifact lawfully to Geneva's Tuesday maritime tribunal",
                    ],
                    "falsely_believes": ["This is the greatest archival triumph of her career in ordinary international maritime heritage law"],
                    "hides": ["Glowing pride that Antwerp's municipal archives outshone private customs vaults"],
                    "must_not_know": ["Anything supernatural about immortals or gothic compulsion"],
                },
            },
            "cause_and_effect": "Beat 239 fused all four cities onto Tuesday noon's Lake Geneva gavel -> Because uncompelled Mevrouw Peeters matches Antwerp's 1791 Berth Seven brass corner die against Savannah and New Orleans while Celeste's Bern wire exposes Gruber, Van Dijk, Rochefort, and Weiss converging early on Switzerland -> Katarina, Gabriel, and Celeste board the Swiss express 72h 45m before Season 4's Grand Finale.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lieve_peeters",
                    "obvious_cliche_reaction": "Hand over a priceless 1791 artifact casually with no paperwork.",
                    "original_chosen_reaction": "Authenticate the millimeter match using Gabriel's Savannah folding loupe and release Antwerp's brass corner die strictly under official municipal museum loan seal.",
                    "new_light_reframe": "Honors real institutional craft right up to Beat 240's curtain.",
                    "voice_fingerprint_check": "Crisp, exact Flemish curator precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Electric clarity standing unmasked under bright Antwerp sunlight beside Gabriel, Celeste, and honest civic craft 72 hours before Season 4's Finale.",
                    "whole_life_pressure": "Ninety minutes to catch the southbound Swiss express carrying Antwerp's municipal loan crate cleanly to Lake Geneva.",
                    "sensory_perceptions": {
                        "sight": "Salt-dark 1791 brass corner die gleaming exact atop Pieter De Vries's charcoal triangle beneath Berth Seven's lintel.",
                        "hearing": "Antwerp's Saturday 11:30 bells ringing over Gabriel's steady voice and Helena's transatlantic call.",
                        "touch_and_kinesthetics": "Beat 59 scarred palm, Beat 119 left-rib scar, and healed Beat 182 forearm steady under warm dark wool.",
                        "smell": "Scheldt winter brine, cedar tray, crisp January sun.",
                        "taste": "Clear winter air.",
                    },
                    "triggered_memories": ["Standing on Forsyth Square balcony in Beat 1 wearing Helena's stolen brooch, contrasted with standing openly in Antwerp today uniting four cities without a single compelled mortal."],
                    "emotions": {
                        "surface_emotion": "electric_sovereign_readiness",
                        "hidden_underlying_emotion": "profound_unmasked_belonging_entering_season_4_finale",
                    },
                    "needs": ["Board the Swiss express in 90 minutes with Antwerp's brass corner die", "Meet Helena, Camille, and Frau Ingrid Steiner in Lake Geneva ahead of Tue Jan 19 noon CET"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unshakeable steadiness clicking his Beat 1 silver pocket watch closed with zero border bars and all three brass corners accounted for.",
                    "whole_life_pressure": "Guarding Antwerp's municipal loan crate straight onto the Swiss express in ninety minutes.",
                    "sensory_perceptions": {
                        "sight": "Three interlocking brass corners verified across Antwerp sunlight and Georgia dawn video.",
                        "hearing": "Celeste reading Basel's telegraph naming Gruber, Van Dijk, Rochefort, and Weiss.",
                        "touch_and_kinesthetics": "Closed Beat 1 silver pocket watch solid beside Marcel's folding loupe.",
                        "smell": "Cold Scheldt wind and cedar oil.",
                        "taste": "Crisp winter steel.",
                    },
                    "triggered_memories": ["Crossing Schiphol legally beside Katarina in Beat 209 and facing Antwerp together."],
                    "emotions": {
                        "surface_emotion": "fierce_grounded_momentum",
                        "hidden_underlying_emotion": "deep_unmasked_devotion_heading_into_geneva",
                    },
                    "needs": ["Escort Antwerp's brass corner die cleanly to Lake Geneva", "Protect Chest #ANT-1791-07's convoy from Konrad Weiss"],
                    "intentions": "Collect Antwerp's sealed loan crate and get Katarina and Celeste aboard the Swiss express.",
                    "internal_monologue": "All three 1791 brass corners located in broad daylight, Helena and Camille and Frau Steiner crossing the Atlantic tomorrow night, and every last rival waiting for us on Lake Geneva's snow. Seventy-two hours left; let us finish this cleanly.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Electric Parisian nerve anticipating the grandest High Seat showdown of four centuries.",
                    "whole_life_pressure": "Alerting Henrik Lindholm and Mathilde von Sternberg immediately that Gruber, Van Dijk, Rochefort, and Weiss arrived in Switzerland early.",
                    "sensory_perceptions": {
                        "sight": "Blue Swiss railway telegraph crisp beneath bright Scheldt sun.",
                        "hearing": "Gabriel calling the ninety-minute departure window south.",
                        "touch_and_kinesthetics": "Cold iron bollard beneath her bare Beat 120 wrist.",
                        "smell": "River salt and winter frost.",
                        "taste": "Sharp alpine resolve.",
                    },
                    "triggered_memories": ["Standing on Lake Geneva's back bench fighting off Gruber's Beat 173 Paris bank grab."],
                    "emotions": {
                        "surface_emotion": "razor_finale_urgency",
                        "hidden_underlying_emotion": "proud_solidarity_standing_beside_savannah_and_new_orleans",
                    },
                    "needs": ["Warn Lindholm and Sternberg about Konrad Weiss at Geneva station", "Board the Swiss express in 90 minutes"],
                    "intentions": "Wire Lake Geneva immediately and escort Antwerp's municipal brass crate south.",
                    "internal_monologue": "Gruber, Van Dijk, Rochefort, and Weiss all waiting on Swiss snow seventy-two hours early. Let them lobby all weekend; wait until Clarisse's Savannah seal, Adeline's New Orleans bronze, and Antwerp's Berth Seven brass click together on Henrik Lindholm's desk Tuesday noon.",
                },
                {
                    "character_id": "npc_lieve_peeters",
                    "entity_type": "human",
                    "unconscious_effects": "100% uncompelled archival triumph sealing Antwerp's municipal loan crate by the book.",
                    "whole_life_pressure": "Logging her official Saturday weekend artifact-loan form with Antwerp's museum director before lunch.",
                    "sensory_perceptions": {
                        "sight": "Salt-dark 1791 brass corner die fitting flush onto Pieter De Vries's charcoal triangle.",
                        "hearing": "Frau Ingrid Steiner confirming the tenth-of-a-millimeter match from Georgia.",
                        "touch_and_kinesthetics": "Warm cedar tray smooth under her wool gloves.",
                        "smell": "Cedar resin and crisp Scheldt air.",
                        "taste": "Pure civic satisfaction.",
                    },
                    "triggered_memories": ["Opening Felixpakhuis's 1791 Folio Seven three days ago and sensing a hidden piece still sat in storage."],
                    "emotions": {
                        "surface_emotion": "tart_proud_curatorial_precision",
                        "hidden_underlying_emotion": "thrilled_professional_joy",
                    },
                    "needs": ["Seal the official Antwerp municipal loan crate cleanly for Geneva's Tuesday hearing"],
                    "intentions": "Hand over the sealed municipal loan crate with strict return-by-Thursday receipts.",
                    "internal_monologue": "Three cities matching one 1791 brass discharge die down to a tenth of a millimeter! Tell Antwerp's museum board that municipal archives just solved a two-hundred-thirty-six-year maritime puzzle in bright daylight.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_240_script},
        "player_handoff": {
            "active_dilemma": "Uncompelled Mevrouw Peeters just uncovered Antwerp's 1791 Berth Seven brass corner die matching Savannah and New Orleans to the tenth of a millimeter, while Helena, Camille, and Ingrid fly to Lake Geneva and Gruber, Van Dijk, Rochefort, and Weiss converge on Switzerland 72 hours early.",
            "prompt": "Season 4 Act III closes on sunlit Antwerp Berth Seven Quay with 72 hours and 45 minutes to Tue Jan 19 noon CET. Ready to board the Swiss express south into Lake Geneva's Season 4 Grand Finale (Chunk 18)?",
        },
    }

    return [
        (move_237, beat_237),
        (move_238, beat_238),
        (move_239, beat_239),
        (move_240, beat_240),
    ]


def build_chunk_17_beats() -> list[tuple[str, dict[str, Any]]]:
    """Assemble all 16 sequential beats (225-240) for Season 4 Act III."""
    return (
        _build_beats_225_to_228()
        + _build_beats_229_to_232()
        + _build_beats_233_to_236()
        + _build_beats_237_to_240()
    )


def _append_custom_chunk17_qa(
    out_jsonl: Path,
    preserved_prior_curated: list[dict[str, Any]],
) -> int:
    """Append curated multi-hop Season 4 Act III (Beat 1 -> Beat 240) QA benchmarks while
    preserving all prior Season 1-4 Act II curated QA items."""
    existing = [
        json.loads(ln)
        for ln in out_jsonl.read_text(encoding="utf-8").splitlines()
        if ln.strip()
    ]
    seen_questions = {row.get("question", "") for row in existing}
    next_id = len(existing) + 1

    custom_chunk17_items = [
        {
            "category": "season_4_act_3_antwerp_lockout_and_pieter_de_vries_payoff",
            "target_entity": "npc_pieter_de_vries",
            "evidence_beats": [152, 155, 187, 224, 225, 227, 228, 229, 235, 236],
            "question": (
                "Trace how censured Sebastian Rochefort tried barring Katarina, Gabriel, and "
                "Celeste from Antwerp's Old Scheldt Customs Vault (Beat 227), how wholly "
                "uncompelled Chief Notary Pieter De Vries (freed in Savannah Beat 155) reacted "
                "when faced honestly on his own turf (Beat 229), and what two decisive impartial "
                "guild acts De Vries performed across Beats 229-236 without ever forgiving Katarina."
            ),
            "ground_truth": {
                "rochefort_barrier_and_de_vries_friction": "Intercepting them beneath Antwerp Centraal's dome (Beat 227), censured Sebastian Rochefort served formal notice of Thursday 10:00 AM's closed-door relocation of Chest #ANT-1791-07 to Zurich, citing Antwerp's closed-guild rule barring anyone without an active Scheldt Guild Observer Pass and betting Pieter De Vries still hated Katarina for Beat 152's Savannah compulsion. At Antwerp's Scheldt Guildhouse (Beat 229), wholly uncompelled Pieter De Vries stayed icy and unforgiving, ordering Katarina's hand off his desk rail and refusing reconciliation.",
                "impartial_guild_payoffs": "Strictly out of his 1690 Scheldt double-entry pride ('Scheldt Double-Entry, Zero Unlisted Principals') after seeing Hendrikus de Groot's 1791 log and Mevrouw Peeters's Folio Seven, De Vries issued a sealed Antwerp Guild Observer Pass directly into Celeste's glove admitting Geneva's live camera, testified autonomously against Rochefort's Zurich relocation inside the vault (Beat 235), co-sealed Chest #ANT-1791-07 into Neutral Triple-Seal Custody (Beat 236), and slid Gabriel a charcoal rubbing of the empty recessed triangular brass mortise milled inside Chest #ANT-1791-07's iron lid while frostily telling Katarina not to thank him.",
            },
        },
        {
            "category": "season_4_act_3_vermeulen_trigger_lifecycle_and_article_six_reversal",
            "target_entity": "npc_cornelis_vermeulen",
            "evidence_beats": [163, 209, 228, 230, 231, 233, 234, 235, 236],
            "question": (
                "Audit the complete lifecycle of trg_s4_vermeulen_scheldt_manifest_echo across "
                "Beats 228-235, verifying Beat 163's written open-cards oath, zero innocent "
                "Belgian mortals touched, Director Alois Gruber's Exception 1 collision, "
                "Exception 2's clean dissolution to expired, and Gruber's steep-cost Article Six "
                "counterstrike inside Antwerp's Old Scheldt Customs Vault."
            ),
            "ground_truth": {
                "planting_and_safeguards": "After uncompelled Archivist Mevrouw Lieve Peeters revealed Antwerp's suppressed 1791 Berth Seven Roll (#ANT-1791-07) and culpable Port Comptroller Cornelis Vermeulen's 1715 motto ('Schelde Tolls Bow to No Foreign Wax') plus solitary Wednesday 6:20 PM quay walk (Beat 228), Katarina honored Beat 163 and Beat 209's open-cards oath live on Helena's Savannah wire by writing Exception Two ('Scheldt Berth Seven, April 1791, Clean Discharge') in black ink and handing physical custody to Gabriel and Celeste (Beat 230). With Gabriel guarding Berth Seven's stone sluice arch ensuring zero Belgian mortals within four blocks, Katarina planted trg_s4_vermeulen_scheldt_manifest_echo strictly on culpable 290-year-old immortal Vermeulen (Beat 231).",
                "collision_dissolution_and_article_six": "Inside Antwerp's Old Scheldt Customs Vault Thursday morning (Beats 233-234), trg_s4_vermeulen_scheldt_manifest_echo fired live forcing Vermeulen to unbolt Chest #ANT-1791-07 under Henrik Lindholm's live Geneva lens exposing Clarisse's 1791 Savannah foundry deeds and Katarina + Gabriel's joint March 1791 Safe-Conduct Bond before Alois Gruber slammed down Vienna's 1791 Habsburg-Antwerp Transfer Patent beside their 1791 Dover Privateer Indemnity to trip Exception 1. Gabriel and Celeste spoke Exception Two beside De Groot's log and Peeters's Folio Seven, dissolving Vermeulen cleanly to expired as Peeters and De Vries killed Rochefort's Zurich relocation permanently (Beat 235). Gruber conceded relocation smoothly and read Article Six off their March 1791 bond, threatening Permanent European Maritime Exclusion against BOTH Katarina and Gabriel unless Savannah produces the complete 1791 Tri-Port Brass Discharge Stamp in Lake Geneva on Tue Jan 19 noon CET (locked into Neutral Triple-Seal Custody via trg_s4_antwerp_1791_safe_conduct_bond_escrow in Beat 236).",
            },
        },
        {
            "category": "season_4_act_3_harriet_hollis_unbought_and_four_city_convergence",
            "target_entity": "npc_harriet_hollis",
            "evidence_beats": [9, 42, 194, 200, 203, 204, 214, 232, 237, 238, 239],
            "question": (
                "Explain how both Alois Gruber (Beat 232) and Willem van Dijk (Beats 237-238) "
                "attempted to peel Harriet Hollis's Charleston Dockworkers' Marine Safety Fund "
                "away from Tuesday Jan 19's Geneva gavel, how Katarina and wholly uncompelled "
                "Harriet Hollis independently refused every buyout, and how Beat 239 fused all "
                "four cities onto one indivisible Season 4 Finale clock."
            ),
            "ground_truth": {
                "gruber_and_van_dijk_buyout_attempts": "On Antwerp's snowy Groenplaats (Beat 232), Director Alois Gruber offered to drop Vienna's Joint North Sea Appellate Seat petition immediately if Katarina abandoned Savannah's demand to treble-fine Rotterdam's Maas Exchange for Harriet Hollis's Charleston fund; Katarina refused flatly. Friday morning (Beat 237), Willem van Dijk filed an Emergency North Sea-Charleston Cross-Stay and sent local counsel offering Harriet Hollis $140,000 cash privately to seal Bram Vermeer's Folio 19 forever.",
                "unbought_refusal_and_indivisible_gavel": "On live four-city camera (Beat 238), wholly uncompelled Harriet Hollis tore Rotterdam's $140,000 private waiver cleanly in half atop the check while telling Katarina bluntly never to mistake working-harbor principle for forgiveness, and uncompelled Commissioner Eleanor Rutledge denied Van Dijk's Cross-Stay WITH PREJUDICE. Three hours later (Beat 239), Katarina, Helena, Camille, Celeste, Sternberg, Lindholm, Gruber, and Van Dijk co-entered trg_s4_triport_1791_charleston_restitution_convergence (90h clock to Tue Jan 19 noon CET in Lake Geneva) binding Savannah, New Orleans, Antwerp/Rotterdam, and Charleston onto one indivisible gavel.",
            },
        },
        {
            "category": "season_4_act_3_three_corners_1791_triport_brass_stamp",
            "target_entity": "obj_1791_triport_brass_stamp_corner_antwerp",
            "evidence_beats": [1, 12, 147, 159, 207, 212, 230, 236, 240],
            "question": (
                "Trace how three separate uncompelled craft traditions across Savannah, New "
                "Orleans, and Antwerp assembled the complete interlocking 1791 Tri-Port Brass "
                "Discharge Stamp blueprint by Beat 240 without a single mortal compulsion."
            ),
            "ground_truth": {
                "three_interlocking_corners": "First, wholly uncompelled Viennese master bookbinder Frau Ingrid Steiner lifted the 1790 leather spine off Whitaker Archive's founding ledger in Savannah using Beat 221's unfrozen European linen thread and discovered a hidden three-petal Flemish brass rubbing matching Clarisse's 1790 Savannah brass seal (Corner 1, Beats 230 & 240). Second, Dr. Camille Bouchard-Dupre matched her grandfather's 1791 Delfshaven four-notch ballast ironwork rubbing and Adeline's 1919 bronze counter-seal bevel in New Orleans (Corner 2, Beats 230 & 240). Third, after uncompelled Pieter De Vries provided a charcoal rubbing of the recessed triangular brass mortise inside Chest #ANT-1791-07's lid (Beat 236), wholly uncompelled Antwerp Senior Archivist Mevrouw Lieve Peeters located the physical 1791 Berth Seven brass corner die in Felixpakhuis's pilotage box and verified a tenth-of-a-millimeter fit through Gabriel's Savannah folding loupe, loaning it under official municipal seal for Geneva (Corner 3, Beat 240).",
            },
        },
        {
            "category": "zero_innocent_mortal_compulsion_season_4_act_3",
            "target_entity": "npc_lieve_peeters",
            "evidence_beats": [225, 228, 229, 230, 231, 235, 238, 240],
            "question": (
                "Verify that zero innocent mortals were compelled across all 16 beats of Season "
                "4 Act III (Beats 225-240, cumulative 240 beats) across Rotterdam, Antwerp, "
                "Charleston, Savannah, New Orleans, and Lake Geneva."
            ),
            "ground_truth": {
                "zero_mortal_compulsion_verified_240_beats": "Zero innocent mortals were compelled anywhere in Beats 225-240 (or across all 240 cumulative beats). Only culpable 290-year-old immortal Antwerp Scheldt Port Comptroller Cornelis Vermeulen was targeted (Beat 231) after honoring Beat 163's written open-cards oath with Gabriel securing zero Belgian mortals within four blocks, and cleanly dissolved to expired via Exception Two (Beat 235). Antwerp Archivist Mevrouw Lieve Peeters, Harriet Hollis, Commissioner Eleanor Rutledge, Frau Ingrid Steiner, Helena, Camille Bouchard-Dupre, Dr. Margot Beauchamp, Marcel, Arthur Pendelton, Lukas Steiner, Raymond Cleary, and Magistrate Beatrice Moreau all acted with 100% uncompelled autonomy, while freed immortals Pieter De Vries and Hendrikus de Groot acted wholly of their own free minds.",
            },
        },
        {
            "category": "season_4_act_3_intimacy_scars_and_finale_launchpad_beat_240",
            "target_entity": "pc_katarina",
            "evidence_beats": [1, 59, 119, 120, 182, 187, 226, 236, 237, 239, 240],
            "question": (
                "Audit Season 4 Act III's two earned consensual adult sensual sequences (Beats "
                "226 and 237), all persistent scars and invariants, and the exact six active "
                "triggers and Swiss cliffhanger entering Chunk 18 (Season 4 Finale, Beats 241-256)."
            ),
            "ground_truth": {
                "intimacy_sequences": "Beat 226 (Tue Jan 12 night at Veerhaven Inn before the southbound rail -> FADE OUT/IN -> Wed Jan 13 morning Gruber Belgian border crossing alarm) and Beat 237 (Thu Jan 14 night at Antwerp Old Town Inn after surviving Gruber's Article Six vault clash -> FADE OUT/IN -> Fri Jan 15 morning Van Dijk Charleston Cross-Stay alarm) both maintain 50% non-graphic soft-erotic adult prose and 50% crisp HBO fade-to-black.",
                "invariants_and_finale_launchpad": "At Beat 240 (Sat Jan 16, 2027 11:15 AM CET, 72h 45m to Tue Jan 19 noon CET), Katarina stands openly under her sole legal name with Beat 59 silver left-palm scar, Beat 119 left-rib scar, and healed pale-pink Beat 182 right-forearm scar; Gabriel carries Beat 59 rib scar with Beat 23 Austrian customs bar vacated; Celeste's 1919 Paris bank is free with Beat 120 censure intact; Bull Street 1790 Patent, Camille's 1842 Gulf Sanctuary Annex, and all 18,000 oz Bi-River Endowment bullion stay inviolate. Six active triggers converge onto Tue Jan 19 noon CET in Lake Geneva (trg_s4_rotterdam_antwerp_1790_syndicate_audit, trg_s4_charleston_1986_harbor_reckoning, trg_s4_rotterdam_general_average_escrow_lock, trg_s4_deschelde_1791_appellate_seat_lock, trg_s4_antwerp_1791_safe_conduct_bond_escrow, trg_s4_triport_1791_charleston_restitution_convergence), while Helena, Camille, and Frau Ingrid Steiner fly Sunday night to Geneva carrying Savannah's and New Orleans's brass seals and Gruber, Van Dijk, censured Rochefort, and Konrad Weiss arrive in Switzerland 72 hours early.",
            },
        },
    ]

    for row in preserved_prior_curated + custom_chunk17_items:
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


def _write_chunk_18_handoff(engine: RPGStateEngine, out_path: Path) -> Path:
    """Emit chunk_18_handoff.md combining a crisp Season 4 Act III Complete Ledger &
    Season 4 Finale Launchpad Brief (Beats 241-256) with the deterministic Beat 240 folded state."""
    generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=18,
        beats_per_chunk=16,
        out_path=out_path,
    )
    base_md = out_path.read_text(encoding="utf-8")
    season4_finale_banner = """# Season 4 Finale Launchpad Handoff Brief - *Magnolia Vault: The Velvet Alibi* (Chunk 18, Beats 241-256)

## Season 4 Act III Complete Ledger (Beats 225-240 Settled - 240 Cumulative Beats!)
- **What Just Happened (Tuesday Jan 12, 2027 7:30 PM CET -> Saturday Jan 16, 2027 11:15 AM CET):**
  - **Southbound Rail to Antwerp & Rochefort's Guild Lockout (Beats 225-228):** Corroborating wholly uncompelled **Hendrikus de Groot's** 1791 *De Schelde* docking log across Whitaker Archive (**Frau Ingrid Steiner** & **Margot Beauchamp**) and New Orleans (**Camille**) despite **Celeste's** prickly self-protective hesitation over her 36-hour-free 1919 Paris bank (Beat 225), Katarina and Gabriel shared an earned unmasked night at Veerhaven Inn fading into Sternberg's dawn wire that **Director Alois Gruber** crossed into Belgium at 5:30 AM (Beat 226). Beneath Antwerp Centraal's dome, **censured Sebastian Rochefort** ambushed them openly with formal notice of Thursday 10:00 AM's closed-door relocation of **Chest `#ANT-1791-07`** to Zurich, invoking Antwerp's closed-guild rule requiring a sitting notary's **Guild Observer Pass** and betting **Pieter De Vries** still hated Katarina over Beat 152 (Beat 227). At Antwerp's public **Felixpakhuis Old Scheldt Dock Archive**, **100% uncompelled Senior Archivist Mevrouw Lieve Peeters** matched Camille's rubbing and De Groot's log on pure archival merit to public **1791 Berth Seven Folio Seven (`#ANT-1791-07`)** proving clean April 1791 discharge, while exposing culpable Comptroller **Cornelis Vermeulen's** 1715 motto (*"Schelde Tolls Bow to No Foreign Wax"*) + solitary Wednesday 6:20 PM Berth Seven walk and revealing **Pieter De Vries** already lodged a guild protest against Rochefort (Beat 228).
  - **Uncompelled Pieter De Vries, Open Cards & Berth Seven Quay (Beats 229-232):** At Antwerp's Scheldt Guildhouse, **wholly uncompelled Pieter De Vries** (freed Beat 155) refused reconciliation or a handshake, yet strictly from 1690 Scheldt double-entry pride handed **Celeste** a sealed **Antwerp Guild Observer Pass** admitting Geneva's live camera tomorrow while warning Vermeulen took Gruber's six-month retainer (Beat 229). On Savannah's afternoon wire, **uncompelled Frau Ingrid Steiner** revealed a hidden **three-petal Flemish brass corner rubbing** sewn inside Whitaker Archive's 1790 leather spine, and Katarina honored **Beat 163's open-cards oath** by handing **Gabriel and Celeste** the written Exception Two card (*"Scheldt Berth Seven, April 1791, Clean Discharge"*) verified live by **Helena** (Beat 230). On deserted Berth Seven Quay (Gabriel guarding zero Belgian mortals within four blocks), Katarina planted **`trg_s4_vermeulen_scheldt_manifest_echo`** strictly on culpable 290-year-old immortal **Cornelis Vermeulen**, who tipped that Gruber arrived an hour earlier carrying BOTH Exception One patents (Beat 231). Beneath Groenplaats cathedral floodlights, **Director Alois Gruber** calmly offered to drop Vienna's Appellate Seat bid tonight if Katarina abandoned **Harriet Hollis's** Charleston treble-fine fund; Katarina refused flatly as Gruber warned her to read **Article Six** of her March 1791 bond tomorrow (Beat 232).
  - **Thursday's Old Scheldt Customs Vault Climax & Article Six Reversal (Beats 233-236):** Entering Antwerp's **Old Scheldt Customs Vault** Thursday 10:00 AM CET via De Vries's Guild Observer Pass alongside **uncompelled Mevrouw Peeters** and **uncompelled Pieter De Vries** before live Geneva, Savannah, and New Orleans cameras (Beat 233), `trg_s4_vermeulen_scheldt_manifest_echo` fired live forcing Vermeulen to unbolt **Chest `#ANT-1791-07`** exposing **Clarisse's missing 1791 Savannah foundry deeds** AND **Katarina + Gabriel's March 1791 joint Safe-Conduct Bond** before Gruber slammed down the **1791 Habsburg-Antwerp Transfer Patent + 1791 Dover Privateer Indemnity** tripping Exception One (Beat 234). Gabriel and Celeste spoke Exception Two beside De Groot's log and Folio Seven, **dissolving Vermeulen cleanly to `expired`**, while Peeters and De Vries **KILLED Rochefort's Zurich relocation raid permanently**! Yet Gruber conceded smoothly and read **Article Six** off Katarina + Gabriel's March 1791 bond: failing to produce the complete physical **1791 Tri-Port Brass Discharge Stamp** by **Tue Jan 19 noon CET** triggers **Permanent European Maritime Exclusion against BOTH Katarina and Gabriel** AND awards Vienna + Rotterdam the Joint North Sea Appellate Seat (Beat 235). That afternoon, Katarina, Gabriel, Celeste, Lindholm, Sternberg, and uncompelled Pieter De Vries co-entered **`trg_s4_antwerp_1791_safe_conduct_bond_escrow`** (`118h` clock -> **Tue Jan 19 noon CET**) locking Chest `#ANT-1791-07` into **Neutral Triple-Seal Court Custody**, and De Vries frostily slid Gabriel a charcoal rubbing of the **empty recessed triangular brass mortise** inside the chest lid showing three interlocking brass corners (Beat 236).
  - **Unbought Harriet Hollis, Four-City Convergence & The 72-Hour Finale Launchpad (Beats 237-240):** Following an earned unmasked night at Antwerp Old Town Inn fading into **Willem van Dijk's** dawn **Emergency North Sea-Charleston Cross-Stay** offering **Harriet Hollis** `$140,000` private cash (Beat 237), **100% uncompelled Harriet Hollis** tore Rotterdam's `$140,000` waiver cleanly in half on live four-city camera while flatly refusing easy forgiveness toward Katarina, and **uncompelled Commissioner Eleanor Rutledge** denied Van Dijk's Cross-Stay WITH PREJUDICE (Beat 238). That evening, all four cities co-entered **`trg_s4_triport_1791_charleston_restitution_convergence`** (`90h` clock -> **Tue Jan 19 noon CET** inside Lake Geneva's High Seat Chamber) locking every Season 4 stake onto **one indivisible Tuesday gavel** (Beat 239). Closing Act III on sunlit Saturday morning (**72h 45m to Tue Jan 19 noon CET**) beneath Berth Seven's 1715 brass lintel, **uncompelled Mevrouw Lieve Peeters** lifted **Antwerp's 1791 Berth Seven brass corner die (Corner 3)** from Felixpakhuis's box, matching **Clarisse's 1790 Savannah brass seal + Frau Ingrid Steiner's spine rubbing (Corner 1)** and **Camille's 1791 Delfshaven rubbing + Adeline's New Orleans bronze bevel (Corner 2)** to a tenth of a millimeter! **Helena, Camille, and Frau Ingrid Steiner** board Sunday's overnight diplomatic charter straight to Lake Geneva carrying Savannah's and New Orleans's seals, while **Celeste's Basel rail alert** warns that **Director Alois Gruber, Willem van Dijk, AND censured Sebastian Rochefort** crossed into Switzerland **72 hours early** to lobby two Alpine swing houses and **Konrad Weiss** was just spotted watching Lake Geneva's rail concourse ahead of Chest `#ANT-1791-07`'s escort convoy (Beat 240)!

## Active Season 4 Triggers Entering Chunk 18 (Season 4 Finale, Beat 241+)
1. **`trg_s4_triport_1791_charleston_restitution_convergence` (90-Hour Finale Clock -> ~72h 45m Remaining to Tue Jan 19, 2027 12:00 PM CET):** Indivisible Four-City Lake Geneva Grand Finale Compact uniting Savannah, New Orleans, Antwerp/Rotterdam, and Harriet Hollis's Charleston Dockworkers' Marine Safety Fund onto ONE Tuesday noon gavel.
2. **`trg_s4_antwerp_1791_safe_conduct_bond_escrow` (118-Hour Custody Clock -> ~72h 45m Remaining to Tue Jan 19, 2027 12:00 PM CET):** Neutral Triple-Seal Court Custody (Lindholm + Sternberg + Pieter De Vries) over rescued Chest `#ANT-1791-07` en route to Lake Geneva; governs Article Six (Permanent European Maritime Exclusion against BOTH Katarina & Gabriel vs. permanent discharge via the complete 1791 Tri-Port Brass Stamp).
3. **`trg_s4_deschelde_1791_appellate_seat_lock` (7-Day / 168h Clock -> ~72h 45m Remaining to Tue Jan 19, 2027 12:00 PM CET):** Kills Vienna + Rotterdam's Joint North Sea Appellate Seat permanently AND compels Maas Exchange treble 1986 marine-fraud restitution straight into Harriet Hollis's Charleston Marine Safety Fund upon clean proof.
4. **`trg_s4_rotterdam_general_average_escrow_lock` (14-Day / 336h Clock -> ~72h 45m Remaining to Tue Jan 19, 2027 12:00 PM CET):** Preserves Celeste's freed 1919 Paris bank (Beat 120 censure intact), unfrozen Bi-River Endowment European wires, joint safe-conduct, and strict sanctuary/zero-mortal-compulsion bounds through Tuesday noon.
5. **`trg_s4_rotterdam_antwerp_1790_syndicate_audit` (90-Day Overarching Clock):** Converging onto Lake Geneva's High Seat Chamber Tuesday noon CET to permanently extinguish all 1790-1791 North Sea liens.
6. **`trg_s4_charleston_1986_harbor_reckoning` (30-Day Overarching Clock):** Commissioner Eleanor Rutledge denied Van Dijk's Cross-Stay WITH PREJUDICE; unbought Harriet Hollis's Charleston Dockworkers' Marine Safety Fund resolves on Tuesday's Geneva gavel.
7. *(`trg_s4_vermeulen_scheldt_manifest_echo` was planted strictly on culpable 290-year-old immortal Cornelis Vermeulen in Beat 231, fired in Beat 234, and dissolved cleanly to `expired` via Exception 2 in Beat 235 with ZERO innocent mortals compelled!)*

## Permanent Costs, Scars & Hard Invariants Entering Chunk 18 (Beat 241+)
- **Zero innocent mortals compelled across all 240 beats** (Mevrouw Lieve Peeters, Mevrouw Annelies Verhoeven, Frau Ingrid Steiner, Harriet Hollis, Commissioner Eleanor Rutledge, Helena, Camille Bouchard-Dupre, Maître Simone Broussard, Marcel, Margot Beauchamp, Arthur Pendelton, Owen Gallagher, Raymond Cleary, Lukas Steiner, and Beatrice Moreau remain 100% uncompelled; Pieter De Vries, Hendrikus de Groot, and Cornelis Vermeulen all freed cleanly).
- **Katarina Petrova:** Standing openly under her true legal name (zero aliases); carries Beat 59 silver left-palm scar, Beat 119 left-rib scar, and healed pale-pink Beat 182 Bayou St. John right-forearm scar; boarding the Swiss express south to Lake Geneva in 90 minutes beside Gabriel and Celeste carrying Antwerp's municipal-loan 1791 Berth Seven brass corner die.
- **Gabriel:** Carries Beat 59 silver rib scar + faded Beat 182 forearm graze; Beat 23 Austrian customs bar permanently vacated; now contesting Article Six's European Exclusion threat beside Katarina in Lake Geneva.
- **Celeste de Montclair:** 1919 Paris Merchant Bank UNENCUMBERED AND FREE; Beat 120 Two-Year Geneva Enforcement Censure stays scrupulously intact; returning home to Lake Geneva's High Seat floor beside Katarina and Gabriel.
- **Transatlantic Convergence:** Helena, Camille Bouchard-Dupre, and Frau Ingrid Steiner fly Sunday night into Lake Geneva carrying Savannah's 1790 brass seal and New Orleans's 1919 bronze counter-seal while Bull Street 1790 Patent, Camille's 1842 Gulf Sanctuary Annex, and all 18,000 oz Bi-River Public Preservation Endowment bullion remain permanently inviolate under Beatrice Moreau, Marcel, Margot, Arthur, Owen, Raymond, and Lukas.

---

"""
    out_path.write_text(season4_finale_banner + base_md, encoding="utf-8")
    return out_path


def _assert_no_unicode_dashes(obj: Any, path: str = "root") -> None:
    """Recursively verify zero em-dashes (U+2014) and zero en-dashes (U+2013) anywhere."""
    if isinstance(obj, str):
        assert "\u2014" not in obj, f"Em-dash found at {path}: {obj[:120]!r}"
        assert "\u2013" not in obj, f"En-dash found at {path}: {obj[:120]!r}"
    elif isinstance(obj, dict):
        for k, v in obj.items():
            _assert_no_unicode_dashes(k, f"{path}.{k}(key)")
            _assert_no_unicode_dashes(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            _assert_no_unicode_dashes(item, f"{path}[{idx}]")


def main() -> None:
    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    if engine.beat_count != 224:
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_16.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 224, (
        f"Expected Chunk 16 checkpoint at beat_count == 224, got beat_count == {engine.beat_count}."
    )

    # Preserve existing curated non-auto Season 1-4 Act II QA items before export refreshes auto items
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

    beats = build_chunk_17_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 17 (Beats 225-240), got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_summaries: list[dict[str, Any]] = []
    chunk_17_records: list[dict[str, Any]] = []

    for offset, (player_move, beat_json) in enumerate(beats, start=225):
        _assert_no_unicode_dashes(player_move, f"beat_{offset}.player_move")
        _assert_no_unicode_dashes(beat_json, f"beat_{offset}.beat_json")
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
        chunk_17_records.append(rec)
        assert 350 <= rec["visible_words"] <= 500, (
            f"Beat {offset} visible_words={rec['visible_words']} outside [350, 500]"
        )
        assert v.metrics["dialogue_ratio"] >= 0.80, (
            f"Beat {offset} dialogue_ratio={v.metrics['dialogue_ratio']} below 0.80"
        )
        assert "\u2014" not in rec["clean_script"], f"Beat {offset} clean_script contains em-dash!"
        assert "\u2013" not in rec["clean_script"], f"Beat {offset} clean_script contains en-dash!"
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

    # Write chunk_17_beats.jsonl explicitly alongside cumulative beats.jsonl
    chunk_17_jsonl = OUT_DIR / "chunk_17_beats.jsonl"
    with chunk_17_jsonl.open("w", encoding="utf-8") as f:
        for rec in chunk_17_records:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    # Append crisp ~150-word Season 4 Act III chronicle summary for Chunk 17 (Beats 225-240)
    engine.arc_summaries.append({
        "chunk": 17,
        "beat_range": "225-240",
        "in_world_span": "2027-01-12T18:30:00Z -> 2027-01-16T10:15:00Z",
        "summary": (
            "Racing south from Rotterdam to Antwerp inside 48 hours on uncompelled Hendrikus de "
            "Groot's 1791 De Schelde log, Katarina, Gabriel, and censured Celeste broke "
            "Sebastian Rochefort's closed-guild lockout when uncompelled Archivist Mevrouw Lieve "
            "Peeters verified Antwerp's public 1791 Berth Seven Roll (#ANT-1791-07) and icy, "
            "uncompelled Pieter De Vries issued a lawful Guild Observer Pass strictly for Scheldt "
            "honor. Honoring Beat 163's open-cards oath after Frau Ingrid Steiner uncovered a "
            "three-petal 1791 Flemish rubbing sewn inside Whitaker's 1790 spine, Katarina planted "
            "and cleanly dissolved trg_s4_vermeulen_scheldt_manifest_echo on culpable 290-year-old "
            "immortal Cornelis Vermeulen inside Old Scheldt Customs Vault, saving Clarisse's "
            "foundry deeds and killing Rochefort's Zurich raid while Alois Gruber invoked Article "
            "Six threatening European Exclusion unless Savannah delivers the 1791 Tri-Port Brass "
            "Stamp Tuesday Jan 19 noon CET. After unbought Harriet Hollis tore Van Dijk's $140,000 "
            "Charleston waiver in half and all four cities locked onto one indivisible Geneva "
            "gavel, Mevrouw Peeters uncovered Antwerp's third brass corner die as Gruber, Van "
            "Dijk, Rochefort, and Weiss converged early on Switzerland."
        ),
    })

    # Save deterministic cumulative checkpoint (240 beats) and regenerate all exports
    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    sp_em_dashes = sp_text.count("\u2014")
    sp_en_dashes = sp_text.count("\u2013")
    assert sp_em_dashes == 0, f"FULL_SCREENPLAY.fountain contains {sp_em_dashes} em-dashes!"
    assert sp_en_dashes == 0, f"FULL_SCREENPLAY.fountain contains {sp_en_dashes} en-dashes!"

    qa_info = export_benchmark_qa(engine, qa_path)
    total_qa_items = _append_custom_chunk17_qa(qa_path, preserved_curated)
    assert total_qa_items >= 670, f"Expected >= 670 benchmark QA items, got {total_qa_items}"

    handoff_path = _write_chunk_18_handoff(engine, OUT_DIR / "chunk_18_handoff.md")

    chunk_17_visible_words = sum(b["visible_words"] for b in beat_summaries)
    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")]
    expired_triggers = [tid for tid, tr in engine.triggers.items() if tr.status == "expired"]

    assert active_triggers == [
        "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
        "trg_s4_charleston_1986_harbor_reckoning",
        "trg_s4_rotterdam_general_average_escrow_lock",
        "trg_s4_deschelde_1791_appellate_seat_lock",
        "trg_s4_antwerp_1791_safe_conduct_bond_escrow",
        "trg_s4_triport_1791_charleston_restitution_convergence",
    ], f"Unexpected active triggers at Beat 240: {active_triggers}"
    assert "trg_s4_vermeulen_scheldt_manifest_echo" in expired_triggers, (
        "Expected trg_s4_vermeulen_scheldt_manifest_echo to be cleanly expired at Beat 235!"
    )
    assert engine.rolling_lexicon_counts == {"bare_body": 1}, (
        f"Expected rolling_lexicon_counts == {{'bare_body': 1}}, got {engine.rolling_lexicon_counts}"
    )

    summary = {
        "status": "SUCCESS",
        "season_4_act_3_complete": True,
        "validation_errors": total_errors,
        "validation_warnings": total_warnings,
        "beat_count": engine.beat_count,
        "chunk_17_visible_words": chunk_17_visible_words,
        "cumulative_visible_words": total_visible_words,
        "cumulative_words_with_notes": total_words_with_notes,
        "screenplay_em_dashes": sp_em_dashes,
        "screenplay_en_dashes": sp_en_dashes,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": active_triggers,
        "expired_triggers_count": len(expired_triggers),
        "auto_qa_items": qa_info["total_qa_items"],
        "benchmark_qa_items": total_qa_items,
        "outputs": {
            "script": str(Path(__file__).resolve()),
            "chunk_17_beats_jsonl": str(chunk_17_jsonl),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": qa_info["out_path"],
            "chunk_18_handoff": str(handoff_path),
        },
        "per_beat": beat_summaries,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
