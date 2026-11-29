#!/usr/bin/env python3
"""Build, validate, fold, and export Chunk 15 - Season 4 Act I (Beats 193-208) of:
Magnolia Vault: The Velvet Alibi (05_savannah_katherine_double_life).

Season 4 Act I: The Burned Pier & The North Sea Charter.
Resumes deterministically from the verified Chunk 14 Season 3 Finale checkpoint
(beat_count == 192) via RPGStateEngine.load_checkpoint(OUT_DIR) (auto-rebuilding via
build_chunk_14.py if beat_count != 192 for 100% reproducibility), advances 16 sequential
HBO-grade beats (Beats 193-208) with monotonic ISO timestamps from Monday Dec 28, 2026
into Tuesday Jan 5, 2027 across Savannah, Charleston, New Orleans, Paris, and Lake Geneva,
validates every beat with 0 errors, 0 warnings, 0 em-dashes, and 0 en-dashes, keeps zero
innocent mortals compelled, plants and resolves trg_s4_vermeer_1986_reinsurance_echo cleanly
on culpable immortal Bram Vermeer, locks trg_s4_rotterdam_general_average_escrow_lock for
Act II's Rotterdam crossing alongside Gabriel (free of Beat 23's vacated Austrian bar),
exports chunk_15_beats.jsonl, saves cumulative world_state.json and beats.jsonl (208 beats),
and exports FULL_SCREENPLAY.fountain, benchmark_qa.jsonl, and chunk_16_handoff.md.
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


def _build_beats_193_to_196() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 193-196: Charleston's accelerated Jan 4 reciprocity summons interrupting
    Forsyth Square's winter toast; Helena confronting Katarina on Hollis Dockside Brokerage's
    1986 collateral loss under Bull Street's lamp; Syndic Willem van Dijk serving Rotterdam's
    1790 De Maas General Average salvage charter at River Street Exchange; and Marcel's blunt
    harbor reckoning at Whitaker Archive as Margot and Lukas uncover 1791 Delfshaven proof."""

    # =========================================================================
    # BEAT 193: Forsyth Square Parlor - The Brass Knocker Before New Year's
    # =========================================================================
    move_193 = (
        "Advancing eighteen minutes from our winter balcony toast to Monday evening at 6:08 PM EST "
        "as the last sixth-bell note fades across Forsyth Square, I step back through the open French "
        "doors beside Gabriel and Sovereign Eighth Peer Helena into our lamplit parlor where Marcel, "
        "Margot, Arthur, Owen, Raymond, and Lukas still hold spiced cider mugs near Camille's iron "
        "magnolia token. When three crisp knuckles strike the oak front door right above Beat 64's "
        "bolted brass screws, I swing the door open openly under my true legal name to admit "
        "Magistrate Beatrice Moreau and the uniformed Charleston Harbor courier standing beside her, "
        "asking plainly what cut short our quiet January cushion."
    )

    beat_193_script = (
        "INT. FORSYTH SQUARE TOWNHOUSE PARLOR - EVENING (MONDAY, DEC 28, 2026 - 6:08 PM EST)\n\n"
        "Bill Evans plays low across warm lamps as Beatrice Moreau steps over the bolted brass sill "
        "holding a blue-ribboned South Carolina maritime writ beside Camille's iron magnolia token. "
        + sc(
            "W",
            "object",
            "obj_charleston_1986_reciprocity_summons",
            50,
            {
                "spatial_location": "forsyth_parlor_table",
                "physical_condition": "blue_ribboned_charleston_harbor_commissioners_accelerated_jan_4_reciprocity_notice",
                "ownership_possession": "delivered_personally_to_beatrice_moreau_and_helena_bouchard",
            },
            "Charleston Harbor Commissioners served an accelerated Monday Jan 4 preliminary reciprocity hearing notice at Forsyth Square",
        )
        + "\n\nBEATRICE\n"
        "Forgive me for ruining good spiced cider before New Year's, everyone. Their uniformed "
        "Charleston courier caught me on Bull Street five minutes ago, and I refused to leave "
        "this sitting cold on a porch. Read the docket header aloud, Helena. Charleston Harbor "
        "Commissioners are not waiting thirty polite days for late January.\n\n"
        "HELENA\n"
        "Accelerated preliminary reciprocity sitting: Monday morning, January fourth, nine-thirty "
        "sharp inside Charleston Harbor Exchange on East Bay Street! Signed by Commission Chair "
        "Eleanor Rutledge. Requiring sworn daylight appearance by Katarina Petrova under her true "
        "legal name alongside Savannah's Sovereign Eighth Peer, or Charleston places coastal "
        "reciprocity holds on Georgia brokerage manifests by noon! "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            25,
            {
                "location": "forsyth_parlor",
                "emotional": "serene_sovereign_belonging -> sharp_alert_january_focus",
                "knowledge_gained": "charleston_chair_eleanor_rutledge_accelerated_1986_hearing_to_jan_4",
            },
            "Helena read Eleanor Rutledge's accelerated January 4 Charleston Harbor Exchange summons aloud",
        )
        + "\n\nARTHUR\n"
        "Hold on, Beatrice. Eleanor Rutledge is no hired European puppet. I argued two admiralty "
        "appeals opposite her ten years ago; she is sharp, incorruptible South Carolina granite. "
        "Who lit a fire under Eleanor Rutledge forty-eight hours after Vienna unsealed its books?\n\n"
        "RAYMOND\n"
        "Before you guess, Judge Moreau, my phone just buzzed from my old bell captain at River "
        "Street Hotel. Twenty minutes ago a tall Dutch gentleman in sea-gray wool stepped off the "
        "evening harbor launch carrying a Rotterdam Admiralty notary case and booked Riverview "
        "Suite under his own real name: Syndic Willem van Dijk. He already sent a formal card "
        "requesting eleven-thirty tomorrow morning in your chambers.\n\n"
        "MARCEL\n"
        "Not even twenty-four hours of quiet cider before the Dutch show up on River Street and "
        "Charleston starts rattling coastal freight holds. Keep your coat dry, Katarina; my "
        "warehouse just finished thawing out from Austria.\n\n"
        "GABRIEL\n"
        "Six days until Charleston's ninth-thirty gavel, and Rotterdam's senior syndic sleeping "
        "six blocks down the hill tonight. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "forsyth_parlor",
                "emotional": "enduring_unshielded_savannah_devotion -> taut_clear_eyed_readiness",
                "knowledge_gained": "syndic_willem_van_dijk_of_rotterdam_just_arrived_at_river_street_hotel",
            },
            "Gabriel absorbed both Charleston's Jan 4 acceleration and Willem van Dijk's sudden arrival on River Street",
        )
        + " Notice one difference from last month, though: zero European border bars sit on my "
        "name now, and nobody in this parlor hides behind a curtain. Nine-fifteen tomorrow morning "
        "under Helena's Bull Street lamp, Katarina. Tell us every name still breathing from "
        "October 1986 before we face Willem van Dijk at eleven-thirty."
    )

    beat_193 = {
        "turn_metadata": {
            "beat_id": 193,
            "scene_title": "The Brass Knocker Before New Year's",
            "location_id": "forsyth_parlor",
            "in_world_timestamp": "2026-12-28T23:08:00Z",
            "in_world_day_label": "Monday, Dec 28, 2026 - 6:08 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "18 minutes",
            "calendar_check": "Advances monotonically +18m from Beat 192 (2026-12-28T22:50:00Z -> 2026-12-28T23:08:00Z, Mon Dec 28 6:08 PM EST). Both active Season 4 clocks have ticked 51.38h since Beat 188.",
            "why_cut_here": "Shatters the quiet New Year's expectation right on Forsyth Square's bolted sill by converging both Season 4 fronts at once: Commissioner Eleanor Rutledge's Jan 4 Charleston hearing and Syndic Willem van Dijk's arrival at River Street Hotel.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Helena want a clean January window to prepare, while Charleston and Rotterdam force an immediate two-front opening before New Year's.",
                    "what_if_they_fail": "Unilateral Charleston coastal holds hit Savannah's working docks on Jan 4 while Rotterdam locks the first diplomatic move tomorrow at 11:30 AM.",
                    "why_now": "Haus Bruckner's unsealed Dec 26 Atlantic index traveled north and east faster than anyone expected.",
                },
                "value_charge_flip": "peaceful_respite: + -> abruptly_cut_short",
                "active_opposition_and_clock": "Charleston 30-day clock (preliminary hearing Jan 4 in 6.5 days); Rotterdam 90-day clock (Syndic Willem van Dijk requesting 11:30 AM tomorrow).",
                "someone_behaves_badly": "Marcel bluntly reminds Katarina in front of the parlor that his warehouse just finished thawing out from Austria, refusing polite holiday denial.",
            },
            "core_problem": "IS: Season 4's quiet January buffer just collapsed into a 6-day Charleston clock and an 11:30 AM Rotterdam encounter tomorrow; SHOULD: Open daylight governance means meeting both fronts honestly without hiding behind old velvet shortcuts.",
            "pressure_and_dilemma": "Charleston's Commissioner Eleanor Rutledge is an incorruptible mortal jurist who cannot be touched, and Rotterdam's senior syndic is already six blocks away on River Street.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Syndic Willem van Dijk just landed in Savannah ahead of schedule requesting an 11:30 AM Tuesday chambers sitting; zero innocent mortals may be compelled.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Charleston Chair Eleanor Rutledge accelerated preliminary sworn daylight accounting to Mon Jan 4 at 9:30 AM EST under Katarina Petrova's true name.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "Charleston Harbor Chair Eleanor Rutledge set a preliminary hearing for Mon Jan 4 at 9:30 AM EST",
                        "Syndic Willem van Dijk of Rotterdam just checked into River Street Hotel",
                    ],
                    "falsely_believes": ["Charleston's 1986 petition only concerns the crooked broker Katarina confessed framing in Beat 9"],
                    "hides": ["Quiet spike of dread wondering what collateral damage from 1986 Katarina left out"],
                    "must_not_know": ["That Emmett Hollis's family brokerage burned in 1986 and Harriet Hollis co-signed Rutledge's writ"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Both Season 4 opponents moved before New Year's Eve",
                        "His Beat 23 Austrian customs bar is permanently gone so he can cross any border beside Katarina",
                    ],
                    "falsely_believes": ["Rotterdam's 1790 audit is merely an aggressive tariff bid rather than a General Average salvage claim on De Maas"],
                    "hides": ["Old dull ache hearing East Bay Street and Charleston 1986 spoken aloud again"],
                    "must_not_know": ["What specific 1790 salvage charter Van Dijk carries inside his notary case"],
                },
                "npc_beatrice_moreau": {
                    "knows": [
                        "Eleanor Rutledge is an unimpeachable South Carolina maritime jurist",
                        "Willem van Dijk formally requested 11:30 AM Tuesday in River Street Exchange",
                    ],
                    "falsely_believes": ["Charleston acted solely off Haus Bruckner's unsealed reinsurance index without local immortal prompting"],
                    "hides": ["Sharp institutional annoyance at European envoys treating Savannah's winter holidays as open dockets"],
                    "must_not_know": ["That Rotterdam factor Bram Vermeer quietly fed the 1986 index to Charleston"],
                },
            },
            "cause_and_effect": "Beat 192 left Season 4's two folders resting calmly on Forsyth parlor's desk -> Because Haus Bruckner's unsealed Dec 26 index triggered immediate action in both Charleston and Rotterdam -> Beatrice delivers Rutledge's accelerated Jan 4 summons while Raymond reports Syndic Willem van Dijk's arrival at River Street Hotel.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcel",
                    "obvious_cliche_reaction": "Cheerfully offer unlimited blind support regardless of risk to his shop.",
                    "original_chosen_reaction": "Voice blunt, dry Lowcountry frustration that his Bay Street warehouse barely finished thawing from Austria.",
                    "new_light_reframe": "Keeps mortal neighbors autonomous and realistically self-interested rather than sycophantic.",
                    "voice_fingerprint_check": "Plainspoken Savannah antique dealer thinking in warehouse freight, cider, and winter docks.",
                },
                {
                    "character_id": "npc_arthur_pendelton",
                    "obvious_cliche_reaction": "Dismiss Charleston's Commissioner as another corrupt puppet.",
                    "original_chosen_reaction": "Vouch immediately for Eleanor Rutledge's genuine South Carolina integrity, making the legal problem far harder.",
                    "new_light_reframe": "Signals immediately that Charleston cannot be solved with cheap tricks.",
                    "voice_fingerprint_check": "Seasoned Georgia admiralty attorney respecting worthy opposing counsel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Charleston East Bay Street spoken aloud inside her own warm parlor pricks old survivalist instincts that she consciously keeps still.",
                    "whole_life_pressure": "Stitched Beat 182 right-forearm iron gash still tender beneath wool; six days to Charleston and seventeen hours to Rotterdam's envoy.",
                    "sensory_perceptions": {
                        "sight": "Blue South Carolina ribbon resting on her rosewood parlor table beside Camille's hand-forged iron magnolia token.",
                        "hearing": "Bill Evans piano softening behind Arthur's sober praise of Eleanor Rutledge.",
                        "touch_and_kinesthetics": "Cool oak door latch beneath her Beat 59 scarred left palm; Beat 119 left-rib scar steady.",
                        "smell": "Spiced apple cider, winter river mist, and damp pine.",
                        "taste": "Lingering neat rye.",
                    },
                    "triggered_memories": ["October 1986 smoke stinging her eyes on King Street Wharf as she slipped onto the night freight south."],
                    "emotions": {
                        "surface_emotion": "composed_unflinching_readiness",
                        "hidden_underlying_emotion": "quiet_resolve_to_face_1986_without_hiding_a_single_name",
                    },
                    "needs": ["Prepare full 1986 candor for Helena and Gabriel tomorrow morning", "Read Rotterdam's envoy cleanly at 11:30 AM"],
                    "intentions": "Await player move advancing to Tuesday morning under Helena's Bull Street raking lamp.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain clarity sharp; stepping from balcony peace back into Eighth-Peer command within seconds feels natural now.",
                    "whole_life_pressure": "Two restoration commissions still sit half-varnished on Bull Street while coastal politics refuses to wait for New Year's.",
                    "sensory_perceptions": {
                        "sight": "Crisp blue Charleston Harbor seal stamped beside Eleanor Rutledge's neat fountain-pen signature.",
                        "hearing": "Raymond's calm voice naming Willem van Dijk off River Street.",
                        "touch_and_kinesthetics": "Heavy cotton paper of the summons cool against her fingertips.",
                        "smell": "Cinnamon cider and wet oak from the open porch.",
                        "taste": "Warm spiced cider.",
                    },
                    "triggered_memories": ["Beat 9 candlelight when Katarina first admitted staging Charleston's 1986 warehouse fire."],
                    "emotions": {
                        "surface_emotion": "sharp_alert_january_focus",
                        "hidden_underlying_emotion": "wary_insistence_on_hearing_every_unspoken_1986_detail",
                    },
                    "needs": ["Get the full unvarnished 1986 list from Katarina tomorrow morning", "Hold Savannah's Eighth Chair steady before Van Dijk"],
                    "intentions": "Summon Arthur and Lukas to Bull Street early tomorrow before 11:30 AM chambers.",
                    "internal_monologue": "Eleanor Rutledge is honest, which means bluffing fails on sight. Tomorrow morning at nine-fifteen, Katarina puts every last ghost from 1986 under my raking lamp.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Forty years of bitter Charleston pier memories rise fast, yet knowing Katarina no longer runs keeps his footing iron-steady.",
                    "whole_life_pressure": "His Beat 182 left-forearm silver-cane graze still pulls slightly when he reaches for his coat.",
                    "sensory_perceptions": {
                        "sight": "Marcel setting his cider mug down hard beside the bolted brass threshold plate.",
                        "hearing": "Charleston's East Bay Street address echoing across the warm parlor.",
                        "touch_and_kinesthetics": "Closed Beat 1 silver pocket watch solid inside his waistcoat.",
                        "smell": "Rye whiskey, woodsmoke, and cold salt air off Forsyth Park.",
                        "taste": "Dry oak rye.",
                    },
                    "triggered_memories": ["Walking past the charred timbers of Charleston's King Street Wharf in November 1986 convinced Katarina was ash."],
                    "emotions": {
                        "surface_emotion": "taut_clear_eyed_readiness",
                        "hidden_underlying_emotion": "fierce_gratitude_that_no_border_bar_separates_them_this_season",
                    },
                    "needs": ["Hear every surviving name from 1986 openly tomorrow", "Stand square beside Katarina when Van Dijk enters chambers"],
                    "intentions": "Lock the Bull Street 9:15 AM briefing and keep their front united.",
                    "internal_monologue": "Forty years I thought she burned on that pier. This time we walk onto East Bay Street side by side, and zero Austrian ink keeps me grounded if Rotterdam calls us east.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_willem_van_dijk",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Five centuries of Dutch East India maritime bookkeeping leave him contemptuous of colonial sentiment and Vienna's sloppy defeats.",
                    "whole_life_pressure": "Must secure North Sea Directorate priority over Savannah's newly unsealed 1790 books before Geneva's moderate houses consolidate.",
                    "sensory_perceptions": {
                        "sight": "Savannah River cargo ships gliding beneath pale winter lights outside Riverview Suite.",
                        "hearing": "Soft harbor foghorn rolling up Factors Walk.",
                        "touch_and_kinesthetics": "Brass clasps of his 1790 Rotterdam Admiralty leather case cool beneath gloved fingers.",
                        "smell": "Dry Dutch pipe tobacco and hotel cedar.",
                        "taste": "Black Sumatra coffee.",
                    },
                    "triggered_memories": ["Reviewing De Maas's 1790 General Average salvage ledger in Rotterdam's Scheepvaartkwartier."],
                    "emotions": {
                        "surface_emotion": "glacial_mercantile_precision",
                        "hidden_underlying_emotion": "cold_calculation_measuring_savannahs_new_eighth_chair",
                    },
                    "needs": ["Serve Rotterdam's 1790 salvage charter cleanly in Beatrice Moreau's chambers at 11:30 AM"],
                    "intentions": "Finalize his formal presentation while Bram Vermeer tightens Charleston's 1986 vise to the north.",
                    "internal_monologue": "Alois Gruber lost Savannah because Austrians confuse ceremony with balance sheets. Tomorrow at eleven-thirty we show Georgia what a real maritime lien looks like.",
                    "offscreen_activity": "Inside River Street Hotel's Riverview Suite, Syndic Willem van Dijk verifies the 1790 De Maas General Average salvage charter and sends an encrypted confirmation north to Charleston factor Bram Vermeer.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_193_script},
        "player_handoff": {
            "active_dilemma": "Charleston Harbor Chair Eleanor Rutledge accelerated Katarina's 1986 sworn accounting to Monday Jan 4, while Rotterdam Syndic Willem van Dijk just checked into River Street Hotel requesting an 11:30 AM Tuesday sitting.",
            "prompt": "How do you face Helena and Gabriel's demand for every unspoken 1986 name under Bull Street's raking lamp Tuesday morning before meeting Willem van Dijk?",
        },
    }

    # =========================================================================
    # BEAT 194: Bull Street Studio - The Unburned Margin of 1986
    # =========================================================================
    move_194 = (
        "Advancing fifteen hours and seven minutes to Tuesday morning, December 29 at 9:15 AM EST "
        "inside Helena's sunlit Bull Street restoration studio beside Gabriel, Magistrate Beatrice "
        "Moreau, uncompelled Arthur Pendelton, and uncompelled Lukas Steiner, I spread Charleston's "
        "accelerated summons flat beneath Helena's raking lamp beside Beat 1's sapphire brooch and "
        "Clarisse's brass seal. Catching myself before smoothing over the ugliest corner of October "
        "1986, I lay my Beat 59 scarred left palm open on the pine bench and ask Lukas to read the "
        "surviving Charleston brokerage names straight off Haus Bruckner's unsealed reinsurance "
        "index without sparing me a single syllable."
    )

    beat_194_script = (
        "INT. HELENA'S BULL STREET ART RESTORATION STUDIO - MORNING (TUESDAY, DEC 29, 2026 - 9:15 AM EST)\n\n"
        "Winter sun slices across varnished pine as uncompelled Lukas Steiner lays a printed sheet "
        "from Haus Bruckner's unsealed 1986 reinsurance index beside Charleston's blue-ribboned "
        "summons. "
        + sc(
            "W",
            "object",
            "obj_charleston_1986_reinsurance_abstract",
            50,
            {
                "spatial_location": "savannah_art_restoration_studio_bench",
                "physical_condition": "unsealed_1986_charleston_marine_reinsurance_index_naming_hollis_brokerage_and_maas_charleston",
                "ownership_possession": "authenticated_by_lukas_steiner_and_arthur_pendelton",
            },
            "Lukas Steiner laid Haus Bruckner's unsealed 1986 Charleston marine reinsurance index under Helena's lamp",
        )
        + "\n\nLUKAS STEINER\n"
        "Here is why Commissioner Rutledge accelerated to January fourth, Miss Katarina. The "
        "crooked broker you framed in October 1986 was not the only outfit on King Street Wharf. "
        "Look at line three of the co-petitioner sheet: Hollis Dockside Brokerage, represented by "
        "surviving daughter Harriet Hollis, licensed marine surveyor. She claims your staged "
        "warehouse fire jumped the timber partition and burned two of her father's uninsured "
        "coastal lighters to the waterline! "
        + sc(
            "M",
            "person_or_agent",
            "npc_lukas_steiner",
            25,
            {
                "location": "savannah_art_restoration_studio",
                "emotional": "triumphant_archival_precision -> grave_careful_candor",
                "knowledge_gained": "harriet_hollis_co_signed_charleston_petition_and_maas_charleston_reinsured_1986_wharf",
            },
            "Lukas cross-matched Harriet Hollis's 1986 collateral loss and Maas-Charleston Marine on the unsealed index",
        )
        + "\n\nHelena sets her vervain mug down hard enough to rattle the saucer, turning sharp, "
        "unforgiving eyes straight onto Katarina without softening an inch.\n\n"
        "HELENA\n"
        "Hollis! Deputy Marshal Emmett Hollis told you in Factors Walk Remand Vault back in "
        "November that your 1986 fire ruined his uncle's dockside brokerage! You told me in "
        "Forsyth parlor that you burned a crooked broker to fake your death, Katarina. You "
        "never once said a real working Charleston family lost two boats next door! "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            50,
            {
                "location": "savannah_art_restoration_studio",
                "emotional": "sharp_alert_january_focus -> hot_betrayed_accountability_friction",
                "knowledge_gained": "katarina_1986_fire_caused_real_collateral_loss_to_hollis_dockside_brokerage",
            },
            "Helena confronted Katarina sharply for omitting the Hollis family's real 1986 collateral losses",
        )
        + " Stop standing there looking composed like a porcelain statue! If we walk into Eleanor "
        "Rutledge's hall Monday pretending 1986 was a victimless magic trick, we deserve to lose "
        "every dock slip in Georgia!\n\n"
        "GABRIEL\n"
        "Easy, Helena, and do not dodge her either, Katarina. She is dead right. In 1986 you "
        "looked at the crooked broker, lit the match, and caught the southbound freight before "
        "morning showed who stood on the far side of the wall. Now look at the bottom line Lukas "
        "underlined in red pencil before we tear each other apart.\n\n"
        "ARTHUR\n"
        "Read the European underwriter line right below Hollis Brokerage, Helena: Maas-Charleston "
        "Marine Reinsurance, Policy Eighty-Six-RTM-Fourteen, managed by a local port factor named "
        "Bram Vermeer. Maas-Charleston denied Hollis's honest smoke-damage claim in November 1986 "
        "while filing an uncompensated four-hundred-ten-thousand-dollar loss against your alias!\n\n"
        "BEATRICE\n"
        "Maas is Dutch for the river running straight through Rotterdam, Arthur. Which means "
        "Charleston 1986 and Syndic Willem van Dijk sitting six blocks away at River Street Hotel "
        "belong to the exact same desk. Finish your tea, all of you. At eleven-thirty sharp we "
        "walk into my chambers and ask Rotterdam's syndic how long he has been holding that match."
    )

    beat_194 = {
        "turn_metadata": {
            "beat_id": 194,
            "scene_title": "The Unburned Margin of 1986",
            "location_id": "savannah_art_restoration_studio",
            "in_world_timestamp": "2026-12-29T14:15:00Z",
            "in_world_day_label": "Tuesday, Dec 29, 2026 - 9:15 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "15 hours 7 minutes",
            "calendar_check": "Advances monotonically +15h 7m from Beat 193 (2026-12-28T23:08:00Z -> 2026-12-29T14:15:00Z, Tue Dec 29 9:15 AM EST). 2h 15m remain to Willem van Dijk's 11:30 AM sitting.",
            "why_cut_here": "Pays off Beat 42's planted detail about Emmett Hollis's uncle's 1986 brokerage, creates sharp genuine friction between Helena and Katarina, and links Charleston's 1986 underwriter (Maas-Charleston / Bram Vermeer) straight to Rotterdam.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena demands the full unvarnished human cost of 1986 from Katarina, while Arthur and Lukas connect the 1986 insurance claim to Rotterdam.",
                    "what_if_they_fail": "Walking into Charleston denying Hollis's real damage destroys Savannah's moral credibility before Eleanor Rutledge.",
                    "why_now": "Syndic Willem van Dijk enters Beatrice's chambers in two hours, and both fronts just proved linked.",
                },
                "value_charge_flip": "moral_comfort: self_exonerating_memory -> exposed_collateral_truth",
                "active_opposition_and_clock": "Charleston 30-day clock (Jan 4 hearing in 6 days) now backed by Harriet Hollis's real grievance and Bram Vermeer's Maas-Charleston Policy #86-RTM-14.",
                "someone_behaves_badly": "Helena slams her vervain saucer down and snaps furiously at Katarina for omitting Hollis Dockside Brokerage's two burned lighters back in Beat 9.",
            },
            "core_problem": "IS: Katarina's 1986 velvet escape hurt an innocent working family (Hollis Dockside Brokerage) whose daughter co-signed Charleston's writ, while Rotterdam's factor Bram Vermeer weaponized the exact same fire; SHOULD: Real accountability means paying honest collateral debts while exposing Rotterdam's fraud.",
            "pressure_and_dilemma": "Admitting 1986's collateral damage honestly risks massive civil restitution and painful exposure before Eleanor Rutledge; minimizing it betrays Helena's daylight pact and hands Vermeer moral high ground.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Maas-Charleston Marine links Rotterdam's North Sea network directly to Charleston 1986 two hours before Van Dijk enters chambers.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Harriet Hollis's genuine collateral claim sharpens Exception 1: open daylight disclosure must account for Hollis's two lighters without compelling any mortal witness.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "Katarina's 1986 staged warehouse fire jumped the timber partition and burned two uninsured Hollis Dockside Brokerage lighters",
                        "Maas-Charleston Marine (Bram Vermeer) denied Hollis's 1986 claim while filing $410,000 against Katarina's alias",
                    ],
                    "falsely_believes": ["Katarina deliberately concealed Hollis's losses in Beat 9 out of vanity rather than never looking back after fleeing"],
                    "hides": ["Fierce fear that Savannah's daylight standard might actually require Katarina to pay a painful price in Charleston"],
                    "must_not_know": ["That Vermeer secretly collected $410,000 in duplicate European fire payouts in November 1986"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Katarina fled south in 1986 before seeing the next-door smoke damage",
                        "Maas-Charleston ties Rotterdam directly to Monday's Charleston docket",
                    ],
                    "falsely_believes": ["Harriet Hollis may simply be acting as Vermeer's unwitting pawn rather than driving her own proud claim"],
                    "hides": ["Quiet sting recalling how casually Katarina used to burn rooms behind her before Savannah"],
                    "must_not_know": ["What 1790 salvage charter Van Dijk is about to lay on Beatrice's desk at 11:30 AM"],
                },
                "npc_lukas_steiner": {
                    "knows": [
                        "Haus Bruckner's unsealed index names Hollis Dockside Brokerage and Maas-Charleston Policy #86-RTM-14",
                        "His mother Frau Ingrid Steiner arrives from Vienna on January 10",
                    ],
                    "falsely_believes": ["This is purely a forty-year-old international marine reinsurance dispute"],
                    "hides": ["Wry respect for how bluntly Helena holds her own partner accountable"],
                    "must_not_know": ["Anything supernatural about Bram Vermeer or Katarina's five-century lifespan"],
                },
            },
            "cause_and_effect": "Beat 193 exposed Eleanor Rutledge's accelerated Jan 4 hearing -> Because Lukas Steiner and Arthur Pendelton audited Haus Bruckner's unsealed 1986 index overnight -> Harriet Hollis's collateral loss erupts between Helena and Katarina while Maas-Charleston links 1986 directly to Rotterdam's envoy arriving at 11:30 AM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Instantly excuse Katarina's 1986 collateral damage because they are close allies now.",
                    "original_chosen_reaction": "Call out Emmett Hollis's Beat 42 warning directly and confront Katarina hot and unvarnished over omitting two burned boats.",
                    "new_light_reframe": "Proves Helena's moral spine never softens into blind loyalty.",
                    "voice_fingerprint_check": "Blunt, craft-grounded Savannah peer citing exact prior testimony and refused excuses.",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "obvious_cliche_reaction": "Lecture Katarina morally alongside Helena.",
                    "original_chosen_reaction": "Spot the Dutch river name 'Maas' instantly and pivot the room straight to institutional strategy ahead of 11:30 AM.",
                    "new_light_reframe": "Turns a personal indictment into a coordinated two-city chess revelation.",
                    "voice_fingerprint_check": "Dry, disciplined magistrate connecting geography, jurisdiction, and clock.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Emmett Hollis's family name laid beside her 1986 fire cuts deeper than any European warrant ever could.",
                    "whole_life_pressure": "Right-forearm stitches still tender under wool; 2h 15m until Rotterdam's Syndic enters River Street Exchange.",
                    "sensory_perceptions": {
                        "sight": "Red pencil line beneath 'Hollis Dockside Brokerage' and 'Maas-Charleston Policy #86-RTM-14' under Helena's raking lamp.",
                        "hearing": "Helena's porcelain saucer clicking sharply against varnished pine.",
                        "touch_and_kinesthetics": "Beat 59 silver left-palm scar resting flat on cool pine wood.",
                        "smell": "Walnut varnish, steeped lemon vervain, and damp paper.",
                        "taste": "Bitter morning coffee.",
                    },
                    "triggered_memories": ["Emmett Hollis's bitter voice through Factors Walk iron bars in Beat 42 mentioning his uncle's ruined Charleston brokerage."],
                    "emotions": {
                        "surface_emotion": "steady_unflinching_accountability",
                        "hidden_underlying_emotion": "sharp_quiet_remorse_over_the_unseen_price_of_1986",
                    },
                    "needs": ["Own Hollis's collateral loss honestly without velvet defense", "Meet Willem van Dijk clear-eyed at 11:30 AM"],
                    "intentions": "Await player move advancing to River Street Exchange for Willem van Dijk's 11:30 AM arrival.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain clarity leaves zero room for polite evasion; hating half-truths is hardwired into how she restores damaged canvases.",
                    "whole_life_pressure": "Must appear composed as Sovereign Eighth Peer in two hours while still furious over 1986's omission.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm posture across the raking lamp without flinching back.",
                        "hearing": "Beatrice naming the river Maas straight out of Rotterdam.",
                        "touch_and_kinesthetics": "Warm ceramic mug handle against tight fingers.",
                        "smell": "Lemon vervain and crisp printer toner.",
                        "taste": "Sharp herbal bitterness.",
                    },
                    "triggered_memories": ["Stripping yellowed varnish off a 19th-century portrait to uncover hidden scorch rot underneath."],
                    "emotions": {
                        "surface_emotion": "hot_betrayed_accountability_friction",
                        "hidden_underlying_emotion": "stubborn_determination_to_make_1986_right_without_losing_katarina",
                    },
                    "needs": ["Know Katarina will face Harriet Hollis squarely instead of hiding", "Prepare for Van Dijk's 11:30 AM opening"],
                    "intentions": "Collect Clarisse's calfskin charter and walk straight to River Street Exchange.",
                    "internal_monologue": "If we make honest restitution to Harriet Hollis in daylight, Eleanor Rutledge sees who we really are. And if Rotterdam's man backed that 1986 denial, we are going to find out why.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Recognizing his own silent relief that Helena said the hard truth out loud keeps him honest instead of blindly shielding Katarina.",
                    "whole_life_pressure": "Watching both the woman he loves and Savannah's Eighth Peer navigate real old debts without splitting apart.",
                    "sensory_perceptions": {
                        "sight": "Lukas Steiner's red pencil line linking Hollis Brokerage to Maas-Charleston.",
                        "hearing": "Arthur Pendelton's dry Georgia cadence cutting cleanly through the tension.",
                        "touch_and_kinesthetics": "Warm brass watch case resting against his ribs.",
                        "smell": "Pine varnish and cold December air off Bull Street.",
                        "taste": "Black chicory.",
                    },
                    "triggered_memories": ["Standing on King Street Wharf in November 1986 smelling wet charcoal and tar."],
                    "emotions": {
                        "surface_emotion": "candid_unsparing_steadiness",
                        "hidden_underlying_emotion": "deep_pride_that_katarina_does_not_reach_for_an_alibi",
                    },
                    "needs": ["Keep Katarina and Helena aligned before facing Willem van Dijk", "Uncover Bram Vermeer's true 1986 role"],
                    "intentions": "Walk beside Katarina and Helena to River Street Exchange for 11:30 AM.",
                    "internal_monologue": "She took Helena's blade straight across the chest without lying once. Now let us see what Rotterdam's syndic dares put on Beatrice Moreau's oak table.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_harriet_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Forty years of rebuilding Hollis Marine Survey from two burned wooden lighters give her bone-deep distrust of wealthy port outsiders.",
                    "whole_life_pressure": "Must finish a hull survey on a shrimp trawler in Mount Pleasant before preparing her Monday testimony.",
                    "sensory_perceptions": {
                        "sight": "Smoke-darkened leather spine of her father's 1986 Dockside Tally Book resting beside her brass dividers.",
                        "hearing": "Gulls wheeling over Charleston's Ashley River slips.",
                        "touch_and_kinesthetics": "Salt-cracked knuckles rubbing dry ink along page four.",
                        "smell": "Oakum tar, brine, and old coal smoke.",
                        "taste": "Strong diner coffee.",
                    },
                    "triggered_memories": ["Helping her father haul scorched canvas off King Street Wharf at age nineteen in October 1986."],
                    "emotions": {
                        "surface_emotion": "weathered_lowcountry_resolve",
                        "hidden_underlying_emotion": "quiet_skepticism_toward_both_savannah_and_bram_vermeer",
                    },
                    "needs": ["See honest accounting for her father's burned lighters before retiring next year"],
                    "intentions": "Keep her father's original 1986 Tally Book locked in her survey office safe until Monday's hearing.",
                    "internal_monologue": "Bram Vermeer rejected Daddy's claim in eighty-six and suddenly acts like my best friend forty years later. I do not trust Rotterdam any more than I trust a ghost from Savannah, yet somebody is answering for those two boats.",
                    "offscreen_activity": "Inside her King Street Wharf survey office in Charleston, uncompelled Harriet Hollis locks her father's smoke-stained 1986 Tally Book into her safe and declines Bram Vermeer's polite lunch invitation.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_194_script},
        "player_handoff": {
            "active_dilemma": "Helena just called out Katarina's omission of Hollis Dockside Brokerage's two burned 1986 lighters, while Lukas and Arthur exposed Maas-Charleston Marine (Bram Vermeer) linking Charleston 1986 directly to Rotterdam right before Willem van Dijk's 11:30 AM chambers sitting.",
            "prompt": "How do you own 1986's collateral debt squarely with Helena and step into Magistrate Moreau's chambers at 11:30 AM to face Rotterdam's Syndic Willem van Dijk?",
        },
    }

    # =========================================================================
    # BEAT 195: River Street Exchange - The Dutchman on River Street
    # =========================================================================
    move_195 = (
        "After telling Helena flatly that Harriet Hollis's family gets honest daylight restitution "
        "out of my own open account with zero velvet spin, I advance two hours and fifteen minutes "
        "to Tuesday at 11:30 AM EST inside Magistrate Beatrice Moreau's sunlit River Street "
        "Exchange chambers beside Gabriel and Sovereign Eighth Peer Helena. With live encrypted "
        "audio uniting Dr. Camille Bouchard-Dupre in her consecrated New Orleans studio and "
        "censured Celeste de Montclair in Lake Geneva, I rest my Beat 59 scarred left palm calmly "
        "on the oak rail under my true legal name and invite Rotterdam Syndic Willem van Dijk to "
        "unfold his 1790 North Sea salvage charter in broad Georgia light."
    )

    beat_195_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - DAY (TUESDAY, DEC 29, 2026 - 11:30 AM EST / 10:30 AM CST / 5:30 PM CET)\n\n"
        "Crisp winter sun stripes Beatrice Moreau's oak blotter beside two glowing speaker units. "
        "Syndic Willem van Dijk, fifty in outward years with steel-gray hair and severe sea-gray "
        "Dutch wool, places an authentic waxed 1790 Rotterdam parchment smoothly on the table. "
        + sc(
            "W",
            "person_or_agent",
            "npc_willem_van_dijk",
            50,
            {
                "location": "river_street_exchange",
                "age": 490,
                "role": "rotterdam_north_sea_maritime_directorate_senior_syndic",
                "emotional": "glacial_mercantile_precision -> unhurried_admiralty_command",
                "knowledge_gained": "savannah_eighth_chair_and_gulf_annex_stand_joined_with_celeste_on_wire",
            },
            "Syndic Willem van Dijk formally entered Beatrice Moreau's Savannah chambers representing Rotterdam's North Sea Maritime Directorate",
        )
        + "\n\nVAN DIJK\n"
        "Good morning, Magistrate Moreau, Sovereign Eighth Peer Bouchard, Monsieur Gabriel, and "
        "Katarina Petrova. Let us spare ourselves Austrian sentiment. Rotterdam respects both "
        "Bull Street's 1790 Patent and Doctor Bouchard-Dupre's 1842 Gulf Sanctuary Annex down to "
        "the mortar. We do not touch consecrated brick, and we do not bring blowtorches to bayous.\n"
        "Read our North Sea General Average Salvage Charter instead, sealed November 1790 aboard "
        "the Dutch East Indiaman De Maas. "
        + sc(
            "W",
            "object",
            "obj_1790_rotterdam_salvage_charter",
            50,
            {
                "spatial_location": "river_street_exchange_magistrate_blotter",
                "physical_condition": "authentic_1790_rotterdam_de_maas_general_average_22_percent_salvage_bond",
                "ownership_possession": "laid_onto_open_record_by_syndic_willem_van_dijk",
            },
            "Willem van Dijk entered the 1790 De Maas General Average 22% salvage charter onto Beatrice Moreau's open docket",
        )
        + " When Clarisse Bouchard shipped eighteen thousand ounces of Spanish-Louisiana bullion "
        "across a November gale, De Maas jettisoned her own deck cargo to keep that bullion afloat. "
        "Under maritime General Average law, Rotterdam holds an unpaid twenty-two-percent salvage "
        "lien against both Savannah's Eighth Seat and New Orleans's Gulf Annex unless you produce "
        "an original signed 1790 General Average Acquittance inside our ninety-day audit.\n\n"
        "CELESTE (V.O.)\n"
        "Careful, Helena! Willem van Dijk has pulled that exact General Average trick across four "
        "European ports since Napoleon! My two-year censure still lets me read maritime law: if "
        "Clarisse paid De Maas in cash, Heinrich Bruckner buried Rotterdam's acquittance inside "
        "Vienna's sealed books to keep leverage over both cities! "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            25,
            {
                "location": "geneva_high_seat_chamber",
                "emotional": "iron_nerved_all_in_parity -> sharp_tactical_alarm_over_rotterdam",
                "knowledge_gained": "van_dijk_is_invoking_1790_de_maas_general_average_salvage_bond",
            },
            "Celeste warned Savannah over Lake Geneva's wire about Van Dijk's 1790 General Average maneuver",
        )
        + "\n\nCAMILLE (V.O.)\n"
        "Wait a second, Judge Moreau! De Maas?! My grandfather's 1842 Bayou St. John ironwork "
        "inventory lists hull ballast iron stamped 'De Maas - Delfshaven 1791'! Clarisse never "
        "left an unpaid Dutch debt hanging over New Orleans!\n\n"
        "VAN DIJK\n"
        "Charming family ironmongery, Doctor Bouchard-Dupre. Produce the wet-ink Delfshaven "
        "Acquittance on open record, and Rotterdam bows out with compliments. Fail, and our "
        "North Sea consortium attaches twenty-two percent across your Bi-River Endowment's "
        "European conservation wires. Also, Frau Petrova, do convey my regards to Commissioner "
        "Eleanor Rutledge in Charleston on Monday. Small world, the Atlantic coast.\n\n"
        "GABRIEL\n"
        "You know Bram Vermeer's Maas-Charleston policy number by heart too, do you not, Syndic? "
        "Ninety days on your clock, six days to Charleston, and notice one tiny change in Europe: "
        "my Austrian customs bar is dust. Next time Rotterdam expects Savannah to stay trapped on "
        "one shore, check Geneva's ink first.\n\n"
        "BEATRICE\n"
        "Salvage charter logged strictly for reciprocal inspection, Syndic van Dijk. You may "
        "leave your copies with my clerk. Helena, Katarina: Margot Beauchamp and Lukas Steiner "
        "need that exact vessel name, De Maas, inside Whitaker Archive right now."
    )

    beat_195 = {
        "turn_metadata": {
            "beat_id": 195,
            "scene_title": "The Dutchman on River Street",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-12-29T16:30:00Z",
            "in_world_day_label": "Tuesday, Dec 29, 2026 - 11:30 AM EST / 10:30 AM CST / 5:30 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 15 minutes",
            "calendar_check": "Advances monotonically +2h 15m from Beat 194 (2026-12-29T14:15:00Z -> 2026-12-29T16:30:00Z, Tue Dec 29 11:30 AM EST).",
            "why_cut_here": "Introduces Season 4's formidable Rotterdam antagonist Willem van Dijk with crisp maritime General Average stakes, links De Maas to Camille's New Orleans ironwork and Celeste's European memory, and lets Gabriel signal his newly lifted Austrian travel bar.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Willem van Dijk demands 22% compound General Average salvage or an original 1790 acquittance from Savannah and New Orleans.",
                    "what_if_they_fail": "Rotterdam attaches 22% of the Bi-River Endowment's European conservation transfers and weaponizes Charleston's hearing alongside it.",
                    "why_now": "Haus Bruckner's unsealed Dec 26 books finally gave Rotterdam legal standing to open its dormant 1790 claim.",
                },
                "value_charge_flip": "bi_river_endowment_security: newly_chartered -> contested_by_1790_salvage_lien",
                "active_opposition_and_clock": "Syndic Willem van Dijk on Savannah soil pressing Rotterdam's 90-day audit while casually signaling coordination with Charleston's Jan 4 docket.",
                "someone_behaves_badly": "Van Dijk patronizes Camille's 1842 ironwork proof as 'charming family ironmongery' and drops a cool parting needle about Eleanor Rutledge in Charleston.",
            },
            "core_problem": "IS: Rotterdam holds an authentic 1790 General Average bond for De Maas carrying 22% salvage against the Bi-River Endowment unless Savannah proves Clarisse paid it off in 1791; SHOULD: Clarisse's public preservation trust and both sanctuaries must not be bled by double-billing European syndicates.",
            "pressure_and_dilemma": "Settling quietly bleeds Clarisse's public craft endowment for a century; fighting requires unearthing a 235-year-old Delfshaven acquittance while simultaneously facing Charleston's Jan 4 hearing.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Van Dijk formally lays the 1790 De Maas General Average Salvage Charter onto Beatrice Moreau's open bench while strictly honoring both sanctuaries.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Van Dijk's casual nod to Commissioner Eleanor Rutledge confirms Rotterdam and Charleston's 1986 front are synchronized.",
                },
            ],
            "who_knows_what": {
                "npc_willem_van_dijk": {
                    "knows": [
                        "The 1790 De Maas General Average Salvage Charter is genuine and Heinrich Bruckner never logged the acquittance in Vienna's public index",
                        "Bram Vermeer is positioning Charleston's Jan 4 hearing to distract and corner Katarina",
                    ],
                    "falsely_believes": ["Clarisse's 1791 Delfshaven Acquittance was lost forever or stays safely buried inside Rotterdam's own vault"],
                    "hides": ["His contingency plan to attach Celeste's newly restored 1919 Paris Merchant Bank if Charleston fails to break Savannah"],
                    "must_not_know": ["That Celeste's restored Paris bank holds a 1791 wax-stub matching Delfshaven Acquittance #NL-1791-09"],
                },
                "npc_celeste": {
                    "knows": [
                        "Van Dijk is invoking a 1790 General Average bond on De Maas",
                        "Her Beat 120 two-year censure remains intact while her 1919 Paris bank is free",
                    ],
                    "falsely_believes": ["Rotterdam will keep its claim restricted to Savannah and New Orleans without touching Paris"],
                    "hides": ["Uneasy memory of a Dutch maritime folder tucked inside her newly unlocked 1919 Paris bank vault"],
                    "must_not_know": ["That Van Dijk plans to petition against her Paris Merchant Bank within twenty-four hours"],
                },
                "npc_camille_bouchard": {
                    "knows": [
                        "Her grandfather's 1842 Bayou St. John ironwork inventory notes ballast iron stamped 'De Maas - Delfshaven 1791'",
                        "Her 1842 Gulf Sanctuary Annex stands inviolate under Exception 1",
                    ],
                    "falsely_believes": ["Charleston 1986 is only an old trade dispute rather than a deeply personal arson wound for Katarina"],
                    "hides": ["Fierce irritation at Van Dijk dismissing Creole ironwork provenance"],
                    "must_not_know": ["Details of Hollis Dockside Brokerage's two burned lighters yet"],
                },
            },
            "cause_and_effect": "Beat 194 tied Maas-Charleston to Rotterdam -> Because Willem van Dijk enters Beatrice's chambers serving the 1790 De Maas General Average salvage lien -> Camille's New Orleans ironwork memory gives Margot and Lukas an exact vessel and year ('De Maas - Delfshaven 1791') to hunt inside Whitaker Archive.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_willem_van_dijk",
                    "obvious_cliche_reaction": "Threaten violence or boast cartoonishly like a gothic villain.",
                    "original_chosen_reaction": "Show scrupulous respect for Bull Street and Camille's sanctuaries while dropping an ice-cold, legally devastating 1790 General Average bond.",
                    "new_light_reframe": "Establishes Rotterdam as an even colder, smarter mercantile adversary than Vienna.",
                    "voice_fingerprint_check": "Severe, understated Dutch admiralty jurist speaking in cargo jettison, compound percentages, and acquittances.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Growl an empty threat about fighting Van Dijk.",
                    "original_chosen_reaction": "Quietly cite his newly vacated Beat 23 Austrian customs bar, signaling Rotterdam cannot pin him to one continent anymore.",
                    "new_light_reframe": "Turns Season 3's hard-won personal victory into active Season 4 strategic leverage.",
                    "voice_fingerprint_check": "Dry, grounded century-old pragmatist who names exact ink and borders.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Recognizing Dutch admiralty double-entry precision sharpens her analytical hunger without making her reach for old shortcuts.",
                    "whole_life_pressure": "Stitches along her right forearm still ache faintly in cold winter air; two separate centuries just landed on one oak bench.",
                    "sensory_perceptions": {
                        "sight": "Heavy green Rotterdam admiralty wax shining on the 1790 De Maas parchment.",
                        "hearing": "Celeste's Parisian warning overlapping Camille's crisp New Orleans ironwork recall.",
                        "touch_and_kinesthetics": "Beat 59 scarred palm cool against oak rail; Gabriel's solid shoulder inches beside hers.",
                        "smell": "Dry sea wool, antique parchment, and river chill.",
                        "taste": "Faint lemon vervain.",
                    },
                    "triggered_memories": ["Hearing Pieter De Vries invoke Scheldt double-entry in Beat 152, now echoed in colder Dutch steel."],
                    "emotions": {
                        "surface_emotion": "razor_poised_attention",
                        "hidden_underlying_emotion": "fierce_satisfaction_watching_gabriel_stand_free_of_european_bars",
                    },
                    "needs": ["Search Whitaker Archive for 'De Maas - Delfshaven 1791'", "Track Bram Vermeer's Charleston movements"],
                    "intentions": "Await player move taking the vessel name straight to Margot Beauchamp and Lukas Steiner.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_willem_van_dijk",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four hundred ninety years of North Sea shipping law convince him every romantic alliance cracks once real compound ledgers bite.",
                    "whole_life_pressure": "Must coordinate Bram Vermeer's Monday Charleston hearing with his own Paris bank petition back in Geneva.",
                    "sensory_perceptions": {
                        "sight": "Beatrice Moreau's unblinking gaze and Gabriel's relaxed, unchained stance beside Katarina.",
                        "hearing": "Camille Bouchard-Dupre naming Delfshaven 1791 from Louisiana.",
                        "touch_and_kinesthetics": "Crisp stitched leather handle of his admiralty folio.",
                        "smell": "Polished oak and cool Savannah River salt.",
                        "taste": "Dry Dutch coffee.",
                    },
                    "triggered_memories": ["Signing the 1790 North Sea Salvage ledger in Rotterdam while winter sleet hammered the Maas."],
                    "emotions": {
                        "surface_emotion": "unhurried_admiralty_command",
                        "hidden_underlying_emotion": "sharp_note_of_caution_hearing_delfshaven_1791_spoken_aloud",
                    },
                    "needs": ["Keep Savannah pinned between Charleston and Rotterdam until his Paris petition lands"],
                    "intentions": "Exit chambers with spotless courtesy and cable Geneva regarding Celeste's restored 1919 Paris bank.",
                    "internal_monologue": "The New Orleans conservator knew the word Delfshaven. Interesting. Best not wait ninety polite days before locking down Celeste de Montclair's Paris bank.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Katarina's blunt promise of honest restitution to Harriet Hollis cleared the sharpest edge of her anger, letting her focus fully on Van Dijk.",
                    "whole_life_pressure": "Guarding both Bull Street and Clarisse's newly chartered Bi-River Endowment against a five-century Dutch syndic.",
                    "sensory_perceptions": {
                        "sight": "Van Dijk's spotless gray wool sleeve and green admiralty wax.",
                        "hearing": "Beatrice instructing them to bring 'De Maas' straight to Margot.",
                        "touch_and_kinesthetics": "Sapphire brooch cool against her throat; leather charter bag heavy at her hip.",
                        "smell": "Old vellum and harbor air.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Standing against Dietrich Hofmann in this exact room a month ago."],
                    "emotions": {
                        "surface_emotion": "composed_sovereign_grit",
                        "hidden_underlying_emotion": "protective_fire_defending_clarisses_public_endowment",
                    },
                    "needs": ["Match 'De Maas - Delfshaven 1791' inside Whitaker Archive before dusk"],
                    "intentions": "Head straight up Whitaker Street with Katarina and Gabriel.",
                    "internal_monologue": "He respects our brick walls because he plans to starve our endowment on paper instead. Let us see what Margot and Lukas pull out of Haus Bruckner's unsealed freight roll.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_bram_vermeer",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Two hundred forty years of managing Rotterdam's quiet Lowcountry marine reinsurance make him resentful of Van Dijk's high-handed cables.",
                    "whole_life_pressure": "Harriet Hollis just declined his polite lunch invitation, leaving him uneasy about what her father's 1986 tally book still shows.",
                    "sensory_perceptions": {
                        "sight": "Gray winter harbor light over Charleston's King Street Wharf.",
                        "hearing": "Container cranes clanking faintly across the Cooper River.",
                        "touch_and_kinesthetics": "Brass key to his private King Street Wharf annex cold in his pocket.",
                        "smell": "Harbor brine and dry cedar ledger boxes.",
                        "taste": "Bitter black tea.",
                    },
                    "triggered_memories": ["Signing off the quiet November 1986 Rotterdam duplicate payout while Hollis's piers still smelled of wet ash."],
                    "emotions": {
                        "surface_emotion": "smooth_charleston_factor_poise",
                        "hidden_underlying_emotion": "prickly_irritation_at_van_dijk_micromanaging_his_port",
                    },
                    "needs": ["Keep Commissioner Eleanor Rutledge focused strictly on Katarina's 1986 arson rather than Maas-Charleston's own books"],
                    "intentions": "Confirm Monday's docket order with Charleston Harbor Exchange's clerk without violating any mortal mind.",
                    "internal_monologue": "Van Dijk sits down in Savannah playing admiral while I keep Eleanor Rutledge's docket pointed straight at Katarina Petrova. As long as nobody inspects Policy 86-RTM-14's European wire side, Monday closes cleanly.",
                    "offscreen_activity": "In Charleston, culpable Rotterdam factor Bram Vermeer delivers Maas-Charleston's formal $410,000 loss abstract to Charleston Harbor Exchange's clerk for Monday's Jan 4 hearing while keeping his European payout ledger locked in his King Street Wharf annex.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_195_script},
        "player_handoff": {
            "active_dilemma": "Syndic Willem van Dijk just laid an authentic 1790 De Maas General Average 22% salvage lien against Savannah's Eighth Seat and Camille's Gulf Annex, yet Camille's 1842 ironwork notes mention 'De Maas - Delfshaven 1791'.",
            "prompt": "How do you pursue the 1791 Delfshaven trail at Whitaker Maritime Archive and confront Marcel's blunt concern over Charleston's threatened coastal freight holds?",
        },
    }

    # =========================================================================
    # BEAT 196: Whitaker Maritime Archive - The Harbor Tally at Whitaker Street
    # =========================================================================
    move_196 = (
        "Advancing three hours and ten minutes to Tuesday afternoon at 2:40 PM EST inside cedar-scented "
        "Whitaker Maritime Archive beside Gabriel and Helena, I lay Beatrice Moreau's certified copy "
        "of Van Dijk's 1790 De Maas charter cleanly onto the reading table before completely "
        "uncompelled Dr. Margot Beauchamp, Lukas Steiner, Owen Gallagher, Raymond Cleary, and Marcel. "
        "Refusing to dodge Marcel's dark scowl over Charleston's threatened coastal freight holds, "
        "I let him speak his piece straight in front of the room while asking Margot and Lukas "
        "whether Haus Bruckner's newly unsealed 1790 Atlantic freight roll mentions Delfshaven 1791."
    )

    beat_196_script = (
        "INT. WHITAKER MARITIME ARCHIVE - CEDAR READING ROOM - AFTERNOON (TUESDAY, DEC 29, 2026 - 2:40 PM EST)\n\n"
        "High windows drop pale winter sun over Haus Bruckner's unsealed 1790 freight folios. "
        "Before Margot flips a single page, uncompelled Marcel leans both palms hard on the cedar "
        "edge, staring dead level at Katarina without a trace of holiday warmth.\n\n"
        "MARCEL\n"
        "Hold the Dutch ship for sixty seconds, Margot. Let us clear the air right here on "
        "Whitaker Street instead of smiling politely over cider. Forty percent of Bay Street's "
        "winter coastal antique shipments clear through Charleston brokers. "
        + sc(
            "M",
            "person_or_agent",
            "npc_marcel",
            25,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "warm_chosen_family_pride -> blunt_protective_bay_street_friction",
                "knowledge_gained": "charleston_1986_hearing_threatens_bay_street_coastal_freight_clearance",
            },
            "Marcel bluntly challenged Katarina over Charleston's threat to Savannah's coastal freight",
        )
        + " Yesterday you gave me back my seventy-five thousand and my dividers clean. Today "
        "Charleston's Harbor Commissioners are threatening coastal holds over a warehouse fire you "
        "lit forty years ago! Tell me straight: are we paying for 1986 out of Bay Street's hide "
        "next Monday, or are you actually answering for it yourself?\n\n"
        "HELENA\n"
        "She answers for it herself, Marcel. She already told me this morning that Hollis Dockside "
        "Brokerage gets full honest restitution out of her own open ledger, zero Bay Street money "
        "touched. Now let Margot show you what Lukas just pulled out of Vienna's unsealed 1790 index.\n\n"
        "Dr. Margot Beauchamp taps a crisp brass pointer straight onto page forty-two of Haus "
        "Bruckner's unsealed 1790 Atlantic freight ledger beside Folio 1790-VII.\n\n"
        "MARGOT\n"
        "Look at Heinrich Bruckner's marginal ink dated March 1791, everyone! "
        + sc(
            "W",
            "object",
            "obj_1791_delfshaven_acquittance_index",
            50,
            {
                "spatial_location": "whitaker_maritime_archive_reading_table",
                "physical_condition": "unsealed_haus_bruckner_1791_marginal_note_proving_de_maas_salvage_paid_via_delfshaven_paris_acquittance",
                "ownership_possession": "authenticated_by_dr_margot_beauchamp_and_lukas_steiner",
            },
            "Margot Beauchamp and Lukas Steiner uncovered Heinrich Bruckner's 1791 marginal note proving Clarisse paid De Maas's salvage in full",
        )
        + " 'East Indiaman De Maas General Average Salvage settled in full via Paris Merchant "
        "Transfer, March 1791: Delfshaven Acquittance Number NL-1791-09, original counter-signed "
        "and remanded to Rotterdam Admiralty Vault.' Willem van Dijk is trying to bill Clarisse's "
        "public endowment twice for a salvage bond paid off two hundred thirty-five years ago!\n\n"
        "OWEN\n"
        "Aye, and notice those two words right beside Delfshaven: Paris Merchant Transfer! That "
        "means Madame Celeste's newly restored 1919 Paris bank may still hold the duplicate bank "
        "stub from 1791!\n\n"
        "RAYMOND\n"
        "And listen to what my Charleston shipping clerk just wired my phone, Miss Katarina. "
        "Bram Vermeer just lodged Maas-Charleston's four-hundred-ten-thousand-dollar loss brief "
        "at Charleston Harbor Exchange, AND Harriet Hollis flatly refused his lunch invitation "
        "half an hour ago. Whatever game Rotterdam is running in Charleston, Harriet Hollis is "
        "not marching to Vermeer's drum.\n\n"
        "MARCEL\n"
        "Fair enough, Katarina. Pay the Hollis family square in daylight, nail that Rotterdam "
        "underwriter's double-billing to the wall, and keep Bay Street open. And Lukas, remind "
        "your mother she still lands January tenth whether Dutch syndics like it or not."
    )

    beat_196 = {
        "turn_metadata": {
            "beat_id": 196,
            "scene_title": "The Harbor Tally at Whitaker Street",
            "location_id": "whitaker_maritime_archive",
            "in_world_timestamp": "2026-12-29T19:40:00Z",
            "in_world_day_label": "Tuesday, Dec 29, 2026 - 2:40 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 10 minutes",
            "calendar_check": "Advances monotonically +3h 10m from Beat 195 (2026-12-29T16:30:00Z -> 2026-12-29T19:40:00Z, Tue Dec 29 2:40 PM EST).",
            "why_cut_here": "Delivers grounded Bay Street friction from Marcel, exposes Van Dijk's double-billing via Heinrich Bruckner's 1791 marginal note (Delfshaven Acquittance #NL-1791-09 tied to Paris Merchant Transfer), and reveals Harriet Hollis's independent refusal of Vermeer.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Marcel demands straight assurance that Bay Street will not bleed for 1986; Katarina and Helena need archival proof breaking Rotterdam's 1790 lien.",
                    "what_if_they_fail": "Savannah's neighbor solidarity fractures while Van Dijk locks a bogus 22% lien onto the Bi-River Endowment.",
                    "why_now": "Six days remain to Charleston's Jan 4 docket, and Margot's 1791 marginal note points directly to Celeste's restored Paris bank.",
                },
                "value_charge_flip": "rotterdam_moral_claim: authentic_unpaid_bond -> proven_double_billing_scheme",
                "active_opposition_and_clock": "Charleston Jan 4 hearing (5.8 days) + Rotterdam 90-day audit; Van Dijk still holds the original #NL-1791-09 inside Rotterdam's own vault.",
                "someone_behaves_badly": "Marcel halts Margot's archival briefing to confront Katarina bluntly over Bay Street's coastal freight exposure.",
            },
            "core_problem": "IS: Heinrich Bruckner's 1791 index proves De Maas was paid in full via Delfshaven Acquittance #NL-1791-09, yet the original sits inside Rotterdam's own Admiralty Vault; SHOULD: Savannah needs independent corroboration from Celeste's restored 1919 Paris bank while winning Charleston cleanly in daylight.",
            "pressure_and_dilemma": "Even knowing Van Dijk is double-billing does not void his 1790 bond without physical proof from Paris or Rotterdam, and Charleston's Jan 4 hearing hits first.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Margot and Lukas uncover 1791 Acquittance #NL-1791-09 linking Clarisse's payment directly to Celeste's Paris bank records (Exception 1 defense taking shape).",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Raymond confirms Vermeer filed Maas-Charleston's $410k loss brief while uncompelled Harriet Hollis kept her independence.",
                },
            ],
            "who_knows_what": {
                "npc_marcel": {
                    "knows": [
                        "Charleston's Jan 4 hearing threatens 40% of Bay Street's winter coastal freight",
                        "Katarina committed to paying Hollis Dockside Brokerage's honest restitution from her own open ledger",
                    ],
                    "falsely_believes": ["This is a clean commercial maritime fraud case with zero supernatural factors behind Vermeer"],
                    "hides": ["Genuine lingering fatigue after two months of non-stop port crises"],
                    "must_not_know": ["That Bram Vermeer and Willem van Dijk are centuries-old immortals"],
                },
                "npc_margot_beauchamp": {
                    "knows": [
                        "Heinrich Bruckner logged Delfshaven Acquittance #NL-1791-09 paid in full via Paris Merchant Transfer in March 1791",
                        "Frau Ingrid Steiner arrives Jan 10 to restore Whitaker's 1790 bindings",
                    ],
                    "falsely_believes": ["A certified copy of a Paris bank stub alone will make Rotterdam drop its claim politely"],
                    "hides": ["Fierce academic thrill catching a five-century shipping cartel double-billing"],
                    "must_not_know": ["That Van Dijk is already drafting a Geneva attachment against Celeste's Paris bank tonight"],
                },
                "npc_raymond_cleary": {
                    "knows": [
                        "Bram Vermeer formally filed Maas-Charleston's $410,000 loss brief in Charleston",
                        "Harriet Hollis turned down Vermeer's lunch invitation half an hour ago",
                    ],
                    "falsely_believes": ["Harriet Hollis might welcome Katarina's apology quickly once she hears restitution is offered"],
                    "hides": ["Quiet pride that his Charleston shipping contacts still answer on the first ring"],
                    "must_not_know": ["How fiercely Harriet Hollis resents Katarina's 1986 fire"],
                },
            },
            "cause_and_effect": "Beat 195 gave Whitaker Archive the exact vessel name 'De Maas - Delfshaven 1791' -> Because Margot and Lukas cross-indexed Haus Bruckner's unsealed freight roll -> They uncover Delfshaven Acquittance #NL-1791-09 pointing straight to Celeste's restored Paris Merchant Bank.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcel",
                    "obvious_cliche_reaction": "Stay quiet in the background while archivists talk.",
                    "original_chosen_reaction": "Interrupt Margot for sixty seconds to put Bay Street's real winter freight stakes straight on the cedar table before Katarina.",
                    "new_light_reframe": "Grounds Season 4's high-finance stakes in working Savannah livelihoods.",
                    "voice_fingerprint_check": "Direct, unsentimental Savannah shopkeeper protecting his crates and accepting square answers.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "obvious_cliche_reaction": "Repeat Margot's finding without adding anything.",
                    "original_chosen_reaction": "Catch 'Paris Merchant Transfer' instantly and connect it straight to Celeste's restored bank.",
                    "new_light_reframe": "Gives Season 1's Scottish registrar crisp continuing utility in Season 4.",
                    "voice_fingerprint_check": "Alert Edinburgh archival cadence spotting banking provenance.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Marcel holding her to plain daylight accountability instead of flinching feels strangely steadying compared to centuries of people fearing her.",
                    "whole_life_pressure": "Must wire Celeste to search her newly unlocked Paris vault while preparing for Monday's drive north to Charleston.",
                    "sensory_perceptions": {
                        "sight": "Heinrich Bruckner's cramped 1791 iron-gall marginalia reading 'NL-1791-09' beneath Margot's brass pointer.",
                        "hearing": "Marcel's heavy palms landing flat on cedar wood.",
                        "touch_and_kinesthetics": "Right-forearm bandage neat under charcoal wool.",
                        "smell": "Aged cedar drawers, bookcloth, and cold rain misting the glass.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Standing at Marcel's mahogany counter in Beat 150 when he asked for honest odds instead of sugar."],
                    "emotions": {
                        "surface_emotion": "grounded_unflinching_clarity",
                        "hidden_underlying_emotion": "quiet_respect_for_neighbors_who_speak_straight",
                    },
                    "needs": ["Alert Celeste to check her Paris vault for #NL-1791-09", "Spend one unmasked evening home with Gabriel before the Charleston road"],
                    "intentions": "Await player move closing Tuesday night at Forsyth gallery before New Year's.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Having his mind wholly his own makes speaking bluntly to a five-hundred-year-old neighbor a point of earned dignity.",
                    "whole_life_pressure": "Three antique brass shipments from Charleston brokers are scheduled to dock January 6.",
                    "sensory_perceptions": {
                        "sight": "Helena stepping cleanly in with Katarina's restitution pledge without hiding behind legal fog.",
                        "hearing": "Margot reading Heinrich Bruckner's 1791 double-billing proof aloud.",
                        "touch_and_kinesthetics": "Warm cedar rail solid under both palms; unslung left shoulder holding strong.",
                        "smell": "Cedar oil and coffee.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Signing his $75,000 wire to save Camille's studio ten days ago."],
                    "emotions": {
                        "surface_emotion": "blunt_protective_bay_street_friction",
                        "hidden_underlying_emotion": "solid_neighborly_trust_once_given_a_straight_answer",
                    },
                    "needs": ["Keep Bay Street coastal shipments moving cleanly past Jan 4"],
                    "intentions": "Return to his Bay Street shop and keep Lukas's Jan 10 welcome plans on track.",
                    "internal_monologue": "She did not blink and she did not spin me a fairy tale. If she pays the Hollis family square and nails Rotterdam's double-billing, Bay Street stands behind her.",
                },
                {
                    "character_id": "npc_margot_beauchamp",
                    "entity_type": "human",
                    "unconscious_effects": "Freshly funded by Clarisse's Bi-River Endowment, defending Whitaker's archives against Rotterdam feels deeply personal.",
                    "whole_life_pressure": "Preparing archival conservation benches ahead of Frau Ingrid Steiner's Jan 10 arrival from Vienna.",
                    "sensory_perceptions": {
                        "sight": "Clean 1791 ink line linking De Maas directly to Paris Merchant Transfer #NL-1791-09.",
                        "hearing": "Owen Gallagher's crisp Scottish chime catching the Paris lead immediately.",
                        "touch_and_kinesthetics": "Cool brass pointer steady in her hand.",
                        "smell": "Old vellum and cedar dust.",
                        "taste": "Spiced tea.",
                    },
                    "triggered_memories": ["Pulling Clarisse's 1790 counterfoil out of Crate Nine with Helena."],
                    "emotions": {
                        "surface_emotion": "sharp_archival_triumph",
                        "hidden_underlying_emotion": "fierce_resolve_to_keep_the_endowment_untouched",
                    },
                    "needs": ["Send certified scans of Heinrich Bruckner's 1791 margin to Celeste in Paris and Camille in New Orleans"],
                    "intentions": "Prepare certified plates for Beatrice's docket immediately.",
                    "internal_monologue": "Two hundred thirty-five years paid in full, and Rotterdam still tried to bill us twice. Let us see what Madame de Montclair pulls out of Paris.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Honoring her Beat 120 censure cleanly has sharpened her appreciation for private Paris archival leverage.",
                    "whole_life_pressure": "Re-inventorying a century of dormant 1919 Paris Merchant Bank boxes now back in her custody.",
                    "sensory_perceptions": {
                        "sight": "Snow misting outside her Paris bank's tall limestone windows.",
                        "hearing": "Encrypted Geneva diplomatic bell chiming late at night.",
                        "touch_and_kinesthetics": "Cool iron vault key resting in her gloved hand.",
                        "smell": "Old French rag ledgers and beeswax.",
                        "taste": "Dry Bordeaux.",
                    },
                    "triggered_memories": ["Unlocking her Paris bank cleanly on Dec 26 after Henrik Lindholm turned the dual key."],
                    "emotions": {
                        "surface_emotion": "cool_parisian_vigilance",
                        "hidden_underlying_emotion": "growing_suspicion_that_van_dijk_is_not_finished_with_paris",
                    },
                    "needs": ["Check her restored 1919 Paris vault for any 1791 Delfshaven stub"],
                    "intentions": "Pull her 1790-1792 maritime transfer boxes before dawn.",
                    "internal_monologue": "Willem van Dijk never crosses an ocean for a single port. If Clarisse paid De Maas through Paris in 1791, my newly opened vault holds the receipt, and Willem knows it too.",
                    "offscreen_activity": "Inside her newly restored 1919 Paris Merchant Bank vault, Celeste unlocks the 1790-1792 maritime transfer cabinets while Geneva logs an incoming midnight filing from Willem van Dijk.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_196_script},
        "player_handoff": {
            "active_dilemma": "Margot and Lukas just proved De Maas's 1790 salvage bond was paid in full in March 1791 via Paris Merchant Transfer (Delfshaven Acquittance #NL-1791-09), while Marcel held you to straight daylight accountability over Charleston's Jan 4 hearing.",
            "prompt": "After wiring Margot's 1791 margin straight to Celeste in Paris, how do you spend Tuesday night at home with Gabriel before the new year and Charleston's road open?",
        },
    }

    return [
        (move_193, beat_193),
        (move_194, beat_194),
        (move_195, beat_195),
        (move_196, beat_196),
    ]


def _build_beats_197_to_200() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 197-200: earned hearthlit night before the Charleston road fading into
    Celeste's Paris alert; New Year wire inside Bull Street studio revealing Celeste's 1791
    Paris wax-stub and Camille's Vermeer wharf lead; arriving openly in Charleston to face
    uncompelled Commissioner Eleanor Rutledge; and meeting uncompelled Harriet Hollis on
    King Street Wharf to own 1986 face-to-face."""

    # =========================================================================
    # BEAT 197: Forsyth Gallery - Before the North Road (Intimacy #1 + Fade)
    # =========================================================================
    move_197 = (
        "Advancing eight hours and five minutes to Tuesday night at 10:45 PM EST inside our hearthlit "
        "Forsyth Square upstairs gallery after wiring Margot's 1791 Delfshaven margin straight to "
        "Celeste in Paris and checking my neatly dressed Bayou St. John right-forearm stitches, "
        "I lay Gabriel's Beat 23 vacated Austrian customs decree beside his closed Beat 1 silver "
        "pocket watch and our brass house key. Stepping close into Gabriel's unhurried embrace "
        "before we drive north into Charleston's ghosts, I guide his warm palms beneath my silk "
        "collar as slow kisses trace jaw, throat, collarbone, and parted lips in quiet shared "
        "breath and equal weight, before letting the night fade cleanly to black into Wednesday "
        "morning at 8:10 AM EST as Celeste's Paris wire chimes beside steaming black chicory."
    )

    beat_197_script = (
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (TUESDAY, DEC 29, 2026 - 10:45 PM EST)\n\n"
        "Low hearthfire warms Gabriel's vacated Austrian stamp, closed silver watch, and solid brass "
        "house key. Gabriel slips dark wool carefully past Katarina's stitched right forearm and "
        "cups her cheek in both warm palms. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "forsyth_gallery",
                "emotional": "grounded_unflinching_clarity -> unguarded_hearthlit_tenderness_before_charleston",
            },
            "Katarina met Gabriel in unguarded consenting closeness before facing Charleston 1986 together",
        )
        + "\n\nGABRIEL\n"
        "You took Helena's heat this morning and Marcel's grit this afternoon without hiding behind "
        "one single velvet dodge, Katarina. Forty years I walked past Charleston's burned planks "
        "wondering if you were ash, and next Sunday we drive straight across Cooper River side "
        "by side under our own names.\n"
        "Stop measuring miles until sunrise, love. Let my lips stay slow along your jaw and down "
        "the warm line of your neck, kissing soft across your collarbone while my palms smooth "
        "warm down your waist and back beneath silk. Easy over your right forearm bandage and "
        "those knitted left ribs; feel how steady your breath runs against my mouth when neither "
        "of us holds back a single inch.\n\n"
        "Katarina rests her Beat 59 scarred left palm warm across his chest over his permanent "
        "silver rib line, tilting softly into his unhurried kisses in amber firelight.\n\n"
        "GABRIEL\n"
        "No Dutch syndics at this sill tonight, no 1986 smoke, no exit bags under oak boards. "
        "Just warm skin, slow touch, and your lips parted soft against mine until morning finds us.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - MORNING (WEDNESDAY, DEC 30, 2026 - 8:10 AM EST / 2:10 PM CET)\n\n"
        "Winter sun stripes two steaming chicory mugs beside the desk as Beatrice's encrypted "
        "receiver chimes sharp from Paris. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "forsyth_gallery",
                "emotional": "taut_clear_eyed_readiness -> anchored_unflinching_morning_parity",
                "knowledge_gained": "van_dijk_moved_overnight_to_link_celestes_1919_paris_bank_to_de_maas",
            },
            "Gabriel woke beside Katarina to Celeste's urgent Paris warning about Willem van Dijk",
        )
        + "\n\nCELESTE (V.O.)\n"
        "Drink your chicory fast, Katarina, because Margot Beauchamp's 1791 margin just saved me "
        "from walking into a Dutch trap blind! Six hours ago Willem van Dijk filed a formal Geneva "
        "notice linking my newly restored 1919 Paris Merchant Bank to De Maas's 1790 General "
        "Average chain, claiming my Paris ledger acted as clearing agent in 1791! "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            25,
            {
                "location": "paris_1919_merchant_bank",
                "emotional": "sharp_tactical_alarm_over_rotterdam -> fierce_parisian_counter_resolve",
                "knowledge_gained": "van_dijk_filed_geneva_notice_linking_paris_1919_bank_to_de_maas_1791",
            },
            "Celeste discovered Willem van Dijk linking her restored 1919 Paris bank to De Maas's 1790 salvage claim",
        )
        + " Keep your two-year censure smirk to yourself, Gabriel; I am tearing open my 1791 "
        "Paris mahogany vault boxes today and calling Bull Street Saturday morning once New Year's "
        "clears. Do not lose Charleston before I finish counting French wax!\n\n"
        "GABRIEL\n"
        "Well, there goes any doubt why Van Dijk blinked when Camille said Delfshaven yesterday. "
        "Three quiet days to let your right forearm stitches come out cleanly, pull Arthur's "
        "restitution numbers together, and hear what Celeste digs out of Paris Saturday before we "
        "head north to Charleston."
    )

    beat_197 = {
        "turn_metadata": {
            "beat_id": 197,
            "scene_title": "Before the North Road",
            "location_id": "forsyth_gallery",
            "in_world_timestamp": "2026-12-30T13:10:00Z",
            "in_world_day_label": "Wednesday, Dec 30, 2026 - 8:10 AM EST / 2:10 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "17 hours 30 minutes",
            "calendar_check": "Advances monotonically +17h 30m from Beat 196 (2026-12-29T19:40:00Z -> 2026-12-30T13:10:00Z, opening Tue Dec 29 10:45 PM EST and fading cleanly to Wed Dec 30 8:10 AM EST).",
            "why_cut_here": "Delivers Season 4 Act I's first earned 50% soft-erotic / 50% fade-to-black adult intimacy beat honoring scarred equal parity, then snaps straight into Van Dijk's ruthless escalation linking Celeste's restored 1919 Paris Merchant Bank to Rotterdam's 1790 claim.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel claim one honest, unarmored night before confronting 1986's ghosts, while Celeste needs time to search Paris before Van Dijk locks her bank.",
                    "what_if_they_fail": "Van Dijk traps Celeste's newly restored Paris bank inside Rotterdam's 1790 lien while Charleston drains Savannah's attention.",
                    "why_now": "Van Dijk reacted within hours of hearing Camille name 'Delfshaven 1791' in Beat 195.",
                },
                "value_charge_flip": "hearthlit_peace: + -> abruptly_widened_to_paris",
                "active_opposition_and_clock": "Van Dijk moving on Celeste's Paris Merchant Bank; Charleston Jan 4 sitting five days away.",
                "someone_behaves_badly": "Celeste snaps across the morning wire preemptively mocking Gabriel's censure smile while demanding Savannah not fumble Charleston.",
            },
            "core_problem": "IS: Rotterdam is not waiting passively on its 90-day clock and just put Celeste's newly restored 1919 Paris bank directly into its crosshairs; SHOULD: Honest partnership across Savannah, New Orleans, and Paris must hold steady through both fronts.",
            "pressure_and_dilemma": "Katarina and Gabriel must keep focus on Monday's Charleston hearing without letting Van Dijk isolate Celeste in Paris before her 1791 ledger search finishes.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Van Dijk formally tied Celeste's restored 1919 Paris Merchant Bank to De Maas's 1791 clearing chain via Geneva notice.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Five days remain to Monday Jan 4's Charleston preliminary accounting; zero innocent mortals may be compelled.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Katarina is walking back into Charleston beside him completely unmasked",
                        "Willem van Dijk just filed a Geneva notice linking Celeste's Paris bank to De Maas",
                    ],
                    "falsely_believes": ["Celeste's Paris vault may hold the complete signed 1791 Delfshaven Acquittance itself"],
                    "hides": ["Deep quiet awe feeling Katarina wholly steady beside him despite Charleston looming"],
                    "must_not_know": ["That only a partial 1791 wax-stub sits in Paris while the signed original remains inside Rotterdam's own vault"],
                },
                "npc_celeste": {
                    "knows": [
                        "Van Dijk filed a Geneva notice linking her newly restored 1919 Paris Merchant Bank to De Maas",
                        "Her Beat 120 two-year enforcement censure remains strictly in force",
                    ],
                    "falsely_believes": ["Finding the 1791 Paris bank stub alone will keep Rotterdam from demanding personal appearance in Europe"],
                    "hides": ["Stinging indignation that she barely enjoyed four days of owning her Paris bank free before Rotterdam knocked"],
                    "must_not_know": ["What Camille and Maître Broussard are about to uncover about Bram Vermeer's Sunday Charleston routine"],
                },
            },
            "cause_and_effect": "Beat 196 uncovered Paris Merchant Transfer #NL-1791-09 -> Because Van Dijk anticipated that exact link the instant Camille said Delfshaven -> Celeste wakes Forsyth gallery Wednesday morning reporting Rotterdam's Geneva notice against her restored 1919 Paris bank.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Deliver a generic vow to protect Katarina from Charleston.",
                    "original_chosen_reaction": "Meet her as an equal carrying his own forty-year Charleston wound, praising how she took Helena's and Marcel's blunt fire without slipping back into velvet.",
                    "new_light_reframe": "Makes their intimacy rooted in real character growth across 197 beats.",
                    "voice_fingerprint_check": "Warm, direct, scarred-equal Southern cadence referencing concrete props and forty years of history.",
                },
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Ask politely for help saving her Paris bank.",
                    "original_chosen_reaction": "Bark crisp Parisian orders over morning chicory while tearing open her own 1791 mahogany boxes.",
                    "new_light_reframe": "Keeps Celeste fiercely proud and unsentimental even as an ally.",
                    "voice_fingerprint_check": "Brisk, aristocratic, four-century French command.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Facing Charleston alongside Gabriel instead of fleeing south alone heals a forty-year internal split.",
                    "whole_life_pressure": "Bayou St. John right-forearm stitches come out before Saturday; Charleston opens in five days.",
                    "sensory_perceptions": {
                        "sight": "Amber firelight warming Gabriel's Beat 59 silver rib scar and closed Beat 1 pocket watch, giving way to pale Wednesday morning sun.",
                        "hearing": "Crackling oak logs giving way to Celeste's sharp French cadence over morning static.",
                        "touch_and_kinesthetics": "Warm palms along waist and collarbone; fresh bandage carefully respected.",
                        "smell": "Woodsmoke, dark silk, and morning chicory.",
                        "taste": "Black chicory coffee.",
                    },
                    "triggered_memories": ["Beat 191's homecoming hearth and Beat 13's first bolted-door night in this exact gallery."],
                    "emotions": {
                        "surface_emotion": "unguarded_hearthlit_tenderness_before_charleston",
                        "hidden_underlying_emotion": "fierce_certainty_that_she_is_never_running_again",
                    },
                    "needs": ["Get stitches removed cleanly before Saturday", "Hear Celeste's Paris vault findings on Jan 2"],
                    "intentions": "Await player move advancing cleanly into Saturday Jan 2, 2027 inside Bull Street studio.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Having zero Austrian customs bars left lets him relax into domestic parity without a shadow hanging over the calendar.",
                    "whole_life_pressure": "Balancing honest care for Katarina's healing forearm against the coming Charleston confrontation.",
                    "sensory_perceptions": {
                        "sight": "Morning light catching two chicory mugs and Beatrice's glowing green receiver.",
                        "hearing": "Celeste's crisp Parisian volley cutting across Savannah quiet.",
                        "touch_and_kinesthetics": "Warm linen collar buttoned over his Beat 59 scar; Beat 182 forearm graze nearly faded.",
                        "smell": "Chicory, hearth ash, and winter river air.",
                        "taste": "Rich black coffee.",
                    },
                    "triggered_memories": ["Standing on King Street Wharf in 1986 believing she was gone forever."],
                    "emotions": {
                        "surface_emotion": "anchored_unflinching_morning_parity",
                        "hidden_underlying_emotion": "quiet_resolve_to_stand_beside_her_on_charleston_brick",
                    },
                    "needs": ["Keep Katarina steady through Saturday's Paris briefing and Sunday's drive north"],
                    "intentions": "Help Arthur prepare transparent civil restitution figures before Saturday.",
                    "internal_monologue": "Forty years ago Charleston broke us. This week we walk straight back onto that wharf together, and Willem van Dijk is about to learn what free people look like.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_camille_bouchard",
                    "entity_type": "human",
                    "unconscious_effects": "Fiercely protective of her newly chartered Gulf Sanctuary Annex and irritated by Van Dijk's dismissal of Creole ironwork.",
                    "whole_life_pressure": "Balancing Tulane's spring ironwork chair planning with digging out 1986 Gulf-Charleston coastal shipping records alongside Maître Broussard.",
                    "sensory_perceptions": {
                        "sight": "Stacks of 1986 Mississippi-to-Charleston marine manifest cards spread under her Garden District lamp.",
                        "hearing": "Rain ticking against her forged 1842 iron courtyard gate.",
                        "touch_and_kinesthetics": "Cool brass magnifying glass in her fingers.",
                        "smell": "Forge oil, vervain, and damp paper.",
                        "taste": "Chicory with milk.",
                    },
                    "triggered_memories": ["Willem van Dijk calling her grandfather's 1842 ironwork notes 'charming family ironmongery'."],
                    "emotions": {
                        "surface_emotion": "focused_creole_determination",
                        "hidden_underlying_emotion": "sharp_delight_finding_bram_vermeers_name_on_a_1986_gulf_manifest",
                    },
                    "needs": ["Verify Vermeer's 1986 coastal manifest and his Charleston annex routine with Maître Broussard before Saturday's wire"],
                    "intentions": "Bring verified 1986 Maas-Charleston proof to Helena's Saturday morning three-city call.",
                    "internal_monologue": "Calling my grandfather's shop ironmongery was a mistake, Syndic van Dijk. Look whose name just turned up on a 1986 Gulf-to-Charleston shipping ledger.",
                    "offscreen_activity": "Inside her consecrated 1842 Gulf Sanctuary Annex, uncompelled Camille and Maître Simone Broussard pull a 1986 coastal manifest tying Bram Vermeer to Maas-Charleston Policy #86-RTM-14 and his solitary Sunday wharf routine.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_197_script},
        "player_handoff": {
            "active_dilemma": "Willem van Dijk just moved in Geneva to tie Celeste's newly restored 1919 Paris Merchant Bank to De Maas's 1790 claim while Celeste tears open her 1791 Paris boxes ahead of Saturday Jan 2.",
            "prompt": "How do you open Saturday morning's three-city New Year briefing under Helena's Bull Street lamp with your Bayou St. John stitches freshly healed?",
        },
    }

    # =========================================================================
    # BEAT 198: Bull Street Studio - The Paris Vault and the New Year Wire
    # =========================================================================
    move_198 = (
        "Advancing three days and two hours into the new year to Saturday morning, January 2, 2027 "
        "at 10:20 AM EST inside Helena's sunlit Bull Street studio after a Savannah clinic cleanly "
        "removed my Bayou St. John right-forearm stitches, I roll my charcoal wool cuff down over "
        "the neat pale-pink iron line and join Gabriel, Sovereign Eighth Peer Helena, Magistrate "
        "Beatrice Moreau, and uncompelled Arthur Pendelton around the three-city diplomatic speaker. "
        "Opening the live link to Celeste inside her restored 1919 Paris Merchant Bank and Dr. "
        "Camille Bouchard-Dupre at New Orleans's Gulf Sanctuary Annex, I ask both women straight "
        "what 1791 Paris ink and 1986 Gulf ledgers put in our hands before tomorrow's drive to Charleston."
    )

    beat_198_script = (
        "INT. HELENA'S BULL STREET ART RESTORATION STUDIO - MORNING (SATURDAY, JAN 2, 2027 - 10:20 AM EST / 9:20 AM CST / 4:20 PM CET)\n\n"
        "Crisp January sun warms pine benches smelling of lemon vervain as Katarina's newly "
        "unstitched right forearm rests beside Helena's sapphire brooch and Beatrice's glowing "
        "three-city speaker. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "savannah_art_restoration_studio",
                "medical_injury": "beat_59_silver_left_palm_scar_plus_beat_119_left_rib_scar_plus_healed_bayou_iron_scar_right_forearm",
                "emotional": "unguarded_hearthlit_tenderness_before_charleston -> sharp_new_year_strategic_focus",
            },
            "Katarina's Bayou St. John right-forearm stitches came out cleanly leaving a pale-pink scar line entering 2027",
        )
        + "\n\nCELESTE (V.O.)\n"
        "Happy New Year from Paris, where my two-year censure stays bolted neatly on the wall "
        "while Willem van Dijk tries chewing on my newly freed bank! Look at the high-resolution "
        "scan just hitting Beatrice's printer: Paris Merchant Bank Vault Stub NL-1791-09, dated "
        "March fourteenth, 1791! "
        + sc(
            "W",
            "object",
            "obj_1791_paris_acquittance_stub",
            50,
            {
                "spatial_location": "paris_1919_merchant_bank_and_savannah_printer",
                "physical_condition": "authentic_1791_paris_wax_stub_proving_de_maas_payment_referencing_rotterdam_vault_original",
                "ownership_possession": "authenticated_by_celeste_de_montclair_in_private_paris_custody",
            },
            "Celeste transmitted the authentic 1791 Paris Bank wax-stub #NL-1791-09 proving Clarisse paid De Maas in full",
        )
        + " Clarisse Bouchard wired twenty-two thousand Dutch guilders through my Paris house to "
        "retire De Maas's General Average bond completely! Only hear the bitter catch, Helena: "
        "this is the counterfoil stub. Under 1790 North Sea admiralty law, the sole wet-ink "
        "original Acquittance was returned to Rotterdam's Scheepvaartkwartier Admiralty Vault, "
        "where Willem van Dijk holds the key!\n\n"
        "HELENA\n"
        "So our Paris stub proves Van Dijk is lying through his teeth, yet to extinguish his "
        "twenty-two-percent salvage lien legally, somebody still has to force Rotterdam's own "
        "Admiralty Vault open in daylight. Now tell us what New Orleans found, Camille.\n\n"
        "CAMILLE (V.O.)\n"
        "Something sharp enough to ruin Bram Vermeer's Monday morning! Uncompelled Maître Simone "
        "Broussard and I pulled the 1986 Gulf-to-Charleston marine reinsurance register from "
        "Orleans Parish maritime archives. Policy Eighty-Six-RTM-Fourteen was NOT an uncompensated "
        "loss! "
        + sc(
            "M",
            "person_or_agent",
            "npc_camille_bouchard",
            25,
            {
                "location": "nola_camille_workshop",
                "emotional": "luminous_sovereign_relief -> sharp_vindicated_creole_precision",
                "knowledge_gained": "bram_vermeer_filed_duplicate_european_reinsurance_claim_on_policy_86_rtm_14",
            },
            "Camille and Maître Broussard uncovered Gulf manifest references linking Bram Vermeer to duplicate European claims on Policy #86-RTM-14",
        )
        + " Three weeks after your October 1986 Charleston fire, Bram Vermeer filed a duplicate "
        "marine-fire reimbursement through Rotterdam's Maas exchange for four hundred ten thousand "
        "dollars while denying Hollis Dockside Brokerage a single penny! Better yet, Broussard's "
        "Charleston cousin confirmed Vermeer audits his private King Street Wharf timber annex "
        "strictly alone every Sunday evening after six-thirty, zero mortal dockworkers within "
        "three blocks, and his old Rotterdam guild motto sits stamped over the brass lintel: "
        "'De Maas Weighs Every Florin Twice.'\n\n"
        "ARTHUR\n"
        "Wait a second, everyone. Before anybody starts admiring Sunday evening schedules, my "
        "restitution draft for Harriet Hollis is clean and ready: sixty-four thousand dollars "
        "indexed honestly from her father's two 1986 coastal lighters, paid straight from Miss "
        "Katarina's private Savannah account, zero public endowment touched. Walk into Charleston "
        "tomorrow clean first, Katarina; win Eleanor Rutledge on truth before anything else.\n\n"
        "GABRIEL\n"
        "Arthur is right. We drive north tomorrow morning under our own real names, face "
        "Commissioner Rutledge and Harriet Hollis in broad daylight first, and keep every single "
        "card on the table before dusk."
    )

    beat_198 = {
        "turn_metadata": {
            "beat_id": 198,
            "scene_title": "The Paris Vault and the New Year Wire",
            "location_id": "savannah_art_restoration_studio",
            "in_world_timestamp": "2027-01-02T15:20:00Z",
            "in_world_day_label": "Saturday, Jan 2, 2027 - 10:20 AM EST / 9:20 AM CST / 4:20 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "3 days 2 hours 10 minutes",
            "calendar_check": "Advances monotonically into 2027 (2026-12-30T13:10:00Z -> 2027-01-02T15:20:00Z, Sat Jan 2, 2027 10:20 AM EST). 8 days remain to Frau Ingrid Steiner's Jan 10 arrival; 47h 10m remain to Mon Jan 4 9:30 AM Charleston sitting.",
            "why_cut_here": "Crosses cleanly into January 2027 with Katarina's Bayou St. John forearm healed to a pale-pink scar, delivers Celeste's 1791 Paris stub proving Rotterdam's double-billing (while setting up the need to go to Rotterdam's vault in Act II), and plants Camille's intelligence on Bram Vermeer's 1986 duplicate payout and solitary Sunday wharf routine.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina, Helena, and Gabriel need actionable proof for both Rotterdam 1790 and Charleston 1986 before driving north tomorrow.",
                    "what_if_they_fail": "Rotterdam keeps #NL-1791-09 buried in Europe while Vermeer uses Monday's Charleston hearing to paint Katarina as an unrepentant arsonist.",
                    "why_now": "Less than forty-eight hours remain until Eleanor Rutledge opens Charleston Harbor Exchange on Jan 4.",
                },
                "value_charge_flip": "archival_blindness: dark -> dual_leads_armed_for_charleston_and_rotterdam",
                "active_opposition_and_clock": "Charleston Jan 4 hearing in 47 hours; Van Dijk holding original #NL-1791-09 in Rotterdam while eyeing Celeste's Paris bank.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Celeste's Paris stub proves Van Dijk is double-billing yet cannot open Rotterdam's vault from afar, and Camille's Gulf index proves Vermeer collected $410k in 1986 duplicate fire payouts yet the original payout ledger sits locked in Vermeer's Charleston annex; SHOULD: Honoring daylight restitution for Harriet Hollis must come first before touching a culpable rival.",
            "pressure_and_dilemma": "Arthur insists on transparent restitution to Harriet Hollis first, while proving Vermeer's $410k duplicate payout in time for Monday morning requires either Vermeer's own ledger or a surgical gambit that never touches a mortal.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Celeste's authentic 1791 Paris wax-stub #NL-1791-09 proves Clarisse paid 22,000 guilders in full, shifting the fight toward forcing Rotterdam's Admiralty Vault open.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "47h 10m to Mon Jan 4 sitting; Arthur drafted an honest $64,000 indexed private restitution package for Harriet Hollis while Camille exposed Vermeer's duplicate $410k payout.",
                },
            ],
            "who_knows_what": {
                "npc_celeste": {
                    "knows": [
                        "Her 1919 Paris bank vault holds counterfoil stub #NL-1791-09 proving Clarisse paid 22,000 Dutch guilders in March 1791",
                        "The sole wet-ink original Acquittance sits inside Rotterdam's Scheepvaartkwartier Admiralty Vault",
                    ],
                    "falsely_believes": ["Willem van Dijk will stay in Savannah or Geneva rather than flying straight to Charleston Monday"],
                    "hides": ["Quiet pride that her restored Paris bank just proved indispensable to Savannah"],
                    "must_not_know": ["That Van Dijk is already boarding a coastal launch to Charleston for Monday morning"],
                },
                "npc_camille_bouchard": {
                    "knows": [
                        "Orleans Parish 1986 maritime records link Bram Vermeer to a duplicate $410,000 Rotterdam claim on Policy #86-RTM-14",
                        "Vermeer audits his King Street Wharf annex alone Sundays after 6:30 PM under the motto 'De Maas Weighs Every Florin Twice'",
                    ],
                    "falsely_believes": ["Savannah will only use legal subpoenas to expose Vermeer's ledger"],
                    "hides": ["Wry satisfaction handing Rotterdam a genuine New Orleans headache"],
                    "must_not_know": ["Whether Katarina will plant a surgical guild rule on culpable immortal Vermeer Sunday dusk"],
                },
                "npc_helena": {
                    "knows": [
                        "Arthur prepared a $64,000 honest indexed restitution draft from Katarina's private account for Harriet Hollis",
                        "Camille just handed Katarina an exact Sunday 6:30 PM solo target window on Bram Vermeer",
                    ],
                    "falsely_believes": ["Katarina will automatically discuss any Vermeer gambit openly first, yet she stays alert to enforce Beat 163's written off-switch oath"],
                    "hides": ["Quiet vigilance watching Katarina's eyes the second Camille read Vermeer's Dutch motto aloud"],
                    "must_not_know": ["That Willem van Dijk carries Katarina's genuine 1986 Charleston alias warrant to counter Vermeer"],
                },
            },
            "cause_and_effect": "Beat 197 sent Celeste into her newly restored 1919 Paris vault -> Because Celeste uncovered 1791 counterfoil stub #NL-1791-09 while Camille traced Bram Vermeer's 1986 duplicate $410k payout and Sunday wharf schedule -> Savannah's circle prepares to drive openly into Charleston Sunday morning carrying honest $64,000 restitution for Harriet Hollis.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_arthur_pendelton",
                    "obvious_cliche_reaction": "Focus purely on fighting Vermeer's legal brief.",
                    "original_chosen_reaction": "Put Harriet Hollis's $64,000 indexed private restitution draft straight in front of Katarina first, insisting moral honesty comes before counterattacks.",
                    "new_light_reframe": "Anchors the season's craft-and-accountability ethic in concrete Georgia law.",
                    "voice_fingerprint_check": "Steady Oglethorpe Square lawyer counting exact indexed dollars and keeping public trust clean.",
                },
                {
                    "character_id": "npc_camille_bouchard",
                    "obvious_cliche_reaction": "Only report dry archive data.",
                    "original_chosen_reaction": "Deliver the 1986 duplicate-payout bombshell AND Vermeer's brass-lintel motto with brisk Creole relish after Van Dijk insulted her ironwork.",
                    "new_light_reframe": "Keeps Camille's personality vivid and active across states.",
                    "voice_fingerprint_check": "Crisp New Orleans preservationist tying architectural detail (brass lintel) to maritime fraud.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing 'De Maas Weighs Every Florin Twice' immediately sparks her strategist's instinct, balanced consciously by Arthur's $64,000 Hollis draft.",
                    "whole_life_pressure": "Stitches out cleanly; tomorrow she steps onto Charleston brick for the first time since October 1986.",
                    "sensory_perceptions": {
                        "sight": "Freshly printed scan of Paris Stub #NL-1791-09 beside Arthur's cream restitution ledger.",
                        "hearing": "Celeste's Parisian snap and Camille's crisp New Orleans voice echoing across Bull Street pine.",
                        "touch_and_kinesthetics": "Pale-pink healed right-forearm iron line smooth under wool cuff.",
                        "smell": "Lemon vervain, fresh printer ink, and winter sun.",
                        "taste": "Clean bitter tea.",
                    },
                    "triggered_memories": ["Planting surgical guild pride rules on Pieter De Vries and Etienne Vasseur with clean off-switches."],
                    "emotions": {
                        "surface_emotion": "sharp_new_year_strategic_focus",
                        "hidden_underlying_emotion": "grave_readiness_to_face_harriet_hollis_without_a_shield",
                    },
                    "needs": ["Drive openly to Charleston Sunday morning", "Meet Eleanor Rutledge and Harriet Hollis cleanly under her true legal name"],
                    "intentions": "Await player move crossing the South Carolina bridge into Charleston Harbor Exchange.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Noticed Katarina's stillness at Vermeer's motto immediately and already plans to hold her to Beat 163's written off-switch rule.",
                    "whole_life_pressure": "Must govern Savannah's Eighth Chair cleanly in Charleston while keeping Whitaker Archive ready for Ingrid Steiner on Jan 10.",
                    "sensory_perceptions": {
                        "sight": "Paris stub #NL-1791-09 curling cleanly out of her studio printer tray.",
                        "hearing": "Gabriel endorsing Arthur's daylight-first rule without hesitation.",
                        "touch_and_kinesthetics": "Beat 1 sapphire brooch pinned firm to her dark coat lapel.",
                        "smell": "Vervain steam and linseed oil.",
                        "taste": "Lemon vervain.",
                    },
                    "triggered_memories": ["Demanding Katarina hand Camille the written Bayou St. John release card in Beat 163."],
                    "emotions": {
                        "surface_emotion": "calm_sovereign_command",
                        "hidden_underlying_emotion": "watchful_trust_tested_by_vermeers_sunday_window",
                    },
                    "needs": ["Stand beside Katarina before Commissioner Eleanor Rutledge", "Ensure zero innocent Charleston mortals are ever touched"],
                    "intentions": "Pack Clarisse's calfskin charter and ride north to Charleston tomorrow morning.",
                    "internal_monologue": "Paris stub in hand, honest restitution ready for Harriet Hollis, and Rotterdam's man exposed on paper. Now we go to Charleston and hold our line.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Thinking of driving over the Charleston bridge beside Katarina stirs forty-year-old smoke memories without shaking his calm.",
                    "whole_life_pressure": "Watching closely so Katarina neither sacrifices herself nor slides back into unilateral manipulation in Charleston.",
                    "sensory_perceptions": {
                        "sight": "Arthur's neat $64,000 indexed restitution draft lying flat on pine.",
                        "hearing": "Beatrice confirming Charleston Harbor Exchange opens to visitors Sunday afternoon.",
                        "touch_and_kinesthetics": "Beat 182 forearm graze healed to a faint dry thread beneath linen.",
                        "smell": "Pine varnish and cold January air.",
                        "taste": "Dark roast coffee.",
                    },
                    "triggered_memories": ["Standing on Charleston's East Bay Street in 1986 after the warehouse roof collapsed."],
                    "emotions": {
                        "surface_emotion": "steady_grounded_resolve",
                        "hidden_underlying_emotion": "fierce_determination_to_make_charleston_a_daylight_reckoning",
                    },
                    "needs": ["Keep Katarina honest with Harriet Hollis first", "Hold strict guard if Vermeer enters play Sunday dusk"],
                    "intentions": "Check the car and drive north with Katarina, Helena, and Beatrice tomorrow.",
                    "internal_monologue": "First we face Eleanor Rutledge and Harriet Hollis with clean hands. If Bram Vermeer thinks Rotterdam owns King Street Wharf, we handle him in the open too.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_eleanor_rutledge",
                    "entity_type": "human",
                    "unconscious_effects": "Thirty years of South Carolina maritime arbitration leave her fiercely protective of Charleston's port integrity and allergic to outside grandstanding.",
                    "whole_life_pressure": "Preparing Monday's 9:30 AM Harbor Exchange docket while reviewing Bram Vermeer's aggressive $410,000 loss exhibit skeptically.",
                    "sensory_perceptions": {
                        "sight": "Tall brick arches of East Bay Street glowing in crisp January noon light.",
                        "hearing": "Harbor gulls crying above Charleston's customs wharf.",
                        "touch_and_kinesthetics": "Heavy brass desk seal resting cool beneath her thumb.",
                        "smell": "Sea salt, old mahogany, and roasted pecans.",
                        "taste": "Unsweetened iced tea.",
                    },
                    "triggered_memories": ["Remembering the smoke plume rising over King Street Wharf when she was an eighteen-year-old clerk's daughter in 1986."],
                    "emotions": {
                        "surface_emotion": "granite_judicial_impartiality",
                        "hidden_underlying_emotion": "quiet_skepticism_about_why_a_dutch_underwriter_suddenly_cares_forty_years_later",
                    },
                    "needs": ["Run a spotless, unassailable Monday morning reciprocity hearing"],
                    "intentions": "Meet Savannah's delegation in person Sunday afternoon to lay down strict rules of order.",
                    "internal_monologue": "If Katarina Petrova walks into my hall tomorrow expecting Georgia charm to erase a 1986 wharf fire, she will leave disappointed. Same goes for Mister Vermeer if his numbers smell off.",
                    "offscreen_activity": "Inside Charleston Harbor Exchange on East Bay Street, uncompelled Commissioner Eleanor Rutledge sets Monday's 9:30 AM witness order and arranges a Sunday 1:30 PM pre-hearing courtesy briefing for Savannah's delegation.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_198_script},
        "player_handoff": {
            "active_dilemma": "Celeste's 1791 Paris stub proves Van Dijk is double-billing yet the original acquittance sits inside Rotterdam's vault, while Camille exposed Bram Vermeer's duplicate $410k payout ahead of Monday's Charleston hearing.",
            "prompt": "Driving openly north to Charleston Sunday morning with Gabriel, Helena, and Beatrice carrying Arthur's $64,000 Hollis restitution draft, how do you meet uncompelled Commissioner Eleanor Rutledge inside Charleston Harbor Exchange?",
        },
    }

    # =========================================================================
    # BEAT 199: Charleston Harbor Exchange - King Street Brick After Forty Years
    # =========================================================================
    move_199 = (
        "Advancing twenty-seven hours and ten minutes across our Sunday morning drive up Highway 17 "
        "to Sunday afternoon, January 3, 2027 at 1:30 PM EST inside winter-bright Charleston Harbor "
        "Exchange on East Bay Street, I walk openly across the limestone threshold under my sole "
        "true legal name, Katarina Petrova, beside Gabriel, Sovereign Eighth Peer Helena wearing "
        "her Beat 1 sapphire brooch, and Magistrate Beatrice Moreau. Keeping my hands visibly clear "
        "with zero eye-contact tricks anywhere near an innocent South Carolina jurist, I greet "
        "Commissioner Eleanor Rutledge squarely and ask for the exact ground rules governing "
        "tomorrow morning's 9:30 AM reciprocity sitting."
    )

    beat_199_script = (
        "INT. CHARLESTON HARBOR EXCHANGE - EAST BAY STREET - DAY (SUNDAY, JAN 3, 2027 - 1:30 PM EST)\n\n"
        "Salt-bright January sun pours through tall arched windows over dark Charleston brick and "
        "brass shipping plaques. Uncompelled Commissioner Eleanor Rutledge, fifty-eight in crisp "
        "navy wool and pearl studs, inspects Beatrice Moreau's Savannah credentials before fixing "
        "unblinking Lowcountry eyes straight on Katarina. "
        + sc(
            "W",
            "location",
            "charleston_harbor_exchange",
            50,
            {
                "atmosphere": "sunlit_lowcountry_maritime_hall_braced_for_1986_reckoning",
                "access_security": "open_public_south_carolina_maritime_jurisdiction_zero_mortals_compelled",
            },
            "Savannah's delegation arrived openly at Charleston Harbor Exchange on East Bay Street",
        )
        + sc(
            "W",
            "person_or_agent",
            "npc_eleanor_rutledge",
            50,
            {
                "location": "charleston_harbor_exchange",
                "age": 58,
                "role": "mortal_chair_charleston_harbor_commissioners",
                "emotional": "granite_judicial_impartiality -> crisp_unimpressed_lowcountry_rigor",
                "compulsion_status": "strictly_uncompelled_mortal_jurist",
            },
            "Uncompelled Commissioner Eleanor Rutledge met Katarina Petrova, Helena, Gabriel, and Beatrice face-to-face",
        )
        + "\n\nRUTLEDGE\n"
        "Welcome to East Bay Street, Magistrate Moreau, Sovereign Eighth Peer Bouchard, Monsieur "
        "Gabriel, and Miss Katarina Petrova. Let me save Savannah twenty minutes of polite coffee "
        "talk. I was eighteen years old clerking down on Cumberland Street in October 1986 when "
        "that timber warehouse went up in black smoke. My father stood on the sea wall watching "
        "Hollis Dockside Brokerage's two wooden lighters burn down to the ribs.\n"
        "I do not care what European charters you won in Vienna or New Orleans. Tomorrow at "
        "nine-thirty sharp you take that oak witness rail under your own true legal name, zero "
        "aliases, zero closed doors.\n\n"
        "BEATRICE\n"
        "Understood to the letter, Commissioner Rutledge. Savannah brings Arthur Pendelton's "
        "notarized civil restitution schedule for Hollis Dockside Brokerage, funded privately "
        "by Miss Petrova without touching a cent of public preservation money. We ask only one "
        "reciprocity courtesy: equal sworn cross-examination of Maas-Charleston's Bram Vermeer.\n\n"
        "RUTLEDGE\n"
        "You will get it, Beatrice, because Mister Vermeer's sudden zeal forty years after the "
        "fact raised my own eyebrows yesterday afternoon. Fair warning, though: Mister Vermeer "
        "does not sit alone tomorrow. Thirty minutes ago a Dutch admiralty launch tied off at "
        "Customhouse Pier, and Rotterdam Syndic Willem van Dijk registered formal observer "
        "standing beside Vermeer's table! "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            25,
            {
                "location": "charleston_harbor_exchange",
                "emotional": "calm_sovereign_command -> sharp_braced_charleston_alert",
                "knowledge_gained": "willem_van_dijk_just_arrived_in_charleston_to_sit_beside_bram_vermeer_monday",
            },
            "Helena learned Willem van Dijk sailed north to sit beside Bram Vermeer at Monday's Charleston hearing",
        )
        + "\n\nHELENA\n"
        "Willem van Dijk is already in Charleston? Thank you for telling us straight, "
        "Commissioner. We are not here to dodge a single line of 1986, and Clarisse Bouchard's "
        "Eighth Chair does not ask South Carolina for favors.\n\n"
        "GABRIEL\n"
        "Good. Tell me one plain thing before we walk down East Bay Street, Commissioner "
        "Rutledge: if Maas-Charleston tries hiding behind foreign observer privilege tomorrow "
        "when we ask about Policy Eighty-Six-RTM-Fourteen, does your bench make Mister Vermeer "
        "answer under South Carolina oath like everybody else in this room?\n\n"
        "RUTLEDGE\n"
        "Nobody claims diplomatic immunity inside Charleston Harbor Exchange while asking me to "
        "freeze Georgia ships, Monsieur Gabriel. Every single witness takes the same oak rail "
        "and answers the same questions under oath. Now listen to my one piece of free "
        "Charleston advice. Harriet Hollis is sitting inside her King Street Wharf survey office "
        "right now locking up her father's 1986 Dockside Tally Book. If you truly mean honest "
        "daylight restitution, Miss Petrova, walk down to King Street Wharf this afternoon and "
        "look Harriet Hollis in the eye before my gavel drops tomorrow. Nine-thirty sharp."
    )

    beat_199 = {
        "turn_metadata": {
            "beat_id": 199,
            "scene_title": "King Street Brick After Forty Years",
            "location_id": "charleston_harbor_exchange",
            "in_world_timestamp": "2027-01-03T18:30:00Z",
            "in_world_day_label": "Sunday, Jan 3, 2027 - 1:30 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "27 hours 10 minutes",
            "calendar_check": "Advances monotonically +27h 10m from Beat 198 (2027-01-02T15:20:00Z -> 2027-01-03T18:30:00Z, Sun Jan 3, 2027 1:30 PM EST). 20 hours remain to Mon Jan 4 9:30 AM Charleston sitting.",
            "why_cut_here": "Establishes Commissioner Eleanor Rutledge as an unassailable, deeply human Lowcountry jurist who watched the 1986 smoke herself, drops the bombshell that Willem van Dijk just sailed into Charleston to flank Bram Vermeer, and challenges Katarina to face Harriet Hollis on King Street Wharf today.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Beatrice want a fair, reciprocal Monday docket from Eleanor Rutledge; Rutledge demands genuine daylight accountability including facing Harriet Hollis.",
                    "what_if_they_fail": "Charleston imposes coastal reciprocity sanctions while Van Dijk uses the hearing to crush Savannah's standing.",
                    "why_now": "Willem van Dijk just docked at Customhouse Pier thirty minutes ago, turning Monday morning into a direct confrontation with Rotterdam.",
                },
                "value_charge_flip": "charleston_control: isolated_local_hearing -> van_dijk_flanking_vermeer_in_person",
                "active_opposition_and_clock": "20 hours to Mon Jan 4 9:30 AM sitting; Van Dijk now physically in Charleston alongside Bram Vermeer.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Eleanor Rutledge remembers the 1986 fire personally, Van Dijk just arrived in Charleston to back Vermeer, and Harriet Hollis is waiting on King Street Wharf; SHOULD: Real accountability means looking the injured mortal in the eye before trying any counterstrike against Rotterdam.",
            "pressure_and_dilemma": "Walking down to King Street Wharf exposes Katarina to raw, unshielded mortal anger with zero compulsion allowed; avoiding Harriet Hollis confirms Eleanor Rutledge's suspicion that Savannah only cares about lawyers and leverage.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Willem van Dijk personally docked at Charleston's Customhouse Pier to synchronize Rotterdam's 1790 claim with Monday's 1986 hearing.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "20h to Monday 9:30 AM sworn accounting under Katarina Petrova's true name; Exception 2 strictly forbids touching Rutledge or Harriet Hollis.",
                },
            ],
            "who_knows_what": {
                "npc_eleanor_rutledge": {
                    "knows": [
                        "Savannah's delegation appeared openly under real legal names bringing a private restitution draft for Hollis Brokerage",
                        "Syndic Willem van Dijk docked at Customhouse Pier to sit beside Bram Vermeer tomorrow",
                    ],
                    "falsely_believes": ["Katarina Petrova's 1986 warehouse fire was simply a ruthless human smuggling or insurance scheme from forty years ago"],
                    "hides": ["Genuine, unvarnished curiosity watching whether Katarina actually has the nerve to face Harriet Hollis on the wharf"],
                    "must_not_know": ["Anything supernatural about vampires, immortals, or conditional compulsion"],
                },
                "npc_helena": {
                    "knows": [
                        "Willem van Dijk just arrived in Charleston to sit beside Bram Vermeer",
                        "Harriet Hollis is at her King Street Wharf office with her father's 1986 Tally Book",
                    ],
                    "falsely_believes": ["Harriet Hollis may refuse to show anyone her father's tally book before Monday"],
                    "hides": ["Quiet respect for Eleanor Rutledge's uncompromising South Carolina steel"],
                    "must_not_know": ["That Van Dijk brought Katarina's authentic 1986 Charleston alias warrant to Charleston"],
                },
                "npc_gabriel": {
                    "knows": [
                        "King Street Wharf lies four blocks south where he stood in wet ash in 1986",
                        "Van Dijk's sudden arrival means Monday's hearing is an ambush if they cannot prove Vermeer's $410k duplicate payout",
                    ],
                    "falsely_believes": ["Vermeer and Van Dijk are operating in seamless harmony"],
                    "hides": ["Sharp tension knowing he is about to walk onto King Street Wharf beside Katarina for the first time in forty years"],
                    "must_not_know": ["How deeply Bram Vermeer resents Van Dijk stepping into Charleston"],
                },
            },
            "cause_and_effect": "Beat 198 sent Savannah north with Arthur's honest restitution draft -> Because Commissioner Eleanor Rutledge reveals Van Dijk's arrival and challenges Katarina to face Harriet Hollis directly -> Katarina, Gabriel, and Helena walk straight down to King Street Wharf in broad daylight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_eleanor_rutledge",
                    "obvious_cliche_reaction": "Act as a stiff bureaucratic obstacle blocking Savannah automatically.",
                    "original_chosen_reaction": "Ground her severity in personal 1986 memory while staying fiercely fair enough to grant equal cross-examination of Vermeer and tip Van Dijk's arrival.",
                    "new_light_reframe": "Makes Charleston's Chair a memorable, three-dimensional Prestige HBO authority figure.",
                    "voice_fingerprint_check": "Measured, plainspoken South Carolina jurist naming exact Charleston streets and personal memory.",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "obvious_cliche_reaction": "Argue loudly for diplomatic immunity.",
                    "original_chosen_reaction": "Match Rutledge's exact judicial economy: private restitution on the table, reciprocal cross-examination on the record.",
                    "new_light_reframe": "Shows two peer Southern magistrates respecting each other's benches cleanly.",
                    "voice_fingerprint_check": "Crisp, economical Georgia magistrate language.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing an honest witness describe watching two wooden lighters burn in 1986 strips away every last romantic myth of her old escape artist self.",
                    "whole_life_pressure": "Twenty hours to Monday's gavel; King Street Wharf lies four blocks south.",
                    "sensory_perceptions": {
                        "sight": "Bright Charleston sunlight striping dark East Bay brick and brass maritime plaques.",
                        "hearing": "Eleanor Rutledge's level Lowcountry voice naming Cumberland Street and King Street Wharf.",
                        "touch_and_kinesthetics": "Healed right-forearm iron line resting quiet inside dark wool.",
                        "smell": "Ashley River salt breeze and polished mahogany.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Slipping past Charleston's rail yard in October 1986 thinking nobody honest would ever pay for her match."],
                    "emotions": {
                        "surface_emotion": "grave_unmasked_composure",
                        "hidden_underlying_emotion": "steady_resolve_to_walk_onto_king_street_wharf_without_flinching",
                    },
                    "needs": ["Face Harriet Hollis honestly on King Street Wharf", "Inspect what Hollis's 1986 Tally Book shows about Bram Vermeer"],
                    "intentions": "Await player move walking four blocks south to King Street Wharf.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_eleanor_rutledge",
                    "entity_type": "human",
                    "unconscious_effects": "Watching a notorious European petitioner walk in openly beside Beatrice Moreau without hiding behind a phalanx of lawyers earns guarded curiosity.",
                    "whole_life_pressure": "Must prevent Charleston's port from becoming a chessboard for European maritime syndicates while delivering justice to Harriet Hollis.",
                    "sensory_perceptions": {
                        "sight": "Beatrice Moreau's crisp Savannah credentials and Katarina's faint silver palm scar.",
                        "hearing": "Helena answering Van Dijk's arrival without blinking.",
                        "touch_and_kinesthetics": "Brass seal heavy under her fingers.",
                        "smell": "Salt harbor mist through the tall window.",
                        "taste": "Weak lemon tea.",
                    },
                    "triggered_memories": ["Standing on the sea wall beside her father in October 1986 watching black smoke roll across Cooper River."],
                    "emotions": {
                        "surface_emotion": "crisp_unimpressed_lowcountry_rigor",
                        "hidden_underlying_emotion": "watchful_fairness_waiting_to_see_actions_match_words",
                    },
                    "needs": ["Keep tomorrow's hearing spotless and uncover whether Maas-Charleston's filing is clean"],
                    "intentions": "Return to her chambers after seeing Savannah's delegation out.",
                    "internal_monologue": "Beatrice Moreau vouches for her, and she did not flinch when I named Harriet Hollis. Let us see whether she actually walks down to King Street Wharf.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Standing on East Bay Street with Katarina alive beside him turns a forty-year ghost story into solid winter brick.",
                    "whole_life_pressure": "Van Dijk arriving in Charleston means Monday's hearing is loaded; he needs to guard both Katarina's flank and her conscience.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm profile framed against Charleston's arched harbor windows.",
                        "hearing": "Harbor tugboats humming low outside East Bay Street.",
                        "touch_and_kinesthetics": "Beat 1 silver pocket watch warm against his ribs.",
                        "smell": "Brine, wet limestone, and winter sunlight.",
                        "taste": "Road coffee.",
                    },
                    "triggered_memories": ["Walking past this exact Harbor Exchange brick in November 1986 staring at Katarina's 'deceased' probate stamp."],
                    "emotions": {
                        "surface_emotion": "quiet_watchful_steadiness",
                        "hidden_underlying_emotion": "deep_solidarity_walking_back_onto_king_street_wharf_together",
                    },
                    "needs": ["Walk beside Katarina to King Street Wharf", "Keep eyes sharp for Van Dijk and Vermeer"],
                    "intentions": "Accompany Katarina and Helena down to Harriet Hollis's survey office.",
                    "internal_monologue": "Forty years ago I walked these four blocks alone. Today we walk them together, and neither Dutch syndic owns a brick of it.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_willem_van_dijk",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Landing personally in Charleston reinforces his absolute control over Rotterdam's Lowcountry factor.",
                    "whole_life_pressure": "Carries both Rotterdam's 1790 Admiralty Commercial Secrecy Seal and Katarina's genuine 1986 Charleston alias arson warrant in case Vermeer falters.",
                    "sensory_perceptions": {
                        "sight": "Bram Vermeer's stiff posture across the mahogany table of a private Charleston club.",
                        "hearing": "Church bells ringing two o'clock over Meeting Street.",
                        "touch_and_kinesthetics": "Heavy green-waxed 1790 Admiralty seal resting inside his leather case.",
                        "smell": "Dry Dutch cigars and Charleston rain.",
                        "taste": "Genever.",
                    },
                    "triggered_memories": ["Instructing Vermeer to leave Policy #86-RTM-14's Rotterdam payout permanently buried."],
                    "emotions": {
                        "surface_emotion": "icy_patrician_control",
                        "hidden_underlying_emotion": "mild_contempt_for_vermeers_colonial_nerves",
                    },
                    "needs": ["Keep Bram Vermeer disciplined through Monday's 9:30 AM hearing"],
                    "intentions": "Remind Vermeer sharply who holds Rotterdam's seal before retiring to his harbor suite.",
                    "internal_monologue": "Vermeer hates me looking over his ledger, yet he nearly let a Savannah archivist sniff out Policy 86-RTM-14. Tomorrow I sit three feet from his chair and make sure nothing slips.",
                    "offscreen_activity": "At a private Meeting Street parlor, Willem van Dijk lectures Bram Vermeer coolly over Rotterdam's 1790 Admiralty Secrecy Seal and confirms he carries Katarina's authentic 1986 Charleston alias handwriting for Monday's docket.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_199_script},
        "player_handoff": {
            "active_dilemma": "Commissioner Eleanor Rutledge confirmed Willem van Dijk just docked in Charleston to flank Bram Vermeer tomorrow morning, and challenged you to walk down to King Street Wharf right now and look Harriet Hollis in the eye.",
            "prompt": "Walking onto King Street Wharf beside Gabriel and Helena with zero aliases and zero compulsion, how do you face uncompelled Harriet Hollis outside her marine survey office?",
        },
    }

    # =========================================================================
    # BEAT 200: King Street Wharf - The Daughter of the Burned Pier
    # =========================================================================
    move_200 = (
        "Advancing one hour and forty-five minutes to Sunday afternoon at 3:15 PM EST along the "
        "salt-washed rebuilt planks of Charleston's King Street Wharf where Gabriel walked past "
        "charred timbers for forty years, I step up openly under my sole legal name beside Gabriel "
        "and Sovereign Eighth Peer Helena outside Harriet Hollis's weathered timber marine survey "
        "office. Keeping both hands open at my sides with zero velvet charm and zero compulsion "
        "near an innocent Charleston citizen, I own my October 1986 warehouse fire straight to "
        "Harriet Hollis's face, lay Arthur Pendelton's clean $64,000 private restitution offer on "
        "her porch rail without demanding forgiveness, and ask only whether her father's 1986 "
        "Tally Book still bears Bram Vermeer's underwriting stamp."
    )

    beat_200_script = (
        "EXT. CHARLESTON KING STREET WHARF - HOLLIS MARINE SURVEY OFFICE - DAY (SUNDAY, JAN 3, 2027 - 3:15 PM EST)\n\n"
        "Cold January wind snaps harbor flags above salt-gray pilings. Uncompelled Harriet Hollis, "
        "fifty-nine in a weathered oilskin vest with iron-gray hair pinned tight, looks straight "
        "past Katarina's open hands without budging an inch off her wooden porch step. "
        + sc(
            "W",
            "location",
            "charleston_king_street_wharf",
            50,
            {
                "atmosphere": "salt_scoured_rebuilt_charleston_pier_carrying_1986_ghosts",
                "access_security": "open_public_harbor_walkway_zero_mortals_compelled",
            },
            "Katarina, Gabriel, and Helena walked openly onto King Street Wharf for the first time since 1986",
        )
        + sc(
            "W",
            "person_or_agent",
            "npc_harriet_hollis",
            50,
            {
                "location": "charleston_king_street_wharf",
                "age": 59,
                "role": "mortal_charleston_marine_surveyor_and_1986_hollis_brokerage_heir",
                "emotional": "weathered_lowcountry_resolve -> sharp_unforgiving_dignified_grievance",
                "compulsion_status": "strictly_uncompelled_mortal_witness",
            },
            "Uncompelled Harriet Hollis faced Katarina Petrova directly on King Street Wharf",
        )
        + "\n\nHARRIET\n"
        "Keep your hand at your side, Miss Petrova; I do not shake with the woman who burned my "
        "father's wharf. Do not look surprised either. My cousin Emmett works Savannah courts, and "
        "Commissioner Rutledge texted me twenty minutes ago saying you walked into East Bay Street "
        "looking like a ghost out of 1986.\n"
        "I was nineteen years old hauling scorched rigging off these exact pilings while my daddy "
        "lost two uninsured coastal lighters and his harbor bond trying to keep your fire off "
        "the oyster boats! Sixty-four thousand dollars on an attorney's letterhead does not give "
        "him back the ten years it took off his heart, and I am NOT signing any quiet release "
        "before Eleanor Rutledge's gavel tomorrow!\n\n"
        "GABRIEL\n"
        "She is not asking you to sign a quiet release, Miss Hollis. She brought that check "
        "unconditional so your father's boats stand paid on public record tomorrow whether you "
        "ever speak to either of us again. I stood on this exact burned pier in November 1986 "
        "myself; I know what ash smells like.\n\n"
        "Harriet studies Gabriel's quiet, unblinking eyes for two sharp seconds, then shifts her "
        "gaze straight onto Helena's sapphire brooch and steady posture, softening by zero "
        "millimeters toward Katarina yet unlocking her weathered leather satchel.\n\n"
        "HARRIET\n"
        "You stay right behind the rail, Miss Petrova. Your Savannah cousin can step onto my "
        "porch and take one clean photograph of page four, strictly because I despise Bram Vermeer "
        "almost as much as I resent 1986! "
        + sc(
            "W",
            "object",
            "obj_1986_hollis_tally_book",
            50,
            {
                "spatial_location": "charleston_king_street_wharf_harriet_hollis_hands",
                "physical_condition": "smoke_stained_1986_hollis_dockside_tally_book_bearing_vermeer_rejection_stamp_policy_86_rtm_14",
                "ownership_possession": "held_by_uncompelled_harriet_hollis_page_four_photographed_by_helena",
            },
            "Harriet Hollis let Helena photograph page four of her father's smoke-stained 1986 Tally Book exposing Bram Vermeer's wet-ink rejection stamp",
        )
        + " Look at that wet-ink stamp under my father's soot margin, Miss Bouchard: 'CLAIM "
        "DENIED - POLICY 86-RTM-14 - B. VERMEER, MAAS-CHARLESTON.' Two weeks ago that smooth "
        "Dutchman tried buying me lunch acting like my daddy's champion after starving us out "
        "in eighty-six! I am bringing this book into Eleanor Rutledge's hall tomorrow at nine-thirty "
        "myself. Now get off my planks, all three of you."
    )

    beat_200 = {
        "turn_metadata": {
            "beat_id": 200,
            "scene_title": "The Daughter of the Burned Pier",
            "location_id": "charleston_king_street_wharf",
            "in_world_timestamp": "2027-01-03T20:15:00Z",
            "in_world_day_label": "Sunday, Jan 3, 2027 - 3:15 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 45 minutes",
            "calendar_check": "Advances monotonically +1h 45m from Beat 199 (2027-01-03T18:30:00Z -> 2027-01-03T20:15:00Z, Sun Jan 3, 2027 3:15 PM EST). 3h 15m remain until Vermeer's 6:30 PM solo wharf audit.",
            "why_cut_here": "Delivers Season 4 Act I's emotional core: Katarina confronts a real, completely uncompelled mortal survivor of her 1986 velvet alibi, receives zero cheap forgiveness, yet earns crucial physical proof (page four of the smoke-stained 1986 Hollis Tally Book) through Helena's daylight credibility.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants honest reckoning and proof of Vermeer's 1986 stamp; Harriet Hollis refuses cheap closure while refusing to be Bram Vermeer's pawn.",
                    "what_if_they_fail": "Without the 1986 Tally Book linking Vermeer directly to Policy #86-RTM-14, Savannah walks into Monday's hearing blind against Van Dijk.",
                    "why_now": "Eighteen hours remain to Monday's sitting, and Harriet Hollis is locking up her office before dusk.",
                },
                "value_charge_flip": "hollis_reconciliation: hoped_for_truce -> unsparing_refusal_yet_shared_enemy_exposed",
                "active_opposition_and_clock": "Charleston Jan 4 hearing in 18 hours; Harriet Hollis's righteous anger cannot be bought or compelled.",
                "someone_behaves_badly": "Harriet Hollis flatly refuses Katarina's handshake, orders Katarina behind the porch rail while allowing only Helena onto her step, and tells all three to get off her planks.",
            },
            "core_problem": "IS: Money and honesty cannot erase forty years of real injury Harriet Hollis's father suffered from Katarina's 1986 fire; SHOULD: Accepting earned mortal resentment without reaching for velvet manipulation is the actual price of staying human.",
            "pressure_and_dilemma": "Katarina must absorb Harriet's unvarnished rejection completely unshielded while recognizing that exposing Bram Vermeer's $410k duplicate payout tomorrow is the only way to deliver real justice to Harriet's father's name.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Vermeer's wet-ink 1986 stamp ('MAAS-CHARLESTON') ties Rotterdam's Lowcountry arm directly to the burned wharf.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Harriet Hollis remains 100% uncompelled, honoring Exception 2 strictly while giving Helena photographic proof of page four.",
                },
            ],
            "who_knows_what": {
                "npc_harriet_hollis": {
                    "knows": [
                        "Katarina Petrova stood face-to-face on her pier owning the 1986 fire and offered unconditional $64,000 private restitution without asking for silence",
                        "Helena photographed page four showing Bram Vermeer's 1986 claim denial under Policy #86-RTM-14",
                    ],
                    "falsely_believes": ["Katarina's circle only wants to use her father's tally book as courtroom ammunition against Vermeer"],
                    "hides": ["Faint, reluctant acknowledgment that Gabriel spoke honestly about standing on that burned pier in 1986"],
                    "must_not_know": ["That Bram Vermeer collected $410,000 in duplicate European fire payouts in November 1986"],
                },
                "npc_helena": {
                    "knows": [
                        "Page four of Hollis's smoke-stained 1986 Tally Book bears Bram Vermeer's wet-ink denial under Policy #86-RTM-14",
                        "Harriet Hollis is bringing the original 1986 Tally Book into Eleanor Rutledge's chamber at 9:30 AM tomorrow",
                    ],
                    "falsely_believes": ["Harriet will never soften toward Katarina regardless of what happens tomorrow"],
                    "hides": ["Deep quiet respect watching Katarina take Harriet's righteous anger without flinching or pulling a single trick"],
                    "must_not_know": ["Whether Katarina is already designing a surgical guild rule for Vermeer at 6:45 PM tonight"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Standing on King Street Wharf beside Katarina finally laid his 1986 ghost to rest",
                        "Harriet Hollis's tally book proves Vermeer's personal signature on Policy #86-RTM-14",
                    ],
                    "falsely_believes": ["Katarina will wait to discuss Vermeer's 6:30 PM wharf schedule openly back at their Battery Inn parlor"],
                    "hides": ["Sharp ache seeing how heavy Harriet's words landed behind Katarina's still composure"],
                    "must_not_know": ["That Van Dijk armed Vermeer with Katarina's genuine 1986 alias warrant for tomorrow"],
                },
            },
            "cause_and_effect": "Beat 199 sent Katarina to face Harriet Hollis on King Street Wharf -> Because Katarina endures Harriet's unvarnished grief without velvet excuses or compulsion -> Harriet lets Helena photograph Vermeer's wet-ink Policy #86-RTM-14 denial stamp, giving Savannah the exact physical key needed before Vermeer's Sunday dusk audit.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_harriet_hollis",
                    "obvious_cliche_reaction": "Burst into tears and forgive Katarina after a heartfelt apology.",
                    "original_chosen_reaction": "Refuse Katarina's handshake flatly, bar Katarina from her step, yet hand Helena page four out of sheer pragmatic disgust for Bram Vermeer.",
                    "new_light_reframe": "Honors real human grief and dignity without cheap sentimental shortcuts.",
                    "voice_fingerprint_check": "Salt-weathered Charleston marine surveyor speaking in wooden lighters, harbor bonds, and blunt maritime truth.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Argue defensively on Katarina's behalf.",
                    "original_chosen_reaction": "Clarify cleanly that the restitution carries zero strings and quietly name his own November 1986 memory on the burned pier.",
                    "new_light_reframe": "Earns Harriet's two seconds of quiet regard without undermining her grievance.",
                    "voice_fingerprint_check": "Economical, grounded, zero theatrics.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Being barred from a mortal woman's porch step hurts cleanly, without the old cold numbness she used to hide behind.",
                    "whole_life_pressure": "Three hours until Bram Vermeer unlocks his deserted King Street Wharf annex alone at 6:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Smoke-darkened leather edges of the 1986 Tally Book and Harriet's weathered oilskin vest against gray harbor water.",
                        "hearing": "Harbor halyards clanking against aluminum masts behind Harriet's sharp dismissal.",
                        "touch_and_kinesthetics": "Cold salt wind stinging her Beat 59 scarred left palm resting open at her side.",
                        "smell": "Creosote pilings, brine, and faint remembered wet ash.",
                        "taste": "Sea salt.",
                    },
                    "triggered_memories": ["Emmett Hollis telling her through iron bars in Beat 42 what her 1986 match cost his uncle."],
                    "emotions": {
                        "surface_emotion": "quiet_unflinching_dignity",
                        "hidden_underlying_emotion": "sober_determination_to_make_vermeer_answer_for_holliss_father",
                    },
                    "needs": ["Put her Vermeer gambit and written Exception 2 off-switch squarely on the parlor table before Helena and Gabriel"],
                    "intentions": "Await player move walking back to their Charleston Battery Inn parlor for a candid confrontation with Gabriel and Helena.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_harriet_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Forty years of carrying her father's ruined bond harden her voice the instant she sees Katarina's unaged face.",
                    "whole_life_pressure": "Needs to finalize tomorrow's testimony notes before dark and lock her boatyard shed.",
                    "sensory_perceptions": {
                        "sight": "Helena's calm camera frame over page four while Katarina stays silently behind the wooden rail.",
                        "hearing": "Gabriel stating plainly that the check carries zero quiet strings.",
                        "touch_and_kinesthetics": "Dry, soot-stiffened paper of her father's tally book warm in her fingers.",
                        "smell": "Salt harbor wind and marine diesel.",
                        "taste": "Cold air.",
                    },
                    "triggered_memories": ["Watching her father sell his brass sextant in December 1986 after Maas-Charleston denied his claim."],
                    "emotions": {
                        "surface_emotion": "sharp_unforgiving_dignified_grievance",
                        "hidden_underlying_emotion": "grim_satisfaction_that_vermeer_is_finally_facing_sunlight_too",
                    },
                    "needs": ["Keep her father's tally book safe until Eleanor Rutledge calls her name at 9:30 AM tomorrow"],
                    "intentions": "Step back inside, bolt her timber office, and bring the original book straight to East Bay Street tomorrow.",
                    "internal_monologue": "She did not blink and she did not try to charm me. Still does not buy forgiveness, yet if her Savannah cousin helps nail Bram Vermeer for what he did to Daddy in eighty-six, I will let her have page four.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Katarina stand silently behind the rail while Harriet tore into her old sins deepens Helena's hard-earned trust.",
                    "whole_life_pressure": "Holding page four's crisp photo on her phone while bracing for the Vermeer debate back at the inn.",
                    "sensory_perceptions": {
                        "sight": "Faded purple underwriter ink reading 'POLICY 86-RTM-14 - B. VERMEER' across soot-stained margins.",
                        "hearing": "Harriet ordering all three of them off her planks.",
                        "touch_and_kinesthetics": "Cold phone chassis in her gloved palm.",
                        "smell": "Harbor mud, tar, and January wind.",
                        "taste": "Salt spray.",
                    },
                    "triggered_memories": ["Standing in Bull Street studio four days ago furious at Katarina over Hollis's boats, now seeing her pay the emotional price honestly."],
                    "emotions": {
                        "surface_emotion": "sober_focused_resolve",
                        "hidden_underlying_emotion": "quiet_respect_for_katarinas_unarmored_endurance",
                    },
                    "needs": ["Walk back to Battery Inn and settle their exact Sunday evening plan with zero secrets"],
                    "intentions": "Check page four's stamp under light back at the inn parlor.",
                    "internal_monologue": "That hurt Katarina worse than Ludvik Kral's silver pin, and she stood there taking every word without reaching for a single mask. Now let us make sure Bram Vermeer answers for his half of 1986.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_bram_vermeer",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Still simmering from Willem van Dijk lecturing him like an apprentice over Rotterdam's 1790 Admiralty Secrecy Seal an hour ago.",
                    "whole_life_pressure": "Must audit his King Street Wharf timber annex at 6:30 PM to verify Policy #86-RTM-14's European payout ledger is safely hidden from Eleanor Rutledge's subpoena.",
                    "sensory_perceptions": {
                        "sight": "Late sun sinking orange behind Charleston's historic brick chimneys.",
                        "hearing": "Carriage wheels clacking far down Meeting Street.",
                        "touch_and_kinesthetics": "Heavy brass annex key cold in his coat pocket.",
                        "smell": "Cold wool and damp river fog rolling in early.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Van Dijk condescendingly reminding him who owns Rotterdam's seal."],
                    "emotions": {
                        "surface_emotion": "wounded_mercantile_pride",
                        "hidden_underlying_emotion": "furious_resentment_toward_van_dijk_micromanaging_his_charleston_desk",
                    },
                    "needs": ["Check his 1986 European payout ledger alone at 6:30 PM and lock it down before tomorrow morning"],
                    "intentions": "Walk down to his deserted King Street Wharf annex at dusk strictly alone.",
                    "internal_monologue": "Forty years I built Maas-Charleston from salt marsh, and Willem van Dijk waltzes off a boat talking down to me like a shipping clerk. One quiet check on Policy 86-RTM-14 at six-thirty, and tomorrow morning I finish Savannah myself.",
                    "offscreen_activity": "Nursing bruised Dutch pride after Van Dijk's lecture, culpable immortal Bram Vermeer prepares to walk alone to his deserted King Street Wharf timber annex at 6:30 PM to inspect his concealed 1986 European payout ledger.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_200_script},
        "player_handoff": {
            "active_dilemma": "Harriet Hollis refused your handshake yet gave Helena page four of her father's 1986 Tally Book bearing Bram Vermeer's wet-ink denial under Policy #86-RTM-14, while Vermeer unlocks his deserted King Street Wharf annex alone in three hours.",
            "prompt": "Back inside your Charleston Battery Inn parlor at 5:20 PM, how do you lay your proposed surgical Bram Vermeer gambit and written Exception 2 off-switch openly before Gabriel and Helena?",
        },
    }

    return [
        (move_197, beat_197),
        (move_198, beat_198),
        (move_199, beat_199),
        (move_200, beat_200),
    ]


def _build_beats_201_to_204() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 201-204: Gabriel and Helena testing Katarina's Vermeer gambit at the Battery
    Inn parlor before receiving the written Exception 2 off-switch; planting
    trg_s4_vermeer_1986_reinsurance_echo strictly on culpable immortal Bram Vermeer at his
    deserted King Street Wharf annex; sworn daylight testimony under Katarina Petrova's true
    name before uncompelled Eleanor Rutledge and Harriet Hollis; and full trigger fire,
    Exception 1 collision with Van Dijk, and clean Exception 2 dissolution exposing Vermeer's
    $410k duplicate payout."""

    # =========================================================================
    # BEAT 201: Charleston Battery Inn Parlor - The Factor's Iron Rule
    # =========================================================================
    move_201 = (
        "Advancing two hours and five minutes to Sunday twilight at 5:20 PM EST inside our "
        "candlelit Charleston Battery Inn parlor overlooking dark harbor buoys, I lay Helena's "
        "crisp printout of page four from Harriet Hollis's 1986 Tally Book beside Camille's "
        "1986 Gulf manifest note and a fresh cream index card. Honoring Helena's Beat 163 "
        "open-cards oath before taking a single step toward Bram Vermeer's deserted King Street "
        "Wharf annex at six-thirty, I write my exact Exception Two release phrase cleanly in black "
        "ink, 'King Street Wharf, October 1986, Full Account,' slide it straight between Gabriel "
        "and Helena, and invite both of them to challenge my motive straight across the table."
    )

    beat_201_script = (
        "INT. CHARLESTON BATTERY INN PARLOR - TWILIGHT (SUNDAY, JAN 3, 2027 - 5:20 PM EST)\n\n"
        "Harbor fog presses against tall white shutters as Katarina slides the handwritten cream "
        "Exception Two card cleanly between Gabriel and Helena beside Beatrice Moreau's open "
        "Savannah seal case. "
        + sc(
            "W",
            "location",
            "charleston_battery_inn_parlor",
            25,
            {
                "atmosphere": "candlelit_harbor_parlor_charged_with_candid_accountability",
                "access_security": "private_upstairs_inn_suite_zero_mortals_present",
            },
            "Savannah's team convened inside Charleston Battery Inn parlor ahead of Vermeer's 6:30 PM wharf window",
        )
        + sc(
            "W",
            "object",
            "obj_vermeer_offswitch_card",
            50,
            {
                "spatial_location": "helena_and_gabriel_custody_battery_inn_parlor",
                "physical_condition": "handwritten_exception_two_release_phrase_king_street_wharf_october_1986_full_account",
                "ownership_possession": "delivered_voluntarily_by_katarina_before_intercepting_bram_vermeer",
            },
            "Katarina honored Beat 163's open-cards oath by handing Helena and Gabriel Vermeer's written off-switch before stepping onto the wharf",
        )
        + "\n\nGABRIEL\n"
        "Leave that cream card right where it sits for one minute, Katarina, and answer me "
        "without velvet polish. Harriet Hollis barred you off her porch two hours ago and it cut "
        "straight through your ribs. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "charleston_battery_inn_parlor",
                "emotional": "quiet_watchful_steadiness -> blunt_protective_candor",
            },
            "Gabriel directly tested Katarina's motives before endorsing the surgical rule on Bram Vermeer",
        )
        + " Are you walking onto Bram Vermeer's deserted timber stairs at six-forty-five because "
        "exposing his four-hundred-ten-thousand-dollar duplicate payout is the only honest way "
        "to clear Harriet's father and keep Bay Street open, or because five centuries taught "
        "you to pull strings whenever a room makes you bleed?\n\n"
        "HELENA\n"
        "Good question, Gabriel, and look at the three lines she actually wrote in wet ink before "
        "leaving this rug. First: zero innocent Charleston citizens anywhere within three blocks, "
        "strictly targeting a two-hundred-forty-year-old Rotterdam immortal who robbed Hollis "
        "Brokerage in 1986. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            25,
            {
                "location": "charleston_battery_inn_parlor",
                "emotional": "sober_focused_resolve -> steady_principled_alignment",
            },
            "Helena verified Katarina's written Exception 2 off-switch and confirmed strict zero-mortal boundaries",
        )
        + " Second: Exception Two sits right here in my own coat pocket beside Beatrice's seal, "
        "'King Street Wharf, October 1986, Full Account,' mated directly to Harriet Hollis's "
        "smoke-stained Tally Book tomorrow morning.\n\n"
        "BEATRICE\n"
        "And hear my judicial boundary plain before either of you touches a coat: I remain right "
        "here with Helena checking Arthur's sixty-four-thousand-dollar bank certification and "
        "double-checking our Savannah dock certificates. Do not let one mortal night watchman or "
        "harbor clerk catch sight of you on those pilings, because Eleanor Rutledge will smell "
        "foul play at fifty yards and every ounce of goodwill we earned at East Bay Street dies.\n\n"
        "HELENA\n"
        "You heard Beatrice, and remember our New Orleans pact from Bayou St. John, Katarina: "
        "not one syllable of this card changes once you walk out that door. If Bram Vermeer "
        "carries a European payout book proving he robbed Hollis Brokerage while billing "
        "Savannah four hundred ten thousand dollars, we drag it into bright light and release "
        "him clean on the spot.\n\n"
        "GABRIEL\n"
        "Zero mortals within three blocks, I hold the lower wharf stairs myself, and the instant "
        "Vermeer lays his European payout book under Rutledge's lamp tomorrow morning, Helena and "
        "I speak those seven words aloud so Vermeer walks out clear-headed and caught on his own "
        "ink. One hour to dusk, Katarina. Put on your dark wool; let us see what 'De Maas Weighs "
        "Every Florin Twice' buys Rotterdam tonight."
    )

    beat_201 = {
        "turn_metadata": {
            "beat_id": 201,
            "scene_title": "The Factor's Iron Rule",
            "location_id": "charleston_battery_inn_parlor",
            "in_world_timestamp": "2027-01-03T22:20:00Z",
            "in_world_day_label": "Sunday, Jan 3, 2027 - 5:20 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 5 minutes",
            "calendar_check": "Advances monotonically +2h 5m from Beat 200 (2027-01-03T20:15:00Z -> 2027-01-03T22:20:00Z, Sun Jan 3, 2027 5:20 PM EST). 1h 25m remain to Bram Vermeer's 6:45 PM wharf audit.",
            "why_cut_here": "Delivers honest kitchen-table accountability between Gabriel, Helena, and Katarina before launching Act I's conditional-trigger gambit, proving Katarina honors Beat 163's open-cards written off-switch oath strictly.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gabriel demands raw motive honesty from Katarina before backing her Vermeer intercept; Beatrice draws an absolute zero-mortal line.",
                    "what_if_they_fail": "If Katarina slips back into hidden control or touches a mortal watchman, she loses both Savannah's circle and Eleanor Rutledge's hearing.",
                    "why_now": "Vermeer unlocks his deserted King Street Wharf annex in seventy minutes, the last solitary window before Monday's 9:30 AM gavel.",
                },
                "value_charge_flip": "tactical_trust: tested_by_1986_sting -> anchored_by_written_offswitch",
                "active_opposition_and_clock": "16 hours to Mon Jan 4 sitting; Van Dijk already in Charleston flanking Vermeer.",
                "someone_behaves_badly": "Gabriel bluntly calls out how deeply Harriet Hollis's porch refusal stung Katarina, testing whether she is reverting to five-century compulsion reflex.",
            },
            "core_problem": "IS: Exposing Vermeer's concealed $410k European payout ledger requires a surgical gambit on a culpable immortal, yet every compulsion risks sliding back toward Katarina's old velvet addiction; SHOULD: Strict open-cards rules, zero mortal contact, and an ally-held written off-switch keep power honest.",
            "pressure_and_dilemma": "Doing nothing lets Vermeer and Van Dijk bury Policy #86-RTM-14's European side tomorrow morning; acting unilaterally betrays Gabriel and Helena.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Zero innocent mortals may be touched in Charleston or Geneva reciprocity collapses immediately.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Preparing surgical guild-pride counter against culpable immortal Vermeer while preserving 100% mortal autonomy for Rutledge and Harriet Hollis.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Katarina handed over the written Exception 2 phrase 'King Street Wharf, October 1986, Full Account' in advance",
                        "He will guard Vermeer's timber stairs to guarantee zero innocent Charleston mortals enter the block",
                    ],
                    "falsely_believes": ["Vermeer will be entirely caught off guard without an Exception 1 counter from Van Dijk"],
                    "hides": ["Quiet relief seeing Katarina pass his kitchen-table challenge cleanly"],
                    "must_not_know": ["That Van Dijk carries Katarina's genuine 1986 alias arson warrant to trip Exception 1"],
                },
                "npc_helena": {
                    "knows": [
                        "She holds the exact written Exception 2 release phrase beside Beatrice's Savannah seal",
                        "Harriet Hollis is bringing the original 1986 Tally Book into East Bay Street tomorrow",
                    ],
                    "falsely_believes": ["Exposing Vermeer's duplicate payout will settle Charleston cleanly by noon tomorrow"],
                    "hides": ["Steady determination never to let Savannah lose its moral center"],
                    "must_not_know": ["What 14-day North Sea escalation Van Dijk will fire back if Vermeer falls"],
                },
                "npc_beatrice_moreau": {
                    "knows": [
                        "Arthur's $64,000 private restitution draft for Harriet Hollis is bank-certified and unconditional",
                        "She must keep her own magistrate standing spotless before Eleanor Rutledge",
                    ],
                    "falsely_believes": ["Katarina and Gabriel are merely leveraging Vermeer's Dutch guild pride verbally without knowing every supernatural nuance"],
                    "hides": ["Dry appreciation for how fiercely Helena holds Katarina to open cards"],
                    "must_not_know": ["Supernatural mechanics of conditional compulsion"],
                },
            },
            "cause_and_effect": "Beat 200 yielded page four of Hollis's 1986 Tally Book and left Katarina stinging from Harriet's refusal -> Because Gabriel challenges her motive straight and Katarina hands over the written Exception 2 off-switch beforehand -> Katarina and Gabriel head onto the fog-wrapped wharf aligned for 6:45 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Comfort Katarina softly and rubber-stamp her plan.",
                    "original_chosen_reaction": "Name the exact sting of Harriet Hollis's refusal aloud and make Katarina examine her own motive across the table.",
                    "new_light_reframe": "Honors Beat 62's kitchen-table pact: equal partners challenge each other instead of flattering.",
                    "voice_fingerprint_check": "Direct, unsparing, deeply loving realist.",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "obvious_cliche_reaction": "Join the cloak-and-dagger wharf mission.",
                    "original_chosen_reaction": "Draw a razor judicial firewall staying back with Helena and Arthur's bank drafts.",
                    "new_light_reframe": "Preserves Beatrice's institutional dignity and realism.",
                    "voice_fingerprint_check": "Crisp Savannah magistrate protecting courtroom integrity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Gabriel naming the wound openly makes it impossible to fool herself, stripping away the last temptation of petty revenge.",
                    "whole_life_pressure": "One hour until Bram Vermeer unlocks his deserted wharf annex in the January mist.",
                    "sensory_perceptions": {
                        "sight": "Fresh black ink on the cream Exception Two card resting beside Helena's sapphire brooch.",
                        "hearing": "Distant harbor foghorn groaning across Charleston Battery.",
                        "touch_and_kinesthetics": "Healed right-forearm iron line steady beneath charcoal wool.",
                        "smell": "Beeswax candle, sea mist, and warm vervain.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Handing Camille the Bayou St. John release card in Beat 163 before meeting Etienne Vasseur."],
                    "emotions": {
                        "surface_emotion": "crystal_focused_candor",
                        "hidden_underlying_emotion": "deep_gratitude_for_a_partner_who_keeps_her_honest",
                    },
                    "needs": ["Plant trg_s4_vermeer_1986_reinsurance_echo cleanly on culpable immortal Vermeer with zero mortals nearby"],
                    "intentions": "Await player move intercepting Bram Vermeer at 6:45 PM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Testing Katarina honestly instead of swallowing doubts feels like the real anchor of their home.",
                    "whole_life_pressure": "Must ensure zero Charleston dockworkers wander within three blocks of Vermeer's timber stairs at 6:45 PM.",
                    "sensory_perceptions": {
                        "sight": "Katarina's steady eyes answering his challenge without a trace of defensiveness.",
                        "hearing": "Helena reading the written off-switch phrase cleanly aloud.",
                        "touch_and_kinesthetics": "Warm wool coat lining as he prepares to step back into January fog.",
                        "smell": "Candle wax and cold harbor salt.",
                        "taste": "Dry coffee.",
                    },
                    "triggered_memories": ["Swearing in Beat 62 that whenever she feels tempted by a shortcut, he will argue straight across the kitchen table."],
                    "emotions": {
                        "surface_emotion": "blunt_protective_candor",
                        "hidden_underlying_emotion": "fierce_steadiness_walking_into_the_fog_beside_her",
                    },
                    "needs": ["Lock down the lower wharf stairs cleanly for ten minutes at 6:45 PM"],
                    "intentions": "Walk down to King Street Wharf with Katarina ahead of Vermeer's 6:30 PM arrival.",
                    "internal_monologue": "She put the off-switch in Helena's hand before she even reached for her coat. Ten minutes on cold timber, zero mortals near, and tomorrow Bram Vermeer weighs every florin twice.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Holding the written off-switch card physically keeps Savannah's moral compass firmly in mortal hands.",
                    "whole_life_pressure": "Reviewing Arthur's $64,000 restitution paperwork with Beatrice for tomorrow's 9:30 AM docket.",
                    "sensory_perceptions": {
                        "sight": "Crisp ink reading 'King Street Wharf, October 1986, Full Account' inside her coat pocket.",
                        "hearing": "Beatrice laying down her clean judicial firewall.",
                        "touch_and_kinesthetics": "Beat 1 sapphire brooch solid against her dark wool lapel.",
                        "smell": "Lemon vervain and candle smoke.",
                        "taste": "Bitter herbal tea.",
                    },
                    "triggered_memories": ["Speaking Exception Two cleanly on Royal Street in Beat 141 to free Olivier Lemaire."],
                    "emotions": {
                        "surface_emotion": "steady_principled_alignment",
                        "hidden_underlying_emotion": "watchful_calm_ready_for_tomorrow_morning",
                    },
                    "needs": ["Keep Beatrice's restitution folio spotless for 9:30 AM tomorrow"],
                    "intentions": "Remain at the Battery Inn parlor with Beatrice while Katarina and Gabriel handle Vermeer.",
                    "internal_monologue": "Zero mortals touched, written off-switch in my pocket, and Harriet Hollis's tally book waiting at nine-thirty. Go finish this clean, Katarina.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_bram_vermeer",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Still smarting from Willem van Dijk's superior Meeting Street lecture.",
                    "whole_life_pressure": "Walking down into the quiet harbor fog toward his deserted King Street Wharf annex for his solitary 6:30 PM Sunday audit.",
                    "sensory_perceptions": {
                        "sight": "Empty wet planks and brass lintel plaque reading 'De Maas Weighs Every Florin Twice'.",
                        "hearing": "Tide slapping gently beneath silent pilings.",
                        "touch_and_kinesthetics": "Brass mortise key sliding smooth into the annex lock.",
                        "smell": "Wet timber, salt fog, and aged Dutch ledger leather.",
                        "taste": "Cold evening air.",
                    },
                    "triggered_memories": ["Van Dijk condescendingly checking his 1986 loss brief like a schoolmaster."],
                    "emotions": {
                        "surface_emotion": "prickly_dutch_self_importance",
                        "hidden_underlying_emotion": "quiet_unease_about_policy_86_rtm_14s_european_ledger",
                    },
                    "needs": ["Confirm his concealed 1986 Maas-Charleston payout ledger is undisturbed and lock it tight"],
                    "intentions": "Inspect the timber annex vault alone before walking back up King Street.",
                    "internal_monologue": "Not a dockhand within three blocks, just cold salt air and clean ledgers. Five minutes to verify the 1986 European payout book sits locked tight, and tomorrow morning Van Dijk sees how Charleston is run.",
                    "offscreen_activity": "At 6:30 PM, culpable immortal Bram Vermeer unlocks his completely deserted King Street Wharf timber annex alone to check his concealed 1986 European payout ledger.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_201_script},
        "player_handoff": {
            "active_dilemma": "Helena holds your written Exception 2 off-switch card and Beatrice drew a strict zero-mortal boundary while Bram Vermeer just unlocked his completely deserted King Street Wharf timber annex.",
            "prompt": "Walking into the harbor mist at 6:45 PM while Gabriel guards the empty plank stairs, how do you confront culpable immortal Bram Vermeer and plant trg_s4_vermeer_1986_reinsurance_echo?",
        },
    }

    # =========================================================================
    # BEAT 202: King Street Wharf Annex - Policy Eighty-Six Rotterdam Fourteen
    # =========================================================================
    move_202 = (
        "Advancing one hour and twenty-five minutes to Sunday dusk at 6:45 PM EST inside culpable "
        "240-year-old Rotterdam factor Bram Vermeer's completely deserted King Street Wharf timber "
        "annex while Gabriel secures the empty plank stairs guaranteeing zero Charleston mortals "
        "within three blocks, I step openly into the yellow oil-lamp pool under my sole true legal "
        "name, Katarina Petrova. Invoking his genuine 1742 Rotterdam Marine Exchange motto stamped "
        "over his brass lintel, 'De Maas Weighs Every Florin Twice,' I hold three calm seconds of "
        "eye contact and plant trg_s4_vermeer_1986_reinsurance_echo cleanly onto his fierce Dutch "
        "underwriter pride: the instant Vermeer claims an uncompensated $410,000 loss on Policy "
        "#86-RTM-14 before Commissioner Eleanor Rutledge tomorrow morning, his mercantile honor "
        "compels him to lay the unredacted November 1986 Maas-Charleston Payout Ledger straight "
        "onto open record proving Rotterdam paid him $410,000 twice while starving Hollis Brokerage, "
        "suspending immediately under Exception One if Willem van Dijk invokes Rotterdam's 1790 "
        "Admiralty Commercial Secrecy Seal beside an authenticated 1986 Charleston arson warrant "
        "bearing my old 1986 alias cursive, and dissolving permanently to zero under Exception Two "
        "the instant Sovereign Eighth Peer Helena and Gabriel lay Harriet Hollis's smoke-stained "
        "1986 Tally Book beside Beatrice Moreau's Savannah seal and speak 'King Street Wharf, "
        "October 1986, Full Account' aloud."
    )

    beat_202_script = (
        "INT. BRAM VERMEER'S KING STREET WHARF TIMBER ANNEX - DUSK (SUNDAY, JAN 3, 2027 - 6:45 PM EST)\n\n"
        "A hooded oil lamp lights empty pine rafters and stacked Dutch shipping ledgers above cold "
        "tidewater. Bram Vermeer, forty-four in outward years with neatly clipped blond beard and "
        "brass cufflinks, freezes beside his iron wall safe as Katarina's level gaze holds his "
        "across three quiet seconds. "
        + sc(
            "W",
            "person_or_agent",
            "npc_bram_vermeer",
            50,
            {
                "location": "charleston_king_street_wharf",
                "age": 240,
                "role": "rotterdam_lowcountry_marine_reinsurance_factor",
                "emotional": "prickly_dutch_self_importance -> bristling_mercantile_pride",
                "knowledge_gained": "katarina_petrova_cited_1742_de_maas_motto_face_to_face",
                "psychological_defense": "trg_s4_vermeer_1986_reinsurance_echo_active_sharp_dutch_intellect_intact",
            },
            "Katarina confronted culpable immortal Bram Vermeer strictly alone and planted trg_s4_vermeer_1986_reinsurance_echo",
        )
        + sc(
            "N",
            "rule_or_effect",
            "trg_s4_vermeer_1986_reinsurance_echo",
            75,
            {
                "name": "Bram Vermeer 1986 Maas-Charleston Reinsurance Double-Entry Echo",
                "condition": "Whenever Bram Vermeer testifies or files a formal Charleston 1986 Harbor Reciprocity exhibit claiming Katarina Petrova caused an uncompensated $410,000 loss on Policy #86-RTM-14, his fierce 1742 Rotterdam underwriter pride compels him to disclose the unredacted November 1986 Maas-Charleston Payout Ledger proving he collected $410,000 in duplicate European fire payouts while denying Hollis Dockside Brokerage.",
                "exceptions": [
                    "Exception 1: Suspends immediately if Syndic Willem van Dijk invokes the 1790 Rotterdam Admiralty Commercial Secrecy Seal paired with an authenticated 1986 Charleston arson warrant bearing Katarina's 1986 alias handwriting.",
                    "Exception 2: Dissolves cleanly to zero with full clear-headed awareness the instant Sovereign Eighth Peer Helena and Gabriel lay Harriet Hollis's 1986 Tally Book beside Beatrice Moreau's Savannah seal and speak 'King Street Wharf, October 1986, Full Account' aloud.",
                ],
                "hard_invariants": [
                    "Zero innocent Charleston mortals may be compelled",
                    "Vermeer's sharp Dutch underwriter intellect and pride stay completely intact",
                ],
                "intensity_driver": "dutch_underwriter_double_entry_pride_vs_van_dijk_condescension",
                "activation_status": "active",
            },
            "Katarina planted trg_s4_vermeer_1986_reinsurance_echo strictly on culpable immortal Bram Vermeer honoring Helena's written off-switch oath",
            trigger_id="trg_s4_vermeer_1986_reinsurance_echo",
            targets=["npc_bram_vermeer"],
        )
        + "\n\nVERMEER\n"
        "You actually read the brass lintel outside in this fog, Madame Petrova? 'De Maas Weighs "
        "Every Florin Twice.' Two hundred forty years balancing Rotterdam books in Carolina mud, "
        "and Willem van Dijk waltzes off a launch this afternoon lecturing me as if I were some "
        "junior dock clerk who forgot how to tally double-entry fire reinsurance!\n"
        "Do not flatter yourself thinking I owe Savannah charity tomorrow at nine-thirty. I still "
        "hold Maas-Charleston's floor before Commissioner Rutledge. Yet if anyone expects Bram "
        "Vermeer to swear an uncompensated four-hundred-ten-thousand-dollar loss on Policy "
        "Eighty-Six-RTM-Fourteen while hiding our November 1986 European payout ledger inside this "
        "safe, real Rotterdam underwriters do NOT falsify balance sheets for Van Dijk's politics! "
        "I will bring the unredacted payout ledger straight into East Bay Street myself!\n\n"
        "Vermeer turns the iron safe dial briskly with wounded Dutch rigor, checking his brass "
        "cufflinks with sharp, wary amusement.\n\n"
        "VERMEER\n"
        "Naturally, should Syndic van Dijk lay Rotterdam's 1790 Admiralty Commercial Secrecy Seal "
        "beside Charleston's authentic 1986 arson warrant carrying your own old alias cursive, "
        "Admiralty Charter secrecy binds my tongue on the spot and my European book snaps shut! "
        "And do not look too pleased, Madame: Willem locked both of those exact documents inside "
        "his leather folio two hours ago. Now step off my wet timber before the harbor patrol "
        "spots two strangers on my quay.\n\n"
        "Vermeer sweeps past Katarina down the dark plank stair into fog. Ten seconds later "
        "Gabriel steps smoothly out from the empty pilings below, glancing back up King Street.\n\n"
        "GABRIEL\n"
        "Zero mortals within three blocks, three quiet seconds on a two-hundred-forty-year-old "
        "Dutch shark, and he just confirmed Van Dijk carries your genuine 1986 alias warrant for "
        "Exception One. Let us get straight back to Helena and Beatrice; tomorrow at nine-thirty "
        "we put the full truth of October 1986 onto East Bay Street."
    )

    beat_202 = {
        "turn_metadata": {
            "beat_id": 202,
            "scene_title": "Policy Eighty-Six Rotterdam Fourteen",
            "location_id": "charleston_king_street_wharf",
            "in_world_timestamp": "2027-01-03T23:45:00Z",
            "in_world_day_label": "Sunday, Jan 3, 2027 - 6:45 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 25 minutes",
            "calendar_check": "Advances monotonically +1h 25m from Beat 201 (2027-01-03T22:20:00Z -> 2027-01-03T23:45:00Z, Sun Jan 3, 2027 6:45 PM EST). 14h 45m remain to Mon Jan 4 9:30 AM Charleston sitting.",
            "why_cut_here": "Plants Act I's surgical conditional rule strictly on culpable immortal Bram Vermeer (zero innocent mortals touched!), preserves his sharp Dutch pride intact, and telegraphs Willem van Dijk's exact Exception 1 counter-hammer (the 1790 Admiralty Secrecy Seal + Katarina's genuine 1986 alias cursive) for tomorrow's climax.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants Vermeer's concealed 1986 European payout ledger forced onto Eleanor Rutledge's open table; Vermeer wants to assert his Rotterdam pride against Van Dijk.",
                    "what_if_they_fail": "Vermeer hides Policy #86-RTM-14's duplicate payout and secures unilateral Charleston port sanctions against Savannah.",
                    "why_now": "Vermeer's solitary 6:45 PM Sunday wharf audit is the only window before Monday 9:30 AM.",
                },
                "value_charge_flip": "vermeer_leverage: concealed_fraud -> primed_to_self_expose_under_exception_collision",
                "active_opposition_and_clock": "14h 45m to Mon Jan 4 sitting; Van Dijk armed with the 1790 Admiralty Secrecy Seal + Katarina's genuine 1986 alias warrant.",
                "someone_behaves_badly": "Vermeer snaps condescendingly at Van Dijk's 'junior dock clerk' lectures and orders Katarina off his timber with prickly mercantile arrogance.",
            },
            "core_problem": "IS: Vermeer's rule will force his duplicate $410k European payout ledger into daylight, yet Van Dijk already holds the exact Exception 1 hammer (Katarina's real 1986 alias arson warrant); SHOULD: Owning 1986 openly before Vermeer even speaks defuses Van Dijk's shock value so Exception 2 dissolves Vermeer cleanly after the ledger hits the table.",
            "pressure_and_dilemma": "Katarina must confess her genuine 1986 alias handwriting voluntarily before Rutledge so Van Dijk's Exception 1 loses moral bite, while Helena and Gabriel time Exception 2 cleanly without touching a single mortal.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Zero innocent Charleston mortals touched; Rotterdam's Lowcountry factor is now primed to expose Dutch double-billing.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "14h 45m to Mon Jan 4 sitting; Katarina just confirmed Van Dijk carries her genuine 1986 alias arson warrant.",
                },
                {
                    "trigger_id": "trg_s4_vermeer_1986_reinsurance_echo",
                    "status": "firing",
                    "targets": ["npc_bram_vermeer"],
                    "interaction_or_collision": "Freshly planted strictly on culpable 240-year-old immortal Bram Vermeer with Exception 1 (1790 Admiralty Seal + 1986 alias warrant) and Exception 2 (written card held by Helena & Gabriel).",
                },
            ],
            "who_knows_what": {
                "npc_bram_vermeer": {
                    "knows": [
                        "Katarina Petrova cited his 1742 Rotterdam lintel motto face-to-face",
                        "Willem van Dijk carries Rotterdam's 1790 Admiralty Secrecy Seal and Katarina's genuine 1986 alias warrant",
                    ],
                    "falsely_believes": ["His sudden determination to carry the unredacted November 1986 European payout ledger into East Bay Street is pure Rotterdam double-entry pride proving his independence from Van Dijk"],
                    "hides": ["Fierce private resentment toward Willem van Dijk's Meeting Street lecture"],
                    "must_not_know": ["That Katarina just planted trg_s4_vermeer_1986_reinsurance_echo on him"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Zero mortals came within three blocks of King Street Wharf",
                        "Van Dijk holds both the 1790 Admiralty Secrecy Seal and Katarina's genuine 1986 alias arson warrant",
                    ],
                    "falsely_believes": ["Katarina's voluntary 1986 disclosure plus Helena's Exception 2 will wrap up Charleston cleanly"],
                    "hides": ["Sharp protective pride watching Katarina run a clean, surgical gambit with zero collateral"],
                    "must_not_know": ["That Van Dijk will respond to Charleston's defeat by hitting Celeste's Paris bank with a 14-day North Sea bond Tuesday"],
                },
            },
            "cause_and_effect": "Beat 201 locked down Helena's written Exception 2 off-switch -> Because Katarina plants trg_s4_vermeer_1986_reinsurance_echo strictly on culpable immortal Bram Vermeer while learning Van Dijk holds her genuine 1986 alias warrant -> Savannah's team walks into Monday morning's hearing fully braced for Exception 1.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_bram_vermeer",
                    "obvious_cliche_reaction": "Turn into a glassy-eyed drone confessing his crimes immediately.",
                    "original_chosen_reaction": "Stay sharp, arrogant, and defensively proud of Dutch double-entry honor while mocking Katarina with Van Dijk's Exception 1 documents.",
                    "new_light_reframe": "Demonstrates intelligent conditional compulsion leaving adult rival agency intact.",
                    "voice_fingerprint_check": "Prickly Dutch marine underwriter speaking in florins, balance sheets, and Admiralty charters.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Celebrate prematurely.",
                    "original_chosen_reaction": "Flag Van Dijk's 1986 alias warrant immediately so they brief Helena and Beatrice tonight.",
                    "new_light_reframe": "Keeps suspense taut entering Monday's hearing.",
                    "voice_fingerprint_check": "Crisp tactical scout cataloging both win and counter-risk.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Executing a razor-clean three-second psychological lock on a culpable predator while leaving every innocent mortal untouched feels like mastery finally aligned with conscience.",
                    "whole_life_pressure": "Fourteen hours until she takes the oak witness rail under her true name before Eleanor Rutledge and Harriet Hollis.",
                    "sensory_perceptions": {
                        "sight": "Yellow oil lamp gleaming on Vermeer's iron safe and stacked Dutch leather ledgers.",
                        "hearing": "Tidewater lapping under pine pilings and Vermeer's brisk boots descending into fog.",
                        "touch_and_kinesthetics": "Cold harbor mist on her cheek; Beat 59 scarred palm warm inside her wool pocket.",
                        "smell": "Lamp kerosene, salt brine, and old leather.",
                        "taste": "Wet harbor mist.",
                    },
                    "triggered_memories": ["Planting De Vries's Scheldt echo in Beat 152 and Vasseur's Creole factor echo in Beat 166."],
                    "emotions": {
                        "surface_emotion": "ice_clear_surgical_poise",
                        "hidden_underlying_emotion": "taut_anticipation_for_tomorrow_mornings_daylight_reckoning",
                    },
                    "needs": ["Brief Helena and Beatrice on Van Dijk's 1986 alias warrant", "Face Monday 9:30 AM cleanly under her true legal name"],
                    "intentions": "Await player move taking the witness rail Monday morning at Charleston Harbor Exchange.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_bram_vermeer",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "trg_s4_vermeer_1986_reinsurance_echo is freshly seated inside his genuine 1742 Rotterdam double-entry pride and resentment of Van Dijk.",
                    "whole_life_pressure": "Must lock his timber annex and prepare his Monday 9:30 AM testimony beside Willem van Dijk.",
                    "sensory_perceptions": {
                        "sight": "Unredacted November 1986 Maas-Charleston European payout ledger resting inside his iron safe.",
                        "hearing": "Foghorns drifting low past Fort Sumter.",
                        "touch_and_kinesthetics": "Heavy ledger leather solid in his gloved fingers as he slips it into his briefcase.",
                        "smell": "Oil lamp smoke and damp cypress.",
                        "taste": "Salt fog.",
                    },
                    "triggered_memories": ["Van Dijk calling his Charleston desk sloppy an hour ago on Meeting Street."],
                    "emotions": {
                        "surface_emotion": "bristling_mercantile_pride",
                        "hidden_underlying_emotion": "stubborn_urge_to_prove_rotterdam_double_entry_never_cheats_its_own_books",
                    },
                    "needs": ["Carry the complete 1986 ledger to East Bay Street tomorrow so nobody questions his balance sheets"],
                    "intentions": "Lock the annex and return to his Meeting Street flat ready for 9:30 AM.",
                    "internal_monologue": "Let Willem sit beside me tomorrow if he wants. Bram Vermeer keeps real double-entry books, and unless he invokes the 1790 Admiralty Seal with her 1986 warrant, nobody hides a single florin on my watch.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Standing guard on the exact wharf where he grieved 1986 while Katarina works cleanly beside him settles an old private score.",
                    "whole_life_pressure": "Cold harbor mist dampens his coat; they need a brief night's rest before Monday's 9:30 AM gavel.",
                    "sensory_perceptions": {
                        "sight": "Vermeer's silhouette vanishing up King Street into yellow fog.",
                        "hearing": "Empty harbor planks creaking softly beneath tidal swell.",
                        "touch_and_kinesthetics": "Closed silver pocket watch solid inside his breast pocket.",
                        "smell": "Cold brine and creosote.",
                        "taste": "Damp salt air.",
                    },
                    "triggered_memories": ["Guarding Etienne Vasseur's Bayou St. John stairs in Beat 166."],
                    "emotions": {
                        "surface_emotion": "razor_tactical_calm",
                        "hidden_underlying_emotion": "quiet_pride_watching_her_keep_every_mortal_safe",
                    },
                    "needs": ["Get back to the Battery Inn and prepare Helena for Van Dijk's Exception 1 move"],
                    "intentions": "Walk back up King Street with Katarina.",
                    "internal_monologue": "Zero mortals touched, clean off-switch in Helena's coat, and we know Van Dijk's exact card before he plays it. Let Monday morning come.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Keeping Beatrice's Savannah restitution docket spotless while holding the written Exception 2 card ready.",
                    "whole_life_pressure": "Coordinating tomorrow's 9:30 AM live encrypted video link with Savannah (Arthur, Lukas, Margot) and New Orleans / Paris (Camille, Celeste).",
                    "sensory_perceptions": {
                        "sight": "Arthur's bank-certified $64,000 check resting beside her sapphire brooch.",
                        "hearing": "Beatrice checking Monday's Charleston docket list by lamplight.",
                        "touch_and_kinesthetics": "Warm porcelain vervain cup between her palms.",
                        "smell": "Lemon vervain and ink.",
                        "taste": "Bitter herbal tea.",
                    },
                    "triggered_memories": ["Preparing for Royal Street Vault in New Orleans three weeks ago."],
                    "emotions": {
                        "surface_emotion": "composed_eighth_peer_readiness",
                        "hidden_underlying_emotion": "steady_resolve_to_protect_harriet_hollis_and_savannah_equally",
                    },
                    "needs": ["Confirm tomorrow's live video bridge with Savannah, New Orleans, and Paris"],
                    "intentions": "Wait for Katarina and Gabriel to return from King Street Wharf.",
                    "internal_monologue": "Nine-thirty tomorrow we open East Bay Street in full sunlight, zero secrets, and let Eleanor Rutledge judge what Rotterdam really did in 1986.",
                    "offscreen_activity": "At Charleston Battery Inn, Helena and Beatrice test Monday morning's encrypted video bridge to Whitaker Archive, New Orleans, and Celeste's Paris bank.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_202_script},
        "player_handoff": {
            "active_dilemma": "trg_s4_vermeer_1986_reinsurance_echo is cleanly armed on culpable immortal Bram Vermeer with zero mortals touched, yet Willem van Dijk holds your genuine 1986 Charleston alias arson warrant to trip Exception 1 tomorrow morning.",
            "prompt": "Taking the oak witness rail openly at 9:30 AM Monday inside Charleston Harbor Exchange before uncompelled Eleanor Rutledge, Harriet Hollis, Vermeer, and Van Dijk, how do you deliver your sworn daylight testimony under Katarina Petrova's true name?",
        },
    }

    # =========================================================================
    # BEAT 203: Charleston Harbor Exchange - Sworn Daylight on East Bay Street
    # =========================================================================
    move_203 = (
        "Advancing fourteen hours and forty-five minutes to Monday morning, January 4, 2027 at "
        "9:30 AM EST inside sunlit Charleston Harbor Exchange on East Bay Street as live encrypted "
        "monitors connect Savannah (Arthur Pendelton, Lukas Steiner, Margot Beauchamp) and New "
        "Orleans and Paris (Camille Bouchard-Dupre and Celeste de Montclair), I step openly to "
        "the oak witness rail under my sole true legal name, Katarina Petrova. Placing my Beat 59 "
        "scarred left palm flat on Commissioner Eleanor Rutledge's admiralty Bible with zero "
        "velvet evasion, I swear openly to staging the October 1986 King Street Wharf fire under "
        "my old alias, clear Hollis Dockside Brokerage's name unconditionally on public record, "
        "and lay Arthur's bank-certified $64,000 private restitution draft straight onto the bench "
        "without asking Harriet Hollis for silence, then yield calmly to Bram Vermeer's claim."
    )

    beat_203_script = (
        "INT. CHARLESTON HARBOR EXCHANGE - MAIN ADMIRALTY HALL - MORNING (MONDAY, JAN 4, 2027 - 9:30 AM EST / 3:30 PM CET)\n\n"
        "Bright coastal light floods oak galleries packed with uncompelled maritime clerks. "
        "Uncompelled Harriet Hollis sits in row one gripping her father's smoke-stained 1986 "
        "Tally Book as Katarina completes her unvarnished sworn testimony and sets Arthur's "
        "unconditional $64,000 bank draft cleanly beside Eleanor Rutledge's brass gavel. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "charleston_harbor_exchange",
                "emotional": "ice_clear_surgical_poise -> unbowed_daylight_candor_under_oath",
                "knowledge_gained": "sworn_1986_charleston_testimony_and_unconditional_hollis_restitution_entered_on_open_record",
            },
            "Katarina Petrova testified openly under her true legal name owning October 1986 and entering unconditional $64,000 private restitution for Hollis Brokerage",
        )
        + "\n\nRUTLEDGE\n"
        "Let South Carolina's permanent harbor record reflect at nine-forty-four sharp: Katarina "
        "Petrova appeared personally under her sole legal name, acknowledged her October 1986 "
        "alias and staged warehouse fire without evasion, and lodged sixty-four thousand dollars "
        "in unconditional private civil restitution for Hollis Dockside Brokerage. "
        + sc(
            "M",
            "person_or_agent",
            "npc_eleanor_rutledge",
            25,
            {
                "location": "charleston_harbor_exchange",
                "emotional": "crisp_unimpressed_lowcountry_rigor -> sober_measured_respect_for_candor",
                "knowledge_gained": "katarina_admitted_1986_alias_voluntarily_and_deposited_unconditional_restitution",
            },
            "Commissioner Eleanor Rutledge logged Katarina's unvarnished 1986 confession and unconditional restitution",
        )
        + " Miss Hollis, your father's ledger stands before this bench; do you wish to speak "
        "before Maas-Charleston takes the rail?\n\n"
        "HARRIET\n"
        "Only two plain sentences, Commissioner. Money does not buy my handshake, Miss Petrova, "
        "yet standing up in daylight owning your own fire without lawyers hiding your face is "
        "more spine than I expected out of Savannah. "
        + sc(
            "M",
            "person_or_agent",
            "npc_harriet_hollis",
            25,
            {
                "location": "charleston_harbor_exchange",
                "emotional": "sharp_unforgiving_dignified_grievance -> grim_reluctant_acknowledgment",
                "knowledge_gained": "katarina_owned_1986_fire_publicly_without_demanding_a_release",
            },
            "Uncompelled Harriet Hollis acknowledged Katarina's daylight candor without granting easy forgiveness",
        )
        + " Now put Mister Bram Vermeer under oath and ask him why Maas-Charleston stamped my "
        "father's claim denied on page four of this smoke-stained book!\n\n"
        "Beside impassive Willem van Dijk, Bram Vermeer rises briskly carrying his thick calfskin "
        "briefcase, laying Maas-Charleston's loss abstract squarely on the brass rail with crisp "
        "Dutch polish.\n\n"
        "VERMEER\n"
        "With deep sympathy for Miss Hollis, Commissioner Rutledge, honest underwriting follows "
        "policy exclusions, not emotion. Because Katarina Petrova just confessed deliberate "
        "October 1986 arson under oath, Maas-Charleston Marine formally renews its uncompensated "
        "four-hundred-ten-thousand-dollar commercial claim under Policy Eighty-Six-RTM-Fourteen "
        "and petitions Charleston Harbor Commissioners for immediate coastal reciprocity sanctions "
        "against Savannah's Eighth Seat until paid in full!\n\n"
        "VAN DIJK\n"
        "And Rotterdam's North Sea Maritime Directorate seconds that reciprocity petition on open "
        "record, Commissioner. You heard her own sworn confession to an eighty-six port fire; "
        "honor maritime comity and stamp the coastal hold before noon.\n\n"
        "HELENA\n"
        "Hold your ink, Syndic van Dijk. Savannah's Eighth Chair is sitting right here in broad "
        "daylight paying Hollis Brokerage out of private funds, and Arthur Pendelton's certified "
        "checks are already cleared by Chatham County bank seal. Nobody freezes Bay Street "
        "shipping before Maas-Charleston answers for its own books!\n\n"
        "GABRIEL\n"
        "Check page four of Miss Hollis's Tally Book beside Mister Vermeer's sleek briefcase, "
        "Commissioner Rutledge. Ask him why he looks so nervous holding that brass clasp.\n\n"
        "BEATRICE\n"
        "Not before Savannah exercises its reciprocal cross-examination right, Commissioner "
        "Rutledge! Miss Petrova, your witness stands at the brass rail."
    )

    beat_203 = {
        "turn_metadata": {
            "beat_id": 203,
            "scene_title": "Sworn Daylight on East Bay Street",
            "location_id": "charleston_harbor_exchange",
            "in_world_timestamp": "2027-01-04T14:30:00Z",
            "in_world_day_label": "Monday, Jan 4, 2027 - 9:30 AM EST / 8:30 AM CST / 3:30 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "14 hours 45 minutes",
            "calendar_check": "Advances monotonically +14h 45m from Beat 202 (2027-01-03T23:45:00Z -> 2027-01-04T14:30:00Z, Mon Jan 4, 2027 9:30 AM EST).",
            "why_cut_here": "Katarina voluntarily confesses her 1986 alias and lodges unconditional $64,000 restitution (defusing Van Dijk's shock weapon in advance while earning Harriet Hollis's fierce, unsentimental nod), setting the exact trigger cue as Vermeer formally claims an 'uncompensated $410,000 loss' on Policy #86-RTM-14.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Vermeer and Van Dijk want Eleanor Rutledge to stamp immediate coastal reciprocity sanctions off Katarina's confession; Katarina wants the floor for cross-examination.",
                    "what_if_they_fail": "Charleston freezes 40% of Savannah's coastal freight and hangs $410k in fraudulent Dutch claims around Savannah's Eighth Seat.",
                    "why_now": "Vermeer just spoke the exact trigger condition ('uncompensated $410,000 claim under Policy 86-RTM-14') into open record.",
                },
                "value_charge_flip": "hearing_momentum: confession_earned_respect -> vermeer_demands_410k_sanctions",
                "active_opposition_and_clock": "Live Charleston Harbor Exchange sitting with Van Dijk flanking Vermeer; trg_s4_vermeer_1986_reinsurance_echo poised on hair-trigger.",
                "someone_behaves_badly": "Vermeer expresses oily 'sympathy' for Harriet Hollis while using Katarina's honest confession to demand $410,000 and coastal port sanctions.",
            },
            "core_problem": "IS: Vermeer and Van Dijk just weaponized Katarina's own honest 1986 confession to demand immediate coastal port sanctions; SHOULD: Exposing Vermeer's concealed $410,000 duplicate payout right now turns Rotterdam's greed into its own undoing.",
            "pressure_and_dilemma": "Katarina must fire Vermeer's double-entry trigger cleanly without touching a mortal clerk, brace for Van Dijk's Exception 1 strike, and execute Exception 2 cleanly in front of Commissioner Rutledge.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Willem van Dijk formally seconds Charleston sanctions in person to tighten Rotterdam's Atlantic grip.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Exception 1 satisfied cleanly: Katarina testified openly under her true legal name alongside Sovereign Eighth Peer Helena with zero mortals compelled.",
                },
                {
                    "trigger_id": "trg_s4_vermeer_1986_reinsurance_echo",
                    "status": "firing",
                    "targets": ["npc_bram_vermeer"],
                    "interaction_or_collision": "Trigger condition just met verbatim as Vermeer claimed an uncompensated $410,000 loss on Policy #86-RTM-14 before Eleanor Rutledge.",
                },
            ],
            "who_knows_what": {
                "npc_eleanor_rutledge": {
                    "knows": [
                        "Katarina owned her 1986 fire and alias openly and lodged unconditional $64,000 restitution",
                        "Vermeer is demanding $410,000 and coastal sanctions under Policy #86-RTM-14 seconded by Willem van Dijk",
                    ],
                    "falsely_believes": ["Vermeer's Policy #86-RTM-14 loss claim may actually be legally unpaid unless Savannah proves otherwise"],
                    "hides": ["Sharp annoyance at a European syndic telling a South Carolina bench when to stamp coastal holds"],
                    "must_not_know": ["That Katarina planted a supernatural rule on Vermeer"],
                },
                "npc_willem_van_dijk": {
                    "knows": [
                        "Katarina just admitted 1986 arson voluntarily under oath",
                        "His leather folio holds Rotterdam's 1790 Admiralty Secrecy Seal and Katarina's genuine 1986 alias warrant",
                    ],
                    "falsely_believes": ["Vermeer is about to close the $410,000 sanction cleanly without opening Maas-Charleston's European ledger"],
                    "hides": ["Cold satisfaction believing Savannah's own honesty just hung itself"],
                    "must_not_know": ["That Vermeer brought the unredacted November 1986 payout ledger into the hall inside his briefcase"],
                },
                "npc_harriet_hollis": {
                    "knows": [
                        "Katarina publicly cleared Hollis Brokerage and offered unconditional restitution without asking for a release",
                        "Vermeer is claiming $410,000 in damages after starving her father out in 1986",
                    ],
                    "falsely_believes": ["Vermeer simply sat on his money rather than collecting a fraudulent duplicate payout in Europe"],
                    "hides": ["Hot fury watching Vermeer feign sympathy for her father"],
                    "must_not_know": ["What sits inside Vermeer's calfskin briefcase right now"],
                },
            },
            "cause_and_effect": "Beat 202 armed Vermeer's double-entry trigger -> Because Katarina confesses 1986 cleanly under oath and Vermeer formally claims an uncompensated $410,000 loss on Policy #86-RTM-14 -> Beatrice claims Savannah's reciprocal cross-examination floor right as Vermeer's rule catches fire.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_harriet_hollis",
                    "obvious_cliche_reaction": "Soften instantly and hug Katarina after the $64,000 check.",
                    "original_chosen_reaction": "Keep her handshake withheld yet grudgingly credit Katarina's spine before pivoting her anger straight onto Bram Vermeer.",
                    "new_light_reframe": "Preserves Harriet's authentic dignity while aligning her squarely against Rotterdam's fraud.",
                    "voice_fingerprint_check": "Plainspoken, unsentimental Charleston surveyor.",
                },
                {
                    "character_id": "npc_willem_van_dijk",
                    "obvious_cliche_reaction": "Monologue villainously at the gallery.",
                    "original_chosen_reaction": "Speak two razor-clipped sentences seconding the sanction to push Rutledge toward an immediate stamp.",
                    "new_light_reframe": "Shows Van Dijk's ruthless economy of pressure.",
                    "voice_fingerprint_check": "Austere Dutch patrician treating courts like balance sheets.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Harriet Hollis acknowledge her spine in open court without asking for forgiveness settles a forty-year weight off her chest.",
                    "whole_life_pressure": "One crisp question fires Vermeer's double-entry trigger; Van Dijk's leather folio sits three feet away ready for Exception 1.",
                    "sensory_perceptions": {
                        "sight": "Vermeer's thick calfskin briefcase resting beside his polished black oxford.",
                        "hearing": "Beatrice Moreau's clear Savannah cadence handing her the cross-examination floor.",
                        "touch_and_kinesthetics": "Beat 59 scarred palm steady on the oak witness rail.",
                        "smell": "Polished oak, coastal sun, and old paper.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Standing at Beatrice's oak rail in Beat 154 waiting for Pieter De Vries to open his case."],
                    "emotions": {
                        "surface_emotion": "unbowed_daylight_candor_under_oath",
                        "hidden_underlying_emotion": "razor_focus_for_the_coming_collision",
                    },
                    "needs": ["Fire Vermeer's double-entry echo cleanly", "Let Helena and Gabriel dissolve it via Exception 2 after Van Dijk strikes"],
                    "intentions": "Await player move cross-examining Bram Vermeer directly.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_bram_vermeer",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Speaking 'uncompensated $410,000 claim under Policy 86-RTM-14' sends a sharp jolt through his 1742 Rotterdam double-entry pride.",
                    "whole_life_pressure": "The unredacted November 1986 payout ledger sits heavy right inside his calfskin briefcase.",
                    "sensory_perceptions": {
                        "sight": "Katarina Petrova's calm eyes fixing straight on his briefcase clasp.",
                        "hearing": "Harriet Hollis's cutting anger echoing across East Bay Street.",
                        "touch_and_kinesthetics": "Cold brass clasp of his briefcase right beneath his fingertips.",
                        "smell": "Mahogany polish and winter wool.",
                        "taste": "Dry Dutch tea.",
                    },
                    "triggered_memories": ["Van Dijk calling his Charleston books sloppy yesterday afternoon."],
                    "emotions": {
                        "surface_emotion": "smooth_underwriter_poise",
                        "hidden_underlying_emotion": "mounting_compulsion_to_prove_his_double_entry_books_are_complete",
                    },
                    "needs": ["Answer Savannah's cross-examination without looking like Van Dijk's errand boy"],
                    "intentions": "Face Katarina's question at the brass rail.",
                    "internal_monologue": "Let her ask whatever she likes. Nobody tells Bram Vermeer how to balance a Dutch marine ledger.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "One hand rests lightly over the cream Exception Two card in her pocket, ready to step forward the instant Van Dijk triggers Exception 1.",
                    "whole_life_pressure": "Watching both live screens (Savannah and New Orleans/Paris) and Harriet Hollis's smoke-stained book.",
                    "sensory_perceptions": {
                        "sight": "Harriet Hollis's weathered fingers gripping her father's 1986 Tally Book in row one.",
                        "hearing": "Eleanor Rutledge granting Beatrice reciprocal cross-examination.",
                        "touch_and_kinesthetics": "Crisp edges of Katarina's written off-switch card inside her coat pocket.",
                        "smell": "Old oak benches and harbor breeze.",
                        "taste": "Lemon vervain.",
                    },
                    "triggered_memories": ["Stepping up beside Simone Broussard in Beat 141 to speak Exception Two aloud."],
                    "emotions": {
                        "surface_emotion": "poised_sovereign_vigilance",
                        "hidden_underlying_emotion": "quiet_pride_watching_katarina_own_1986_without_flinching",
                    },
                    "needs": ["Time Exception 2 precisely with Gabriel once Vermeer's payout ledger lands on Rutledge's bench"],
                    "intentions": "Keep eyes locked on Van Dijk's leather folio.",
                    "internal_monologue": "She owned 1986 straight in daylight. Now watch Van Dijk's left hand the second Vermeer opens his briefcase.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Charleston live on her Paris desk monitor while keeping her newly scanned #NL-1791-09 stub beside her elbow.",
                    "whole_life_pressure": "Suspects Willem van Dijk is already preparing a fallback strike against her Paris bank if Charleston slips through his fingers.",
                    "sensory_perceptions": {
                        "sight": "Charleston Harbor Exchange framed crisp on her encrypted diplomatic screen.",
                        "hearing": "Vermeer claiming $410,000 in smooth Flemish-Dutch cadence over the speaker.",
                        "touch_and_kinesthetics": "Cool silver stylus tapping her Paris mahogany desk.",
                        "smell": "Parisian beeswax and espresso.",
                        "taste": "Black espresso.",
                    },
                    "triggered_memories": ["Watching Pieter De Vries crack open Gruber's Zurich pouch on live Savannah video two weeks ago."],
                    "emotions": {
                        "surface_emotion": "razor_amused_vigilance",
                        "hidden_underlying_emotion": "growing_alertness_for_van_dijks_fallback_strike_on_paris",
                    },
                    "needs": ["Watch whether Katarina breaks Vermeer cleanly and brace for Van Dijk's counter-move"],
                    "intentions": "Keep Geneva High Seat's line open beside Henrik Lindholm.",
                    "internal_monologue": "Well played owning 1986 before Willem could wave it like a club. Now spring the Dutchman's ledger and brace for whatever Willem swings at Paris tomorrow.",
                    "offscreen_activity": "From her restored 1919 Paris Merchant Bank, Celeste monitors Charleston Harbor Exchange's live diplomatic feed while keeping Senior Assessor Henrik Lindholm's Geneva line standing by.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_203_script},
        "player_handoff": {
            "active_dilemma": "Bram Vermeer just formally claimed an 'uncompensated $410,000 loss' on Policy #86-RTM-14 seconded by Willem van Dijk, putting trg_s4_vermeer_1986_reinsurance_echo on hair-trigger while Van Dijk's leather folio waits three feet away.",
            "prompt": "Taking Savannah's reciprocal cross-examination floor with zero mortal interference, how do you fire Vermeer's double-entry echo, absorb Van Dijk's Exception 1 strike, and clear Vermeer cleanly via Exception 2?",
        },
    }

    # =========================================================================
    # BEAT 204: Charleston Harbor Exchange - Every Florin Weighed Twice
    # =========================================================================
    move_204 = (
        "Holding my ground calmly twenty-two minutes into the sitting at Monday 9:52 AM EST "
        "without glancing once toward Commissioner Eleanor Rutledge or any mortal clerk, I ask "
        "Bram Vermeer dryly across the brass rail whether 'De Maas Weighs Every Florin Twice' "
        "truly permits Maas-Charleston to bill Savannah $410,000 on Policy #86-RTM-14 when "
        "Rotterdam already settled that claim in November 1986. As trg_s4_vermeer_1986_reinsurance_echo "
        "fires live and Vermeer slams the unredacted 1986 Maas-Charleston Payout Ledger onto "
        "Rutledge's bench, I stay razor-still watching Willem van Dijk strike back with Rotterdam's "
        "1790 Admiralty Secrecy Seal and my genuine 1986 alias arson warrant to trip Exception One, "
        "then step one clean pace aside so Helena and Gabriel lay Harriet Hollis's smoke-stained "
        "1986 Tally Book beside Beatrice's Savannah seal and speak Exception Two aloud to dissolve "
        "Vermeer's rule permanently to zero."
    )

    beat_204_script = (
        "INT. CHARLESTON HARBOR EXCHANGE - MAIN ADMIRALTY HALL - MORNING (MONDAY, JAN 4, 2027 - 9:52 AM EST)\n\n"
        "Bram Vermeer's hand halts dead over his briefcase clasp. Snapping both brass locks open, "
        "he lays a thick leather-bound November 1986 European payout ledger straight under "
        "Commissioner Eleanor Rutledge's brass lamp. "
        + sc(
            "W",
            "object",
            "obj_1986_vermeer_payout_ledger",
            75,
            {
                "spatial_location": "charleston_harbor_exchange_commissioner_bench",
                "physical_condition": "unredacted_nov_1986_maas_charleston_payout_ledger_proving_410k_duplicate_rotterdam_settlement",
                "ownership_possession": "impounded_by_commissioner_eleanor_rutledge_for_south_carolina_marine_fraud_audit",
            },
            "Bram Vermeer placed the unredacted November 1986 Maas-Charleston Payout Ledger onto Commissioner Rutledge's open bench proving duplicate $410k European reimbursement",
        )
        + "\n\nVERMEER\n"
        "No! De Maas weighs EVERY florin twice, and nobody accuses Bram Vermeer of hiding half a "
        "balance sheet for Willem van Dijk! Look at folio nineteen, Commissioner Rutledge: on "
        "November eighteenth, 1986, Rotterdam's Maas Exchange wired four hundred ten thousand "
        "dollars straight into Maas-Charleston's European reserve settling Policy Eighty-Six-RTM-Fourteen "
        "in full, three days after I stamped Hollis Dockside Brokerage's claim denied!\n\n"
        "HARRIET\n"
        "Four hundred and ten thousand dollars paid straight into your Rotterdam pocket three days "
        "after you starved my daddy out of two wooden lighters?!\n\n"
        "Every trace of composure hardens into winter iron across Willem van Dijk's face. Gliding "
        "two paces forward, he slams Rotterdam's green-waxed 1790 Admiralty Commercial Secrecy Seal "
        "beside an authentic 1986 Charleston arson warrant bearing Katarina's genuine 1986 alias "
        "handwriting directly inside Vermeer's line of sight.\n\n"
        "VAN DIJK\n"
        "Enough colonial parlor tricks, Katarina Petrova! Look down at the oak, Bram: Rotterdam's "
        "1790 Admiralty Commercial Secrecy Seal paired with Charleston's authentic 1986 arson "
        "warrant carrying her own forged alias cursive! Statutory Admiralty secrecy suspends your "
        "disclosure immediately; close that European ledger!\n\n"
        "Vermeer snaps board-stiff, both gloved hands clamping shut over the open folio.\n\n"
        "VERMEER\n"
        "Admiralty Secrecy Seal and 1986 alias warrant verified! I withdraw folio nineteen as "
        "privileged Dutch commercial correspondence!\n\n"
        "Sovereign Eighth Peer Helena and Gabriel step smoothly to the brass rail, setting "
        "Beatrice's Savannah seal straight beside Harriet Hollis's open smoke-stained 1986 Tally "
        "Book in bright window light.\n\n"
        "HELENA\n"
        "King Street Wharf, October 1986, Full Account! Keep your secrecy seal dry, Syndic van "
        "Dijk; Katarina already confessed that 1986 alias ten minutes ago, and South Carolina "
        "just saw folio nineteen with its own eyes! "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s4_vermeer_1986_reinsurance_echo",
            75,
            {
                "activation_status": "active -> expired",
                "intensity_level": "dissolved_cleanly_to_zero_via_exception_2",
            },
            "Helena and Gabriel spoke Exception 2 aloud beside Hollis's 1986 Tally Book and Beatrice's seal, dissolving trg_s4_vermeer_1986_reinsurance_echo cleanly to zero",
            trigger_id="trg_s4_vermeer_1986_reinsurance_echo",
            targets=["npc_bram_vermeer"],
        )
        + "\n\nVermeer blinks twice as mechanical stiffness drains completely out of his posture, "
        "staring in chilled, clear-headed horror at his own impounded book. "
        + sc(
            "M",
            "person_or_agent",
            "npc_bram_vermeer",
            50,
            {
                "location": "charleston_harbor_exchange",
                "emotional": "bristling_mercantile_pride -> chilled_clear_headed_exposure",
                "psychological_defense": "compulsion_dissolved_cleanly_zero_residue_dutch_mind_wholly_free",
            },
            "Bram Vermeer's mind cleared completely as Commissioner Rutledge impounded his duplicate payout ledger",
        )
        + " BANG! Uncompelled Commissioner Eleanor Rutledge brings her brass gavel down hard.\n\n"
        "RUTLEDGE\n"
        "Unilateral coastal sanctions against Savannah DENIED! Folio nineteen stays impounded "
        "under South Carolina marine-fraud audit! As for Charleston's thirty-day reciprocity "
        "petition, it remains open strictly for final civil restitution accounting between Miss "
        "Petrova and Miss Hollis. Adjourned!"
    )

    beat_204 = {
        "turn_metadata": {
            "beat_id": 204,
            "scene_title": "Every Florin Weighed Twice",
            "location_id": "charleston_harbor_exchange",
            "in_world_timestamp": "2027-01-04T14:52:00Z",
            "in_world_day_label": "Monday, Jan 4, 2027 - 9:52 AM EST / 8:52 AM CST / 3:52 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "22 minutes",
            "calendar_check": "Advances monotonically +22m from Beat 203 (2027-01-04T14:30:00Z -> 2027-01-04T14:52:00Z, Mon Jan 4, 2027 9:52 AM EST).",
            "why_cut_here": "Delivers the full surgical conditional-trigger lifecycle (fire -> Exception 1 collision -> clean Exception 2 dissolution to expired) with zero innocent mortals compelled, defeats Rotterdam's Charleston port sanctions, impounds Vermeer's duplicate $410k payout book, and keeps the 30-day Charleston clock realistically open strictly for honest civil restitution with Harriet Hollis.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Helena want Vermeer's duplicate payout exposed and Savannah's docks saved; Van Dijk tries invoking Admiralty secrecy to bury folio nineteen.",
                    "what_if_they_fail": "Vermeer withdraws his ledger before Rutledge reads folio nineteen and Charleston locks Georgia's coastal freight.",
                    "why_now": "Vermeer's trigger fires live on the cross-examination floor while Van Dijk slams down Exception 1 seconds later.",
                },
                "value_charge_flip": "charleston_sanctions: imminent_savannah_freeze -> vermeer_impounded_for_marine_fraud",
                "active_opposition_and_clock": "Charleston 30-day clock stays open solely for final civil accounting with Harriet Hollis; Willem van Dijk humbled in Charleston yet pivoting hard back to Rotterdam's 90-day hammer.",
                "someone_behaves_badly": "Willem van Dijk attempts to silence a public South Carolina marine hearing using an 18th-century Rotterdam Admiralty Secrecy Seal.",
            },
            "core_problem": "IS: Exposing Vermeer's duplicate $410k payout clears Savannah's docks and vindicates Hollis Brokerage, yet Willem van Dijk walks out of Charleston cold and unbroken holding Rotterdam's 1790 De Maas bond; SHOULD: Winning Charleston honestly in daylight now forces Rotterdam to show its real transatlantic teeth.",
            "pressure_and_dilemma": "Even in victory, Charleston's 30-day restitution ledger stays open for honest settlement with Harriet Hollis, and Van Dijk is already retreating toward Savannah and Geneva to hit Celeste's Paris bank.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Van Dijk's Charleston flank collapses cleanly without touching a single mortal, pushing him straight toward his 14-day North Sea General Average counterstrike.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Unilateral Charleston port sanctions denied cleanly under Exception 1; 30-day clock remains active strictly for final civil restitution accounting with uncompelled Harriet Hollis.",
                },
                {
                    "trigger_id": "trg_s4_vermeer_1986_reinsurance_echo",
                    "status": "expired_explicitly",
                    "targets": ["npc_bram_vermeer"],
                    "interaction_or_collision": "Fired live exposing folio nineteen ($410k duplicate 1986 payout), collided with Van Dijk's Exception 1, and dissolved permanently to zero via Helena and Gabriel's Exception 2.",
                },
            ],
            "who_knows_what": {
                "npc_eleanor_rutledge": {
                    "knows": [
                        "Maas-Charleston collected $410,000 in duplicate European fire reimbursement in Nov 1986 three days after denying Hollis Brokerage",
                        "Savannah's coastal reciprocity stands clean while Katarina's $64,000 civil restitution proceeds openly",
                    ],
                    "falsely_believes": ["Vermeer simply cracked under Savannah's sharp cross-examination and Van Dijk's overbearing arrogance"],
                    "hides": ["Fierce satisfaction impounding a fraudulent offshore underwriter's ledger in broad daylight"],
                    "must_not_know": ["That Katarina had ever planted or dissolved a supernatural trigger on Vermeer"],
                },
                "npc_bram_vermeer": {
                    "knows": [
                        "His mind is 100 percent clear and uncompelled again",
                        "South Carolina just impounded his unredacted November 1986 payout ledger for marine-fraud audit",
                    ],
                    "falsely_believes": ["He can still explain himself to Rotterdam's Admiralty Board once Van Dijk cools down"],
                    "hides": ["Cold dread realizing Willem van Dijk will never forgive folio nineteen hitting a public court"],
                    "must_not_know": ["That Van Dijk is already writing him off to sail straight back to Savannah overnight"],
                },
                "npc_willem_van_dijk": {
                    "knows": [
                        "Katarina neutralized his 1986 alias warrant by confessing it voluntarily ten minutes earlier",
                        "Vermeer's Charleston leverage is dead and impounded",
                    ],
                    "falsely_believes": ["Savannah will refuse to split its ranks across the Atlantic once he locks a 14-day North Sea General Average bond onto Celeste's Paris bank tomorrow"],
                    "hides": ["Arctic Dutch fury shifting instantly from Charleston to Savannah's River Street Exchange"],
                    "must_not_know": ["How completely ready Gabriel is to cross the Atlantic alongside Katarina"],
                },
            },
            "cause_and_effect": "Beat 203 put Vermeer on the brass rail claiming an uncompensated $410k loss -> Because Katarina fires Vermeer's double-entry echo, absorbs Van Dijk's Exception 1, and lets Helena and Gabriel dissolve it cleanly via Exception 2 -> Eleanor Rutledge denies port sanctions, impounds Vermeer's fraud ledger, and keeps Charleston open strictly for honest civil restitution while driving Van Dijk straight back to Savannah.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_eleanor_rutledge",
                    "obvious_cliche_reaction": "Dismiss the entire 30-day Charleston petition immediately on the spot.",
                    "original_chosen_reaction": "Deny unilateral coastal sanctions and impound Vermeer's book, yet deliberately keep the 30-day petition open until Harriet Hollis's civil restitution is properly accounted.",
                    "new_light_reframe": "Keeps Charleston's 30-day overarching Season 4 clock grounded and realistic without cheap premature closure.",
                    "voice_fingerprint_check": "Decisive, fair South Carolina maritime judge.",
                },
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Gloatingly taunt Willem van Dijk.",
                    "original_chosen_reaction": "Deliver Exception 2 briskly beside Harriet Hollis's tally book and point out cleanly that Katarina's own honesty already defused Van Dijk's 1986 warrant.",
                    "new_light_reframe": "Highlights thematic payoff: voluntary daylight truth beats old blackmail.",
                    "voice_fingerprint_check": "Sharp, grounded Sovereign Eighth Peer speaking cleanly under pressure.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching her own voluntary daylight confession defuse Van Dijk's 1986 alias warrant proves once and for all that honesty strips enemies of their sharpest clubs.",
                    "whole_life_pressure": "Must settle civil restitution details cleanly with Harriet Hollis this afternoon before driving back to Savannah.",
                    "sensory_perceptions": {
                        "sight": "Eleanor Rutledge's brass gavel resting squarely over Vermeer's impounded leather payout book.",
                        "hearing": "Harriet Hollis's sharp gasp turning into vindicated silence in row one.",
                        "touch_and_kinesthetics": "Gabriel's steady shoulder brushing hers beside the brass rail.",
                        "smell": "Dusty old ledger leather and bright Charleston morning air.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Beat 155 and Beat 171 watching culpable immortals walk out clear-headed while daylight evidence held the field."],
                    "emotions": {
                        "surface_emotion": "composed_vindicated_calm",
                        "hidden_underlying_emotion": "watchful_alertness_tracking_van_dijks_silent_exit",
                    },
                    "needs": ["Finalize honest civil restitution terms with Harriet Hollis", "Share one unguarded Charleston evening with Gabriel before returning to Savannah"],
                    "intentions": "Await player move settling afternoon restitution on King Street Wharf and evening at Charleston Battery Inn.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_willem_van_dijk",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Losing a Lowcountry port maneuver to a Savannah restorer and a five-century ex-fugitive hardens his cold Dutch resolve to shift the board to Europe.",
                    "whole_life_pressure": "His coastal launch waits at Customhouse Pier; he can reach Savannah overnight and lock Geneva's 14-day General Average bond onto Celeste's Paris bank by Tuesday morning.",
                    "sensory_perceptions": {
                        "sight": "Bram Vermeer staring white-faced at his impounded European ledger.",
                        "hearing": "Eleanor Rutledge's brass gavel closing the morning sitting.",
                        "touch_and_kinesthetics": "Cool green Admiralty wax case clicking shut in his gloved hand.",
                        "smell": "Oak benches and salt breeze.",
                        "taste": "Bitter winter air.",
                    },
                    "triggered_memories": ["Hearing Celeste warn Savannah about De Maas's General Average law back in Beat 195."],
                    "emotions": {
                        "surface_emotion": "arctic_unmoved_dutch_poise",
                        "hidden_underlying_emotion": "ruthless_pivot_to_force_savannah_across_the_north_sea",
                    },
                    "needs": ["Board his coastal launch immediately and file Rotterdam's 14-day General Average bond in Savannah tomorrow"],
                    "intentions": "Leave Vermeer behind to face South Carolina's audit and sail south tonight.",
                    "internal_monologue": "Vermeer is finished, and Charleston's port stays open. Splendid. Let us see how well Savannah's little family holds together when I attach Celeste de Montclair's restored Paris bank under a fourteen-day North Sea General Average bond tomorrow morning.",
                },
                {
                    "character_id": "npc_harriet_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Forty years of carrying her father's denied claim finally broke open into sunlight, leaving her stunned and deeply steadied.",
                    "whole_life_pressure": "Will meet Arthur Pendelton's Savannah wire counsel on her wharf this afternoon to inspect the restitution schedule honestly.",
                    "sensory_perceptions": {
                        "sight": "Folio nineteen stamped impounded under Eleanor Rutledge's brass seal.",
                        "hearing": "Vermeer's own voice confessing the $410,000 Rotterdam payout three days after denying her father.",
                        "touch_and_kinesthetics": "Warm leather spine of her father's 1986 Tally Book clutched close against her ribs.",
                        "smell": "Old coal soot and bright floor polish.",
                        "taste": "Dry salt air.",
                    },
                    "triggered_memories": ["Her father staring at Maas-Charleston's purple rejection stamp in November 1986."],
                    "emotions": {
                        "surface_emotion": "fierce_vindicated_relief",
                        "hidden_underlying_emotion": "reluctant_ungrudging_respect_for_how_katarina_kept_her_word",
                    },
                    "needs": ["Walk back to King Street Wharf and settle the honest civil accounting cleanly"],
                    "intentions": "Meet Katarina and Helena briefly outside the hall before returning to her wharf.",
                    "internal_monologue": "Four hundred ten thousand in Rotterdam three days after calling Daddy's claim excluded. She burned the pier in eighty-six, yet she came back under her own name and dragged the real thief into sunlight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Watching the live Charleston feed inside Whitaker Archive beside Margot, Arthur, Owen, Raymond, and Lukas lifts a huge weight off his Bay Street docks.",
                    "whole_life_pressure": "His January 6 antique shipments from Charleston brokers are now completely clear.",
                    "sensory_perceptions": {
                        "sight": "Commissioner Rutledge banging her brass gavel on Whitaker's encrypted monitor.",
                        "hearing": "Arthur Pendelton letting out a low satisfied Georgia whistle beside Lukas Steiner.",
                        "touch_and_kinesthetics": "Warm coffee mug steady in his hand.",
                        "smell": "Cedar drawers and fresh Savannah coffee.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Questioning Katarina straight across this exact cedar table six days ago."],
                    "emotions": {
                        "surface_emotion": "grinning_bay_street_relief",
                        "hidden_underlying_emotion": "solid_pride_that_katarina_kept_every_single_word",
                    },
                    "needs": ["Confirm his January 6 Charleston freight manifests are green-lit"],
                    "intentions": "Walk back down to Bay Street cellar smiling.",
                    "internal_monologue": "Coastal holds denied, Hollis's family paid square, and Rotterdam's man caught red-handed. She really did stop hiding behind curtains.",
                    "offscreen_activity": "At Whitaker Maritime Archive in Savannah, uncompelled Marcel, Margot, Arthur, Owen, Raymond, and Lukas watch Commissioner Rutledge deny Charleston port sanctions live over the encrypted feed.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_204_script},
        "player_handoff": {
            "active_dilemma": "Bram Vermeer's duplicate $410k payout is impounded, trg_s4_vermeer_1986_reinsurance_echo is cleanly dissolved with zero mortals compelled, and Savannah's coastal freight stays open, yet Willem van Dijk just slipped quietly out toward the pier.",
            "prompt": "After settling honest afternoon restitution terms with uncompelled Harriet Hollis on King Street Wharf, how do you spend Monday night in Charleston with Gabriel before waking to Tuesday's Savannah alarm?",
        },
    }

    return [
        (move_201, beat_201),
        (move_202, beat_202),
        (move_203, beat_203),
        (move_204, beat_204),
    ]


def _build_beats_205_to_208() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 205-208: earned Charleston intimacy after settling honest civil accounting
    with Harriet Hollis fading into Beatrice's Tuesday Savannah alarm; Willem van Dijk attaching
    Celeste's restored 1919 Paris Merchant Bank under a 14-day North Sea General Average bond;
    co-entering trg_s4_rotterdam_general_average_escrow_lock as Gabriel lays his vacated Beat 23
    Austrian bar on the rail to cross the Atlantic beside Katarina; and Season 4 Act I's winter
    balcony curtain as Celeste spots Alois Gruber's Vienna courier entering Rotterdam."""

    # =========================================================================
    # BEAT 205: Charleston Battery Inn - After the Burned Pier (Intimacy #2 + Fade)
    # =========================================================================
    move_205 = (
        "Advancing twelve hours and thirty-eight minutes to Monday night at 10:30 PM EST inside our "
        "candlelit Charleston Battery Inn parlor overlooking dark harbor channel lamps after "
        "uncompelled Harriet Hollis signed off cleanly on Arthur Pendelton's daylight restitution "
        "schedule down on King Street Wharf without fake smiles yet with real earned respect, I set "
        "Gabriel's closed Beat 1 silver pocket watch beside the window rail. Stepping straight into "
        "Gabriel's unhurried embrace forty years after Charleston's burned pier tore us apart, I "
        "guide his warm palms beneath my silk collar as slow kisses trace jaw, throat, collarbone, "
        "and parted lips with our Beat 59, Beat 119, and newly healed Bayou St. John scars resting "
        "close in quiet shared breath, before fading cleanly to black into Tuesday morning at "
        "7:15 AM EST as Beatrice Moreau's urgent Savannah line rings beside steaming black coffee."
    )

    beat_205_script = (
        "INT. CHARLESTON BATTERY INN PARLOR - NIGHT (MONDAY, JAN 4, 2027 - 10:30 PM EST)\n\n"
        "Cold harbor channel lights glimmer past white shutters while candlelight warms Gabriel's "
        "closed Beat 1 silver pocket watch. Gabriel eases dark silk softly off Katarina's shoulders, "
        "his thumb tracing the faint pale-pink Bayou St. John scar along her right forearm before "
        "cupping her cheek. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "charleston_battery_inn_parlor",
                "emotional": "composed_vindicated_calm -> deeply_healed_unmasked_parity_after_charleston",
            },
            "Katarina reconciled forty years of Charleston 1986 ghosts in unguarded consenting closeness with Gabriel",
        )
        + "\n\nGABRIEL\n"
        "Forty years ago I stood down on King Street Wharf thinking you died in black smoke, "
        "Katarina. This afternoon I watched Harriet Hollis sign an honest civil ledger beside "
        "your real name without a single velvet trick anywhere in South Carolina.\n"
        "Stop thinking about Dutch syndics for one night, love. Come flush into my hands while "
        "the harbor goes quiet outside. Let my lips linger slow along your jaw and down the warm "
        "line of your throat, kissing across the soft hollow above your collarbone while my palms "
        "glide warm along your waist and back. Feel how steady your breath runs against my parted "
        "lips when every ghost from 1986 is finally laid flat, just warm skin, unhurried touch, "
        "and both of us carrying equal weight until dawn.\n\n"
        "Katarina rests her Beat 59 scarred left palm warm over his permanent silver rib scar as "
        "slow kisses and gentle caresses deepen in amber candlelight.\n\n"
        "GABRIEL\n"
        "No fire escapes left on King Street, Katarina Petrova. Stay warm right here in my arms "
        "until morning breaks over the Battery.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. CHARLESTON BATTERY INN PARLOR - MORNING (TUESDAY, JAN 5, 2027 - 7:15 AM EST / 1:15 PM CET)\n\n"
        "Pale Tuesday sunlight stripes two steaming coffee mugs as Beatrice Moreau's encrypted "
        "Savannah receiver rings sharp beside Helena's knocked-open corridor door. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "charleston_battery_inn_parlor",
                "emotional": "razor_tactical_calm -> deeply_anchored_ready_for_savannah_sprint",
                "knowledge_gained": "van_dijk_sailed_back_to_savannah_overnight_to_attach_celestes_paris_bank",
            },
            "Gabriel woke beside Katarina to Beatrice Moreau's urgent Tuesday Savannah alarm",
        )
        + "\n\nBEATRICE (V.O.)\n"
        "Drop your coffee cups and hit Highway Seventeen south right now, all three of you! "
        "Willem van Dijk did NOT fly home after Charleston; his launch tied off at River Street "
        "before dawn! Twenty minutes ago he lodged an emergency Fourteen-Day North Sea General "
        "Average Provisional Bond on Geneva's wire freezing our Bi-River Endowment's European "
        "conservation transfers AND attaching Celeste's restored 1919 Paris Merchant Bank as surety!\n\n"
        "HELENA\n"
        "Two hours flat back to Savannah, Beatrice! Tell Celeste and Camille to hold Lake Geneva's "
        "line open for eleven-forty sharp, and tell Willem van Dijk not to unpack his green wax "
        "until Clarisse Bouchard's Eighth Chair walks back through your doors!"
    )

    beat_205 = {
        "turn_metadata": {
            "beat_id": 205,
            "scene_title": "After the Burned Pier",
            "location_id": "charleston_battery_inn_parlor",
            "in_world_timestamp": "2027-01-05T12:15:00Z",
            "in_world_day_label": "Tuesday, Jan 5, 2027 - 7:15 AM EST / 1:15 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "21 hours 23 minutes",
            "calendar_check": "Advances monotonically +21h 23m from Beat 204 (2027-01-04T14:52:00Z -> 2027-01-05T12:15:00Z, opening Mon Jan 4 10:30 PM EST and fading cleanly to Tue Jan 5 7:15 AM EST).",
            "why_cut_here": "Delivers Season 4 Act I's second earned 50% soft-erotic / 50% fade-to-black intimacy sequence redeeming Charleston 1986 between Katarina and Gabriel, then snaps straight into Van Dijk's ruthless overnight counterstrike hitting Savannah and Celeste's newly restored Paris bank.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel close forty years of Charleston grief together; Beatrice needs them back in Savannah by 11:40 AM before Van Dijk locks his 14-day North Sea bond.",
                    "what_if_they_fail": "Rotterdam freezes the Bi-River Endowment's European wires and seizes secondary surety over Celeste's restored 1919 Paris Merchant Bank.",
                    "why_now": "Van Dijk sailed straight back to River Street overnight to strike while Savannah was still celebrating Charleston.",
                },
                "value_charge_flip": "charleston_catharsis: deeply_healed -> shattered_by_14_day_rotterdam_bond",
                "active_opposition_and_clock": "Van Dijk back in Savannah filing a 14-day North Sea General Average Provisional Bond targeting Celeste's Paris bank and the Bi-River Endowment.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Winning Charleston cleanly only drove Willem van Dijk to escalate from local port politics to an aggressive 14-day transatlantic bond attaching Celeste's Paris bank; SHOULD: Savannah's circle must sprint back down Highway 17 and turn Van Dijk's own maritime statute into a reciprocal vault key.",
            "pressure_and_dilemma": "Racing back to Savannah leaves zero recovery breath after Charleston, and Celeste will be furious seeing her newly restored Paris bank dragged into Rotterdam's crosshairs.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Van Dijk escalated overnight to a 14-day Provisional General Average Bond hitting the Bi-River Endowment's European conservation wires and Celeste's restored Paris bank.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Harriet Hollis signed off cleanly on Arthur Pendelton's daylight restitution schedule; 30-day docket remains open solely for formal accounting closure.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Harriet Hollis signed Arthur's clean civil restitution schedule yesterday afternoon",
                        "Willem van Dijk sailed overnight back to River Street Exchange to attach Celeste's Paris bank under a 14-day bond",
                    ],
                    "falsely_believes": ["Van Dijk is purely aiming to collect 22% salvage money rather than forcing Savannah into Rotterdam's own chamber"],
                    "hides": ["Quiet fierce readiness knowing he can fly straight across the Atlantic beside Katarina if Rotterdam demands appearance"],
                    "must_not_know": ["That Director Alois Gruber is already dispatching a Vienna courier toward Rotterdam"],
                },
                "npc_helena": {
                    "knows": [
                        "They can make Savannah's River Street Exchange by 11:40 AM sharp",
                        "Celeste's restored 1919 Paris bank is directly under Rotterdam's gun",
                    ],
                    "falsely_believes": ["Celeste will stay coolly cooperative once Savannah backs her on the wire"],
                    "hides": ["Spike of protective alarm over Clarisse's Bi-River Endowment wires freezing right before Ingrid Steiner arrives Jan 10"],
                    "must_not_know": ["How sharply Celeste is about to unload her Parisian fury across Beatrice's speaker at 11:40 AM"],
                },
                "npc_harriet_hollis": {
                    "knows": [
                        "Her father's 1986 Tally Book helped expose Bram Vermeer's $410,000 fraud",
                        "She accepted Arthur Pendelton's unconditional $64,000 daylight restitution schedule under Eleanor Rutledge's open accounting",
                    ],
                    "falsely_believes": ["Savannah's delegation is driving peacefully home now that Charleston is settled"],
                    "hides": ["Quiet, unsentimental peace closing her father's smoke-stained ledger for good"],
                    "must_not_know": ["Anything about Rotterdam's 1790 General Average bond or supernatural politics"],
                },
            },
            "cause_and_effect": "Beat 204 exposed Vermeer and drove Van Dijk quietly back to his launch -> Because Van Dijk sailed overnight to Savannah to file a 14-day North Sea General Average Provisional Bond attaching Celeste's Paris bank -> Katarina, Gabriel, and Helena race straight down Highway 17 for an 11:40 AM confrontation.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Deliver generic romantic fluff detached from Charleston's plot.",
                    "original_chosen_reaction": "Anchor their tender closeness directly in laying forty years of King Street Wharf ash to rest after watching Harriet Hollis sign an honest ledger.",
                    "new_light_reframe": "Turns intimacy into earned thematic closure for Season 4 Act I's Charleston wound.",
                    "voice_fingerprint_check": "Low, grounded, unhurried Southern voice tracking real scars and specific streets.",
                },
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Panic over Van Dijk freezing the endowment wires.",
                    "original_chosen_reaction": "Calculate the two-hour drive immediately and tell Van Dijk not to unpack his green wax before Clarisse's Eighth Chair arrives.",
                    "new_light_reframe": "Shows Helena fully matured into a decisive sovereign peer.",
                    "voice_fingerprint_check": "Brisk, sharp, lowcountry executive clarity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Waking warm beside Gabriel inside Charleston without a trace of 1986 guilt left hiding in the dark gives her clean steel for Van Dijk's strike.",
                    "whole_life_pressure": "Two-hour sprint down Highway 17 back to River Street Exchange to confront Willem van Dijk at 11:40 AM.",
                    "sensory_perceptions": {
                        "sight": "Amber candlelight giving way to crisp Tuesday sun across steaming coffee mugs and Helena's coat.",
                        "hearing": "Beatrice Moreau's urgent voice snapping out of the speaker beside Highway 17 traffic outside.",
                        "touch_and_kinesthetics": "Warm trace of Gabriel's hand along her newly healed right forearm scar.",
                        "smell": "Dark silk, black coffee, and cold harbor salt.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Beat 158's Sunday dawn alarm when Alois Gruber moved against Celeste's Paris bank."],
                    "emotions": {
                        "surface_emotion": "deeply_healed_unmasked_parity_after_charleston",
                        "hidden_underlying_emotion": "cold_focused_eagerness_to_spring_rotterdams_own_vault_open",
                    },
                    "needs": ["Reach Savannah by 11:40 AM", "Keep Celeste aligned and turn Van Dijk's 14-day bond into a reciprocal key to Rotterdam's Admiralty Vault"],
                    "intentions": "Await player move walking straight back into Beatrice Moreau's Savannah chambers at 11:40 AM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Knowing his Beat 23 Austrian customs bar is permanently dust makes Van Dijk's transatlantic gambit feel like an open invitation rather than a trap.",
                    "whole_life_pressure": "Two-hour winter drive back down Highway 17 to Savannah with Helena and Katarina.",
                    "sensory_perceptions": {
                        "sight": "Helena snatching her wool coat and car keys from the hall hook.",
                        "hearing": "Beatrice naming Van Dijk's Fourteen-Day North Sea General Average Provisional Bond.",
                        "touch_and_kinesthetics": "Closed Beat 1 silver pocket watch solid in his palm.",
                        "smell": "Black coffee and damp coastal pine.",
                        "taste": "Bitter coffee.",
                    },
                    "triggered_memories": ["Listening to Henrik Lindholm lift his Austrian customs bar permanently on Dec 26."],
                    "emotions": {
                        "surface_emotion": "deeply_anchored_ready_for_savannah_sprint",
                        "hidden_underlying_emotion": "quiet_gritty_anticipation_of_crossing_the_atlantic_beside_katarina",
                    },
                    "needs": ["Drive them safely back to River Street Exchange before 11:40 AM"],
                    "intentions": "Grab the valises and take the wheel south down Highway 17.",
                    "internal_monologue": "Willem van Dijk thinks Savannah will blink if he pulls this fight across the North Sea. Wait until he sees Henrik Lindholm's vacated stamp hit Beatrice's desk.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Protective fire for both Clarisse's public endowment and Celeste's newly freed Paris bank snaps her straight into command.",
                    "whole_life_pressure": "Must coordinate Savannah, New Orleans, Paris, and Lake Geneva on the exact same call at 11:40 AM.",
                    "sensory_perceptions": {
                        "sight": "Two steaming mugs abandoned as coats swing off the chair.",
                        "hearing": "Beatrice's tense alert over the receiver.",
                        "touch_and_kinesthetics": "Sapphire brooch secure on her wool collar.",
                        "smell": "Coffee and cold morning air.",
                        "taste": "Sharp vervain.",
                    },
                    "triggered_memories": ["Racing back to River Street Exchange ahead of Hofmann's dawn wire in Vienna."],
                    "emotions": {
                        "surface_emotion": "razor_sovereign_urgency",
                        "hidden_underlying_emotion": "unshakeable_refusal_to_let_rotterdam_starve_whitaker_or_tulane",
                    },
                    "needs": ["Reach Beatrice's chambers by 11:40 AM sharp"],
                    "intentions": "Sprint downstairs to the idling car.",
                    "internal_monologue": "Fourteen days and he dares attach Celeste's Paris bank after hiding a 1791 paid receipt in his own vault. We are making Rotterdam open its doors.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Barely ten days after reclaiming her 1919 Paris Merchant Bank cleanly while honoring her Beat 120 censure, seeing Dutch admiralty wax slapped onto her Paris vault sends four centuries of French venom roaring up.",
                    "whole_life_pressure": "Standing live on Lake Geneva's diplomatic wire beside Senior Assessor Henrik Lindholm waiting for Savannah to walk in at 11:40 AM EST.",
                    "sensory_perceptions": {
                        "sight": "Van Dijk's green-waxed Provisional General Average Attachment glowing on her desk screen.",
                        "hearing": "Henrik Lindholm reading Rotterdam's 1790 maritime statute aloud from Bern.",
                        "touch_and_kinesthetics": "Authentic 1791 Paris Wax-Stub #NL-1791-09 gripped tight in her gloved hand.",
                        "smell": "Cold Parisian limestone and espresso.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Defending her Paris bank from Alois Gruber barely thirteen days ago."],
                    "emotions": {
                        "surface_emotion": "icy_blazing_parisian_wrath",
                        "hidden_underlying_emotion": "cold_realization_that_someone_must_physically_enter_rotterdams_vault",
                    },
                    "needs": ["Vent her fury cleanly and lock Savannah into forcing Rotterdam's Admiralty Vault open"],
                    "intentions": "Challenge Willem van Dijk AND Savannah sharply the moment the 11:40 AM wire connects.",
                    "internal_monologue": "Ten whole days of peaceful Paris custody before Willem van Dijk slams 1790 Dutch wax onto my door! Savannah better walk into Beatrice's chambers with a real plan in two hours.",
                    "offscreen_activity": "Inside her 1919 Paris Merchant Bank, censured Celeste holds 1791 Wax-Stub #NL-1791-09 beside Senior Assessor Henrik Lindholm's live Geneva wire, furious at Rotterdam's overnight attachment.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_205_script},
        "player_handoff": {
            "active_dilemma": "Willem van Dijk sailed back to Savannah overnight and lodged a 14-day North Sea General Average Provisional Bond freezing the Bi-River Endowment's European conservation transfers and attaching Celeste's newly restored 1919 Paris Merchant Bank.",
            "prompt": "Walking straight back into Magistrate Beatrice Moreau's sunlit River Street Exchange chambers at 11:40 AM EST facing Van Dijk and a furious Celeste over the three-continent wire, how do you meet Rotterdam's masterstroke?",
        },
    }

    # =========================================================================
    # BEAT 206: River Street Exchange - The Paris Bank on the Block
    # =========================================================================
    move_206 = (
        "Advancing four hours and twenty-five minutes down Highway 17 back into sunlit Savannah at "
        "Tuesday 11:40 AM EST (10:40 AM CST / 5:40 PM CET), I push open the mahogany doors of "
        "Magistrate Beatrice Moreau's River Street Exchange chambers beside Gabriel and Sovereign "
        "Eighth Peer Helena, joining uncompelled Marcel, Margot Beauchamp, Arthur Pendelton, and "
        "Lukas Steiner in the gallery as live screens connect Dr. Camille Bouchard-Dupre in New "
        "Orleans, Senior Assessor Henrik Lindholm in Lake Geneva, and censured Celeste in Paris. "
        "Laying our certified copy of Paris Wax-Stub #NL-1791-09 flat on Beatrice's oak desk "
        "opposite Syndic Willem van Dijk, I ask Senior Assessor Lindholm plainly how Rotterdam "
        "dares attach a private Paris bank over a 1790 salvage bond paid off two centuries ago."
    )

    beat_206_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - DAY (TUESDAY, JAN 5, 2027 - 11:40 AM EST / 10:40 AM CST / 5:40 PM CET)\n\n"
        "River sun cuts across polished oak as Willem van Dijk stands immaculate beside his green "
        "Admiralty wax seal while Celeste's furious Parisian face fills Geneva's glowing monitor "
        "beside Senior Assessor Henrik Lindholm and Camille Bouchard-Dupre. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "river_street_exchange",
                "emotional": "deeply_healed_unmasked_parity_after_charleston -> razor_focused_atlantic_standoff",
            },
            "Katarina returned to Savannah's River Street Exchange to confront Willem van Dijk's 14-day North Sea attachment",
        )
        + "\n\nCELESTE (V.O.)\n"
        "Ten days! Ten whole days I held my 1919 Paris Merchant Bank clean while keeping my Beat "
        "One-Twenty censure nailed to the wall, Katarina Petrova, and now your Savannah-Vienna "
        "dominoes just dropped Dutch admiralty wax straight across my Paris vaults! "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            50,
            {
                "location": "paris_1919_merchant_bank",
                "emotional": "icy_blazing_parisian_wrath -> razor_cornered_defiance",
                "knowledge_gained": "van_dijks_14_day_bond_demands_physical_production_of_nl_1791_09_in_rotterdam",
            },
            "Celeste erupted across the three-continent wire over Willem van Dijk attaching her restored 1919 Paris Merchant Bank",
        )
        + " Stop flashing my 1791 Paris counterfoil stub like a magic wand, Helena! Tell them "
        "what Henrik Lindholm just ruled under 1790 North Sea maritime law!\n\n"
        "LINDHOLM (V.O.)\n"
        "Quiet on the Paris microphone, Madame Celeste. Look closely at the statute, Magistrate "
        "Moreau. Your Paris counterfoil stub NL-1791-09 creates strong probable cause that "
        "Clarisse Bouchard paid De Maas in March 1791. However, under North Sea General Average "
        "Code, a secondary clearing-bank stub cannot extinguish a sovereign port bond by remote "
        "wire. Only physical inspection and certification of the wet-ink original Acquittance "
        "inside Rotterdam's Scheepvaartkwartier Maritime Chamber discharges the lien! "
        + sc(
            "M",
            "person_or_agent",
            "npc_henrik_lindholm",
            25,
            {
                "location": "geneva_high_seat_chamber",
                "emotional": "scrupulous_watchful_impartiality -> stern_statutory_precision",
                "knowledge_gained": "paris_stub_nl_1791_09_requires_physical_rotterdam_vault_inspection_to_extinguish_bond",
            },
            "Henrik Lindholm ruled that Paris Stub #NL-1791-09 proves probable cause yet legally requires physical Rotterdam chamber inspection",
        )
        + "\n\nVAN DIJK\n"
        "Exquisite Bernese rigor, Assessor Lindholm. Therefore Rotterdam files its Fourteen-Day "
        "North Sea General Average Provisional Bond today, expiring Tuesday, January nineteenth, "
        "at noon Central European. Until Savannah either wires twenty-two percent compound "
        "salvage OR appears in person inside Rotterdam's Scheepvaartkwartier Chamber to produce "
        "wet-ink Acquittance NL-1791-09, European conservation transfers from your Bi-River "
        "Endowment freeze and Madame Celeste's Paris Merchant Bank stands attached as clearing "
        "surety! "
        + sc(
            "M",
            "person_or_agent",
            "npc_willem_van_dijk",
            50,
            {
                "location": "river_street_exchange",
                "emotional": "arctic_unmoved_dutch_poise -> icy_calculated_atlantic_masterstroke",
                "knowledge_gained": "henrik_lindholm_upheld_14_day_rotterdam_personal_appearance_requirement",
            },
            "Willem van Dijk formally filed Rotterdam's 14-day North Sea General Average Provisional Bond expiring Jan 19",
        )
        + "\n\nCAMILLE (V.O.)\n"
        "Wait a minute! Freezing European conservation transfers hits Margot's Vienna bookbinder "
        "supplies next week AND our French archival grant in New Orleans! He is daring us to "
        "abandon Charleston's thirty-day accounting and cross an ocean straight into his own "
        "stronghold!\n\n"
        "MARGOT\n"
        "And Frau Ingrid Steiner lands here from Vienna on January tenth! We cannot let Rotterdam "
        "starve Whitaker Archive's European preservation shipments five days before she steps "
        "off the plane!\n\n"
        "BEATRICE\n"
        "Silence at the rail! Syndic van Dijk, if you invoke North Sea reciprocity to force "
        "personal appearance in Rotterdam inside fourteen days, read Geneva's own reciprocal "
        "vault clause before celebrating: Helena and Katarina have the floor for their counter-bond."
    )

    beat_206 = {
        "turn_metadata": {
            "beat_id": 206,
            "scene_title": "The Paris Bank on the Block",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2027-01-05T16:40:00Z",
            "in_world_day_label": "Tuesday, Jan 5, 2027 - 11:40 AM EST / 10:40 AM CST / 5:40 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 25 minutes",
            "calendar_check": "Advances monotonically +4h 25m from Beat 205 (2027-01-05T12:15:00Z -> 2027-01-05T16:40:00Z, Tue Jan 5, 2027 11:40 AM EST). 5 days remain to Ingrid Steiner's Jan 10 arrival; 14 days to Jan 19 Rotterdam deadline.",
            "why_cut_here": "Delivers sharp Parisian friction from Celeste, confirms Henrik Lindholm's scrupulous legal ruling that #NL-1791-09 requires physical Rotterdam vault inspection, and crystallizes Act I's dramatic crucible forcing Savannah across the Atlantic.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Willem van Dijk wants to force Savannah either to pay 22% salvage or walk into Rotterdam's own chamber inside 14 days; Celeste demands Savannah rescue her newly freed Paris bank.",
                    "what_if_they_fail": "Bi-River Endowment European conservation wires freeze right before Ingrid Steiner arrives Jan 10 and Celeste's 1919 Paris bank falls into Dutch surety.",
                    "why_now": "Henrik Lindholm just validated Rotterdam's 14-day personal appearance statute live on Geneva's wire.",
                },
                "value_charge_flip": "atlantic_leverage: sav_post_charleston_win -> pinned_by_14_day_rotterdam_bond",
                "active_opposition_and_clock": "Van Dijk's 14-Day North Sea General Average Provisional Bond (expiring Tue Jan 19) colliding with Charleston's remaining 30-day civil accounting and Ingrid Steiner's Jan 10 arrival.",
                "someone_behaves_badly": "Celeste snaps sharp Parisian venom directly at Katarina and Helena over the live speaker for dragging her restored Paris bank back under fire ten days after Dec 26.",
            },
            "core_problem": "IS: Remote scans cannot legally extinguish Rotterdam's 1790 bond because North Sea statute demands physical appearance in Rotterdam's Scheepvaartkwartier Chamber inside 14 days; SHOULD: Savannah must lock reciprocal vault-inspection rights onto Van Dijk's bond so walking into Rotterdam cracks his vault open rather than walking into an ambush.",
            "pressure_and_dilemma": "Paying 22% bleeds Clarisse's public endowment and legitimizes Dutch fraud; crossing to Rotterdam inside 14 days pulls Katarina straight into Van Dijk's home port while Savannah and Charleston still require holding.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Van Dijk just sharpened his 90-day overarching audit with an immediate 14-day Provisional Bond attaching Celeste's Paris bank and freezing European endowment transfers.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Charleston's remaining 30-day civil restitution accounting still requires clean local oversight in Savannah/Charleston while Europe beckons.",
                },
            ],
            "who_knows_what": {
                "npc_willem_van_dijk": {
                    "knows": [
                        "Henrik Lindholm legally upheld the 14-day Rotterdam personal appearance requirement",
                        "Celeste's restored 1919 Paris bank is now under provisional Dutch clearing surety",
                    ],
                    "falsely_believes": ["Gabriel will either stay grounded or Savannah will fracture rather than sending its strongest players across the North Sea in mid-January"],
                    "hides": ["Quiet expectation that an arriving Vienna contact will soon reinforce Rotterdam's Admiralty Hall"],
                    "must_not_know": ["That Katarina and Helena are about to bind his own Scheepvaartkwartier Admiralty Vault open under Geneva reciprocal inspection"],
                },
                "npc_celeste": {
                    "knows": [
                        "Her Beat 120 two-year censure remains scrupulously intact while her restored 1919 Paris bank sits under Dutch provisional attachment",
                        "Only physical verification of wet-ink #NL-1791-09 in Rotterdam clears her bank",
                    ],
                    "falsely_believes": ["Savannah may hesitate to fly straight to the North Sea right after Christmas and Charleston"],
                    "hides": ["Fierce private determination to meet Katarina and Gabriel in Rotterdam herself once Savannah signs the counter-bond"],
                    "must_not_know": ["That Director Alois Gruber's Vienna courier is already boarding the Rhine express toward Rotterdam"],
                },
                "npc_camille_bouchard": {
                    "knows": [
                        "Freezing European conservation wires hits both Whitaker Archive and Tulane's French grant",
                        "Her 1842 Gulf Sanctuary Annex stays permanently inviolate",
                    ],
                    "falsely_believes": ["Helena will have to cross the Atlantic alone with Katarina again while Gabriel stays behind"],
                    "hides": ["Warm pride preparing to back Savannah from New Orleans with her grandfather's De Maas ironwork provenance"],
                    "must_not_know": ["That Gabriel is about to put Henrik Lindholm's vacated Beat 23 stamp on Beatrice's desk in twenty minutes"],
                },
            },
            "cause_and_effect": "Beat 205 brought Katarina, Gabriel, and Helena sprinting down Highway 17 -> Because Henrik Lindholm confirms Paris Stub #NL-1791-09 legally requires physical Rotterdam inspection inside 14 days -> Beatrice hands Helena and Katarina the floor to bolt reciprocal vault-opening teeth straight onto Van Dijk's bond.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Calmly accept losing her Paris bank again.",
                    "original_chosen_reaction": "Explode with sharp, dry Parisian venom at Katarina and Helena for dragging her restored bank back onto the block ten days after Dec 26.",
                    "new_light_reframe": "Keeps Celeste authentically self-interested, volatile, and human.",
                    "voice_fingerprint_check": "Acidic four-century Parisian banker citing exact days and censure terms.",
                },
                {
                    "character_id": "npc_henrik_lindholm",
                    "obvious_cliche_reaction": "Bend Geneva law to rescue Savannah on the spot.",
                    "original_chosen_reaction": "Rule strictly and impartially that Paris Stub #NL-1791-09 establishes probable cause yet legally requires physical Rotterdam chamber inspection.",
                    "new_light_reframe": "Respects institutional realism and propels Act II across the Atlantic organically.",
                    "voice_fingerprint_check": "Dry, incorruptible Bernese jurist reading maritime code verbatim.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Van Dijk's cold certainty that Rotterdam holds all the home-field cards makes her mind snap instantly onto reciprocal vault inspection.",
                    "whole_life_pressure": "Fourteen days until January 19; five days until Frau Ingrid Steiner arrives in Savannah.",
                    "sensory_perceptions": {
                        "sight": "Green Dutch admiralty wax glowing beside Beatrice's brass gavel and Celeste's incandescent expression on the monitor.",
                        "hearing": "Henrik Lindholm's level Bernese statute reading echoing off mahogany walls.",
                        "touch_and_kinesthetics": "Beat 59 scarred palm cool on the oak rail; Gabriel shifting subtly into stance beside her elbow.",
                        "smell": "River winter chill, polished oak, and faint vervain.",
                        "taste": "Dry highway coffee.",
                    },
                    "triggered_memories": ["Using 1790 Article Twelve in Beat 93 to turn Vienna's summons into reciprocal leverage."],
                    "emotions": {
                        "surface_emotion": "razor_focused_atlantic_standoff",
                        "hidden_underlying_emotion": "quiet_thrill_knowing_gabriel_walks_beside_her_across_the_ocean_this_time",
                    },
                    "needs": ["Lock reciprocal Rotterdam vault-inspection rights onto Van Dijk's 14-day bond", "Let Gabriel deliver his own Beat 23 payoff straight to Van Dijk"],
                    "intentions": "Await player move co-entering trg_s4_rotterdam_general_average_escrow_lock in open record.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_willem_van_dijk",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Henrik Lindholm uphold North Sea statutory procedure restores his calm mercantile superiority completely after Charleston's embarrassment.",
                    "whole_life_pressure": "Needs to seal the 14-day Provisional Bond before flying back to Rotterdam to meet his Vienna visitor.",
                    "sensory_perceptions": {
                        "sight": "Celeste's sharp anger on the Paris monitor and Margot's alarm in the Savannah gallery.",
                        "hearing": "Beatrice Moreau warning him about Geneva's reciprocal vault clause.",
                        "touch_and_kinesthetics": "Heavy silver pen poised cleanly over his green-waxed bond.",
                        "smell": "Dry wool and cool Savannah river air.",
                        "taste": "Crisp winter air.",
                    },
                    "triggered_memories": ["Locking wet-ink Acquittance #NL-1791-09 deep inside Rotterdam's Scheepvaartkwartier Admiralty Vault two centuries ago."],
                    "emotions": {
                        "surface_emotion": "icy_calculated_atlantic_masterstroke",
                        "hidden_underlying_emotion": "quiet_certainty_that_rotterdams_own_chamber_will_break_savannah",
                    },
                    "needs": ["Lock the 14-day Provisional Bond onto Geneva's docket and leave Savannah scrambling"],
                    "intentions": "Listen coolly to Savannah's counter-bond while assuming they cannot split cleanly across two continents.",
                    "internal_monologue": "Let Beatrice read every reciprocal clause she wants. Bringing a Georgia restorer into Rotterdam's Scheepvaartkwartier in dead January will teach Savannah why the North Sea never loses.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Touching Henrik Lindholm's folded Dec 26 customs vacatur inside his coat pocket fills him with quiet, steady heat.",
                    "whole_life_pressure": "Ready to make sure Helena stays safely positioned or supported while he crosses the Atlantic right alongside Katarina.",
                    "sensory_perceptions": {
                        "sight": "Willem van Dijk's composed arrogance across the oak rail.",
                        "hearing": "Camille noting how freezing European wires hits both rivers.",
                        "touch_and_kinesthetics": "Crisp cream vellum of Lindholm's Dec 26 Austrian vacatur order under his fingertips.",
                        "smell": "Oak, river fog, and lemon vervain.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Standing on Savannah's riverfront in Beat 96 forced to stay behind while Vienna's customs bar split him from Katarina."],
                    "emotions": {
                        "surface_emotion": "calm_coiled_readiness",
                        "hidden_underlying_emotion": "fierce_satisfaction_preparing_to_lay_down_his_vacated_customs_decree",
                    },
                    "needs": ["Back Helena and Katarina's reciprocal counter-bond and put Van Dijk on notice"],
                    "intentions": "Step up to Beatrice's rail the moment the 14-day bond locks.",
                    "internal_monologue": "Last time Europe summoned her, a border stamp kept me four thousand miles behind on a Georgia dock. Not this time, Syndic.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Willem van Dijk invoke the 1790 De Maas General Average bond from snowy Palais Bruckner offers Haus Bruckner an irresistible strategic opening.",
                    "whole_life_pressure": "Haus Bruckner's 1790-1919 Atlantic books remain open under Geneva oversight, yet Vienna still knows every secret Rotterdam buried in 1791.",
                    "sensory_perceptions": {
                        "sight": "Snow swirling across Palais Bruckner's dark courtyard as his trusted Vienna courier boards a black sedan for the Westbahnhof Rhine express.",
                        "hearing": "Ticking Vienna mantel clock.",
                        "touch_and_kinesthetics": "Gold Haus Bruckner signet ring cool against his gloved palm.",
                        "smell": "Roast coffee and winter snow.",
                        "taste": "Strong Viennese espresso.",
                    },
                    "triggered_memories": ["Standing six inches outside Camille's iron gate on Christmas night telling Katarina Rotterdam would read 1790 before New Year's."],
                    "emotions": {
                        "surface_emotion": "glacial_strategic_patience",
                        "hidden_underlying_emotion": "calculating_interest_in_shaping_rotterdams_hand_against_savannah",
                    },
                    "needs": ["Dispatch his sealed Vienna diplomatic courier to Rotterdam's Admiralty Hall ahead of Savannah's arrival"],
                    "intentions": "Ensure Van Dijk knows Vienna holds crucial 1791 margin correspondence before January 19.",
                    "internal_monologue": "Charleston failed because Bram Vermeer was greedy. Now Willem drags Savannah straight across the North Sea. Time to send a quiet Viennese reminder down the Rhine.",
                    "offscreen_activity": "From snowy Palais Bruckner in Vienna, Director Alois Gruber dispatches an encrypted senior Haus Bruckner diplomatic courier aboard the Rhine express bound directly for Willem van Dijk's Rotterdam Admiralty Hall.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_206_script},
        "player_handoff": {
            "active_dilemma": "Henrik Lindholm upheld Willem van Dijk's 14-day North Sea General Average Provisional Bond (expiring Jan 19), attaching Celeste's restored 1919 Paris bank and freezing European Bi-River Endowment transfers unless Savannah inspects wet-ink Acquittance #NL-1791-09 in Rotterdam.",
            "prompt": "Taking Beatrice Moreau's open floor twenty-five minutes later beside Sovereign Eighth Peer Helena and Gabriel, how do you co-enter trg_s4_rotterdam_general_average_escrow_lock to force Rotterdam's Admiralty Vault open and let Gabriel drop his Beat 23 payoff on Van Dijk?",
        },
    }

    # =========================================================================
    # BEAT 207: River Street Exchange - The Fourteen-Day Crossing
    # =========================================================================
    move_207 = (
        "Holding the open floor twenty-five minutes later at Tuesday 12:05 PM EST (6:05 PM CET) "
        "inside Magistrate Beatrice Moreau's sunlit River Street Exchange chambers before Lake "
        "Geneva, Paris, and New Orleans, I step squarely beside Sovereign Eighth Peer Helena under "
        "my true legal name, Katarina Petrova. Co-entering trg_s4_rotterdam_general_average_escrow_lock "
        "(14 days / 336 hours, expiring Tuesday Jan 19) under Beatrice Moreau's and Senior Assessor "
        "Henrik Lindholm's dual seal, we accept Rotterdam's personal inspection venue strictly on "
        "binding reciprocal terms: Willem van Dijk must unbolt Rotterdam's Scheepvaartkwartier "
        "Admiralty Vault to live Geneva-witnessed inspection for Acquittance #NL-1791-09 upon our "
        "arrival, Exception One permanently forfeits Rotterdam's entire 1790 claim if Rotterdam "
        "breaches Bull Street, Camille's 1842 studio, or compels any mortal, and Exception Two "
        "binds Savannah to zero innocent mortal compulsion while guaranteeing transatlantic "
        "safe-conduct for BOTH Katarina Petrova and Gabriel under his permanently vacated Austrian "
        "bar."
    )

    beat_207_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - MIDDAY (TUESDAY, JAN 5, 2027 - 12:05 PM EST / 11:05 AM CST / 6:05 PM CET)\n\n"
        "Midday river bells toll twelve as Sovereign Eighth Peer Helena and Katarina co-sign the "
        "reciprocal Fourteen-Day North Sea General Average Escrow Compact under Beatrice Moreau's "
        "and Henrik Lindholm's twin seals. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s4_rotterdam_general_average_escrow_lock",
            75,
            {
                "name": "Rotterdam 14-Day North Sea General Average Escrow & Reciprocal Vault Lock",
                "condition": "Fourteen-day (336h) provisional North Sea General Average bond expiring Tuesday Jan 19, 2027 at 12:00 PM CET: European conservation wires of the Bi-River Endowment pause and Celeste's restored 1919 Paris Merchant Bank stands under provisional surety until Savannah's sworn representatives appear in Rotterdam's Scheepvaartkwartier Maritime Chamber to inspect Rotterdam's Admiralty Vault for wet-ink 1791 Delfshaven Acquittance #NL-1791-09 under live Geneva witness.",
                "exceptions": [
                    "Exception 1: Any breach of Helena's 1790 Bull Street Patent, Camille's 1842 Gulf Sanctuary Annex, or compulsion of any mortal official by Rotterdam forfeits the entire 1790 De Maas salvage claim permanently.",
                    "Exception 2: Zero innocent mortals may be compelled by Savannah across Georgia, Louisiana, South Carolina, or Europe; conversely, full transatlantic safe-conduct protects Katarina Petrova and Gabriel jointly under Henrik Lindholm's Dec 26 vacatur.",
                ],
                "hard_invariants": [
                    "Zero innocent mortals may be compelled",
                    "Bull Street 1790 Patent and Camille's 1842 Gulf Sanctuary Annex remain permanently inviolate",
                    "Celeste's Beat 120 Two-Year Geneva Enforcement Censure remains intact while her 1919 Paris bank stands protected by reciprocal inspection",
                ],
                "intensity_driver": "14_day_rotterdam_vault_inspection_clock_expiring_jan_19",
                "cooldown_or_timer_hours": 336.0,
                "activation_status": "active",
            },
            "Helena, Katarina, Beatrice Moreau, and Henrik Lindholm co-entered the 14-day Rotterdam General Average Escrow & Reciprocal Vault Lock forcing Van Dijk's Admiralty Vault open upon arrival",
            trigger_id="trg_s4_rotterdam_general_average_escrow_lock",
            targets=["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
        )
        + "\n\nHELENA\n"
        "You demanded personal appearance in Rotterdam inside fourteen days, Syndic van Dijk; "
        "now sign the other half of your own North Sea statute! The day our sworn Advocate steps "
        "into Scheepvaartkwartier Maritime Chamber under live Geneva camera, you unbolt your own "
        "Admiralty Vault and lay every 1791 Delfshaven drawer under Henrik Lindholm's loupe!\n"
        "Meanwhile I remain right here on Savannah brick welcoming Frau Ingrid Steiner on January "
        "tenth, closing Charleston's civil restitution docket cleanly with Harriet Hollis, and "
        "guarding Bull Street and Camille's Gulf Annex beside Beatrice!\n\n"
        "LINDHOLM (V.O.)\n"
        "Reciprocal vault inspection ratified under Geneva seal at six-oh-seven Central European! "
        "Exception One binds Rotterdam strictly off Bull Street, Camille's 1842 studio, and every "
        "mortal mind; Exception Two binds Savannah to zero mortal compulsion while guaranteeing "
        "full transatlantic safe-conduct! Sign the counter-bond, Syndic van Dijk, or withdraw "
        "your provisional Paris attachment on the spot!\n\n"
        "CAMILLE (V.O.)\n"
        "And put this straight onto Geneva's minutes too, Assessor Lindholm: tonight I am "
        "express-couriering certified charcoal rubbings of my grandfather's 'De Maas - Delfshaven "
        "1791' ballast iron foundry stamps straight into Savannah's flight satchel! Rotterdam "
        "can check real Louisiana iron against its own vault floor!\n\n"
        "Willem van Dijk presses his green Admiralty signet cleanly into warm wax with glacial "
        "Dutch poise, lifting cool eyes straight onto Katarina.\n\n"
        "VAN DIJK\n"
        "Signed with pleasure, Assessor Lindholm. Only observe the geography you just accepted, "
        "Katarina Petrova: Sovereign Eighth Peer Bouchard stays in Georgia, Doctor Bouchard-Dupre "
        "stays in Louisiana, and you cross the North Sea alone into Rotterdam's winter chamber!\n\n"
        "Gabriel steps one quiet pace forward beside Katarina's shoulder, laying Senior Assessor "
        "Henrik Lindholm's crimson-stamped Dec 26 Austrian customs vacatur flat across Beatrice "
        "Moreau's oak desk straight under Willem van Dijk's gaze. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "location": "river_street_exchange",
                "emotional": "calm_coiled_readiness -> fierce_unburdened_atlantic_parity",
                "knowledge_gained": "formally_registered_joint_transatlantic_safe_conduct_to_rotterdam_beside_katarina",
            },
            "Gabriel laid Henrik Lindholm's vacated Beat 23 Austrian customs decree onto Beatrice's desk claiming his full right to cross to Rotterdam beside Katarina",
        )
        + "\n\nGABRIEL\n"
        "Check your European border index again, Syndic van Dijk. Season One's Austrian customs "
        "bar was permanently vacated on December twenty-sixth. Katarina Petrova is NOT crossing "
        "the Atlantic alone this winter; I am walking straight through Rotterdam's front doors "
        "beside her under my own name!\n\n"
        "CELESTE (V.O.)\n"
        "And I will be waiting on the Rotterdam train platform with my 1791 Paris wax-stub in "
        "my glove, Willem! Fourteen days, my dear Dutchman; polish your vault keys!"
    )

    beat_207 = {
        "turn_metadata": {
            "beat_id": 207,
            "scene_title": "The Fourteen-Day Crossing",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2027-01-05T17:05:00Z",
            "in_world_day_label": "Tuesday, Jan 5, 2027 - 12:05 PM EST / 11:05 AM CST / 6:05 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "25 minutes",
            "calendar_check": "Advances monotonically +25m from Beat 206 (2027-01-05T16:40:00Z -> 2027-01-05T17:05:00Z, Tue Jan 5, 2027 12:05 PM EST). Exactly 14 days (336h) locked on trg_s4_rotterdam_general_average_escrow_lock.",
            "why_cut_here": "Plants Act I's second major Season 4 trigger (trg_s4_rotterdam_general_average_escrow_lock), resolves Savannah's division of labor cleanly (Helena holds Savannah/Charleston/Ingrid Steiner's Jan 10 arrival while Katarina, Gabriel, and Celeste converge on Rotterdam), and delivers the electric Season 4 payoff of Gabriel's permanently vacated Beat 23 Austrian customs bar.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah forces Willem van Dijk to open Rotterdam's own Admiralty Vault under reciprocal inspection while Gabriel asserts his restored European freedom.",
                    "what_if_they_fail": "Rotterdam keeps #NL-1791-09 sealed indefinitely and drains Clarisse's public endowment and Celeste's Paris bank.",
                    "why_now": "Henrik Lindholm is live on the wire holding Van Dijk to reciprocal Geneva symmetry before the bond closes.",
                },
                "value_charge_flip": "transatlantic_isolation: katarina_crossing_alone -> katarina_gabriel_and_celeste_converging_on_rotterdam",
                "active_opposition_and_clock": "Three Season 4 clocks now active: 14-day Rotterdam Vault Lock (336h), 30-day Charleston civil accounting, and 90-day overarching Rotterdam audit.",
                "someone_behaves_badly": "Van Dijk smugly highlights Katarina crossing the North Sea alone before Gabriel cuts his legs out with Lindholm's Dec 26 decree.",
            },
            "core_problem": "IS: Rotterdam forced a 14-day transatlantic deadline hoping to isolate Katarina far from Savannah; SHOULD: Unmasked partnership with zero European border bars turns Van Dijk's venue demand into the exact key that unlocks Rotterdam's vault.",
            "pressure_and_dilemma": "Splitting teams leaves Helena, Beatrice, Marcel, Margot, Arthur, Raymond, and Lukas holding Savannah, Charleston's restitution close, and Ingrid Steiner's Jan 10 arrival while Katarina and Gabriel fly east into Van Dijk's home territory.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Overarching 90-day North Sea audit now anchored directly to the 14-day physical vault-inspection clock.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Helena and Arthur remain in Georgia to finalize Harriet Hollis's civil accounting cleanly under Eleanor Rutledge.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Newly co-entered 14-day (336h) reciprocal compact binding Rotterdam's Scheepvaartkwartier Admiralty Vault open upon arrival while guaranteeing zero innocent mortals touched.",
                },
            ],
            "who_knows_what": {
                "npc_willem_van_dijk": {
                    "knows": [
                        "He is legally bound to open Rotterdam's Scheepvaartkwartier Admiralty Vault to live Geneva inspection upon Savannah's arrival",
                        "Gabriel's Austrian customs bar is permanently gone so Katarina, Gabriel, and Celeste converge together in Rotterdam",
                    ],
                    "falsely_believes": ["His own Rotterdam Admiralty Board and incoming Vienna intelligence will still outmatch Savannah's three visitors"],
                    "hides": ["Brief cold flash of annoyance realizing Katarina is not crossing the Atlantic isolated"],
                    "must_not_know": ["What exact private ironwork proof Camille is sending along with Katarina and Gabriel"],
                },
                "npc_gabriel": {
                    "knows": [
                        "He and Katarina are legally cleared under full Geneva safe-conduct to cross into Rotterdam together",
                        "Helena, Beatrice, and Savannah's uncompelled circle will hold Georgia and welcome Frau Ingrid Steiner on Jan 10",
                    ],
                    "falsely_believes": ["Rotterdam's fight is strictly against Willem van Dijk and the North Sea Directorate alone"],
                    "hides": ["Deep, fierce joy finally crossing the Atlantic beside Katarina instead of watching her plane from a Georgia dock"],
                    "must_not_know": ["That Director Alois Gruber's Vienna courier is already arriving in Rotterdam"],
                },
                "npc_celeste": {
                    "knows": [
                        "Savannah just forced Van Dijk's own Admiralty Vault open on live Geneva record",
                        "She will meet Katarina and Gabriel directly on Rotterdam's station platform carrying 1791 Paris Stub #NL-1791-09",
                    ],
                    "falsely_believes": ["Only Dutch admiralty peers wait in Rotterdam"],
                    "hides": ["Genuine, unsentimental admiration for how effortlessly Helena and Katarina turned Van Dijk's snare around"],
                    "must_not_know": ["Until tonight's Paris rail alert that Alois Gruber's Vienna courier just boarded the Rhine express to Rotterdam"],
                },
            },
            "cause_and_effect": "Beat 206 saw Van Dijk lock his 14-day Rotterdam personal appearance demand -> Because Helena, Katarina, and Beatrice bolt reciprocal vault-inspection rights onto trg_s4_rotterdam_general_average_escrow_lock while Gabriel lays down his vacated Beat 23 customs decree -> Van Dijk is trapped into opening Rotterdam's Admiralty Vault before Katarina, Gabriel, and Celeste.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Shout defiantly across the bench at Van Dijk.",
                    "original_chosen_reaction": "Step calmly beside Katarina and lay Henrik Lindholm's crimson-stamped Dec 26 vacatur flat on Beatrice's oak desk with bone-dry quiet force.",
                    "new_light_reframe": "Pays off three seasons of Beat 23 border separation in one unforgettable, understated HBO gesture.",
                    "voice_fingerprint_check": "Economical, lethal-calm, grounded in specific legal ink.",
                },
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Apologize for snapping in the previous beat.",
                    "original_chosen_reaction": "Pivot instantly from Parisian fury into razor-sharp battle alignment, announcing she will meet them on Rotterdam's platform with her stub in her glove.",
                    "new_light_reframe": "Shows Celeste's unsentimental professionalism without mushy apologies.",
                    "voice_fingerprint_check": "Crisp French aristocrat ready for a European floor fight.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Gabriel drop his vacated Austrian bar onto Beatrice's oak rail beside her shoulder makes crossing back into Europe feel nothing like flight for the first time in five centuries.",
                    "whole_life_pressure": "Fourteen days on Rotterdam's vault clock; packing tonight for tomorrow's Atlantic crossing.",
                    "sensory_perceptions": {
                        "sight": "Henrik Lindholm's crimson Dec 26 vacatur lying cleanly beside Van Dijk's green Admiralty wax.",
                        "hearing": "Celeste's crisp Parisian laugh echoing over Geneva's speaker.",
                        "touch_and_kinesthetics": "Gabriel's steady warmth inches beside her healed right forearm.",
                        "smell": "Warm sealing wax and bright winter river breeze.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing on River Street quay in Beat 96 leaving Gabriel behind under Vienna's customs bar."],
                    "emotions": {
                        "surface_emotion": "unbowed_sovereign_anticipation",
                        "hidden_underlying_emotion": "radiant_quiet_strength_crossing_the_atlantic_together",
                    },
                    "needs": ["Book two open legal transatlantic passes under their real names", "Toast Savannah's circle on Forsyth balcony before departing for Rotterdam"],
                    "intentions": "Await player move closing Season 4 Act I on Forsyth Square's candlelit winter balcony.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Redeeming Beat 96's painful separation by laying his vacated decree straight in front of a five-century Dutch syndic settles something deep in his spine.",
                    "whole_life_pressure": "Needs to finalize travel arrangements and make sure Forsyth Square stays well-watched by Helena, Marcel, and Raymond while they fly east.",
                    "sensory_perceptions": {
                        "sight": "Van Dijk's faint, unmistakable flicker of surprise above the green wax.",
                        "hearing": "Helena laying out Savannah's home-front defense cleanly.",
                        "touch_and_kinesthetics": "Heavy vellum of his vacated decree cool beneath his palm.",
                        "smell": "Oak, sealing wax, and winter sunlight.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Swearing in Beat 95 that four thousand miles would not turn home back into 1919."],
                    "emotions": {
                        "surface_emotion": "fierce_unburdened_atlantic_parity",
                        "hidden_underlying_emotion": "quiet_joy_facing_europe_shoulder_to_shoulder_with_katarina",
                    },
                    "needs": ["Book their Rotterdam flights under their real legal names", "Share one winter twilight toast on Forsyth balcony before takeoff"],
                    "intentions": "Walk back up to Forsyth Square with Katarina and Helena.",
                    "internal_monologue": "Five weeks ago I had to watch her launch pull into river fog alone. Tomorrow we board the same plane under our own names, and Willem van Dijk gets both of us.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Stepping confidently into sole Savannah home-front governance while sending her sworn Advocate and Gabriel east marks her complete maturity as Eighth Peer.",
                    "whole_life_pressure": "Welcoming Frau Ingrid Steiner on Jan 10, closing Harriet Hollis's civil docket with Eleanor Rutledge, and guarding both sanctuaries.",
                    "sensory_perceptions": {
                        "sight": "Freshly signed twin seals of Beatrice Moreau and Willem van Dijk drying on vellum.",
                        "hearing": "Gabriel's quiet baritone dismantling Van Dijk's isolation ploy.",
                        "touch_and_kinesthetics": "Sapphire brooch resting firm against her collarbone.",
                        "smell": "Wax smoke and river breeze.",
                        "taste": "Lemon vervain.",
                    },
                    "triggered_memories": ["Standing on Vienna's marble floor a month ago claiming Clarisse Bouchard's Eighth Chair."],
                    "emotions": {
                        "surface_emotion": "steady_sovereign_command",
                        "hidden_underlying_emotion": "warm_proud_trust_in_katarina_and_gabriel",
                    },
                    "needs": ["Keep Savannah and Charleston rock-solid while Katarina and Gabriel crack Rotterdam's vault"],
                    "intentions": "Host one crisp evening strategy toast on Forsyth balcony before their departure.",
                    "internal_monologue": "Bull Street is bolted, Camille guards New Orleans, Ingrid Steiner lands in five days, and Katarina is not crossing the ocean alone anymore. Go bring back 1791.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_camille_bouchard",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Gabriel slap his vacated Austrian decree onto Beatrice's desk from New Orleans makes her grin wide despite Rotterdam's wire freeze.",
                    "whole_life_pressure": "Packaging certified rubbings of her grandfather's 1842 'De Maas - Delfshaven 1791' hull ballast iron stamps for Katarina's flight satchel.",
                    "sensory_perceptions": {
                        "sight": "Crisp charcoal rubbing of the 1791 Delfshaven iron foundry stamp drying under her drafting lamp.",
                        "hearing": "Tulane streetcar bells ringing down St. Charles Avenue.",
                        "touch_and_kinesthetics": "Cool forged iron tongs beside her grandfather's 1842 ledger.",
                        "smell": "Linseed oil, iron dust, and warm vervain.",
                        "taste": "Chicory coffee.",
                    },
                    "triggered_memories": ["Forcing open the 1842 Bayou St. John east sluice with steady craft instead of brute force."],
                    "emotions": {
                        "surface_emotion": "fierce_creole_solidarity",
                        "hidden_underlying_emotion": "quiet_delight_sending_real_louisiana_iron_proof_into_rotterdam",
                    },
                    "needs": ["Express-courier her certified De Maas 1791 ironwork rubbings straight to Forsyth Square tonight"],
                    "intentions": "Seal the waterproof express tube and wire Helena confirmation.",
                    "internal_monologue": "Van Dijk called my grandfather's notes ironmongery. Wait until Katarina Petrova lays a certified 1791 Delfshaven foundry rubbing straight across his Dutch Admiralty table.",
                    "offscreen_activity": "At New Orleans's Gulf Sanctuary Annex, uncompelled Camille seals certified charcoal rubbings of her grandfather's 'De Maas - Delfshaven 1791' hull ballast ironwork into an overnight diplomatic courier tube for Katarina and Gabriel's Rotterdam flight.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_207_script},
        "player_handoff": {
            "active_dilemma": "trg_s4_rotterdam_general_average_escrow_lock is sealed for 14 days forcing Van Dijk to unbolt Rotterdam's Scheepvaartkwartier Admiralty Vault on arrival, and Gabriel just claimed full European safe-conduct beside you under his vacated Austrian bar.",
            "prompt": "Returning at twilight to Forsyth Square's candlelit winter balcony beside Gabriel, Helena, and Savannah's uncompelled circle with two open Rotterdam boarding passes on the rail, how do you close Season 4 Act I as Celeste's urgent evening rail alert arrives from Europe?",
        },
    }

    # =========================================================================
    # BEAT 208: Forsyth Square Balcony - Two Rivers and the North Sea Wind (Act I Curtain)
    # =========================================================================
    move_208 = (
        "Advancing five hours and forty minutes to Tuesday winter twilight at 5:45 PM EST on "
        "Forsyth Square's candlelit iron balcony above wet Savannah brick as Bill Evans plays warm "
        "inside where uncompelled Marcel, Margot Beauchamp, Arthur Pendelton, Owen Gallagher, "
        "Raymond Cleary, and Lukas Steiner spread 1791 Delfshaven harbor charts beside Camille's "
        "forged iron magnolia token and Beat 64's bolted brass sill, I set two printed transatlantic "
        "boarding passes for Rotterdam cleanly on the damp iron rail beside Gabriel's closed Beat 1 "
        "silver pocket watch, both bearing our sole true legal names with zero aliases and zero "
        "border bars. Raising my glass beside Gabriel and Sovereign Eighth Peer Helena wearing "
        "her own sapphire brooch, I listen sharp as Helena's encrypted Paris receiver chimes with "
        "Celeste's sudden evening rail warning across the Atlantic."
    )

    beat_208_script = (
        "EXT. FORSYTH SQUARE TOWNHOUSE BALCONY - WINTER TWILIGHT (TUESDAY, JAN 5, 2027 - 5:45 PM EST / 11:45 PM CET)\n\n"
        "Lantern amber pools across wet brick while Bill Evans floats through open French doors "
        "where Savannah's uncompelled circle examines 1791 Delfshaven maps beside Camille's iron "
        "magnolia token and Beat 64's bolted brass sill. On the iron rail beside Gabriel's closed "
        "Beat 1 silver watch sit two transatlantic boarding passes printed cleanly in Katarina "
        "Petrova's and Gabriel's real names. "
        + sc(
            "W",
            "object",
            "obj_transatlantic_rotterdam_passes",
            50,
            {
                "spatial_location": "forsyth_balcony_iron_rail",
                "physical_condition": "two_open_legal_transatlantic_boarding_passes_to_rotterdam_zero_aliases_zero_border_bars",
                "ownership_possession": "held_jointly_by_katarina_petrova_and_gabriel",
            },
            "Katarina and Gabriel laid two legal transatlantic boarding passes to Rotterdam beside Gabriel's Beat 1 silver pocket watch",
        )
        + sc(
            "W",
            "location",
            "forsyth_balcony",
            25,
            {
                "atmosphere": "candlelit_january_twilight_poised_for_rotterdam_crossing_season_4_act_1_curtain",
            },
            "Forsyth Square's balcony framed Season 4 Act I's twilight launch toward Rotterdam",
        )
        + "\n\nHELENA\n"
        "Five days until Frau Ingrid Steiner lands from Vienna to bind Whitaker's 1790 shelves, "
        "Marcel's Charleston crates clear free tomorrow morning, Harriet Hollis's civil ledger "
        "stands honest on East Bay Street, and Camille's certified 1791 Delfshaven ironwork "
        "rubbings hit your courier bag before takeoff! Look at those two boarding passes sitting "
        "beside that silver pocket watch, Katarina: zero forged passports, zero compelled minds, "
        "and zero oceans splitting you and Gabriel apart this time.\n\n"
        "Helena's encrypted European handset chimes sharply against the iron rail. She flips the "
        "speaker live as Celeste's low, razor-sharp Parisian voice cuts clean through midnight "
        "continental static.\n\n"
        "CELESTE (V.O.)\n"
        "Do not board that plane thinking Willem van Dijk sits alone inside Rotterdam's "
        "Scheepvaartkwartier, Katarina! Ten minutes ago my Rotterdam railway clerk photographed "
        "Director Alois Gruber's senior Vienna diplomatic courier stepping straight off the "
        "Rhine express into Willem van Dijk's Admiralty Hall carrying a black-waxed Haus "
        "Bruckner pouch! "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            25,
            {
                "location": "forsyth_balcony",
                "emotional": "steady_sovereign_command -> braced_atlantic_vigilance",
                "knowledge_gained": "alois_grubers_vienna_courier_just_entered_willem_van_dijks_rotterdam_admiralty_hall",
            },
            "Celeste warned Savannah that Alois Gruber's Vienna courier just entered Willem van Dijk's Rotterdam Admiralty Hall",
        )
        + " Vienna and Rotterdam are comparing 1791 ink before your wheels even leave Georgia! "
        "Bring warm wool, both of you; I will meet your train on Rotterdam's platform with my "
        "1791 Paris stub dry in my glove!\n\n"
        "The line clicks silent as Savannah's church bells begin striking six across Forsyth "
        "Park. Gabriel lifts two neat glasses of rye, touching crystal softly against Katarina's "
        "glass while lantern gold catches her Beat 59 silver palm and newly healed right forearm. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "forsyth_balcony",
                "emotional": "unbowed_sovereign_anticipation -> unmasked_atlantic_resolve_season_4_act_1_complete",
            },
            "Katarina Petrova closed Season 4 Act I unmasked beside Gabriel and Helena ready to cross the Atlantic to Rotterdam",
        )
        + "\n\nGABRIEL\n"
        "Charleston faced in broad daylight, Alois Gruber sliding notes down the Rhine, and "
        "fourteen days to crack Rotterdam's vault open beside Celeste. Only notice what sits "
        "right here on this rail beside my silver watch, Katarina Petrova: two tickets, real "
        "names, and home staying bolted warm behind us. Let the North Sea wind blow; tomorrow "
        "morning we cross together.\n\n"
        "FADE OUT."
    )

    beat_208 = {
        "turn_metadata": {
            "beat_id": 208,
            "scene_title": "Two Rivers and the North Sea Wind",
            "location_id": "forsyth_balcony",
            "in_world_timestamp": "2027-01-05T22:45:00Z",
            "in_world_day_label": "Tuesday, Jan 5, 2027 - 5:45 PM EST / 11:45 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 40 minutes",
            "calendar_check": "Advances monotonically +5h 40m from Beat 207 (2027-01-05T17:05:00Z -> 2027-01-05T22:45:00Z, Tue Jan 5, 2027 5:45 PM EST). Season 4 Act I complete at Beat 208; 5 days to Ingrid Steiner's Jan 10 arrival; 13.75 days left on Rotterdam's 14-day vault lock.",
            "why_cut_here": "Delivers a crisp HBO Season 4 Act I curtain on Forsyth Square's iconic balcony echoing Beats 1, 64, 128, and 192 while escalating straight into Act II with Celeste's cliffhanger that Alois Gruber's Vienna courier just stepped off the Rhine express into Willem van Dijk's Rotterdam Admiralty Hall.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel prepare to cross to Rotterdam openly together while Vienna and Rotterdam quietly join forces across the Rhine.",
                    "what_if_they_fail": "Van Dijk and Gruber align 1791 ink inside Rotterdam's Admiralty Hall before Katarina, Gabriel, and Celeste can force #NL-1791-09 onto open Geneva record.",
                    "why_now": "Gruber's courier just entered Van Dijk's hall ten minutes ago, hours before Katarina and Gabriel lift off for Europe.",
                },
                "value_charge_flip": "atlantic_readiness: confident_two_person_crossing -> threatened_by_vienna_rotterdam_axis",
                "active_opposition_and_clock": "Three active Season 4 clocks: trg_s4_rotterdam_general_average_escrow_lock (14-day vault clock), trg_s4_charleston_1986_harbor_reckoning (30-day civil restitution close), and trg_s4_rotterdam_antwerp_1790_syndicate_audit (90-day overarching audit), now sharpened by Gruber's Rhine courier.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Winning Charleston and unlocking Rotterdam's vault brought Director Alois Gruber quietly back onto the European board beside Willem van Dijk; SHOULD: Crossing the Atlantic openly together under real names with Savannah, New Orleans, and Paris united behind them gives Katarina and Gabriel genuine strength no old-world alliance has ever faced.",
            "pressure_and_dilemma": "Katarina and Gabriel fly into a Rotterdam chamber where Dutch admiralty steel may now hold Viennese ink, while Helena holds Savannah through Ingrid Steiner's Jan 10 arrival and Charleston's final accounting.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "90-day overarching North Sea salvage audit deepens sharply as Gruber's Vienna courier enters Van Dijk's Rotterdam hall.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "30-day Charleston clock continues peacefully toward clean civil accounting closure under Helena, Arthur, Eleanor Rutledge, and Harriet Hollis.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "14-day (336h) Rotterdam Admiralty Vault inspection clock ticks live toward Jan 19 as Katarina and Gabriel prepare to depart tomorrow morning.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Two legal boarding passes to Rotterdam sit beside his closed silver pocket watch",
                        "Alois Gruber's Vienna courier just walked into Willem van Dijk's Rotterdam Admiralty Hall",
                    ],
                    "falsely_believes": ["Gruber is simply passing Van Dijk leftover Haus Bruckner margin copies rather than bargaining for a new seat"],
                    "hides": ["Quiet, unshakeable exhilaration finally crossing the Atlantic shoulder to shoulder with Katarina"],
                    "must_not_know": ["Exactly what sealed black-waxed document Gruber's courier handed Van Dijk"],
                },
                "npc_helena": {
                    "knows": [
                        "Savannah's coastal freight clears free tomorrow morning and Harriet Hollis's civil accounting is clean",
                        "Frau Ingrid Steiner lands Jan 10 while Katarina, Gabriel, and Celeste confront Rotterdam and Vienna's shadow",
                    ],
                    "falsely_believes": ["Savannah's home front will remain quiet while the battle shifts to the North Sea"],
                    "hides": ["Fierce quiet pride watching Katarina and Gabriel raise their glasses as complete equals"],
                    "must_not_know": ["What fresh pressure Rotterdam's allies may test against Savannah once Ingrid Steiner arrives"],
                },
                "npc_celeste": {
                    "knows": [
                        "Gruber's Vienna courier entered Van Dijk's Rotterdam Admiralty Hall carrying a black-waxed Haus Bruckner pouch",
                        "Her Beat 120 censure stays intact while her 1919 Paris bank rides on unlocking #NL-1791-09 before Jan 19",
                    ],
                    "falsely_believes": ["She and Katarina know every trick Alois Gruber can possibly carry in a black-waxed pouch"],
                    "hides": ["Sharp electric focus ready to meet Katarina and Gabriel on Rotterdam's winter rail platform"],
                    "must_not_know": ["What 1791 Dutch-Viennese side-codicil sits inside Gruber's pouch"],
                },
            },
            "cause_and_effect": "Beat 207 locked Rotterdam's 14-day reciprocal vault bond and secured Gabriel's European crossing beside Katarina -> Because Celeste spots Alois Gruber's Vienna courier stepping off the Rhine express into Van Dijk's Admiralty Hall -> Season 4 Act I closes on Forsyth balcony launching Katarina and Gabriel across the Atlantic into Act II.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Wish them a safe flight warmly.",
                    "original_chosen_reaction": "Drop an urgent midnight intelligence bombshell about Gruber's Rhine courier and tell them to bring warm wool because she is waiting on Rotterdam's platform.",
                    "new_light_reframe": "Turns an act curtain into an irresistible Season 4 Act II hook.",
                    "voice_fingerprint_check": "Crisp, unsentimental four-century intelligence operator.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Worry aloud about Alois Gruber re-entering the board.",
                    "original_chosen_reaction": "Tap the two legal boarding passes resting beside his Beat 1 pocket watch and toast crossing together under their own names.",
                    "new_light_reframe": "Anchors the visual motif of Beat 1 -> Beat 208 in concrete physical freedom.",
                    "voice_fingerprint_check": "Warm, steady, zero bravado.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Standing on Beat 1's balcony looking down at two real-name tickets to Europe beside Gabriel's silver watch feels like closing five centuries of flight forever.",
                    "whole_life_pressure": "Morning transatlantic flight to Rotterdam ahead; 14-day clock ticking toward Jan 19.",
                    "sensory_perceptions": {
                        "sight": "Two crisp boarding passes beside Gabriel's closed silver pocket watch and Helena's Beat 1 sapphire brooch.",
                        "hearing": "Six Savannah church bells ringing slow over Bill Evans piano and Celeste's fading midnight warning.",
                        "touch_and_kinesthetics": "Cool crystal rye rim touching Gabriel's glass; Beat 59 left-palm scar, Beat 119 rib scar, and healed Bayou St. John right-forearm scar steady.",
                        "smell": "Winter cypress, neat rye, and warm hearth smoke through open French doors.",
                        "taste": "Rich dry rye.",
                    },
                    "triggered_memories": ["Standing on this exact rail in Beat 1 hiding behind Helena's stolen brooch, now crossing an ocean openly beside Gabriel."],
                    "emotions": {
                        "surface_emotion": "unmasked_atlantic_resolve_season_4_act_1_complete",
                        "hidden_underlying_emotion": "fierce_quiet_joy_facing_rotterdam_and_vienna_together",
                    },
                    "needs": ["Board tomorrow's transatlantic flight beside Gabriel and meet Celeste on Rotterdam's winter platform"],
                    "intentions": "Await Season 4 Act II (Chunk 16, Beat 209).",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Two real-name European tickets beside his Beat 1 silver watch make every scar since Tybee Dock worth carrying.",
                    "whole_life_pressure": "Packing warm European wool tonight for Rotterdam's January sleet.",
                    "sensory_perceptions": {
                        "sight": "Lantern amber catching Katarina's unmasked face and the parlor's warm crowd behind them.",
                        "hearing": "Sixth bell fading across Forsyth Park.",
                        "touch_and_kinesthetics": "Closed brass watch lid cool on the wet iron rail; rye glass steady in hand.",
                        "smell": "Neat rye, cypress mist, and woodsmoke.",
                        "taste": "Dry oak rye.",
                    },
                    "triggered_memories": ["Watching Katarina's river launch vanish into fog in Beat 96 while Austria's customs bar held him back."],
                    "emotions": {
                        "surface_emotion": "steady_unburdened_atlantic_devotion",
                        "hidden_underlying_emotion": "quiet_steel_ready_for_van_dijk_and_gruber_both",
                    },
                    "needs": ["Toast winter twilight cleanly before finishing packing for Rotterdam"],
                    "intentions": "Raise his rye glass beside Katarina and Helena as Season 4 Act I closes.",
                    "internal_monologue": "Charleston behind us in daylight, two clean tickets to Rotterdam on the rail, and nobody holding a border bar over either of our names. Let Alois and Willem wait in the sleet.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Standing squarely as Sovereign Eighth Peer holding Savannah, Charleston's clean accounting, and Ingrid Steiner's arrival feels deeply grounded.",
                    "whole_life_pressure": "Five days until Frau Ingrid Steiner lands at Savannah Airport on January 10.",
                    "sensory_perceptions": {
                        "sight": "Marcel, Margot, Arthur, Owen, Raymond, and Lukas bent over 1791 Delfshaven charts inside the glowing parlor.",
                        "hearing": "Celeste's crisp midnight warning still humming in her ear as six o'clock bells ring.",
                        "touch_and_kinesthetics": "Beat 1 sapphire brooch solid against her dark wool collar.",
                        "smell": "Spiced cider, wet Savannah brick, and winter air.",
                        "taste": "Warm spiced cider.",
                    },
                    "triggered_memories": ["Watching Katarina face Harriet Hollis without flinching on King Street Wharf two days ago."],
                    "emotions": {
                        "surface_emotion": "braced_atlantic_vigilance",
                        "hidden_underlying_emotion": "deep_unshakeable_faith_in_their_two_river_alliance",
                    },
                    "needs": ["Hold Savannah's porch steady and keep live Geneva communications clear for Katarina and Gabriel in Rotterdam"],
                    "intentions": "Raise her warm cider mug beside their glasses as the sixth bell fades.",
                    "internal_monologue": "Gruber sent a pouch down the Rhine because Rotterdam knows we are coming. Let them compare 1791 ink; Savannah, New Orleans, and Paris are already moving.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_willem_van_dijk",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Receiving Haus Bruckner's black-waxed pouch inside Rotterdam's foggy Scheepvaartkwartier Admiralty Hall confirms Savannah rattled more than one European chair.",
                    "whole_life_pressure": "Must prepare Rotterdam's Admiralty Vault before Katarina Petrova, Gabriel, and Celeste de Montclair step off the winter train.",
                    "sensory_perceptions": {
                        "sight": "Rain slashing gray across the Maas estuary outside tall leaded Rotterdam Admiralty windows.",
                        "hearing": "Deep North Sea freighter horns echoing past Delfshaven docks.",
                        "touch_and_kinesthetics": "Heavy black-waxed Viennese envelope cool beneath his sea-gray sleeve.",
                        "smell": "Coal smoke, North Sea salt, and damp Dutch oak.",
                        "taste": "Dry genever.",
                    },
                    "triggered_memories": ["Watching Gabriel lay Henrik Lindholm's vacated Austrian customs stamp onto Beatrice Moreau's oak desk hours earlier."],
                    "emotions": {
                        "surface_emotion": "glacial_admiralty_calculation",
                        "hidden_underlying_emotion": "wary_respect_sharpening_into_winter_ambush_preparation",
                    },
                    "needs": ["Break Alois Gruber's black wax and see what 1791 leverage Vienna just shipped down the Rhine"],
                    "intentions": "Read Gruber's Rotterdam message tonight and tighten Scheepvaartkwartier before Savannah's plane lands.",
                    "internal_monologue": "Katarina Petrova, Gabriel unchained, and Celeste de Montclair converging on my own harbor. Let us see what Alois Gruber decided was worth sending down the Rhine tonight.",
                    "offscreen_activity": "Inside Rotterdam's rain-lashed Scheepvaartkwartier Admiralty Hall, Syndic Willem van Dijk breaks Director Alois Gruber's black Haus Bruckner wax seal as North Sea freighter horns echo across Delfshaven.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_208_script},
        "player_handoff": {
            "active_dilemma": "Season 4 Act I Complete (208 Beats): Charleston's 1986 coastal sanctions are defeated and Harriet Hollis's civil restitution stands cleanly underway, trg_s4_vermeer_1986_reinsurance_echo fired and dissolved with zero innocent mortals compelled, and trg_s4_rotterdam_general_average_escrow_lock (14-day vault clock) launches Katarina and unchained Gabriel across the Atlantic to meet Celeste in Rotterdam right as Alois Gruber's Vienna courier enters Willem van Dijk's Admiralty Hall.",
            "prompt": "Ready to launch Season 4 Act II (Chunk 16, Beat 209): stepping off the winter Rhine train onto Rotterdam's rain-slick platform beside Gabriel to meet Celeste carrying 1791 Paris Stub #NL-1791-09, how do you open your campaign inside Willem van Dijk's Scheepvaartkwartier?",
        },
    }

    return [
        (move_205, beat_205),
        (move_206, beat_206),
        (move_207, beat_207),
        (move_208, beat_208),
    ]


def build_chunk_15_beats() -> list[tuple[str, dict[str, Any]]]:
    """Assemble all 16 sequential Season 4 Act I beats (Beats 193-208)."""
    return (
        _build_beats_193_to_196()
        + _build_beats_197_to_200()
        + _build_beats_201_to_204()
        + _build_beats_205_to_208()
    )


def _append_custom_chunk15_qa(
    out_jsonl: Path, preserved_prior_curated: list[dict[str, Any]]
) -> int:
    """Preserve all prior curated Season 1-3 QA items and append rich Beat 1->208
    Season 4 Act I multi-hop, trigger-lifecycle, zero-mortal-compulsion, intimacy, and
    Rotterdam Act II launchpad QA items."""
    existing: list[dict[str, Any]] = []
    seen_questions: set[str] = set()
    if out_jsonl.exists():
        for ln in out_jsonl.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                row = json.loads(ln)
                existing.append(row)
                seen_questions.add(row.get("question", ""))

    next_id = len(existing) + 1
    custom_chunk15_items: list[dict[str, Any]] = [
        {
            "category": "season_4_act_1_charleston_1986_hollis_reckoning",
            "target_entity": "npc_harriet_hollis",
            "evidence_beats": [9, 42, 104, 193, 194, 199, 200, 203, 204, 205],
            "question": (
                "Trace how Katarina's Beat 9 / Beat 42 / Beat 104 staged 1986 Charleston warehouse "
                "fire returned in Season 4 Act I (Beats 193-205), including the collateral damage "
                "to Emmett Hollis's family brokerage, uncompelled Harriet Hollis's refusal of easy "
                "forgiveness, and how Katarina answered in daylight."
            ),
            "ground_truth": {
                "collateral_truth_and_friction": "After Commissioner Eleanor Rutledge accelerated Charleston's reciprocity hearing to Mon Jan 4 (Beat 193), Lukas Steiner and Arthur Pendelton traced Haus Bruckner's unsealed 1986 reinsurance index to Hollis Dockside Brokerage (Emmett Hollis's family from Beat 42), prompting Helena to confront Katarina sharply for omitting the two uninsured coastal lighters burned next door in 1986 (Beat 194).",
                "daylight_accounting": "Walking openly onto King Street Wharf under her true legal name with zero compulsion, Katarina endured uncompelled Harriet Hollis's flat refusal of her handshake and offered unconditional $64,000 private restitution; Harriet let only Helena photograph page four of her father's smoke-stained 1986 Tally Book bearing Bram Vermeer's wet-ink denial under Policy #86-RTM-14 (Beat 200). On Mon Jan 4, Katarina voluntarily testified under oath admitting her 1986 alias and entering the unconditional restitution (Beat 203), earning Harriet's unsentimental civil sign-off after Vermeer's fraud broke open (Beats 204-205).",
            },
        },
        {
            "category": "season_4_act_1_vermeer_trigger_lifecycle",
            "target_entity": "npc_bram_vermeer",
            "evidence_beats": [194, 198, 201, 202, 203, 204],
            "question": (
                "Audit the complete lifecycle of trg_s4_vermeer_1986_reinsurance_echo across Beats "
                "201-204, verifying Helena's open-cards written off-switch oath, zero innocent "
                "mortal compulsion, Van Dijk's Exception 1 strike, and Exception 2's clean dissolution."
            ),
            "ground_truth": {
                "planting_and_safeguards": "After Gabriel challenged her motive openly at Charleston Battery Inn, Katarina handed Helena and Gabriel the written Exception 2 release card ('King Street Wharf, October 1986, Full Account') in advance (Beat 201), then intercepted culpable 240-year-old Rotterdam immortal Bram Vermeer strictly alone at his deserted King Street Wharf annex with Gabriel guarding the stairs (zero mortals within three blocks), planting trg_s4_vermeer_1986_reinsurance_echo onto his 1742 Rotterdam motto 'De Maas Weighs Every Florin Twice' (Beat 202).",
                "collision_and_dissolution": "When Vermeer demanded $410,000 and coastal port sanctions on Mon Jan 4 (Beat 203), the rule fired live forcing Vermeer to lay his unredacted Nov 1986 Maas-Charleston Payout Ledger onto Commissioner Rutledge's bench proving he collected $410,000 in duplicate Rotterdam reimbursement three days after denying Hollis Brokerage. Willem van Dijk slammed Rotterdam's 1790 Admiralty Secrecy Seal beside Katarina's genuine 1986 alias arson warrant to trip Exception 1, yet Katarina's prior voluntary confession neutralized the warrant and Helena and Gabriel spoke Exception 2 beside Hollis's 1986 Tally Book and Beatrice's seal, dissolving Vermeer cleanly to zero as Rutledge denied Savannah port sanctions and impounded folio nineteen for marine-fraud audit (Beat 204).",
            },
        },
        {
            "category": "season_4_act_1_rotterdam_de_maas_and_gabriel_crossing",
            "target_entity": "npc_willem_van_dijk",
            "evidence_beats": [23, 96, 187, 195, 196, 198, 206, 207, 208],
            "question": (
                "Explain Syndic Willem van Dijk's 1790 De Maas General Average salvage claim, how "
                "Whitaker Archive and Celeste's restored 1919 Paris bank proved Rotterdam was "
                "double-billing, how trg_s4_rotterdam_general_average_escrow_lock turned Van Dijk's "
                "14-day bond into a reciprocal vault key, and how Gabriel's vacated Beat 23 Austrian "
                "customs bar reshaped Act II."
            ),
            "ground_truth": {
                "double_billing_proof": "Van Dijk served an authentic 1790 De Maas 22% General Average salvage bond against Savannah's Eighth Seat and Camille's Gulf Annex (Beat 195). Camille recalled 'De Maas - Delfshaven 1791' ballast ironwork, Margot Beauchamp and Lukas Steiner uncovered Heinrich Bruckner's 1791 margin citing Delfshaven Acquittance #NL-1791-09 paid via Paris Merchant Transfer (Beat 196), and Celeste produced Paris counterfoil stub #NL-1791-09 proving Clarisse paid 22,000 Dutch guilders in full while the sole wet-ink original sat locked inside Rotterdam's Scheepvaartkwartier Admiralty Vault (Beat 198).",
                "fourteen_day_lock_and_gabriel_payoff": "After Charleston fell, Van Dijk sailed overnight to Savannah and filed a 14-day North Sea General Average Provisional Bond (expiring Jan 19) freezing European Bi-River Endowment transfers and attaching Celeste's restored 1919 Paris bank after Henrik Lindholm ruled remote stubs require physical Rotterdam verification (Beat 206). Helena and Katarina co-entered trg_s4_rotterdam_general_average_escrow_lock forcing Van Dijk to unbolt Rotterdam's Admiralty Vault on arrival while Gabriel laid Lindholm's vacated Beat 23 Austrian decree onto Beatrice's desk proving he crosses the Atlantic right beside Katarina (Beat 207), just as Celeste spotted Alois Gruber's Vienna courier stepping off the Rhine express into Van Dijk's Rotterdam hall (Beat 208).",
            },
        },
        {
            "category": "zero_innocent_mortal_compulsion_season_4_act_1",
            "target_entity": "npc_eleanor_rutledge",
            "evidence_beats": [193, 194, 196, 198, 199, 200, 203, 204, 207, 208],
            "question": (
                "Verify that zero innocent mortals were compelled across all of Season 4 Act I "
                "(Beats 193-208) across Savannah, Charleston, New Orleans, and Europe."
            ),
            "ground_truth": {
                "zero_mortal_compulsion_verified": "Zero innocent mortals were compelled anywhere in Beats 193-208. Only culpable 240-year-old immortal Bram Vermeer was targeted (Beat 202) and cleanly dissolved to zero via Exception 2 (Beat 204). Commissioner Eleanor Rutledge, Harriet Hollis, Helena, Camille Bouchard-Dupre, Maître Simone Broussard, Marcel, Margot Beauchamp, Arthur Pendelton, Owen Gallagher, Raymond Cleary, Lukas Steiner, and Beatrice Moreau all acted with 100% uncompelled autonomy.",
            },
        },
        {
            "category": "season_4_act_1_intimacy_and_continuity_invariants",
            "target_entity": "pc_katarina",
            "evidence_beats": [1, 59, 64, 119, 120, 182, 187, 197, 198, 205, 208],
            "question": (
                "Audit Season 4 Act I's two earned consensual adult sensual sequences (Beats 197 "
                "and 205) and verify hard continuity invariants entering Chunk 16 (Katarina's three "
                "scars, Gabriel's vacated Austrian bar, Celeste's intact Beat 120 censure, Ingrid "
                "Steiner's Jan 10 arrival, and the three active Season 4 clocks)."
            ),
            "ground_truth": {
                "intimacy_sequences": "Beat 197 (Tue Dec 29 night in hearthlit Forsyth gallery before Charleston -> FADE OUT/IN -> Wed Dec 30 morning Paris alert) and Beat 205 (Mon Jan 4 night in candlelit Charleston Battery Inn after Harriet Hollis signed civil restitution -> FADE OUT/IN -> Tue Jan 5 morning Savannah alarm) both maintain 50% non-graphic soft-erotic adult prose and 50% crisp HBO fade-to-black.",
                "invariants_at_beat_208": "Katarina stands openly under her true legal name carrying Beat 59 silver left-palm scar, Beat 119 left-rib scar, and newly healed Beat 182 Bayou St. John right-forearm iron scar (stitches removed cleanly by Beat 198). Gabriel carries Beat 59 silver rib scar with Beat 23 Austrian bar permanently lifted and holds an open Rotterdam boarding pass beside Katarina. Celeste's Beat 120 Two-Year Geneva Censure stays intact while her 1919 Paris bank stands under provisional Rotterdam surety. Helena's 1790 Patent, Camille's 1842 Annex, and all 18,000 oz public Bi-River Endowment bullion remain inviolate; Frau Ingrid Steiner arrives in Savannah on Jan 10 (5 days ahead).",
            },
        },
    ]

    for row in preserved_prior_curated + custom_chunk15_items:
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


def _write_chunk_16_handoff(engine: RPGStateEngine, out_path: Path) -> Path:
    """Emit chunk_16_handoff.md combining a crisp Season 4 Act I Complete Ledger & Act II
    Rotterdam Launchpad Brief (Beats 209-224) with the deterministic Beat 208 folded state."""
    generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=16,
        beats_per_chunk=16,
        out_path=out_path,
    )
    base_md = out_path.read_text(encoding="utf-8")
    season4_act2_banner = """# Season 4 Act II Launchpad Handoff Brief - *Magnolia Vault: The Velvet Alibi* (Chunk 16, Beats 209-224)

## Season 4 Act I Complete Ledger (Beats 193-208 Settled - 208 Cumulative Beats!)
- **What Just Happened (Monday Dec 28, 2026 6:08 PM EST -> Tuesday Jan 5, 2027 5:45 PM EST):**
  - **Double-Front Winter Opening & 1986 Collateral Reckoning (Beats 193-196):** Eighteen minutes after Season 3's balcony toast, **Beatrice Moreau** delivered **Charleston Harbor Chair Eleanor Rutledge's** accelerated **Monday Jan 4** reciprocity summons while **Raymond Cleary** reported **Rotterdam Syndic Willem van Dijk** checking into River Street Hotel (Beat 193). Under Bull Street's lamp, uncompelled **Lukas Steiner** and **Arthur Pendelton** proved Katarina's 1986 Charleston fire damaged **Hollis Dockside Brokerage** (Emmett Hollis's family from Beat 42), sparking sharp honest friction from **Helena**, while tying 1986 underwriter **Maas-Charleston Marine (Policy #86-RTM-14, Bram Vermeer)** straight to Rotterdam (Beat 194). At River Street Exchange, **Willem van Dijk** respected both sanctuaries scrupulously while serving an authentic **1790 *De Maas* 22% General Average Salvage Charter** against Savannah's Eighth Seat and Camille's Gulf Annex; **Camille** recalled *"De Maas - Delfshaven 1791"* ironwork and **Gabriel** put Rotterdam on notice that his Austrian bar is dust (Beat 195). After uncompelled **Marcel** bluntly demanded straight Bay Street accountability at Whitaker Archive, **Margot Beauchamp** and **Lukas Steiner** found Heinrich Bruckner's March 1791 margin proving Clarisse paid *De Maas* in full via Paris Merchant Transfer (**Delfshaven Acquittance #NL-1791-09**) (Beat 196).
  - **New Year Paris Vault & King Street Wharf Confrontation (Beats 197-200):** Following an earned hearthlit night in Forsyth gallery fading into **Celeste's** Wednesday Paris warning that Van Dijk filed in Geneva to link her restored 1919 Paris bank to *De Maas* (Beat 197), Katarina entered **January 2027** with her Bayou St. John right-forearm stitches freshly removed to a neat pale-pink scar. Over Bull Street's Jan 2 three-city wire, Celeste produced authentic **1791 Paris Counterfoil Stub #NL-1791-09** (proving Clarisse paid 22,000 guilders while the wet-ink original sits locked inside Rotterdam's Scheepvaartkwartier Admiralty Vault), while Camille and Maître Broussard linked **Bram Vermeer** to a duplicate **$410,000** Nov 1986 European payout and his solitary Sunday 6:30 PM King Street Wharf audit (Beat 198). Driving openly to Charleston under their real names, Katarina, Gabriel, Helena, and Beatrice met uncompelled **Commissioner Eleanor Rutledge** (learning Van Dijk docked in Charleston to flank Vermeer) (Beat 199), then walked onto rebuilt **King Street Wharf** where uncompelled **Harriet Hollis** flatly refused Katarina's handshake yet allowed Helena to photograph page four of her father's smoke-stained **1986 Tally Book** bearing Vermeer's wet-ink denial under Policy `#86-RTM-14` (Beat 200).
  - **The Double-Entry Collision on East Bay Street (Beats 201-204):** After Gabriel bluntly tested Katarina's motive at Charleston Battery Inn and Katarina honored Beat 163's open-cards oath by handing Helena and Gabriel the written Exception 2 release card (*"King Street Wharf, October 1986, Full Account"*) in advance (Beat 201), Katarina met culpable 240-year-old immortal **Bram Vermeer** strictly alone at his deserted King Street Wharf annex (Gabriel guarding zero mortals within three blocks) and planted **`trg_s4_vermeer_1986_reinsurance_echo`** cleanly onto his 1742 Rotterdam motto (*"De Maas Weighs Every Florin Twice"*) (Beat 202). On Mon Jan 4, Katarina voluntarily confessed her 1986 alias under oath and lodged Arthur's unconditional **$64,000** private restitution for Hollis Brokerage before Vermeer demanded `$410,000` and coastal port sanctions (Beat 203). Seconds later Vermeer's rule fired live, slamming his unredacted Nov 1986 European Payout Ledger onto Rutledge's bench exposing his duplicate `$410,000` payout three days after denying Hollis; Van Dijk slammed Rotterdam's **1790 Admiralty Secrecy Seal** plus Katarina's genuine 1986 alias warrant to trip Exception 1, only for Katarina's prior confession to neutralize it and Helena & Gabriel to speak Exception 2 cleanly beside Hollis's Tally Book, **dissolving `trg_s4_vermeer_1986_reinsurance_echo` to `expired`** as uncompelled Rutledge denied Savannah port sanctions and impounded folio nineteen for marine-fraud audit (Beat 204).
  - **The 14-Day North Sea Bond & Act I Balcony Curtain (Beats 205-208):** After Harriet Hollis honestly signed off on Arthur's civil restitution schedule and Katarina and Gabriel shared an earned, unmasked Charleston night fading into Beatrice's Tuesday Savannah alarm (Beat 205), they sprinted back to River Street Exchange where a furious **Celeste** and scrupulous **Henrik Lindholm** confirmed Paris Stub `#NL-1791-09` legally requires physical verification inside Rotterdam's Scheepvaartkwartier Chamber, allowing Van Dijk to lodge a **14-Day Provisional General Average Bond** freezing European Bi-River Endowment wires and attaching Celeste's restored 1919 Paris bank (Beat 206). Turning the trap inside out, Helena and Katarina co-entered **`trg_s4_rotterdam_general_average_escrow_lock`** (`336h`, expiring **Tue Jan 19**) legally forcing Van Dijk to unbolt Rotterdam's Admiralty Vault upon arrival, while **Gabriel** dropped Henrik Lindholm's vacated Beat 23 Austrian decree onto Beatrice's desk claiming full safe-conduct to cross the Atlantic right beside Katarina (Beat 207). Closing Act I on Forsyth Square's winter balcony beside two legal Rotterdam boarding passes and Beat 1's closed pocket watch (5 days before **Frau Ingrid Steiner** lands Jan 10), Celeste wired an electric cliffhanger: **Director Alois Gruber's senior Vienna courier** just stepped off the Rhine express straight into **Willem van Dijk's Rotterdam Admiralty Hall** carrying a black-waxed Haus Bruckner pouch (Beat 208).

## Active Season 4 Triggers Entering Chunk 16 (Beat 209+)
1. **`trg_s4_rotterdam_general_average_escrow_lock` (14-Day / 336h Clock -> Expires Tue Jan 19, 2027):** European Bi-River Endowment conservation wires paused and Celeste's restored 1919 Paris Merchant Bank under provisional surety until Katarina, Gabriel, and Celeste force Rotterdam's Scheepvaartkwartier Admiralty Vault open to verify wet-ink 1791 Delfshaven Acquittance `#NL-1791-09` under live Geneva witness.
2. **`trg_s4_rotterdam_antwerp_1790_syndicate_audit` (90-Day / 2160h Overarching Clock):** Rotterdam's overarching 1790 North Sea salvage audit against Savannah's Eighth Seat and Camille's Gulf Sanctuary Annex, now complicated by Director Alois Gruber's Vienna courier entering Van Dijk's Rotterdam Admiralty Hall.
3. **`trg_s4_charleston_1986_harbor_reckoning` (30-Day / 720h Overarching Clock):** Unilateral Charleston coastal sanctions defeated cleanly in Beat 204; docket remains active strictly for final daylight civil restitution closure between Savannah (Helena, Arthur, Beatrice) and uncompelled Harriet Hollis / Commissioner Eleanor Rutledge.
4. *(`trg_s4_vermeer_1986_reinsurance_echo` was planted on culpable immortal Bram Vermeer in Beat 202, fired cleanly in Beat 204, and explicitly expired to zero via Exception 2 with ZERO innocent mortals compelled!)*

## Permanent Costs, Scars & Hard Invariants Entering Chunk 16 (Beat 209+)
- **Zero innocent mortals compelled across all 208 beats** (Commissioner Eleanor Rutledge, Harriet Hollis, Helena, Camille Bouchard-Dupre, Maître Simone Broussard, Marcel, Margot Beauchamp, Arthur Pendelton, Owen Gallagher, Raymond Cleary, Lukas Steiner, and Beatrice Moreau remain 100% uncompelled; Bram Vermeer cleanly freed in Beat 204).
- **Katarina Petrova:** Standing openly under her true legal name (zero fake aliases); carries Beat 59 silver left-palm scar, Beat 119 left-rib scar, and newly healed pale-pink Beat 182 Bayou St. John right-forearm iron scar; crossing openly to Rotterdam beside Gabriel carrying Camille's certified 1791 Delfshaven ironwork rubbings.
- **Gabriel:** Carries Beat 59 silver rib scar + faded Beat 182 forearm graze; **Beat 23 Austrian customs bar PERMANENTLY VACATED & LIFTED**, legally registered for joint transatlantic safe-conduct into Rotterdam beside Katarina.
- **Celeste de Montclair:** **Beat 120 Two-Year Geneva Enforcement Censure stays scrupulously intact**; her restored 1919 Paris Merchant Bank currently sits under Rotterdam's 14-day provisional surety; waiting on Rotterdam's winter rail platform with 1791 Paris Counterfoil Stub `#NL-1791-09`.
- **Savannah & New Orleans Home Front:** Helena's 1790 Bull Street Patent, Camille's 1842 Gulf Sanctuary Annex, and all 18,000 oz Bi-River Public Preservation Endowment bullion remain inviolate; **Frau Ingrid Steiner** lands in Savannah on **January 10, 2027** (5 days ahead).

---

"""
    out_path.write_text(season4_act2_banner + base_md, encoding="utf-8")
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
    if engine.beat_count != 192:
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_14.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 192, (
        f"Expected Chunk 14 checkpoint at beat_count == 192, got beat_count == {engine.beat_count}."
    )

    # Preserve existing curated non-auto Season 1-3 QA items before export refreshes auto items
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

    beats = build_chunk_15_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 15 (Beats 193-208), got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_summaries: list[dict[str, Any]] = []
    chunk_15_records: list[dict[str, Any]] = []

    for offset, (player_move, beat_json) in enumerate(beats, start=193):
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
        chunk_15_records.append(rec)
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

    # Write chunk_15_beats.jsonl explicitly alongside cumulative beats.jsonl
    chunk_15_jsonl = OUT_DIR / "chunk_15_beats.jsonl"
    with chunk_15_jsonl.open("w", encoding="utf-8") as f:
        for rec in chunk_15_records:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    # Append crisp ~150-word Season 4 Act I chronicle summary for Chunk 15 (Beats 193-208)
    engine.arc_summaries.append({
        "chunk": 15,
        "beat_range": "193-208",
        "in_world_span": "2026-12-28T23:08:00Z -> 2027-01-05T22:45:00Z",
        "summary": (
            "Minutes after Season 3's balcony toast, Charleston Chair Eleanor Rutledge accelerated "
            "Katarina's 1986 reciprocity hearing to Jan 4 while Rotterdam Syndic Willem van Dijk "
            "served an authentic 1790 De Maas 22% General Average salvage bond against Savannah's "
            "Eighth Chair and Camille's Gulf Annex. Uncompelled Lukas Steiner and Margot Beauchamp "
            "proved Clarisse paid De Maas via 1791 Paris transfer (#NL-1791-09), confirmed by "
            "Celeste's restored Paris bank stub, while exposing 1986 collateral damage to Hollis "
            "Dockside Brokerage and Bram Vermeer's $410k duplicate Rotterdam payout. Facing "
            "uncompelled Harriet Hollis openly on King Street Wharf with unconditional $64k private "
            "restitution, Katarina planted trg_s4_vermeer_1986_reinsurance_echo strictly on culpable "
            "immortal Vermeer (honoring Helena's written off-switch); on Jan 4 it exposed folio "
            "nineteen before dissolving cleanly via Exception 2 as Rutledge denied Savannah port "
            "sanctions. When Van Dijk escalated to a 14-day North Sea bond attaching Celeste's Paris "
            "bank, Helena and Katarina locked trg_s4_rotterdam_general_average_escrow_lock forcing "
            "Rotterdam's vault open, and unchained Gabriel joined Katarina's crossing just as Alois "
            "Gruber's courier entered Rotterdam."
        ),
    })

    # Save deterministic cumulative checkpoint (208 beats) and regenerate all exports
    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    sp_em_dashes = sp_text.count("\u2014")
    sp_en_dashes = sp_text.count("\u2013")
    assert sp_em_dashes == 0, f"FULL_SCREENPLAY.fountain contains {sp_em_dashes} em-dashes!"
    assert sp_en_dashes == 0, f"FULL_SCREENPLAY.fountain contains {sp_en_dashes} en-dashes!"

    qa_info = export_benchmark_qa(engine, qa_path)
    total_qa_items = _append_custom_chunk15_qa(qa_path, preserved_curated)
    assert total_qa_items >= 580, f"Expected >= 580 benchmark QA items, got {total_qa_items}"

    handoff_path = _write_chunk_16_handoff(engine, OUT_DIR / "chunk_16_handoff.md")

    chunk_15_visible_words = sum(b["visible_words"] for b in beat_summaries)
    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")]
    expired_triggers = [tid for tid, tr in engine.triggers.items() if tr.status == "expired"]

    assert active_triggers == [
        "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
        "trg_s4_charleston_1986_harbor_reckoning",
        "trg_s4_rotterdam_general_average_escrow_lock",
    ], f"Unexpected active triggers at Beat 208: {active_triggers}"
    assert "trg_s4_vermeer_1986_reinsurance_echo" in expired_triggers, (
        "Expected trg_s4_vermeer_1986_reinsurance_echo to be cleanly expired at Beat 204!"
    )

    summary = {
        "status": "SUCCESS",
        "season_4_act_1_complete": True,
        "validation_errors": total_errors,
        "validation_warnings": total_warnings,
        "beat_count": engine.beat_count,
        "chunk_15_visible_words": chunk_15_visible_words,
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
            "chunk_15_beats_jsonl": str(chunk_15_jsonl),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": qa_info["out_path"],
            "chunk_16_handoff": str(handoff_path),
        },
        "per_beat": beat_summaries,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
