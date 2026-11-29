#!/usr/bin/env python3
"""Build, validate, fold, and export Chunk 18 - Season 4 Finale (Beats 241-256) of:
Magnolia Vault: The Velvet Alibi (05_savannah_katherine_double_life).

Season 4 Finale: The Lake Geneva Convergence & The Tri-Port Brass Stamp.
Resumes deterministically from the verified Chunk 17 Season 4 Act III checkpoint
(beat_count == 240) via RPGStateEngine.load_checkpoint(OUT_DIR) (auto-rebuilding via
build_chunk_17.py if beat_count != 240 for 100% reproducibility), advances 16 sequential
HBO-grade beats (Beats 241-256) with strictly monotonic ISO timestamps from Saturday
Jan 16, 2027 7:10 PM CET through Tuesday Jan 19, 2027 12:00 PM CET Lake Geneva High Seat
Convergence into Thursday Jan 21, 2027 5:50 PM EST Savannah Forsyth Balcony Curtain,
validates every beat with 0 errors, 0 warnings, 0 em-dashes, and 0 en-dashes, keeps
zero innocent mortals compelled across all 256 beats, plants and cleanly expires
trg_s4_brenner_triport_alloy_echo on culpable 275-year-old immortal Assayer Meister
Kaspar Brenner, cleanly retires ALL 6 Season 4 triggers to expired on Tue Jan 19 noon
CET, plants 2 crisp Season 5 (Final Season) hooks
(trg_s5_prague_1712_founding_charter_appeal and
trg_s5_eighth_seat_perpetual_succession_covenant), exports chunk_18_beats.jsonl, saves
cumulative world_state.json and beats.jsonl (256 beats), and exports
FULL_SCREENPLAY.fountain, benchmark_qa.jsonl, and chunk_19_handoff.md.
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


def _s4_active_audits(note: str, extra: list[dict[str, Any]] | None = None) -> list[dict[str, Any]]:
    """Build standard audit entries for all 6 active Season 4 finale triggers."""
    rows = [
        {
            "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
            "status": "active_latent",
            "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
            "interaction_or_collision": note,
        },
        {
            "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
            "status": "active_latent",
            "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
            "interaction_or_collision": note,
        },
        {
            "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
            "status": "active_latent",
            "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
            "interaction_or_collision": note,
        },
        {
            "trigger_id": "trg_s4_deschelde_1791_appellate_seat_lock",
            "status": "active_latent",
            "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_willem_van_dijk", "npc_alois_gruber"],
            "interaction_or_collision": note,
        },
        {
            "trigger_id": "trg_s4_antwerp_1791_safe_conduct_bond_escrow",
            "status": "active_latent",
            "targets": ["pc_katarina", "npc_gabriel", "npc_celeste", "npc_alois_gruber", "npc_willem_van_dijk"],
            "interaction_or_collision": note,
        },
        {
            "trigger_id": "trg_s4_triport_1791_charleston_restitution_convergence",
            "status": "active_latent",
            "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_camille_bouchard", "npc_alois_gruber", "npc_willem_van_dijk"],
            "interaction_or_collision": note,
        },
    ]
    if extra:
        rows.extend(extra)
    return rows


def _build_beats_241_to_244() -> list[tuple[str, dict[str, Any]]]:
    """Beats 241-244: Geneva Cornavin arrival past Konrad Weiss; Lake Geneva salon strategy
    with Savannah and New Orleans; Sunday Cantonal Customs Hall triumph protecting Chest
    #ANT-1791-07 in broad daylight; and Sunday Alpine swing-house clash with Gruber and Van Dijk."""

    # =========================================================================
    # BEAT 241: Geneva Cornavin Concourse - The Watchers on Platform Four
    # =========================================================================
    move_241 = (
        "Advancing seven hours and fifty-five minutes aboard the southbound Swiss express from "
        "Antwerp to Saturday evening, January 16, 2027 at 7:10 PM CET (1:10 PM EST), I step "
        "openly onto snow-dusted Geneva Cornavin Platform Four under my sole true legal name "
        "beside Gabriel and censured Celeste carrying Antwerp's municipal-loan Corner Three die "
        "sealed in cedar. Spotting Vienna courier Konrad Weiss twenty paces down near the "
        "freight crane beside Senior Assessor Henrik Lindholm and Grafin Mathilde von Sternberg, "
        "I propose routing Chest #ANT-1791-07 through Geneva's open Cantonal Customs Hall "
        "tomorrow morning under live cameras rather than any private diplomatic siding."
    )

    beat_241_script = (
        "INT. GENEVA CORNAVIN RAIL CONCOURSE - EVENING (SATURDAY, JAN 16, 2027 - 7:10 PM CET / 1:10 PM EST)\n\n"
        "Dry alpine snow drifts beneath iron train sheds as Katarina, Gabriel, and Celeste clear "
        "the southbound express coach carrying Mevrouw Peeters's cedar-boxed Corner Three die. "
        "Twenty paces down Platform Four, Konrad Weiss closes a black leather notebook beside "
        "the diplomatic freight crane and strolls unhurriedly toward the concourse arch. "
        + sc(
            "W",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "geneva_cornavin_concourse",
                "emotional": "electric_72h_season_4_finale_resolve -> razor_alpine_arrival_vigilance",
            },
            "Katarina arrived openly in Geneva carrying Antwerp's Corner 3 die with 64h 50m to Tuesday noon",
        )
        + "\n\nSTERNBERG\n"
        "Sixty-four hours and fifty minutes until Tuesday noon, Katarina Petrova, and look who "
        "just finished timing our freight platform like a Swiss watchmaker. Konrad Weiss did not "
        "cross Basel to admire snow. Worse, Alois Gruber, Willem van Dijk, and censured "
        "Sebastian Rochefort already took private supper two hours ago with our two wavering "
        "Alpine swing houses, Frau Verena von Hallwyl of Zurich and Ratsherr Jakob Moser of Bern.\n\n"
        "CELESTE\n"
        "Save the Alpine panic, Mathilde, and stop staring at my bare Beat One-Twenty wrist as if "
        "my censure erased my memory of Geneva politics. Verena von Hallwyl never sells Zurich's "
        "vote over one plate of venison, and Jakob Moser hates Dutch tariff bullies almost as "
        "much as he distrusts Savannah rookies. What exactly did Gruber pitch them?\n\n"
        "LINDHOLM\n"
        "A thirty-year Rhine-to-Maas freight exemption for Swiss barges in exchange for Vienna "
        "and Rotterdam's Joint North Sea Appellate Seat, plus a quiet rumor that Chest ANT-1791-07 "
        "might lose clean chain of custody on a closed diplomatic rail siding tomorrow morning. "
        + sc(
            "M",
            "person_or_agent",
            "npc_henrik_lindholm",
            25,
            {
                "location": "geneva_cornavin_concourse",
                "emotional": "impartial_bernese_vigilance",
                "knowledge_gained": "katarina_proposed_public_cantonal_customs_hall_routing_to_block_weiss",
            },
            "Lindholm welcomed Katarina's public Swiss customs routing proposal against Konrad Weiss",
        )
        + "Your counter-proposal is clean Swiss law, Katarina Petrova. Routing Chest ANT-1791-07 "
        "straight through our sunlit Cantonal Customs Freight Hall at eleven-twenty tomorrow "
        "morning with live cameras and Chief Inspector Reto Baumann strips Weiss of every dark "
        "siding.\n\n"
        "GABRIEL\n"
        "Even better: wholly uncompelled Pieter De Vries rides the overnight Flemish guard car "
        "beside that chest strictly for Scheldt guild honor. If Weiss or Rochefort tries stalling "
        "triple-seal transit in broad Sunday daylight, they have to explain it to an incorruptible "
        "Swiss customs chief and Antwerp's own sitting notary on camera.\n\n"
        "STERNBERG\n"
        "Smart move on the freight hall. Only remember our second board: Hallwyl and Moser granted "
        "both sides a joint conservatory hearing on Quai du Mont-Blanc tomorrow afternoon at "
        "three-forty. Bring more than clever rail schedules, Katarina, because Gruber already "
        "told Zurich your 1712 Prague ledger left cracks nobody in America understands.\n\n"
        "CELESTE\n"
        "My townhouse parlor has hot coffee and a dry vault for Antwerp's brass corner. Let us "
        "call Helena and Camille before their Sunday charter wheels lift off Georgia tarmac."
    )

    beat_241 = {
        "turn_metadata": {
            "beat_id": 241,
            "scene_title": "The Watchers on Platform Four",
            "location_id": "geneva_cornavin_concourse",
            "in_world_timestamp": "2027-01-16T18:10:00Z",
            "in_world_day_label": "Saturday, Jan 16, 2027 - 7:10 PM CET (1:10 PM EST)",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 55 minutes",
            "calendar_check": "Advances monotonically +7h55m from Beat 240 (2027-01-16T10:15:00Z) to Sat Jan 16, 2027 7:10 PM CET; 64h 50m remain to Tue Jan 19 12:00 PM CET.",
            "why_cut_here": "Lands immediately on Geneva Cornavin Platform Four with Konrad Weiss clocking the freight crane and Sternberg revealing Gruber's Alpine swing-house dinner.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants Lindholm to move Chest #ANT-1791-07 into sunlit Cantonal Customs Hall tomorrow morning while Sternberg demands concrete leverage for Zurich and Bern.",
                    "what_if_they_fail": "Weiss clouds Chest #ANT-1791-07's chain of custody overnight or Alpine swing houses hand Gruber a Tuesday majority.",
                    "why_now": "64 hours and 50 minutes remain before Tuesday's indivisible Lake Geneva gavel.",
                },
                "value_charge_flip": "momentum: + -> contested",
                "active_opposition_and_clock": "Konrad Weiss staking out Geneva's rail crane + Gruber/Van Dijk/Rochefort lobbying House Hallwyl and House Moser ahead of Tue Jan 19 noon CET.",
                "someone_behaves_badly": "Sternberg jabs pointedly at Celeste's bare Beat 120 censured wrist while questioning Savannah's Alpine credibility.",
            },
            "core_problem": "Savannah found all three 1791 brass corners, yet Vienna and Rotterdam reached Switzerland first to contest both Chest #ANT-1791-07's transit and two Alpine swing seats.",
            "pressure_and_dilemma": "Must neutralize Konrad Weiss's escort threat strictly through public Swiss protocol without violence or touching mortal minds, while winning two unsentimental Swiss houses.",
            "active_triggers_and_rules_audit": _s4_active_audits(
                "All 6 Season 4 triggers converging monotonically onto Tue Jan 19 noon CET (64h 50m remaining); zero innocent mortals touched."
            ),
            "who_knows_what": {
                "npc_konrad_weiss": {
                    "knows": ["Katarina, Gabriel, and Celeste just arrived on Platform Four carrying a sealed cedar case", "Chest #ANT-1791-07 arrives Sunday morning"],
                    "falsely_believes": ["Chest #ANT-1791-07 will clear through the quiet diplomatic siding where Rochefort's Basel quarantine writ can stall it"],
                    "hides": ["Basel cantonal customs delay petition tucked inside his coat"],
                    "must_not_know": ["That Lindholm just approved public Cantonal Freight Hall routing under Chief Inspector Reto Baumann"],
                },
                "npc_mathilde_von_sternberg": {
                    "knows": ["Gruber, Van Dijk, and Rochefort dined with Verena von Hallwyl and Jakob Moser", "Both Alpine swing houses granted a 3:40 PM Sunday joint hearing"],
                    "falsely_believes": ["Savannah may struggle to answer Gruber's 30-year Rhine-Maas barge discount"],
                    "hides": ["Quiet respect for Katarina's clean daylight customs counterplay"],
                    "must_not_know": ["How Harriet Hollis's Folio 19 proof will reframe North Sea monopoly risk for Zurich"],
                },
            },
            "cause_and_effect": "Beat 240 warned that Gruber, Van Dijk, Rochefort, and Weiss crossed into Switzerland early -> Because Katarina arrives on Platform Four spotting Weiss beside the freight crane -> Lindholm shifts Chest #ANT-1791-07 into Geneva's public Cantonal Customs Hall for Sunday morning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Feel ashamed of her Beat 120 censure or apologize to Sternberg.",
                    "original_chosen_reaction": "Snap back dryly at Sternberg staring at her bare wrist and dissect Hallwyl and Moser's exact Swiss mercantile motives.",
                    "new_light_reframe": "Shows Celeste's Beat 120 censure stays scrupulously intact without diminishing her four-century parliamentary sharpness.",
                    "voice_fingerprint_check": "Acidic Parisian aristocratic realism.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Razor alertness tracking Konrad Weiss's unhurried stride beside the snow-dusted freight crane.",
                    "whole_life_pressure": "Guarding Antwerp's loaned Corner 3 die inside her leather satchel while 64h 50m tick down.",
                    "sensory_perceptions": {
                        "sight": "Alpine snow drifting under Cornavin's steel vaulting; Weiss closing his leather notebook.",
                        "hearing": "Brake air hissing off international coaches; Sternberg's brisk Viennese cadence.",
                        "touch_and_kinesthetics": "Beat 59 scarred left palm resting steady on the cedar box clasp.",
                        "smell": "Cold iron, snow, roasted chestnuts from the concourse kiosk.",
                        "taste": "Crisp mountain frost.",
                    },
                    "triggered_memories": ["Stepping off Vienna's tram onto Josefstadter Strasse snow back in Season Two."],
                    "emotions": {
                        "surface_emotion": "cool_tactical_clarity",
                        "hidden_underlying_emotion": "fierce_resolve_to_keep_every_move_in_daylight",
                    },
                    "needs": ["Lock public Cantonal Hall routing for Chest #ANT-1791-07", "Coordinate Savannah and New Orleans charter arrival"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Protective calm walking legally across Swiss stone with his Austrian bar vacated and his eye on Weiss.",
                    "whole_life_pressure": "Keeping Pieter De Vries's overnight Flemish escort arrival synchronized with Lindholm.",
                    "sensory_perceptions": {
                        "sight": "Weiss disappearing toward the station exit while Lindholm stamps the public hall order.",
                        "hearing": "Platform chimes in French and German.",
                        "touch_and_kinesthetics": "Beat 1 silver watch cold inside his wool pocket beside Marcel's folding loupe.",
                        "smell": "Snow and oiled rail steel.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Standing on Rotterdam Centraal platform ten days ago bracing for Van Dijk."],
                    "emotions": {
                        "surface_emotion": "steady_grounded_resolve",
                        "hidden_underlying_emotion": "quiet_pride_in_katarinas_daylight_craft",
                    },
                    "needs": ["Keep Chest #ANT-1791-07 inside public Swiss light tomorrow morning"],
                    "intentions": "Escort Katarina and Celeste cleanly to Maison de Montclair for the Savannah wire.",
                    "internal_monologue": "Weiss measured the diplomatic siding down to the minute, and Katarina just moved the whole chess match onto public granite before his boots hit the curb.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Stung pride over Sternberg glancing at her uncapped Beat 120 wrist, immediately sharpened into tactical precision.",
                    "whole_life_pressure": "Protecting her newly freed 1919 Paris bank while hosting Savannah on her own Lake Geneva turf.",
                    "sensory_perceptions": {
                        "sight": "Snowflakes catching on Mathilde von Sternberg's fur collar.",
                        "hearing": "Lindholm confirming Chief Inspector Reto Baumann's morning shift.",
                        "touch_and_kinesthetics": "Cold alpine breeze against her un-signeted wrist.",
                        "smell": "Wet wool and coal-bright winter air.",
                        "taste": "Dry determination.",
                    },
                    "triggered_memories": ["Walking out of Palais Bruckner without her silver envoy braid in Beat 122."],
                    "emotions": {
                        "surface_emotion": "tart_parisian_poise",
                        "hidden_underlying_emotion": "fierce_determination_to_win_without_pardon",
                    },
                    "needs": ["Secure Corner 3 inside her Geneva safe", "Brief Helena and Camille before their flight"],
                    "intentions": "Lead Katarina, Gabriel, and Sternberg back to her Old Town salon immediately.",
                    "internal_monologue": "Mathilde can glare at my bare wrist all winter. On Tuesday noon my floor vote still counts just as loud as hers, and Zurich listens to balance sheets, not silver braids.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_241_script},
        "player_handoff": {
            "active_dilemma": "Konrad Weiss is timing Chest #ANT-1791-07's arrival while Gruber and Van Dijk already dined with Geneva's two Alpine swing houses.",
            "prompt": "Reach Celeste's Old Town salon to lock Antwerp's Corner 3 die dry and coordinate Savannah and New Orleans's overnight charter.",
        },
    }

    # =========================================================================
    # BEAT 242: Maison de Montclair Salon - The Alpine Swing Houses' Ledger
    # =========================================================================
    move_242 = (
        "Advancing three hours and twenty minutes to Saturday night at 10:30 PM CET (4:30 PM EST / "
        "3:30 PM CST) inside Celeste's quiet silver-lit Lake Geneva Old Town parlor where her "
        "Beat 120 censure decree hangs unhidden beside the hearth, I lock Antwerp's Corner Three "
        "brass die beside Pieter De Vries's charcoal mortise rubbing and open the live wire to "
        "Savannah and New Orleans. Checking that Bull Street, Camille's 1842 studio, and Clarisse's "
        "18,000-ounce Bi-River Endowment stand bolted inviolate before Helena, Camille, and Frau "
        "Ingrid Steiner board tomorrow's charter, I press Grafin Mathilde von Sternberg for the "
        "exact ledger pressure governing Zurich's Verena von Hallwyl and Bern's Jakob Moser."
    )

    beat_242_script = (
        "INT. CELESTE'S LAKE GENEVA OLD TOWN SALON - NIGHT (SATURDAY, JAN 16, 2027 - 10:30 PM CET / 4:30 PM EST)\n\n"
        "Silver sconces warm tall French bookshelves and Celeste's framed Beat 120 censure decree "
        "beside the glowing transatlantic monitor. On Savannah's screen sit Helena wearing her "
        "Beat 1 sapphire brooch, uncompelled Frau Ingrid Steiner packing her leather calipers, "
        "Dr. Camille Bouchard-Dupre holding Adeline's bronze counter-seal, and Magistrate "
        "Beatrice Moreau. "
        + sc(
            "W",
            "object",
            "obj_antwerp_corner_3_die",
            25,
            {
                "spatial_location": "geneva_celeste_salon_safe",
                "physical_condition": "sealed_under_felixpakhuis_municipal_loan_wax",
            },
            "Antwerp's 1791 Berth Seven brass corner die secured dry inside Celeste's Lake Geneva safe",
        )
        + "\n\nHELENA (V.O.)\n"
        "Camille flew in from New Orleans two hours ago, Katarina, and every lock on our side "
        "of the Atlantic stays solid. Bull Street's 1790 Patent, Camille's 1842 Gulf Sanctuary "
        "Annex, and all eighteen thousand ounces of Clarisse's public Bi-River Endowment sit "
        "bolted inviolate behind Beatrice, Marcel, Margot, Arthur, Owen, Raymond, and Lukas. "
        "Clarisse's 1790 Savannah brass seal, Adeline's bronze bevel, and Marcel's German-silver "
        "dividers fly straight into Geneva Cointrin Monday morning.\n\n"
        "INGRID (V.O.)\n"
        "And I packed my 1790 Whitaker spine rubbing dry between two beechwood press boards so no "
        "baggage handler bends a tenth of a millimeter! Tell that pompous Ringstrasse banker "
        "Alois Gruber a Viennese bookbinder is coming to inspect his math in person.\n\n"
        "CAMILLE (V.O.)\n"
        "Plus my certified Delfshaven ironwork rubbings are sealed right beside Adeline's bronze. "
        "Now tell us straight about those two Swiss swing seats before our plane lifts tomorrow.\n\n"
        "STERNBERG\n"
        "Listen closely, Savannah and New Orleans, because Verena von Hallwyl and Jakob Moser do "
        "not care one franc about Georgia courage. Hallwyl runs Zurich's oldest Rhine barge "
        "underwriting consortium; Moser guards Bern's sovereign constitutional registry. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            25,
            {
                "location": "geneva_celeste_salon",
                "emotional": "tart_parisian_poise -> sharp_strategic_clarity",
            },
            "Celeste mapped Zurich and Bern's exact Rhine underwriting vulnerabilities against Rotterdam",
        )
        + "Gruber offered Hallwyl thirty years of discounted Rotterdam North Sea clearances, while "
        "whispering to Moser that Katarina Petrova's 1712 Prague exoneration left an unresolved "
        "founding-charter cloud over Savannah's Eighth Seat.\n\n"
        "CELESTE\n"
        "Which hands us the exact scalpel for three-forty tomorrow, Mathilde. Verena von Hallwyl "
        "does NOT love monopolies; she merely fears Rhine tariff hikes. Wait until she reads "
        "Bram Vermeer's impounded Folio Nineteen from Charleston proving Rotterdam's Maas "
        "Exchange collected four hundred ten thousand twice while starving an honest dock family. "
        "If Willem van Dijk cheats South Carolina brokers behind closed books, Zurich barges "
        "will be his next lunch.\n\n"
        "BEATRICE (V.O.)\n"
        "Commissioner Eleanor Rutledge already transmitted certified Charleston transcripts of "
        "Folio Nineteen and Harriet Hollis's torn waiver straight onto Henrik Lindholm's Geneva "
        "clerk desk! Zero innocent mortals touched anywhere across four seasons. Rest tonight, "
        "Katarina; eleven-twenty tomorrow morning belongs to Geneva's Freight Hall."
    )

    beat_242 = {
        "turn_metadata": {
            "beat_id": 242,
            "scene_title": "The Alpine Swing Houses' Ledger",
            "location_id": "geneva_celeste_salon",
            "in_world_timestamp": "2027-01-16T21:30:00Z",
            "in_world_day_label": "Saturday, Jan 16, 2027 - 10:30 PM CET (4:30 PM EST)",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 20 minutes",
            "calendar_check": "Advances monotonically +3h20m from Beat 241 to Sat Jan 16, 2027 10:30 PM CET; 61h 30m remain to Tue Jan 19 noon CET.",
            "why_cut_here": "Locks the transatlantic charter departure and identifies Hallwyl's Rhine barge exposure plus Gruber's early Prague 1712 whisper to Moser.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Celeste want Sternberg to expose what Gruber offered Zurich and Bern so Savannah can counter-frame Tuesday's vote.",
                    "what_if_they_fail": "Hallwyl and Moser swing to Vienna-Rotterdam for Rhine tariff discounts.",
                    "why_now": "Helena, Camille, and Ingrid depart Sunday; Sunday's Freight Hall and Conservatory hearings decide momentum.",
                },
                "value_charge_flip": "uncertainty: - -> focused_leverage",
                "active_opposition_and_clock": "Gruber's Rhine-Maas barge discount pitch to Hallwyl + 1712 constitutional whisper to Moser; 61h 30m to Tue Jan 19 noon CET.",
                "someone_behaves_badly": "None required this beat; Sternberg stays unsentimentally blunt about Swiss mercantile self-interest.",
            },
            "core_problem": "Swiss swing houses value predictable Rhine freight over Atlantic ideals, while Gruber quietly seeds doubts about 1712 Prague constitutional standing.",
            "pressure_and_dilemma": "Must win Hallwyl and Moser strictly through transparent commercial proof and open multi-port parity with zero compulsion.",
            "active_triggers_and_rules_audit": _s4_active_audits(
                "All 6 Season 4 triggers ticking cleanly toward Tue Jan 19 noon CET (61h 30m left); sanctuaries bolted inviolate."
            ),
            "who_knows_what": {
                "npc_helena": {
                    "knows": ["Bull Street, Camille's 1842 studio, and 18,000 oz endowment are secure", "She, Camille, and Ingrid fly Sunday carrying Corners 1 and 2"],
                    "falsely_believes": ["Tuesday's vote rests purely on proving the three corners fit"],
                    "hides": ["Quiet excitement at facing Lake Geneva's High Seat floor in person"],
                    "must_not_know": ["That Gruber is already preparing a Monday technical alloy challenge"],
                },
                "npc_celeste": {
                    "knows": ["Verena von Hallwyl fears opaque monopolies even more than Rhine tariffs", "Eleanor Rutledge wired certified Folio 19 transcripts to Geneva"],
                    "falsely_believes": ["Gruber's 1712 whisper to Jakob Moser is merely idle lobbying noise"],
                    "hides": ["Deep satisfaction seeing her framed Beat 120 censure hold steady without shame"],
                    "must_not_know": ["That impeached Ludvik Kral is preparing a formal 1712 Founding-Charter appeal"],
                },
            },
            "cause_and_effect": "Beat 241 flagged Gruber's Alpine swing-house dinner -> Because Beatrice wired certified Folio 19 Charleston transcripts to Geneva -> Celeste and Katarina arm themselves to expose Rotterdam's monopoly risk to Verena von Hallwyl tomorrow afternoon.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ingrid_steiner",
                    "obvious_cliche_reaction": "Express nervous fear about traveling to Switzerland for a high-stakes hearing.",
                    "original_chosen_reaction": "Briskly press her 1790 Whitaker spine rubbing between beechwood boards and tease Alois Gruber's math.",
                    "new_light_reframe": "Grounds the global stakes in tactile, uncompelled Viennese craft.",
                    "voice_fingerprint_check": "Dry, practical Viennese master-bookbinder warmth.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quietly registering Sternberg's mention of Gruber's 1712 Prague whisper to Bern.",
                    "whole_life_pressure": "61h 30m to Tuesday noon while keeping Helena, Camille, and Ingrid's transit spotless.",
                    "sensory_perceptions": {
                        "sight": "Celeste's Beat 120 censure framed straight on the parlor wall; Helena's sapphire brooch bright on screen.",
                        "hearing": "Ingrid Steiner's crisp Viennese laugh over the speaker.",
                        "touch_and_kinesthetics": "Warm porcelain rim against her Beat 59 scarred left palm.",
                        "smell": "Roast coffee and dry beeswax from Celeste's paneled library.",
                        "taste": "Dark Swiss roast.",
                    },
                    "triggered_memories": ["Breaking open the two January folders on Bull Street's workbench back in Beat 190."],
                    "emotions": {
                        "surface_emotion": "composed_strategic_focus",
                        "hidden_underlying_emotion": "warm_gratitude_for_four_cities_standing_free",
                    },
                    "needs": ["Protect Chest #ANT-1791-07 tomorrow morning", "Win Hallwyl and Moser cleanly tomorrow afternoon"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Steady tactical readiness checking the clock for Pieter De Vries's Sunday train.",
                    "whole_life_pressure": "Ensuring zero slip-ups at Geneva Cantonal Freight Hall at 11:20 AM.",
                    "sensory_perceptions": {
                        "sight": "Pieter De Vries's charcoal triangle laid beside Celeste's mahogany desk lamp.",
                        "hearing": "Beatrice confirming Eleanor Rutledge's Charleston wire landed clean.",
                        "touch_and_kinesthetics": "Warmth of the hearth against his back.",
                        "smell": "Woodsmoke and old leather bindings.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Standing on Charleston's King Street Wharf watching Harriet Hollis refuse to fold."],
                    "emotions": {
                        "surface_emotion": "calm_grounded_readiness",
                        "hidden_underlying_emotion": "quiet_watchfulness_over_grubers_prague_whisper",
                    },
                    "needs": ["Keep Sunday morning's Cantonal Hall handover clean"],
                    "intentions": "Review tomorrow's Freight Hall protocol beside Katarina before turning in.",
                    "internal_monologue": "Folio Nineteen hits Zurich right where Rotterdam hurts most. Only I did not like hearing Alois whisper 1712 into a Bernese jurist's ear.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Crisp Parisian pride defending her home turf with her Beat 120 censure openly visible.",
                    "whole_life_pressure": "Keeping her newly freed 1919 Paris bank insulated from Tuesday's storm.",
                    "sensory_perceptions": {
                        "sight": "Her framed censure ink gleaming quiet under silver wall sconces.",
                        "hearing": "Camille confirming Delfshaven ironwork rubbings fly tomorrow.",
                        "touch_and_kinesthetics": "Cool silver coffee spoon between gloved fingers.",
                        "smell": "Dark coffee and winter pine.",
                        "taste": "Crisp espresso.",
                    },
                    "triggered_memories": ["Signing her Beat 120 censure on Vienna's green marble without begging for mercy."],
                    "emotions": {
                        "surface_emotion": "sharp_strategic_clarity",
                        "hidden_underlying_emotion": "unexpected_loyalty_to_the_atlantic_coalition",
                    },
                    "needs": ["Flip Hallwyl and Moser toward open multi-port parity"],
                    "intentions": "Prepare certified copies of Folio 19 for tomorrow's 3:40 PM conservatory pitch.",
                    "internal_monologue": "Wait until Verena von Hallwyl reads Bram Vermeer's November 1986 double payout. Zurich bankers forgive ruthlessness; they never forgive sloppy double-billing.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_242_script},
        "player_handoff": {
            "active_dilemma": "Chest #ANT-1791-07 arrives at Geneva's public Cantonal Customs Freight Hall at 11:20 AM tomorrow where Konrad Weiss and Rochefort wait to stall its seals.",
            "prompt": "Meet Pieter De Vries, Henrik Lindholm, and Swiss Customs Chief Reto Baumann at the sunlit Freight Hall tomorrow morning.",
        },
    }

    # =========================================================================
    # BEAT 243: Geneva Cantonal Customs Hall - Daylight Over Triple Seals
    # =========================================================================
    move_243 = (
        "Advancing twelve hours and fifty minutes to bright Sunday morning, January 17, 2027 at "
        "11:20 AM CET (5:20 AM EST), forty-eight hours and forty minutes before Tuesday's gavel, "
        "I stand openly under my sole true legal name beside Gabriel, Celeste, and Senior "
        "Assessor Henrik Lindholm inside Geneva's glass-roofed Cantonal Customs Freight Hall as "
        "riveted Chest #ANT-1791-07 rolls off the Antwerp rail car flanked by wholly uncompelled "
        "Pieter De Vries. Leaving Swiss Cantonal Customs Chief Herr Reto Baumann 100 percent "
        "uncompelled and avoiding any brawl when Konrad Weiss and censured Sebastian Rochefort "
        "serve a Basel customs-quarantine delay writ, I calmly invoke Swiss Federal Transit "
        "Transparency Article Four so Baumann and De Vries verify all three wax seals live on camera."
    )

    beat_243_script = (
        "INT. GENEVA CANTONAL CUSTOMS FREIGHT HALL - DAY (SUNDAY, JAN 17, 2027 - 11:20 AM CET / 5:20 AM EST)\n\n"
        "High winter sun floods steel-and-glass arches as Swiss bailiffs wheel riveted Chest "
        "ANT-1791-07 onto the public granite inspection deck beside wholly uncompelled Pieter "
        "De Vries. Stepping neatly into the sunlit aisle with zero guards, Konrad Weiss and "
        "censured Sebastian Rochefort hand a blue-ribboned Basel cantonal quarantine writ to "
        "uncompelled Swiss Customs Chief Herr Reto Baumann. "
        + sc(
            "W",
            "object",
            "obj_1791_deschelde_chest_contents",
            25,
            {
                "spatial_location": "geneva_cantonal_customs_hall",
                "physical_condition": "triple_seals_lindholm_sternberg_devries_intact",
            },
            "Chest #ANT-1791-07 arrived in Geneva's public Cantonal Freight Hall under intact neutral triple seals",
        )
        + "\n\nROCHEFORT\n"
        "Good morning, Chief Inspector Baumann, and lovely Swiss sunshine, Katarina Petrova. "
        "Under Basel Cantonal Customs Circular Nine, this eighteenth-century riveted chest "
        "crossed two borders lacking a modern metallurgic phytosanitary stamp. We formally "
        "petition a thirty-six-hour cantonal quarantine hold inside Freight Annex B until "
        "clearance audits conclude!\n\n"
        "WEISS\n"
        "Purely routine Swiss border diligence, Assessor Lindholm. Thirty-six hours puts release "
        "near midnight Monday, leaving plenty of time unless Savannah fears a clean customs log.\n\n"
        "Wholly uncompelled Pieter De Vries ignores Katarina completely, stepping straight to "
        "Chief Inspector Baumann's brass inspection rail with dry, bristling Antwerp pride.\n\n"
        "DE VRIES\n"
        "Spare Swiss customs your Belgian fairy tales, Sebastian! I signed Antwerp's export "
        "manifest myself and rode beside these three seals from Flanders to Geneva without "
        "blinking. Chief Inspector Baumann, Katarina Petrova just cited Federal Transit "
        "Transparency Article Four: inspect all three court wax seals right here under this "
        "skylight and live High Seat camera!\n\n"
        "Wholly uncompelled Reto Baumann, fifty-six with thick bifocals and brisk Genevois "
        "impatience, checks Bernese crimson, Sternberg silver-fox, and Scheldt gold wax seals "
        "under his pocket magnifier, then slams a crisp red stamp straight across Rochefort's "
        "Basel writ. "
        + sc(
            "W",
            "object",
            "obj_1791_deschelde_chest_contents",
            50,
            {
                "spatial_location": "geneva_high_seat_vault",
                "physical_condition": "cleared_by_swiss_cantonal_customs_under_live_camera",
            },
            "Uncompelled Swiss Customs Chief Reto Baumann rejected Rochefort's Basel delay writ and cleared Chest #ANT-1791-07 into Geneva High Seat Vault",
        )
        + "\n\nBAUMANN\n"
        "Basel Circular Nine applies to raw timber crates, not diplomatic court evidence bearing "
        "intact Swiss Federal High Seat wax! Quarantine delay REJECTED for lack of probable "
        "cause! Bailiffs, roll Chest ANT-1791-07 straight into the High Seat Vault under double "
        "key right now! Next time try wasting Zurich's Sunday morning instead of mine, gentlemen.\n\n"
        "LINDHOLM\n"
        "Chest ANT-1791-07 logged intact inside Geneva High Seat Vault at eleven thirty-four! "
        "Thank you, Chief Inspector Baumann, and thank you, Pieter De Vries.\n\n"
        "Konrad Weiss folds the rejected Basel writ cleanly without a flicker of heat, inclining "
        "his head once toward Katarina as Rochefort turns sharply toward the granite exit.\n\n"
        "WEISS\n"
        "Daylight Swiss procedure instead of dark sidings. Director Gruber will appreciate your "
        "discipline, Frau Petrova. See you at three-forty on Quai du Mont-Blanc."
    )

    beat_243 = {
        "turn_metadata": {
            "beat_id": 243,
            "scene_title": "Daylight Over Triple Seals",
            "location_id": "geneva_cantonal_customs_hall",
            "in_world_timestamp": "2027-01-17T10:20:00Z",
            "in_world_day_label": "Sunday, Jan 17, 2027 - 11:20 AM CET (5:20 AM EST)",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 50 minutes",
            "calendar_check": "Advances monotonically +12h50m from Beat 242 to Sun Jan 17, 2027 11:20 AM CET; 48h 40m remain to Tue Jan 19 noon CET.",
            "why_cut_here": "Resolves the Chest #ANT-1791-07 escort tension cleanly through uncompelled Swiss daylight procedure (zero shootout, zero mortal compulsion) and pivots straight to Quai du Mont-Blanc.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Weiss and Rochefort want Baumann to divert Chest #ANT-1791-07 into a 36h quarantine siding; Katarina and De Vries demand live public Article Four clearance.",
                    "what_if_they_fail": "Chest #ANT-1791-07 disappears into an unmonitored Annex B siding, clouding chain of custody ahead of Tuesday.",
                    "why_now": "Chest #ANT-1791-07 just rolled off the Antwerp train with 48h 40m on the clock.",
                },
                "value_charge_flip": "custody_security: threatened -> vaulted_clean",
                "active_opposition_and_clock": "Konrad Weiss and censured Sebastian Rochefort testing Basel customs delay loopholes; 48h 40m to Tue Jan 19 noon CET.",
                "someone_behaves_badly": "Pieter De Vries pointedly ignores Katarina while snapping at Rochefort strictly for Scheldt guild honor.",
            },
            "core_problem": "Weiss and Rochefort weaponize a technical Basel customs circular to pull Chest #ANT-1791-07 out of daylight custody.",
            "pressure_and_dilemma": "Any physical skirmish or mind-trick on a Swiss border inspector voids Exception Two instantly; only strict public Swiss law defeats the writ.",
            "active_triggers_and_rules_audit": _s4_active_audits(
                "Neutral Triple-Seal Custody verified intact inside Geneva High Seat Vault with zero mortals compelled (48h 40m left)."
            ),
            "who_knows_what": {
                "npc_reto_baumann": {
                    "knows": ["Three diplomatic court seals sit unbroken on Chest #ANT-1791-07", "Basel Circular Nine does not cover sealed court evidence"],
                    "falsely_believes": ["This is an aggressive commercial heritage custody fight"],
                    "hides": ["Mild irritation at having his Sunday shift interrupted by Belgian lawyers"],
                    "must_not_know": ["Anything about immortals or supernatural compulsion"],
                },
                "npc_pieter_de_vries": {
                    "knows": ["He escorted Chest #ANT-1791-07 cleanly from Antwerp to Geneva High Seat Vault", "Rochefort tried stalling it with a fake phytosanitary writ"],
                    "falsely_believes": ["Gruber has run out of procedural blocks before Tuesday"],
                    "hides": ["Unshaken Flemish pride in keeping Antwerp's seals spotless"],
                    "must_not_know": ["That Gruber is preparing a Monday metallurgical challenge against Savannah's Corner 1"],
                },
            },
            "cause_and_effect": "Beat 241 moved the arrival into the public Cantonal Customs Hall -> Because Baumann inspects all three unbroken seals live under Federal Transparency Article Four -> Rochefort's 36-hour quarantine raid dies on arrival and Chest #ANT-1791-07 enters High Seat Vault safely.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_konrad_weiss",
                    "obvious_cliche_reaction": "Snarl threats or pull a concealed blade on the platform.",
                    "original_chosen_reaction": "Fold the rejected writ neatly with cool Viennese respect for Katarina's daylight discipline and exit cleanly.",
                    "new_light_reframe": "Maintains prestige-drama realism where Vienna plays chess, not cartoon villainy.",
                    "voice_fingerprint_check": "Dry, clipped Viennese diplomatic courier poise.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Crisp satisfaction watching daylight Swiss law dismantle Weiss's siding trap without a drop of blood or compulsion.",
                    "whole_life_pressure": "Four hours until the Alpine swing-house hearing at Quai du Mont-Blanc.",
                    "sensory_perceptions": {
                        "sight": "Winter sun glinting off Baumann's red rejection stamp and Chest #ANT-1791-07 rolling into the High Seat vault lift.",
                        "hearing": "Steel wheels echoing cleanly across granite; De Vries's crisp Flemish rebuke.",
                        "touch_and_kinesthetics": "Cold hall air against her Beat 59 scarred left hand.",
                        "smell": "Diesel exhaust, floor polish, cold stone.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Watching uncompelled Registrar Owen Gallagher hold River Street's vault honest in Season One."],
                    "emotions": {
                        "surface_emotion": "calm_vindicated_poise",
                        "hidden_underlying_emotion": "sharp_readiness_for_gruber_at_340pm",
                    },
                    "needs": ["Keep Baumann 100% uncompelled", "Prepare Folio 19 proof for Hallwyl and Moser"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Relaxed vigilance watching Weiss and Rochefort leave the granite floor empty-handed.",
                    "whole_life_pressure": "Watching Rochefort's tense posture closely in case Antwerp tries something reckless later.",
                    "sensory_perceptions": {
                        "sight": "Unbroken Bernese crimson, silver-fox, and Scheldt gold seals.",
                        "hearing": "Lindholm logging vault intake at 11:34 AM.",
                        "touch_and_kinesthetics": "Warmth of his wool coat against winter draft.",
                        "smell": "Cold stone and rail grease.",
                        "taste": "Dry satisfaction.",
                    },
                    "triggered_memories": ["Standing beside Marcel and Arthur watching Savannah's harbor open cleanly."],
                    "emotions": {
                        "surface_emotion": "quiet_grounded_triumph",
                        "hidden_underlying_emotion": "steady_watchfulness_for_grubers_next_move",
                    },
                    "needs": ["Back Katarina and Celeste cleanly before Zurich and Bern at 3:40 PM"],
                    "intentions": "Walk out beside Katarina and Celeste toward Quai du Mont-Blanc.",
                    "internal_monologue": "Not a single punch thrown, not a single mortal mind touched, and Chest ANT-1791-07 sits locked behind Geneva iron.",
                },
                {
                    "character_id": "npc_pieter_de_vries",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Fierce autonomous Flemish ledger pride keeping distance from Katarina while hammering Rochefort.",
                    "whole_life_pressure": "Returning his certified Scheldt transit stub to Antwerp once Tuesday adjourns.",
                    "sensory_perceptions": {
                        "sight": "Sebastian Rochefort stalking out past the glass doors.",
                        "hearing": "Baumann rejecting the Basel writ.",
                        "touch_and_kinesthetics": "Heavy Antwerp seal ring steady on his finger.",
                        "smell": "Granite dust and freezing air.",
                        "taste": "Cold satisfaction.",
                    },
                    "triggered_memories": ["Handing Celeste the Antwerp Guild Observer Pass strictly for Scheldt honor in Beat 229."],
                    "emotions": {
                        "surface_emotion": "stiff_unsentimental_dignity",
                        "hidden_underlying_emotion": "quiet_relief_that_antwerps_seal_held",
                    },
                    "needs": ["Witness Tuesday's chest opening impartially and return home"],
                    "intentions": "Log his custody receipt with Lindholm and avoid social chatter with Katarina.",
                    "internal_monologue": "Antwerp's triple seal reached Geneva's vault without a scratch. That satisfies my oath; Madame Petrova still gets zero warm handshakes.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_243_script},
        "player_handoff": {
            "active_dilemma": "Chest #ANT-1791-07 sits safely inside Geneva High Seat Vault, yet Gruber and Van Dijk now pitch Zurich's Verena von Hallwyl and Bern's Jakob Moser at 3:40 PM.",
            "prompt": "Step into the Quai du Mont-Blanc conservatory with Celeste and Sternberg to counter Vienna-Rotterdam's North Sea monopoly bid.",
        },
    }

    # =========================================================================
    # BEAT 244: Quai du Mont-Blanc Conservatory - Two Alpine Seats and the North Sea Tariff
    # =========================================================================
    move_244 = (
        "Advancing four hours and twenty minutes to Sunday afternoon, January 17, 2027 at 3:40 PM "
        "CET (9:40 AM EST) inside the glass lakeside conservatory on Quai du Mont-Blanc overlooking "
        "frozen Lake Geneva, I step openly under my sole true legal name beside Gabriel, censured "
        "Celeste, and Grafin Mathilde von Sternberg opposite Director Alois Gruber and Syndic "
        "Willem van Dijk. Leaving Alpine swing peers Frau Verena von Hallwyl and Ratsherr Jakob "
        "Moser 100 percent uncompelled, I counter Gruber's 30-year Rhine-Maas barge discount by "
        "laying Eleanor Rutledge's certified Charleston Folio 19 marine-fraud transcript and our "
        "Open Multi-Port Atlantic-North Sea Parity charter cleanly across the marble table."
    )

    beat_244_script = (
        "INT. QUAI DU MONT-BLANC GLASS CONSERVATORY - LAKE GENEVA - AFTERNOON (SUNDAY, JAN 17, 2027 - 3:40 PM CET)\n\n"
        "Pale winter glare reflects off choppy steel-blue lake water onto potted laurel trees. "
        "Seated side by side behind green marble sit Zurich banker Frau Verena von Hallwyl, "
        "fifty-two in outward years with crisp frost-blond poise, and Bernese patrician Ratsherr "
        "Jakob Moser, sixty in dark wool. Across from them stand Director Alois Gruber and Syndic "
        "Willem van Dijk opposite Katarina, Gabriel, Celeste, and Mathilde von Sternberg. "
        + sc(
            "M",
            "person_or_agent",
            "npc_verena_von_hallwyl",
            25,
            {
                "location": "geneva_quai_conservatory",
                "emotional": "frosty_zurich_skepticism -> razor_commercial_interest",
                "knowledge_gained": "rotterdam_maas_exchange_double_collected_410k_on_impounded_folio_19",
            },
            "Verena von Hallwyl studied Charleston's certified Folio 19 marine-fraud transcript proving Rotterdam double-billing",
        )
        + "\n\nVAN DIJK\n"
        "Look at simple European geography, Frau von Hallwyl and Ratsherr Moser. Rotterdam and "
        "Vienna offer Swiss Rhine barges thirty years of fixed North Sea port tariffs under one "
        "predictable Joint Appellate Seat. What does Georgia offer Switzerland except loud "
        "transatlantic lawsuits?\n\n"
        "HALLWYL\n"
        "Hold your Dutch brochure one minute, Willem, and let me ask Katarina Petrova straight. "
        "Why should Zurich trust an open multi-port parity charter pitched by a censured Paris "
        "envoy and a woman who admitted under oath to staging a 1986 Charleston warehouse fire?\n\n"
        "CELESTE\n"
        "Read page three of South Carolina Commissioner Eleanor Rutledge's certified transcript "
        "before judging Georgia, Verena! Yes, Katarina confessed 1986 openly and paid sixty-four "
        "thousand out of her own pocket. Now look at Bram Vermeer's impounded Folio Nineteen "
        "straight from Willem van Dijk's own Maas Exchange: four hundred ten thousand dollars "
        "paid out twice in November 1986 while starving a working Charleston family, followed "
        "Friday by a one-hundred-forty-thousand-dollar hush-money check Harriet Hollis tore "
        "in half on camera! Hand Rotterdam a closed North Sea appellate monopoly, Zurich, and "
        "your Rhine barges will be paying hidden surcharges before Easter!\n\n"
        "Verena von Hallwyl lifts her silver spectacles slowly off Eleanor Rutledge's stamped "
        "Folio 19 page, casting one arctic Zurich glance sideways at Willem van Dijk.\n\n"
        "MOSER\n"
        "Troubling Dutch bookkeeping indeed, Willem, which gives Bern pause on any closed "
        "monopoly. Yet do not celebrate early, Katarina Petrova. "
        + sc(
            "M",
            "person_or_agent",
            "npc_jakob_moser",
            25,
            {
                "location": "geneva_quai_conservatory",
                "emotional": "stiff_bernese_caution",
                "knowledge_gained": "both_alpine_swing_houses_require_flawless_physical_mating_of_all_three_1791_brass_corners",
            },
            "Jakob Moser conditioned Bern's swing vote on flawless physical mating of all three brass corners Tuesday noon",
        )
        + "Our two Alpine houses will back Open Multi-Port Parity ONLY if all three physical "
        "corners of the 1791 Tri-Port Brass Stamp mate cleanly inside Chest ANT-1791-07 under "
        "Henrik Lindholm's loupe at Tuesday noon with zero procedural defect.\n\n"
        "GRUBER\n"
        "A completely fair Swiss standard, Ratsherr Moser! Haus Bruckner welcomes strict "
        "physical verification on Tuesday noon, right down to metallurgical alloy authentication "
        "by Geneva's own High Seat Assayer. Do have a pleasant Sunday evening overlooking the "
        "lake, Katarina Petrova; Monday morning brings your Savannah cousins ashore."
    )

    beat_244 = {
        "turn_metadata": {
            "beat_id": 244,
            "scene_title": "Two Alpine Seats and the North Sea Tariff",
            "location_id": "geneva_quai_conservatory",
            "in_world_timestamp": "2027-01-17T14:40:00Z",
            "in_world_day_label": "Sunday, Jan 17, 2027 - 3:40 PM CET (9:40 AM EST)",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 20 minutes",
            "calendar_check": "Advances monotonically +4h20m from Beat 243 to Sun Jan 17, 2027 3:40 PM CET; 44h 20m remain to Tue Jan 19 noon CET.",
            "why_cut_here": "Exposes Rotterdam's Folio 19 double-billing to Zurich and Bern, flips Hallwyl off Van Dijk's monopoly pitch, and plants Gruber's chilling hint about Geneva's High Seat Assayer.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Celeste want Hallwyl and Moser to reject Vienna-Rotterdam's monopoly; Gruber quietly locks the test onto metallurgical alloy authentication.",
                    "what_if_they_fail": "Alpine swing houses hand Gruber and Van Dijk the Joint Appellate Seat.",
                    "why_now": "44h 20m remain before Tuesday noon and Helena's transatlantic flight departs tonight.",
                },
                "value_charge_flip": "alpine_swing_votes: against -> conditional_open",
                "active_opposition_and_clock": "Gruber smoothly seeding Tuesday's High Seat metallurgical alloy trap while 44h 20m tick down.",
                "someone_behaves_badly": "Hallwyl bluntly throws Katarina's 1986 Charleston confession and Celeste's Beat 120 censure into their faces across marble.",
            },
            "core_problem": "Folio 19 breaks Rotterdam's monopoly charm, yet Gruber already pivoted to a technical metallurgical verification gate.",
            "pressure_and_dilemma": "Win Zurich and Bern cleanly without compelling either Alpine peer while anticipating Gruber's alloy trap.",
            "active_triggers_and_rules_audit": _s4_active_audits(
                "Alpine swing houses conditional on flawless physical mating of all three 1791 brass corners at Tue Jan 19 noon CET (44h 20m left)."
            ),
            "who_knows_what": {
                "npc_alois_gruber": {
                    "knows": ["Hallwyl just recoiled at Van Dijk's Folio 19 double-billing", "High Seat Assayer Meister Kaspar Brenner sits on Haus Bruckner's silent 1894 Zurich pension"],
                    "falsely_believes": ["Savannah cannot anticipate or bypass a formal High Seat alloy challenge before Tuesday"],
                    "hides": ["Monday morning technical filing demanding Brenner inspect Clarisse's Corner 1 alloy"],
                    "must_not_know": ["That Camille and Frau Ingrid Steiner carry both hydrostatic craft skill and 1790 spine rubbings"],
                },
                "npc_verena_von_hallwyl": {
                    "knows": ["Rotterdam's Maas Exchange double-collected $410,000 in 1986 and tried bribing Harriet Hollis Friday", "Open Multi-Port Parity protects Zurich barges better than a Rotterdam monopoly"],
                    "falsely_believes": ["High Seat Assayer Kaspar Brenner is completely impartial"],
                    "hides": ["Sharp annoyance at Willem van Dijk hiding Folio 19 over Saturday dinner"],
                    "must_not_know": ["That Kaspar Brenner holds a silent Haus Bruckner Zurich pension"],
                },
            },
            "cause_and_effect": "Beat 243 vaulted Chest #ANT-1791-07 safely -> Because Katarina and Celeste expose Rotterdam's Folio 19 fraud to Hallwyl and Moser -> Both Alpine houses pivot toward Open Multi-Port Parity pending Tuesday's physical stamp test, prompting Gruber to cue Geneva's High Seat Assayer.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_verena_von_hallwyl",
                    "obvious_cliche_reaction": "Applaud Katarina warmly for defending Charleston dockworkers.",
                    "original_chosen_reaction": "Grill Katarina ruthlessly over 1986 first, then pivot strictly on Zurich barge self-interest after reading Folio 19.",
                    "new_light_reframe": "Makes Swiss diplomacy feel genuinely HBO-sharp and unsentimental.",
                    "voice_fingerprint_check": "Ice-clear Zurich merchant-banker pragmatism.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant mental red flag the second Alois Gruber smiled and mentioned 'metallurgical alloy authentication.'",
                    "whole_life_pressure": "Tracking Helena, Camille, and Ingrid's overnight flight across the Atlantic.",
                    "sensory_perceptions": {
                        "sight": "Hallwyl's sharp glance cutting sideways at Willem van Dijk; Gruber's unruffled silver beard.",
                        "hearing": "Moser setting Bern's strict Tuesday standard.",
                        "touch_and_kinesthetics": "Beat 59 scarred palm steady against the warm marble table rim.",
                        "smell": "Laurel leaves, lake frost, crisp parchment.",
                        "taste": "Sharp vigilance.",
                    },
                    "triggered_memories": ["Hearing Alois Gruber plant a quiet footnote in Vienna before springing Clause Nine."],
                    "emotions": {
                        "surface_emotion": "composed_daylight_command",
                        "hidden_underlying_emotion": "alert_focus_on_genevas_assayer",
                    },
                    "needs": ["Welcome Helena, Camille, and Ingrid Monday morning", "Audit Geneva's High Seat Assayer immediately"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Catching the exact same alloy-authentication tell in Gruber's cadence.",
                    "whole_life_pressure": "Keeping Katarina grounded tonight before Monday's final 24-hour sprint.",
                    "sensory_perceptions": {
                        "sight": "Van Dijk's knuckles tightening silently over his green admiralty folder.",
                        "hearing": "Gruber's smooth farewell across the glass hall.",
                        "touch_and_kinesthetics": "Cold alpine sunlight on his wool shoulder.",
                        "smell": "Crushed laurel and dry stone.",
                        "taste": "Iron calm.",
                    },
                    "triggered_memories": ["Standing in New Orleans watching Gruber play polite chess right before Christmas noon."],
                    "emotions": {
                        "surface_emotion": "steady_watchful_focus",
                        "hidden_underlying_emotion": "deep_pride_watching_celeste_and_katarina_dismantle_rotterdam",
                    },
                    "needs": ["Give Katarina one honest, unhurried evening overlooking Lake Geneva before Monday breaks"],
                    "intentions": "Walk back along the lakefront with Katarina once Gruber exits.",
                    "internal_monologue": "Hallwyl just turned cold on Rotterdam in three minutes flat. Only Alois never drops a phrase like metallurgical alloy authentication by accident.",
                },
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Effortless centuries-old Austrian poise adjusting boards mid-stride without a ripple of anger.",
                    "whole_life_pressure": "Coordinating Kaspar Brenner's Monday morning technical motion cleanly.",
                    "sensory_perceptions": {
                        "sight": "Lake Geneva shimmering ice-blue beyond frosted glass.",
                        "hearing": "Moser insisting on zero procedural defects.",
                        "touch_and_kinesthetics": "Gold Haus Bruckner signet smooth against his glove.",
                        "smell": "Winter citrus and cedar.",
                        "taste": "Dry Austrian composure.",
                    },
                    "triggered_memories": ["Watching Katarina turn down his velvet offer beneath Antwerp's Groenplaats floodlights."],
                    "emotions": {
                        "surface_emotion": "serene_patrician_courtesy",
                        "hidden_underlying_emotion": "keen_intellectual_respect_paired_with_ruthless_resolve",
                    },
                    "needs": ["File the Monday metallurgical verification challenge cleanly under High Seat rules"],
                    "intentions": "Confer briefly with Van Dijk outside before filing tomorrow morning's alloy motion.",
                    "internal_monologue": "Willem's 1986 Charleston greed just cost us Zurich's warmth. Good thing Haus Bruckner never relies solely on Dutch ledgers; tomorrow Meister Brenner tests their 1790 brass.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_244_script},
        "player_handoff": {
            "active_dilemma": "Folio 19 turned Zurich and Bern toward Open Multi-Port Parity pending Tuesday's stamp test, yet Gruber just telegraphed a metallurgical assay challenge.",
            "prompt": "Take one earned, unmasked Sunday night overlooking Lake Geneva with Gabriel before Helena, Camille, and Frau Ingrid Steiner touch down Monday morning.",
        },
    }

    return [
        (move_241, beat_241),
        (move_242, beat_242),
        (move_243, beat_243),
        (move_244, beat_244),
    ]


def _build_beats_245_to_248() -> list[tuple[str, dict[str, Any]]]:
    """Beats 245-248: Earned unmasked Lake Geneva intimacy fading into Monday arrival & Gruber's
    alloy challenge; three-city reunion on Alpine stone; open-cards oath + planting
    trg_s4_brenner_triport_alloy_echo on culpable 275-year-old immortal Assayer Kaspar Brenner;
    and Monday night four-city briefing with unbought Harriet Hollis + Gruber's parting omen."""

    # =========================================================================
    # BEAT 245: Lake Geneva Old Town Inn Parlor - Snow on the Alp, Scar on Scar
    # =========================================================================
    move_245 = (
        "Advancing eight hours and twenty minutes to Sunday night at 11:00 PM CET inside our "
        "candlelit Lake Geneva Old Town parlor overlooking moonlit Alpine water while Helena, "
        "Camille, and Frau Ingrid Steiner cross the Atlantic overhead, I lay Gabriel's closed "
        "Beat 1 silver pocket watch beside Pieter De Vries's charcoal mortise triangle and my "
        "notes on Gruber's assayer hint. Stepping straight into Gabriel's unhurried embrace with "
        "zero masks left between us, I guide his warm hands beneath my silk collar as slow kisses "
        "trace jaw, neck, collarbone, and parted lips across our matching scars in quiet shared "
        "breath, before fading cleanly to black straight into Monday morning at 7:45 AM CET as "
        "Celeste raps sharply on our door with landing news and Gruber's dawn motion."
    )

    beat_245_script = (
        "INT. LAKE GENEVA OLD TOWN INN PARLOR - NIGHT (SUNDAY, JAN 17, 2027 - 11:00 PM CET)\n\n"
        "Moonlight silvers Lake Geneva beside Gabriel's closed silver watch and Pieter De Vries's "
        "charcoal triangle. Gabriel slips dark wool past Katarina's healed right forearm, framing "
        "her face softly. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "geneva_inn_parlor",
                "emotional": "composed_daylight_command -> deeply_centered_alpine_parity",
            },
            "Katarina met Gabriel in unguarded consenting closeness overlooking Lake Geneva before Monday's convergence",
        )
        + "\n\nGABRIEL\n"
        "Chest ANT-1791-07 sits behind Swiss iron without a bruise on one mortal clerk, Hallwyl "
        "just turned ice-cold on Willem van Dijk's double-billing, and Helena, Camille, and "
        "Ingrid are flying straight across the dark ocean right now carrying Savannah and New "
        "Orleans in their bags.\n"
        "Leave Tuesday's assayer outside that oak bolt until sunrise, love. Come flush into my "
        "hands while the stove holds steady warmth against the lake frost. Let my mouth linger "
        "slow along your jaw and down the warm curve of your throat, kissing gently across the "
        "soft hollow above your collarbone while my palms glide warm down your waist, hips, and "
        "spine beneath dark silk. Easy over your knitted Beat One-Nineteen left ribs and your "
        "healed Bayou forearm; feel how quiet and steady your breath runs against my parted lips "
        "when neither of us hides a single scar.\n\n"
        "Katarina rests her scarred palm over his silver rib line as slow kisses deepen in candlelight. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "geneva_inn_parlor",
                "emotional": "steady_watchful_focus -> deeply_anchored_geneva_devotion",
            },
            "Gabriel shared unhurried consenting closeness with Katarina overlooking winter Lake Geneva",
        )
        + "\n\nGABRIEL\n"
        "No fire escapes on Lake Geneva, Katarina Petrova. Stay warm right here against me until "
        "Swiss morning hits our glass.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. LAKE GENEVA OLD TOWN INN PARLOR - MORNING (MONDAY, JAN 18, 2027 - 7:45 AM CET / 1:45 AM EST)\n\n"
        "Monday sun stripes two Swiss coffee mugs as Celeste steps in dropping a crimson Geneva slip.\n\n"
        "CELESTE\n"
        "Drink fast, both of you! First, Helena, Camille, and Frau Ingrid Steiner just cleared "
        "Geneva Cointrin customs ten minutes ago with Savannah's 1790 brass seal and Adeline's "
        "bronze bevel untouched! Now read why Alois Gruber smiled yesterday afternoon: twenty "
        "minutes ago he filed an Emergency Metallurgical Alloy Challenge invoking Geneva's "
        "sitting High Seat Assayer, Meister Kaspar Brenner, to certify whether Savannah's "
        "Corner One was recast after 1850 before it touches Chest ANT-1791-07! Twelve-thirty "
        "courtyard briefing with Mathilde; pull on warm wool!\n\n"
        "GABRIEL\n"
        "There is the exact trap Gruber telegraphed yesterday afternoon. Give us five minutes "
        "for coats, Celeste; we meet Helena, Camille, and Ingrid in broad daylight."
    )

    beat_245 = {
        "turn_metadata": {
            "beat_id": 245,
            "scene_title": "Snow on the Alp, Scar on Scar",
            "location_id": "geneva_inn_parlor",
            "in_world_timestamp": "2027-01-18T06:45:00Z",
            "in_world_day_label": "Monday, Jan 18, 2027 - 7:45 AM CET (1:45 AM EST)",
        },
        "author_simulation": {
            "time_step_duration": "16 hours 5 minutes",
            "calendar_check": "Advances monotonically from Sun Jan 17 3:40 PM CET through 11:00 PM CET intimacy + crisp FADE OUT/IN to Mon Jan 18, 2027 7:45 AM CET; 28h 15m remain to Tue Jan 19 noon CET.",
            "why_cut_here": "Delivers Season 4 Finale's first earned 50/50 soft-erotic + fade-to-black adult intimacy beat honoring every permanent scar, then snaps straight into Monday's airport landing and Gruber's Kaspar Brenner alloy challenge.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel claim one unarmored Alpine night before Celeste brings Monday's urgent metallurgical challenge.",
                    "what_if_they_fail": "Meister Kaspar Brenner disqualifies Clarisse's Corner 1 brass before Tuesday's gavel.",
                    "why_now": "Helena, Camille, and Ingrid just landed at Cointrin with 28 hours left.",
                },
                "value_charge_flip": "peace: + -> urgent_mobilization",
                "active_opposition_and_clock": "Gruber's Emergency Metallurgical Alloy Challenge naming High Seat Assayer Kaspar Brenner; 28h 15m to Tue Jan 19 noon CET.",
                "someone_behaves_badly": "None; Celeste bursts in briskly without knocking twice.",
            },
            "core_problem": "All three physical brass corners are finally in the same Swiss city, yet Gruber just erected a metallurgical certification gate right in front of Chest #ANT-1791-07.",
            "pressure_and_dilemma": "Must verify whether Kaspar Brenner is an honest mortal Swiss scientist (untouchable!) or a culpable syndicate immortal, while uniting Savannah, New Orleans, and Vienna craft.",
            "active_triggers_and_rules_audit": _s4_active_audits(
                "28h 15m remain to Tue Jan 19 noon CET; all three brass corners are now physically in Geneva as Gruber invokes High Seat Assayer Kaspar Brenner."
            ),
            "who_knows_what": {
                "npc_celeste": {
                    "knows": ["Helena, Camille, and Ingrid landed cleanly at Geneva Cointrin", "Gruber filed an Emergency Metallurgical Alloy Challenge invoking Meister Kaspar Brenner"],
                    "falsely_believes": ["Brenner may simply be an impartial Bernese bureaucrat until she checks his 1894 ledger"],
                    "hides": ["Fierce relief that Savannah and New Orleans made it across the ocean safely"],
                    "must_not_know": ["What exact Exception One seals Gruber is already shipping to Brenner"],
                },
                "npc_gabriel": {
                    "knows": ["All three corners are now in Geneva", "Gruber's Sunday hint about metallurgical authentication just became a formal filing"],
                    "falsely_believes": ["They have a quiet morning before noon until Celeste bursts in"],
                    "hides": ["Quiet awe at how completely unarmored Katarina has become beside him"],
                    "must_not_know": ["That Kaspar Brenner sits on an 1894 Haus Bruckner pension"],
                },
            },
            "cause_and_effect": "Beat 244 saw Gruber telegraph a metallurgical verification move -> Because Helena, Camille, and Ingrid touch down in Geneva with Corners 1 and 2 -> Gruber immediately files an Emergency Metallurgical Alloy Challenge under High Seat Assayer Kaspar Brenner.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Deliver melodramatic vows or lose his tactical edge after intimacy.",
                    "original_chosen_reaction": "Honor each specific scar with unhurried adult tenderness, then pivot immediately at dawn to meet Helena and Camille.",
                    "new_light_reframe": "Balances genuine HBO intimacy with razor plot momentum.",
                    "voice_fingerprint_check": "Warm, low-key Southern steadiness.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Grounded warmth from an unmasked night snapping smoothly into Monday morning command.",
                    "whole_life_pressure": "28h 15m before Tuesday noon's indivisible gavel.",
                    "sensory_perceptions": {
                        "sight": "Morning frost on Lake Geneva panes; crimson Geneva docket slip on oak.",
                        "hearing": "Celeste's crisp Parisian alarm announcing Cointrin touchdown.",
                        "touch_and_kinesthetics": "Warmth of Gabriel's hand beside her healed right forearm.",
                        "smell": "Fresh Swiss roast and beeswax.",
                        "taste": "Rich black coffee.",
                    },
                    "triggered_memories": ["Waking beside Gabriel in Antwerp before Friday's Charleston alarm."],
                    "emotions": {
                        "surface_emotion": "centered_unarmored_calm",
                        "hidden_underlying_emotion": "electric_readiness_to_reunite_with_helena_and_camille",
                    },
                    "needs": ["Meet Helena, Camille, and Ingrid at 12:30 PM", "Check Kaspar Brenner's real history before touching anything"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, settled devotion anchored by permanent shared scars and zero border bars.",
                    "whole_life_pressure": "Preparing to guard Geneva's streets cleanly if Monday afternoon turns sharp.",
                    "sensory_perceptions": {
                        "sight": "Crimson ink on Gruber's morning filing.",
                        "hearing": "Celeste snapping out the 12:30 PM courtyard briefing time.",
                        "touch_and_kinesthetics": "Crisp linen cuffs over his Beat 59 silver rib scar.",
                        "smell": "Coffee and cold alpine draft from the opened door.",
                        "taste": "Black roast.",
                    },
                    "triggered_memories": ["Leaving Forsyth Square with Helena's open-cards warning ringing clear."],
                    "emotions": {
                        "surface_emotion": "deeply_anchored_geneva_devotion",
                        "hidden_underlying_emotion": "sharp_curiosity_about_kaspar_brenner",
                    },
                    "needs": ["Verify whether Brenner is mortal or immortal", "Welcome Helena, Camille, and Ingrid"],
                    "intentions": "Dress briskly and accompany Katarina and Celeste to the High Seat Courtyard.",
                    "internal_monologue": "Helena, Camille, and Frau Steiner are finally here on Swiss stone. Let us see what kind of assayer Alois Gruber dug out of his Zurich desk.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Brisk Parisian urgency driving her straight through morning etiquette.",
                    "whole_life_pressure": "Cross-checking Kaspar Brenner's 1752 Basel Mint pedigree in her own Geneva registry before 12:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Two coffee mugs and a crimson docket sheet.",
                        "hearing": "Old Town bells ringing eight across snowy eaves.",
                        "touch_and_kinesthetics": "Cold leather gloves tucked under her arm.",
                        "smell": "Hot coffee and winter wool.",
                        "taste": "Sharp impatience.",
                    },
                    "triggered_memories": ["Pulling old European mint ledgers during her four centuries on Lake Geneva."],
                    "emotions": {
                        "surface_emotion": "brisk_tactical_alarm",
                        "hidden_underlying_emotion": "keen_anticipation_to_test_brenner",
                    },
                    "needs": ["Pull Kaspar Brenner's archive dossier before 12:30 PM"],
                    "intentions": "Head straight to Geneva's registry archive and meet Katarina and Gabriel at 12:30 PM.",
                    "internal_monologue": "Kaspar Brenner. That name rings like an old Basel foundry bell from two centuries back. Let me check my registry before noon.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_245_script},
        "player_handoff": {
            "active_dilemma": "Helena, Camille, and Frau Ingrid Steiner just arrived carrying Savannah's and New Orleans's brass corners, while Gruber invoked High Seat Assayer Meister Kaspar Brenner.",
            "prompt": "Meet Helena, Camille, Ingrid, and Mathilde von Sternberg in Lake Geneva's High Seat Courtyard at 12:30 PM to inspect all three corners and dissect Brenner.",
        },
    }

    # =========================================================================
    # BEAT 246: Lake Geneva High Seat Courtyard - Three Cities on Alpine Stone
    # =========================================================================
    move_246 = (
        "Advancing four hours and forty-five minutes to Monday midday, January 18, 2027 at 12:30 PM "
        "CET (6:30 AM EST), twenty-three hours and thirty minutes before Tuesday's gavel, I walk "
        "openly under my sole true legal name beside Gabriel and censured Celeste into Lake "
        "Geneva's snow-rimmed High Seat Courtyard to welcome Sovereign Eighth Peer Helena wearing "
        "her Beat 1 sapphire brooch, uncompelled Dr. Camille Bouchard-Dupre, and uncompelled Frau "
        "Ingrid Steiner. Watching Grafin Mathilde von Sternberg lay out Gruber's Kaspar Brenner "
        "alloy challenge, I hold completely still as Helena challenges me straight on whether "
        "Brenner is an untouchable mortal or a culpable syndicate immortal."
    )

    beat_246_script = (
        "EXT. LAKE GENEVA HIGH SEAT COURTYARD - MIDDAY (MONDAY, JAN 18, 2027 - 12:30 PM CET / 6:30 AM EST)\n\n"
        "Crisp winter glare silvers baroque limestone arches overlooking the lake. Sovereign "
        "Eighth Peer Helena wears her Beat 1 sapphire brooch crisp against dark wool beside "
        "uncompelled Camille Bouchard-Dupre gripping Adeline's bronze case and uncompelled Frau "
        "Ingrid Steiner tucking her beechwood spine-rubbing boards dry beneath her arm. "
        + sc(
            "W",
            "person_or_agent",
            "npc_helena",
            25,
            {
                "location": "geneva_high_seat_courtyard",
                "emotional": "steady_sovereign_homefront_pride -> razor_alpine_accountability",
            },
            "Helena, Camille, and Frau Ingrid Steiner arrived in Geneva carrying Savannah and New Orleans brass corners",
        )
        + "\n\nHELENA\n"
        "Good to see both of you standing in broad Alpine sun without a border bar in sight, "
        "Katarina and Gabriel! Clarisse's 1790 Savannah brass seal, Adeline's bronze counter-seal, "
        "Marcel's German-silver dividers, and Frau Steiner's spine rubbing all cleared customs "
        "spotless. Now pause the reunion for thirty seconds and answer me dead straight in front "
        "of Camille and Ingrid: who is Meister Kaspar Brenner, and do NOT tell me you are about "
        "to touch an innocent Swiss metallurgist!\n\n"
        "CELESTE\n"
        "Relax your Georgia glare, Sovereign Eighth Peer; I just pulled Geneva's 1752 guild "
        "rolls myself! Kaspar Brenner is NOT a mortal Swiss scientist. He is a two-hundred-"
        "seventy-five-year-old immortal High Seat Mint Assayer who took a silent 1894 Zurich "
        "retainer straight off Alois Gruber's grandfather! Worse, his own 1752 Basel Mint Motto "
        "sits engraved on his brass balance: 'True Brass Answers Only to Fire and Weight.' Every "
        "Monday dusk at four-fifteen sharp he walks deserted Old Mint Wharf on Quai des Bergues "
        "strictly alone to check the winter Rhone outflow.\n\n"
        "STERNBERG\n"
        "Listen carefully before either side celebrates! Gruber's motion grants Brenner sole "
        "preliminary alloy sign-off tomorrow noon. If Brenner takes Gruber's silent cue and "
        "stamps Clarisse's Corner One 'post-1850 recast' before our three pieces even touch "
        "Chest ANT-1791-07's mortise, Hallwyl and Moser must rule your Tri-Port Stamp incomplete, "
        "and Article Six triggers immediately! "
        + sc(
            "M",
            "person_or_agent",
            "npc_camille_bouchard",
            25,
            {
                "location": "geneva_high_seat_courtyard",
                "emotional": "crisp_creole_metallurgical_conviction",
                "knowledge_gained": "kaspar_brenner_is_a_275_year_old_immortal_on_haus_bruckners_silent_1894_retainer",
            },
            "Camille prepared hydrostatic density and alloy bevel proof against Kaspar Brenner's challenge",
        )
        + "\n\nCAMILLE\n"
        "Post-1850 recast?! That is archival garbage! Eighteenth-century Dutch-Savannah foundry "
        "brass carries an exact pre-industrial copper-zinc-tin hydrostatic specific gravity down "
        "to a hundredth of a gram per cubic centimeter! Put all three corners onto a real "
        "hydrostatic water balance beside Marcel's dividers and Frau Steiner's spine rubbing, "
        "and zero bankers on earth can fake the weight!\n\n"
        "INGRID\n"
        "And my 1790 Whitaker spine rubbing matches Clarisse's bevel line for line! Look at your "
        "watch, Katarina Petrova: three hours and forty-five minutes until four-fifteen on Old "
        "Mint Wharf. Honor Savannah's open-cards oath in our parlor first so Helena and Camille "
        "hold every word in ink."
    )

    beat_246 = {
        "turn_metadata": {
            "beat_id": 246,
            "scene_title": "Three Cities on Alpine Stone",
            "location_id": "geneva_high_seat_courtyard",
            "in_world_timestamp": "2027-01-18T11:30:00Z",
            "in_world_day_label": "Monday, Jan 18, 2027 - 12:30 PM CET (6:30 AM EST)",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 45 minutes",
            "calendar_check": "Advances monotonically +4h45m from Beat 245 to Mon Jan 18, 2027 12:30 PM CET; 23h 30m remain to Tue Jan 19 noon CET.",
            "why_cut_here": "Unites all three ports physically on Geneva stone, clears the zero-mortal-compulsion check cleanly by exposing 275-year-old immortal Kaspar Brenner's 1894 Haus Bruckner retainer, and pairs Camille + Ingrid's physical craft with Beat 163's open-cards oath.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena demands assurance zero Swiss mortals will be touched; Sternberg warns Brenner's fake recast stamp triggers Article Six unless beaten by fire and weight.",
                    "what_if_they_fail": "Brenner disqualifies Corner 1 tomorrow noon, barring Katarina and Gabriel from Europe forever.",
                    "why_now": "23h 30m to Tuesday noon and Brenner walks deserted Old Mint Wharf at 4:15 PM today.",
                },
                "value_charge_flip": "reunion_relief: + -> high_stakes_forge_test",
                "active_opposition_and_clock": "Culpable 275-year-old immortal Assayer Meister Kaspar Brenner on Gruber's silent 1894 retainer; 23h 30m to Tue Jan 19 noon CET.",
                "someone_behaves_badly": "Helena cuts straight past warm airport hugs to grill Katarina publicly on zero mortal compulsion in front of Camille and Ingrid.",
            },
            "core_problem": "Gruber weaponized a 275-year-old immortal High Seat Assayer to block Savannah's Corner 1 on technical metallurgy before it can touch Chest #ANT-1791-07.",
            "pressure_and_dilemma": "Must combine genuine physical hydrostatic metallurgy (Camille + Ingrid + Helena) with a clean, self-dissolving guild failsafe strictly on culpable immortal Brenner, zero innocent Swiss mortals within four blocks.",
            "active_triggers_and_rules_audit": _s4_active_audits(
                "All three brass corners now stand together in Geneva; 23h 30m to Tue Jan 19 noon CET."
            ),
            "who_knows_what": {
                "npc_helena": {
                    "knows": ["Kaspar Brenner is a 275-year-old culpable immortal on Gruber's silent 1894 retainer", "Camille's hydrostatic specific-gravity test proves 1790 brass authenticity physically"],
                    "falsely_believes": ["Brenner may fold easily once confronted with 1752 Basel Mint pride"],
                    "hides": ["Quiet pride standing beside Camille and Ingrid in Europe's highest court"],
                    "must_not_know": ["That Gruber already delivered BOTH Exception One seals to Brenner's desk"],
                },
                "npc_ingrid_steiner": {
                    "knows": ["Her 1790 spine rubbing matches Clarisse's bevel", "Camille's metallurgy disproves any post-1850 recast claim"],
                    "falsely_believes": ["Katarina's 4:15 PM meeting on Old Mint Wharf is a sharp diplomatic warning between European guild veterans"],
                    "hides": ["Fierce satisfaction bringing Viennese bookbinding craft straight into Geneva"],
                    "must_not_know": ["Anything about supernatural vampire compulsion"],
                },
            },
            "cause_and_effect": "Beat 245 revealed Gruber's Kaspar Brenner alloy challenge -> Because Celeste's registry search exposes Brenner as a culpable 275-year-old immortal on Gruber's 1894 pension -> Helena, Camille, and Ingrid unite behind hydrostatic craft and Beat 163's open-cards oath ahead of 4:15 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Hug Katarina tearfully at the airport reunion and defer to her strategy.",
                    "original_chosen_reaction": "Pause the reunion in thirty seconds flat to hold Katarina publicly to zero mortal compulsion right in front of Camille and Ingrid.",
                    "new_light_reframe": "Shows Helena fully grown into Clarisse Bouchard's equal Sovereign Eighth Peer.",
                    "voice_fingerprint_check": "Direct, principled Savannah craftsman candor.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, genuine pride seeing Helena hold the moral boundary without flinching even in Switzerland.",
                    "whole_life_pressure": "Writing the Exception Two card cleanly before 4:15 PM on Old Mint Wharf.",
                    "sensory_perceptions": {
                        "sight": "Helena's Beat 1 sapphire brooch glinting bright against Geneva snow; Camille's leather case.",
                        "hearing": "Camille's crisp explanation of hydrostatic brass specific gravity.",
                        "touch_and_kinesthetics": "Cold alpine breeze brushing her Beat 59 scarred left hand.",
                        "smell": "Snow, limestone, lemon vervain from Helena's travel flask.",
                        "taste": "Crisp mountain air.",
                    },
                    "triggered_memories": ["Standing in Camille's Garden District studio swearing Beat 163's open-cards oath."],
                    "emotions": {
                        "surface_emotion": "steady_unflinching_respect",
                        "hidden_underlying_emotion": "deep_pride_in_the_coalition_standing_beside_her",
                    },
                    "needs": ["Hand Helena and Camille the written Exception Two card before 4:15 PM", "Secure zero Swiss mortals on Old Mint Wharf"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Protective accountability making sure four seasons of zero mortal compulsion never crack at the finish line.",
                    "whole_life_pressure": "Jet lag offset by hot Bull Street vervain and iron focus on Tuesday noon.",
                    "sensory_perceptions": {
                        "sight": "Geneva's soaring High Seat colonnade above frozen water.",
                        "hearing": "Celeste confirming Brenner's 275-year-old immortal pedigree.",
                        "touch_and_kinesthetics": "Clarisse's 1790 brass seal solid inside her leather satchel.",
                        "smell": "Vervain and winter stone.",
                        "taste": "Bitter herbal warmth.",
                    },
                    "triggered_memories": ["Standing on Bull Street tarmac warning Katarina to keep every European card open."],
                    "emotions": {
                        "surface_emotion": "razor_alpine_accountability",
                        "hidden_underlying_emotion": "warm_relief_seeing_katarina_and_gabriel_whole",
                    },
                    "needs": ["Hold physical custody of the Exception Two card alongside Camille"],
                    "intentions": "Walk back to the parlor with Camille and Ingrid to witness the written Exception Two card.",
                    "internal_monologue": "Two hundred and seventy-five years old and sitting on Gruber's silent Zurich payroll. Fine. Keep it open on ink first, then let Camille's brass balance bury him.",
                },
                {
                    "character_id": "npc_camille_bouchard",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Fierce Tulane conservator indignation at anyone calling Clarisse and Adeline's 1790 metalwork a recast.",
                    "whole_life_pressure": "Protecting Adeline's bronze bevel from alpine moisture until Tuesday noon.",
                    "sensory_perceptions": {
                        "sight": "Frau Ingrid Steiner's beechwood rubbing boards tucked neatly beneath her shawl.",
                        "hearing": "Sternberg explaining Brenner's alloy sign-off gate.",
                        "touch_and_kinesthetics": "Silver vervain vinaigrette cool against her collarbone.",
                        "smell": "Alpine frost and old leather.",
                        "taste": "Sharp resolve.",
                    },
                    "triggered_memories": ["Matching Helena's Beat 1 sapphire brooch clasp to Adeline's bronze under her drafting lamp."],
                    "emotions": {
                        "surface_emotion": "crisp_creole_metallurgical_conviction",
                        "hidden_underlying_emotion": "keen_determination_to_make_new_orleans_heard_in_geneva",
                    },
                    "needs": ["Verify hydrostatic alloy density right under Lindholm's lens Tuesday"],
                    "intentions": "Take physical custody of the Exception Two card beside Helena.",
                    "internal_monologue": "Try telling an architectural ironwork conservator that eighteenth-century Savannah-Delfshaven brass is post-1850 recast. Put it in water and read the weight.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_246_script},
        "player_handoff": {
            "active_dilemma": "Meister Kaspar Brenner walks deserted Old Mint Wharf at 4:15 PM today, 20 hours before he inspects Clarisse's Corner 1 brass before Zurich and Bern.",
            "prompt": "Honor Beat 163's open-cards oath in full daylight with Helena and Camille first, then confront culpable 275-year-old immortal Kaspar Brenner on deserted Old Mint Wharf while Gabriel guarantees zero Swiss mortals within four blocks.",
        },
    }

    # =========================================================================
    # BEAT 247: Deserted Old Mint Wharf - Fire, Weight, and Open Cards
    # =========================================================================
    move_247 = (
        "After honoring Beat 163's open-cards oath in full parlor light by writing my exact "
        "Exception Two release phrase in crisp black ink, 'Savannah, Delfshaven, Berth Seven, "
        "Equal Weight,' and handing the card straight into Helena's and Camille's custody, I "
        "advance three hours and forty-five minutes to Monday dusk at 4:15 PM CET along the "
        "fog-wrapped, completely deserted stone quay of Old Mint Wharf on Quai des Bergues while "
        "Gabriel secures the icy footbridge guaranteeing zero Swiss mortals within four blocks. "
        "Stepping openly under my sole true legal name beside culpable 275-year-old immortal "
        "Assayer Meister Kaspar Brenner, I invoke his 1752 Basel Mint Motto, 'True Brass Answers "
        "Only to Fire and Weight,' hold three surgical seconds of eye contact, and plant "
        "trg_s4_brenner_triport_alloy_echo: if Gruber or Van Dijk urges him to disqualify Corner "
        "One or Corner Two tomorrow noon without hydrostatic weighing, his guild honor compels "
        "him to weigh all three corners live under Henrik Lindholm's lens and disclose Gruber's "
        "1894 Zurich retainer, suspending under Exception One if Gruber presents the 1752 "
        "Imperial Mint Master's Seal paired with Willem van Dijk's 1791 Rotterdam Alloy Variance "
        "Writ, and dissolving permanently to expired under Exception Two when Helena and Camille "
        "lay Marcel's dividers and Ingrid's spine rubbing beside the brass and speak 'Savannah, "
        "Delfshaven, Berth Seven, Equal Weight' aloud."
    )

    beat_247_script = (
        "EXT. GENEVA OLD MINT WHARF - QUAI DES BERGUES - DUSK (MONDAY, JAN 18, 2027 - 4:15 PM CET / 10:15 AM EST)\n\n"
        "Freezing Rhone mist hangs thick over deserted seventeenth-century stone beneath a single "
        "amber quay lantern. Meister Kaspar Brenner, fifty-eight in outward years with silver-wire "
        "spectacles, heavy wool cloak, and a brass pocket balance, freezes mid-step as Katarina's "
        "calm, unhurried gaze holds his across three unbroken seconds. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s4_brenner_triport_alloy_echo",
            75,
            {
                "name": "Meister Kaspar Brenner 1752 Basel Mint Hydrostatic Alloy Echo",
                "activation_status": "active",
                "condition": "If Gruber or Van Dijk urges Brenner to disqualify Corner 1 or Corner 2 as recast on Tue Jan 19 noon without hydrostatic weighing, Brenner's 1752 Basel Mint pride compels him to weigh all three corners live on his hydrostatic brass balance under Henrik Lindholm's lens and disclose Gruber's silent 1894 Zurich retainer.",
                "exceptions": [
                    "Exception 1: Suspends immediately if Gruber presents the 1752 Imperial Mint Master's Seal paired with Van Dijk's 1791 Rotterdam Alloy Variance Writ.",
                    "Exception 2: Dissolves permanently to expired the instant Helena and Camille lay Marcel's Beat 96 German-silver dividers and Frau Ingrid Steiner's 1790 spine rubbing beside all three brass corners and speak 'Savannah, Delfshaven, Berth Seven, Equal Weight' aloud.",
                ],
                "hard_invariants": [
                    "Zero innocent Swiss mortals within four blocks; strictly targeting culpable 275-year-old immortal syndicate assayer",
                    "Beat 163 open-cards oath honored in advance with written Exception Two card held by Helena and Camille",
                ],
                "intensity_driver": "1752_basel_mint_fire_and_weight_craft_pride",
            },
            "Katarina planted self-dissolving guild echo trg_s4_brenner_triport_alloy_echo strictly on culpable 275-year-old immortal Kaspar Brenner with zero mortals near the wharf",
            trigger_id="trg_s4_brenner_triport_alloy_echo",
            targets=["npc_kaspar_brenner"],
        )
        + "\n\nBRENNER\n"
        "You actually read the 1752 Basel Mint engraving stamped on my brass beam, Frau Petrova? "
        "'True Brass Answers Only to Fire and Weight.' Two hundred and seventy-five years "
        "measuring European gold and bronze to the grain, and two hours ago Alois Gruber sat "
        "across my hearth hinting I could sign a quick visual 'recast' certificate without even "
        "filling my hydrostatic cylinder!\n"
        "Do not confuse Basel metallurgy with Savannah charity, Frau Petrova! I answer to the "
        "High Seat Bench, not Georgia. Yet if Vienna or Rotterdam asks Kaspar Brenner to "
        "disqualify eighteenth-century brass by eyeball alone to earn an 1894 Zurich pension, "
        "no Austrian banker corrupts my scales! Tomorrow at twelve sharp I fill the hydrostatic "
        "glass right beneath Henrik Lindholm's lens and put Haus Bruckner's 1894 retainer on "
        "open record myself!\n\n"
        "Brenner clicks his pocket balance shut with crisp, bitter Alpine rigor, peering over "
        "his wire rims straight at Katarina's Beat 59 scarred left palm. "
        + sc(
            "M",
            "person_or_agent",
            "npc_kaspar_brenner",
            50,
            {
                "location": "geneva_old_mint_wharf",
                "emotional": "haughty_alpine_precision -> bristling_1752_mint_honor_with_grim_warning",
                "knowledge_gained": "gruber_already_delivered_1752_imperial_mint_seal_and_1791_rotterdam_variance_writ",
            },
            "Brenner accepted his 1752 Basel Mint pride while warning Katarina that Gruber already loaded both Exception One seals",
        )
        + "\n\nBRENNER\n"
        "Mind you, I am a sworn Imperial-Swiss assayer, not a martyr. Should Director Gruber lay "
        "the authentic 1752 Imperial Mint Master's Seal beside Willem van Dijk's wet-ink 1791 "
        "Rotterdam Alloy Variance Writ straight across my marble stand, statutory Mint Guild "
        "hierarchy locks my brass beam on the spot and seals my register shut! And wipe that "
        "calm look off your brow, Frau Petrova: Konrad Weiss walked into my assay room one hour "
        "ago carrying BOTH of those exact seals dry in black velvet. Now get off my freezing "
        "cobbles before the lake mist turns to sleet.\n\n"
        "Brenner strides briskly into swirling Rhone mist toward Old Town. Eight seconds later "
        "Gabriel steps cleanly off the deserted stone footbridge beside Katarina, wool collar "
        "lifted against the cutting wind.\n\n"
        "GABRIEL\n"
        "Zero Swiss mortals within four blocks, three surgical seconds on a two-hundred-seventy-"
        "five-year-old syndicate assayer, and he just told us Gruber already loaded both "
        "Exception One seals in velvet. Come on back to the High Seat colonnade; Helena, "
        "Camille, and Ingrid have Exception Two dry in ink, and Charleston checks in at eight-forty."
    )

    beat_247 = {
        "turn_metadata": {
            "beat_id": 247,
            "scene_title": "Fire, Weight, and Open Cards",
            "location_id": "geneva_old_mint_wharf",
            "in_world_timestamp": "2027-01-18T15:15:00Z",
            "in_world_day_label": "Monday, Jan 18, 2027 - 4:15 PM CET (10:15 AM EST)",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 45 minutes",
            "calendar_check": "Advances monotonically +3h45m from Beat 246 to Mon Jan 18, 2027 4:15 PM CET; 19h 45m remain to Tue Jan 19 noon CET.",
            "why_cut_here": "Plants Season 4 Finale's single clean, self-dissolving guild failsafe strictly on culpable 275-year-old immortal Kaspar Brenner after honoring Beat 163's open-cards oath, with zero mortals near the wharf, and reveals Gruber already loaded Exception One.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina secures Brenner's hydrostatic fairness against Gruber's bribed recast ruling; Brenner reveals Gruber already staged both Exception One seals.",
                    "what_if_they_fail": "Exception One freezes Brenner tomorrow noon unless Helena, Camille, and Ingrid beat him on pure physical craft + Exception Two.",
                    "why_now": "Brenner's solitary 4:15 PM wharf walk is the sole window before Tuesday noon.",
                },
                "value_charge_flip": "tactical_prep: + -> countered_by_gruber",
                "active_opposition_and_clock": "Gruber already staged the 1752 Imperial Mint Master's Seal + 1791 Rotterdam Alloy Variance Writ; 19h 45m to Tue Jan 19 noon CET.",
                "someone_behaves_badly": "Brenner coldly mocks Katarina's composure as he reveals Gruber anticipated her move an hour earlier.",
            },
            "core_problem": "Even after securing Brenner's 1752 Basel Mint pride, Gruber has already pre-positioned Exception One to freeze him mid-assay tomorrow.",
            "pressure_and_dilemma": "Tomorrow's victory cannot rest on compulsion alone; Helena, Camille, and Ingrid must fire Exception Two AND mate all three physical brass corners live under Henrik Lindholm's lens.",
            "active_triggers_and_rules_audit": _s4_active_audits(
                "19h 45m to Tue Jan 19 noon CET; trg_s4_brenner_triport_alloy_echo planted cleanly on culpable 275-year-old immortal Kaspar Brenner with zero mortals touched.",
                extra=[
                    {
                        "trigger_id": "trg_s4_brenner_triport_alloy_echo",
                        "status": "active_latent",
                        "targets": ["npc_kaspar_brenner"],
                        "interaction_or_collision": "Planted strictly on culpable 275-year-old immortal Assayer Kaspar Brenner after Beat 163 open-cards oath; primed to collide with Gruber's Exception One seals and dissolve cleanly via Exception Two at Tuesday noon.",
                    }
                ],
            ),
            "who_knows_what": {
                "npc_kaspar_brenner": {
                    "knows": ["Katarina invoked his 1752 Basel Mint motto", "Konrad Weiss delivered both Exception One seals in black velvet an hour ago"],
                    "falsely_believes": ["Exception One will cleanly silence his hydrostatic balance if Gruber invokes it"],
                    "hides": ["Genuine professional disgust at Gruber asking him to falsify brass weight"],
                    "must_not_know": ["That Helena and Camille hold his exact Exception Two release phrase in ink"],
                },
                "npc_gabriel": {
                    "knows": ["Zero Swiss mortals came within four blocks of Old Mint Wharf", "Gruber already loaded the 1752 Imperial Mint Master's Seal and 1791 Variance Writ"],
                    "falsely_believes": ["Tuesday's chamber fight is strictly over the Tri-Port Brass Stamp"],
                    "hides": ["Steady confidence in Helena, Camille, and Frau Ingrid Steiner's daylight craft"],
                    "must_not_know": ["That Ludvik Kral's 1712 Hradcany Appeal courier is already crossing into Switzerland"],
                },
            },
            "cause_and_effect": "Beat 246 exposed Kaspar Brenner's silent 1894 Haus Bruckner retainer -> Because Katarina honors Beat 163's open-cards oath and confronts Brenner on deserted Old Mint Wharf -> trg_s4_brenner_triport_alloy_echo arms for Tuesday noon while exposing Gruber's pre-loaded Exception One velvet pouch.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_kaspar_brenner",
                    "obvious_cliche_reaction": "Cower guiltily or turn into a robotic puppet.",
                    "original_chosen_reaction": "Maintain prickly 275-year-old Swiss-Basel guild dignity while dryly informing Katarina that Gruber already parked both Exception One seals in his office.",
                    "new_light_reframe": "Preserves intelligent opposition right up to the finale gavel.",
                    "voice_fingerprint_check": "Exact, flinty Swiss-German mint-master cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Crisp intellectual appreciation that Alois Gruber anticipated the exact guild angle an hour ahead.",
                    "whole_life_pressure": "19h 45m until Tuesday noon; rehearsing Exception Two timing with Helena and Camille.",
                    "sensory_perceptions": {
                        "sight": "Amber lantern glow swimming in freezing Rhone mist; Brenner vanishing toward Old Town.",
                        "hearing": "Gabriel's boots crossing empty icy granite off the footbridge.",
                        "touch_and_kinesthetics": "Beat 59 scarred left hand tucked warm inside wool pocket.",
                        "smell": "Cold river iron and wet winter stone.",
                        "taste": "Sharp alpine fog.",
                    },
                    "triggered_memories": ["Walking off Antwerp's Berth Seven Quay beside Gabriel five nights ago."],
                    "emotions": {
                        "surface_emotion": "ice_clear_strategic_focus",
                        "hidden_underlying_emotion": "quiet_certainty_that_real_craft_beats_exception_one",
                    },
                    "needs": ["Brief Helena, Camille, Ingrid, and Charleston on the 8:40 PM wire"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Calm protective satisfaction confirming zero Swiss mortals crossed his bridge.",
                    "whole_life_pressure": "Keeping the final 19 hours disciplined so zero procedural slips occur.",
                    "sensory_perceptions": {
                        "sight": "Empty footbridge stones glittering with frost.",
                        "hearing": "Rhone current surging black beneath the quay.",
                        "touch_and_kinesthetics": "Cold mist damp across his wool collar.",
                        "smell": "Icy river water and winter pine.",
                        "taste": "Crisp night air.",
                    },
                    "triggered_memories": ["Guarding the canal footbridge in Delfshaven and Berth Seven in Antwerp."],
                    "emotions": {
                        "surface_emotion": "steady_grounded_command",
                        "hidden_underlying_emotion": "admiration_for_how_cleanly_katarina_honors_open_cards",
                    },
                    "needs": ["Reach the High Seat colonnade for the 8:40 PM four-city wire"],
                    "intentions": "Walk back beside Katarina and brief Helena and Camille on Exception One.",
                    "internal_monologue": "Gruber saw us coming an hour ahead, and still cannot stop three real pieces of 1791 brass from weighing the same in water.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_247_script},
        "player_handoff": {
            "active_dilemma": "With 19h 45m left and Gruber's Exception One seals already sitting in Brenner's office, four cities check in live at 8:40 PM before Tuesday's indivisible gavel.",
            "prompt": "Open the final Monday evening four-city wire at the High Seat Colonnade with Savannah and Charleston's unbought Harriet Hollis.",
        },
    }

    # =========================================================================
    # BEAT 248: Lake Geneva High Seat Colonnade - The Eve of the Indivisible Gavel
    # =========================================================================
    move_248 = (
        "Advancing four hours and twenty-five minutes to Monday night, January 18, 2027 at 8:40 PM "
        "CET (2:40 PM EST / 1:40 PM CST) inside the snow-lit Lake Geneva High Seat Colonnade "
        "fifteen hours and twenty minutes before Tuesday noon's gavel, I join Helena, Camille, "
        "Frau Ingrid Steiner, Gabriel, and censured Celeste around our live four-city monitor "
        "uniting Savannah and Charleston Harbor Exchange. Confirming every Exception Two cue and "
        "honoring unbought Harriet Hollis's proud independence across the ocean without fishing "
        "for soft warmth, I hold completely still when Director Alois Gruber and Syndic Willem "
        "van Dijk pause twelve paces across the snowy limestone arch."
    )

    beat_248_script = (
        "EXT. LAKE GENEVA HIGH SEAT COLONNADE - NIGHT (MONDAY, JAN 18, 2027 - 8:40 PM CET / 2:40 PM EST)\n\n"
        "Lanterns cast gold pools across snow-dusted limestone pillars while twin diplomatic "
        "screens unite Savannah's Whitaker Archive (Beatrice, Marcel, Margot, Arthur, Owen, "
        "Raymond, Lukas) and sunlit Charleston Harbor Exchange where wholly uncompelled "
        "Commissioner Eleanor Rutledge stands beside unbought Harriet Hollis gripping her "
        "father's smoke-stained 1986 Tally Book. "
        + sc(
            "M",
            "person_or_agent",
            "npc_harriet_hollis",
            25,
            {
                "location": "charleston_harbor_exchange",
                "emotional": "proud_unbought_dignity -> iron_steadfast_waterfront_resolve",
            },
            "Unbought Harriet Hollis confirmed her 5:30 AM Charleston attendance strictly for King Street dockworkers without softening toward Katarina",
        )
        + "\n\nHARRIET (V.O.)\n"
        "I am setting my alarm for five-thirty South Carolina time tomorrow morning so Rotterdam's "
        "syndics see my father's ledger live when your Alpine bell rings twelve, Commissioner "
        "Rutledge right beside me. And keep your chin level, Miss Katarina Petrova: I am not "
        "waking before dawn to hand you absolution for 1986. I am showing up so Bram Vermeer's "
        "stolen four hundred ten thousand funds safe timbers for every young deckhand on King "
        "Street Wharf!\n\n"
        "RUTLEDGE (V.O.)\n"
        "Certified treble marine-fraud restitution order stands pre-signed on South Carolina's "
        "bench awaiting Henrik Lindholm's gavel tomorrow morning, Helena. Give Zurich and Bern "
        "clean metal.\n\n"
        "MARCEL (V.O.)\n"
        "Tell Camille not to lose my German-silver dividers in Swiss snow, Helena! Savannah's "
        "porch stays warm behind Beatrice, Margot, Arthur, Owen, Raymond, and Lukas!\n\n"
        "The screen dims to standby. Twelve paces across the snow-swept archway, Director Alois "
        "Gruber halts calmly beside Willem van Dijk, silver beard catching lantern amber with "
        "zero anger and formidable Viennese composure. "
        + sc(
            "M",
            "person_or_agent",
            "npc_alois_gruber",
            25,
            {
                "location": "geneva_high_seat_colonnade",
                "emotional": "serene_patrician_courtesy -> formidable_eve_of_battle_clarity",
            },
            "Gruber met Katarina calmly on the eve of Tuesday noon while hinting at Europe's 1712 Founding-Charter question",
        )
        + "\n\nGRUBER\n"
        "Good evening, Katarina Petrova, Sovereign Eighth Peer Bouchard, Doctor Bouchard-Dupre, "
        "and Frau Steiner. All three brass corners under one Alpine roof, zero innocent citizens "
        "touched across four cities, and a fierce South Carolina surveyor waiting before sunrise. "
        "Win or lose tomorrow noon, Haus Bruckner concedes you elevated the game.\n\n"
        "VAN DIJK\n"
        "Save the Austrian poetry, Alois; twelve noon tomorrow tests metal, not manners. Bring "
        "your Savannah dividers dry, Fraulein Bouchard; Meister Brenner's scales do not forgive "
        "a single millimeter.\n\n"
        "GRUBER\n"
        "True enough, Willem. Only remember one larger truth tonight, Katarina Petrova: even if "
        "Savannah extinguishes Article Six tomorrow, Prague's 1712 Founding Charter still binds "
        "every peer seat created after it. Sleep well; twelve noon sharp on the High Seat floor.\n\n"
        "HELENA\n"
        "Let tomorrow carry tomorrow's ink, Director Gruber. Our three corners are dry, Exception "
        "Two sits right here beside Camille's calipers, and Savannah is not blinking at twelve."
    )

    beat_248 = {
        "turn_metadata": {
            "beat_id": 248,
            "scene_title": "The Eve of the Indivisible Gavel",
            "location_id": "geneva_high_seat_colonnade",
            "in_world_timestamp": "2027-01-18T19:40:00Z",
            "in_world_day_label": "Monday, Jan 18, 2027 - 8:40 PM CET (2:40 PM EST)",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 25 minutes",
            "calendar_check": "Advances monotonically +4h25m from Beat 247 to Mon Jan 18, 2027 8:40 PM CET; 15h 20m remain to Tue Jan 19 noon CET.",
            "why_cut_here": "Locks Charleston's unbought Harriet Hollis and Savannah's homefront onto tomorrow's live feed and closes Act II with Gruber's dignified respect and subtle 1712 Founding-Charter omen.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Four cities synchronize for Tuesday's single indivisible gavel while Gruber tests Katarina's nerve one final night before noon.",
                    "what_if_they_fail": "Article Six bans Katarina and Gabriel from Europe forever, Vienna-Rotterdam grabs the Joint Appellate Seat, and Charleston's Marine Safety Fund dies.",
                    "why_now": "15 hours and 20 minutes until Tuesday noon's High Seat gavel.",
                },
                "value_charge_flip": "pre_climax_tension: coiled -> razor_poised",
                "active_opposition_and_clock": "Gruber + Van Dijk + Kaspar Brenner's Exception One seals; 15h 20m to Tue Jan 19 noon CET.",
                "someone_behaves_badly": "Harriet Hollis pointedly refuses Katarina easy absolution on live four-city camera while standing rock-solid for Charleston dockworkers.",
            },
            "core_problem": "Everything across four cities and four seasons hangs on one noon gavel tomorrow, while an older 1712 Founding-Charter shadow waits beyond Tuesday.",
            "pressure_and_dilemma": "Deliver flawless hydrostatic proof, dissolve Brenner cleanly via Exception Two, and mate all three physical brass corners live in front of Zurich and Bern.",
            "active_triggers_and_rules_audit": _s4_active_audits(
                "15h 20m to Tue Jan 19 noon CET; all four cities confirmed live for tomorrow's indivisible gavel.",
                extra=[
                    {
                        "trigger_id": "trg_s4_brenner_triport_alloy_echo",
                        "status": "active_latent",
                        "targets": ["npc_kaspar_brenner"],
                        "interaction_or_collision": "Primed for tomorrow noon's assay collision with Exception Two card held dry by Helena and Camille.",
                    }
                ],
            ),
            "who_knows_what": {
                "npc_harriet_hollis": {
                    "knows": ["Commissioner Rutledge pre-signed the treble marine-fraud restitution order pending Geneva's Tuesday gavel", "She is attending live at 5:30 AM Charleston time"],
                    "falsely_believes": ["This is purely an international admiralty fraud battle"],
                    "hides": ["Quiet respect for Helena and Camille's grit paired with unyielding refusal to let Katarina off easy for 1986"],
                    "must_not_know": ["Anything about vampires or supernatural compulsion"],
                },
                "npc_alois_gruber": {
                    "knows": ["Both Exception One seals sit dry in Kaspar Brenner's office", "Impeached Ludvik Kral has already triggered Prague's 1712 Founding-Charter Appeal from deep Alpine custody"],
                    "falsely_believes": ["Savannah has not yet realized Prague 1712's Founding Charter contains a post-1712 succession challenge"],
                    "hides": ["Dignified strategic preparation to survive intact even if Rotterdam's claim collapses tomorrow"],
                    "must_not_know": ["That Helena and Camille hold Brenner's exact Exception Two release phrase"],
                },
            },
            "cause_and_effect": "Beat 247 armed Brenner's failsafe and exposed Gruber's velvet Exception One pouch -> Because all four cities lock onto tomorrow's noon feed and Gruber meets Katarina calmly under snow-lit arches -> Every piece stands set for Tuesday's Lake Geneva High Seat Grand Finale.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_harriet_hollis",
                    "obvious_cliche_reaction": "Soften tearfully and tell Katarina she forgives 1986 before the finale.",
                    "original_chosen_reaction": "Tell Katarina flatly on camera she is setting a 5:30 AM alarm strictly for King Street dockworkers, not for Katarina's absolution.",
                    "new_light_reframe": "Honors Harriet Hollis's proud, unbought dignity without fake sentimentality.",
                    "voice_fingerprint_check": "Salt-rough, unsentimental Charleston waterfront directness.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep respect for Harriet Hollis's refusal to grant cheap warmth, paired with cold attention to Gruber's 1712 Prague hint.",
                    "whole_life_pressure": "15h 20m to the Season 4 Finale gavel.",
                    "sensory_perceptions": {
                        "sight": "Snow swirling past arched lanterns between her group and Gruber's dark cashmere.",
                        "hearing": "Harriet's crisp Lowcountry voice; Van Dijk's arctic challenge.",
                        "touch_and_kinesthetics": "Beat 59 scarred left palm resting steady on the cold limestone rail.",
                        "smell": "Alpine snow and distant woodsmoke.",
                        "taste": "Cold clear winter air.",
                    },
                    "triggered_memories": ["Standing beneath Antwerp's Groenplaats floodlights hearing Gruber warn about Article Six."],
                    "emotions": {
                        "surface_emotion": "razor_unflinching_poise",
                        "hidden_underlying_emotion": "quiet_gratitude_standing_unmasked_beside_equals",
                    },
                    "needs": ["Execute Tuesday noon flawlessly", "Protect every invariant through the gavel"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Steady sovereign calm with the written Exception Two card dry beside Beat 1's sapphire brooch.",
                    "whole_life_pressure": "Keeping Clarisse's brass seal, Marcel's dividers, and Frau Ingrid's rubbing ready for 11:48 AM tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Alois Gruber inclining his silver head in snowlight.",
                        "hearing": "Marcel joking about his German-silver dividers across four thousand miles.",
                        "touch_and_kinesthetics": "Warm vervain flask inside her wool pocket.",
                        "smell": "Snow and pine.",
                        "taste": "Herbal calm.",
                    },
                    "triggered_memories": ["Walking into Palais Bruckner's Great Winter Conclave Chamber beside Katarina."],
                    "emotions": {
                        "surface_emotion": "calm_sovereign_conviction",
                        "hidden_underlying_emotion": "fierce_determination_to_win_for_harriet_hollis_and_both_rivers",
                    },
                    "needs": ["Enter Geneva's High Seat Chamber clear-eyed at 11:48 AM tomorrow"],
                    "intentions": "Check all three corners one final time with Camille and Ingrid tonight.",
                    "internal_monologue": "Harriet Hollis setting her alarm for five-thirty in Charleston so Rotterdam sees her father's book. Tomorrow at noon we make sure that book gets paid in full.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp parliamentary anticipation returning to Lake Geneva's main floor tomorrow with her Beat 120 censure intact.",
                    "whole_life_pressure": "Watching Verena von Hallwyl and Jakob Moser's seats closely tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Van Dijk's tense jaw contrasting with Gruber's velvet calm.",
                        "hearing": "Gruber dropping Prague 1712's Founding Charter into the snow.",
                        "touch_and_kinesthetics": "Cold wind over her un-signeted Beat 120 sleeve.",
                        "smell": "Winter frost.",
                        "taste": "Sharp Parisian focus.",
                    },
                    "triggered_memories": ["Standing on Tybee stone watching Ludvik Kral go into Geneva iron."],
                    "emotions": {
                        "surface_emotion": "cool_alpine_readiness",
                        "hidden_underlying_emotion": "chilled_recognition_of_grubers_prague_1712_hint",
                    },
                    "needs": ["Win Tuesday's 6-to-2 vote first, then ask Lindholm what Prague stirred up"],
                    "intentions": "Confirm Geneva's chamber seating and live four-city video links before sunrise.",
                    "internal_monologue": "Alois already knows Willem is going to bleed tomorrow. When Alois pivots to Prague 1712 the night before a vote, he is already planning next month's war.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_248_script},
        "player_handoff": {
            "active_dilemma": "Fifteen hours remain until Tuesday noon's indivisible Season 4 Finale gavel inside Lake Geneva's High Seat Chamber.",
            "prompt": "Step onto Lake Geneva's High Seat floor at 11:48 AM Tuesday beside Gabriel, Helena, Camille, Ingrid, and Celeste as Henrik Lindholm breaks the neutral triple seals on Chest #ANT-1791-07.",
        },
    }

    return [
        (move_245, beat_245),
        (move_246, beat_246),
        (move_247, beat_247),
        (move_248, beat_248),
    ]


def _build_beats_249_to_252() -> list[tuple[str, dict[str, Any]]]:
    """Beats 249-252: Tue Jan 19 Lake Geneva High Seat Grand Finale! Twelve minutes to noon;
    High Noon alloy collision + Exception Two clean dissolution of Kaspar Brenner + live mating
    of all three brass corners inside Chest #ANT-1791-07; 12:18 PM indivisible 6-to-2 verdict
    retiring ALL 6 Season 4 triggers cleanly to expired; and Courtyard aftermath planting Season 5
    Hook #1 (trg_s5_prague_1712_founding_charter_appeal)."""

    # =========================================================================
    # BEAT 249: Lake Geneva High Seat Chamber - Twelve Minutes to High Noon
    # =========================================================================
    move_249 = (
        "Advancing fifteen hours and eight minutes to Tuesday morning, January 19, 2027 at "
        "11:48 AM CET (5:48 AM EST / 4:48 AM CST) inside Lake Geneva's vaulted stone High Seat "
        "Chamber twelve minutes before the indivisible Season 4 Finale gavel, I take my place "
        "openly under my sole true legal name beside Gabriel, Sovereign Eighth Peer Helena wearing "
        "her Beat 1 sapphire brooch, uncompelled Dr. Camille Bouchard-Dupre, uncompelled Frau "
        "Ingrid Steiner, and censured Celeste. Watching Senior Assessor Henrik Lindholm break "
        "the neutral triple seals on Chest #ANT-1791-07 to expose its recessed triangular brass "
        "mortise before live cameras from Savannah, Charleston, Rotterdam, and Antwerp, I hold "
        "razor-still as Gruber and Van Dijk call Meister Kaspar Brenner to disqualify Corner One."
    )

    beat_249_script = (
        "INT. LAKE GENEVA HIGH SEAT CHAMBER - MORNING (TUESDAY, JAN 19, 2027 - 11:48 AM CET / 5:48 AM EST / 4:48 AM CST)\n\n"
        "Winter sun floods curved stone benches where Sternberg, Hallwyl, Moser, uncompelled "
        "Pieter De Vries, and Celeste sit beside live screens from Savannah, Charleston "
        "(Eleanor Rutledge and Harriet Hollis), Rotterdam, and Antwerp. Henrik Lindholm breaks "
        "all three seals on Chest ANT-1791-07, raising the lid to expose the recessed triangular "
        "brass mortise. "
        + sc(
            "W",
            "object",
            "obj_1791_deschelde_chest_contents",
            50,
            {
                "spatial_location": "geneva_high_seat_chamber_plinth",
                "physical_condition": "triple_seals_broken_live_triangular_brass_mortise_exposed",
            },
            "Henrik Lindholm unsealed Chest #ANT-1791-07 live before four cities exposing the recessed triangular brass mortise",
        )
        + "\n\nLINDHOLM\n"
        "Eleven forty-eight Central European! Neutral Triple-Seal Court Custody stands broken "
        "cleanly in open view of Savannah, New Orleans, Charleston, Rotterdam, and Antwerp. "
        "Twelve minutes remain until high noon decides all six active North Sea and Charleston "
        "compacts on one indivisible gavel. Sovereign Eighth Peer Bouchard, present your three "
        "brass corners.\n\n"
        "Alois Gruber rises beside Willem van Dijk and silent Sebastian Rochefort, gesturing "
        "toward Meister Kaspar Brenner behind his 1752 brass balance.\n\n"
        "GRUBER\n"
        "Preliminary technical motion under High Seat Evidence Code, Assessor Lindholm! Prior "
        "to seating any metal inside Chest ANT-1791-07's mortise, Meister Kaspar Brenner must "
        "rule on Haus Bruckner's Metallurgical Alloy Challenge! Examine Clarisse's Savannah "
        "Corner One and Adeline's New Orleans Corner Two by visual patina right now, Meister "
        "Brenner; our clerks report nineteenth-century recast seams disqualifying both pieces!\n\n"
        "VAN DIJK\n"
        "Seconded by Rotterdam! Disqualify any recast corner before twelve bells strike, and "
        "Article Six triggers automatically against Katarina Petrova and Gabriel while North "
        "Sea appellate authority vests cleanly in Vienna and Rotterdam!\n\n"
        "HALLWYL\n"
        "Hold still, Willem! Zurich did not wake early to watch eyeball guesswork. Meister "
        "Brenner, are you seriously ruling two centuries of metal counterfeit without touching "
        "your scales?\n\n"
        "DE VRIES\n"
        "And enter Antwerp's guild protest beside Zurich's question, Assessor Lindholm! Mevrouw "
        "Peeters loaned Corner Three under municipal seal so real metal could be tested, not "
        "dismissed by Viennese clerks!\n\n"
        "HELENA\n"
        "Look at our three brass pieces sitting clean on that green marble: Clarisse's 1790 "
        "Savannah seal, Adeline's bronze bevel, and Mevrouw Peeters's Antwerp Berth Seven die! "
        "Tell us what your scales say, Meister Brenner, not Alois Gruber's clerks!\n\n"
        "LINDHOLM\n"
        "Ten minutes to high noon, Katarina Petrova. Meister Brenner holds the assay bench."
    )

    beat_249 = {
        "turn_metadata": {
            "beat_id": 249,
            "scene_title": "Twelve Minutes to High Noon",
            "location_id": "geneva_high_seat_chamber",
            "in_world_timestamp": "2027-01-19T10:48:00Z",
            "in_world_day_label": "Tuesday, Jan 19, 2027 - 11:48 AM CET (5:48 AM EST / 4:48 AM CST)",
        },
        "author_simulation": {
            "time_step_duration": "15 hours 8 minutes",
            "calendar_check": "Advances monotonically +15h08m from Beat 248 to Tue Jan 19, 2027 11:48 AM CET; 12 minutes remain to high noon gavel.",
            "why_cut_here": "Opens Lake Geneva's High Seat Chamber across all four live cities, unveils Chest #ANT-1791-07's empty recessed triangular brass mortise, and launches Gruber's Kaspar Brenner assay ambush right before high noon.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gruber and Van Dijk urge Kaspar Brenner to disqualify Savannah's Corner 1 by eye; Hallwyl and Helena press for real physical testing before high noon.",
                    "what_if_they_fail": "Article Six bans Katarina and Gabriel from Europe permanently and hands Vienna-Rotterdam the Joint Appellate Seat.",
                    "why_now": "Twelve minutes remain on every Season 4 convergence clock.",
                },
                "value_charge_flip": "chamber_control: contested -> peak_precipice",
                "active_opposition_and_clock": "Gruber + Van Dijk + Brenner's loaded Exception One pouch; 12 minutes to Tue Jan 19 12:00 PM CET.",
                "someone_behaves_badly": "Van Dijk eagerly tries pushing an eyeball disqualification past Hallwyl's sharp Zurich skepticism.",
            },
            "core_problem": "All three physical brass corners sit inches from Chest #ANT-1791-07's mortise, blocked solely by Gruber's alloy challenge.",
            "pressure_and_dilemma": "Trigger Brenner's 1752 hydrostatic assay cleanly, weather Gruber's Exception One seals, dissolve Brenner via Exception Two, and seat all three corners before noon finishes striking.",
            "active_triggers_and_rules_audit": _s4_active_audits(
                "12 minutes remain on all 6 Season 4 triggers converging inside Lake Geneva's High Seat Chamber.",
                extra=[
                    {
                        "trigger_id": "trg_s4_brenner_triport_alloy_echo",
                        "status": "active_latent",
                        "targets": ["npc_kaspar_brenner"],
                        "interaction_or_collision": "Poised to fire at high noon the instant Katarina invokes Brenner's 1752 Basel Mint motto.",
                    }
                ],
            ),
            "who_knows_what": {
                "npc_henrik_lindholm": {
                    "knows": ["All three neutral seals on Chest #ANT-1791-07 arrived unbroken", "All four cities are attending live"],
                    "falsely_believes": ["Kaspar Brenner's assay review is a standard impartial procedure"],
                    "hides": ["Quiet Bernese satisfaction seeing unbought Harriet Hollis and Mevrouw Peeters present on open record"],
                    "must_not_know": ["That Katarina planted a self-dissolving guild echo on Brenner yesterday dusk"],
                },
                "npc_alois_gruber": {
                    "knows": ["Both Exception One seals rest dry inside his velvet case beside Brenner", "Hallwyl is skeptical of eyeball disqualifications"],
                    "falsely_believes": ["Exception One will lock Brenner's scales shut long enough to force noon default"],
                    "hides": ["Calm readiness to pivot cleanly if Savannah's physical craft outruns his Exception One seal"],
                    "must_not_know": ["That Helena and Camille hold Brenner's exact Exception Two release phrase"],
                },
            },
            "cause_and_effect": "Beat 248 locked all four cities onto Tuesday's feed -> Because Lindholm breaks Chest #ANT-1791-07's triple seals at 11:48 AM -> Gruber springs his Metallurgical Alloy Challenge demanding Kaspar Brenner disqualify Corner 1 before high noon.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_verena_von_hallwyl",
                    "obvious_cliche_reaction": "Remain silent in the background until the vote.",
                    "original_chosen_reaction": "Cut crisply across Willem van Dijk's eyeball disqualification demand with sharp Zurich insistence on real scales.",
                    "new_light_reframe": "Shows Hallwyl acting independently on Swiss banking rigor rather than favoritism.",
                    "voice_fingerprint_check": "Crisp, unsentimental Zurich command.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Ice-calm focus watching Kaspar Brenner's brass beam beside Gruber's velvet case.",
                    "whole_life_pressure": "Twelve minutes until every Season 4 clock strikes zero simultaneously.",
                    "sensory_perceptions": {
                        "sight": "The empty recessed triangular brass mortise inside Chest #ANT-1791-07's lifted lid; Harriet Hollis steady on Charleston's screen.",
                        "hearing": "Hallwyl challenging Van Dijk across curved marble.",
                        "touch_and_kinesthetics": "Beat 59 scarred left palm resting flat on the cold chamber rail.",
                        "smell": "Beeswax, old stone, winter wool.",
                        "taste": "Iron clarity.",
                    },
                    "triggered_memories": ["Standing at Antwerp's Old Scheldt Customs Vault watching Vermeulen freeze over the chest."],
                    "emotions": {
                        "surface_emotion": "razor_poised_command",
                        "hidden_underlying_emotion": "quiet_certainty_standing_beside_gabriel_and_helena",
                    },
                    "needs": ["Invoke Brenner's 1752 motto cleanly at noon", "Let Helena, Camille, and Ingrid fire Exception Two and mate all three corners"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watchful steadiness tracking Gruber's black velvet case right beside Van Dijk's sleeve.",
                    "whole_life_pressure": "Twelve minutes deciding whether he and Katarina stay free across Europe forever.",
                    "sensory_perceptions": {
                        "sight": "All three physical brass corners laid clean on green marble.",
                        "hearing": "Lindholm counting down ten minutes to high noon.",
                        "touch_and_kinesthetics": "Marcel's folding loupe solid inside his coat pocket.",
                        "smell": "Cold stone and dry parchment.",
                        "taste": "Sharp anticipation.",
                    },
                    "triggered_memories": ["March 1791 off Dover signing that safe-conduct slip in freezing Channel spray."],
                    "emotions": {
                        "surface_emotion": "steady_watchful_poise",
                        "hidden_underlying_emotion": "fierce_trust_in_helena_camille_and_ingrid",
                    },
                    "needs": ["Keep clear sightline on Gruber's Exception One seals"],
                    "intentions": "Stand calmly at Katarina's shoulder as noon strikes.",
                    "internal_monologue": "There sits the black velvet case right beside Alois's wrist. Let him play it; the second those three pieces weigh identical in water, Exception One turns to smoke.",
                },
                {
                    "character_id": "npc_kaspar_brenner",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "trg_s4_brenner_triport_alloy_echo humming beneath genuine 1752 Basel Mint pride while Hallwyl's sharp question stings his ears.",
                    "whole_life_pressure": "Holding his brass hydrostatic beam steady between Gruber's 1894 pension and Swiss honor.",
                    "sensory_perceptions": {
                        "sight": "Clarisse's 1790 seal, Adeline's bronze bevel, and Antwerp's Corner 3 gleaming beneath clerestory light.",
                        "hearing": "Hallwyl asking if he plans to guess by eyeball.",
                        "touch_and_kinesthetics": "Cool brass beam resting against his gloved fingers.",
                        "smell": "Distilled water in the hydrostatic cylinder and old wax.",
                        "taste": "Metallic tension.",
                    },
                    "triggered_memories": ["Last dusk on Old Mint Wharf swearing no Austrian banker corrupts his scales."],
                    "emotions": {
                        "surface_emotion": "stiff_alpine_restraint",
                        "hidden_underlying_emotion": "prickly_indignation_at_being_pushed_by_van_dijk",
                    },
                    "needs": ["Protect his 1752 Basel Mint reputation"],
                    "intentions": "Await Katarina's cue at the marble rail.",
                    "internal_monologue": "Eyeball guesswork in front of Verena von Hallwyl and Henrik Lindholm? One word from Frau Petrova and I drop all three pieces straight into distilled water.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_249_script},
        "player_handoff": {
            "active_dilemma": "High noon is minutes away, Chest #ANT-1791-07's triangular mortise lies exposed, and Gruber just urged Kaspar Brenner to disqualify Savannah's brass by eye.",
            "prompt": "Invoke Meister Brenner's 1752 Basel Mint motto cleanly across the floor at high noon, weather Gruber's Exception One strike, and let Helena, Camille, and Ingrid fire Exception Two and mate all three corners live.",
        },
    }

    # =========================================================================
    # BEAT 250: Lake Geneva High Seat Chamber - Equal Weight and the Three Corners
    # =========================================================================
    move_250 = (
        "As Lake Geneva's bronze cathedral clock begins striking twelve high noon at Tuesday "
        "12:00 PM CET (6:00 AM EST / 5:00 AM CST), I keep my Beat 59 scarred left palm flat on "
        "the marble rail without glancing once toward any mortal in the chamber or on screen, "
        "and ask Meister Kaspar Brenner calmly across the floor whether 'True Brass Answers Only "
        "to Fire and Weight' truly permits a Basel mint master to disqualify eighteenth-century "
        "metal by eye for an Austrian banker's retainer. As trg_s4_brenner_triport_alloy_echo "
        "fires live and Brenner weighs all three corners identically before Gruber and Van Dijk "
        "slam down both Exception One seals to freeze him, I step one clean pace aside so "
        "Helena, uncompelled Camille, and uncompelled Frau Ingrid Steiner lay Marcel's dividers "
        "and Ingrid's 1790 spine rubbing beside the brass, speak Exception Two aloud to dissolve "
        "Brenner cleanly to expired, and seat all three brass corners into Chest #ANT-1791-07."
    )

    beat_250_script = (
        "INT. LAKE GENEVA HIGH SEAT CHAMBER - HIGH NOON (TUESDAY, JAN 19, 2027 - 12:00 PM CET / 6:00 AM EST / 5:00 AM CST)\n\n"
        "Twelve bronze cathedral strokes roll across frozen lake glass. Meister Kaspar Brenner's "
        "hand freezes dead above Gruber's recast stamp; sweeping all three corners cleanly onto "
        "his 1752 hydrostatic glass balance, he drops each piece into distilled water beneath "
        "Henrik Lindholm's live lens! "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s4_brenner_triport_alloy_echo",
            75,
            {
                "activation_status": "firing",
                "intensity_level": "peak_1752_basel_hydrostatic_collision",
            },
            "trg_s4_brenner_triport_alloy_echo fired live forcing Kaspar Brenner to weigh all three brass corners and expose Gruber's 1894 Zurich retainer",
            trigger_id="trg_s4_brenner_triport_alloy_echo",
            targets=["npc_kaspar_brenner"],
        )
        + "\n\nBRENNER\n"
        "No! True Brass Answers Only to Fire and Weight! Read my hydrostatic beam yourself, "
        "Assessor Lindholm: Corner One Savannah, Corner Two New Orleans-Delfshaven, and Corner "
        "Three Antwerp Berth Seven ALL register exact pre-industrial copper-zinc-tin specific "
        "gravity of eight-point-four-four to the hundredth! Zero recast metal! And enter onto "
        "Geneva's transcript that Haus Bruckner paid my office a silent Zurich pension since "
        "1894 hoping I would look past my own scales!\n\n"
        "Not a shred of fluster breaks Director Alois Gruber's poise. Flipping open black velvet "
        "beside Willem van Dijk, he slams the gleaming 1752 Imperial Mint Master's Seal beside "
        "Van Dijk's wet-ink 1791 Rotterdam Alloy Variance Writ straight into Brenner's sightline!\n\n"
        "GRUBER\n"
        "Surgical dusk work on Old Mint Wharf, Katarina Petrova! Look down at the marble, "
        "Kaspar: the 1752 Imperial Mint Master's Seal paired with Rotterdam's 1791 Alloy "
        "Variance Writ! Statutory guild hierarchy suspends your hydrostatic register; seal your "
        "balance shut!\n\n"
        "Kaspar Brenner snaps board-stiff, both hands clamping mechanically over his brass beam. "
        "Instantly Sovereign Eighth Peer Helena, uncompelled Dr. Camille Bouchard-Dupre, and "
        "uncompelled Frau Ingrid Steiner step cleanly to the marble lectern, laying Marcel's "
        "Beat 96 German-silver dividers and Ingrid's 1790 Whitaker spine rubbing beside the "
        "gleaming water-wet corners! "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s4_brenner_triport_alloy_echo",
            100,
            {
                "activation_status": "active -> expired",
                "intensity_level": "dissolved_cleanly_via_exception_2",
            },
            "Helena and Camille spoke Exception Two alongside Marcel's dividers and Ingrid's 1790 spine rubbing, dissolving trg_s4_brenner_triport_alloy_echo cleanly to expired",
            trigger_id="trg_s4_brenner_triport_alloy_echo",
            targets=["npc_kaspar_brenner"],
        )
        + "\n\nHELENA\n"
        "Savannah, Delfshaven, Berth Seven, Equal Weight! Keep your 1752 seal dry, Alois Gruber; "
        "we do not need a single assayer's wrist when three honest archives already stand on your "
        "floor!\n\n"
        "Every trace of rigidity drains cleanly out of Kaspar Brenner's shoulders; blinking twice "
        "wholly clear-headed and uncompelled, he steps back in stunned silence as Camille, "
        "Ingrid, and Helena lower Corner One (Savannah), Corner Two (New Orleans-Delfshaven), "
        "and Corner Three (Antwerp) together into Chest ANT-1791-07's recessed triangular brass "
        "mortise. CLICK! All three brass corners lock dead flush into ONE seamless 1791 Tri-Port "
        "Brass Discharge Stamp! "
        + sc(
            "W",
            "object",
            "obj_1791_triport_brass_discharge_stamp",
            100,
            {
                "spatial_location": "chest_ant_1791_07_lid_mortise",
                "physical_condition": "all_three_corners_mated_seamless_under_lindholm_loupe",
                "ownership_possession": "authenticated_live_before_four_cities",
            },
            "All three physical 1791 brass corners mated dead flush inside Chest #ANT-1791-07's recessed triangular mortise under Henrik Lindholm's impartial loupe",
        )
        + "\n\nCAMILLE\n"
        "Zero gap to a tenth of a millimeter, Assessor Lindholm! Savannah, New Orleans, "
        "Delfshaven, and Antwerp locked into one brass triangle!\n\n"
        "INGRID\n"
        "Check the seven-star seam right beneath your Bernese loupe, Assessor! Even a retired "
        "Viennese bookbinder can see when three honest pieces belong together!"
    )

    beat_250 = {
        "turn_metadata": {
            "beat_id": 250,
            "scene_title": "Equal Weight and the Three Corners",
            "location_id": "geneva_high_seat_chamber",
            "in_world_timestamp": "2027-01-19T11:00:00Z",
            "in_world_day_label": "Tuesday, Jan 19, 2027 - 12:00 PM CET (6:00 AM EST / 5:00 AM CST)",
        },
        "author_simulation": {
            "time_step_duration": "12 minutes",
            "calendar_check": "Advances monotonically +12m from Beat 249 to Tue Jan 19, 2027 12:00 PM CET (exact high noon convergence deadline!).",
            "why_cut_here": "Executes the full Season 4 Finale physical climax on the exact stroke of high noon: Brenner's trigger fires, collides with Gruber's Exception One, dissolves cleanly via Exception Two, and Helena, Camille, and Ingrid mate all three physical brass corners seamlessly inside Chest #ANT-1791-07.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina, Helena, Camille, and Ingrid prove 8.44 specific gravity and lock all three physical corners into Chest #ANT-1791-07 before noon finishes tolling.",
                    "what_if_they_fail": "Article Six bans Katarina and Gabriel from Europe forever.",
                    "why_now": "High noon Tuesday Jan 19, 2027 CET is striking live across Lake Geneva.",
                },
                "value_charge_flip": "proof_of_1791: contested -> irrefutably_locked",
                "active_opposition_and_clock": "Gruber + Van Dijk slamming Exception One right at noon; resolved cleanly via Exception Two + physical metal mating.",
                "someone_behaves_badly": "None; crisp high-wire climax with dignified poise on both sides.",
            },
            "core_problem": "Exception One freezes Kaspar Brenner mid-test right as the twelfth chime tolls.",
            "pressure_and_dilemma": "Dissolve Brenner cleanly to zero residue so his testimony is free of taint AND prove the three physical corners mate seamlessly by uncompelled hands alone.",
            "active_triggers_and_rules_audit": _s4_active_audits(
                "High noon strike: all three brass corners now mated physically inside Chest #ANT-1791-07 awaiting Lindholm's verdict in Beat 251.",
                extra=[
                    {
                        "trigger_id": "trg_s4_brenner_triport_alloy_echo",
                        "status": "expired_explicitly",
                        "targets": ["npc_kaspar_brenner"],
                        "interaction_or_collision": "Fired cleanly at noon, collided with Gruber's Exception One, and dissolved permanently to expired via Exception Two ('Savannah, Delfshaven, Berth Seven, Equal Weight').",
                    }
                ],
            ),
            "who_knows_what": {
                "npc_kaspar_brenner": {
                    "knows": ["All three corners registered identical 8.44 hydrostatic specific gravity", "His mind is completely clear and uncompelled again", "His silent 1894 Zurich retainer is now on Geneva record"],
                    "falsely_believes": ["He may lose his High Seat assayer chair before dinner"],
                    "hides": ["Quiet professional awe watching the three brass corners click flush inside the mortise"],
                    "must_not_know": ["What Ludvik Kral is preparing from Alpine custody"],
                },
                "npc_henrik_lindholm": {
                    "knows": ["All three physical brass corners locked dead flush inside Chest #ANT-1791-07 under his own eyes", "Zero innocent mortals were compelled anywhere"],
                    "falsely_believes": ["Season 4's verdict will finally give Geneva a quiet winter"],
                    "hides": ["Deep Bernese judicial satisfaction seeing uncompelled craft beat back-room retainers"],
                    "must_not_know": ["That an Alpine courier just arrived at his outer clerk desk bearing Ludvik Kral's 1712 Founding-Charter Appeal"],
                },
            },
            "cause_and_effect": "Beat 249 saw Gruber invoke Brenner's alloy challenge -> Because Brenner fires and dissolves cleanly via Exception Two while Helena, Camille, and Ingrid mate Corners 1, 2, and 3 flush inside Chest #ANT-1791-07 -> The complete 1791 Tri-Port Brass Discharge Stamp stands irrefutably proved at high noon.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Shout in rage or accuse Henrik Lindholm of bias as the corners click.",
                    "original_chosen_reaction": "Deploy his Exception One seals with glacial Austrian elegance, then accept the physical click of brass without losing a shred of patrician control.",
                    "new_light_reframe": "Keeps Gruber formidable and genuinely intimidating even in defeat.",
                    "voice_fingerprint_check": "Unruffled, razor-sharp Viennese command.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Electric clarity watching Helena, Camille, and Frau Ingrid Steiner lock three cities' brass into one seamless triangle.",
                    "whole_life_pressure": "Waiting for Henrik Lindholm's impartial loupe and the 6-to-2 Alpine roll-call.",
                    "sensory_perceptions": {
                        "sight": "Three dark water-bright brass corners seated flush inside the iron lid; Brenner stepping back wholly clear-headed.",
                        "hearing": "The crisp metallic CLICK echoing through vaulted Swiss stone.",
                        "touch_and_kinesthetics": "Beat 59 scarred left palm warm against Gabriel's steadying wrist.",
                        "smell": "Cold stone, wet brass, lemon vervain.",
                        "taste": "Clean daylight victory.",
                    },
                    "triggered_memories": ["Helena and Camille clicking Beat 1's sapphire brooch clasp into the silver Gulf key on Christmas Eve."],
                    "emotions": {
                        "surface_emotion": "composed_sovereign_vindication",
                        "hidden_underlying_emotion": "deep_unspoken_pride_watching_mortal_craft_close_1791",
                    },
                    "needs": ["Hear Lindholm's binding verdict retiring all 6 Season 4 triggers cleanly"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Exhilarating craftsman's certainty feeling Clarisse's brass corner drop home into 1791 iron.",
                    "whole_life_pressure": "Watching Verena von Hallwyl and Jakob Moser lean forward over the brass triangle.",
                    "sensory_perceptions": {
                        "sight": "Marcel's German-silver dividers gleaming beside Frau Ingrid's 1790 rubbing.",
                        "hearing": "Camille announcing zero gap to a tenth of a millimeter.",
                        "touch_and_kinesthetics": "Cool, heavy brass sliding dead flush against iron.",
                        "smell": "Distilled water and aged cedar.",
                        "taste": "Pure triumph.",
                    },
                    "triggered_memories": ["Unpacking the 1790 brass octagon under her Bull Street raking lamp in Beat 12."],
                    "emotions": {
                        "surface_emotion": "fierce_daylight_triumph",
                        "hidden_underlying_emotion": "deep_gratitude_to_clarisse_camille_and_ingrid",
                    },
                    "needs": ["Watch Lindholm extinguish Article Six and pay Harriet Hollis's fund"],
                    "intentions": "Step back cleanly to the Savannah bench beside Camille and Ingrid for the roll-call.",
                    "internal_monologue": "Click. Two hundred and thirty-six years of Atlantic water, and Clarisse's brass still fits to a tenth of a millimeter.",
                },
                {
                    "character_id": "npc_camille_bouchard",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Pure conservator vindication watching her hydrostatic prediction land to two decimal places.",
                    "whole_life_pressure": "Keeping Adeline's bronze counter-seal dry after the assay.",
                    "sensory_perceptions": {
                        "sight": "Eight-point-four-four shimmering steady on the graduated glass beam.",
                        "hearing": "Ingrid teasing the bankers with dry Viennese glee.",
                        "touch_and_kinesthetics": "Adeline's bronze cool and solid beneath her fingertips.",
                        "smell": "Wet brass and winter glass.",
                        "taste": "Clean victory.",
                    },
                    "triggered_memories": ["Standing behind her forged 1842 iron gate refusing to surrender a millimeter."],
                    "emotions": {
                        "surface_emotion": "radiant_professional_vindication",
                        "hidden_underlying_emotion": "fierce_creole_pride_representing_new_orleans_in_geneva",
                    },
                    "needs": ["Hear Lindholm's formal ruling protecting both rivers forever"],
                    "intentions": "Watch Henrik Lindholm raise his Bernese loupe over the mated triangle.",
                    "internal_monologue": "Eight-point-four-four to the hundredth. Let Vienna and Rotterdam argue with Archimedes.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_250_script},
        "player_handoff": {
            "active_dilemma": "Kaspar Brenner is cleanly freed via Exception Two and all three physical corners sit locked flush inside Chest #ANT-1791-07 under Henrik Lindholm's impartial loupe.",
            "prompt": "Stand steady beside Gabriel, Helena, Camille, Ingrid, and Celeste as Henrik Lindholm, Mathilde von Sternberg, Verena von Hallwyl, and Jakob Moser deliver the indivisible Season 4 Finale verdict.",
        },
    }

    # =========================================================================
    # BEAT 251: Lake Geneva High Seat Chamber - Article Six Extinguished and Charleston Paid
    # =========================================================================
    move_251 = (
        "Holding completely steady eighteen minutes later at Tuesday 12:18 PM CET (6:18 AM EST / "
        "5:18 AM CST) inside Lake Geneva's sunlit High Seat Chamber as Senior Assessor Henrik "
        "Lindholm lowers his impartial Bernese loupe off the mated 1791 Tri-Port Brass Discharge "
        "Stamp, I stand openly under my sole true legal name beside Gabriel, Helena, Camille, "
        "Frau Ingrid Steiner, and censured Celeste to receive the indivisible four-city verdict "
        "retiring all six Season 4 compacts forever. Meeting unbought Harriet Hollis's cool, "
        "proud eyes across Charleston's live screen without asking for easy warmth, I watch "
        "Director Alois Gruber execute Vienna's strategic retreat with unshaken poise."
    )

    beat_251_script = (
        "INT. LAKE GENEVA HIGH SEAT CHAMBER - DAY (TUESDAY, JAN 19, 2027 - 12:18 PM CET / 6:18 AM EST / 5:18 AM CST)\n\n"
        "Henrik Lindholm lifts his brass loupe slowly off the seamless mated brass triangle inside "
        "Chest ANT-1791-07, nods once to uncompelled Pieter De Vries, and strikes his heavy "
        "Bernese gavel cleanly across marble as Frau Verena von Hallwyl and Ratsherr Jakob Moser "
        "raise twin Swiss seals beside Grafin Mathilde von Sternberg and censured Celeste. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s4_antwerp_1791_safe_conduct_bond_escrow",
            100,
            {"activation_status": "active -> expired"},
            "Complete 1791 Tri-Port Brass Discharge Stamp authenticated live; Article Six permanently extinguished and permanent European safe-conduct locked for Katarina and Gabriel",
            trigger_id="trg_s4_antwerp_1791_safe_conduct_bond_escrow",
        )
        + sc(
            "N",
            "rule_or_effect",
            "trg_s4_deschelde_1791_appellate_seat_lock",
            100,
            {"activation_status": "active -> expired"},
            "Vienna-Rotterdam Joint North Sea Appellate Seat defeated permanently 6-to-2 and replaced by Open Multi-Port Atlantic-North Sea Parity",
            trigger_id="trg_s4_deschelde_1791_appellate_seat_lock",
        )
        + sc(
            "N",
            "rule_or_effect",
            "trg_s4_rotterdam_general_average_escrow_lock",
            100,
            {"activation_status": "active -> expired"},
            "All 1790-1791 De Maas and De Schelde salvage liens extinguished forever; Celeste's 1919 Paris bank stays free with Beat 120 censure intact",
            trigger_id="trg_s4_rotterdam_general_average_escrow_lock",
        )
        + sc(
            "N",
            "rule_or_effect",
            "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
            100,
            {"activation_status": "active -> expired"},
            "Overarching 90-day Rotterdam-Antwerp 1790 Syndicate Audit retired permanently by High Seat decree",
            trigger_id="trg_s4_rotterdam_antwerp_1790_syndicate_audit",
        )
        + sc(
            "N",
            "rule_or_effect",
            "trg_s4_charleston_1986_harbor_reckoning",
            100,
            {"activation_status": "active -> expired"},
            "Charleston 1986 harbor reckoning resolved via binding $1,230,000 treble marine-fraud restitution into Harriet Hollis's Charleston Dockworkers' Marine Safety Fund",
            trigger_id="trg_s4_charleston_1986_harbor_reckoning",
        )
        + sc(
            "N",
            "rule_or_effect",
            "trg_s4_triport_1791_charleston_restitution_convergence",
            100,
            {"activation_status": "active -> expired"},
            "Indivisible Four-City Season 4 Grand Finale Convergence Compact satisfied in full and retired permanently",
            trigger_id="trg_s4_triport_1791_charleston_restitution_convergence",
        )
        + "\n\nLINDHOLM\n"
        "Entered at twelve-eighteen sharp by six-to-two High Seat majority, Zurich and Bern "
        "concurring! The complete 1791 Tri-Port Brass Discharge Stamp stands authenticated with "
        "zero innocent mortals compelled across four cities! First: Article Six is PERMANENTLY "
        "EXTINGUISHED! Katarina Petrova and Gabriel hold irrevocable European and Atlantic "
        "safe-conduct under their true names, and Clarisse Bouchard's 1791 Savannah foundry "
        "deeds vest cleanly in Savannah's Eighth Chair!\n"
        "Second: Vienna and Rotterdam's Joint North Sea Appellate Seat is DENIED PERMANENTLY, "
        "replaced by Open Multi-Port Atlantic-North Sea Parity! All 1790 and 1791 De Maas and "
        "De Schelde liens stand retired forever; Bull Street's 1790 Patent, Camille's 1842 "
        "Gulf Sanctuary Annex, all eighteen thousand ounces of Clarisse's public Bi-River "
        "Endowment, and Madame Celeste's freed 1919 Paris Merchant Bank remain inviolate, with "
        "Celeste's Beat One-Twenty Two-Year Censure standing scrupulously intact!\n"
        "Third: Rotterdam's Maas Exchange is ordered by binding decree to wire statutory treble "
        "1986 marine-fraud restitution of one million two hundred thirty thousand dollars off "
        "impounded Folio Nineteen straight into Harriet Hollis's Charleston Dockworkers' Marine "
        "Safety Fund under Commissioner Eleanor Rutledge!\n\n"
        "HALLWYL\n"
        "Open multi-port parity signed by Zurich and Bern! Let Rotterdam's syndics keep cleaner "
        "books next century, Willem.\n\n"
        "On Charleston's screen, Commissioner Eleanor Rutledge stamps her counter-decree crisply "
        "while wholly unbought Harriet Hollis rests one hand steady atop her father's 1986 Tally "
        "Book, holding Katarina's gaze level and unsentimental.\n\n"
        "HARRIET (V.O.)\n"
        "One million two hundred thirty thousand for King Street's working waterfront, paid off "
        "the exact syndicate that robbed my daddy in eighty-six. Hear me plain, Miss Petrova: we "
        "are square on the books, not friends. Keep walking straight in Savannah, and tell Miss "
        "Helena and Doctor Bouchard-Dupre South Carolina remembers honest craft.\n\n"
        "Beside ash-pale Willem van Dijk and silent Sebastian Rochefort, Director Alois Gruber "
        "rises with immaculate, unbowed Viennese dignity, signing the Open Multi-Port Parity "
        "ledger cleanly in gold ink before meeting Katarina's eyes across the chamber. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "freedom_status": "permanent_european_and_atlantic_safe_conduct_article_six_extinguished",
                "emotional": "composed_sovereign_vindication -> grounded_unmasked_season_4_triumph",
            },
            "Article Six permanently extinguished; Katarina and Gabriel hold irrevocable European safe-conduct",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "freedom_status": "permanent_european_and_atlantic_safe_conduct_article_six_extinguished",
                "emotional": "steady_watchful_poise -> quiet_unburdened_european_freedom",
            },
            "Article Six permanently extinguished for Gabriel alongside Katarina",
        )
        + "\n\nGRUBER\n"
        "Six to two in clean Swiss light, zero velvet, zero broken thresholds. Haus Bruckner "
        "honors the High Seat's writ and retires Rotterdam's claim without appeal. Only do not "
        "pack away your winter coats forever, Katarina Petrova. Today you won 1791; Europe's "
        "oldest charter still dates from 1712. Good afternoon, Assessor Lindholm."
    )

    beat_251 = {
        "turn_metadata": {
            "beat_id": 251,
            "scene_title": "Article Six Extinguished and Charleston Paid",
            "location_id": "geneva_high_seat_chamber",
            "in_world_timestamp": "2027-01-19T11:18:00Z",
            "in_world_day_label": "Tuesday, Jan 19, 2027 - 12:18 PM CET (6:18 AM EST / 5:18 AM CST)",
        },
        "author_simulation": {
            "time_step_duration": "18 minutes",
            "calendar_check": "Advances monotonically +18m from Beat 250 to Tue Jan 19, 2027 12:18 PM CET.",
            "why_cut_here": "Delivers the complete Season 4 Finale settlement retiring all 6 active Season 4 triggers cleanly to expired, preserving Harriet Hollis's proud unbought independence, Celeste's intact Beat 120 censure, and Alois Gruber's formidable dignity in strategic retreat.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah, New Orleans, Charleston, and Zurich/Bern lock open multi-port parity, permanent safe-conduct, and $1.23M Charleston dockworkers' restitution onto permanent High Seat law.",
                    "what_if_they_fail": "Settled cleanly 6-to-2; all 6 Season 4 triggers expire permanently.",
                    "why_now": "Immediate ruling following the live mating of all three 1791 brass corners.",
                },
                "value_charge_flip": "season_4_stakes: contested -> permanently_settled",
                "active_opposition_and_clock": "All 6 Season 4 clocks retired cleanly; Gruber exits dignified and intact hinting at 1712's oldest charter.",
                "someone_behaves_badly": "Harriet Hollis firmly denies Katarina easy warmth ('we are square on the books, not friends'), preserving real adult cost.",
            },
            "core_problem": "Closing four cities' intertwined 1790-1791 and 1986 ledgers without cheap sentimentality or cartoonish destruction of formidable opponents.",
            "pressure_and_dilemma": "Honor every permanent cost and invariant while establishing open multi-port parity.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "expired_explicitly",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Retired permanently by 6-to-2 Lake Geneva High Seat decree.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "expired_explicitly",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Resolved permanently via $1,230,000 treble marine-fraud restitution into Harriet Hollis's Charleston Dockworkers' Marine Safety Fund.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "expired_explicitly",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Retired permanently; Celeste's 1919 Paris bank stays free with Beat 120 censure intact.",
                },
                {
                    "trigger_id": "trg_s4_deschelde_1791_appellate_seat_lock",
                    "status": "expired_explicitly",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_willem_van_dijk", "npc_alois_gruber"],
                    "interaction_or_collision": "Vienna-Rotterdam Joint North Sea Appellate Seat defeated permanently; replaced by Open Multi-Port Parity.",
                },
                {
                    "trigger_id": "trg_s4_antwerp_1791_safe_conduct_bond_escrow",
                    "status": "expired_explicitly",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_celeste", "npc_alois_gruber", "npc_willem_van_dijk"],
                    "interaction_or_collision": "Article Six permanently extinguished; Katarina and Gabriel hold permanent European safe-conduct.",
                },
                {
                    "trigger_id": "trg_s4_triport_1791_charleston_restitution_convergence",
                    "status": "expired_explicitly",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_camille_bouchard", "npc_alois_gruber", "npc_willem_van_dijk"],
                    "interaction_or_collision": "All four cities satisfied on one indivisible Lake Geneva gavel.",
                },
            ],
            "who_knows_what": {
                "npc_harriet_hollis": {
                    "knows": ["$1,230,000 in statutory treble marine-fraud restitution is legally ordered into the Charleston Dockworkers' Marine Safety Fund", "Katarina owned 1986 honestly without buying her silence"],
                    "falsely_believes": ["This closes every chapter connecting her to Savannah"],
                    "hides": ["Quiet deep relief knowing her father's name and King Street Wharf's young deckhands are protected"],
                    "must_not_know": ["Anything about immortal politics"],
                },
                "npc_alois_gruber": {
                    "knows": ["He absorbed a 6-to-2 North Sea defeat while keeping Haus Bruckner's core Viennese standing and dignity intact", "Ludvik Kral's 1712 Founding-Charter Appeal just arrived at Geneva's clerk office"],
                    "falsely_believes": ["Savannah will need weeks to grasp the constitutional reach of 1712"],
                    "hides": ["Patient strategic composure observing how Savannah's Eighth Chair survives its founding-charter test"],
                    "must_not_know": ["That Clarisse's rescued 1791 foundry deeds carry their own 30-day Perpetual Succession Clause"],
                },
            },
            "cause_and_effect": "Beat 250 mated all three physical brass corners inside Chest #ANT-1791-07 -> Because Lindholm authenticates the complete 1791 Tri-Port Brass Discharge Stamp and Zurich/Bern join House Sternberg 6-to-2 -> All 6 active Season 4 triggers retire cleanly to expired, Article Six dies forever, and Charleston receives $1.23M treble restitution.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_harriet_hollis",
                    "obvious_cliche_reaction": "Break down smiling warmly and call Katarina a friend on screen.",
                    "original_chosen_reaction": "Accept the $1.23M dockworkers' fund with rock-steady pride while telling Katarina plainly 'we are square on the books, not friends.'",
                    "new_light_reframe": "Preserves genuine moral weight and prestige-HBO realism.",
                    "voice_fingerprint_check": "Salt-weathered, unsentimental Charleston clarity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Profound, quiet steadiness receiving permanent European safe-conduct alongside Gabriel while respecting Harriet Hollis's honest boundary.",
                    "whole_life_pressure": "Watching Alois Gruber's dignified exit and hearing his parting 1712 reference clearly.",
                    "sensory_perceptions": {
                        "sight": "Six crimson-and-silver seals pressed onto the Open Multi-Port Parity decree; Harriet Hollis steady on Charleston's screen.",
                        "hearing": "Henrik Lindholm extinguishing Article Six permanently.",
                        "touch_and_kinesthetics": "Gabriel's warm palm steady over her Beat 59 scarred hand.",
                        "smell": "Sealing wax and cold winter limestone.",
                        "taste": "Clean mountain air.",
                    },
                    "triggered_memories": ["Standing on Charleston's King Street Wharf forty years ago before learning to answer in daylight."],
                    "emotions": {
                        "surface_emotion": "grounded_unmasked_season_4_triumph",
                        "hidden_underlying_emotion": "quiet_respect_for_harriet_and_gruber_alike",
                    },
                    "needs": ["Return Antwerp's Corner 3 cleanly to Pieter De Vries", "Return home to Savannah"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, unhurried release knowing neither Vienna nor Article Six can bar him or Katarina from any port on earth.",
                    "whole_life_pressure": "Ready to step out into clean Geneva winter air beside Katarina.",
                    "sensory_perceptions": {
                        "sight": "Clarisse's rescued 1791 Savannah foundry deeds placed cleanly into Helena's leather satchel.",
                        "hearing": "Harriet Hollis thanking Helena and Camille without softening toward 1986.",
                        "touch_and_kinesthetics": "Warmth of Katarina's fingers steady inside his palm.",
                        "smell": "Beeswax and cedar.",
                        "taste": "Quiet relief.",
                    },
                    "triggered_memories": ["Leaving Forsyth Balcony two weeks ago with two legal boarding passes beside his silver pocket watch."],
                    "emotions": {
                        "surface_emotion": "quiet_unburdened_european_freedom",
                        "hidden_underlying_emotion": "watchful_attention_to_grubers_1712_parting_line",
                    },
                    "needs": ["Close Geneva's courtyard formalities cleanly and fly home to Savannah"],
                    "intentions": "Walk beside Katarina, Helena, Camille, Ingrid, and Celeste out into the High Seat Courtyard.",
                    "internal_monologue": "Article Six is dead, Charleston's dockworkers get real justice, and not one innocent mind paid for it. Only Alois never drops a year like 1712 without a live docket behind it.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, sharp pride having cast her decisive floor vote with her Beat 120 censure openly intact.",
                    "whole_life_pressure": "Preparing to remain in Europe managing her freed 1919 Paris bank while keeping Geneva's moderate coalition steady.",
                    "sensory_perceptions": {
                        "sight": "Hallwyl and Moser inclining their heads respectfully toward her desk.",
                        "hearing": "Gruber signing the Open Multi-Port Parity decree without a murmur.",
                        "touch_and_kinesthetics": "Cool marble beneath her un-signeted wrist.",
                        "smell": "Wax and crisp lake frost.",
                        "taste": "Earned Parisian parity.",
                    },
                    "triggered_memories": ["Standing on Rotterdam Centraal platform swearing her Paris bank would die in Dutch escrow."],
                    "emotions": {
                        "surface_emotion": "cool_vindicated_poise",
                        "hidden_underlying_emotion": "deep_satisfaction_serving_her_censure_with_honor",
                    },
                    "needs": ["Bid Savannah farewell cleanly in the courtyard", "Ask Lindholm privately about 1712"],
                    "intentions": "Step out into the sunlit courtyard beside Henrik Lindholm and Mathilde von Sternberg.",
                    "internal_monologue": "My Paris bank is permanently free, my censure stays bolted right where I signed it, and Verena von Hallwyl actually nodded to me. Four centuries, and honest daylight finally works.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_251_script},
        "player_handoff": {
            "active_dilemma": "All six Season 4 triggers have retired cleanly to expired, yet Gruber's parting remark about Prague's 1712 Founding Charter hangs over the sunlit Geneva courtyard.",
            "prompt": "Step into Lake Geneva's High Seat Courtyard to return Antwerp's Corner 3 die cleanly to Pieter De Vries, honor Celeste's intact censure, and hear what Henrik Lindholm just received from Alpine custody.",
        },
    }

    # =========================================================================
    # BEAT 252: Lake Geneva High Seat Courtyard - Clean Steel and the Prague Seal
    # =========================================================================
    move_252 = (
        "Advancing two hours and twelve minutes to crisp Tuesday afternoon, January 19, 2027 at "
        "2:30 PM CET (8:30 AM EST) in Lake Geneva's sunlit High Seat Courtyard as our diplomatic "
        "charter back to Savannah awaits at Cointrin, I stand openly under my sole true legal "
        "name beside Gabriel, Helena holding Clarisse's rescued 1791 Savannah foundry deeds, "
        "Camille, and Frau Ingrid Steiner. Watching wholly uncompelled Pieter De Vries accept "
        "Antwerp's municipal-loan Corner Three back for Mevrouw Peeters with dry Flemish distance "
        "and censured Celeste refuse early remission of her Beat 120 censure, I step forward as "
        "Senior Assessor Henrik Lindholm brings a heavy black-and-silver Prague docket across the snow."
    )

    beat_252_script = (
        "EXT. LAKE GENEVA HIGH SEAT COURTYARD - AFTERNOON (TUESDAY, JAN 19, 2027 - 2:30 PM CET / 8:30 AM EST)\n\n"
        "Bright alpine winter sun glints off white flagstones. Wholly uncompelled Pieter De Vries "
        "locks Antwerp's loaned Corner Three die cleanly back inside Mevrouw Lieve Peeters's "
        "municipal cedar box, offering Gabriel one crisp Flemish nod while keeping cool, "
        "unsentimental distance from Katarina.\n\n"
        "DE VRIES\n"
        "Antwerp's brass returns spotless to Felixpakhuis tonight, Monsieur Gabriel, and "
        "Sebastian Rochefort leaves Switzerland without a single North Sea vote left in his "
        "pocket. We are still not friends, Madame Petrova, yet Scheldt double-entry owes "
        "Savannah an honest nod. Safe crossing home.\n\n"
        "As De Vries exits cleanly through the iron gate, Senior Assessor Henrik Lindholm pauses "
        "beside Celeste and Grafin Mathilde von Sternberg, murmuring quietly toward Celeste's "
        "bare Beat 120 sleeve.\n\n"
        "LINDHOLM\n"
        "Given Zurich and Bern's praise today, Celeste, three moderate chairs asked if you wish "
        "to petition early remission on your Beat One-Twenty Two-Year Censure.\n\n"
        "CELESTE\n"
        "Refuse them politely for me, Henrik. Keep my two-year enforcement censure bolted "
        "squarely onto Geneva's wall until the final day I inked in Vienna. Serving out my own "
        "signature without shortcuts is the only reason Verena von Hallwyl trusted my vote "
        "today. Safe flight back to Georgia, Katarina and Helena; my freed Paris bank and my "
        "Geneva desk stay open to Savannah anytime.\n\n"
        "STERNBERG\n"
        "Wait before boarding your airport car, Sovereign Eighth Peer Bouchard and Katarina "
        "Petrova. Henrik's clerk just received a heavy black-and-silver sealed courier box "
        "straight from Geneva's deep Alpine remand wing one hour ago.\n\n"
        "Henrik Lindholm lifts a heavy obsidian-waxed parchment bearing the ancient twin-tower "
        "Hradcany Constitutional Seal, holding it steady into clear winter sunlight. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s5_prague_1712_founding_charter_appeal",
            75,
            {
                "name": "Prague 1712 Hradcany Founding-Charter Final High Conclave Appeal (60-Day Clock)",
                "activation_status": "active",
                "cooldown_or_timer_hours": 1440.0,
                "condition": "From deep Alpine custody backed by Europe's silent 1712 hardline founding elders (and watched closely by Alois Gruber), impeached Ludvik Kral invoked the original 1712 Hradcany Founding Charter on a 60-day Final High Conclave Appeal challenging whether ANY sovereign peer seat chartered after 1712, including Savannah's 1790 Eighth Chair and New Orleans's 1842 Gulf Sanctuary Annex, can survive permanent succession beyond its founding bloodline.",
                "exceptions": [
                    "Exception 1: Savannah and New Orleans must answer the Hradcany Founding-Charter docket openly in Prague and Savannah within 60 days under full daylight transparency with zero innocent mortals compelled.",
                    "Exception 2: Any unilateral European seizure of Bull Street, Camille's 1842 Gulf Sanctuary Annex, or the 18,000 oz Bi-River Endowment prior to Final High Conclave adjournment forfeits the hardline elders' constitutional standing permanently.",
                ],
                "hard_invariants": [
                    "Zero innocent mortals may be compelled anywhere",
                    "Katarina Petrova and Gabriel hold irrevocable European and Atlantic safe-conduct under their sole true legal names",
                    "Celeste's Beat 120 Two-Year Enforcement Censure remains scrupulously intact",
                ],
                "intensity_driver": "60_day_prague_1712_founding_charter_series_finale_reckoning",
            },
            "Henrik Lindholm served Season 5 Hook #1: Ludvik Kral's 60-day 1712 Hradcany Founding-Charter Final High Conclave Appeal challenging whether post-1712 peer seats can outlive their founders",
            trigger_id="trg_s5_prague_1712_founding_charter_appeal",
            targets=["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
        )
        + "\n\nLINDHOLM\n"
        "That is why Alois Gruber mentioned 1712 before walking out, Katarina. From deep Alpine "
        "iron backed by Europe's silent 1712 founding elders, impeached Ludvik Kral has invoked "
        "his sole surviving constitutional right: a sixty-day Final High Conclave Appeal under "
        "Prague's Original 1712 Hradcany Charter! He cannot touch your personal exoneration or "
        "your permanent safe-conduct. Instead, he challenges whether ANY sovereign seat created "
        "after 1712, Savannah's Eighth Chair AND Camille's Gulf Sanctuary Annex alike, holds "
        "lawful perpetual succession once its living founders pass! Sixty days until Prague "
        "convenes; take this home to Savannah, read Clarisse's rescued 1791 foundry deeds "
        "beside it, and rest before Europe's final winter court."
    )

    beat_252 = {
        "turn_metadata": {
            "beat_id": 252,
            "scene_title": "Clean Steel and the Prague Seal",
            "location_id": "geneva_high_seat_courtyard",
            "in_world_timestamp": "2027-01-19T13:30:00Z",
            "in_world_day_label": "Tuesday, Jan 19, 2027 - 2:30 PM CET (8:30 AM EST)",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 12 minutes",
            "calendar_check": "Advances monotonically +2h12m from Beat 251 to Tue Jan 19, 2027 2:30 PM CET.",
            "why_cut_here": "Honors Pieter De Vries's unsentimental Flemish departure and Celeste's principled refusal of an early Beat 120 censure pardon, then plants Season 5 Hook #1 cleanly out of the entire four-season tapestry.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Henrik Lindholm serves Ludvik Kral's 60-day 1712 Hradcany Founding-Charter Appeal challenging perpetual succession of Savannah's Eighth Seat and New Orleans's Gulf Annex.",
                    "what_if_they_fail": "Savannah's hard-won Eighth Chair and Camille's Gulf Sanctuary Annex could expire with their current mortal generation instead of enduring permanently.",
                    "why_now": "Delivered immediately after Savannah's 6-to-2 victory closes every 1790-1791 commercial claim.",
                },
                "value_charge_flip": "aftermath_calm: + -> grand_final_horizon",
                "active_opposition_and_clock": "trg_s5_prague_1712_founding_charter_appeal (60-day / 1440h Series Finale clock).",
                "someone_behaves_badly": "Pieter De Vries keeps his frosty Flemish refusal of friendship intact even while saluting Savannah's ledger rigor.",
            },
            "core_problem": "Winning every commercial maritime battle from Savannah to Rotterdam still leaves Europe's oldest constitutional question unresolved: can Savannah's Eighth Seat outlive its living mortal founders permanently?",
            "pressure_and_dilemma": "Return home to Savannah first to celebrate honestly, inspect Clarisse's rescued 1791 foundry deeds beside the 1712 Prague writ, and prepare for the final Prague reckoning.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s5_prague_1712_founding_charter_appeal",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Planted cleanly as Season 5 Hook #1 (60-day / 1440h clock) while all 6 Season 4 triggers remain permanently expired.",
                }
            ],
            "who_knows_what": {
                "npc_celeste": {
                    "knows": ["She refused early remission of her Beat 120 censure out of pure principled integrity", "Ludvik Kral triggered a 60-day 1712 Hradcany Founding-Charter Appeal"],
                    "falsely_believes": ["She still has sixty quiet days to research Hradcany's 1712 charter before Prague summons them"],
                    "hides": ["Quiet awe at how far Katarina, Helena, and Camille have transformed Europe's balance of power"],
                    "must_not_know": ["That Clarisse's rescued 1791 foundry deeds contain a 30-day Perpetual Succession Ratification window"],
                },
                "npc_helena": {
                    "knows": ["Clarisse's rescued 1791 Savannah foundry deeds are finally dry inside her satchel", "Prague's 1712 Charter challenges whether Savannah's Eighth Seat survives beyond her own mortal lifetime"],
                    "falsely_believes": ["The 60-day Prague clock leaves plenty of winter margin"],
                    "hides": ["Deep, steady determination to make sure Bull Street and New Orleans outlive every living founder"],
                    "must_not_know": ["The exact 30-day succession clause stitched inside Clarisse's 1791 foundry deeds until she puts them under her Bull Street raking lamp"],
                },
            },
            "cause_and_effect": "Beat 251 retired every 1790-1791 and 1986 Season 4 claim -> Because Europe's oldest hardline faction can no longer win on maritime ledgers -> Impeached Ludvik Kral triggers the 60-day 1712 Hradcany Founding-Charter Appeal challenging perpetual succession for Savannah and New Orleans.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Gladly accept early remission of her Beat 120 censure as a victory reward.",
                    "original_chosen_reaction": "Refuse early remission flatly because honoring her own signed penalty is the bedrock of her newly earned parliamentary respect.",
                    "new_light_reframe": "Elevates Celeste's four-season arc into genuine moral growth without erasing her sharp wit.",
                    "voice_fingerprint_check": "Unsentimental, razor-sharp Parisian integrity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, reflective stillness holding the black-and-silver Hradcany docket knowing Prague 1712 is where her entire five-century story began.",
                    "whole_life_pressure": "Flying home to Savannah with Helena, Camille, Ingrid, and Gabriel to celebrate honestly first.",
                    "sensory_perceptions": {
                        "sight": "Twin-tower Hradcany obsidian wax gleaming in bright Swiss sun; Pieter De Vries departing through iron gates.",
                        "hearing": "Celeste refusing early censure remission without a blink.",
                        "touch_and_kinesthetics": "Heavy vellum weight against her Beat 59 scarred left palm.",
                        "smell": "Cold lake air and cedar wood from Mevrouw Peeters's box.",
                        "taste": "Sharp winter clarity.",
                    },
                    "triggered_memories": ["Breaking Prague's 1712 registry five lifetimes ago before Savannah ever gave her a home."],
                    "emotions": {
                        "surface_emotion": "steady_sovereign_readiness",
                        "hidden_underlying_emotion": "profound_realization_that_prague_1712_closes_the_whole_circle",
                    },
                    "needs": ["Bring Clarisse's rescued 1791 deeds and the Hradcany writ safely home to Savannah"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Calm, fiercely protective devotion knowing Prague 1712 will be faced side by side with zero border bars.",
                    "whole_life_pressure": "Getting everyone onto the Cointrin charter warm and fed.",
                    "sensory_perceptions": {
                        "sight": "Helena tucking both Clarisse's 1791 deeds and the Hradcany docket safely inside leather.",
                        "hearing": "Lindholm's grave Bernese counsel to rest in Savannah first.",
                        "touch_and_kinesthetics": "Warmth of the winter sun on his coat sleeve.",
                        "smell": "Alpine snow and leather.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing on Tybee stone watching Ludvik Kral go into Geneva iron back in Beat 60."],
                    "emotions": {
                        "surface_emotion": "grounded_unshakeable_calm",
                        "hidden_underlying_emotion": "fierce_commitment_to_finish_prague_1712_with_katarina",
                    },
                    "needs": ["Fly home to Savannah and celebrate honestly with their whole circle before opening Prague"],
                    "intentions": "Pick up the travel valises and walk Katarina, Helena, Camille, and Ingrid to the Cointrin car.",
                    "internal_monologue": "Prague 1712. Right back where her five centuries started, only this time she walks in under her real name with zero border bars and a whole family at her back.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Serene, unbowed satisfaction owning her Beat 120 censure cleanly.",
                    "whole_life_pressure": "Preparing Geneva's moderate bench for spring's 1712 Constitutional Conclave.",
                    "sensory_perceptions": {
                        "sight": "Katarina and Gabriel walking openly toward the courtyard gate as equals.",
                        "hearing": "Sternberg already murmuring about Hradcany precedents beside Lindholm.",
                        "touch_and_kinesthetics": "Winter air brisk across her bare Beat 120 wrist.",
                        "smell": "Snow and pine.",
                        "taste": "Clean Parisian resolve.",
                    },
                    "triggered_memories": ["Standing outside Helena's Bull Street courtyard gate back in Beat 61 warning Katarina to stay sharp."],
                    "emotions": {
                        "surface_emotion": "unbowed_principled_poise",
                        "hidden_underlying_emotion": "genuine_camaraderie_with_savannah",
                    },
                    "needs": ["Dig out Geneva's oldest 1712 Hradcany founding minutes while Savannah rests"],
                    "intentions": "Walk back into Geneva's archive with Lindholm and Sternberg once the charter car pulls out.",
                    "internal_monologue": "Keep my censure on the wall where everybody can read it. Sixty days until Prague, and this time Lake Geneva walks in with its eyes wide open.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_252_script},
        "player_handoff": {
            "active_dilemma": "Season 4 is won in full daylight, Pieter De Vries and Celeste are squared away with honor, and Ludvik Kral's 60-day 1712 Hradcany Appeal sits tucked beside Clarisse's rescued 1791 foundry deeds.",
            "prompt": "Cross the Atlantic home to sunlit Savannah and Whitaker Maritime Archive to reunite with Beatrice, Margot, Marcel, Arthur, Owen, Raymond, and Lukas.",
        },
    }

    return [
        (move_249, beat_249),
        (move_250, beat_250),
        (move_251, beat_251),
        (move_252, beat_252),
    ]


def _build_beats_253_to_256() -> list[tuple[str, dict[str, Any]]]:
    """Beats 253-256: Sunlit Whitaker Archive homecoming with Charleston $1.23M wire cleared;
    Bull Street raking-light discovery planting Season 5 Hook #2
    (trg_s5_eighth_seat_perpetual_succession_covenant); earned Savannah homecoming intimacy;
    and Forsyth Square Balcony Season 4 Curtain echoing Beats 1, 64, 128, and 192."""

    # =========================================================================
    # BEAT 253: Whitaker Maritime Archive - Homecoming in Cedar Sunlight
    # =========================================================================
    move_253 = (
        "Advancing twenty-six hours and forty-five minutes across our transatlantic flight home "
        "to bright winter Savannah at Wednesday morning, January 20, 2027 at 11:15 AM EST "
        "(10:15 AM CST), I step openly under my sole true legal name beside Gabriel, Sovereign "
        "Eighth Peer Helena carrying Clarisse's rescued 1791 Savannah foundry deeds, Dr. Camille "
        "Bouchard-Dupre, and uncompelled Frau Ingrid Steiner into cedar-scented Whitaker Maritime "
        "Archive. Greeting Magistrate Beatrice Moreau, Dr. Margot Beauchamp, Marcel, Arthur "
        "Pendelton, Owen Gallagher, Raymond Cleary, and Lukas Steiner with zero compulsion "
        "anywhere in the room, I listen as Arthur reports Charleston's treble restitution wire."
    )

    beat_253_script = (
        "INT. WHITAKER MARITIME ARCHIVE - CEDAR READING ROOM - MORNING (WEDNESDAY, JAN 20, 2027 - 11:15 AM EST)\n\n"
        "Warm Georgia winter sun floods cedar tables stacked with freshly stitched 1790 volumes "
        "and steaming spiced cider mugs. Helena lays Clarisse's rescued 1791 Savannah foundry "
        "deeds flat beside Marcel's polished Beat 96 German-silver dividers while uncompelled "
        "Frau Ingrid Steiner immediately straightens Lukas Steiner's shirt collar with crisp "
        "Viennese briskness. "
        + sc(
            "W",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "grounded_unmasked_season_4_triumph -> warm_savannah_homecoming_peace",
            },
            "Katarina returned openly to sunlit Savannah's Whitaker Maritime Archive beside Gabriel, Helena, Camille, and Ingrid",
        )
        + "\n\nARTHUR\n"
        "Welcome home, all five of you, and hear the best bank wire of the decade straight from "
        "East Bay Street! At nine-forty this morning Rotterdam's Maas Exchange wired one million "
        "two hundred thirty thousand dollars clean into Charleston Superior Escrow under "
        "Commissioner Eleanor Rutledge's seal! Harriet Hollis's Charleston Dockworkers' Marine "
        "Safety Fund is funded in full, permanent, and untouchable! And Owen already poured "
        "Scottish cider for half the reading room!\n\n"
        "MARCEL\n"
        "Look at my Beat Ninety-Six German-silver dividers coming home from Lake Geneva without "
        "a scratch, Helena! Vienna, New Orleans, Antwerp, Rotterdam, and Switzerland, and my "
        "Bay Street freight runs clearer today than it did in 1995! Tell me straight, Doctor "
        "Bouchard-Dupre: did Swiss water really weigh all three corners dead identical?\n\n"
        "CAMILLE\n"
        "Eight-point-four-four to the hundredth, Marcel, right in front of Alois Gruber and "
        "Willem van Dijk! My 1842 Gulf Sanctuary Annex stands permanent beside Bull Street, and "
        "I am staying through tomorrow twilight for one honest Forsyth porch toast before flying "
        "back to Tulane!\n\n"
        "MARGOT\n"
        "And Clarisse Bouchard's missing 1791 Savannah foundry deeds are finally resting on "
        "Georgia cedar! Welcome back to your binding bench, Frau Steiner; Lukas behaved himself "
        "all week and only forgot lunch twice.\n\n"
        "INGRID\n"
        "Twice is two times too many, Lukas, and button your top cuff properly! "
        + sc(
            "M",
            "person_or_agent",
            "npc_ingrid_steiner",
            25,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "proud_unsentimental_craft_satisfaction",
            },
            "Uncompelled Frau Ingrid Steiner returned warmly to Whitaker Archive's 1790 restoration bench beside Lukas and Margot",
        )
        + "Still, watching three honest archives lock brass under a Swiss loupe was worth every "
        "cold train ride across Europe. Now hand me my bone folder, Doctor Beauchamp; these "
        "1790 spines will not sew themselves.\n\n"
        "BEATRICE\n"
        "Enjoy the cider for two hours, everyone. Only at three-ten sharp over on Bull Street, "
        "Helena, Katarina, Gabriel, and Camille, bring both Clarisse's rescued 1791 foundry "
        "deeds AND that black-and-silver Prague docket Henrik Lindholm handed you in the snow."
    )

    beat_253 = {
        "turn_metadata": {
            "beat_id": 253,
            "scene_title": "Homecoming in Cedar Sunlight",
            "location_id": "whitaker_maritime_archive",
            "in_world_timestamp": "2027-01-20T16:15:00Z",
            "in_world_day_label": "Wednesday, Jan 20, 2027 - 11:15 AM EST (10:15 AM CST)",
        },
        "author_simulation": {
            "time_step_duration": "26 hours 45 minutes",
            "calendar_check": "Advances monotonically +26h45m from Beat 252 to Wed Jan 20, 2027 11:15 AM EST.",
            "why_cut_here": "Delivers the warm, grounded Savannah ensemble homecoming confirming Charleston's $1.23M treble wire cleared, Marcel's dividers returned intact, and Frau Ingrid Steiner reclaimed her 1790 binding bench before Beatrice calls the afternoon Prague review.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah's uncompelled circle celebrates every concrete Season 4 gain while Beatrice sets the 3:10 PM Bull Street inspection of Clarisse's 1791 deeds and Prague's writ.",
                    "what_if_they_fail": "They miss the hidden constitutional time-clock stitched inside Clarisse's rescued 1791 foundry deeds.",
                    "why_now": "First morning home in Savannah with all five travelers reunited.",
                },
                "value_charge_flip": "atlantic_exhaustion: weary -> sunlit_community_joy",
                "active_opposition_and_clock": "trg_s5_prague_1712_founding_charter_appeal (60-day clock ticking quietly in Beatrice's folio).",
                "someone_behaves_badly": "Frau Ingrid Steiner briskly scolds Lukas over skipping lunch twice right in front of the entire archive.",
            },
            "core_problem": "Savoring genuine, hard-won Savannah victory honestly before opening the final constitutional challenge waiting inside Clarisse's 1791 deeds and Prague's 1712 writ.",
            "pressure_and_dilemma": "Balance earned human belonging with sharp institutional foresight ahead of Season 5.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s5_prague_1712_founding_charter_appeal",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "60-day Prague 1712 Hradcany Founding-Charter Appeal waiting sealed for 3:10 PM Bull Street review; all 6 Season 4 triggers remain permanently expired.",
                }
            ],
            "who_knows_what": {
                "npc_arthur_pendelton": {
                    "knows": ["Rotterdam's Maas Exchange wired $1,230,000 clean into Harriet Hollis's Charleston Marine Safety Fund at 9:40 AM", "Zero Chatham County or Charleston mortals were compromised"],
                    "falsely_believes": ["Savannah's international courtroom wars are finally finished for good"],
                    "hides": ["Quiet pride watching Savannah's ordinary professionals hold their ground across continents"],
                    "must_not_know": ["What Ludvik Kral's black-and-silver Prague docket holds"],
                },
                "npc_ingrid_steiner": {
                    "knows": ["All three corners mated seamlessly in Geneva", "Lukas skipped lunch twice while she was in Switzerland"],
                    "falsely_believes": ["Her remaining Georgia winter will be pure peaceful 1790 bookbinding"],
                    "hides": ["Deep maternal pride watching Lukas thrive freely in Chatham County"],
                    "must_not_know": ["Anything about immortal high conclaves"],
                },
            },
            "cause_and_effect": "Beat 252 saw the five travelers depart Geneva carrying Clarisse's rescued 1791 deeds and Kral's Hradcany writ -> Because Rotterdam's $1.23M wire clears into Charleston and Savannah's circle celebrates honestly at Whitaker Archive -> Beatrice sets a 3:10 PM Bull Street bench inspection to read Clarisse's 1791 deeds beside Prague 1712.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ingrid_steiner",
                    "obvious_cliche_reaction": "Make a grand speech about saving history in Switzerland.",
                    "original_chosen_reaction": "Straighten Lukas's collar, scold him for skipping lunch twice, and ask Margot for her bone folder so she can get back to sewing 1790 spines.",
                    "new_light_reframe": "Anchors Season 4's victory in ordinary, uncompelled human life and craft.",
                    "voice_fingerprint_check": "Brisk, affectionate Viennese mother and master bookbinder.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, unguarded warmth standing in bright Savannah cedar sunlight among nine completely free, uncompelled people who chose to welcome her.",
                    "whole_life_pressure": "3:10 PM Bull Street reading of Clarisse's 1791 deeds beside Prague's 1712 writ.",
                    "sensory_perceptions": {
                        "sight": "Marcel grinning over his undamaged German-silver dividers; sunlight striking cider glass.",
                        "hearing": "Arthur announcing the $1,230,000 Charleston wire cleared at 9:40 AM.",
                        "touch_and_kinesthetics": "Warmth of Gabriel's shoulder easy beside hers.",
                        "smell": "Cedar map drawers, spiced apple cider, hide glue.",
                        "taste": "Warm Georgia cider.",
                    },
                    "triggered_memories": ["Returning Marcel's $75,000 and dividers in this exact cedar room after New Orleans in Beat 189."],
                    "emotions": {
                        "surface_emotion": "warm_savannah_homecoming_peace",
                        "hidden_underlying_emotion": "quiet_resolve_to_face_prague_1712_without_losing_this_home",
                    },
                    "needs": ["Celebrate honestly with Savannah's circle before 3:10 PM Bull Street review"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, settled contentment carrying zero border bars anywhere in the world.",
                    "whole_life_pressure": "Keeping afternoon focus sharp for Beatrice's 3:10 PM review on Bull Street.",
                    "sensory_perceptions": {
                        "sight": "Owen Gallagher and Raymond Cleary clinking cider mugs beside Margot.",
                        "hearing": "Frau Ingrid Steiner fussing warmly over Lukas's collar.",
                        "touch_and_kinesthetics": "Beat 1 silver watch warm in his waistcoat pocket.",
                        "smell": "Cedar wood and cinnamon cider.",
                        "taste": "Sweet winter cider.",
                    },
                    "triggered_memories": ["Walking out of Savannah tarmac two weeks ago carrying Marcel's folding loupe."],
                    "emotions": {
                        "surface_emotion": "warm_unburdened_steadiness",
                        "hidden_underlying_emotion": "quiet_gratitude_for_a_real_home_in_daylight",
                    },
                    "needs": ["Return Marcel's folding loupe clean and join Helena at 3:10 PM"],
                    "intentions": "Hand Marcel back his folding loupe with a grin and walk with Katarina to Bull Street.",
                    "internal_monologue": "One million two hundred thirty thousand wired clean into King Street Wharf, and Frau Steiner already back at her binding bench. Worth every mile.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Bright, grounded sovereign pride seeing Clarisse's missing 1791 foundry deeds finally home on Savannah wood.",
                    "whole_life_pressure": "Curious why Clarisse stitched an extra waxed parchment fold inside the back of the 1791 foundry deeds.",
                    "sensory_perceptions": {
                        "sight": "Camille laughing with Marcel and Raymond across the cedar table.",
                        "hearing": "Beatrice setting 3:10 PM on Bull Street.",
                        "touch_and_kinesthetics": "Beat 1 sapphire brooch warm at her collar.",
                        "smell": "Cedar, beeswax, cider.",
                        "taste": "Warm spiced apple.",
                    },
                    "triggered_memories": ["Standing on Whitaker Street two months ago discovering Clarisse's watermark for the first time."],
                    "emotions": {
                        "surface_emotion": "radiant_homecoming_pride",
                        "hidden_underlying_emotion": "keen_curiosity_about_what_clarisse_left_for_1712",
                    },
                    "needs": ["Put Clarisse's rescued 1791 foundry deeds under her Bull Street raking lamp at 3:10 PM"],
                    "intentions": "Walk back to Bull Street studio with Camille, Beatrice, Gabriel, and Katarina after cider.",
                    "internal_monologue": "I felt a double-thick linen fold inside Clarisse's rescued 1791 foundry deeds on the plane. Let us put it under my Bull Street raking lamp right next to Prague's 1712 seal.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_253_script},
        "player_handoff": {
            "active_dilemma": "Charleston's $1.23M Marine Safety Fund has cleared in full, and Beatrice Moreau now summons everyone to Helena's Bull Street studio at 3:10 PM to inspect Clarisse's rescued 1791 foundry deeds beside Ludvik Kral's 1712 Prague writ.",
            "prompt": "Step into Helena's sunlit Bull Street studio at 3:10 PM to examine both documents under her raking conservation lamp.",
        },
    }

    # =========================================================================
    # BEAT 254: Helena's Bull Street Studio - The Succession Clock Under Raking Light
    # =========================================================================
    move_254 = (
        "Advancing three hours and fifty-five minutes to Wednesday afternoon, January 20, 2027 at "
        "3:10 PM EST inside Helena's sunlit Bull Street art restoration studio smelling of pine "
        "varnish and lemon vervain, I stand openly beside Gabriel, Sovereign Eighth Peer Helena, "
        "Dr. Camille Bouchard-Dupre, and Magistrate Beatrice Moreau as Helena spreads Clarisse "
        "Bouchard's newly rescued 1791 Savannah foundry deeds right beside Ludvik Kral's black-"
        "and-silver 1712 Hradcany Founding-Charter Appeal beneath her raking lamp. Watching "
        "Helena slit the double-thick inner linen fold of Clarisse's 1791 deed, I ask straight "
        "what constitutional succession requirement our ancestor left us to answer Prague."
    )

    beat_254_script = (
        "INT. HELENA'S BULL STREET ART RESTORATION STUDIO - AFTERNOON (WEDNESDAY, JAN 20, 2027 - 3:10 PM EST)\n\n"
        "Low honey winter sunlight warms pine workbenches beside Beat 1's sapphire brooch, "
        "Clarisse's 1790 brass seal, and Adeline's bronze counter-seal. Helena eases a bone "
        "folder gently through the waxed double-fold of Clarisse's rescued 1791 foundry deeds, "
        "angling her raking lamp straight across crisp Latin calligraphy beside Prague's "
        "black-and-silver 1712 Hradcany writ. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s5_eighth_seat_perpetual_succession_covenant",
            75,
            {
                "name": "Clarisse Bouchard 1791 Perpetual Succession Ratification Covenant (30-Day Clock)",
                "activation_status": "active",
                "cooldown_or_timer_hours": 720.0,
                "condition": "Stitched inside Clarisse Bouchard's rescued 1791 Savannah foundry deeds lies the Perpetual Succession Clause answering Prague's 1712 Founding Charter: to prove Savannah's Sovereign Eighth Seat and New Orleans's 1842 Gulf Sanctuary Annex can legally outlive their living founders in perpetuity, Savannah and New Orleans must draft and ratify an open Public Custodianship Succession Charter within 30 days ahead of Prague's 60-day Hradcany High Conclave, testing whether an immortal advocate and mortal sovereign peers can build a sanctuary institution that survives forever without velvet masks or compulsion.",
                "exceptions": [
                    "Exception 1: Joint open ratification by Savannah's Eighth Chair, New Orleans's Gulf Sanctuary Annex, and Geneva's moderate bench binds Hradcany's High Conclave to recognize perpetual non-dynastic sanctuary succession.",
                    "Exception 2: Zero innocent mortals may be compelled across Georgia, Louisiana, Switzerland, or Prague; any coercion voids perpetual succession ratification immediately.",
                ],
                "hard_invariants": [
                    "Zero innocent mortals compelled across all 256+ beats",
                    "Bull Street 1790 Patent, Camille's 1842 Gulf Sanctuary Annex, and 18,000 oz public Bi-River Endowment remain permanently inviolate",
                    "Katarina Petrova and Gabriel stand openly under their sole true legal names with irrevocable European safe-conduct",
                ],
                "intensity_driver": "30_day_perpetual_succession_ratification_ahead_of_prague_1712_finale",
            },
            "Helena uncovered Season 5 Hook #2 inside Clarisse's rescued 1791 Savannah foundry deeds: the 30-day Perpetual Succession Ratification Covenant answering Prague's 1712 Founding-Charter Appeal",
            trigger_id="trg_s5_eighth_seat_perpetual_succession_covenant",
            targets=["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_beatrice_moreau"],
        )
        + "\n\nHELENA\n"
        "Clarisse saw Prague 1712 coming two hundred and thirty-six years ago, Beatrice! Read "
        "the hidden inner fold of her 1791 foundry deeds right beside Ludvik Kral's Hradcany "
        "appeal! Kral's sixty-day High Conclave claims any seat chartered after 1712 dies the "
        "day its mortal founders pass. Now read Clarisse's Perpetual Succession Clause: "
        "'Whenever Hradcany's Original 1712 Charter challenges post-1712 peerage, Savannah's "
        "Eighth Chair and its sister Gulf sanctuary must open a thirty-day Public Custodianship "
        "Succession Covenant, proving on High Conclave floor in Prague that open daylight craft "
        "outlives any single bloodline forever!'\n\n"
        "CAMILLE\n"
        "Thirty days to draft and seal our permanent Bi-River Succession Charter across Savannah "
        "and New Orleans, followed by Prague's sixty-day Final High Conclave inside Hradcany "
        "itself! Do you realize what that means, Helena? This is not another shipping fight or "
        "tax lien. This settles whether our sanctuaries still stand a hundred years after you "
        "and I are gone!\n\n"
        "BEATRICE\n"
        "And notice who sits in Vienna watching quietly while impeached Ludvik Kral files from "
        "Alpine iron: Alois Gruber! Neither of them can touch your 1790 Bull Street Patent, "
        "Camille's 1842 studio, your eighteen-thousand-ounce endowment, or Katarina and "
        "Gabriel's permanent European safe-conduct today. Instead, Season Five tests the "
        "permanence of everything you built across four seasons.\n\n"
        "GABRIEL\n"
        "Right back to Prague 1712 where five centuries of running started, Katarina, only this "
        "time we walk straight through Hradcany's front gate under our real names with zero "
        "border bars and a permanent charter worth leaving behind. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            25,
            {
                "location": "savannah_art_restoration_studio",
                "emotional": "radiant_homecoming_pride -> serene_constitutional_determination",
                "knowledge_gained": "clarisses_1791_foundry_deeds_contain_30_day_perpetual_succession_clause_answering_prague_1712",
            },
            "Helena closed both Season 5 folios under her iron paperweight to honor tonight and tomorrow's Forsyth balcony celebration first",
        )
        + "\n\nHELENA\n"
        "And just like December, Prague does NOT steal one hour of our homecoming! Both Season "
        "Five folders stay tucked neatly under my iron paperweight until Friday morning. Go home "
        "across your bolted brass sill tonight, you two; tomorrow at five-fifty sharp the whole "
        "Savannah and New Orleans family climbs your Forsyth steps for six o'clock bells!"
    )

    beat_254 = {
        "turn_metadata": {
            "beat_id": 254,
            "scene_title": "The Succession Clock Under Raking Light",
            "location_id": "savannah_art_restoration_studio",
            "in_world_timestamp": "2027-01-20T20:10:00Z",
            "in_world_day_label": "Wednesday, Jan 20, 2027 - 3:10 PM EST (2:10 PM CST)",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 55 minutes",
            "calendar_check": "Advances monotonically +3h55m from Beat 253 to Wed Jan 20, 2027 3:10 PM EST.",
            "why_cut_here": "Plants Season 5 Hook #2 (Clarisse's 30-day Perpetual Succession Ratification Covenant) organically inside the rescued 1791 foundry deeds, fusing directly with Ludvik Kral's 60-day 1712 Hradcany Appeal to launch the Final Season (Season 5, Chunks 19-22).",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena and Camille uncover Clarisse's 30-day Perpetual Succession Clause answering Prague 1712's 60-day High Conclave challenge.",
                    "what_if_they_fail": "Savannah's Eighth Chair and New Orleans's Gulf Sanctuary Annex remain mortal-lifetime exceptions rather than permanent perpetual institutions.",
                    "why_now": "First raking-light inspection of Clarisse's rescued 1791 foundry deeds beside Kral's Prague writ.",
                },
                "value_charge_flip": "legacy_horizon: temporary_victory -> permanent_institutional_test",
                "active_opposition_and_clock": "Both Season 5 Series Finale clocks now active: trg_s5_eighth_seat_perpetual_succession_covenant (30d / 720h) feeding into trg_s5_prague_1712_founding_charter_appeal (60d / 1440h).",
                "someone_behaves_badly": "None; crisp, visionary HBO season-finale reframing before the hearthlit curtain.",
            },
            "core_problem": "Four seasons of victory proved Katarina, Gabriel, Helena, and Camille can defend their sanctuaries today; Season 5 tests whether those sanctuaries can outlive them forever.",
            "pressure_and_dilemma": "Preserve tonight's earned homecoming peace while committing cleanly to the final Prague 1712 & Perpetual Succession reckoning.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s5_prague_1712_founding_charter_appeal",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "60-day Final High Conclave Appeal in Prague 1712.",
                },
                {
                    "trigger_id": "trg_s5_eighth_seat_perpetual_succession_covenant",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Newly planted 30-day Public Custodianship Succession Covenant discovered inside Clarisse's rescued 1791 foundry deeds, interlocking directly with Prague's 60-day appeal.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": ["Clarisse's rescued 1791 foundry deeds hold the 30-day Perpetual Succession Clause answering Prague 1712", "Both Season 5 folders stay tucked under her iron paperweight until Friday"],
                    "falsely_believes": ["They have two calm days before Prague's formal docket list arrives"],
                    "hides": ["Quiet emotional awe realizing her grandmother's craft can endure centuries beyond her own mortal span"],
                    "must_not_know": ["Which silent 1712 Prague founding elders signed beside Ludvik Kral"],
                },
                "npc_camille_bouchard": {
                    "knows": ["New Orleans's Gulf Sanctuary Annex co-ratifies the 30-day Perpetual Succession Covenant alongside Savannah"],
                    "falsely_believes": ["Her return flight Friday will let her draft Tulane's succession bylaws calmly"],
                    "hides": ["Fierce excitement at building something permanent alongside Helena, Katarina, and Gabriel"],
                    "must_not_know": ["Which Prague hardliners are already reviewing 1712's original charter vault"],
                },
            },
            "cause_and_effect": "Beat 253 brought Clarisse's rescued 1791 foundry deeds safely home -> Because Helena slits their hidden waxed linen fold under her Bull Street raking lamp -> Season 5's dual-clock Series Finale mission (30-day Perpetual Succession Covenant + 60-day Prague 1712 Hradcany High Conclave) locks cleanly into place.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Panic over the new 30-day deadline and cancel tomorrow's Forsyth porch celebration.",
                    "original_chosen_reaction": "Read Clarisse's 30-day Perpetual Succession Clause with luminous clarity, then firmly pin both Season 5 folders under her iron paperweight until Friday so homecoming stays sacred.",
                    "new_light_reframe": "Shows sovereign emotional maturity earned across four full seasons.",
                    "voice_fingerprint_check": "Steady, grounded Savannah restorer poise.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Profound sense of full-circle gravity realizing her five-century arc leads cleanly back to Prague 1712 not to escape, but to build permanence.",
                    "whole_life_pressure": "Setting work aside cleanly tonight to share Forsyth Square's hearth with Gabriel.",
                    "sensory_perceptions": {
                        "sight": "Clarisse's crisp 1791 Latin calligraphy glowing beneath Helena's raking lamp beside Beat 1's sapphire brooch.",
                        "hearing": "Camille and Helena speaking of a century beyond their own lifetimes without fear.",
                        "touch_and_kinesthetics": "Warm late-afternoon sun across her scarred left hand.",
                        "smell": "Pine varnish, beeswax, lemon vervain.",
                        "taste": "Warm herbal tea.",
                    },
                    "triggered_memories": ["Standing beneath this exact raking lamp in Beat 190 opening Rotterdam and Charleston's folders."],
                    "emotions": {
                        "surface_emotion": "serene_full_circle_resolve",
                        "hidden_underlying_emotion": "deep_unspoken_love_for_the_family_she_found_in_daylight",
                    },
                    "needs": ["Walk home across Forsyth Square's bolted brass sill beside Gabriel tonight"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet wonder seeing Katarina face the name Prague 1712 without a single survivalist flinch.",
                    "whole_life_pressure": "Getting her home past the iron gates before evening chill settles.",
                    "sensory_perceptions": {
                        "sight": "Both Season 5 folders resting steady beneath Helena's iron paperweight.",
                        "hearing": "Beatrice outlining how Alois Gruber watches from Vienna without touching Savannah's patents.",
                        "touch_and_kinesthetics": "Warm wooden rail under his elbow.",
                        "smell": "Walnut varnish and lemon vervain.",
                        "taste": "Crisp winter tea.",
                    },
                    "triggered_memories": ["Hearing Katarina confess Prague 1712 back in Season One before she burned her escape kit."],
                    "emotions": {
                        "surface_emotion": "calm_anchored_pride",
                        "hidden_underlying_emotion": "deep_devotion_heading_into_their_final_season_together",
                    },
                    "needs": ["Share one unhurried, borderless night home on Forsyth Square"],
                    "intentions": "Take Katarina's hand once Helena locks up and walk home together.",
                    "internal_monologue": "Prague 1712, the final ledger, and for the first time in five hundred years she does not look for a back door. Let us go home.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_254_script},
        "player_handoff": {
            "active_dilemma": "Both Season 5 Series Finale clocks sit pinned beneath Helena's paperweight until Friday, leaving tonight wholly yours back home above Forsyth Square's bolted brass sill.",
            "prompt": "Return home to Forsyth Square's hearthlit upstairs gallery with Gabriel for an unhurried, borderless night before tomorrow's twilight balcony curtain.",
        },
    }

    # =========================================================================
    # BEAT 255: Forsyth Square Upstairs Gallery - No Borders Left on Oak
    # =========================================================================
    move_255 = (
        "Advancing seven hours and twenty minutes to Wednesday night at 10:30 PM EST inside our "
        "warm hearthlit Forsyth Square upstairs gallery after stepping cleanly over Beat 64's "
        "bolted brass threshold screws and Camille's forged iron magnolia token downstairs, I lay "
        "our freshly stamped Permanent European and Atlantic Safe-Conduct Decree right beside "
        "Gabriel's closed Beat 1 silver pocket watch, our brass Forsyth house key, and the "
        "redeemed October 1919 New Orleans letter on oak. Turning into Gabriel's unhurried arms "
        "with zero border bars and zero masks left anywhere on earth, I guide his warm palms "
        "beneath my silk collar as slow kisses trace jaw, throat, collarbone, and parted lips "
        "across our permanent scars in quiet shared breath, before fading cleanly to black "
        "straight into golden Thursday morning at 8:10 AM EST over steaming chicory coffee."
    )

    beat_255_script = (
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (WEDNESDAY, JAN 20, 2027 - 10:30 PM EST)\n\n"
        "Oak firelight warms the Safe-Conduct Decree, closed silver watch, brass key, and 1919 "
        "letter as Gabriel eases wool past Katarina's healed right forearm and cups her cheek. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "forsyth_gallery",
                "emotional": "serene_full_circle_resolve -> radiant_borderless_homecoming_parity",
            },
            "Katarina shared earned, unarmored homecoming closeness beside Gabriel beneath Forsyth Square's hearthlight",
        )
        + "\n\nGABRIEL\n"
        "Look at that oak desk before the candle dips, Katarina: Charleston paid honest, "
        "Rotterdam and Antwerp answered in daylight, Article Six burned to ash on Lake Geneva's "
        "floor, and both of our real names stamped free across two continents.\n"
        "Leave Prague and Friday morning outside that bolted brass sill tonight, love. Come flush "
        "into my reach while the fire burns low. Let my lips move unhurried along your jaw and "
        "down the warm curve of your neck, kissing slow across the soft hollow above your "
        "collarbone while my palms glide warm down your waist, hips, and spine beneath dark "
        "silk. Easy over your knitted Beat One-Nineteen left ribs and your healed Bayou forearm; "
        "feel how quiet and steady your breath runs against my parted lips when not one border "
        "on earth divides us anymore.\n\n"
        "Katarina rests her scarred palm over his silver rib line as slow kisses deepen in firelight. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "forsyth_gallery",
                "emotional": "warm_unburdened_steadiness -> deeply_radiant_homecoming_devotion",
            },
            "Gabriel met Katarina in unhurried adult parity celebrating permanent safe-conduct home on Forsyth Square",
        )
        + "\n\nGABRIEL\n"
        "Zero masks, zero velvet alibis, zero European iron anywhere in our world, Katarina "
        "Petrova. Stay warm right here against me until Georgia winter morning fills the glass.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - MORNING (THURSDAY, JAN 21, 2027 - 8:10 AM EST)\n\n"
        "Thursday sun stripes two chicory mugs beside warm beignets as Helena's text chimes.\n\n"
        "GABRIEL\n"
        "Morning, love. Coffee is black, zero Swiss bells ringing before breakfast, and Helena "
        "just texted saying Marcel tuned the Bill Evans turntable, Frau Ingrid Steiner brought "
        "fresh Viennese apple strudel, and Camille is walking up our brick steps at five-thirty "
        "sharp before six o'clock twilight bells. No luggage under the boards, no forged ink in "
        "our coats, and every chair in that parlor filled by choice. Four seasons ago I would not "
        "even touch the glass you poured on that rail; tonight we open every shutter to winter "
        "air knowing neither continent holds a single lock against us. Drink slow in the sunlight "
        "beside me, Katarina; Prague waits calmly on Bull Street until tomorrow."
    )

    beat_255 = {
        "turn_metadata": {
            "beat_id": 255,
            "scene_title": "No Borders Left on Oak",
            "location_id": "forsyth_gallery",
            "in_world_timestamp": "2027-01-21T13:10:00Z",
            "in_world_day_label": "Thursday, Jan 21, 2027 - 8:10 AM EST (7:10 AM CST)",
        },
        "author_simulation": {
            "time_step_duration": "17 hours",
            "calendar_check": "Advances monotonically from Wed Jan 20 3:10 PM EST through 10:30 PM EST intimacy + crisp FADE OUT/IN to Thu Jan 21, 2027 8:10 AM EST.",
            "why_cut_here": "Delivers Season 4 Finale's second earned 50/50 non-graphic soft-erotic + crisp fade-to-black adult homecoming sequence beside Forsyth's hearth, fading cleanly into golden Thursday morning ahead of the Season 4 balcony curtain.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel celebrate permanent safe-conduct and unmasked adult parity back home before Savannah's twilight gathering.",
                    "what_if_they_fail": "None; earned emotional anchor cementing four seasons of transformation.",
                    "why_now": "First borderless night back home on Forsyth Square after Lake Geneva's verdict.",
                },
                "value_charge_flip": "belonging: earned -> permanently_anchored",
                "active_opposition_and_clock": "Both Season 5 clocks waiting quietly on Bull Street until Friday morning.",
                "someone_behaves_badly": "None; warm domestic stillness ahead of the Season 4 curtain.",
            },
            "core_problem": "Holding real domestic peace honestly without letting four seasons of victory turn hollow or complacent.",
            "pressure_and_dilemma": "Rest fully in unmasked daylight parity tonight before stepping onto Forsyth balcony for the Season 4 Finale curtain.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s5_prague_1712_founding_charter_appeal",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "60-day Prague 1712 Hradcany High Conclave clock ticking quietly under Helena's paperweight until Friday.",
                },
                {
                    "trigger_id": "trg_s5_eighth_seat_perpetual_succession_covenant",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_beatrice_moreau"],
                    "interaction_or_collision": "30-day Perpetual Succession Ratification Covenant ticking quietly under Helena's paperweight until Friday.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": ["Both permanent safe-conduct decrees are stamped clean", "Savannah and New Orleans gather at Forsyth parlor at 5:30 PM"],
                    "falsely_believes": ["Friday morning's succession draft will start gently"],
                    "hides": ["Quiet awe at how completely Katarina has built a life worth defending without a single mask"],
                    "must_not_know": ["What early dispatch Celeste is already pulling out of Geneva's 1712 Hradcany vault"],
                },
            },
            "cause_and_effect": "Beat 254 pinned both Season 5 folders neatly under Helena's paperweight -> Because Katarina and Gabriel return home across Forsyth's bolted brass sill free of every European border bar -> Earned domestic peace anchors them ahead of Beat 256's twilight Season 4 curtain.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Deliver a grand closing monologue summarizing the whole plot.",
                    "original_chosen_reaction": "Honor every quiet physical scar in firelight, then mention Camille's warm dawn beignets and Frau Ingrid's apple strudel over black morning coffee.",
                    "new_light_reframe": "Grounds five centuries of gothic drama in warm, lived-in human detail.",
                    "voice_fingerprint_check": "Unhurried, tactile Savannah warmth.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Complete, unarmored peace waking in Georgia morning sunlight beside Gabriel with zero border bars left anywhere on earth.",
                    "whole_life_pressure": "Welcoming Helena, Camille, Ingrid, and Savannah's whole circle at 5:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Morning sun gleaming across the Permanent Safe-Conduct Decree, solid brass house key, and steaming chicory cups.",
                        "hearing": "Helena's cheerful chime; winter birds outside Forsyth oaks.",
                        "touch_and_kinesthetics": "Warm porcelain against her Beat 59 scarred left palm.",
                        "smell": "Black chicory coffee and powdered sugar from Camille's warm beignets.",
                        "taste": "Rich chicory and sweet warm pastry.",
                    },
                    "triggered_memories": ["Waking in this exact upstairs gallery after Season One, Two, and Three without a suitcase under the boards."],
                    "emotions": {
                        "surface_emotion": "radiant_borderless_homecoming_parity",
                        "hidden_underlying_emotion": "quiet_courage_for_prague_1712_tomorrow",
                    },
                    "needs": ["Step onto Forsyth Square balcony at 5:50 PM beside Gabriel and Helena for six o'clock bells"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, sunlit contentment watching Katarina drink morning coffee without glancing once at a pocket watch.",
                    "whole_life_pressure": "Making sure rye glasses and hot spiced cider are ready before 5:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Sun stripes across rumpled linen and the open 1919 letter.",
                        "hearing": "Quiet Forsyth Square traffic far below.",
                        "touch_and_kinesthetics": "Warm mug in his fingers over his Beat 59 silver rib line.",
                        "smell": "Chicory and warm cinnamon.",
                        "taste": "Dark coffee.",
                    },
                    "triggered_memories": ["Pouring rye on Beat 1's balcony eleven weeks ago thinking she would vanish by midnight."],
                    "emotions": {
                        "surface_emotion": "deeply_radiant_homecoming_devotion",
                        "hidden_underlying_emotion": "quiet_readiness_to_stand_beside_her_in_prague",
                    },
                    "needs": ["Host their chosen circle warmly and raise a twilight glass on Forsyth balcony at 5:50 PM"],
                    "intentions": "Enjoy an unhurried Thursday morning beside Katarina before setting out the parlor lanterns.",
                    "internal_monologue": "Eleven weeks from a stolen sapphire brooch to a parlor full of free people and zero borders left on the map. Let six o'clock bells ring.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_255_script},
        "player_handoff": {
            "active_dilemma": "Golden Thursday afternoon gives way to winter twilight as Savannah and New Orleans gather inside your warm parlor ahead of six o'clock bells.",
            "prompt": "Step out onto Forsyth Square's candlelit iron balcony at 5:50 PM beside Gabriel and Sovereign Eighth Peer Helena to close Season Four under six twilight bells.",
        },
    }

    # =========================================================================
    # BEAT 256: Forsyth Square Townhouse Balcony - Six Bells Across Four Seasons
    # =========================================================================
    move_256 = (
        "Advancing nine hours and forty minutes to Thursday winter twilight, January 21, 2027 at "
        "5:50 PM EST as warm amber parlor lanterns and soft Bill Evans piano drift across Forsyth "
        "Square's damp brick flagstones, I step through the open French doors onto the exact iron "
        "balcony where Beat One began eleven weeks ago, leaving Beat 64's bolted brass threshold "
        "screws, Camille's forged iron magnolia token, and the two sealed Season Five Prague and "
        "Succession folios waiting quietly on the lamplit desk inside. Standing wholly unmasked "
        "under my sole true legal name, Katarina Petrova, with my Beat 59 left-palm, Beat 119 "
        "left-rib, and pale-pink Beat 182 right-forearm scars honest in lantern gold, I accept "
        "Gabriel's neat glass of rye beside Sovereign Eighth Peer Helena wearing her Beat 1 "
        "sapphire brooch as Savannah's church bells begin ringing six slow twilight strokes."
    )

    beat_256_script = (
        "EXT. FORSYTH SQUARE TOWNHOUSE BALCONY - WINTER TWILIGHT (THURSDAY, JAN 21, 2027 - 5:50 PM EST)\n\n"
        "Spanish moss hangs still above damp flagstones in amber lantern light. Inside open "
        "French doors, Bill Evans plays as Marcel, Margot, Frau Ingrid Steiner, Lukas, Arthur, "
        "Owen, Raymond, and Camille raise cider beside Beat 64's bolted brass sill, Camille's "
        "iron magnolia, and two sealed Season Five folios. "
        + sc(
            "W",
            "location",
            "forsyth_balcony",
            50,
            {
                "atmosphere": "candlelit_january_twilight_season_4_finale_curtain_poised_for_season_5_prague_1712",
            },
            "Forsyth Square's iron balcony closed Season 4 echoing Beats 1, 64, 128, and 192 with zero border bars and zero innocent mortals compelled across 256 beats",
        )
        + "\n\nHELENA\n"
        "Eleven weeks since you stepped onto this exact iron rail wearing my stolen sapphire "
        "brooch hoping a velvet alibi would outrun Europe one more night, Katarina. Look what "
        "daylight built across four seasons instead: my brooch sits clean on my collar, Clarisse's "
        "rescued 1791 foundry deeds rest on Savannah cedar, Camille's 1842 studio and all "
        "eighteen thousand ounces of Bi-River gold stand untouchable, Harriet Hollis's Charleston "
        "dockworkers got honest law without fake smiles, Celeste kept her Paris bank free while "
        "honoring her Vienna censure, and across two hundred and fifty-six beats not one innocent "
        "mortal paid for our survival with their free will.\n"
        "Let Prague 1712 and Clarisse's thirty-day Succession Covenant wait calmly on that desk "
        "until tomorrow morning; if Europe wants to test whether Savannah's Eighth Seat can "
        "outlive its founders forever, let them meet us in daylight.\n\n"
        "Savannah's church bells strike six across Forsyth Park. Gabriel clicks his Beat 1 "
        "silver watch shut on damp iron and touches neat rye softly against Katarina's glass. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "forsyth_balcony",
                "disguise_active": "none_standing_openly_as_katarina_petrova",
                "emotional": "radiant_borderless_homecoming_parity -> permanent_unmasked_sovereign_belonging_season_4_complete",
            },
            "Katarina Petrova closed Season 4 unmasked on Forsyth Balcony under permanent European safe-conduct ready for Season 5's Prague 1712 Series Finale",
        )
        + "\n\nGABRIEL\n"
        "Six o'clock over Forsyth Square, Katarina Petrova. On night one I left your rye "
        "untouched on cold stone thinking you were shopping out of other women's jewelry boxes "
        "for one more midnight exit; tonight Savannah, Vienna, New Orleans, Charleston, Rotterdam, "
        "Antwerp, and Lake Geneva stand answered under open sky with zero masks and zero border "
        "bars left anywhere on our names. Every single person laughing behind those glass doors "
        "walked up our steps wholly free. Only Prague 1712 waits beyond this winter horizon to "
        "finish the circle where five centuries began. Drink with us in the lantern light, love; "
        "every single bell across this square belongs to home.\n\n"
        "A crisp cypress breeze stirs the curtains beside the waiting Prague seals as the sixth "
        "bell fades across warm Savannah brick.\n\n"
        "FADE OUT."
    )

    beat_256 = {
        "turn_metadata": {
            "beat_id": 256,
            "scene_title": "Six Bells Across Four Seasons",
            "location_id": "forsyth_balcony",
            "in_world_timestamp": "2027-01-21T22:50:00Z",
            "in_world_day_label": "Thursday, Jan 21, 2027 - 5:50 PM EST (4:50 PM CST)",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 40 minutes",
            "calendar_check": "Advances monotonically +9h40m from Beat 255 to Thu Jan 21, 2027 5:50 PM EST.",
            "why_cut_here": "Closes Season 4 (Beat 256) with prestige-HBO symmetry directly echoing Beats 1, 64, 128, and 192 on Forsyth Square's candlelit iron balcony while leaving the two Season 5 Series Finale hooks poised quietly inside.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina, Gabriel, and Helena claim one full twilight curtain celebrating four seasons of unmasked daylight before Season 5's Prague 1712 Series Finale.",
                    "what_if_they_fail": "Curtain beat; stakes cleanly poised for Season 5 (Chunks 19-22, Beats 257-320).",
                    "why_now": "Six o'clock twilight bells across Forsyth Square closing Season 4.",
                },
                "value_charge_flip": "season_4_arc: complete -> poised_for_series_finale",
                "active_opposition_and_clock": "Two Season 5 Series Finale clocks active: trg_s5_eighth_seat_perpetual_succession_covenant (30d) & trg_s5_prague_1712_founding_charter_appeal (60d).",
                "someone_behaves_badly": "None; luminous prestige-drama season curtain.",
            },
            "core_problem": "Closing Season 4 with full emotional grandeur while honoring every permanent scar, cost, and invariant leading into the fifth and final season.",
            "pressure_and_dilemma": "Everything built across Savannah, Vienna, New Orleans, Charleston, Rotterdam, Antwerp, and Lake Geneva now faces its final constitutional test in Prague 1712.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s5_prague_1712_founding_charter_appeal",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "60-day Prague 1712 Founding-Charter Appeal poised for Season 5 (Chunks 19-22, Beats 257-320).",
                },
                {
                    "trigger_id": "trg_s5_eighth_seat_perpetual_succession_covenant",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_beatrice_moreau"],
                    "interaction_or_collision": "30-day Clarisse Bouchard Perpetual Succession Ratification Covenant poised for Season 5 (Chunks 19-22, Beats 257-320).",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": ["All four seasons of sanctuaries, endowments, and Charleston justice stand clean", "Season 5's 30-day Succession Covenant and 60-day Prague 1712 Appeal begin tomorrow"],
                    "falsely_believes": ["They have a quiet evening before European wires start humming Friday"],
                    "hides": ["Quiet, unshakeable pride standing beside Katarina and Gabriel as true family"],
                    "must_not_know": ["What early Hradcany registry parchment Celeste will wire at sunrise Friday"],
                },
                "npc_gabriel": {
                    "knows": ["Beat 1's stolen brooch, 1919 New Orleans, 1986 Charleston, and 1791 Article Six are all answered in full daylight", "Only Prague 1712 remains to close the circle"],
                    "falsely_believes": ["Tonight belongs wholly to Forsyth Square and Bill Evans"],
                    "hides": ["Deep, steady devotion looking ahead to building a permanent future beyond 1712"],
                    "must_not_know": ["Which 1712 founding elders backed Ludvik Kral's Alpine appeal"],
                },
            },
            "cause_and_effect": "Beat 255 anchored Katarina and Gabriel in borderless homecoming -> Because Savannah and New Orleans gather free behind Beat 64's bolted brass sill while six twilight bells ring -> Season 4 closes in prestige-HBO symmetry launching Season 5 (the Final Season, Chunks 19-22).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Declare every danger over forever with sentimental perfection.",
                    "original_chosen_reaction": "Click Beat 1's silver watch shut on damp iron, name every city honestly, and acknowledge Prague 1712 waiting beyond the winter horizon while claiming tonight's six bells for home.",
                    "new_light_reframe": "Mirrors Beats 1, 64, 128, and 192 with earned cumulative resonance across 256 beats.",
                    "voice_fingerprint_check": "Measured, poetic, unshowy Savannah baritone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, luminous stillness holding neat rye beside Gabriel and Helena on Beat 1's exact balcony with zero disguises and zero innocent mortals compelled across 256 beats.",
                    "whole_life_pressure": "Tomorrow morning begins Season 5's 30-day Perpetual Succession Charter and 60-day Prague 1712 Series Finale.",
                    "sensory_perceptions": {
                        "sight": "Amber lantern glow over damp flagstones, Helena's sapphire brooch on her collar, Bill Evans swaying parlor shadows.",
                        "hearing": "Six slow twilight church bells fading across Forsyth Park above warm uncompelled laughter inside.",
                        "touch_and_kinesthetics": "Cold crystal rim against her Beat 59 scarred left palm; crisp January breeze on her cheek.",
                        "smell": "Cypress, rain-washed brick, spiced cider, warm rye.",
                        "taste": "Smooth neat rye.",
                    },
                    "triggered_memories": ["Stepping onto this exact iron balcony in Beat 1 wearing Helena's stolen brooch eleven weeks ago."],
                    "emotions": {
                        "surface_emotion": "permanent_unmasked_sovereign_belonging_season_4_complete",
                        "hidden_underlying_emotion": "quiet_courage_ready_for_prague_1712_series_finale",
                    },
                    "needs": ["Savor the sixth twilight bell beside Gabriel and Helena before Season 5 begins"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Full, serene recognition watching Katarina stand unmasked on Beat 1's balcony completely free.",
                    "whole_life_pressure": "Ready to walk into Prague 1712 beside her whenever sunrise calls.",
                    "sensory_perceptions": {
                        "sight": "Lantern gold glinting off his closed Beat 1 silver pocket watch and Katarina's scarred palm.",
                        "hearing": "The sixth twilight bell dying clean across warm brick.",
                        "touch_and_kinesthetics": "Crystal touching crystal in crisp evening air.",
                        "smell": "Cypress, rye, woodsmoke.",
                        "taste": "Clean rye warmth.",
                    },
                    "triggered_memories": ["Leaving her glass untouched on this exact rail in Beat 1."],
                    "emotions": {
                        "surface_emotion": "anchored_unmasked_devotion",
                        "hidden_underlying_emotion": "fierce_readiness_for_the_final_season_in_prague",
                    },
                    "needs": ["Hold this twilight moment clean before opening Prague tomorrow"],
                    "intentions": "Clink glasses with Katarina and Helena and step back inside toward Bill Evans and friends.",
                    "internal_monologue": "Four seasons, seven cities, zero masks left. Whatever Prague 1712 throws at us next, we meet it from home.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Steady sovereign warmth seeing Savannah and New Orleans laughing together inside a warm room.",
                    "whole_life_pressure": "Drafting Clarisse's Perpetual Succession Charter with Camille and Beatrice starting tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Camille and Frau Ingrid Steiner laughing inside the lamplit parlor beside Marcel and Margot.",
                        "hearing": "Savannah's six twilight strokes blending with Bill Evans piano.",
                        "touch_and_kinesthetics": "Cool damp iron rail beside her sapphire brooch.",
                        "smell": "Cypress mist and spiced apple cider.",
                        "taste": "Warm cider.",
                    },
                    "triggered_memories": ["Standing on this balcony in Beats 64, 128, and 192 measuring how far daylight carried them."],
                    "emotions": {
                        "surface_emotion": "serene_sovereign_pride",
                        "hidden_underlying_emotion": "deep_determination_to_make_savannahs_eighth_seat_permanent",
                    },
                    "needs": ["Toast four honest seasons before opening the final Prague chapter tomorrow"],
                    "intentions": "Raise her glass beside Katarina and Gabriel as the sixth bell fades.",
                    "internal_monologue": "Two hundred and fifty-six beats without bending one innocent neighbor's mind. Prague 1712 is about to meet something Europe has never seen.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_256_script},
        "player_handoff": {
            "active_dilemma": "Season 4 closes on Forsyth Square's winter balcony with all 6 Season 4 triggers retired cleanly, permanent European safe-conduct won, Charleston's Marine Safety Fund paid in full, and two Season 5 Series Finale clocks waiting inside.",
            "prompt": "Season 4 Finale Complete (256 Cumulative Beats)! Open Season 5 (Chunks 19-22, Beats 257-320) to ratify Clarisse's 30-day Perpetual Succession Covenant and answer Ludvik Kral's 60-day Prague 1712 Hradcany Founding-Charter Final High Conclave Appeal.",
        },
    }

    return [
        (move_253, beat_253),
        (move_254, beat_254),
        (move_255, beat_255),
        (move_256, beat_256),
    ]


def build_chunk_18_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        _build_beats_241_to_244()
        + _build_beats_245_to_248()
        + _build_beats_249_to_252()
        + _build_beats_253_to_256()
    )


def _append_custom_chunk18_qa(
    out_jsonl: Path,
    preserved_prior_curated: list[dict[str, Any]],
) -> int:
    """Append curated multi-hop Beat 1->256 Season 4 Finale QA items while preserving prior curated items."""
    existing: list[dict[str, Any]] = []
    if out_jsonl.exists():
        for ln in out_jsonl.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                existing.append(json.loads(ln))
    seen_questions = {row.get("question", "") for row in existing}
    next_id = len(existing) + 1

    custom_chunk18_items = [
        {
            "category": "season_4_finale_escort_and_alpine_swing_houses_beats_241_244",
            "target_entity": "obj_1791_deschelde_chest_contents",
            "evidence_beats": [204, 236, 238, 240, 241, 243, 244],
            "question": (
                "How did Katarina protect Chest #ANT-1791-07's neutral triple-seal transit from "
                "Konrad Weiss and Sebastian Rochefort in Geneva without violence or mortal compulsion, "
                "and what proof broke Rotterdam's North Sea monopoly pitch before Alpine swing houses "
                "Frau Verena von Hallwyl (Zurich) and Ratsherr Jakob Moser (Bern)?"
            ),
            "ground_truth": {
                "daylight_swiss_escort_protocol": "After spotting Konrad Weiss timing Geneva Cornavin's diplomatic freight siding in Beat 241, Katarina proposed routing Chest #ANT-1791-07 through Geneva's sunlit public Cantonal Customs Freight Hall under live cameras. In Beat 243, when Rochefort and Weiss served a 36-hour Basel Circular Nine quarantine delay writ, Katarina invoked Swiss Federal Transit Transparency Article Four alongside wholly uncompelled Pieter De Vries so 100% uncompelled Swiss Customs Chief Reto Baumann verified all three unbroken wax seals live, rejected the Basel writ for lack of probable cause, and transferred Chest #ANT-1791-07 safely into Lake Geneva High Seat Vault.",
                "alpine_swing_house_counter": "In Beat 244 at Quai du Mont-Blanc Conservatory, Gruber and Van Dijk offered Zurich and Bern a 30-year Rhine-Maas tariff discount. Without compelling either Alpine peer, Katarina and censured Celeste laid Commissioner Eleanor Rutledge's certified Charleston Folio 19 marine-fraud transcript ($410,000 double-collection by Rotterdam's Maas Exchange plus Harriet Hollis tearing Van Dijk's $140,000 hush-money waiver in half) across the marble, pivoting Hallwyl and Moser toward Open Multi-Port Atlantic-North Sea Parity contingent on flawless physical mating of all three 1791 brass corners Tuesday noon.",
            },
        },
        {
            "category": "season_4_finale_brenner_hydrostatic_collision_and_triport_mating_beats_246_250",
            "target_entity": "trg_s4_brenner_triport_alloy_echo",
            "evidence_beats": [96, 163, 230, 236, 240, 246, 247, 249, 250],
            "question": (
                "Trace Director Alois Gruber's Monday metallurgical alloy ambush naming High Seat "
                "Assayer Meister Kaspar Brenner, how Katarina honored Beat 163's open-cards oath "
                "before planting trg_s4_brenner_triport_alloy_echo, and how Exception One, Exception "
                "Two, and physical mating of all three brass corners resolved at High Noon Tue Jan 19."
            ),
            "ground_truth": {
                "alloy_challenge_and_open_cards": "In Beats 245-246, Gruber invoked 275-year-old culpable immortal High Seat Assayer Meister Kaspar Brenner (holding a silent 1894 Haus Bruckner Zurich pension) to disqualify Savannah's Corner 1 by eye as post-1850 recast. Honoring Beat 163's open-cards oath in Beat 247, Katarina wrote the Exception Two release card ('Savannah, Delfshaven, Berth Seven, Equal Weight') and handed it to Helena and Camille first, then confronted Brenner strictly alone on deserted Old Mint Wharf (Gabriel guaranteeing zero Swiss mortals within four blocks) to plant trg_s4_brenner_triport_alloy_echo on his 1752 Basel Mint motto ('True Brass Answers Only to Fire and Weight').",
                "high_noon_collision_and_mating": "At 12:00 PM CET Tue Jan 19 (Beat 250), Brenner's trigger fired live: he weighed all three corners in distilled water proving exact pre-industrial 8.44 g/cm^3 specific gravity and confessed Gruber's 1894 retainer. Gruber and Van Dijk slammed down the 1752 Imperial Mint Master's Seal + 1791 Rotterdam Alloy Variance Writ tripping Exception One, freezing Brenner. Helena, uncompelled Camille, and uncompelled Frau Ingrid Steiner laid Marcel's Beat 96 German-silver dividers and Ingrid's 1790 Whitaker spine rubbing beside the brass and spoke Exception Two aloud, dissolving trg_s4_brenner_triport_alloy_echo cleanly to expired, then mated Corner 1 (Savannah) + Corner 2 (New Orleans/Delfshaven) + Corner 3 (Antwerp) dead flush inside Chest #ANT-1791-07's recessed triangular brass mortise under Henrik Lindholm's impartial loupe.",
            },
        },
        {
            "category": "season_4_finale_all_six_triggers_retired_beat_251",
            "target_entity": "trg_s4_triport_1791_charleston_restitution_convergence",
            "evidence_beats": [120, 188, 204, 207, 223, 236, 239, 251],
            "question": (
                "List all six active Season 4 triggers retired cleanly to expired at Beat 251 (Tue "
                "Jan 19, 2027 12:18 PM CET) and summarize every binding term of Lake Geneva's 6-to-2 "
                "Season 4 Finale verdict."
            ),
            "ground_truth": {
                "six_triggers_expired": [
                    "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "trg_s4_charleston_1986_harbor_reckoning",
                    "trg_s4_rotterdam_general_average_escrow_lock",
                    "trg_s4_deschelde_1791_appellate_seat_lock",
                    "trg_s4_antwerp_1791_safe_conduct_bond_escrow",
                    "trg_s4_triport_1791_charleston_restitution_convergence",
                ],
                "binding_verdict_terms": "By 6-to-2 High Seat majority (Zurich and Bern concurring with House Sternberg and Savannah): (1) Article Six is permanently extinguished, granting Katarina Petrova and Gabriel irrevocable European and Atlantic safe-conduct and vesting Clarisse's rescued 1791 Savannah foundry deeds in Savannah's Eighth Chair; (2) Vienna-Rotterdam's Joint North Sea Appellate Seat dies permanently, replaced by Open Multi-Port Atlantic-North Sea Parity; (3) all 1790-1791 De Maas and De Schelde liens expire forever while Bull Street 1790 Patent, Camille's 1842 Gulf Sanctuary Annex, all 18,000 oz Bi-River Public Endowment bullion, and Celeste's freed 1919 Paris bank stay inviolate (with Celeste's Beat 120 censure intact); and (4) Rotterdam's Maas Exchange wires $1,230,000 statutory treble 1986 marine-fraud restitution off Folio 19 directly into Harriet Hollis's Charleston Dockworkers' Marine Safety Fund under Commissioner Eleanor Rutledge (confirmed cleared in Beat 253).",
            },
        },
        {
            "category": "season_4_finale_permanent_costs_dignity_and_invariants_beat_256",
            "target_entity": "npc_celeste",
            "evidence_beats": [59, 119, 120, 182, 200, 229, 238, 251, 252, 256],
            "question": (
                "Verify every permanent cost, character boundary, and hard invariant preserved "
                "through Beat 256 (Season 4 Finale Curtain), including zero mortal compulsion, "
                "Celeste's Beat 120 censure, Harriet Hollis's independence, Pieter De Vries's "
                "distance, Alois Gruber's strategic retreat, and all physical scars."
            ),
            "ground_truth": {
                "zero_mortal_compulsion_256_beats": "Zero innocent mortals were compelled across all 256 cumulative beats (including Swiss Customs Chief Reto Baumann, Harriet Hollis, Commissioner Eleanor Rutledge, Frau Ingrid Steiner, Mevrouw Lieve Peeters, Mevrouw Annelies Verhoeven, Helena, Camille Bouchard-Dupre, Maître Simone Broussard, Marcel, Dr. Margot Beauchamp, Arthur Pendelton, Owen Gallagher, Raymond Cleary, Lukas Steiner, and Beatrice Moreau). Only culpable 275-year-old immortal Kaspar Brenner was targeted in Chunk 18 (Beat 247) and dissolved cleanly via Exception Two (Beat 250).",
                "character_dignity_and_permanent_costs": "Celeste explicitly refused early remission of her Beat 120 Two-Year Enforcement Censure in Beat 252 so her signed integrity remains intact; Harriet Hollis accepted the $1,230,000 Charleston Dockworkers' Marine Safety Fund while telling Katarina 'we are square on the books, not friends' (Beat 251); uncompelled Pieter De Vries returned Corner 3 to Felixpakhuis while maintaining frosty Flemish distance (Beat 252); Director Alois Gruber signed Open Multi-Port Parity in dignified strategic retreat without cartoonish collapse (Beat 251); Katarina's Beat 59 left-palm, Beat 119 left-rib, and pale-pink Beat 182 right-forearm scars and Gabriel's Beat 59 silver rib scar remain honored.",
            },
        },
        {
            "category": "season_4_finale_intimacy_and_forsyth_curtain_symmetry_beats_1_64_128_192_256",
            "target_entity": "pc_katarina",
            "evidence_beats": [1, 64, 128, 192, 245, 255, 256],
            "question": (
                "Audit Season 4 Finale's two earned consensual adult intimacy beats (Beats 245 and "
                "255) and explain how Beat 256's Forsyth Square Balcony curtain echoes Beats 1, 64, "
                "128, and 192 across eleven in-world weeks."
            ),
            "ground_truth": {
                "intimacy_pacing": "Beat 245 (Sun Jan 17 night in Lake Geneva Old Town parlor before Helena, Camille, and Ingrid's touchdown -> FADE OUT/IN -> Mon Jan 18 morning Gruber alloy motion) and Beat 255 (Wed Jan 20 night back home in Forsyth upstairs gallery beside the freshly stamped Permanent European Safe-Conduct Decree -> FADE OUT/IN -> Thu Jan 21 golden morning over chicory coffee and Camille's dawn beignets) maintain 50% non-graphic soft-erotic adult prose and 50% crisp HBO fade-to-black.",
                "five_curtain_symmetry": "Beat 256 (Thu Jan 21, 2027 5:50 PM EST) mirrors Beats 1, 64, 128, and 192 on Forsyth Square's candlelit iron balcony above damp brick: Bill Evans plays inside while Savannah and New Orleans's completely uncompelled circle (including Frau Ingrid Steiner and Camille Bouchard-Dupre) raise cider mugs beside Beat 64's bolted brass sill and Camille's iron magnolia token; Helena wears her own Beat 1 sapphire brooch; Gabriel clicks his Beat 1 silver pocket watch shut on the rail and pours neat rye for Katarina under her sole true legal name as six twilight bells strike across Forsyth Park.",
            },
        },
        {
            "category": "season_5_series_finale_dual_hooks_beats_252_254",
            "target_entity": "trg_s5_prague_1712_founding_charter_appeal",
            "evidence_beats": [57, 60, 119, 251, 252, 254, 256],
            "question": (
                "Identify the exact two Season 5 (Final Season, Chunks 19-22, Beats 257-320) hooks "
                "planted in Beats 252 and 254 and explain how they interlock to test everything built "
                "across Seasons 1 through 4."
            ),
            "ground_truth": {
                "hook_1_prague_1712_appeal": "trg_s5_prague_1712_founding_charter_appeal (planted Beat 252, 60-day / 1440h clock): Impeached Ludvik Kral from deep Alpine custody, backed by Europe's silent 1712 hardline founding elders and quietly observed by Alois Gruber, invoked Prague's Original 1712 Hradcany Founding Charter on a Final High Conclave Appeal challenging whether ANY peer seat created after 1712 (Savannah's 1790 Eighth Chair and New Orleans's 1842 Gulf Sanctuary Annex) holds lawful perpetual succession once its mortal founders pass.",
                "hook_2_perpetual_succession_covenant": "trg_s5_eighth_seat_perpetual_succession_covenant (planted Beat 254, 30-day / 720h clock): Beneath Helena's Bull Street raking lamp, Clarisse Bouchard's rescued 1791 Savannah foundry deeds reveal a hidden Perpetual Succession Clause requiring Savannah and New Orleans to draft and ratify an open Public Custodianship Succession Charter within 30 days ahead of Prague's 60-day High Conclave, proving whether open daylight craft can legally outlive its founders forever with zero innocent mortals compelled.",
            },
        },
    ]

    for row in preserved_prior_curated + custom_chunk18_items:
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


def _write_chunk_19_handoff(engine: RPGStateEngine, out_path: Path) -> Path:
    """Emit chunk_19_handoff.md launching Season 5 (THE FINAL SEASON, Chunks 19-22, Beats 257-320)
    with a crisp Season 4 Complete Ledger and deterministic Beat 256 folded state."""
    generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=19,
        beats_per_chunk=16,
        out_path=out_path,
    )
    base_md = out_path.read_text(encoding="utf-8")
    season5_banner = """# Season 5 (FINAL SEASON) Launchpad Handoff Brief - *Magnolia Vault: The Velvet Alibi* (Chunk 19, Beats 257-272)

## Season 4 Complete Ledger (Beats 193-256 Settled - 256 Cumulative Beats!)
- **What Just Happened in the Season 4 Finale (Sat Jan 16, 2027 7:10 PM CET -> Thu Jan 21, 2027 5:50 PM EST):**
  - **Geneva Rail Protocol & Alpine Swing-House Counterplay (Beats 241-244):** Arriving at Geneva Cornavin carrying Antwerp's municipal-loan Corner 3 die (1791 Berth Seven brass corner die) and spotting Vienna courier **Konrad Weiss** timing the diplomatic siding (Beat 241), Katarina routed **Chest `#ANT-1791-07`** into Geneva's sunlit public **Cantonal Customs Freight Hall** after locking the transatlantic charter wire with Savannah and New Orleans (Beat 242). On Sunday morning, when **Weiss** and **censured Sebastian Rochefort** tried stalling Chest `#ANT-1791-07` with a 36-hour Basel Circular Nine quarantine writ, Katarina invoked **Swiss Federal Transit Transparency Article Four** beside **wholly uncompelled Pieter De Vries** so **100% uncompelled Swiss Customs Chief Herr Reto Baumann** verified all three unbroken wax seals live on camera, rejected the Basel writ, and vaulted Chest `#ANT-1791-07` inside Geneva High Seat Vault cleanly with zero violence and zero compulsion (Beat 243). That afternoon at Quai du Mont-Blanc Conservatory, Katarina and **censured Celeste** countered **Alois Gruber** and **Willem van Dijk's** 30-year Rhine-Maas tariff pitch by laying **Commissioner Eleanor Rutledge's** certified Charleston Folio 19 marine-fraud transcript before Alpine swing peers **Frau Verena von Hallwyl (Zurich)** and **Ratsherr Jakob Moser (Bern)**, pivoting both Swiss houses toward **Open Multi-Port Atlantic-North Sea Parity** contingent on flawless physical mating of all three 1791 brass corners Tuesday noon (Beat 244).
  - **Transatlantic Reunion & Meister Kaspar Brenner's Alloy Trap (Beats 245-248):** Following an earned unmasked Alpine night fading into Monday's news that **Helena, Camille, and Frau Ingrid Steiner** landed cleanly at Cointrin carrying Corners 1 & 2 while Gruber filed an **Emergency Metallurgical Alloy Challenge** naming High Seat Assayer **Meister Kaspar Brenner** (Beat 245), Celeste exposed Brenner as a culpable 275-year-old immortal on Haus Bruckner's silent 1894 Zurich pension while Camille prepared hydrostatic specific-gravity proof (Beat 246). Honoring **Beat 163's open-cards oath** by placing the written Exception Two card (*"Savannah, Delfshaven, Berth Seven, Equal Weight"*) straight into Helena's and Camille's hands first, Katarina confronted Brenner strictly alone on deserted Old Mint Wharf (Gabriel securing zero Swiss mortals within four blocks) to plant **`trg_s4_brenner_triport_alloy_echo`** on his 1752 Basel Mint motto (*"True Brass Answers Only to Fire and Weight"*), learning Gruber had already loaded both Exception One seals (Beat 247). That evening, four cities synchronized live with **unbought Harriet Hollis** confirming her 5:30 AM Charleston feed strictly for King Street dockworkers without granting Katarina easy absolution, while Gruber passed calmly beneath snowy arches hinting at Europe's oldest **1712 Founding Charter** (Beat 248).
  - **Tuesday Jan 19 High Noon Grand Finale & All 6 Season 4 Triggers Retired (Beats 249-252):** At 11:48 AM CET inside Lake Geneva's High Seat Chamber, **Henrik Lindholm** broke the neutral triple seals on Chest `#ANT-1791-07` exposing the recessed triangular brass mortise before Gruber and Van Dijk urged Brenner to disqualify Corner 1 by eye (Beat 249). At High Noon, `trg_s4_brenner_triport_alloy_echo` fired live forcing Brenner to verify exact `8.44 g/cm^3` hydrostatic alloy density across all three corners and expose Gruber's 1894 retainer; when Gruber and Van Dijk slammed down Exception One, **Helena, Camille, and Frau Ingrid Steiner** spoke Exception Two beside Marcel's dividers and Ingrid's 1790 spine rubbing (**dissolving Brenner cleanly to `expired`**) and mated **Corner 1 (Savannah) + Corner 2 (New Orleans/Delfshaven) + Corner 3 (Antwerp)** dead flush into Chest `#ANT-1791-07`'s recessed triangular brass mortise under Lindholm's impartial loupe (Beat 250)! At 12:18 PM CET, by **6-to-2 majority** (Zurich & Bern concurring with Sternberg & Savannah), **ALL 6 ACTIVE SEASON 4 TRIGGERS RETIRED CLEANLY TO `expired`**: Article Six died permanently (locking **irrevocable European & Atlantic safe-conduct** for Katarina & Gabriel + vesting Clarisse's rescued 1791 Savannah foundry deeds in Savannah's Eighth Chair); Vienna-Rotterdam's Joint Appellate Seat died permanently in favor of **Open Multi-Port Atlantic-North Sea Parity**; all 1790-1791 *De Maas* & *De Schelde* liens expired; and Rotterdam's Maas Exchange was ordered to wire **`$1,230,000` statutory treble 1986 marine-fraud restitution** straight into **Harriet Hollis's Charleston Dockworkers' Marine Safety Fund** under Commissioner Rutledge, while Harriet remained proudly independent (*"We are square on the books, not friends"*) and **Alois Gruber** executed a dignified, still-formidable strategic retreat (Beat 251). In the sunlit courtyard, **Pieter De Vries** accepted Antwerp's Corner 3 die back with cool Flemish distance, **Celeste** flatly refused early remission of her **Beat 120 Two-Year Enforcement Censure**, and **Henrik Lindholm** served **Season 5 Hook #1 (`trg_s5_prague_1712_founding_charter_appeal`)**: impeached **Ludvik Kral's 60-day Final 1712 Hradcany Founding-Charter High Conclave Appeal** (Beat 252).
  - **Savannah Homecoming, Season 5 Hook #2 & Forsyth Balcony Curtain (Beats 253-256):** Back at Whitaker Maritime Archive, **Arthur Pendelton** confirmed Rotterdam's `$1,230,000` wire cleared cleanly into Harriet Hollis's Charleston Marine Safety Fund, **Marcel** pocketed his undamaged dividers, and **Frau Ingrid Steiner** returned to her 1790 restoration bench beside Margot and Lukas (Beat 253). Beneath Helena's Bull Street raking lamp, **Clarisse's rescued 1791 Savannah foundry deeds** yielded **Season 5 Hook #2 (`trg_s5_eighth_seat_perpetual_succession_covenant`)**: a **30-day Public Custodianship Succession Covenant** answering Prague's 1712 challenge to prove Savannah's Eighth Seat and New Orleans's Gulf Sanctuary Annex can legally outlive their founders forever (Beat 254). After an earned, borderless hearthlit night in Forsyth upstairs gallery fading into golden morning (Beat 255), Season 4 closed on **Forsyth Square's candlelit iron balcony** echoing Beats 1, 64, 128, and 192 under **six twilight bells** (Beat 256)!

## Active Season 5 (FINAL SEASON!) Triggers Entering Chunk 19 (Beat 257+)
1. **`trg_s5_eighth_seat_perpetual_succession_covenant` (30-Day / 720h Clock):** Clarisse Bouchard's hidden 1791 Perpetual Succession Clause requiring Savannah's Eighth Chair and New Orleans's Gulf Sanctuary Annex to draft and ratify an open Public Custodianship Succession Charter within 30 days ahead of Prague's High Conclave, proving open daylight craft can outlive living mortal founders in perpetuity without velvet masks or compulsion.
2. **`trg_s5_prague_1712_founding_charter_appeal` (60-Day / 1440h Clock):** Impeached Ludvik Kral's Final High Conclave Appeal from deep Alpine custody (backed by Europe's silent 1712 hardline founding elders and quietly observed by Alois Gruber) invoking Prague's Original 1712 Hradcany Founding Charter to challenge perpetual succession for all post-1712 sovereign peer seats.
3. *(ALL 6 Season 4 triggers + `trg_s4_brenner_triport_alloy_echo` retired cleanly to `expired` in Beats 250-251!)*

## Permanent Costs, Scars & Hard Invariants Entering Season 5 (Beat 257+)
- **Zero innocent mortals compelled across all 256 beats** (Reto Baumann, Harriet Hollis, Eleanor Rutledge, Frau Ingrid Steiner, Mevrouw Lieve Peeters, Mevrouw Annelies Verhoeven, Helena, Camille Bouchard-Dupre, Maître Simone Broussard, Marcel, Dr. Margot Beauchamp, Arthur Pendelton, Owen Gallagher, Raymond Cleary, Lukas Steiner, and Beatrice Moreau remain 100% uncompelled; Kaspar Brenner, Cornelis Vermeulen, Hendrikus de Groot, and Pieter De Vries all freed cleanly).
- **Katarina Petrova & Gabriel:** Standing openly under their sole true legal names with **irrevocable European & Atlantic safe-conduct** (Article Six permanently extinguished; Beat 23 Austrian customs bar vacated); Katarina carries Beat 59 left-palm, Beat 119 left-rib, and pale-pink Beat 182 right-forearm scars; Gabriel carries Beat 59 silver rib scar.
- **Celeste de Montclair:** 1919 Paris Merchant Bank permanently unencumbered and free; **Beat 120 Two-Year Enforcement Censure stays scrupulously intact** (she explicitly refused early pardon in Beat 252).
- **All Three Sanctuaries & Endowments Permanently Inviolate:** Helena's 1790 Bull Street Patent, Camille's 1842 Gulf Sanctuary Annex, all 18,000 oz Bi-River Public Preservation Endowment bullion, AND Harriet Hollis's `$1,230,000` Charleston Dockworkers' Marine Safety Fund (with Harriet proudly cool and independent).

---

"""
    out_path.write_text(season5_banner + base_md, encoding="utf-8")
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
    if engine.beat_count != 240:
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_17.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 240, (
        f"Expected Chunk 17 checkpoint at beat_count == 240, got beat_count == {engine.beat_count}."
    )

    # Preserve existing curated non-auto Season 1-4 Act III QA items before export refreshes auto items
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

    beats = build_chunk_18_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 18 (Beats 241-256), got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_summaries: list[dict[str, Any]] = []
    chunk_18_records: list[dict[str, Any]] = []

    for offset, (player_move, beat_json) in enumerate(beats, start=241):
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
        chunk_18_records.append(rec)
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

    # Write chunk_18_beats.jsonl explicitly alongside cumulative beats.jsonl
    chunk_18_jsonl = OUT_DIR / "chunk_18_beats.jsonl"
    with chunk_18_jsonl.open("w", encoding="utf-8") as f:
        for rec in chunk_18_records:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    # Append crisp ~150-word Season 4 Finale chronicle summary for Chunk 18 (Beats 241-256)
    engine.arc_summaries.append({
        "chunk": 18,
        "beat_range": "241-256",
        "in_world_span": "2027-01-16T18:10:00Z -> 2027-01-21T22:50:00Z",
        "summary": (
            "Racing into snowy Lake Geneva carrying Antwerp's Corner Three brass die, Katarina "
            "routed Chest #ANT-1791-07 through Geneva's sunlit public Cantonal Customs Hall where "
            "uncompelled Chief Inspector Reto Baumann and uncompelled Pieter De Vries defeated "
            "Konrad Weiss and Sebastian Rochefort's Basel quarantine writ cleanly in daylight, "
            "while Charleston's Folio 19 marine-fraud transcript pivoted Alpine swing peers "
            "Verena von Hallwyl and Jakob Moser toward Open Multi-Port Parity. Reunited with "
            "Helena, Camille, and Frau Ingrid Steiner carrying Corners One and Two, Katarina "
            "honored Beat 163's open-cards oath and dissolved culpable 275-year-old Assayer "
            "Kaspar Brenner's guild echo via Exception Two at Tuesday high noon as all three brass "
            "corners locked dead flush inside Chest #ANT-1791-07. By 6-to-2 verdict retiring all "
            "six Season 4 triggers to expired, Article Six died permanently, Rotterdam paid "
            "$1,230,000 treble restitution into unbought Harriet Hollis's Charleston Marine Safety "
            "Fund, Celeste kept her Beat 120 censure intact, Gruber executed a dignified retreat, "
            "and two Season 5 Prague 1712 / Perpetual Succession hooks launched on Forsyth balcony."
        ),
    })

    # Save deterministic cumulative checkpoint (256 beats) and regenerate all exports
    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    sp_em_dashes = sp_text.count("\u2014")
    sp_en_dashes = sp_text.count("\u2013")
    assert sp_em_dashes == 0, f"FULL_SCREENPLAY.fountain contains {sp_em_dashes} em-dashes!"
    assert sp_en_dashes == 0, f"FULL_SCREENPLAY.fountain contains {sp_en_dashes} en-dashes!"

    qa_info = export_benchmark_qa(engine, qa_path)
    total_qa_items = _append_custom_chunk18_qa(qa_path, preserved_curated)
    assert total_qa_items >= 720, f"Expected >= 720 benchmark QA items, got {total_qa_items}"

    handoff_path = _write_chunk_19_handoff(engine, OUT_DIR / "chunk_19_handoff.md")

    chunk_18_visible_words = sum(b["visible_words"] for b in beat_summaries)
    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")]
    expired_triggers = [tid for tid, tr in engine.triggers.items() if tr.status == "expired"]

    assert active_triggers == [
        "trg_s5_prague_1712_founding_charter_appeal",
        "trg_s5_eighth_seat_perpetual_succession_covenant",
    ], f"Unexpected active triggers at Beat 256: {active_triggers}"
    for retired_s4 in (
        "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
        "trg_s4_charleston_1986_harbor_reckoning",
        "trg_s4_rotterdam_general_average_escrow_lock",
        "trg_s4_deschelde_1791_appellate_seat_lock",
        "trg_s4_antwerp_1791_safe_conduct_bond_escrow",
        "trg_s4_triport_1791_charleston_restitution_convergence",
        "trg_s4_brenner_triport_alloy_echo",
    ):
        assert retired_s4 in expired_triggers, f"Expected {retired_s4} to be cleanly expired!"
    assert engine.rolling_lexicon_counts == {"bare_body": 1}, (
        f"Expected rolling_lexicon_counts == {{'bare_body': 1}}, got {engine.rolling_lexicon_counts}"
    )

    summary = {
        "status": "SUCCESS",
        "season_4_finale_complete": True,
        "validation_errors": total_errors,
        "validation_warnings": total_warnings,
        "beat_count": engine.beat_count,
        "chunk_18_visible_words": chunk_18_visible_words,
        "cumulative_visible_words": total_visible_words,
        "cumulative_words_with_notes": total_words_with_notes,
        "screenplay_em_dashes": sp_em_dashes,
        "screenplay_en_dashes": sp_en_dashes,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": active_triggers,
        "expired_triggers_count": len(expired_triggers),
        "retired_season_4_triggers": [
            "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
            "trg_s4_charleston_1986_harbor_reckoning",
            "trg_s4_rotterdam_general_average_escrow_lock",
            "trg_s4_deschelde_1791_appellate_seat_lock",
            "trg_s4_antwerp_1791_safe_conduct_bond_escrow",
            "trg_s4_triport_1791_charleston_restitution_convergence",
            "trg_s4_brenner_triport_alloy_echo",
        ],
        "auto_qa_items": qa_info["total_qa_items"],
        "benchmark_qa_items": total_qa_items,
        "outputs": {
            "script": str(Path(__file__).resolve()),
            "chunk_18_beats_jsonl": str(chunk_18_jsonl),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": qa_info["out_path"],
            "chunk_19_handoff": str(handoff_path),
        },
        "per_beat": beat_summaries,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
