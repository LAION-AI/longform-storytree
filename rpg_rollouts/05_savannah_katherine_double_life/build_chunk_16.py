#!/usr/bin/env python3
"""Build, validate, fold, and export Chunk 16 - Season 4 Act II (Beats 209-224) of:
Magnolia Vault: The Velvet Alibi (05_savannah_katherine_double_life).

Season 4 Act II: The Scheepvaartkwartier Vault & The Delfshaven Codicil.
Resumes deterministically from the verified Chunk 15 Season 4 Act I checkpoint
(beat_count == 208) via RPGStateEngine.load_checkpoint(OUT_DIR) (auto-rebuilding via
build_chunk_15.py if beat_count != 208 for 100% reproducibility), advances 16 sequential
HBO-grade beats (Beats 209-224) with strictly monotonic ISO timestamps from Wednesday
Jan 6, 2027 into Tuesday Jan 12, 2027 across Savannah, Rotterdam (Scheepvaartkwartier,
Historic Delfshaven, Veerhaven), Charleston's open civil docket, New Orleans, and Lake
Geneva, validates every beat with 0 errors, 0 warnings, 0 em-dashes, and 0 en-dashes,
keeps zero innocent mortals compelled, plants and cleanly resolves
trg_s4_degroot_delfshaven_acquittance_echo on culpable 315-year-old immortal Hendrikus
de Groot, locks trg_s4_deschelde_1791_appellate_seat_lock for Act III's Antwerp finale,
exports chunk_16_beats.jsonl, saves cumulative world_state.json and beats.jsonl (224 beats),
and exports FULL_SCREENPLAY.fountain, benchmark_qa.jsonl, and chunk_17_handoff.md.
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


def _build_beats_209_to_212() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 209-212: Legal joint transatlantic departure from Savannah tarmac with
    Camille's 1791 Delfshaven rubbings; frosty reunion with censured Celeste on Rotterdam
    Centraal platform; Scheepvaartkwartier Admiralty Hall clash where Alois Gruber's Vienna
    courier Konrad Weiss springs a 1791 Haus Bruckner Maritime Subrogation Deed; and
    uncompelled Curator Annelies Verhoeven matching Camille's ballast ironwork at Historic
    Delfshaven Maritime Museum."""

    # =========================================================================
    # BEAT 209: Savannah Executive Tarmac - Two Real Names on the Boarding Gate
    # =========================================================================
    move_209 = (
        "Advancing thirteen hours and thirty minutes to Wednesday morning, January 6, 2027 at "
        "7:15 AM EST on Savannah's frost-bright executive tarmac beside Gabriel, I tuck Camille's "
        "newly landed certified 1791 Delfshaven ironwork rubbings cleanly into my leather satchel "
        "beside our two legal Rotterdam boarding passes. Standing openly under my true legal "
        "name with zero aliases and zero false passports, I face Sovereign Eighth Peer Helena, "
        "Magistrate Beatrice Moreau, uncompelled Marcel, and Raymond Cleary before Gabriel clears "
        "European pre-clearance beside me for the first time in a century."
    )

    beat_209_script = (
        "EXT. SAVANNAH EXECUTIVE TARMAC - BOARDING GATE - MORNING (WEDNESDAY, JAN 6, 2027 - 7:15 AM EST / 1:15 PM CET)\n\n"
        "Pale frost rims the tarmac apron as a New Orleans courier hands Katarina's satchel "
        "Camille's waxed tube of 1791 Delfshaven rubbings. "
        + sc(
            "W",
            "object",
            "obj_1791_delfshaven_ironwork_rubbings",
            50,
            {
                "spatial_location": "katarina_rotterdam_leather_satchel",
                "physical_condition": "certified_charcoal_rubbings_of_de_maas_delfshaven_1791_ballast_foundry_stamps",
                "ownership_possession": "couriered_by_camille_bouchard_to_katarina_and_gabriel",
            },
            "Camille's certified 1791 De Maas Delfshaven ironwork rubbings arrived at Savannah tarmac ahead of takeoff",
        )
        + "\n\nHELENA\n"
        "Hold your boarding pass one minute before you climb those stairs, Katarina. Look me dead "
        "in the eye in Georgia daylight and swear one plain thing right here beside Beatrice. Once "
        "you land in Rotterdam with Celeste snapping at your heels and Alois Gruber's courier "
        "sitting inside Willem van Dijk's hall, you do NOT slip back into hiding solo traps from "
        "me or Gabriel. Any move you make in Holland goes on the wire in plain ink first, or we "
        "are having a very ugly argument across four thousand miles.\n\n"
        "BEATRICE\n"
        "Easy, Helena, she kept open cards in Charleston and Arthur Pendelton is already driving "
        "up Highway Seventeen this morning to lodge Harriet Hollis's stage-one sixty-four-thousand "
        "receipt with Commissioner Rutledge. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            25,
            {
                "location": "savannah_executive_tarmac",
                "emotional": "braced_atlantic_vigilance -> blunt_protective_accountability",
                "knowledge_gained": "camille_1791_delfshaven_rubbings_reached_katarina_before_rotterdam_departure",
            },
            "Helena held Katarina squarely to the open-cards oath before departure while safeguarding Savannah's home front",
        )
        + " Keep your heads clean across the North Sea, both of you. Four days until Frau Ingrid "
        "Steiner lands at this exact terminal, and Savannah holds Bull Street and Bay Street tight "
        "while you pry Van Dijk's vault open.\n\n"
        "MARCEL\n"
        "Catch this before they close the cabin hatch, Gabriel. Spare German-silver folding loupe "
        "from my back bench, zero magic inside the hinge. Rotterdam is not Savannah brick, and "
        "nobody on the North Sea gives a damn about polite Lowcountry smiles. Use it on Dutch wax "
        "before somebody palms a page.\n\n"
        "RAYMOND\n"
        "Pre-clearance customs just stamped both real passports green, Mister Gabriel, with Senior "
        "Assessor Henrik Lindholm's December twenty-sixth vacatur logged straight onto Schiphol "
        "immigration. Not one Austrian flag left blinking anywhere on your file.\n\n"
        "Gabriel pockets Marcel's folding loupe beside his Beat 1 silver pocket watch, lifting his "
        "stamped legal boarding pass cleanly into the cold Savannah sun beside Katarina's scarred "
        "left hand. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "location": "savannah_executive_tarmac",
                "emotional": "fierce_unburdened_atlantic_parity -> steady_vindicated_crossing_resolve",
                "knowledge_gained": "schiphol_european_preclearance_cleared_both_real_names_with_zero_austrian_flags",
            },
            "Gabriel cleared European pre-clearance openly beside Katarina for the first time since Beat 23's vacated bar",
        )
        + "\n\nGABRIEL\n"
        "First legal crossing together in more than a hundred years, Helena, zero forged ink and "
        "zero Vienna border guards waiting at the gate. Tell Lukas to get a real haircut before "
        "his mother lands Sunday, Marcel keep your shoulder dry, and we wire Bull Street the "
        "second our boots touch Dutch stone."
    )

    beat_209 = {
        "turn_metadata": {
            "beat_id": 209,
            "scene_title": "Two Real Names on the Boarding Gate",
            "location_id": "savannah_executive_tarmac",
            "in_world_timestamp": "2027-01-06T12:15:00Z",
            "in_world_day_label": "Wednesday, Jan 6, 2027 - 7:15 AM EST / 1:15 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 30 minutes",
            "calendar_check": "Advances monotonically +13h30m from Beat 208 (2027-01-05T22:45:00Z -> 2027-01-06T12:15:00Z, Wed Jan 6, 7:15 AM EST). Day-of-week verified: Jan 6, 2027 is Wednesday. 14-day Rotterdam bond has 318.83h remaining until Tue Jan 19 noon CET.",
            "why_cut_here": "Pays off Gabriel's lifted Beat 23 Austrian customs bar right at the European pre-clearance gate while locking Helena's blunt open-cards demand and Savannah's Jan 10 Ingrid Steiner horizon before crossing the Atlantic.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena wants Katarina's unambiguous pledge not to revert to solo velvet traps once Celeste and Gruber turn up the heat in Rotterdam; Katarina and Gabriel want clean joint departure with Camille's 1791 ironwork proof.",
                    "what_if_they_fail": "Secrecy across the Atlantic fractures Savannah's trust and risks voiding Exception 2 of the 14-day Rotterdam escrow compact.",
                    "why_now": "The transatlantic charter departs in minutes and Alois Gruber's Vienna courier is already inside Willem van Dijk's Rotterdam Admiralty Hall.",
                },
                "value_charge_flip": "domestic_safety: + -> open_atlantic_exposure",
                "active_opposition_and_clock": "trg_s4_rotterdam_general_average_escrow_lock ticking toward Tue Jan 19; Alois Gruber's Vienna courier already seated in Rotterdam; Charleston civil restitution stage-one filing today.",
                "someone_behaves_badly": "Helena cuts sharply across warm tarmac farewells to press Katarina bluntly on her solo-trap reflex right in front of Beatrice and Marcel.",
            },
            "core_problem": "IS: Katarina and Gabriel finally cross the Atlantic legally as equals, yet Europe's older sharks (Van Dijk, Gruber, and cornered Celeste) pull hard toward old secrecy; SHOULD: Daylight governance holds even four thousand miles from Forsyth Square.",
            "pressure_and_dilemma": "Leaving Savannah means trusting Helena, Beatrice, and Arthur to manage Charleston's Harriet Hollis accounting and Ingrid Steiner's Jan 10 arrival while Katarina and Gabriel enter Rotterdam's home turf.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Overarching 90-day North Sea salvage audit continues ticking while Savannah dispatches Camille's certified 1791 Delfshaven ironwork rubbings across the Atlantic.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Uncompelled Arthur Pendelton drives to Charleston today to lodge Katarina's unconditional $64,000 stage-one restitution receipt before Commissioner Eleanor Rutledge and Harriet Hollis.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Joint transatlantic safe-conduct under Exception 2 clears both Katarina Petrova and Gabriel through European pre-clearance under their true legal names; 13+ days left until Tue Jan 19.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "Camille's certified 1791 Delfshaven ironwork rubbings are inside Katarina's satchel",
                        "Gabriel's Beat 23 Austrian customs bar cleared Schiphol pre-clearance cleanly",
                        "Arthur is lodging Harriet Hollis's stage-one receipt in Charleston today",
                    ],
                    "falsely_believes": ["Harriet Hollis's civil accounting will close cleanly into a straightforward receipt once the $64,000 hits escrow"],
                    "hides": ["Sharp quiet worry sending Katarina and Gabriel straight into Van Dijk and Gruber's winter ambush"],
                    "must_not_know": ["That Harriet Hollis plans to petition Rutledge for treble marine-fraud interest against Rotterdam's Maas Exchange"],
                },
                "npc_gabriel": {
                    "knows": [
                        "His Schiphol pre-clearance stamped green with zero Austrian bars for the first time in a century",
                        "Marcel lent him a German-silver folding loupe for Rotterdam wax",
                    ],
                    "falsely_believes": ["Gruber's courier simply delivered archive copies to Van Dijk rather than a legal Vienna-Rotterdam Co-Custody Subrogation Deed"],
                    "hides": ["Fierce quiet pride stepping onto a European boarding stair beside Katarina under his own name"],
                    "must_not_know": ["What specific black-waxed document Konrad Weiss handed Van Dijk in Rotterdam"],
                },
                "npc_marcel": {
                    "knows": [
                        "Bay Street's Charleston winter crates cleared free this morning after Monday's hearing",
                        "Frau Ingrid Steiner arrives at this terminal in four days on Sunday Jan 10",
                    ],
                    "falsely_believes": ["Rotterdam is strictly a commercial European salvage dispute with zero immortal politics"],
                    "hides": ["Genuine respect for Gabriel and Katarina keeping Bay Street out of the blast radius"],
                    "must_not_know": ["Anything supernatural about immortals or conditional triggers"],
                },
            },
            "cause_and_effect": "Beat 208 closed Act I with two legal Rotterdam boarding passes and Celeste's Rhine courier alarm -> Because European pre-clearance honored Henrik Lindholm's Dec 26 vacatur -> Katarina and Gabriel board openly together carrying Camille's 1791 Delfshaven rubbings while Helena holds Savannah.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Offer a tearful airport hug wishing Katarina luck across the ocean.",
                    "original_chosen_reaction": "Cut straight across the tarmac cold to demand Katarina's explicit promise not to revert to secret solo gambits under Celeste's influence.",
                    "new_light_reframe": "Shows Helena governing Savannah as a real peer rather than a sentimental bystander.",
                    "voice_fingerprint_check": "Art-restorer directness rooted in plain ink, daylight, and Savannah accountability.",
                },
                {
                    "character_id": "npc_marcel",
                    "obvious_cliche_reaction": "Wave politely from the fence while reciting warm encouragement.",
                    "original_chosen_reaction": "Toss Gabriel a spare German-silver folding loupe with gruff Bay Street cynicism about North Sea bankers.",
                    "new_light_reframe": "Grounds the transatlantic crossing in practical craft tools rather than grand speeches.",
                    "voice_fingerprint_check": "Plainspoken Bay Street antique dealer thinking in hinges, loupes, and dock brick.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Five-century habit of bracing for solitary crossings softening beside Gabriel's open parity.",
                    "whole_life_pressure": "Cold morning wind stinging the newly healed pale-pink Beat 182 right-forearm scar beneath charcoal wool.",
                    "sensory_perceptions": {
                        "sight": "Frost gleaming along tarmac stripes, Camille's waxed rubbing tube, two stamped boarding passes.",
                        "hearing": "Turbine whine idling past Marcel's dry chuckle and Helena's crisp warning.",
                        "touch_and_kinesthetics": "Heavy leather satchel strap steady over her shoulder, Beat 59 left-palm scar cool against brass clasps.",
                        "smell": "Jet kerosene, coastal pine frost, faint lemon vervain from Helena's collar.",
                        "taste": "Bitter black chicory from Forsyth kitchen.",
                    },
                    "triggered_memories": ["Boarding Vienna's river launch alone in Beat 96 while Gabriel stayed barred behind customs."],
                    "emotions": {
                        "surface_emotion": "composed_atlantic_resolve",
                        "hidden_underlying_emotion": "fierce_quiet_gladness_crossing_beside_gabriel",
                    },
                    "needs": ["Honor Helena's open-cards trust", "Reach Rotterdam ahead of Van Dijk and Gruber's next move"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain immunity steady; protective sovereign alertness after Beatrice's Dec 28 surprise.",
                    "whole_life_pressure": "Three water-damaged 1790 Whitaker bindings queued on her studio bench before Frau Ingrid Steiner lands Sunday.",
                    "sensory_perceptions": {
                        "sight": "Katarina's steady gaze beside Gabriel's green-stamped passport.",
                        "hearing": "Savannah wind snapping canvas boarding banners.",
                        "touch_and_kinesthetics": "Beat 1 sapphire brooch cold through wool gloves, fingers steady on her thermos.",
                        "smell": "Frosty marsh air and jet exhaust.",
                        "taste": "Sharp herbal vervain.",
                    },
                    "triggered_memories": ["Standing on this same coast in November while Katarina drafted a secret solo Vienna petition."],
                    "emotions": {
                        "surface_emotion": "blunt_uncompromising_command",
                        "hidden_underlying_emotion": "deep_sisterly_trust_tempered_by_caution",
                    },
                    "needs": ["Keep Katarina anchored to open daylight across the ocean", "Protect Bull Street and Charleston's civil accounting"],
                    "intentions": "Lock down the open-cards expectation cleanly before the cabin hatch seals.",
                    "internal_monologue": "Celeste is furious in Rotterdam and Gruber's courier is already inside Van Dijk's hall. If Katarina slips back into secret chess moves four thousand miles away, nobody on this tarmac can pull her out. Make her hear me plain right now while the sun is on both our faces.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Century-old muscle memory of European border scrutiny finally releasing after Beat 187's vacatur.",
                    "whole_life_pressure": "Left forearm graze from Bayou St. John faded to a faint pale mark beneath tailored linen cuffs.",
                    "sensory_perceptions": {
                        "sight": "Green Schiphol pre-clearance ink beside Katarina's true legal name.",
                        "hearing": "Marcel's dry laugh and tarmac marshals signaling boarding.",
                        "touch_and_kinesthetics": "Marcel's folding loupe solid next to his Beat 1 silver watch.",
                        "smell": "Cold tarmac frost and aviation fuel.",
                        "taste": "Dark roasted coffee.",
                    },
                    "triggered_memories": ["Standing barred on Savannah's riverfront in Beat 96 watching Katarina leave for Vienna without him."],
                    "emotions": {
                        "surface_emotion": "calm_grounded_readiness",
                        "hidden_underlying_emotion": "unshakeable_exhilaration_walking_into_europe_beside_katarina",
                    },
                    "needs": ["Keep Katarina's flank clear in Rotterdam", "Back Helena's open-cards boundary honestly"],
                    "intentions": "Pocket Marcel's loupe and step up the boarding stairs shoulder to shoulder with Katarina.",
                    "internal_monologue": "No Austrian border bar, no forged passport tucked inside a heel, and Marcel tossing me a folding loupe like we are walking onto a Bay Street dock. Rotterdam thinks they pulled Katarina onto their home ice alone. Wait until they see both of us walk through the front door.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Razor Parisian pride chafing under Beat 120 censure while her 1919 Paris bank sits under Dutch attachment.",
                    "whole_life_pressure": "Rotterdam sleet soaking her cashmere hem outside Centraal Station's telegraph office.",
                    "sensory_perceptions": {
                        "sight": "Gray Dutch sleet streaking station iron arches.",
                        "hearing": "Rhine express whistle echoing off wet brick.",
                        "touch_and_kinesthetics": "Cold leather folio holding 1791 Paris Stub #NL-1791-09 tight against her ribs.",
                        "smell": "Wet coal smoke and canal brine.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Signing her Beat 120 two-year censure in Vienna without blinking."],
                    "emotions": {
                        "surface_emotion": "icy_impatient_focus",
                        "hidden_underlying_emotion": "cornered_fury_at_gruber_and_van_dijk",
                    },
                    "needs": ["Track Konrad Weiss's movements inside Scheepvaartkwartier before Katarina's train arrives tomorrow"],
                    "intentions": "Verify what Vienna pouch Weiss carried into Van Dijk's Admiralty Hall.",
                    "internal_monologue": "Alois Gruber sent Konrad Weiss straight down the Rhine the minute my Paris bank hit Dutch escrow. If Katarina arrives tomorrow expecting polite harbor arbitration, Willem will bury all three of us.",
                    "offscreen_activity": "Monitors Rotterdam Scheepvaartkwartier Admiralty Hall from a canal-side telegraph desk, confirming Konrad Weiss's identity as Haus Bruckner's senior Vienna courier.",
                },
                {
                    "character_id": "npc_willem_van_dijk",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four-century Dutch mercantile composure welcoming Vienna's leverage strictly on Rotterdam's terms.",
                    "whole_life_pressure": "Keeping proud 315-year-old vault keeper Hendrikus de Groot obedient while Konrad Weiss walks his corridors.",
                    "sensory_perceptions": {
                        "sight": "Black-waxed Haus Bruckner 1791 Subrogation Deed spread across green Rotterdam slate.",
                        "hearing": "Canal tugs rumbling along the Nieuwe Maas.",
                        "touch_and_kinesthetics": "Heavy gold 1602 VOC Admiralty seal cool in his desk drawer.",
                        "smell": "Old vellum, damp oak, North Sea fog.",
                        "taste": "Dry Dutch jenever.",
                    },
                    "triggered_memories": ["March 1791 Delfshaven harbor ice when De Maas's sister ship slipped anchor."],
                    "emotions": {
                        "surface_emotion": "arctic_satisfied_precision",
                        "hidden_underlying_emotion": "wary_calculation_toward_alois_gruber",
                    },
                    "needs": ["Lock Vienna's 1791 Subrogation Deed onto Geneva's docket before Savannah opens the inner strongbox"],
                    "intentions": "Stage Thursday afternoon's formal Rotterdam notice of arrival with Konrad Weiss seated beside him.",
                    "internal_monologue": "Alois Gruber wants a joint North Sea Appellate Seat to break Mathilde von Sternberg's moderate bench. Let him bring his 1791 Subrogation Deed to my table; Rotterdam keeps both the keys and the winning margin.",
                    "offscreen_activity": "Locks the 1602 VOC Admiralty Chamber Charter Seal beside Konrad Weiss's 1791 Vienna-Rotterdam Co-Custody Warrant inside Scheepvaartkwartier Chamber's inner safe.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_209_script},
        "player_handoff": {
            "active_dilemma": "Helena holds you squarely to your open-cards oath on the frozen Savannah tarmac as European pre-clearance stamps both your real name and Gabriel's green.",
            "prompt": "How do you answer Helena's boundary before boarding the Rotterdam flight beside Gabriel?",
        },
    }

    # =========================================================================
    # BEAT 210: Rotterdam Centraal Platform - Frost on Rotterdam Centraal
    # =========================================================================
    move_210 = (
        "Giving Helena my flat, unvarnished promise that every move in Holland goes straight onto "
        "her Savannah wire before it lands, I advance twenty hours and fifty-five minutes across "
        "our overnight Atlantic flight and morning rail transfer from Schiphol to Thursday morning, "
        "January 7, 2027 at 10:10 AM CET on sleet-swept Rotterdam Centraal platform. Stepping off "
        "the Dutch intercity coach openly under our sole legal names beside Gabriel with zero "
        "customs hurdles behind us, I walk straight toward censured Celeste de Montclair waiting "
        "beneath the iron canopy clutching her 1791 Paris Counterfoil Stub #NL-1791-09, and ask "
        "her bluntly what Alois Gruber's Rhine courier carried into Willem van Dijk's hall."
    )

    beat_210_script = (
        "EXT. ROTTERDAM CENTRAAL RAIL PLATFORM - MORNING (THURSDAY, JAN 7, 2027 - 10:10 AM CET / 4:10 AM EST)\n\n"
        "Cold North Sea sleet slants past gray steel arches as Katarina and Gabriel step off the "
        "Schiphol intercity coach. Celeste waits in severe charcoal wool, her Beat 120 censure "
        "unmistakable in her bare un-signeted lapel, leather Paris folio gripped rigid against her "
        "side. "
        + sc(
            "W",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "rotterdam_centraal_platform",
                "emotional": "unmasked_atlantic_resolve_season_4_act_1_complete -> sharp_winter_rotterdam_focus",
            },
            "Katarina Petrova arrived openly in Rotterdam beside Gabriel carrying Camille's 1791 Delfshaven rubbings",
        )
        + "\n\nCELESTE\n"
        "Spare me the heartwarming sight of two Savannah lovers stepping off a Dutch commuter train "
        "holding hands, Katarina! Ten days my restored 1919 Paris Merchant Bank breathed clean air, "
        "my Beat One-Twenty two-year censure still nailed straight across my wrist, and right now "
        "Willem van Dijk's green wax sits bolted over my Paris clearing accounts because Savannah "
        "woke every shipping shark in Europe! "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            25,
            {
                "location": "rotterdam_centraal_platform",
                "emotional": "razor_cornered_defiance -> biting_parisian_impatience",
                "knowledge_gained": "konrad_weiss_brought_a_1791_haus_bruckner_subrogation_deed_to_van_dijk",
            },
            "Celeste vented genuine Parisian friction on Rotterdam platform while briefing Katarina and Gabriel on Konrad Weiss",
        )
        + " Keep your charming Georgia porch sermons tucked inside your satchel, Gabriel; if we "
        "misread one line before January nineteenth, my four-hundred-year Paris ledger dies in "
        "Dutch escrow!\n\n"
        "GABRIEL\n"
        "Good morning to you too, Celeste; glad to see four centuries of French hospitality survived "
        "the sleet. Nobody asked you to hold hands on a train platform. Tell us who stepped off "
        "Alois Gruber's Rhine express into Willem's hall, and what black-waxed paper he brought.\n\n"
        "Celeste clicks open her leather folio two crisp inches, flashing the dry crimson wax of "
        "1791 Paris Counterfoil Stub NL-1791-09 before snapping it shut against the sleet.\n\n"
        "CELESTE\n"
        "Konrad Weiss. One hundred and eighty years old, Alois Gruber's senior Vienna diplomatic "
        "courier, zero theatrics and twice as mean as Dietrich Hofmann. My dock telegraph clerk "
        "verified his registration at Scheepvaartkwartier Admiralty Hall yesterday afternoon. "
        "Weiss did NOT bring spare copies of Heinrich Bruckner's margins, Katarina. He carried a "
        "black-waxed 1791 Vienna-Rotterdam Co-Custody Rider claiming Haus Bruckner subrogated half "
        "of De Maas's salvage bond and therefore holds an iron veto over unbolting Rotterdam's "
        "inner Delfshaven vault drawer!\n\n"
        "GABRIEL\n"
        "A 1791 Vienna veto bolted straight onto Van Dijk's lock before we even knock on the door. "
        "And notice who sits inside that Admiralty Vault holding the physical brass keys under "
        "Willem: any Dutch archivist who hates Austrians telling Rotterdam how to read its own "
        "books?\n\n"
        "CELESTE\n"
        "Chief Vault Keeper Hendrikus de Groot, three hundred fifteen years of stubborn Delfshaven "
        "ink, and he loathes Vienna. Only drop your clever little smile, Katarina: Willem van Dijk "
        "formally scheduled our live Geneva arrival sitting at Scheepvaartkwartier Admiralty Hall "
        "for two-oh-five sharp this afternoon. "
        + sc(
            "W",
            "location",
            "rotterdam_centraal_platform",
            25,
            {
                "atmosphere": "sleet_lashed_dutch_rail_convergence_ahead_of_admiralty_sitting",
                "access_security": "open_public_dutch_rail_station_zero_mortals_compelled",
            },
            "Katarina, Gabriel, and Celeste converged in Rotterdam sleet ahead of Van Dijk's 2:05 PM Admiralty Hall sitting",
        )
        + " Drop your valises at Veerhaven Inn, dry your coats, and let us find out whether "
        "Clarisse's 1791 guilders still speak louder than Haus Bruckner's black wax."
    )

    beat_210 = {
        "turn_metadata": {
            "beat_id": 210,
            "scene_title": "Frost on Rotterdam Centraal",
            "location_id": "rotterdam_centraal_platform",
            "in_world_timestamp": "2027-01-07T09:10:00Z",
            "in_world_day_label": "Thursday, Jan 7, 2027 - 10:10 AM CET / 4:10 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "20 hours 55 minutes",
            "calendar_check": "Advances monotonically +20h55m from Beat 209 (2027-01-06T12:15:00Z -> 2027-01-07T09:10:00Z, Thu Jan 7, 10:10 AM CET). Day-of-week verified: Jan 7, 2027 is Thursday.",
            "why_cut_here": "Pays off Act I's Rotterdam platform rendezvous immediately with biting Parisian friction from censured Celeste and unveils Alois Gruber's courier Konrad Weiss plus his 1791 Vienna-Rotterdam Co-Custody Rider.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel want Celeste's hard Rotterdam intel and disciplined partnership; Celeste wants her provisionally attached 1919 Paris bank freed without Savannah softness costing her four-century seat.",
                    "what_if_they_fail": "Konrad Weiss's 1791 Vienna Co-Custody Rider blocks unbolting Rotterdam's inner Delfshaven drawer until Tue Jan 19 expires.",
                    "why_now": "Willem van Dijk convened their live Geneva arrival sitting at Scheepvaartkwartier Admiralty Hall in under four hours (2:05 PM CET).",
                },
                "value_charge_flip": "atlantic_parity_optimism: + -> chilled_double_front_squeeze",
                "active_opposition_and_clock": "Willem van Dijk + Konrad Weiss convening 2:05 PM CET Admiralty sitting; 12 days remaining on trg_s4_rotterdam_general_average_escrow_lock.",
                "someone_behaves_badly": "Celeste snaps acidly at Katarina and Gabriel on the sleet-swept rail platform, mocking Savannah domestic warmth while her Paris bank sits under Dutch wax.",
            },
            "core_problem": "IS: Opening Rotterdam's Admiralty Vault is no longer a simple 1-on-1 proof check because Gruber's courier Konrad Weiss bolted a 1791 Vienna Co-Custody Rider onto the inner drawer; SHOULD: Clarisse's verified Paris payment (#NL-1791-09) settles De Maas cleanly.",
            "pressure_and_dilemma": "Celeste is an essential ally holding the authentic 1791 Paris Stub #NL-1791-09, yet her cornered fury pushes her toward ruthless European shortcuts that would blow Savannah's zero-mortal-compulsion covenant.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Vienna's courier Konrad Weiss directly linked Haus Bruckner's 1791 paper to Rotterdam's 90-day North Sea salvage audit.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Arthur Pendelton filed Katarina's stage-one $64,000 receipt in Charleston yesterday; docket awaits Harriet Hollis's formal civil response.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Katarina and Gabriel arrived legally in Rotterdam under Exception 2 safe-conduct, activating Van Dijk's 2:05 PM CET formal arrival sitting.",
                },
            ],
            "who_knows_what": {
                "npc_celeste": {
                    "knows": [
                        "Konrad Weiss is Alois Gruber's 180-year-old Vienna diplomatic courier carrying a 1791 Vienna-Rotterdam Co-Custody Rider",
                        "Chief Vault Keeper Hendrikus de Groot (315) guards Rotterdam's Delfshaven drawers and resents Vienna",
                        "Willem van Dijk set their live Geneva arrival sitting for 2:05 PM CET today",
                    ],
                    "falsely_believes": ["Weiss is only blocking the 22,000-guilder De Maas acquittance rather than preparing a broader Second Ship appellate ambush"],
                    "hides": ["Genuine alarm seeing her freshly restored 1919 Paris bank under Dutch wax barely two weeks after New Orleans"],
                    "must_not_know": ["What secret reverse endorsement sits on the back of Acquittance #NL-1791-09 inside the vault"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Konrad Weiss brought a 1791 Vienna-Rotterdam Co-Custody Rider to block the inner drawer",
                        "Chief Vault Keeper Hendrikus de Groot dislikes Viennese interference",
                    ],
                    "falsely_believes": ["Exposing Van Dijk's double-billing on De Maas will end Rotterdam's claim cleanly"],
                    "hides": ["Cold alertness hearing that Vienna and Rotterdam have already merged tactics"],
                    "must_not_know": ["That his own name appears alongside Katarina's on a 1791 sister-ship bond hidden inside the Admiralty Vault"],
                },
            },
            "cause_and_effect": "Beat 209 cleared Katarina and Gabriel cleanly through European pre-clearance -> Because Celeste spent yesterday tracking Alois Gruber's Rhine courier -> She meets them on Rotterdam Centraal platform with Konrad Weiss's name, his 1791 Vienna Co-Custody Rider, and Van Dijk's 2:05 PM Admiralty sitting.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Greet Katarina and Gabriel warmly like devoted teammates reunited on the platform.",
                    "original_chosen_reaction": "Snap acidly at their Savannah warmth while her Paris bank sits under Dutch wax and her Beat 120 censure stays nailed to her lapel.",
                    "new_light_reframe": "Preserves Celeste's proud, self-interested four-century Parisian voice and creates real internal alliance tension.",
                    "voice_fingerprint_check": "Acidic French aristocrat speaking in vaults, wax, four-century ledgers, and scorn for provincial sentiment.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Argue emotionally with Celeste to defend his relationship.",
                    "original_chosen_reaction": "Deflect her acid with dry Southern composure and pivot straight to identifying the human or immortal fracture inside Van Dijk's vault.",
                    "new_light_reframe": "Shows Gabriel operating at full strategic parity on European soil.",
                    "voice_fingerprint_check": "Dry, steady tactical poise turning personal barbs straight back to operational leverage.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old European winter reflexes sharpening instantly at the scent of coal smoke and wet iron.",
                    "whole_life_pressure": "Jet lag humming behind her temples after the overnight crossing, sleeve brushing the healed Beat 182 forearm scar.",
                    "sensory_perceptions": {
                        "sight": "Gray sleet blowing under Centraal's steel canopy, Celeste's bare un-signeted lapel and crimson Paris wax-stub.",
                        "hearing": "Dutch rail announcements echoing over steel brake hiss.",
                        "touch_and_kinesthetics": "Wet sleet stinging her cheeks, Camille's rubbing tube solid inside her satchel.",
                        "smell": "Cold canal brine, wet wool, roasted chicory and rail oil.",
                        "taste": "Crisp winter air.",
                    },
                    "triggered_memories": ["Standing beneath Palais Bruckner's snowy colonnade in Beat 98 mapping Vienna's internal fault lines with Celeste."],
                    "emotions": {
                        "surface_emotion": "razor_unruffled_focus",
                        "hidden_underlying_emotion": "steady_gratitude_facing_europe_beside_gabriel",
                    },
                    "needs": ["Keep Celeste aligned without losing Savannah's daylight standards", "Size up Van Dijk, Weiss, and De Groot at 2:05 PM"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries of Parisian banking pride raw under both her Beat 120 censure and Van Dijk's attachment.",
                    "whole_life_pressure": "Three Paris clearing clerks wiring her phone every hour asking why Dutch admiralty wax froze their morning wire.",
                    "sensory_perceptions": {
                        "sight": "Katarina and Gabriel stepping off the train unburdened, snow melting on charcoal wool.",
                        "hearing": "Intercity doors hissing shut behind commuters.",
                        "touch_and_kinesthetics": "Cold leather folio corners biting her gloved palm.",
                        "smell": "Wet pavement, coal smoke, faint Savannah vervain on Katarina's coat.",
                        "taste": "Harsh station espresso.",
                    },
                    "triggered_memories": ["Signing her Beat 120 censure in Vienna trusting Katarina to win daylight parity."],
                    "emotions": {
                        "surface_emotion": "biting_aristocratic_impatience",
                        "hidden_underlying_emotion": "sharp_fear_that_gruber_outflanked_them_on_the_rhine",
                    },
                    "needs": ["Break Van Dijk's attachment on her 1919 Paris bank before Jan 19", "Force Weiss's 1791 Subrogation Deed into the open"],
                    "intentions": "Brief them brutally fast and march them straight to Veerhaven Inn and then Scheepvaartkwartier.",
                    "internal_monologue": "My Paris bank was free for ten days before Dutch wax slammed back down on my doors. Now Alois Gruber sends Konrad Weiss straight down the Rhine to weld a Vienna lock onto Rotterdam's vault. If Katarina plays polite Savannah saint in Willem's hall this afternoon, I lose everything.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watchful calm measuring both Celeste's genuine cornered temper and Rotterdam's winter streets.",
                    "whole_life_pressure": "Heavy leather valise strap pulling over his wool shoulder after fourteen hours of travel.",
                    "sensory_perceptions": {
                        "sight": "Celeste's flushed cheekbones under gray canopy light, wet Rotterdam tram cables.",
                        "hearing": "Sleet drumming on train roofs.",
                        "touch_and_kinesthetics": "Marcel's folding loupe and his Beat 1 watch warm inside his coat pocket.",
                        "smell": "North Sea cold, damp wool, coffee steam.",
                        "taste": "Dry plane water.",
                    },
                    "triggered_memories": ["Standing on wet brick outside Royal Street Notarial Club spotting Olivier Lemaire's fractured pride."],
                    "emotions": {
                        "surface_emotion": "dry_unflappable_composure",
                        "hidden_underlying_emotion": "protective_alertness_for_katarina",
                    },
                    "needs": ["Identify who holds the physical vault keys inside Scheepvaartkwartier", "Keep Celeste focused on the 2:05 PM sitting"],
                    "intentions": "Cut through Celeste's sniping and extract Hendrikus de Groot's exact role before 2:05 PM.",
                    "internal_monologue": "Celeste is furious because she actually has skin in the game this time, and she is right about one thing: Konrad Weiss did not ride down from Vienna just to pass notes. Hendrikus de Groot hates Austrians inside his vault. Remember that name at two o'clock.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_konrad_weiss",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Disciplined Viennese Ringstrasse pride executing Alois Gruber's exact two-stage Rotterdam plan.",
                    "whole_life_pressure": "Stiff train-cramp in his right knee from the overnight Rhine express.",
                    "sensory_perceptions": {
                        "sight": "Black-waxed Haus Bruckner 1791 Maritime Subrogation Deed resting beneath Scheepvaartkwartier lamps.",
                        "hearing": "Hendrikus de Groot's brass key ring clinking angrily down the stone corridor.",
                        "touch_and_kinesthetics": "Crisp Austrian vellum dry beneath gloved fingers.",
                        "smell": "Beeswax, damp oak, canal fog.",
                        "taste": "Strong black Viennese roast.",
                    },
                    "triggered_memories": ["Director Alois Gruber sealing the black-waxed pouch in Palais Bruckner three days ago."],
                    "emotions": {
                        "surface_emotion": "polished_viennese_frost",
                        "hidden_underlying_emotion": "contempt_for_dutch_archivist_territoriality",
                    },
                    "needs": ["Enter Vienna's 1791 Subrogation Deed onto Henrik Lindholm's Geneva wire at 2:05 PM"],
                    "intentions": "Trap Savannah between Rotterdam's 14-day escrow clock and Vienna's dual-key vault veto.",
                    "internal_monologue": "Let the Dutch vault keeper glare at my wax all morning. Once Henrik Lindholm certifies our 1791 Subrogation Deed on Geneva's wire at two o'clock, Katarina Petrova cannot lift that inner strongbox lid without answering to Vienna.",
                    "offscreen_activity": "Confirms live Geneva teleprinter routing inside Scheepvaartkwartier Admiralty Hall beside Willem van Dijk ahead of the 2:05 PM CET sitting.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_210_script},
        "player_handoff": {
            "active_dilemma": "Celeste confirms Alois Gruber's courier Konrad Weiss bolted a 1791 Vienna Co-Custody Rider onto Rotterdam's inner vault drawer ahead of Willem van Dijk's 2:05 PM CET live Geneva sitting.",
            "prompt": "How do you handle Celeste's temper and prepare for Willem van Dijk, Konrad Weiss, and Chief Vault Keeper Hendrikus de Groot at 2:05 PM?",
        },
    }

    # =========================================================================
    # BEAT 211: Scheepvaartkwartier Admiralty Hall - The Black Wax of the Rhine Express
    # =========================================================================
    move_211 = (
        "Advancing three hours and fifty-five minutes after dropping our bags at Veerhaven Canal Inn "
        "to Thursday afternoon at 2:05 PM CET (8:05 AM EST), I walk openly under my sole true legal "
        "name beside Gabriel and censured Celeste into Willem van Dijk's timber-and-slate "
        "Scheepvaartkwartier Maritime Chamber overlooking the gray Nieuwe Maas. Resting my Beat 59 "
        "scarred left palm calmly on the public oak rail as Senior Assessor Henrik Lindholm clicks "
        "live from Lake Geneva alongside Helena and Beatrice in Savannah, I invoke our reciprocal "
        "14-day compact demanding Van Dijk unbolt Rotterdam's Admiralty Vault for wet-ink "
        "Acquittance #NL-1791-09 while watching Vienna courier Konrad Weiss and Chief Vault Keeper "
        "Hendrikus de Groot closely."
    )

    beat_211_script = (
        "INT. ROTTERDAM SCHEEPVAARTKWARTIER ADMIRALTY HALL - AFTERNOON (THURSDAY, JAN 7, 2027 - 2:05 PM CET / 8:05 AM EST)\n\n"
        "High leaded glass frames gray Nieuwe Maas barges beneath oak maritime beams. Willem van "
        "Dijk stands immaculate behind green slate beside Vienna courier Konrad Weiss, forty in "
        "outward years with black-waxed Haus Bruckner ribbon, and Chief Vault Keeper Hendrikus de "
        "Groot, fifty-five in outward years with heavy brass Delfshaven vault keys and a tight, "
        "wary glare fixed on Weiss's leather pouch. "
        + sc(
            "W",
            "location",
            "rotterdam_admiralty_hall",
            50,
            {
                "atmosphere": "slate_cold_north_sea_admiralty_chamber_under_live_geneva_wire",
                "access_security": "open_reciprocal_inspection_venue_zero_mortals_compelled",
            },
            "Katarina, Gabriel, and Celeste entered Rotterdam's Scheepvaartkwartier Admiralty Hall under live Geneva witness",
        )
        + "\n\nVAN DIJK\n"
        "Welcome to Rotterdam, Katarina Petrova, Monsieur Gabriel, and Madame Celeste. Notice how "
        "cleanly North Sea reciprocity operates: zero Savannah bricks touched, zero mortal clerks "
        "bothered, and Senior Assessor Henrik Lindholm witnessing live from Lake Geneva beside "
        "Sovereign Eighth Peer Bouchard. "
        + sc(
            "M",
            "person_or_agent",
            "npc_willem_van_dijk",
            25,
            {
                "location": "rotterdam_admiralty_hall",
                "emotional": "icy_calculated_atlantic_masterstroke -> serene_procedural_checkmate",
                "knowledge_gained": "katarina_gabriel_and_celeste_appeared_jointly_in_rotterdam_invoking_vault_unbolting",
            },
            "Willem van Dijk welcomed Katarina and Gabriel smoothly before yielding the slate rail to Konrad Weiss",
        )
        + " I gladly honor our compact: Rotterdam unbolts its outer Admiralty Vault Monday morning "
        "at ten o'clock sharp. Only before we turn a single key, our Vienna co-signatory has a "
        "prior filing.\n\n"
        "Konrad Weiss glides one crisp black-waxed vellum deed straight under the Geneva camera "
        "lens, brushing Hendrikus de Groot's brass key chain aside with polite Viennese disdain. "
        + sc(
            "W",
            "object",
            "obj_1791_haus_bruckner_subrogation_deed",
            75,
            {
                "spatial_location": "rotterdam_admiralty_hall_slate_lectern",
                "physical_condition": "authentic_black_waxed_1791_haus_bruckner_maritime_subrogation_deed",
                "ownership_possession": "entered_onto_geneva_wire_by_vienna_courier_konrad_weiss",
            },
            "Konrad Weiss laid a genuine 1791 Haus Bruckner Maritime Subrogation Deed onto Rotterdam's lectern",
        )
        + "\n\nWEISS\n"
        "Konrad Weiss, diplomatic courier for Director Alois Gruber. Inspect this authentic March "
        "1791 Haus Bruckner Maritime Subrogation Deed, Assessor Lindholm. Because Vienna advanced "
        "hull credit for De Maas, wet-ink Delfshaven Acquittance NL-1791-09 was lawfully remanded "
        "into Rotterdam's Inner Dual-Lock Strongbox requiring BOTH Syndic van Dijk's brass key AND "
        "Vienna's countersignature to open! Until Savannah proves Clarisse Bouchard discharged De "
        "Maas free of Austrian subrogation, Vienna invokes Co-Custody Veto!\n\n"
        "DE GROOT\n"
        "Mind your Austrian elbows near my Delfshaven key ring, Herr Weiss! My vault books have "
        "stood straight since sixteen ninety-eight without Ringstrasse clerks leaning over my "
        "register! "
        + sc(
            "M",
            "person_or_agent",
            "npc_hendrikus_de_groot",
            25,
            {
                "location": "rotterdam_admiralty_hall",
                "age": 315,
                "role": "rotterdam_scheepvaartkwartier_chief_vault_keeper",
                "emotional": "prickly_dutch_archivist_pride -> bristling_territorial_indignation",
                "knowledge_gained": "konrad_weiss_invoked_vienna_subrogation_veto_over_his_delfshaven_strongbox",
            },
            "Hendrikus de Groot bristled visibly at Vienna courier Konrad Weiss overriding his Delfshaven vault register",
        )
        + " Still, Syndic van Dijk holds the chair, and if the 1791 subrogation ink stands genuine, "
        "my inner bolt stays shut until Monday.\n\n"
        "LINDHOLM (V.O.)\n"
        "Vienna's 1791 black wax appears facially authentic on camera, Katarina Petrova. Van Dijk "
        "must still open the outer Admiralty Vault Monday at ten sharp; however, unlocking the "
        "Inner Dual-Lock Strongbox requires you to produce independent primary Rotterdam proof "
        "showing Clarisse Bouchard settled De Maas directly free of Haus Bruckner!\n\n"
        "HELENA (V.O.)\n"
        "Check Camille's certified 1791 Delfshaven foundry rubbings right inside your satchel, "
        "Katarina! If De Maas docked at Historic Delfshaven in March 1791 to cast replacement "
        "ballast iron, Delfshaven's own public municipal port register will show whose guilders "
        "paid the iron foundry!\n\n"
        "CELESTE\n"
        "Brilliant, Helena; Historic Delfshaven's Maritime Museum Archive sits ten minutes west by "
        "tram and closes at six-fifteen. Let us leave Syndic van Dijk admiring his Austrian guests "
        "before the ink dries."
    )

    beat_211 = {
        "turn_metadata": {
            "beat_id": 211,
            "scene_title": "The Black Wax of the Rhine Express",
            "location_id": "rotterdam_admiralty_hall",
            "in_world_timestamp": "2027-01-07T13:05:00Z",
            "in_world_day_label": "Thursday, Jan 7, 2027 - 2:05 PM CET / 8:05 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 55 minutes",
            "calendar_check": "Advances monotonically +3h55m from Beat 210 (2027-01-07T09:10:00Z -> 2027-01-07T13:05:00Z, Thu Jan 7, 2:05 PM CET / 8:05 AM EST).",
            "why_cut_here": "Delivers the full Act I cliffhanger payoff as Konrad Weiss springs Haus Bruckner's 1791 Maritime Subrogation Deed on live Geneva wire, exposes Hendrikus de Groot's visible Dutch friction against Vienna, and launches the race to Historic Delfshaven's public museum before 6:15 PM.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Celeste want immediate unbolting of Rotterdam's Admiralty Vault under the Jan 5 compact; Van Dijk and Weiss want to seal the inner Delfshaven strongbox behind Vienna's 1791 Subrogation Veto until Jan 19 expires.",
                    "what_if_they_fail": "Acquittance #NL-1791-09 remains unreachable inside the inner strongbox on Monday morning, forfeiting Celeste's 1919 Paris bank and 22% of European Bi-River Endowment wires.",
                    "why_now": "Henrik Lindholm just ruled Vienna's subrogation wax facially valid, giving Savannah strictly until Monday Jan 11 at 10:00 AM CET to produce independent primary Rotterdam payment proof.",
                },
                "value_charge_flip": "reciprocal_leverage: + -> blocked_by_vienna_subrogation",
                "active_opposition_and_clock": "Monday Jan 11 10:00 AM CET vault opening (92 hours away); Historic Delfshaven Maritime Museum closes at 6:15 PM CET today; Jan 19 14-day bond ticking.",
                "someone_behaves_badly": "Konrad Weiss brushes aside Hendrikus de Groot's centuries-old Delfshaven key ring with casual Viennese arrogance, provoking a sharp public snap from Rotterdam's own vault keeper.",
            },
            "core_problem": "IS: Van Dijk honored the letter of Exception 1 by scheduling Monday's outer vault opening while letting Konrad Weiss padlock the inner strongbox under a genuine 1791 Haus Bruckner Subrogation Deed; SHOULD: Primary Delfshaven municipal records prove Clarisse paid De Maas free of Vienna.",
            "pressure_and_dilemma": "Katarina cannot compel any mortal Dutch curator at Delfshaven Museum without voiding Geneva's shield, yet she must crack a 236-year-old dual-key vault before Monday morning.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Konrad Weiss formally coupled Haus Bruckner's 1791 Maritime Subrogation Deed onto Rotterdam's 90-day North Sea audit docket.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Savannah home front holds Charleston's civil restitution track steady while Helena monitors Rotterdam live over Beatrice's wire.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Van Dijk complies with Exception 1 by setting outer vault inspection for Mon Jan 11 at 10:00 AM CET while Weiss's 1791 Subrogation Deed blocks the inner Delfshaven strongbox.",
                },
            ],
            "who_knows_what": {
                "npc_willem_van_dijk": {
                    "knows": [
                        "Henrik Lindholm upheld Vienna's 1791 Subrogation Deed as facially valid",
                        "Katarina, Gabriel, and Celeste are heading west toward Historic Delfshaven",
                    ],
                    "falsely_believes": ["Hendrikus de Groot's centuries of Admiralty loyalty will keep his inner strongbox key strictly under Van Dijk's thumb"],
                    "hides": ["The 1791 reverse endorsement on #NL-1791-09 naming sister ship De Schelde"],
                    "must_not_know": ["That Katarina will study De Groot's 1698 guild motto at Delfshaven Museum tonight"],
                },
                "npc_hendrikus_de_groot": {
                    "knows": [
                        "Konrad Weiss treated his Delfshaven vault key ring like a clerk's trinket in front of Geneva",
                        "Van Dijk scheduled Monday 10:00 AM CET outer vault opening",
                    ],
                    "falsely_believes": ["Savannah has zero independent Delfshaven foundry proof"],
                    "hides": ["Simmering 315-year-old Dutch resentment against Viennese bankers lecturing Rotterdam"],
                    "must_not_know": ["That Katarina just clocked his exact fault line against Weiss"],
                },
                "npc_helena": {
                    "knows": [
                        "Weiss entered a 1791 Haus Bruckner Subrogation Deed blocking Rotterdam's inner strongbox",
                        "Camille's 1791 Delfshaven ironwork rubbings may match Delfshaven's public harbor foundry register",
                    ],
                    "falsely_believes": ["Finding the public Delfshaven foundry payment entry alone will compel Weiss to drop his veto"],
                    "hides": ["Quickening pulse watching Katarina spot De Groot's fracture live on camera"],
                    "must_not_know": ["What Harriet Hollis is preparing to file in Charleston tomorrow morning"],
                },
            },
            "cause_and_effect": "Beat 210 warned that Konrad Weiss carried a 1791 Vienna Co-Custody Rider -> Because Katarina invoked her reciprocal vault inspection on live Geneva wire -> Weiss slams down Haus Bruckner's 1791 Subrogation Deed, sparking De Groot's visible Dutch pride clash and sending Katarina, Gabriel, and Celeste racing to Historic Delfshaven.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hendrikus_de_groot",
                    "obvious_cliche_reaction": "Stand silently in the corner like a faceless guard until needed later.",
                    "original_chosen_reaction": "Snap sharply at Konrad Weiss right in front of Henrik Lindholm's camera for brushing his 1698 Delfshaven key ring, then stubbornly uphold chamber protocol anyway.",
                    "new_light_reframe": "Establishes De Groot immediately as an autonomous, prickly three-century Dutch craftsman with a real institutional boundary.",
                    "voice_fingerprint_check": "Gruff 17th-century Dutch archivist speaking in registers, key rings, and disdain for Ringstrasse meddlers.",
                },
                {
                    "character_id": "npc_willem_van_dijk",
                    "obvious_cliche_reaction": "Gloatingly threaten Katarina or mock Gabriel's presence.",
                    "original_chosen_reaction": "Remain glacially courteous, proudly highlighting his spotless compliance with Exception 1 while letting Weiss spring the procedural padlock.",
                    "new_light_reframe": "Makes Van Dijk far scarier: an opponent who beats you with clean maritime procedure rather than brawls.",
                    "voice_fingerprint_check": "Severe Dutch patrician speaking in reciprocity, slate-cold courtesy, and statutory precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Predatory delight at spotting the exact crack between Hendrikus de Groot and Konrad Weiss, disciplined cleanly by Helena's open-cards oath.",
                    "whole_life_pressure": "Damp wool coat cooling in the drafty slate hall overlooking Nieuwe Maas.",
                    "sensory_perceptions": {
                        "sight": "Black Haus Bruckner wax beneath the Geneva camera, De Groot's heavy brass key ring, Weiss's dismissive cuff.",
                        "hearing": "Henrik Lindholm's crisp Bernese ruling echoing over harbor tug horns.",
                        "touch_and_kinesthetics": "Beat 59 scarred left palm resting flat on cold oak rail.",
                        "smell": "Wet North Sea fog, beeswax, old leather bindings.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Spotting the exact same pride fracture between Pieter De Vries and Sebastian Rochefort in Savannah."],
                    "emotions": {
                        "surface_emotion": "ice_clear_analytical_poise",
                        "hidden_underlying_emotion": "sharp_strategic_hunger_at_seeing_de_groots_tell",
                    },
                    "needs": ["Verify primary 1791 Delfshaven foundry records before 6:15 PM", "Keep every Dutch mortal 100% uncompelled"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watchful calm scanning both Weiss's wax and De Groot's bristling shoulders.",
                    "whole_life_pressure": "Stiff travel shoulders beneath charcoal wool.",
                    "sensory_perceptions": {
                        "sight": "De Groot's knuckles white on his brass key chain as Weiss steps past him.",
                        "hearing": "Helena's steady Savannah voice cutting clear over the transatlantic wire.",
                        "touch_and_kinesthetics": "Marcel's folding loupe solid inside his coat pocket.",
                        "smell": "Damp slate and canal mist.",
                        "taste": "Lingering dark coffee.",
                    },
                    "triggered_memories": ["Standing beside Katarina in Beat 153 watching Antwerp's notary resent his principal."],
                    "emotions": {
                        "surface_emotion": "steady_watchful_focus",
                        "hidden_underlying_emotion": "grim_satisfaction_that_delfshaven_holds_public_records",
                    },
                    "needs": ["Reach Historic Delfshaven before closing", "Keep Katarina anchored to open cards"],
                    "intentions": "Escort Katarina and Celeste straight west to Delfshaven Maritime Museum.",
                    "internal_monologue": "Weiss could not resist pushing De Groot's brass key ring out of the way on live camera. Three hundred years of Dutch bookkeeping pride just took a Viennese elbow to the ribs. First let us get the real municipal ink at Delfshaven before anybody talks about triggers.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Burning four-century Parisian indignation seeing Haus Bruckner black wax block her own 1791 Paris bank stub.",
                    "whole_life_pressure": "Paris bank clearing deadlines mounting by the hour.",
                    "sensory_perceptions": {
                        "sight": "Weiss's black wax gleaming under Geneva's lamp while her own folio stays closed.",
                        "hearing": "Lindholm's scrupulous refusal to bypass subrogation without primary Rotterdam proof.",
                        "touch_and_kinesthetics": "Gloved fingers tight around Paris Stub #NL-1791-09.",
                        "smell": "Cold slate and old wax.",
                        "taste": "Dry impatience.",
                    },
                    "triggered_memories": ["March 1791 in Paris counting twenty-two thousand guilders across her own oak table."],
                    "emotions": {
                        "surface_emotion": "razor_cold_contempt",
                        "hidden_underlying_emotion": "fierce_determination_to_crack_van_dijks_vault",
                    },
                    "needs": ["Match Paris Stub #NL-1791-09 against Delfshaven's public 1791 foundry register"],
                    "intentions": "Get Katarina and Gabriel onto the west tram before Delfshaven Museum locks its doors at 6:15 PM.",
                    "internal_monologue": "Alois Gruber really believes a black-waxed subrogation sheet overrides twenty-two thousand French guilders I cleared with my own ink in 1791. Fine. Let us pull Historic Delfshaven's municipal foundry register out into daylight before dusk.",
                },
                {
                    "character_id": "npc_willem_van_dijk",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four-century patrician discipline masking how tightly he balances Gruber's ambition against Rotterdam's autonomy.",
                    "whole_life_pressure": "Keeping De Groot calm after Weiss's tactless Viennese shove.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm gaze measuring De Groot rather than Weiss.",
                        "hearing": "Helena directing them straight toward Historic Delfshaven.",
                        "touch_and_kinesthetics": "Cold slate edge beneath gloved fingertips.",
                        "smell": "North Sea damp and sealing wax.",
                        "taste": "Faint bitter tea.",
                    },
                    "triggered_memories": ["Signing the 1791 reverse endorsement on Acquittance #NL-1791-09 beside Antwerp's factor."],
                    "emotions": {
                        "surface_emotion": "glacial_courteous_control",
                        "hidden_underlying_emotion": "wary_respect_for_savannahs_archival_speed",
                    },
                    "needs": ["Hold the inner strongbox sealed until Monday 10:00 AM CET", "Keep the 1602 VOC Seal ready if Katarina tests De Groot"],
                    "intentions": "Let them chase public Delfshaven foundry registers while tightening his own Monday contingency.",
                    "internal_monologue": "Sharp girl in Savannah, sending them straight to Historic Delfshaven's foundry rolls. Even if they prove Clarisse paid for the ballast iron, wait until they turn Acquittance NL-1791-09 over and read what sits inked on the reverse.",
                },
                {
                    "character_id": "npc_hendrikus_de_groot",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "315 years of strict Dutch ledger pride chafing raw under Austrian condescension.",
                    "whole_life_pressure": "Winter damp stiffening his left wrist as he carries three pounds of 17th-century brass keys.",
                    "sensory_perceptions": {
                        "sight": "Weiss's gloved cuff brushing his Delfshaven brass key chain.",
                        "hearing": "Lindholm's Swiss voice logging Vienna's veto.",
                        "touch_and_kinesthetics": "Heavy cold brass keys slapping against his wool thigh.",
                        "smell": "Vellum dust and Austrian sealing wax.",
                        "taste": "Sour indignation.",
                    },
                    "triggered_memories": ["Stamping the 1791 Delfshaven foundry receipt cleanly in March 1791 under 'Geen Penning Zonder Kwitantie'."],
                    "emotions": {
                        "surface_emotion": "gruff_obedient_stiffness",
                        "hidden_underlying_emotion": "hot_resentment_at_vienna_touching_his_vault",
                    },
                    "needs": ["Defend the honor of Rotterdam's Delfshaven registers", "Check the old Delfshaven tidal gauge alone tomorrow evening as always"],
                    "intentions": "Return to his vault ledger and stay clear of Weiss's insufferable Viennese perfume.",
                    "internal_monologue": "A hundred and eighty years old and that Austrian clerk pushes my Delfshaven keys aside like tavern spoons! I signed the 1791 Delfshaven ledger myself. Willem may play politics with Vienna, yet nobody smudges my ink.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_annelies_verhoeven",
                    "entity_type": "human",
                    "unconscious_effects": "Unsentimental Dutch curator focus, 100% uncompelled mortal.",
                    "whole_life_pressure": "Closing the Historic Delfshaven reading room at 6:15 PM in time to catch her daughter's Delft train.",
                    "sensory_perceptions": {
                        "sight": "1791 Delfshaven Harbor Ballast & Foundry Register resting under archival glass.",
                        "hearing": "Canal rain ticking on gabled brick windows.",
                        "touch_and_kinesthetics": "Cotton archival gloves neat beside her reading lamp.",
                        "smell": "Aged linen paper and warm radiator dust.",
                        "taste": "Black Dutch tea.",
                    },
                    "triggered_memories": ["Cataloguing 1791 Delfshaven iron foundry receipts twenty years ago."],
                    "emotions": {
                        "surface_emotion": "brisk_no_nonsense_rigor",
                        "hidden_underlying_emotion": "quiet_pride_in_delfshavens_maritime_craft",
                    },
                    "needs": ["Finish inventory before 6:15 PM closing"],
                    "intentions": "Check one final shelf before turning off the reading-room lamps.",
                    "internal_monologue": "Twenty minutes until the public lock turns, and if another tourist asks where the Pilgrim Fathers drank beer instead of reading actual ballast ledgers, I am shutting the latch five minutes early.",
                    "offscreen_activity": "Completes late-afternoon cataloging of the 1791 Delfshaven Harbor Ballast & Foundry Register inside Historic Delfshaven Maritime Museum.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_211_script},
        "player_handoff": {
            "active_dilemma": "Konrad Weiss slammed a facially authentic 1791 Haus Bruckner Maritime Subrogation Deed onto Rotterdam's lectern blocking the inner strongbox until Monday 10:00 AM CET unless you prove Clarisse settled De Maas directly free of Vienna.",
            "prompt": "How do you approach Historic Delfshaven's Maritime Museum Archive before closing at 6:15 PM CET without compelling a single Dutch citizen?",
        },
    }

    # =========================================================================
    # BEAT 212: Historic Delfshaven Maritime Museum - Ballast Iron and Delfshaven Ink
    # =========================================================================
    move_212 = (
        "Advancing three hours and thirty-five minutes to Thursday dusk at 5:40 PM CET inside the "
        "gabled brick reading room of Historic Delfshaven Maritime Museum thirty-five minutes "
        "before closing, I walk openly up to uncompelled Chief Curator Mevrouw Annelies Verhoeven "
        "under my true legal name with both hands resting calmly on the oak counter and zero "
        "eye-contact tricks. Setting Camille's certified 1791 'De Maas - Delfshaven 1791' foundry "
        "ironwork rubbings beside Celeste's authentic 1791 Paris Counterfoil Stub #NL-1791-09 on "
        "pure archival merit, I ask Verhoeven plainly whether Delfshaven's 1791 Harbor Ballast "
        "Register shows whose coin actually paid for De Maas's replacement ballast."
    )

    beat_212_script = (
        "INT. HISTORIC DELFSHAVEN MARITIME MUSEUM - READING ROOM - DUSK (THURSDAY, JAN 7, 2027 - 5:40 PM CET / 11:40 AM EST)\n\n"
        "Warm brass desk lamps glow against sleet-beaded canal windows. Uncompelled Curator Mevrouw "
        "Annelies Verhoeven, fifty-seven with silver-rimmed glasses and crisp wool cardigan, barely "
        "glances at Katarina's formal greeting before snapping her pencil down beside Camille's "
        "charcoal ironwork rubbing. "
        + sc(
            "M",
            "person_or_agent",
            "npc_annelies_verhoeven",
            25,
            {
                "location": "delfshaven_maritime_museum",
                "age": 57,
                "role": "mortal_curator_historic_delfshaven_maritime_museum_uncompelled",
                "compulsion_status": "strictly_uncompelled_mortal_historian",
                "emotional": "brisk_dutch_skepticism -> sharp_professional_astonishment",
                "knowledge_gained": "camille_new_orleans_ballast_rubbing_matches_delfshaven_1791_foundry_register",
            },
            "Uncompelled Curator Annelies Verhoeven inspected Camille's 1791 ironwork rubbing strictly on archival merit",
        )
        + "\n\nVERHOEVEN\n"
        "Thirty-five minutes until my reading room locks, ladies and gentleman, and I do not stay "
        "late for wealthy foreigners chasing colonial heirlooms. Wait one second. Stop talking and "
        "hold your hand clear of my lamp. That charcoal rubbing from Louisiana shows a four-notch "
        "Delfshaven crown punch beside the letters De Maas, 1791! Only one foundry on the Maas "
        "cast iron keel-ballast with that exact chisel bevel after the winter gale of 1790!\n\n"
        "She strides briskly to a locked oak map case, pulls out the thick vellum 1791 Delfshaven "
        "Harbor Ballast & Foundry Register, and lays page twelve flat beside Celeste's Paris stub. "
        + sc(
            "W",
            "object",
            "obj_1791_delfshaven_foundry_register",
            75,
            {
                "spatial_location": "delfshaven_maritime_museum_reading_table",
                "physical_condition": "authentic_1791_public_delfshaven_foundry_register_proving_paris_bank_settled_de_maas_free_of_vienna",
                "ownership_possession": "held_in_public_custody_by_uncompelled_curator_annelies_verhoeven",
            },
            "Mevrouw Verhoeven verified page twelve of Rotterdam's public 1791 Delfshaven Foundry Register proving Clarisse's Paris bank paid De Maas directly",
        )
        + "\n\nVERHOEVEN\n"
        "Read column three aloud with your own eyes! March fourteenth, 1791: East Indiaman De Maas "
        "refitted with eighteen tons of replacement Delfshaven ballast iron following November 1790 "
        "General Average jettison. Paid in full, twenty-two thousand Dutch guilders, drawn DIRECTLY "
        "on Paris Merchant Bank Counterfoil NL-1791-09 for Clarisse Bouchard! Zero Vienna bank "
        "drafts, zero Haus Bruckner subrogation! Whoever told you an Austrian house financed that "
        "refit is peddling archival nonsense!\n\n"
        "CELESTE\n"
        "Certified municipal ink from Rotterdam's own port museum! Mevrouw Verhoeven, will you "
        "attend Monday morning's ten o'clock Scheepvaartkwartier sitting as an independent public "
        "witness with a certified copy of page twelve? Zero favors, purely Dutch historical truth.\n\n"
        "VERHOEVEN\n"
        "Gladly! I despise private shipping syndicates rewriting Delfshaven history behind green "
        "wax! And look down at the tiny iron-gall keeper's tally beside the bottom margin before "
        "you pack your bag: 'Geen Penning Zonder Kwitantie, countersigned H. de Groot.' Funny "
        "coincidence, is it not? The Admiralty's current senior vault archivist carries that exact "
        "same name and stubborn motto, and every Friday evening at six-fifteen sharp he walks down "
        "to the empty old Delfshaven tidal quay alone to check the 1791 brass water gauge. Not a "
        "soul goes near that freezing brick after six.\n\n"
        "Gabriel slides Marcel's folding loupe smoothly over the 1791 motto ink, catching Katarina's "
        "eye cleanly with dry, unmistakable clarity. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "delfshaven_maritime_museum",
                "emotional": "steady_watchful_focus -> razor_alert_strategic_clarity",
                "knowledge_gained": "de_groot_walks_deserted_delfshaven_quay_alone_friday_615pm_and_lives_by_geen_penning_zonder_kwitantie",
            },
            "Gabriel absorbed both Verhoeven's public proof and Hendrikus de Groot's solitary Friday 6:15 PM Delfshaven routine",
        )
        + "\n\nGABRIEL\n"
        "Thank you, Mevrouw Verhoeven; we will see you Monday morning at ten sharp in broad "
        "daylight. Hear that bell, Katarina? Six-fifteen tomorrow evening on a deserted canal quay, "
        "a three-hundred-fifteen-year-old vault keeper who lives by 'No Penny Without Acquittance,' "
        "and Helena's open-cards Savannah wire waiting first at Veerhaven Inn."
    )

    beat_212 = {
        "turn_metadata": {
            "beat_id": 212,
            "scene_title": "Ballast Iron and Delfshaven Ink",
            "location_id": "delfshaven_maritime_museum",
            "in_world_timestamp": "2027-01-07T16:40:00Z",
            "in_world_day_label": "Thursday, Jan 7, 2027 - 5:40 PM CET / 11:40 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 35 minutes",
            "calendar_check": "Advances monotonically +3h35m from Beat 211 (2027-01-07T13:05:00Z -> 2027-01-07T16:40:00Z, Thu Jan 7, 5:40 PM CET). Strictly before museum closing at 6:15 PM CET.",
            "why_cut_here": "Pays off Camille's certified 1791 Delfshaven ironwork rubbings through 100% uncompelled Dutch scholarship, disproves Vienna's subrogation narrative on public municipal ink, and reveals Hendrikus de Groot's exact 1698 motto and solitary Friday 6:15 PM quay audit.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Celeste need independent Rotterdam primary proof that Clarisse's Paris bank settled De Maas free of Vienna; Annelies Verhoeven wants to close on time without entertaining rich amateurs.",
                    "what_if_they_fail": "They walk into Monday's Admiralty Vault sitting with zero Dutch primary evidence to challenge Weiss's 1791 Subrogation Deed.",
                    "why_now": "Historic Delfshaven Maritime Museum closes in 35 minutes.",
                },
                "value_charge_flip": "archival_isolation: - -> verified_dutch_daylight_proof",
                "active_opposition_and_clock": "Monday Jan 11 10:00 AM CET vault opening; Friday Jan 8 6:15 PM CET solitary Delfshaven tidal-gauge window; Jan 19 14-day bond.",
                "someone_behaves_badly": "Mevrouw Verhoeven snaps briskly at Katarina's polite opening before Camille's authentic four-notch ironwork bevel wins her pure scholarly respect.",
            },
            "core_problem": "IS: Public Dutch records now prove Clarisse paid 22,000 guilders directly free of Vienna, yet Van Dijk and Weiss still physically hold the locked Inner Dual-Lock Strongbox; SHOULD: Daylight craft plus surgical pressure on culpable immortal De Groot cracks the inner lock cleanly.",
            "pressure_and_dilemma": "Katarina must honor Helena's open-cards oath on tomorrow's Savannah wire before approaching De Groot, while keeping uncompelled Mevrouw Verhoeven 100% free and safe.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Public 1791 Delfshaven Foundry Register proves 22,000 guilders came straight from Clarisse's Paris bank, challenging Rotterdam's overarching 90-day salvage audit.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Savannah and Charleston continue daylight civil accounting with zero mortals compelled.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Uncompelled Curator Verhoeven agrees voluntarily to bring certified page twelve to Monday's live Geneva inspection; zero mortals touched.",
                },
            ],
            "who_knows_what": {
                "npc_annelies_verhoeven": {
                    "knows": [
                        "Camille's New Orleans iron rubbing matches Delfshaven's 1791 De Maas foundry register",
                        "22,000 guilders cleared directly from Paris Merchant Bank Stub #NL-1791-09 with zero Vienna subrogation",
                        "She is bringing a certified copy of page twelve to Scheepvaartkwartier Monday at 10:00 AM",
                    ],
                    "falsely_believes": ["The Admiralty archivist H. de Groot is merely a descendant carrying an ancestor's 1791 name and motto"],
                    "hides": ["Fierce historian's relish catching private shipping syndicates fudging Delfshaven records"],
                    "must_not_know": ["That De Groot, Van Dijk, Katarina, Gabriel, and Celeste are centuries-old immortals"],
                },
                "npc_celeste": {
                    "knows": [
                        "Delfshaven's public 1791 register corroborates her Paris Counterfoil Stub #NL-1791-09 down to the exact 22,000 guilders",
                        "Hendrikus de Groot walks Delfshaven's deserted tidal quay alone Fridays at 6:15 PM CET",
                    ],
                    "falsely_believes": ["Katarina will plant a rule on De Groot quietly without waiting for Savannah's wire"],
                    "hides": ["Relieved vindication seeing her 1791 Paris ink corroborated in public Dutch vellum"],
                    "must_not_know": ["That Gabriel and Katarina will insist on handing her and Helena the written Exception 2 off-switch first"],
                },
            },
            "cause_and_effect": "Beat 211 sent them racing west to Historic Delfshaven before 6:15 PM closing -> Because Camille's certified 1791 ironwork rubbing matched Delfshaven's unique four-notch crown punch -> Uncompelled Mevrouw Verhoeven proves Clarisse's Paris bank settled De Maas free of Vienna and unwittingly gives away Hendrikus de Groot's 1698 motto and solitary Friday 6:15 PM routine.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_annelies_verhoeven",
                    "obvious_cliche_reaction": "Immediately fawn over Katarina's charm and hand over rare manuscripts unasked.",
                    "original_chosen_reaction": "Dismiss Katarina's polite manners flatly until Camille's exact four-notch iron foundry rubbing hooks her scholarly pride.",
                    "new_light_reframe": "Rewards authentic craft (Camille's ironwork conservation) over empty charisma, keeping zero innocent mortals compelled.",
                    "voice_fingerprint_check": "Crisp, practical Dutch museum curator thinking in punch bevels, foundry columns, and closing hours.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Whisper excitedly about tricking De Groot right inside the museum.",
                    "original_chosen_reaction": "Verify the 1791 motto ink cleanly with Marcel's loupe and immediately remind Katarina of Helena's open-cards Savannah wire.",
                    "new_light_reframe": "Reinforces Gabriel's Beat 62 and Beat 201 role as Katarina's equal moral and tactical partner.",
                    "voice_fingerprint_check": "Quiet, grounded cadence linking Marcel's loupe, Delfshaven brick, and Savannah accountability.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet respect watching Camille's uncompelled ironwork craft open a locked Dutch cabinet faster than five centuries of velvet ever could.",
                    "whole_life_pressure": "Cold evening mist rolling off Delfshaven canal past her damp wool hem.",
                    "sensory_perceptions": {
                        "sight": "Page twelve of the 1791 Delfshaven Register glowing under brass lamp beside Paris Stub #NL-1791-09.",
                        "hearing": "Verhoeven's brisk Dutch heel clicks and distant canal bells.",
                        "touch_and_kinesthetics": "Hands resting openly flat on warm oak, Beat 59 palm scar dry and steady.",
                        "smell": "Aged rag vellum, radiator warmth, canal damp.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Dr. Margot Beauchamp matching Clarisse's 1790 chain lines on Whitaker Street in Beat 66."],
                    "emotions": {
                        "surface_emotion": "composed_daylight_vindication",
                        "hidden_underlying_emotion": "deep_satisfaction_winning_on_honest_craft",
                    },
                    "needs": ["Keep Mevrouw Verhoeven completely uncompelled", "Draft the open-cards off-switch for De Groot tonight before wiring Helena tomorrow"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_annelies_verhoeven",
                    "entity_type": "human",
                    "unconscious_effects": "100% uncompelled; pure scholarly irritation at private cartels falsifying Rotterdam maritime history.",
                    "whole_life_pressure": "Delft train leaving in fifty minutes to meet her daughter for dinner.",
                    "sensory_perceptions": {
                        "sight": "Camille's four-notch iron foundry stamp matching page twelve's 1791 entry.",
                        "hearing": "Rain drumming softly on gabled museum glass.",
                        "touch_and_kinesthetics": "Dry linen vellum crisp through cotton archival gloves.",
                        "smell": "Old calfskin and beeswax polish.",
                        "taste": "Faint Earl Grey.",
                    },
                    "triggered_memories": ["Fighting Rotterdam port developers in 2014 to preserve Historic Delfshaven's brick warehouses."],
                    "emotions": {
                        "surface_emotion": "tart_academic_satisfaction",
                        "hidden_underlying_emotion": "genuine_delight_at_new_orleans_matching_delfshaven",
                    },
                    "needs": ["Certify a clean copy of page twelve for Monday morning", "Catch her Delft train on time"],
                    "intentions": "Stamp the certified museum copy and show these three out cleanly before 6:15 PM.",
                    "internal_monologue": "An 1842 ironwork rubbing from New Orleans matching our 1791 Delfshaven crown punch down to the chisel bevel! And Willem van Dijk's private chamber tried telling Geneva an Austrian bank financed that ballast? I will gladly carry page twelve straight into Scheepvaartkwartier Monday morning.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries of Parisian banking honor finally smelling blood in the North Sea water.",
                    "whole_life_pressure": "Keeping her Beat 120 censure spotless while securing her 1919 Paris bank.",
                    "sensory_perceptions": {
                        "sight": "Her own 1791 Paris Counterfoil Stub #NL-1791-09 confirmed verbatim in Dutch municipal ink.",
                        "hearing": "Verhoeven naming De Groot's solitary Friday 6:15 PM quay habit.",
                        "touch_and_kinesthetics": "Warm leather folio relaxed slightly inside her glove.",
                        "smell": "Old Dutch vellum and wet brick.",
                        "taste": "Sharp triumph.",
                    },
                    "triggered_memories": ["Watching Katarina turn Matthias Keller's Bernese pride against Hofmann in Savannah."],
                    "emotions": {
                        "surface_emotion": "cool_glittering_vindication",
                        "hidden_underlying_emotion": "growing_respect_for_savannahs_archival_network",
                    },
                    "needs": ["Get Verhoeven's certified copy safely into Monday's docket", "Unlock De Groot's inner strongbox"],
                    "intentions": "Press Katarina back at Veerhaven Inn on how to play Hendrikus de Groot tomorrow evening.",
                    "internal_monologue": "Twenty-two thousand Dutch guilders, drawn directly on Paris Stub NL-1791-09, logged in Rotterdam's own museum! And Hendrikus de Groot walks a frozen quay completely alone tomorrow at six-fifteen. Let us see how long Katarina's precious Savannah parlor etiquette lasts once we reach Veerhaven.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Steady protective balance between tactical sharpness and keeping Katarina's hard-won daylight ethics intact.",
                    "whole_life_pressure": "Cold canal breeze cutting through his wool coat as dusk falls.",
                    "sensory_perceptions": {
                        "sight": "'Geen Penning Zonder Kwitantie' gleaming dark under Marcel's German-silver loupe.",
                        "hearing": "Celeste's crisp French heel tapping impatiently near the oak case.",
                        "touch_and_kinesthetics": "Warm brass desk lamp glowing against his knuckles.",
                        "smell": "Aged paper, beeswax, winter canal air.",
                        "taste": "Clean frost.",
                    },
                    "triggered_memories": ["Handing Camille the written Exception Two off-switch card in Beat 163 before Bayou St. John."],
                    "emotions": {
                        "surface_emotion": "calm_measured_alertness",
                        "hidden_underlying_emotion": "quiet_pride_watching_katarina_win_verhoeven_uncompelled",
                    },
                    "needs": ["Bring Katarina back to Veerhaven Inn for an honest evening", "Ensure open cards govern tomorrow's Delfshaven quay move"],
                    "intentions": "Thank Mevrouw Verhoeven cleanly and walk Katarina back to Veerhaven Canal Inn.",
                    "internal_monologue": "Not one trick on a Dutch curator, just Camille's ironwork and real ink. Tomorrow at six-fifteen De Groot walks that frozen quay alone, and before Katarina steps onto those cobbles, Helena, Celeste, and I hold the exact release words in ink.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_harriet_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "100% uncompelled; fierce Lowcountry dignity refusing easy closure while Bram Vermeer's 1986 marine fraud sits impounded.",
                    "whole_life_pressure": "Auditing three winter cargo surveys on King Street Wharf while reviewing Arthur Pendelton's stage-one escrow slip.",
                    "sensory_perceptions": {
                        "sight": "Arthur's $64,000 bank escrow confirmation lying beside her father's smoke-stained 1986 Tally Book.",
                        "hearing": "Charleston harbor gulls crying past King Street planks.",
                        "touch_and_kinesthetics": "Fountain pen steady against South Carolina civil-petition stationery.",
                        "smell": "Salt harbor wind and damp oak.",
                        "taste": "Strong black iced tea.",
                    },
                    "triggered_memories": ["Hauling charred rigging off King Street Wharf at nineteen while Vermeer pocketed $410,000 from Rotterdam."],
                    "emotions": {
                        "surface_emotion": "unbending_lowcountry_determination",
                        "hidden_underlying_emotion": "grudging_respect_that_katarina_paid_principal_without_strings",
                    },
                    "needs": ["Hold Rotterdam's Maas Exchange accountable for treble marine-fraud interest benefiting Charleston dockworkers"],
                    "intentions": "File her formal addendum with Commissioner Eleanor Rutledge first thing Friday morning.",
                    "internal_monologue": "Katarina Petrova's sixty-four thousand cleared escrow with zero hush clause attached, I will give her that much. That still does not let Rotterdam's Maas Exchange walk off East Bay Street keeping forty years of stolen interest on my daddy's back. Tomorrow morning Eleanor Rutledge gets my addendum.",
                    "offscreen_activity": "Drafts a formal civil addendum to Commissioner Eleanor Rutledge attaching Bram Vermeer's impounded Folio 19 marine-fraud penalty to a Charleston Dockworkers' Marine Safety Fund.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_212_script},
        "player_handoff": {
            "active_dilemma": "Uncompelled Curator Verhoeven matched Camille's 1791 ironwork rubbing to Delfshaven's public foundry register proving Clarisse paid 22,000 guilders free of Vienna, and revealed Chief Vault Keeper Hendrikus de Groot's 1698 motto and solitary Friday 6:15 PM quay walk.",
            "prompt": "How do you close Thursday night back at Veerhaven Canal Inn beside Gabriel before tomorrow's transatlantic wire to Savannah and Friday dusk on Delfshaven's quay?",
        },
    }

    return [
        (move_209, beat_209),
        (move_210, beat_210),
        (move_211, beat_211),
        (move_212, beat_212),
    ]


def _build_beats_213_to_216() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 213-216: Earned consenting adult night above Rotterdam's Veerhaven canal
    fading cleanly to Friday morning's dual alarm; live Savannah-New Orleans-Rotterdam wire
    covering Harriet Hollis's Charleston Marine Safety Fund addendum and Katarina's open-cards
    Exception Two handover; planting trg_s4_degroot_delfshaven_acquittance_echo strictly on
    culpable immortal Hendrikus de Groot on Delfshaven's deserted tidal quay; and Konrad
    Weiss's Saturday quay confrontation exposing Gruber's North Sea Appellate Seat play and
    aiming a warning at Frau Ingrid Steiner's Jan 10 Savannah arrival."""

    # =========================================================================
    # BEAT 213: Veerhaven Canal Inn Parlor - Canal Mist and Equal Ground
    # =========================================================================
    move_213 = (
        "Advancing five hours and five minutes to Thursday night at 10:45 PM CET inside our "
        "candlelit Veerhaven Canal Inn parlor overlooking frozen Nieuwe Maas barges after "
        "leaving Celeste to lock her Paris stub in the hotel safe, I lay our two legal Rotterdam "
        "boarding passes beside Gabriel's closed Beat 1 silver pocket watch and my clean draft "
        "of tomorrow's open-cards release phrase. Turning straight into Gabriel's unhurried arms "
        "on our first night together on European soil in over a century with zero border bars "
        "between us, I guide his warm palms beneath my silk collar as slow kisses trace jaw, "
        "neck, collarbone, and parted lips in quiet shared breath and equal parity, before fading "
        "cleanly to black straight into Friday morning at 8:15 AM CET as Celeste raps sharply "
        "on our corridor door beside steaming dark Dutch coffee."
    )

    beat_213_script = (
        "INT. VEERHAVEN CANAL INN PARLOR - ROTTERDAM - NIGHT (THURSDAY, JAN 7, 2027 - 10:45 PM CET)\n\n"
        "Canal light warms frosted glass beside Beat 1's silver watch and two boarding passes. "
        "Gabriel eases wool past Katarina's healed right forearm, cupping her face softly. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "rotterdam_veerhaven_inn_parlor",
                "emotional": "sharp_winter_rotterdam_focus -> deeply_anchored_european_parity",
            },
            "Katarina met Gabriel in unguarded consenting closeness on their first legal European night together in a century",
        )
        + "\n\nGABRIEL\n"
        "Listen to the harbor bells across that frozen canal, Katarina. One hundred years since "
        "either of us walked onto European stone without hiding behind a fake name or watching "
        "an Austrian border barrier slam between us. Tonight your boarding pass sits flat beside "
        "mine on oak, and Mevrouw Verhoeven unlocked Delfshaven on pure craft.\n"
        "Put Willem van Dijk and Konrad Weiss outside that latch until morning, love. Come flush "
        "into my reach while the candle burns warm over your shoulders. Let my mouth linger slow "
        "along your jaw and down the warm curve of your neck, kissing soft across the hollow "
        "above your collarbone while my hands glide warm down your waist, hips, and spine beneath "
        "dark silk. Easy over your knitted Beat One-Nineteen left ribs and your healed Bayou "
        "forearm; feel how steady your breath runs against my parted lips when every velvet wall "
        "is gone and both of us hold equal ground.\n\n"
        "Katarina rests her scarred palm over his silver rib line as slow kisses deepen in candlelight. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "rotterdam_veerhaven_inn_parlor",
                "emotional": "razor_alert_strategic_clarity -> unshielded_european_devotion",
            },
            "Gabriel shared unhurried consenting adult intimacy with Katarina on European soil free of his vacated Beat 23 bar",
        )
        + "\n\nGABRIEL\n"
        "No fire escapes on the Maas, Katarina Petrova. Stay warm right here in my hands until "
        "Dutch dawn hits the panes.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. VEERHAVEN CANAL INN PARLOR - ROTTERDAM - MORNING (FRIDAY, JAN 8, 2027 - 8:15 AM CET / 2:15 AM EST)\n\n"
        "Morning sun stripes two coffee mugs as Celeste enters slapping an overnight Geneva cable down.\n\n"
        "CELESTE\n"
        "Drink fast, both of you! At midnight Lake Geneva time, Director Alois Gruber wired "
        "Konrad Weiss formal authority to invoke Admiralty Statutory Forfeiture on Monday morning "
        "the instant Weiss's 1791 Subrogation Deed blocks the inner drawer! "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            25,
            {
                "location": "rotterdam_veerhaven_inn_parlor",
                "emotional": "cool_glittering_vindication -> urgent_dawn_resolve",
                "knowledge_gained": "gruber_authorized_weiss_to_invoke_admiralty_statutory_forfeiture_monday_morning",
            },
            "Celeste delivered Geneva's overnight alert warning of Gruber's Monday Admiralty Statutory Forfeiture move",
        )
        + " Worse still, Helena just texted from Bull Street: Harriet Hollis walked into "
        "Commissioner Rutledge's office at sunrise in Charleston and filed an unexpected civil "
        "addendum! Two-thirty Savannah bridge is booked, and six-fifteen tonight belongs to "
        "Hendrikus de Groot.\n\n"
        "GABRIEL\n"
        "Pour yourself a cup and breathe, Celeste. Gruber only rushes Statutory Forfeiture when "
        "he smells Rotterdam's ink shifting under his boots. At two-thirty we hear Harriet Hollis's "
        "exact Charleston filing straight from Arthur and Helena, put every word of our off-switch "
        "on Savannah's wire, and walk onto Delfshaven quay clean at dusk."
    )

    beat_213 = {
        "turn_metadata": {
            "beat_id": 213,
            "scene_title": "Canal Mist and Equal Ground",
            "location_id": "rotterdam_veerhaven_inn_parlor",
            "in_world_timestamp": "2027-01-08T07:15:00Z",
            "in_world_day_label": "Friday, Jan 8, 2027 - 8:15 AM CET / 2:15 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "14 hours 35 minutes",
            "calendar_check": "Advances monotonically +14h35m from Beat 212 (2027-01-07T16:40:00Z -> 2027-01-08T07:15:00Z, covering Thu Jan 7 10:45 PM CET night sequence -> FADE OUT/IN -> Fri Jan 8 8:15 AM CET). Day-of-week verified: Jan 8, 2027 is Friday.",
            "why_cut_here": "Pays off Katarina and Gabriel's first unmasked night together on European soil in a century (50% non-graphic soft-erotic adult prose / 50% crisp HBO fade-to-black), then snaps cleanly into Friday morning's dual crisis from Geneva and Charleston.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel claim one honest night of unmasked European parity; Celeste breaks dawn urgently because Alois Gruber escalated Monday's vault opening to Statutory Forfeiture while Harriet Hollis moves in Charleston.",
                    "what_if_they_fail": "Weiss springs Statutory Forfeiture on Monday morning before Acquittance #NL-1791-09 ever leaves the inner strongbox.",
                    "why_now": "Only 74 hours remain until Monday 10:00 AM CET, and De Groot's solitary Friday 6:15 PM Delfshaven walk happens tonight.",
                },
                "value_charge_flip": "earned_private_stillness: + -> compressed_two_continent_alarm",
                "active_opposition_and_clock": "Gruber's Monday Statutory Forfeiture authorization; Harriet Hollis's fresh Charleston addendum; 2:30 PM CET Savannah bridge; 6:15 PM CET Delfshaven quay.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Even one earned night of honest peace on European soil gets cut short by Gruber tightening Monday's noose and Charleston refusing easy closure; SHOULD: Partnership built in daylight absorbs shock without fracturing.",
            "pressure_and_dilemma": "Balancing Savannah's open-cards discipline and Charleston's uncompelled civil ledger against Celeste's urgent need to break Weiss's Monday Statutory Forfeiture trap.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Alois Gruber wired Konrad Weiss midnight authority to escalate Monday's subrogation veto into Admiralty Statutory Forfeiture.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Uncompelled Harriet Hollis filed a surprise civil addendum before Commissioner Eleanor Rutledge, reported ahead of today's 2:30 PM CET transatlantic bridge.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "11 days remain until Tue Jan 19, while Monday's 10:00 AM CET inspection now carries Statutory Forfeiture stakes.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Alois Gruber authorized Konrad Weiss to invoke Admiralty Statutory Forfeiture on Monday morning",
                        "Harriet Hollis filed a civil addendum in Charleston",
                        "Savannah's transatlantic wire opens at 2:30 PM CET",
                    ],
                    "falsely_believes": ["Harriet's Charleston addendum might be a challenge to Katarina's $64,000 valuation rather than targeting Rotterdam's Maas Exchange"],
                    "hides": ["Quiet, unshakeable steadiness waking beside Katarina in Europe with zero border bars"],
                    "must_not_know": ["That Harriet is actually targeting Bram Vermeer's impounded Folio 19 penalty for Charleston dockworkers"],
                },
                "npc_celeste": {
                    "knows": [
                        "Gruber wired Statutory Forfeiture authorization to Konrad Weiss overnight",
                        "Monday 10:00 AM CET is now make-or-break for her 1919 Paris bank",
                    ],
                    "falsely_believes": ["Katarina might cut corners tonight without telling Helena"],
                    "hides": ["Sharp respect seeing Katarina and Gabriel completely calm under a midnight escalation"],
                    "must_not_know": ["What specific Exception Two words Katarina drafted on the oak desk"],
                },
            },
            "cause_and_effect": "Beat 212 uncovered Delfshaven's public proof and De Groot's Friday 6:15 PM routine -> Because Katarina and Gabriel claim an honest unmasked night on European soil -> Morning breaks with Gruber's Statutory Forfeiture alert and Harriet Hollis's Charleston addendum driving them straight into Friday's Savannah wire.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Deliver melodramatic vows forgetting the specific history of his vacated Austrian bar and their matching scars.",
                    "original_chosen_reaction": "Ground their closeness in the exact physical markers of what they earned: two legal boarding passes on oak, Beat 59/119/182 scars, and zero fire escapes on the Maas.",
                    "new_light_reframe": "Makes adult intimacy an organic payoff of their multi-season arc rather than detached filler.",
                    "voice_fingerprint_check": "Warm, tactile Southern cadence anchoring physical closeness in earned parity.",
                },
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Wait politely downstairs until noon before sharing bad news.",
                    "original_chosen_reaction": "March straight through the morning door at 8:15 AM slapping Geneva's overnight cable beside the coffee mugs.",
                    "new_light_reframe": "Keeps Act II's pacing taut and unsentimental.",
                    "voice_fingerprint_check": "Crisp Parisian urgency with zero apology for breaking into breakfast.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep physical stillness replacing five centuries of flight tension, sharpening instantly back into strategic poise at Celeste's knock.",
                    "whole_life_pressure": "Morning canal chill seeping around leaded Dutch window frames.",
                    "sensory_perceptions": {
                        "sight": "Amber candlelight giving way to crisp pale Friday sun over coffee mugs and Geneva's printed cable.",
                        "hearing": "Canal bells at dusk, then Celeste's brisk heels on oak boards at 8:15 AM.",
                        "touch_and_kinesthetics": "Warm linen, Gabriel's steady hands along her jaw and collar, cool porcelain mug at dawn.",
                        "smell": "Beeswax, clean wool, dark Dutch roast coffee.",
                        "taste": "Bitter morning coffee.",
                    },
                    "triggered_memories": ["Waking beside Gabriel in Forsyth gallery in Beat 191 with zero clocks shouting."],
                    "emotions": {
                        "surface_emotion": "centered_morning_clarity",
                        "hidden_underlying_emotion": "deep_anchored_belonging",
                    },
                    "needs": ["Hear Helena and Arthur's exact Charleston report at 2:30 PM", "Place Exception Two cleanly into Gabriel's, Celeste's, and Helena's hands before 6:15 PM"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep contentment waking on European soil free of Beat 23's border bar, seamlessly shifting to protective focus.",
                    "whole_life_pressure": "Cold morning floorboards beneath wool socks while buttoning linen cuffs.",
                    "sensory_perceptions": {
                        "sight": "Two legal Rotterdam passes beside Beat 1's pocket watch, Celeste's overnight Geneva sheet.",
                        "hearing": "Celeste's crisp French urgency and Savannah's speaker chiming on standby.",
                        "touch_and_kinesthetics": "Warmth lingering on his palms, crisp linen collar.",
                        "smell": "Dark Dutch coffee and winter canal air.",
                        "taste": "Strong roasted coffee.",
                    },
                    "triggered_memories": ["Standing on King Street Wharf in 1986 believing Europe and Charleston would always keep them apart."],
                    "emotions": {
                        "surface_emotion": "calm_grounded_readiness",
                        "hidden_underlying_emotion": "quiet_unbreakable_devotion",
                    },
                    "needs": ["Lock open-cards terms before Delfshaven dusk", "Learn what Harriet Hollis filed in Charleston"],
                    "intentions": "Pour Celeste a cup without flinching and prep for the 2:30 PM Savannah bridge.",
                    "internal_monologue": "Gruber thinks Statutory Forfeiture rattles us by Monday morning. We already have Verhoeven's 1791 Delfshaven Register, and tonight we put every syllable of our off-switch on Helena's wire before stepping near that canal quay.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Acute vigilance guarding her restored 1919 Paris bank under her intact Beat 120 censure.",
                    "whole_life_pressure": "Paris bank trustees demanding a morning solvency briefing by noon CET.",
                    "sensory_perceptions": {
                        "sight": "Two steaming coffee mugs, two legal Rotterdam passes, Katarina's handwritten cream card on the desk.",
                        "hearing": "Canal barges thudding faintly against Veerhaven pilings.",
                        "touch_and_kinesthetics": "Printed Geneva cable crisp in her gloved hand.",
                        "smell": "Fresh Dutch coffee and beeswax.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Alois Gruber trying to seize her Paris bank on Geneva's floor in Beat 173."],
                    "emotions": {
                        "surface_emotion": "sharp_urgent_focus",
                        "hidden_underlying_emotion": "wry_grudging_admiration_for_katarinas_steadiness",
                    },
                    "needs": ["Coordinate Savannah's 2:30 PM call", "Crack Hendrikus de Groot's inner strongbox before Monday 10:00 AM"],
                    "intentions": "Brief Katarina and Gabriel on Statutory Forfeiture and lock tonight's Delfshaven plan.",
                    "internal_monologue": "Alois Gruber never waits politely for a fortnight to run out. Statutory Forfeiture Monday at ten unless that inner strongbox pops open in front of Henrik Lindholm. Good thing De Groot walks alone at six-fifteen tonight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_arthur_pendelton",
                    "entity_type": "human",
                    "unconscious_effects": "100% uncompelled; proud Georgia admiralty lawyer admiring Harriet Hollis's backbone.",
                    "whole_life_pressure": "Driving south back down Highway 17 into Savannah to meet Helena and Beatrice before the 8:30 AM EST transatlantic call.",
                    "sensory_perceptions": {
                        "sight": "Harriet Hollis's notarized Charleston Dockworkers' Marine Safety Fund petition clipped beside his escrow receipt.",
                        "hearing": "Highway 17 tires humming past Lowcountry pines.",
                        "touch_and_kinesthetics": "Steering wheel cool beneath leather driving gloves.",
                        "smell": "Car heater warmth and pine frost.",
                        "taste": "Black roadside coffee.",
                    },
                    "triggered_memories": ["Arguing admiralty law across from Commissioner Eleanor Rutledge ten years ago."],
                    "emotions": {
                        "surface_emotion": "brisk_admiring_precision",
                        "hidden_underlying_emotion": "deep_satisfaction_at_honest_daylight_restitution",
                    },
                    "needs": ["Brief Savannah and Rotterdam cleanly on Harriet Hollis's treble marine-fraud petition"],
                    "intentions": "Reach River Street Exchange ahead of the 8:30 AM EST / 2:30 PM CET live bridge.",
                    "internal_monologue": "Harriet Hollis took Katarina's sixty-four thousand straight into clean escrow without signing a fake smile, then aimed Bram Vermeer's impounded Rotterdam fraud straight into a dockworkers' safety fund. Eleanor Rutledge practically beamed behind her spectacles.",
                    "offscreen_activity": "Returns from Charleston to River Street Exchange carrying certified copies of Harriet Hollis's Marine Safety Fund addendum for Beatrice Moreau and Helena.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_213_script},
        "player_handoff": {
            "active_dilemma": "Alois Gruber authorized Konrad Weiss to invoke Admiralty Statutory Forfeiture Monday morning while Harriet Hollis just filed a surprise civil addendum in Charleston ahead of your 2:30 PM CET Savannah bridge.",
            "prompt": "How do you conduct the 2:30 PM CET transatlantic wire with Savannah and honor Helena's open-cards oath before facing Hendrikus de Groot tonight?",
        },
    }

    # =========================================================================
    # BEAT 214: Veerhaven Canal Inn Parlor - Two Harbors on One Wire
    # =========================================================================
    move_214 = (
        "Advancing six hours and fifteen minutes to Friday afternoon at 2:30 PM CET (8:30 AM EST / "
        "7:30 AM CST) inside our Veerhaven Canal Inn parlor beside Gabriel and censured Celeste, "
        "I switch the encrypted three-city speaker live to Sovereign Eighth Peer Helena, "
        "Magistrate Beatrice Moreau, uncompelled Arthur Pendelton, Lukas Steiner, and Dr. Margot "
        "Beauchamp in Savannah plus Dr. Camille Bouchard-Dupre in New Orleans. After hearing "
        "Arthur's full report on Harriet Hollis's Charleston addendum without a trace of "
        "resentment, I honor Beat 163's open-cards oath in full daylight: writing my exact "
        "Exception Two release phrase in crisp black ink, 'Delfshaven Foundry, March 1791, "
        "Twenty-Two Thousand Guilders,' reading every word aloud onto Helena's wire, and placing "
        "the card directly into Gabriel's and Celeste's custody ahead of 6:15 PM on Delfshaven quay."
    )

    beat_214_script = (
        "INT. VEERHAVEN CANAL INN PARLOR - ROTTERDAM - AFTERNOON (FRIDAY, JAN 8, 2027 - 2:30 PM CET / 8:30 AM EST / 7:30 AM CST)\n\n"
        "Pale winter sun crosses the oak table where Katarina finishes writing a neat black-ink "
        "cream card beside Paris Stub NL-1791-09 and Camille's Delfshaven rubbing. Across the "
        "live diplomatic speaker, Arthur Pendelton's clear Georgia voice rings steady from River "
        "Street Exchange.\n\n"
        "ARTHUR (V.O.)\n"
        "Zero panic on Charleston, Miss Katarina, and zero soft forgiveness either. Uncompelled "
        "Harriet Hollis accepted your sixty-four thousand dollars into clean civil escrow this "
        "morning and flatly refused to sign a private waiver. "
        + sc(
            "M",
            "person_or_agent",
            "npc_harriet_hollis",
            25,
            {
                "location": "charleston_harbor_exchange",
                "emotional": "grim_reluctant_acknowledgment -> fierce_unsentimental_civic_resolve",
                "knowledge_gained": "stage_one_64k_restitution_cleared_escrow_unconditionally",
            },
            "Uncompelled Harriet Hollis accepted Katarina's $64k principal without fake smiles and filed a treble marine-fraud petition against Rotterdam's Maas Exchange",
        )
        + " Instead, she petitioned Commissioner Eleanor Rutledge to attach Bram Vermeer's "
        "impounded Folio Nineteen marine-fraud penalty directly into a Charleston Dockworkers' "
        "Marine Safety Fund, demanding treble 1986 interest straight off Rotterdam's Maas Exchange! "
        "Rutledge kept our thirty-day Charleston docket open to tie straight into your Rotterdam "
        "verdict.\n\n"
        "CAMILLE (V.O.)\n"
        "God bless Harriet Hollis! She just turned Bram Vermeer's stolen four hundred ten "
        "thousand into a second hammer aimed right at Willem van Dijk's ribs from South Carolina! "
        "And I heard Mevrouw Verhoeven matched my grandfather's four-notch iron rubbing down to "
        "the chisel bevel in Delfshaven!\n\n"
        "HELENA (V.O.)\n"
        "Which brings us straight to six-fifteen tonight on Delfshaven quay, Katarina. Read every "
        "word of that cream card aloud onto my Savannah wire right now, and confirm Gabriel and "
        "Celeste hold physical custody before you step within half a mile of Hendrikus de Groot.\n\n"
        "Katarina slides the inked card cleanly between Gabriel and Celeste on the oak table. "
        + sc(
            "W",
            "object",
            "obj_degroot_offswitch_card",
            50,
            {
                "spatial_location": "gabriel_and_celeste_custody_veerhaven_inn",
                "physical_condition": "handwritten_exception_two_release_phrase_delfshaven_foundry_march_1791_twenty_two_thousand_guilders",
                "ownership_possession": "delivered_voluntarily_by_katarina_before_intercepting_hendrikus_de_groot",
            },
            "Katarina honored Helena's open-cards oath live across the Atlantic by handing Gabriel and Celeste the written Exception Two release card in advance",
        )
        + "\n\nCELESTE\n"
        "Honestly, Savannah's parchment etiquette makes Geneva look like a tavern brawl. Very "
        "well, Helena, I am reading Katarina's exact ink aloud into your microphone: 'Delfshaven "
        "Foundry, March 1791, Twenty-Two Thousand Guilders.' Tied directly to Camille's rubbing "
        "and my 1791 Paris stub, zero innocent Dutch mortals within four blocks, targeting solely "
        "a three-hundred-fifteen-year-old vault keeper who hides behind Van Dijk's wax. Happy?\n\n"
        "GABRIEL\n"
        "I am holding the canal footbridge myself, Helena; not a single Dutch mortal steps near "
        "that tidal gauge. And Beatrice, how is Whitaker Archive looking ahead of Sunday?\n\n"
        "BEATRICE (V.O.)\n"
        "Lukas and Margot already cleared three benches for Frau Ingrid Steiner's Sunday morning "
        "landing, Gabriel. Keep every card clean on that frozen quay tonight; Monday morning "
        "decides Paris and both rivers."
    )

    beat_214 = {
        "turn_metadata": {
            "beat_id": 214,
            "scene_title": "Two Harbors on One Wire",
            "location_id": "rotterdam_veerhaven_inn_parlor",
            "in_world_timestamp": "2027-01-08T13:30:00Z",
            "in_world_day_label": "Friday, Jan 8, 2027 - 2:30 PM CET / 8:30 AM EST / 7:30 AM CST",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 15 minutes",
            "calendar_check": "Advances monotonically +6h15m from Beat 213 (2027-01-08T07:15:00Z -> 2027-01-08T13:30:00Z, Fri Jan 8, 2:30 PM CET / 8:30 AM EST / 7:30 AM CST).",
            "why_cut_here": "Weaves Charleston's uncompelled Harriet Hollis restitution front cleanly into Rotterdam's stakes (zero easy forgiveness, pure civic grit!) and fulfills Katarina's Beat 163/201 open-cards oath across the Atlantic before planting De Groot's rule at dusk.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena demands live transatlantic verification of the Exception Two off-switch before Katarina steps onto Delfshaven quay; Celeste chafes at Savannah's strict transparency rules while Arthur links Charleston's docket straight back to Rotterdam.",
                    "what_if_they_fail": "Any unvetted trigger or accidental mortal contact breaks Geneva's shield and forfeits both Celeste's Paris bank and Charleston's goodwill.",
                    "why_now": "Hendrikus de Groot's solitary Friday 6:15 PM tidal-gauge walk is less than four hours away.",
                },
                "value_charge_flip": "atlantic_separation: - -> synchronized_three_city_leverage",
                "active_opposition_and_clock": "3h45m until Fri 6:15 PM CET Delfshaven quay; 2 days until Frau Ingrid Steiner lands Sun Jan 10; 11 days to Jan 19.",
                "someone_behaves_badly": "Celeste scoffs acidly on live transatlantic wire at Helena's Savannah open-cards etiquette before grudgingly reading the exact release words aloud.",
            },
            "core_problem": "IS: Harriet Hollis refuses neat private absolution and binds Rotterdam's 1986 fraud to Charleston's 30-day docket while Celeste resents Savannah's moral guardrails; SHOULD: Transparent open cards unite three cities without compelling a single innocent mortal.",
            "pressure_and_dilemma": "Handing Gabriel, Celeste, and Helena the exact Exception Two off-switch card upfront ensures Katarina cannot hold secret leverage over Hendrikus de Groot even if Monday morning turns chaotic.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Harriet Hollis's Charleston treble-interest addendum against Rotterdam's Maas Exchange adds fresh South Carolina legal weight against Van Dijk's 90-day audit.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Uncompelled Harriet Hollis accepted $64k principal without signing a private release and formally petitioned Commissioner Rutledge to route Bram Vermeer's impounded Folio 19 fraud penalty into a Charleston Dockworkers' Marine Safety Fund.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "All three allies verify Exception 2's zero-mortal-compulsion invariant ahead of tonight's 6:15 PM CET Delfshaven quay encounter with culpable immortal Hendrikus de Groot.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "Exact Exception Two release phrase: 'Delfshaven Foundry, March 1791, Twenty-Two Thousand Guilders'",
                        "Harriet Hollis took Katarina's $64k into clean escrow and filed a Marine Safety Fund treble-interest petition against Rotterdam's Maas Exchange",
                        "Frau Ingrid Steiner lands in Savannah in two days on Sunday Jan 10",
                    ],
                    "falsely_believes": ["Frau Ingrid Steiner's Vienna bookbindery trip is completely outside Alois Gruber's tactical radar"],
                    "hides": ["Quiet pride that Katarina kept the open-cards promise even with Celeste rolling her eyes beside her"],
                    "must_not_know": ["That Konrad Weiss plans to threaten Ingrid Steiner's 1922 Josefstadt guild ground-lease tomorrow"],
                },
                "npc_celeste": {
                    "knows": [
                        "She holds physical custody of the written Exception Two release card beside Gabriel",
                        "Harriet Hollis's Charleston Marine Safety Fund petition adds pressure onto Willem van Dijk",
                    ],
                    "falsely_believes": ["Monday's vault unbolting will cleanly extinguish Rotterdam's entire claim once Acquittance #NL-1791-09 hits camera"],
                    "hides": ["Grudging respect that Katarina refused to hide an off-switch even four thousand miles from Savannah"],
                    "must_not_know": ["That Acquittance #NL-1791-09 carries a reverse endorsement naming sister ship De Schelde"],
                },
            },
            "cause_and_effect": "Beat 213 delivered Gruber's Statutory Forfeiture warning and news of Harriet Hollis's filing -> Because Katarina opens the transatlantic wire cleanly instead of acting in secret -> Savannah and New Orleans align Harriet's treble-interest petition with Rotterdam while Gabriel, Celeste, and Helena lock Exception Two in ink ahead of 6:15 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Enthusiastically praise Helena's ethical open-cards protocol.",
                    "original_chosen_reaction": "Mock Savannah's parchment etiquette with razor Parisian sarcasm before reading the exact ink verbatim onto the wire anyway.",
                    "new_light_reframe": "Keeps Celeste authentic and spiky while showing she still obeys the compact's discipline.",
                    "voice_fingerprint_check": "Dry French irony contrasting Geneva brawls with Savannah ink.",
                },
                {
                    "character_id": "npc_arthur_pendelton",
                    "obvious_cliche_reaction": "Report that Harriet Hollis wept and forgave Katarina completely.",
                    "original_chosen_reaction": "Report with dry Lowcountry respect that Harriet refused any private waiver and aimed Vermeer's fraud straight into a dockworkers' safety fund.",
                    "new_light_reframe": "Honors Harriet Hollis's earned autonomy and makes Charleston's 30-day docket genuinely consequential.",
                    "voice_fingerprint_check": "Measured Georgia admiralty lawyer savoring sharp civic lawyering.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet relief hearing Harriet Hollis channel 1986's damage into something lasting for Charleston dockworkers rather than hollow vengeance.",
                    "whole_life_pressure": "Three hours and forty-five minutes until winter dusk hits Delfshaven's frozen brick.",
                    "sensory_perceptions": {
                        "sight": "Fresh black ink drying on the cream Exception Two card beside Paris Stub #NL-1791-09.",
                        "hearing": "Arthur's warm Southern baritone, Camille's delighted laugh, Celeste's dry Parisian scoff.",
                        "touch_and_kinesthetics": "Beat 59 palm scar resting easy beside the brass fountain pen.",
                        "smell": "Fountain ink, dark coffee, damp winter air.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Handing Helena the Charleston off-switch card at Battery Inn in Beat 201."],
                    "emotions": {
                        "surface_emotion": "steady_unflinching_clarity",
                        "hidden_underlying_emotion": "unsentimental_respect_for_harriet_hollis",
                    },
                    "needs": ["Keep zero innocent Dutch mortals anywhere near Delfshaven quay tonight", "Plant De Groot's guild-pride trigger cleanly at 6:15 PM"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Grounded focus checking canal footbridge sightlines on the Delfshaven map.",
                    "whole_life_pressure": "Keeping winter gloves dry and ready for a freezing hour standing watch over the canal.",
                    "sensory_perceptions": {
                        "sight": "Katarina's neat cursive on the cream Exception Two card tucked securely beside his Beat 1 watch.",
                        "hearing": "Beatrice confirming Lukas and Margot are ready for Ingrid Steiner Sunday.",
                        "touch_and_kinesthetics": "Card stock crisp against his fingertips.",
                        "smell": "Coffee and damp oak.",
                        "taste": "Faint espresso.",
                    },
                    "triggered_memories": ["Guarding Bram Vermeer's empty King Street Wharf stairs in Beat 202."],
                    "emotions": {
                        "surface_emotion": "calm_tactical_steadiness",
                        "hidden_underlying_emotion": "warm_pride_in_katarina_honoring_open_cards",
                    },
                    "needs": ["Ensure zero Dutch mortals walk within four blocks of Delfshaven tidal gauge tonight"],
                    "intentions": "Hold the Delfshaven footbridge tonight and carry Exception Two safely into Monday's vault.",
                    "internal_monologue": "Harriet Hollis refused fake forgiveness and turned Vermeer's stolen payout into a dockworkers' safety fund. That is real daylight justice. Now let us make sure not one Dutch citizen wanders onto Delfshaven quay tonight.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Parisian skepticism colliding with undeniable proof that Savannah's daylight network actually works.",
                    "whole_life_pressure": "Her 1919 Paris Merchant Bank clearing queue frozen until Monday morning.",
                    "sensory_perceptions": {
                        "sight": "Katarina's black-ink Exception Two card sitting openly next to her Paris stub.",
                        "hearing": "Helena's unyielding young voice holding Katarina accountable across an ocean.",
                        "touch_and_kinesthetics": "Warm wool sleeves, crisp cream card sliding into her leather folio.",
                        "smell": "Ink, coffee, cold mist.",
                        "taste": "Dry skepticism.",
                    },
                    "triggered_memories": ["Watching Katarina free Etienne Vasseur cleanly in New Orleans only for Vasseur to save them on Christmas Eve."],
                    "emotions": {
                        "surface_emotion": "tart_amused_impatience",
                        "hidden_underlying_emotion": "reluctant_trust_in_katarinas_method",
                    },
                    "needs": ["Prepare her Monday vault testimony with Paris Stub #NL-1791-09"],
                    "intentions": "Pocket the off-switch card cleanly and meet Mevrouw Verhoeven tomorrow to verify Monday's certified copy.",
                    "internal_monologue": "Four hundred twenty years and I am taking parchment compliance instructions from a twenty-six-year-old art restorer in Georgia. Worse yet, her irritating method keeps winning.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hendrikus_de_groot",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "315 years of spotless Dutch archival honor simmering quietly after Konrad Weiss inspected his inner strongbox locks a second time today.",
                    "whole_life_pressure": "Brine corrosion creeping up the 1791 Delfshaven brass tidal gauge before tonight's freeze.",
                    "sensory_perceptions": {
                        "sight": "Willem van Dijk locking the heavy gold 1602 VOC Seal beside Weiss's 1791 Co-Custody Warrant inside the chamber safe.",
                        "hearing": "Weiss's brisk Viennese boots retreating down the corridor.",
                        "touch_and_kinesthetics": "Brass oil can and heavy vault keys solid in his wool overcoat.",
                        "smell": "Machine oil, vellum dust, freezing canal fog.",
                        "taste": "Bitter Dutch coffee.",
                    },
                    "triggered_memories": ["Stamping page twelve of the 1791 Delfshaven Foundry Register by oil lamp in March 1791."],
                    "emotions": {
                        "surface_emotion": "stiff_professional_gloom",
                        "hidden_underlying_emotion": "wounded_pride_at_austrians_questioning_his_vault",
                    },
                    "needs": ["Oil the 1791 Delfshaven tidal gauge alone in peace at 6:15 PM"],
                    "intentions": "Walk out to the deserted Delfshaven tidal quay alone at dusk to clear his head.",
                    "internal_monologue": "Willem locks the 1602 VOC Charter Seal right beside an Austrian courier's warrant as if Rotterdam needs Vienna to guard our own iron! Six-fifteen on the old tidal quay, nobody breathing down my collar, just cold Maas water and honest brass.",
                    "offscreen_activity": "Finishes his Friday vault log at Scheepvaartkwartier and walks alone toward the deserted Historic Delfshaven old tidal quay carrying his brass gauge key.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_214_script},
        "player_handoff": {
            "active_dilemma": "Harriet Hollis's Charleston Marine Safety Fund addendum raises the stakes on Rotterdam, and Gabriel, Celeste, and Helena now hold your written Exception Two off-switch card ahead of 6:15 PM CET.",
            "prompt": "How do you intercept culpable immortal Chief Vault Keeper Hendrikus de Groot strictly alone on Delfshaven's deserted old tidal quay at 6:15 PM CET?",
        },
    }

    # =========================================================================
    # BEAT 215: Deserted Delfshaven Old Tidal Quay - No Penny Without Acquittance
    # =========================================================================
    move_215 = (
        "Advancing three hours and forty-five minutes to Friday dusk at 6:15 PM CET along the "
        "fog-wrapped, completely deserted brick pier of Historic Delfshaven's old tidal quay while "
        "Gabriel secures the canal footbridge guaranteeing zero Dutch mortals within four blocks, "
        "I step openly into the amber oil-lamp pool under my sole true legal name, Katarina "
        "Petrova, beside culpable 315-year-old Admiralty Chief Vault Keeper Hendrikus de Groot. "
        "Invoking his authentic 1698 Delfshaven motto, 'Geen Penning Zonder Kwitantie,' I hold "
        "three calm seconds of eye contact and plant trg_s4_degroot_delfshaven_acquittance_echo "
        "cleanly onto his fierce Dutch bookkeeping honor: the instant Willem van Dijk and Konrad "
        "Weiss open the outer Admiralty Vault Monday morning and claim Vienna's 1791 Subrogation "
        "Deed blocks the inner strongbox, De Groot's archival honor compels him to unbolt the "
        "inner Delfshaven strongbox himself and lay wet-ink Acquittance #NL-1791-09 directly under "
        "Henrik Lindholm's live Geneva camera, suspending immediately under Exception One if "
        "Willem van Dijk invokes Rotterdam's 1602 VOC Admiralty Chamber Charter Seal paired with "
        "Konrad Weiss's authentic wet-ink 1791 Vienna-Rotterdam Co-Custody Warrant, and dissolving "
        "permanently to zero under Exception Two the instant Gabriel and Celeste place Camille's "
        "certified 1791 Delfshaven rubbing beside Paris Counterfoil Stub #NL-1791-09 and speak "
        "'Delfshaven Foundry, March 1791, Twenty-Two Thousand Guilders' aloud."
    )

    beat_215_script = (
        "EXT. HISTORIC DELFSHAVEN OLD TIDAL QUAY - ROTTERDAM - DUSK (FRIDAY, JAN 8, 2027 - 6:15 PM CET / 12:15 PM EST)\n\n"
        "Thick Maas fog blankets empty seventeenth-century brick beneath one amber quay lantern. "
        "Hendrikus de Groot freezes beside the brass 1791 tidal gauge, oil can poised mid-air as "
        "Katarina's calm, level gaze holds his across three unbroken seconds. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s4_degroot_delfshaven_acquittance_echo",
            75,
            {
                "name": "De Groot Delfshaven 1698 Acquittance Echo (Culpable Immortal Only)",
                "activation_status": "active",
                "cooldown_or_timer_hours": 72.0,
                "intensity_level": "dutch_1698_bookkeeper_honor_against_vienna_subrogation",
                "targets": ["npc_hendrikus_de_groot"],
                "condition": "When Willem van Dijk and Konrad Weiss open Rotterdam's outer Admiralty Vault Monday morning and invoke Vienna's 1791 Subrogation Deed to block the inner strongbox, Hendrikus de Groot's fierce 1698 Dutch archivist honor ('Geen Penning Zonder Kwitantie') compels him to unbolt the inner Delfshaven strongbox himself and lay wet-ink Delfshaven Acquittance #NL-1791-09 directly beneath Henrik Lindholm's live Geneva camera.",
                "exceptions": [
                    "Exception 1: Suspends immediately if Willem van Dijk invokes Rotterdam's 1602 VOC Admiralty Chamber Charter Seal paired with Konrad Weiss's authentic wet-ink 1791 Vienna-Rotterdam Co-Custody Warrant in De Groot's sightline.",
                    "Exception 2: Dissolves cleanly to expired with zero residue the instant Gabriel and Celeste lay Camille's certified 1791 Delfshaven ironwork rubbing beside Paris Counterfoil Stub #NL-1791-09 and speak 'Delfshaven Foundry, March 1791, Twenty-Two Thousand Guilders' aloud.",
                ],
                "hard_invariants": [
                    "Zero innocent mortals compelled anywhere in Rotterdam, Savannah, Charleston, or New Orleans",
                    "Written Exception Two off-switch card handed to Gabriel, Celeste, and Helena in advance",
                ],
            },
            "Katarina planted trg_s4_degroot_delfshaven_acquittance_echo strictly on culpable 315-year-old immortal Hendrikus de Groot on deserted Delfshaven quay",
            trigger_id="trg_s4_degroot_delfshaven_acquittance_echo",
            targets=["npc_hendrikus_de_groot"],
        )
        + "\n\nDE GROOT\n"
        "You actually dug up my 1698 register motto in Rotterdam fog, Mevrouw Petrova? 'Geen "
        "Penning Zonder Kwitantie.' No penny without acquittance. Three hundred fifteen years "
        "keeping Delfshaven books spotless, and yesterday afternoon that Austrian courier Konrad "
        "Weiss brushed my brass key ring aside in front of Lake Geneva like I was an apprentice "
        "sweeping coal ash! "
        + sc(
            "M",
            "person_or_agent",
            "npc_hendrikus_de_groot",
            50,
            {
                "location": "delfshaven_old_tidal_quay",
                "emotional": "bristling_territorial_indignation -> fierce_wounded_archivist_pride",
                "knowledge_gained": "katarina_petrova_cited_his_1698_delfshaven_motto_face_to_face",
                "psychological_defense": "compelled_delfshaven_acquittance_echo_with_clean_offswitch_pride_intact",
            },
            "Hendrikus de Groot absorbed the Delfshaven Acquittance Echo cleanly through his own 1698 Dutch bookkeeping pride",
        )
        + "\nDo not flatter yourself thinking I owe Georgia or Paris one single favor Monday morning! "
        "I serve Rotterdam's Admiralty, not Savannah. Yet if Willem van Dijk and that Vienna "
        "courier try keeping wet-ink Acquittance NL-1791-09 buried behind Haus Bruckner black wax "
        "while claiming twenty-two thousand guilders went unpaid, no Austrian tells Hendrikus de "
        "Groot to falsify a paid ledger! I will turn my own brass key in that inner strongbox "
        "under Henrik Lindholm's lens myself!\n\n"
        "De Groot wipes his brass oil can briskly with an oily rag, squinting at Katarina with "
        "shrewd, unsoftened Dutch realism.\n\n"
        "DE GROOT\n"
        "Mind you, I am a sworn Rotterdam keeper, not a rebel. Should Syndic van Dijk lay our "
        "gold 1602 VOC Admiralty Chamber Charter Seal beside Konrad Weiss's authentic wet-ink 1791 "
        "Vienna-Rotterdam Co-Custody Warrant straight across my ledger rail, Admiralty Charter "
        "priority locks my wrist on the spot and that iron drawer slams shut! And do not smile "
        "into the fog, Mevrouw: Willem already locked both of those exact pieces inside our "
        "chamber safe two hours ago. Now get off my tidal brick before you slip into the Maas.\n\n"
        "De Groot strides briskly away into swirling harbor fog. Ten seconds later Gabriel steps "
        "smoothly off the empty brick footbridge beside Katarina, wool collar lifted against "
        "freezing spray.\n\n"
        "GABRIEL\n"
        "Zero mortals within four blocks, three clean seconds on a three-hundred-fifteen-year-old "
        "Admiralty shark, and he just confirmed Van Dijk already loaded the 1602 VOC Seal beside "
        "Weiss's warrant for Exception One. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "delfshaven_old_tidal_quay",
                "emotional": "calm_tactical_steadiness -> razor_clear_monday_preparation",
                "knowledge_gained": "van_dijk_locked_1602_voc_seal_and_1791_warrant_in_chamber_safe_for_monday",
            },
            "Gabriel logged Van Dijk's exact Exception One counter-pieces while confirming zero Dutch mortals came near the quay",
        )
        + " Come on back to Veerhaven Inn; tomorrow we verify Mevrouw Verhoeven's certified "
        "foundry sheet and make sure Exception Two beats Willem's 1602 seal to the punch."
    )

    beat_215 = {
        "turn_metadata": {
            "beat_id": 215,
            "scene_title": "No Penny Without Acquittance",
            "location_id": "delfshaven_old_tidal_quay",
            "in_world_timestamp": "2027-01-08T17:15:00Z",
            "in_world_day_label": "Friday, Jan 8, 2027 - 6:15 PM CET / 12:15 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 45 minutes",
            "calendar_check": "Advances monotonically +3h45m from Beat 214 (2027-01-08T13:30:00Z -> 2027-01-08T17:15:00Z, Fri Jan 8, 6:15 PM CET / 12:15 PM EST).",
            "why_cut_here": "Plants Act II's surgical gothic compulsion rule (trg_s4_degroot_delfshaven_acquittance_echo) strictly on culpable 315-year-old immortal Hendrikus de Groot with zero innocent mortals within four blocks, preserving his full Dutch wit and revealing Van Dijk's exact Exception One counter-pieces.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants a reliable internal wedge inside Rotterdam's locked strongbox for Monday morning without touching any innocent Dutch mortal; De Groot wants his 1698 Delfshaven bookkeeping honor respected while remaining loyal to Rotterdam's 1602 Charter.",
                    "what_if_they_fail": "Weiss's 1791 Subrogation Veto keeps Acquittance #NL-1791-09 locked behind iron Monday morning and triggers Admiralty Statutory Forfeiture.",
                    "why_now": "Friday 6:15 PM CET is De Groot's sole weekly hour alone on Delfshaven's deserted tidal quay.",
                },
                "value_charge_flip": "inner_vault_deadlock: - -> armed_dual_edge_collision",
                "active_opposition_and_clock": "trg_s4_degroot_delfshaven_acquittance_echo (72h clock targeting Mon Jan 11 10:00 AM CET); Van Dijk already staged his 1602 VOC Seal + Weiss's 1791 Warrant for Exception One.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: De Groot's Dutch honor is now primed to expose Acquittance #NL-1791-09 Monday morning, yet Van Dijk ALREADY anticipated a vault breach and staged Rotterdam's 1602 VOC Seal beside Weiss's warrant; SHOULD: Public municipal proof plus Exception Two must carry the day once the drawer opens.",
            "pressure_and_dilemma": "Katarina leaves De Groot's critical intelligence 100% sharp so he still warns her bluntly about Van Dijk's 1602 VOC Seal, raising Monday's stakes into a live split-second collision.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Overarching 90-day North Sea salvage audit awaits Monday morning's live Geneva vault inspection.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Charleston civil docket remains spotless with zero mortals touched.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Exception 2 strictly honored: zero innocent Dutch mortals within four blocks, only culpable 315-year-old Admiralty immortal targeted.",
                },
                {
                    "trigger_id": "trg_s4_degroot_delfshaven_acquittance_echo",
                    "status": "firing",
                    "targets": ["npc_hendrikus_de_groot"],
                    "interaction_or_collision": "Newly planted on culpable immortal Hendrikus de Groot (72h window to Mon Jan 11 10:00 AM CET) with written Exception Two card already held by Gabriel, Celeste, and verified by Helena.",
                },
            ],
            "who_knows_what": {
                "npc_hendrikus_de_groot": {
                    "knows": [
                        "Katarina Petrova knows his 1698 Delfshaven motto 'Geen Penning Zonder Kwitantie'",
                        "Willem van Dijk locked the 1602 VOC Seal beside Konrad Weiss's 1791 Co-Custody Warrant in the chamber safe two hours ago",
                    ],
                    "falsely_believes": ["His sudden fierce determination to expose Acquittance #NL-1791-09 if Weiss abuses Vienna wax is purely his own wounded Dutch archivist pride"],
                    "hides": ["Quiet dread about what sits written on the reverse side of Acquittance #NL-1791-09"],
                    "must_not_know": ["That Katarina just planted trg_s4_degroot_delfshaven_acquittance_echo on him"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Zero innocent Dutch mortals came within four blocks of Delfshaven tidal quay",
                        "Van Dijk already locked the 1602 VOC Charter Seal beside Weiss's 1791 Warrant for Exception One",
                    ],
                    "falsely_believes": ["Once Exception Two clears De Groot on Monday and Acquittance #NL-1791-09 hits camera, Van Dijk has no fallback weapon left"],
                    "hides": ["Sharp respect for De Groot's unsentimental Dutch grit even while targeted"],
                    "must_not_know": ["That Konrad Weiss is preparing to confront them tomorrow over Frau Ingrid Steiner's Josefstadt bookbindery"],
                },
            },
            "cause_and_effect": "Beat 214 locked the written Exception Two release card in Gabriel's, Celeste's, and Helena's custody -> Because Gabriel held the canal bridge free of mortals at 6:15 PM -> Katarina cleanly plants trg_s4_degroot_delfshaven_acquittance_echo on culpable immortal De Groot and learns Van Dijk already staged the 1602 VOC Seal for Exception One.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hendrikus_de_groot",
                    "obvious_cliche_reaction": "Turn glassy-eyed and promise meekly to hand over his vault keys right away.",
                    "original_chosen_reaction": "Stay gruff, shrewd, and fiercely loyal to Rotterdam's 1602 Charter while tipping off Van Dijk's exact chamber-safe pieces and kicking Katarina off his wet brick.",
                    "new_light_reframe": "Preserves De Groot's razor intelligence and pride so Monday's collision feels earned and genuinely dangerous.",
                    "voice_fingerprint_check": "Gruff 17th-century Dutch craftsman speaking in oil cans, wet Maas brick, and strict charter priority.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Celebrate prematurely that Monday's vault is already won.",
                    "original_chosen_reaction": "Immediately log Van Dijk's Exception One counter-pieces and focus straight on coordinating Verhoeven's public daylight proof.",
                    "new_light_reframe": "Maintains high strategic rigor across the partnership.",
                    "voice_fingerprint_check": "Terse, grounded operational readout in freezing river spray.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Surgical precision restrained cleanly by open-cards discipline; zero appetite for enslaving minds beyond one accountable collision.",
                    "whole_life_pressure": "Freezing Maas spray misting her dark wool coat and newly healed forearm scar.",
                    "sensory_perceptions": {
                        "sight": "Amber lantern glow on wet red brick, De Groot's brass oil can and heavy key ring.",
                        "hearing": "Canal water slapping stone pilings and distant tug horns.",
                        "touch_and_kinesthetics": "Gloved fingers calm at her sides, cold brick solid under leather heels.",
                        "smell": "River brine, machine oil, winter fog.",
                        "taste": "Cold salt mist.",
                    },
                    "triggered_memories": ["Facing Bram Vermeer under King Street fog in Beat 202 with Gabriel guarding the stairs."],
                    "emotions": {
                        "surface_emotion": "ice_calm_surgical_precision",
                        "hidden_underlying_emotion": "wary_respect_for_van_dijks_anticipation",
                    },
                    "needs": ["Prepare Verhoeven's certified foundry sheet for Monday", "Stay alert for Vienna's next move over the weekend"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hendrikus_de_groot",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "trg_s4_degroot_delfshaven_acquittance_echo newly seated inside his authentic 1698 Delfshaven bookkeeping honor.",
                    "whole_life_pressure": "Stiff cold knuckles aching on his brass oil can in January fog.",
                    "sensory_perceptions": {
                        "sight": "Katarina's steady eyes beneath amber quay light.",
                        "hearing": "Low river tide washing against 1791 iron gauge markings.",
                        "touch_and_kinesthetics": "Oily rag damp in his hand, heavy brass vault keys knocking against his knee.",
                        "smell": "Oil, wet brick, Maas fog.",
                        "taste": "Cold air.",
                    },
                    "triggered_memories": ["Konrad Weiss brushing his Delfshaven key ring aside on live camera yesterday."],
                    "emotions": {
                        "surface_emotion": "gruff_wounded_dutch_pride",
                        "hidden_underlying_emotion": "stubborn_determination_to_keep_delfshaven_ledgers_honest",
                    },
                    "needs": ["Finish oiling the gauge and return warm to Scheepvaartkwartier"],
                    "intentions": "Dismiss Katarina off his brick and prepare for Monday's 10:00 AM vault opening.",
                    "internal_monologue": "No penny without acquittance! Three centuries I kept my register clean, and if that Viennese popinjay thinks black wax buries a paid Delfshaven receipt, he has another thing coming Monday morning. Short of Willem's 1602 VOC Seal, nobody locks my inner drawer.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Tactical vigilance scanning every fogged alleyway along the Delfshaven canal.",
                    "whole_life_pressure": "Cold river breeze numbing his ears through wool.",
                    "sensory_perceptions": {
                        "sight": "Empty cobblestone footbridge, De Groot's coat disappearing into yellow mist.",
                        "hearing": "De Groot's footsteps fading across wet brick.",
                        "touch_and_kinesthetics": "Exception Two cream card dry inside his breast pocket beside Beat 1's watch.",
                        "smell": "Canal brine and wet wool.",
                        "taste": "Cold mist.",
                    },
                    "triggered_memories": ["Waiting outside Bayou St. John cotton loft in Beat 166."],
                    "emotions": {
                        "surface_emotion": "quiet_watchful_readiness",
                        "hidden_underlying_emotion": "solid_confidence_facing_monday_beside_katarina",
                    },
                    "needs": ["Get Katarina out of the freezing river fog", "Verify tomorrow's museum copy with Celeste"],
                    "intentions": "Walk Katarina back to Veerhaven Inn and map Monday's Exception One counter.",
                    "internal_monologue": "Not a single mortal soul on four blocks, and De Groot walked straight away tipping Van Dijk's exact Exception One seal. Now let us get out of this fog before Celeste wears a hole in the inn rug.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_konrad_weiss",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Disciplined Viennese ruthlessness executing Alois Gruber's secondary psychological pressure tactic.",
                    "whole_life_pressure": "Waiting on Vienna Chancery's overnight cadastral pull on Josefstadter Strasse.",
                    "sensory_perceptions": {
                        "sight": "Fresh Vienna municipal land-registry fax dated 1922 sliding out of Scheepvaartkwartier's teleprinter.",
                        "hearing": "Distant Rotterdam harbor bells.",
                        "touch_and_kinesthetics": "Crisp fax paper warm off the roller.",
                        "smell": "Thermal paper and dark ink.",
                        "taste": "Dry Austrian Riesling.",
                    },
                    "triggered_memories": ["Director Alois Gruber instructing him to rattle Katarina's Savannah circle before Monday's bell."],
                    "emotions": {
                        "surface_emotion": "cool_calculating_poise",
                        "hidden_underlying_emotion": "dry_amusement_testing_katarinas_nerve",
                    },
                    "needs": ["Intercept Katarina and Gabriel publicly along Scheepvaartkwartier quay tomorrow afternoon"],
                    "intentions": "Test whether threatening Lukas Steiner's mother ahead of Sunday's Savannah landing forces Katarina into a reckless mistake.",
                    "internal_monologue": "Frau Ingrid Steiner boards her Georgia plane in twenty-four hours. Let us see how composed Katarina Petrova stays tomorrow afternoon when she hears Haus Bruckner took a polite interest in Josefstadter Strasse's 1922 guild ground-lease.",
                    "offscreen_activity": "Receives Vienna's 1922 Josefstadt guild ground-lease dossier from Haus Bruckner's chancery and maps a public daylight encounter along Scheepvaartkwartier quay for Saturday afternoon.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_215_script},
        "player_handoff": {
            "active_dilemma": "trg_s4_degroot_delfshaven_acquittance_echo is cleanly armed on culpable immortal Hendrikus de Groot, yet Van Dijk already locked Rotterdam's 1602 VOC Seal beside Konrad Weiss's 1791 Warrant for Exception One.",
            "prompt": "How do you spend Saturday afternoon along Scheepvaartkwartier quay when Konrad Weiss steps openly into your path in broad Dutch daylight?",
        },
    }

    # =========================================================================
    # BEAT 216: Scheepvaartkwartier Brick Quay - Gruber's Black-Waxed Envelope
    # =========================================================================
    move_216 = (
        "Advancing twenty-one hours and five minutes to Saturday afternoon, January 9, 2027 at "
        "3:20 PM CET (9:20 AM EST) along the sunlit, wind-scoured brick quay of "
        "Scheepvaartkwartier while Celeste picks up Mevrouw Verhoeven's certified museum copy, "
        "I halt calmly beside Gabriel in full public daylight as Vienna courier Konrad Weiss "
        "steps cleanly out from beneath the plane trees holding a black-waxed Haus Bruckner "
        "envelope. Keeping both hands open with zero mortal bystanders touched, I challenge Weiss "
        "straight on why Director Alois Gruber really shipped his 1791 Subrogation Deed down the "
        "Rhine when twenty-two thousand Dutch guilders is pocket change to Vienna."
    )

    beat_216_script = (
        "EXT. SCHEEPVAARTKWARTIER BRICK QUAY - ROTTERDAM - AFTERNOON (SATURDAY, JAN 9, 2027 - 3:20 PM CET / 9:20 AM EST)\n\n"
        "Crisp winter sun glints off choppy gray Nieuwe Maas swells. Distant Dutch joggers pass "
        "along the upper embankment, well out of earshot, as Konrad Weiss steps smoothly onto the "
        "lower stone quay turning a slim black-waxed envelope between gloved fingers. "
        + sc(
            "M",
            "person_or_agent",
            "npc_konrad_weiss",
            25,
            {
                "location": "rotterdam_scheepvaartkwartier_quay",
                "age": 180,
                "role": "vienna_haus_bruckner_senior_diplomatic_courier",
                "emotional": "polished_viennese_frost -> razor_confident_leverage",
                "knowledge_gained": "katarina_and_gabriel_refused_to_flinch_when_confronted_on_open_quay",
            },
            "Konrad Weiss intercepted Katarina and Gabriel openly along Scheepvaartkwartier quay to reveal Gruber's true North Sea endgame",
        )
        + "\n\nWEISS\n"
        "You ask the only intelligent question in Holland, Frau Petrova. Naturally Director Alois "
        "Gruber does not care two Austrian kreuzers about twenty-two thousand guilders from 1791. "
        "Vienna shipped that subrogation deed down the Rhine to trade with Willem van Dijk for "
        "something infinitely larger: a Joint Vienna-Rotterdam North Sea Appellate Seat on Lake "
        "Geneva's spring floor! Once our two houses merge appellate standing, Grafin Mathilde von "
        "Sternberg's moderate coalition loses its majority, and Fraulein Bouchard's charming "
        "Savannah Eighth Chair stops auditing European banks forever.\n\n"
        "GABRIEL\n"
        "Appreciate the candor, Konrad. Funny how Vienna keeps explaining its master plans out "
        "loud on cold sidewalks right before losing another vote. Monday at ten sharp our public "
        "Delfshaven foundry register proves Clarisse settled De Maas free of Vienna, so your "
        "subrogation seat dies on arrival.\n\n"
        "Weiss's thin Viennese smile does not flicker by a millimeter as he taps the black-waxed "
        "envelope lightly against his charcoal lapel, angling one crisp printed corner just far "
        "enough out to reveal a Viennese municipal street name.\n\n"
        "WEISS\n"
        "Do enjoy your museum photocopies, Monsieur Gabriel. Before you walk back to Veerhaven "
        "Inn, though, convey Director Gruber's warmest travel wishes to Savannah tomorrow morning. "
        "Frau Ingrid Steiner boards her Vienna flight for Georgia at dawn, does she not? "
        + sc(
            "W",
            "object",
            "obj_1922_josefstadt_ground_lease_notice",
            50,
            {
                "spatial_location": "konrad_weiss_gloved_hand",
                "physical_condition": "haus_bruckner_1922_josefstadt_guild_ground_lease_inquiry_bluff",
                "ownership_possession": "brandished_by_konrad_weiss_on_scheepvaartkwartier_quay",
            },
            "Konrad Weiss brandished a 1922 Josefstadt guild ground-lease inquiry aimed at Frau Ingrid Steiner ahead of her Jan 10 Savannah arrival",
        )
        + " Remarkable coincidence: Haus Bruckner's chancery clerks noticed yesterday that her "
        "lovely Josefstadter Strasse bookbindery sits atop an old 1922 municipal guild "
        "ground-lease whose successor notes trade through Zurich! Nobody would dream of touching "
        "a hair on an innocent sixty-four-year-old widow, of course; we honor Exception One "
        "scrupulously. Still, paperwork does pile up terribly fast when stubborn advocates refuse "
        "a civilized bilateral settlement before Monday.\n\n"
        "GABRIEL\n"
        "Threatening a retired bookbinder's shop roof in broad daylight twenty-four hours before "
        "she visits her son in Georgia. Tell Alois Gruber his Vienna manners are slipping fast, "
        "Weiss. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "rotterdam_scheepvaartkwartier_quay",
                "emotional": "razor_clear_monday_preparation -> ice_cold_protective_wrath",
                "knowledge_gained": "gruber_seeks_joint_vienna_rotterdam_north_sea_appellate_seat_and_targeted_ingrid_steiners_1922_lease",
            },
            "Gabriel absorbed both Gruber's North Sea Appellate Seat endgame and Weiss's threat against Frau Ingrid Steiner",
        )
        + " Keep your black wax dry; we are wiring Helena, Lukas, and Beatrice the instant we "
        "cross that bridge, and Monday morning at ten sharp Rotterdam sees every penny Clarisse "
        "paid.\n\n"
        "WEISS\n"
        "By all means, call Savannah tomorrow once Frau Steiner unpacks her trunk. Monday at ten, "
        "Frau Petrova; bring your sharpest steel."
    )

    beat_216 = {
        "turn_metadata": {
            "beat_id": 216,
            "scene_title": "Gruber's Black-Waxed Envelope",
            "location_id": "rotterdam_scheepvaartkwartier_quay",
            "in_world_timestamp": "2027-01-09T14:20:00Z",
            "in_world_day_label": "Saturday, Jan 9, 2027 - 3:20 PM CET / 9:20 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "21 hours 5 minutes",
            "calendar_check": "Advances monotonically +21h05m from Beat 215 (2027-01-08T17:15:00Z -> 2027-01-09T14:20:00Z, Sat Jan 9, 3:20 PM CET / 9:20 AM EST). Day-of-week verified: Jan 9, 2027 is Saturday, one day before Frau Ingrid Steiner lands Sun Jan 10.",
            "why_cut_here": "Exposes Alois Gruber's real Season 4 geopolitical objective (a Joint Vienna-Rotterdam North Sea Appellate Seat to overturn Mathilde von Sternberg's moderate Geneva coalition) and spikes immediate human stakes straight onto Frau Ingrid Steiner's Jan 10 Savannah landing.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad Weiss wants to rattle Katarina into an unforced mistake or quiet bilateral deal before Monday by waving a 1922 Josefstadt lease inquiry over Frau Ingrid Steiner; Katarina and Gabriel want Gruber's true Rotterdam motive exposed without breaking Exception 2.",
                    "what_if_they_fail": "If Gruber and Van Dijk lock their North Sea Appellate Seat on Geneva's floor, Helena's reciprocal audit power dies and Ingrid Steiner's Vienna workshop faces Zurich legal squeeze.",
                    "why_now": "Frau Ingrid Steiner flies to Savannah tomorrow morning (Sun Jan 10) and Rotterdam's Admiralty Vault opens Monday at 10:00 AM CET.",
                },
                "value_charge_flip": "tactical_preparation: + -> geopolitical_and_personal_escalation",
                "active_opposition_and_clock": "Ingrid Steiner landing Sun Jan 10 (tomorrow); Mon Jan 11 10:00 AM CET vault opening (42h40m away); Jan 19 14-day bond.",
                "someone_behaves_badly": "Konrad Weiss politely weaponizes a 64-year-old widowed bookbinder's Vienna workshop ground-lease while hiding behind Exception One's non-violence technicality.",
            },
            "core_problem": "IS: Gruber is aiming far beyond 22,000 guilders to construct a Vienna-Rotterdam Appellate Seat while poking legally at Frau Ingrid Steiner's Josefstadt shop; SHOULD: Uncompelled Savannah allies and Ingrid Steiner's own practical grit answer Vienna's bluff in daylight.",
            "pressure_and_dilemma": "Katarina cannot strike Konrad Weiss on a public Rotterdam quay without violating safe-conduct; she must trust Helena, Lukas, Beatrice, and Ingrid Steiner herself on Sunday's transatlantic wire.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Weiss reveals Gruber's overarching goal inside the 90-day North Sea audit: uniting Vienna and Rotterdam into a Joint North Sea Appellate Seat to outvote Sternberg.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Charleston civil docket stands steady under Eleanor Rutledge and Arthur Pendelton.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Weiss scrupulously avoids physical breach of Exception 1 while applying commercial lease pressure against Josefstadter Strasse.",
                },
                {
                    "trigger_id": "trg_s4_degroot_delfshaven_acquittance_echo",
                    "status": "active_latent",
                    "targets": ["npc_hendrikus_de_groot"],
                    "interaction_or_collision": "Dormant and armed on culpable immortal Hendrikus de Groot (21h elapsed of 72h window), awaiting Monday morning's 10:00 AM CET vault opening.",
                },
            ],
            "who_knows_what": {
                "npc_konrad_weiss": {
                    "knows": [
                        "Alois Gruber wants a Joint Vienna-Rotterdam North Sea Appellate Seat to overturn Sternberg's moderate Geneva bench",
                        "Haus Bruckner's chancery pulled a 1922 Josefstadt municipal ground-lease index for Ingrid Steiner's bindery",
                    ],
                    "falsely_believes": ["Ingrid Steiner's 1922 Josefstadt guild ground-lease is still encumbered enough to panic Katarina and Lukas"],
                    "hides": ["The fact that Vienna's chancery did not have time to check 1958 municipal freehold discharges before he boarded the Rhine express"],
                    "must_not_know": ["That Ingrid Steiner paid off that 1922 ground-lease free and clear in 1958 AND packed a 1791 Heinrich Bruckner watermark rubbing inside her Savannah trunk"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Gruber and Van Dijk are trading the 1791 Subrogation Deed for a Joint North Sea Appellate Seat",
                        "Weiss threatened Frau Ingrid Steiner's 1922 Josefstadt ground-lease right before her Jan 10 Savannah flight",
                    ],
                    "falsely_believes": ["Ingrid Steiner's Josefstadt shop might genuinely face a live Zurich ground-lease lien"],
                    "hides": ["Cold protective fury remembering Ingrid sheltering Katarina and Helena in Vienna snow"],
                    "must_not_know": ["That Ingrid Steiner already carries her paid-in-full 1958 discharge AND a devastating 1791 watermark rubbing straight to Whitaker Archive tomorrow"],
                },
            },
            "cause_and_effect": "Beat 215 armed De Groot's Delfshaven rule cleanly -> Because Alois Gruber wants Katarina rattled into a private deal before Monday's vault opens -> Konrad Weiss confronts Katarina and Gabriel on Scheepvaartkwartier quay, exposing Gruber's Joint North Sea Appellate Seat plan and aiming a 1922 lease threat at Frau Ingrid Steiner's Sunday arrival.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_konrad_weiss",
                    "obvious_cliche_reaction": "Snarl cartoonish threats to kidnap Lukas Steiner's mother.",
                    "original_chosen_reaction": "Smile with glacial Ringstrasse politeness, emphasize scrupulous compliance with Exception One, and wave a mundane-sounding 1922 municipal guild ground-lease instead.",
                    "new_light_reframe": "Matches Vienna's established HBO-grade institutional menace (audits, leases, chancery ink rather than cartoon thuggery).",
                    "voice_fingerprint_check": "Silk-cold Austrian bureaucrat speaking in kreuzers, ground-leases, and appellate coalitions.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Lunge physically at Weiss on a public Rotterdam street.",
                    "original_chosen_reaction": "Stay rock-steady beside Katarina, shred Weiss's hypocrisy in two dry sentences, and pivot immediately to warning Savannah.",
                    "new_light_reframe": "Shows disciplined maturity protecting their safe-conduct under Henrik Lindholm's decree.",
                    "voice_fingerprint_check": "Sharp, unsentimental Southern restraint under provocation.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Protective anger flaring cold and sharp at Vienna aiming even a sheet of paper at Frau Ingrid Steiner.",
                    "whole_life_pressure": "Harbor wind snapping her wool scarf against her cheek.",
                    "sensory_perceptions": {
                        "sight": "Black Haus Bruckner wax turning cleanly between Weiss's black leather gloves against bright river glare.",
                        "hearing": "Nieuwe Maas wave slap and gulls wheeling over cargo barges.",
                        "touch_and_kinesthetics": "Beat 59 palm scar resting still inside her coat pocket.",
                        "smell": "Briny river air and faint Austrian cigar smoke on Weiss's lapel.",
                        "taste": "Sharp cold air.",
                    },
                    "triggered_memories": ["Frau Ingrid Steiner handing Helena her linen-stitched charter and leaving the Blindengasse coal chute unlocked in Beat 113."],
                    "emotions": {
                        "surface_emotion": "glacial_unblinking_composure",
                        "hidden_underlying_emotion": "fierce_protective_loyalty_toward_ingrid_steiner",
                    },
                    "needs": ["Alert Savannah immediately for Sunday morning's landing", "Verify Ingrid's Josefstadt paperwork cleanly"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_konrad_weiss",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Smug Ringstrasse certainty that touching a mortal ally's property deed always cracks sentimental opponents.",
                    "whole_life_pressure": "Preparing Monday's formal Admiralty Statutory Forfeiture brief with Willem van Dijk.",
                    "sensory_perceptions": {
                        "sight": "Katarina's unblinking composure beside Gabriel's hard quiet stare.",
                        "hearing": "Distant Dutch tram bell ringing along Parklaan.",
                        "touch_and_kinesthetics": "Crisp 1922 ground-lease extract warm inside his glove.",
                        "smell": "Cold North Sea spray and wool.",
                        "taste": "Dry winter wind.",
                    },
                    "triggered_memories": ["Alois Gruber approving the Joint Vienna-Rotterdam Appellate Seat blueprint in Vienna."],
                    "emotions": {
                        "surface_emotion": "polished_courteous_menace",
                        "hidden_underlying_emotion": "slight_unease_that_neither_of_them_flinched",
                    },
                    "needs": ["Keep Katarina off-balance through Sunday", "Lock Van Dijk's Monday vault presentation"],
                    "intentions": "Withdraw politely before Celeste returns and let Savannah stew over Josefstadter Strasse.",
                    "internal_monologue": "Not a blink out of Katarina Petrova, and Gabriel barely tightened his shoulder. Still, wait until they call Georgia tomorrow and realize Vienna reaches all the way from Josefstädter Strasse to Savannah.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cold protective fury held tightly behind disciplined legal restraint.",
                    "whole_life_pressure": "Watching the upper embankment to verify zero curious locals drift close.",
                    "sensory_perceptions": {
                        "sight": "Weiss's smug smile fading half a millimeter as they stand unfazed.",
                        "hearing": "Wind cutting through bare winter plane branches.",
                        "touch_and_kinesthetics": "Fingers steady beside his Beat 1 watch inside his coat.",
                        "smell": "Harbor brine and cold brick.",
                        "taste": "Bitter winter air.",
                    },
                    "triggered_memories": ["Dietrich Hofmann threatening Marcel's Bay Street cellar and Margot's library in Season 2."],
                    "emotions": {
                        "surface_emotion": "ice_cold_dry_contempt",
                        "hidden_underlying_emotion": "protective_resolve_for_ingrid_and_savannah",
                    },
                    "needs": ["Get straight back to Veerhaven Inn and alert Helena, Lukas, and Beatrice for Sunday morning"],
                    "intentions": "Send Weiss packing empty-handed and wire Savannah immediately.",
                    "internal_monologue": "Same Viennese playbook Hofmann tried on Marcel's cellar, only aimed at Lukas's mother twenty-four hours before her plane lands. Good thing Frau Ingrid Steiner is twice as tough as any Ringstrasse clerk.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ingrid_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "100% uncompelled; calm Viennese master-craftsman practicality.",
                    "whole_life_pressure": "Double-checking her leather bookbinding trunk clasp in Vienna before tomorrow's early Schwechat flight to Savannah.",
                    "sensory_perceptions": {
                        "sight": "Her 1958 paid-in-full Josefstadt freehold receipt tucked neatly beside a 1791 Heinrich Bruckner rag-paper watermark rubbing inside her trunk.",
                        "hearing": "Evening tram humming past Josefstädter Strasse.",
                        "touch_and_kinesthetics": "Waxed hemp thread and brass bone folder solid under her fingers.",
                        "smell": "Hide glue, old calfskin, chamomile tea.",
                        "taste": "Warm herbal tea.",
                    },
                    "triggered_memories": ["Her late husband laughing in 1958 the day they stamped the old 1922 guild lease paid off forever."],
                    "emotions": {
                        "surface_emotion": "brisk_cheerful_anticipation",
                        "hidden_underlying_emotion": "deep_maternal_eagerness_to_see_lukas_in_savannah",
                    },
                    "needs": ["Pack her 1791 rag-paper sample folder for Margot Beauchamp and catch her Sunday morning flight"],
                    "intentions": "Zip her trunk shut and fly to Georgia tomorrow morning.",
                    "internal_monologue": "Wait until Dr. Margot Beauchamp sees this 1791 Heinrich Bruckner watermark sample from my back drawer! And I am packing my 1958 freehold deed in my handbag too, just in case those Ringstrasse bankers still fancy playing games while I visit Lukas.",
                    "offscreen_activity": "Finishes packing her bookbinding tools, her paid-in-full 1958 Josefstadt freehold deed, and a 1791 Heinrich Bruckner rag-paper watermark rubbing ahead of her Sunday Jan 10 flight to Savannah.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_216_script},
        "player_handoff": {
            "active_dilemma": "Konrad Weiss just exposed Alois Gruber's endgame (a Joint Vienna-Rotterdam North Sea Appellate Seat) and aimed a 1922 Josefstadt ground-lease threat at Frau Ingrid Steiner twenty-four hours before her Sunday Jan 10 Savannah landing.",
            "prompt": "How do you open Sunday's transatlantic wire with Whitaker Maritime Archive the morning Frau Ingrid Steiner lands in Savannah?",
        },
    }

    return [
        (move_213, beat_213),
        (move_214, beat_214),
        (move_215, beat_215),
        (move_216, beat_216),
    ]


def _build_beats_217_to_220() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 217-220: Sunday Jan 10 arrival of uncompelled Frau Ingrid Steiner at
    Savannah's Whitaker Maritime Archive shattering Weiss's 1922 lease bluff and uncovering
    Heinrich Bruckner's crossed-out 1791 watermark rubbing; Sunday night Veerhaven friction
    with Celeste; Monday 10:00 AM CET unbolting of Scheepvaartkwartier Admiralty Vault as
    Weiss invokes Statutory Forfeiture; and Beat 220's live trigger firing of
    trg_s4_degroot_delfshaven_acquittance_echo colliding head-on with Van Dijk's 1602 VOC
    Admiralty Charter Seal Exception One."""

    # =========================================================================
    # BEAT 217: Veerhaven Canal Inn <-> Whitaker Archive - The Bookbinder's Trunk
    # =========================================================================
    move_217 = (
        "Advancing twenty-six hours and twenty minutes to Sunday afternoon, January 10, 2027 at "
        "5:40 PM CET (11:40 AM EST) inside our Veerhaven Canal Inn parlor beside Gabriel and "
        "Celeste, I switch the live encrypted screen straight into sunlit Whitaker Maritime "
        "Archive in Savannah where uncompelled Frau Ingrid Steiner has just arrived from Vienna "
        "beside Lukas Steiner, Sovereign Eighth Peer Helena, Dr. Margot Beauchamp, Marcel, "
        "Raymond Cleary, and Magistrate Beatrice Moreau. Warning Ingrid plainly without sugarcoating "
        "that Konrad Weiss waved a 1922 Josefstadt ground-lease inquiry at us on Rotterdam's quay "
        "yesterday, I listen as she opens her leather bookbinding trunk in broad Georgia sun."
    )

    beat_217_script = (
        "INT. VEERHAVEN CANAL INN PARLOR - ROTTERDAM - DUSK (SUNDAY, JAN 10, 2027 - 5:40 PM CET / 11:40 AM EST)\n\n"
        "On the glowing transatlantic screen, cedar-lined Whitaker Archive gleams in Georgia "
        "winter sunlight. Uncompelled Frau Ingrid Steiner, sixty-four in crisp wool shawl beside "
        "Lukas Steiner and Dr. Margot Beauchamp, lets out one bone-dry Viennese snort and slaps "
        "a yellowed 1958 municipal stamp flat onto the table. "
        + sc(
            "M",
            "person_or_agent",
            "npc_ingrid_steiner",
            50,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "deep_quiet_maternal_relief -> tart_unflappable_viennese_triumph",
                "knowledge_gained": "arrived_safely_in_savannah_jan_10_and_exposed_weiss_1922_lease_bluff",
            },
            "Uncompelled Frau Ingrid Steiner landed safely in Savannah on January 10 and shattered Konrad Weiss's 1922 Josefstadt lease bluff",
        )
        + "\n\nINGRID (V.O.)\n"
        "A 1922 Josefstadt guild ground-lease?! Tell that pompous Ringstrasse messenger Konrad "
        "Weiss to hire better clerks! My late husband and I stamped that ground-lease paid off "
        "freehold in April 1958, and I packed the certified Vienna freehold receipt right beside my "
        "bone folders because I know how Haus Bruckner likes bluffing over dusty indexes! Also, "
        "Lukas, stop grinning and eat your warm roll; you have grown thin since November.\n\n"
        "LUKAS STEINER (V.O.)\n"
        "Yes, Mutti, right after Judge Moreau logs your 1958 freehold deed! And wait until you see "
        "what else she pulled out of her 1980s bookbinding sample tray, Miss Katarina!\n\n"
        "Ingrid lifts a thin linen-rag proof sheet beside Margot Beauchamp's raking lamp, tilting "
        "an unmistakable crossed-out seven-star 1791 watermark straight toward Rotterdam's camera. "
        + sc(
            "W",
            "object",
            "obj_1791_heinrich_bruckner_cancelled_watermark",
            75,
            {
                "spatial_location": "whitaker_maritime_archive_and_rotterdam_wire",
                "physical_condition": "authentic_1791_rag_paper_watermark_rubbing_showing_heinrich_bruckner_cancelled_vienna_subrogation_on_de_maas",
                "ownership_possession": "brought_freely_from_vienna_by_uncompelled_ingrid_steiner",
            },
            "Frau Ingrid Steiner produced a 1791 rag-paper watermark rubbing proving Heinrich Bruckner cancelled Vienna's subrogation on De Maas when Paris paid",
        )
        + "\n\nINGRID (V.O.)\n"
        "Thirty years ago an old Viennese estate dealer hired me to re-sew a water-stained 1791 "
        "Haus Bruckner correspondence folder, and I kept one clean pencil rubbing of the rag "
        "endpaper for my craft students. Read Heinrich Bruckner's crossed-out margin right below "
        "the seven stars, Doctor Beauchamp!\n\n"
        "MARGOT (V.O.)\n"
        "Dated March nineteenth, 1791, Savannah and Rotterdam: 'De Maas subrogation lien hereby "
        "CANCELLED AND EXTINGUISHED upon full clearance of twenty-two thousand guilders via Paris "
        "Merchant Transfer NL-1791-09, signed Heinrich Bruckner!' Katarina, Konrad Weiss brought "
        "an already-cancelled 1791 deed down the Rhine hoping nobody alive owned Heinrich's margin!\n\n"
        "HELENA (V.O.)\n"
        "Scanning Frau Steiner's rubbing straight onto Beatrice's certified Geneva docket right "
        "now! And look at her trunk, Katarina: she did not cross an ocean to fight a banking war; "
        "she brought linen thread and beeswax to restore Whitaker's 1790 shelves, and honest craft "
        "just blew Alois Gruber's subrogation veto clean out of the water!\n\n"
        "CELESTE\n"
        "My compliments to Vienna's bookbinders, Frau Steiner! Wire that high-resolution scan to "
        "our Rotterdam printer tonight, Beatrice! "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            25,
            {
                "location": "rotterdam_veerhaven_inn_parlor",
                "emotional": "tart_amused_impatience -> fierce_crystalline_anticipation",
                "knowledge_gained": "ingrid_steiners_1791_watermark_rubbing_proves_heinrich_bruckner_cancelled_vienna_subrogation",
            },
            "Celeste gained Heinrich Bruckner's 1791 cancellation rubbing ahead of Monday's 10:00 AM Admiralty Vault opening",
        )
        + " Sixteen hours until Willem van Dijk turns that brass lock, and Vienna's black-waxed "
        "veto just turned to kindling."
    )

    beat_217 = {
        "turn_metadata": {
            "beat_id": 217,
            "scene_title": "The Bookbinder's Trunk on Whitaker Street",
            "location_id": "rotterdam_veerhaven_inn_parlor",
            "in_world_timestamp": "2027-01-10T16:40:00Z",
            "in_world_day_label": "Sunday, Jan 10, 2027 - 5:40 PM CET / 11:40 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "26 hours 20 minutes",
            "calendar_check": "Advances monotonically +26h20m from Beat 216 (2027-01-09T14:20:00Z -> 2027-01-10T16:40:00Z, Sun Jan 10, 5:40 PM CET / 11:40 AM EST). Exact fulfillment of Frau Ingrid Steiner's Beat 189 / Beat 208 January 10 Savannah arrival date! Day-of-week verified: Jan 10, 2027 is Sunday.",
            "why_cut_here": "Pays off Frau Ingrid Steiner's Jan 10 Savannah arrival with warm, sharp human grit (zero compulsion, pure craft vs. empire), exposes Konrad Weiss's 1922 lease bluff instantly, and hands Rotterdam a devastating 1791 Heinrich Bruckner cancellation rubbing sixteen hours before Monday's vault.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel want to shield Ingrid Steiner from Weiss's Josefstadt bluff and break Vienna's subrogation veto before Monday 10:00 AM; Ingrid wants her son fed and Whitaker's 1790 bindings respected in clean daylight.",
                    "what_if_they_fail": "Weiss's 1791 Subrogation Deed remains legally unrefuted on Geneva's wire Monday morning.",
                    "why_now": "Frau Ingrid Steiner just stepped into Whitaker Archive on Jan 10, sixteen hours before Scheepvaartkwartier Admiralty Vault unbolts.",
                },
                "value_charge_flip": "vienna_blackmail_pressure: - -> daylight_craft_counterstroke",
                "active_opposition_and_clock": "16h20m until Mon Jan 11 10:00 AM CET Scheepvaartkwartier Vault opening; 9 days left on Jan 19 14-day bond.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Alois Gruber assumed a widowed bookbinder's 1922 lease would frighten Savannah; SHOULD: Honest, uncompelled craft and thoroughness outlast five centuries of banking intimidation.",
            "pressure_and_dilemma": "Even with Ingrid Steiner's 1791 cancellation rubbing and Verhoeven's public foundry register, Willem van Dijk still holds the physical steel vault door and his 1602 VOC Charter Seal Monday morning.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Uncompelled Ingrid Steiner's 1791 Heinrich Bruckner rubbing proves Vienna's subrogation was cancelled in March 1791 when Clarisse's 22,000 guilders cleared.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Savannah and Charleston home front stays cleanly anchored under Helena, Beatrice, and Arthur.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "16 hours until Van Dijk unbolts Rotterdam's Admiralty Vault under live Geneva witness.",
                },
                {
                    "trigger_id": "trg_s4_degroot_delfshaven_acquittance_echo",
                    "status": "active_latent",
                    "targets": ["npc_hendrikus_de_groot"],
                    "interaction_or_collision": "Armed on culpable immortal Hendrikus de Groot (47.4h elapsed of 72h window), poised for Monday 10:00 AM CET.",
                },
            ],
            "who_knows_what": {
                "npc_ingrid_steiner": {
                    "knows": [
                        "Her 1922 Josefstadt guild ground-lease was paid freehold in April 1958",
                        "Her 1791 Heinrich Bruckner endpaper rubbing proves De Maas's Vienna subrogation was cancelled in March 1791",
                        "Whitaker Maritime Archive has 1790 water-stained bindings waiting for her linen thread",
                    ],
                    "falsely_believes": ["This entire Rotterdam clash is purely an arrogant Viennese-Dutch banking monopoly trying to bully Savannah's library"],
                    "hides": ["Warm quiet pride watching Lukas stand tall in Georgia daylight as an appellate fellow"],
                    "must_not_know": ["Anything supernatural about immortals, silver scars, or conditional compulsion"],
                },
                "npc_helena": {
                    "knows": [
                        "Ingrid Steiner arrived safely Jan 10 with both her 1958 freehold receipt and Heinrich Bruckner's 1791 cancellation rubbing",
                        "Beatrice is certifying the high-resolution scan straight to Rotterdam and Lake Geneva tonight",
                    ],
                    "falsely_believes": ["Exposing Vienna's cancelled subrogation Monday will force Van Dijk to concede De Maas completely"],
                    "hides": ["Fierce warm delight seeing ordinary craftsmanship crush Ringstrasse arrogance once again"],
                    "must_not_know": ["That Acquittance #NL-1791-09 carries a reverse endorsement naming sister ship De Schelde"],
                },
            },
            "cause_and_effect": "Beat 216 saw Konrad Weiss threaten Frau Ingrid Steiner's 1922 Josefstadt lease ahead of her Sunday landing -> Because Ingrid arrived cleanly at Whitaker Archive carrying her 1958 paid freehold receipt and her bookbinding sample drawer -> She obliterates Weiss's bluff and supplies Heinrich Bruckner's 1791 cancellation rubbing sixteen hours before Monday's vault opening.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ingrid_steiner",
                    "obvious_cliche_reaction": "Panic tearfully upon hearing a powerful Viennese bank targeted her home.",
                    "original_chosen_reaction": "Snort dryly at Haus Bruckner's sloppy clerks, slap down her 1958 paid freehold deed, scold Lukas to eat his roll, and calmly produce a 1791 craft rubbing from her sample drawer.",
                    "new_light_reframe": "Exemplifies authentic craft, grounded belonging, and uncompelled mortal agency defeating hollow institutional arrogance.",
                    "voice_fingerprint_check": "Tart, practical 64-year-old Viennese master bookbinder speaking in bone folders, freehold stamps, and warm rolls.",
                },
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Deliver an emotional tribute to human kindness.",
                    "original_chosen_reaction": "Offer crisp Parisian admiration strictly to Vienna's bookbinding guild while gleefully noting Weiss's veto just turned to kindling.",
                    "new_light_reframe": "Stays 100% true to Celeste's unsentimental four-century aristocratic voice.",
                    "voice_fingerprint_check": "Dry, surgical French precision focused on kindling, brass locks, and sixteen hours to dawn.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet exhilaration watching an uncompelled 64-year-old bookbinder dismantle Alois Gruber's bluff without a drop of magic.",
                    "whole_life_pressure": "Rotterdam printer humming beside the radiator as Beatrice's certified scan arrives.",
                    "sensory_perceptions": {
                        "sight": "Sunlit Savannah cedar shelves on screen beside Ingrid Steiner's smiling steel spectacles and Heinrich's 1791 watermark.",
                        "hearing": "Ingrid's crisp Austrian snort, Lukas's sheepish laugh, Celeste's sharp approval.",
                        "touch_and_kinesthetics": "Warm porcelain mug resting steady against her Beat 59 palm scar.",
                        "smell": "Warm printer toner and winter canal dusk.",
                        "taste": "Rich Dutch tea.",
                    },
                    "triggered_memories": ["Frau Ingrid Steiner opening her Josefstädter Strasse shop door in Beat 97 without asking a price."],
                    "emotions": {
                        "surface_emotion": "warm_vindicated_clarity",
                        "hidden_underlying_emotion": "quiet_gratitude_for_chosen_community",
                    },
                    "needs": ["Print and verify Ingrid's 1791 scan tonight", "Keep Celeste disciplined before Monday 10:00 AM"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Warm grounded amusement watching Ingrid Steiner puncture Weiss's Ringstrasse intimidation in ten seconds flat.",
                    "whole_life_pressure": "Double-checking tomorrow's 10:00 AM Scheepvaartkwartier sightlines on the table.",
                    "sensory_perceptions": {
                        "sight": "Margot holding Ingrid's 1791 rubbing straight under the Savannah raking lamp.",
                        "hearing": "Helena's triumphant voice clear across four thousand miles.",
                        "touch_and_kinesthetics": "Exception Two card and Marcel's loupe solid inside his jacket.",
                        "smell": "Printer ink and damp wool.",
                        "taste": "Dark coffee.",
                    },
                    "triggered_memories": ["Hearing Lukas read his mother's gray Viennese notebook aloud in Beatrice's chambers in Beat 155."],
                    "emotions": {
                        "surface_emotion": "dry_amused_relief",
                        "hidden_underlying_emotion": "fierce_affection_for_savannahs_uncompelled_circle",
                    },
                    "needs": ["Keep Celeste from making a reckless solo strike tonight before Monday's bell"],
                    "intentions": "Watch Celeste's restless pacing closely once the Savannah wire clicks off.",
                    "internal_monologue": "Paid freehold in 1958, and she still packed the receipt beside her bone folders just in case Haus Bruckner got cute. Alois Gruber keeps underestimating people who actually work with their hands.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old 420-year-old Parisian instinct still itching to strike Konrad Weiss in the dark rather than trust Savannah's clean off-switch tomorrow.",
                    "whole_life_pressure": "Less than sixteen hours before Monday's vault determines her 1919 Paris bank's survival.",
                    "sensory_perceptions": {
                        "sight": "High-resolution 1791 cancellation scan feeding smoothly out of the portable printer.",
                        "hearing": "Rain tapping Rotterdam canal glass as night falls.",
                        "touch_and_kinesthetics": "Gloved fingers flexing tightly against the oak chair back.",
                        "smell": "Warm paper toner and cold canal air.",
                        "taste": "Sharp impatience.",
                    },
                    "triggered_memories": ["Four centuries solving European crises with steel and unilateral warrants before Beat 120."],
                    "emotions": {
                        "surface_emotion": "bright_calculating_satisfaction",
                        "hidden_underlying_emotion": "restless_temptation_to_neutralize_weiss_tonight",
                    },
                    "needs": ["Guarantee nothing goes sideways inside Van Dijk's vault Monday morning"],
                    "intentions": "Confront Katarina tonight once the Savannah wire ends about why she insists on letting Weiss walk in unscathed.",
                    "internal_monologue": "Ingrid Steiner's rubbing is glorious, yet Konrad Weiss still walks into Scheepvaartkwartier tomorrow holding Vienna's 1791 Co-Custody Warrant beside Willem's 1602 seal. Why on earth did Katarina hand away her own off-switch card instead of letting me clip Weiss's ankles in an alley tonight?",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_willem_van_dijk",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cool maritime patience verifying Monday's double-layered trap inside Scheepvaartkwartier.",
                    "whole_life_pressure": "Checking live Geneva teleprinter readiness ahead of Monday 10:00 AM CET.",
                    "sensory_perceptions": {
                        "sight": "Acquittance #NL-1791-09 locked inside the inner iron strongbox with its reverse De Schelde endorsement dry and intact.",
                        "hearing": "Evening river bells across the Nieuwe Maas.",
                        "touch_and_kinesthetics": "Heavy gold 1602 VOC seal cool in his palm.",
                        "smell": "Old vellum and sea damp.",
                        "taste": "Dry Dutch gin.",
                    },
                    "triggered_memories": ["March 1791 watching sister brigantine De Schelde drop down the Maas toward Antwerp."],
                    "emotions": {
                        "surface_emotion": "serene_arctic_confidence",
                        "hidden_underlying_emotion": "quiet_amusement_that_even_weiss_does_not_know_every_line_on_the_reverse",
                    },
                    "needs": ["Keep Exception One ready for Monday morning while preparing the reverse endorsement play"],
                    "intentions": "Brief Konrad Weiss strictly on Monday's outer-vault choreography without showing him the full De Schelde hand early.",
                    "internal_monologue": "Whether Katarina cracks De Groot's inner strongbox tomorrow or fails at the rail, Rotterdam wins the morning. Let her spend all her breath proving Clarisse paid De Maas; wait until Henrik Lindholm turns that parchment over.",
                    "offscreen_activity": "Checks Scheepvaartkwartier Admiralty Vault's outer and inner seals with Konrad Weiss ahead of Monday 10:00 AM CET.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_217_script},
        "player_handoff": {
            "active_dilemma": "Uncompelled Frau Ingrid Steiner shattered Weiss's 1922 lease bluff on January 10 and wired Heinrich Bruckner's 1791 cancellation rubbing to Rotterdam, leaving sixteen hours until Monday's vault opening while Celeste bristles beside the printer.",
            "prompt": "How do you face Celeste's blunt Sunday-night pushback at Veerhaven Canal Inn twelve hours before Willem van Dijk unbolts Scheepvaartkwartier Vault?",
        },
    }

    # =========================================================================
    # BEAT 218: Veerhaven Canal Inn Parlor - Three Keys Before Ten O'Clock
    # =========================================================================
    move_218 = (
        "Advancing four hours and thirty-five minutes to Sunday night at 10:15 PM CET inside our "
        "quiet lamplit Veerhaven Canal Inn parlor twelve hours before Monday's Admiralty Vault "
        "opening, I align all three daylight exhibits flat on the oak table beside Gabriel: "
        "Mevrouw Verhoeven's certified 1791 Delfshaven Foundry Register, Camille's certified iron "
        "rubbing, and Beatrice's newly printed scan of Frau Ingrid Steiner's 1791 Heinrich "
        "Bruckner cancellation watermark. Refusing to smooth over Celeste's sharp restlessness as "
        "she paces by the frosted glass gripping her leather coat, I ask her flatly what she is "
        "planning to pull in the dark before ten o'clock."
    )

    beat_218_script = (
        "INT. VEERHAVEN CANAL INN PARLOR - ROTTERDAM - NIGHT (SUNDAY, JAN 10, 2027 - 10:15 PM CET / 4:15 PM EST)\n\n"
        "Canal lamps throw gold stripes across three certified archives spread flat on oak. "
        "Celeste halts beside the frosted window, leather gloves already tugged crisp over her "
        "wrists, turning razor-sharp Parisian eyes straight onto Katarina without a flicker of "
        "courtesy. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            25,
            {
                "location": "rotterdam_veerhaven_inn_parlor",
                "emotional": "fierce_crystalline_anticipation -> abrasive_old_world_friction",
                "knowledge_gained": "katarina_and_gabriel_refuse_nocturnal_ambush_against_konrad_weiss",
            },
            "Celeste challenged Katarina harshly for honoring Savannah open-cards discipline instead of neutralizing Konrad Weiss in the dark",
        )
        + "\n\nCELESTE\n"
        "You really want it straight, Katarina? Fine. Konrad Weiss walks back to his Parklaan "
        "hotel alone in twenty minutes carrying Vienna's 1791 Co-Custody Warrant inside his coat. "
        "Two minutes in a dark canal arch, I lift that warrant off his ribs, burn it in a brass "
        "bucket, and tomorrow morning Willem van Dijk cannot trip Exception One on Hendrikus de "
        "Groot! Instead, Savannah's porch lanterns turned you so soft you handed Gabriel and "
        "Helena your own off-switch card in writing and expect us to win on museum photocopies!\n\n"
        "GABRIEL\n"
        "Sit down and take those leather gloves off, Celeste. You know Henrik Lindholm's compact "
        "better than anyone in Europe. Jump Alois Gruber's accredited diplomatic courier in a "
        "Rotterdam alley tonight, and Vienna declares Exception One breached before coffee boils. "
        "Your 1919 Paris bank forfeits straight to Haus Bruckner by nine-thirty, and your Beat "
        "One-Twenty censure turns into permanent Geneva expulsion!\n\n"
        "CELESTE\n"
        "And if Willem van Dijk slams that gold 1602 VOC seal beside Weiss's warrant tomorrow at "
        "ten-fifteen, De Groot locks the drawer right in our faces! Are you truly betting my four "
        "hundred years of Parisian ink on an uncompelled Dutch museum lady and a retired Austrian "
        "bookbinder's pencil rubbing?\n\n"
        "GABRIEL\n"
        "Yes! Because an uncompelled Scottish registrar, a Savannah antique dealer's dividers, an "
        "uncompelled Creole notary, and that exact bookbinder's gray notebook are the ONLY reason "
        "your Paris bank walked out of New Orleans alive two weeks ago! "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "rotterdam_veerhaven_inn_parlor",
                "emotional": "ice_cold_protective_wrath -> steady_unshakeable_conviction",
            },
            "Gabriel backed Katarina cleanly against Celeste's Old-World alley reflex without giving an inch",
        )
        + " We do not need to rob Weiss in an alley. De Groot opens that inner drawer on his own "
        "pride, you and I lay Camille's rubbing beside your Paris stub to snap De Groot completely "
        "free on Exception Two, and Mevrouw Verhoeven plus Ingrid Steiner's 1791 scan bury Weiss's "
        "subrogation live in front of Henrik Lindholm!\n\n"
        "Celeste stares across the oak table at Katarina's unblinking composure for three long, "
        "acidic seconds. Slowly, she tugs off her dark leather gloves, drops them squarely beside "
        "her 1791 Paris Stub NL-1791-09, and checks Gabriel's cream Exception Two card with a "
        "cold, reluctant nod.\n\n"
        "CELESTE\n"
        "Five centuries and you still win an argument without raising your voice, Katarina. Very "
        "well: zero dark alleys, zero burned warrants. Tomorrow morning at ten sharp I stand "
        "beside Gabriel with Paris Stub NL-1791-09 dry in my hand and read your precious Georgia "
        "release phrase aloud. Only if your daylight miracle misses by one inch, darling, neither "
        "of you gets to lecture Paris again."
    )

    beat_218 = {
        "turn_metadata": {
            "beat_id": 218,
            "scene_title": "Three Keys Before Ten O'Clock",
            "location_id": "rotterdam_veerhaven_inn_parlor",
            "in_world_timestamp": "2027-01-10T21:15:00Z",
            "in_world_day_label": "Sunday, Jan 10, 2027 - 10:15 PM CET / 4:15 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 35 minutes",
            "calendar_check": "Advances monotonically +4h35m from Beat 217 (2027-01-10T16:40:00Z -> 2027-01-10T21:15:00Z, Sun Jan 10, 10:15 PM CET). Exact 11h45m before Mon Jan 11 10:00 AM CET vault opening.",
            "why_cut_here": "Delivers razor-sharp character-grounded friction on the eve of the Admiralty Vault as Celeste argues brutally for Old-World alley theft vs. Katarina and Gabriel's hard-earned daylight craft, locking their exact Monday morning Exception Two choreography.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Celeste wants to ambush Konrad Weiss tonight to eliminate Van Dijk's Exception One counter-weapon; Katarina and Gabriel need Celeste disciplined inside the daylight compact so Geneva's shield holds Monday morning.",
                    "what_if_they_fail": "Assaulting an accredited diplomatic courier voids safe-conduct and hands Celeste's Paris bank straight to Alois Gruber.",
                    "why_now": "Konrad Weiss walks to his Parklaan hotel in twenty minutes, and Scheepvaartkwartier Vault unbolts in under twelve hours.",
                },
                "value_charge_flip": "alliance_cohesion: fractured -> forged_for_monday",
                "active_opposition_and_clock": "11h45m to Mon Jan 11 10:00 AM CET Scheepvaartkwartier Admiralty Vault opening; Jan 19 14-day bond.",
                "someone_behaves_badly": "Celeste pulls on black leather gloves at 10:15 PM ready to mug Konrad Weiss in a canal arch and mocks Katarina for going soft under Savannah porch lamps.",
            },
            "core_problem": "IS: Celeste's four-century survival instinct demands a dark-alley shortcut to guarantee her Paris bank survives tomorrow; SHOULD: Earned craft and transparent daylight discipline outlast control-by-force.",
            "pressure_and_dilemma": "Holding Celeste back means accepting real risk tomorrow morning when Van Dijk slams his 1602 VOC Seal beside Weiss's genuine 1791 Warrant.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "All three daylight archives (Verhoeven's 1791 Register, Camille's iron rubbing, Ingrid Steiner's 1791 cancellation scan) are staged for Monday's 90-day audit hearing.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Charleston civil docket waits cleanly on Monday's Rotterdam result.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Restraining Celeste tonight preserves Exception 2 safe-conduct and prevents Alois Gruber from forfeiting her Paris bank ahead of 10:00 AM.",
                },
                {
                    "trigger_id": "trg_s4_degroot_delfshaven_acquittance_echo",
                    "status": "active_latent",
                    "targets": ["npc_hendrikus_de_groot"],
                    "interaction_or_collision": "Armed on culpable immortal Hendrikus de Groot (52h elapsed of 72h window); Gabriel and Celeste confirm exact Exception Two choreography for Monday morning.",
                },
            ],
            "who_knows_what": {
                "npc_celeste": {
                    "knows": [
                        "Attacking Konrad Weiss tonight forfeits her 1919 Paris bank under Geneva safe-conduct rules",
                        "She and Gabriel will execute Exception Two tomorrow morning beside Camille's rubbing and Paris Stub #NL-1791-09",
                    ],
                    "falsely_believes": ["Clearing Acquittance #NL-1791-09 tomorrow morning settles Rotterdam cleanly and sends her home to Paris"],
                    "hides": ["Genuine lingering terror of losing her 1919 Paris bank while her Beat 120 censure stays locked"],
                    "must_not_know": ["What sits inked on the reverse face of Acquittance #NL-1791-09"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Celeste agreed to keep her gloves off and honor tomorrow's Exception Two release phrase",
                        "All three uncompelled daylight exhibits are printed, certified, and dry",
                    ],
                    "falsely_believes": ["Exposing De Maas paid in full plus Heinrich Bruckner's cancellation ends Van Dijk's leverage"],
                    "hides": ["Quiet pride standing shoulder to shoulder with Katarina holding an elder vampire to daylight standards"],
                    "must_not_know": ["That his own name from March 1791 sits inked on the reverse of Acquittance #NL-1791-09"],
                },
            },
            "cause_and_effect": "Beat 217 delivered Ingrid Steiner's 1791 cancellation rubbing -> Because Celeste still fears Van Dijk's Exception One seal Monday morning -> She pushes for a dark-alley robbery of Konrad Weiss, forcing Katarina and Gabriel to hold the daylight compact firm and lock their exact Exception Two choreography.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Agree meekly with Katarina's noble speech about honor.",
                    "original_chosen_reaction": "Tug on her black leather gloves ready to ambush Weiss in a canal arch, scoff at Savannah's porch lanterns, and yield only when confronted with the hard statutory forfeiture math on her own Paris bank.",
                    "new_light_reframe": "Highlights the implicit tension between control/shortcuts and durable daylight craft without ever lecturing.",
                    "voice_fingerprint_check": "Acidic four-century French pragmatism yielding only to iron legal math.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Preach abstract morality to Celeste.",
                    "original_chosen_reaction": "Cite the exact chain of uncompelled craftspeople (Owen, Marcel, Broussard, Ingrid) who actually saved Celeste's bank in December.",
                    "new_light_reframe": "Grounds ethics in concrete track record rather than empty sentiment.",
                    "voice_fingerprint_check": "Blunt, evidence-driven Southern clarity cutting straight through aristocratic cynicism.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Recognizing her own 1986 reflex inside Celeste's gloved hands, and feeling zero nostalgia for it.",
                    "whole_life_pressure": "Three certified folders stacked clean beside the brass lamp, twelve hours from dawn's gavel.",
                    "sensory_perceptions": {
                        "sight": "Celeste's black leather gloves dropping onto oak beside Paris Stub #NL-1791-09 and Ingrid Steiner's scan.",
                        "hearing": "Canal water slapping ice-rimmed brick outside.",
                        "touch_and_kinesthetics": "Beat 59 palm scar resting calm on the oak edge.",
                        "smell": "Beeswax, fresh printer paper, faint Parisian iris perfume.",
                        "taste": "Bitter black tea.",
                    },
                    "triggered_memories": ["Standing on King Street Wharf in 1986 believing a clever dark shortcut solved everything."],
                    "emotions": {
                        "surface_emotion": "unmoved_serene_command",
                        "hidden_underlying_emotion": "quiet_recognition_of_how_far_she_has_walked_since_beat_1",
                    },
                    "needs": ["Get crisp rest ahead of Monday 10:00 AM CET", "Verify Mevrouw Verhoeven's safe arrival at Scheepvaartkwartier"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries of unilateral enforcement muscle memory clashing with Beat 120's censure reality.",
                    "whole_life_pressure": "Her Paris bank trustees scheduled a noon Monday solvency vote right after Rotterdam's sitting.",
                    "sensory_perceptions": {
                        "sight": "Gabriel's steady face beside Katarina's calm eyes across three crisp archival proofs.",
                        "hearing": "Canal wind rattling frosted leaded panes.",
                        "touch_and_kinesthetics": "Leather gloves sliding slowly off her cool fingers.",
                        "smell": "Old vellum, ink, cold rain.",
                        "taste": "Reluctant concession.",
                    },
                    "triggered_memories": ["Watching uncompelled Etienne Vasseur step up from the back row in New Orleans to save her bank."],
                    "emotions": {
                        "surface_emotion": "cold_dry_concession",
                        "hidden_underlying_emotion": "grudging_respect_for_katarinas_nerve",
                    },
                    "needs": ["Win Monday 10:00 AM CET cleanly and unfreeze her 1919 Paris bank before noon"],
                    "intentions": "Stand beside Gabriel tomorrow morning holding Paris Stub #NL-1791-09 and Exception Two ready.",
                    "internal_monologue": "Infuriating pair. Gabriel is right about one thing: jumping Weiss in an alley hands Alois Gruber my Paris bank before coffee cools. Very well, Katarina Petrova. Let us see your daylight miracle open steel at ten o'clock sharp.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Grounded steadiness holding their alliance together without arrogance.",
                    "whole_life_pressure": "Checking his Beat 1 silver watch as 10:20 PM ticks past.",
                    "sensory_perceptions": {
                        "sight": "Celeste setting her black leather gloves beside the Paris folio.",
                        "hearing": "Distant Dutch bell chiming the quarter hour.",
                        "touch_and_kinesthetics": "Cream Exception Two card solid in his coat pocket beside Marcel's loupe.",
                        "smell": "Warm oak and lamp oil.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Holding Savannah's steel safe unbroken through Hofmann's rain in Beat 114."],
                    "emotions": {
                        "surface_emotion": "steady_unflappable_resolve",
                        "hidden_underlying_emotion": "fierce_trust_in_katarina",
                    },
                    "needs": ["Ensure everyone walks into Scheepvaartkwartier sharp at 10:00 AM CET"],
                    "intentions": "Double-check all three folders and turn in cleanly for Monday morning.",
                    "internal_monologue": "Celeste took off the gloves. Tomorrow at ten we face Van Dijk, Weiss, and De Groot with real Dutch ink, real Austrian bookbinding, and zero mortal minds touched.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henrik_lindholm",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Impartial Bernese rigor reviewing Beatrice Moreau's freshly transmitted scan of Ingrid Steiner's 1791 rubbing.",
                    "whole_life_pressure": "Chairing a packed Monday morning Geneva bench alongside Grafin Mathilde von Sternberg.",
                    "sensory_perceptions": {
                        "sight": "Heinrich Bruckner's 1791 cancelled subrogation margin sharp under his brass loupe in Bern.",
                        "hearing": "Alpine sleet against chamber glass.",
                        "touch_and_kinesthetics": "Silver spectacles resting cool across his bridge.",
                        "smell": "Swiss cedar and sealing wax.",
                        "taste": "Mild herbal tea.",
                    },
                    "triggered_memories": ["Examining Marcel's cold-wax cast under kerosene light on Tybee Lazaretto Dock in Beat 57."],
                    "emotions": {
                        "surface_emotion": "scrupulous_judicial_attention",
                        "hidden_underlying_emotion": "dry_amusement_at_vienna_being_caught_with_a_cancelled_deed_again",
                    },
                    "needs": ["Verify wet-ink Acquittance #NL-1791-09 physically on Rotterdam's live camera Monday at 10:00 AM CET"],
                    "intentions": "Open Monday's live Geneva-Rotterdam-Savannah link strictly on the dot of ten.",
                    "internal_monologue": "Frau Ingrid Steiner's 1791 rag-paper rubbing matches Heinrich Bruckner's hand down to the quill nib. Tomorrow morning at ten sharp Willem van Dijk and Konrad Weiss will have some remarkably brisk explaining to do.",
                    "offscreen_activity": "Logs Beatrice Moreau's certified transmission of Frau Ingrid Steiner's 1791 watermark rubbing onto Geneva's Monday 10:00 AM CET docket alongside Grafin Mathilde von Sternberg.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_218_script},
        "player_handoff": {
            "active_dilemma": "Celeste has shelved her dark-alley ambush and locked into your exact Exception Two choreography alongside Gabriel twelve hours before Rotterdam's Admiralty Vault unbolts.",
            "prompt": "How do you step into Scheepvaartkwartier Admiralty Vault at Monday 10:00 AM CET before live Geneva cameras, uncompelled Curator Verhoeven, Van Dijk, Weiss, and Hendrikus de Groot?",
        },
    }

    # =========================================================================
    # BEAT 219: Scheepvaartkwartier Admiralty Vault - Unbolting the Steel
    # =========================================================================
    move_219 = (
        "Advancing eleven hours and forty-five minutes to Monday morning, January 11, 2027 at "
        "10:00 AM CET (4:00 AM EST / 3:00 AM CST), I step openly under my sole true legal name, "
        "Katarina Petrova, beside Gabriel and censured Celeste into the vaulted iron-and-oak "
        "outer chamber of Rotterdam's Scheepvaartkwartier Admiralty Vault. Checking that "
        "uncompelled Curator Mevrouw Annelies Verhoeven sits lawfully in the public witness "
        "gallery holding Rotterdam's certified 1791 Foundry Register while Senior Assessor Henrik "
        "Lindholm, Grafin Mathilde von Sternberg, Sovereign Eighth Peer Helena, Beatrice Moreau, "
        "and Camille Bouchard-Dupre watch live across twin monitors, I hold razor-still as Willem "
        "van Dijk unbolts the outer steel doors and Konrad Weiss moves for Admiralty Statutory "
        "Forfeiture."
    )

    beat_219_script = (
        "INT. ROTTERDAM SCHEEPVAARTKWARTIER ADMIRALTY VAULT - MORNING (MONDAY, JAN 11, 2027 - 10:00 AM CET / 4:00 AM EST)\n\n"
        "Heavy seventeenth-century iron bolts retract with a deep metallic groan. Willem van Dijk "
        "swings the outer vault doors wide beside an conspicuously empty shelf tagged DE MAAS "
        "1790 while Chief Vault Keeper Hendrikus de Groot stands rigid beside the locked Inner "
        "Dual-Lock Delfshaven Strongbox. In the public witness rail sits uncompelled Curator "
        "Mevrouw Annelies Verhoeven gripping her certified museum folio. "
        + sc(
            "W",
            "location",
            "rotterdam_admiralty_vault",
            75,
            {
                "atmosphere": "iron_vaulted_north_sea_crucible_under_three_continent_live_camera",
                "access_security": "outer_steel_unbolted_inner_delfshaven_strongbox_locked_zero_mortals_compelled",
            },
            "Willem van Dijk unbolted Rotterdam's outer Scheepvaartkwartier Admiralty Vault before live Geneva and Savannah cameras",
        )
        + "\n\nVAN DIJK\n"
        "Ten o'clock sharp, Senior Assessor Lindholm and Sovereign Eighth Peer Bouchard. Observe "
        "Rotterdam's full compliance with our fourteen-day compact: outer steel unbolted cleanly, "
        "zero sanctuaries touched, and the open De Maas shelf empty because Acquittance NL-1791-09 "
        "sits lawfully inside our Inner Dual-Lock Strongbox under Vienna's 1791 Co-Custody Rider. "
        "Herr Weiss holds the floor.\n\n"
        "Konrad Weiss steps crisply before Geneva's green camera lamp, tapping his black-waxed "
        "1791 Haus Bruckner Subrogation Deed beside a fresh red forfeiture writ.\n\n"
        "WEISS\n"
        "Under Director Alois Gruber's seal and authentic 1791 Maritime Subrogation, Vienna "
        "formally declines to turn the second strongbox key and moves immediately for Admiralty "
        "Statutory Forfeiture! "
        + sc(
            "M",
            "person_or_agent",
            "npc_konrad_weiss",
            25,
            {
                "location": "rotterdam_admiralty_vault",
                "emotional": "razor_confident_leverage -> icy_triumphant_escalation",
                "knowledge_gained": "moved_admiralty_statutory_forfeiture_live_before_henrik_lindholm",
            },
            "Konrad Weiss moved for Admiralty Statutory Forfeiture blocking the inner Delfshaven strongbox before Lake Geneva",
        )
        + " Savannah failed to extinguish Rotterdam's salvage claim at the outer shelf; therefore "
        "Madame Celeste's attached 1919 Paris Merchant Bank forfeits straight into joint "
        "Rotterdam-Vienna receivership, and twenty-two percent of Savannah's European endowment "
        "wires lock permanently!\n\n"
        "STERNBERG (V.O.)\n"
        "Not so fast, Konrad Weiss! House Sternberg is watching live from Vienna beside Henrik "
        "Lindholm! You cannot invoke Statutory Forfeiture off a subrogation deed when Sovereign "
        "Eighth Peer Bouchard just entered a certified 1791 Heinrich Bruckner rag-paper rubbing "
        "showing your own bank cancelled that subrogation five days after Paris paid!\n\n"
        "WEISS\n"
        "A private pencil rubbing brought from a retired bookbinder's drawer proves nothing against "
        "authentic black Haus Bruckner wax, Grafin! Without the wet-ink original Acquittance "
        "NL-1791-09 lying physically beneath Assessor Lindholm's lens right now, my co-custody "
        "veto stands!\n\n"
        "HELENA (V.O.)\n"
        "Look at Chief Vault Keeper Hendrikus de Groot standing three feet behind your shoulder, "
        "Herr Weiss! Ask him why Rotterdam's own public Delfshaven curator is sitting in the "
        "gallery holding page twelve of his 1791 register!\n\n"
        "LINDHOLM (V.O.)\n"
        "Order on the wire! Katarina Petrova, Rotterdam opened its outer vault and Vienna invoked "
        "Statutory Forfeiture. You have sixteen minutes before my Bernese gavel rules on the "
        "subrogation lock. Speak cleanly."
    )

    beat_219 = {
        "turn_metadata": {
            "beat_id": 219,
            "scene_title": "Unbolting the Scheepvaartkwartier Steel",
            "location_id": "rotterdam_admiralty_vault",
            "in_world_timestamp": "2027-01-11T09:00:00Z",
            "in_world_day_label": "Monday, Jan 11, 2027 - 10:00 AM CET / 4:00 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 45 minutes",
            "calendar_check": "Advances monotonically +11h45m from Beat 218 (2027-01-10T21:15:00Z -> 2027-01-11T09:00:00Z, Mon Jan 11, 10:00 AM CET / 4:00 AM EST). Day-of-week verified: Jan 11, 2027 is Monday.",
            "why_cut_here": "Sets the full Act II vault crucible live across three continents as Van Dijk unbolts outer steel, Konrad Weiss triggers Admiralty Statutory Forfeiture dismissing Ingrid Steiner's rubbing, and Henrik Lindholm starts a sixteen-minute Bernese clock straight into De Groot's trigger.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad Weiss wants Henrik Lindholm to stamp Admiralty Statutory Forfeiture seizing Celeste's Paris bank before the inner strongbox opens; Katarina needs Acquittance #NL-1791-09 physically under Geneva's camera inside sixteen minutes.",
                    "what_if_they_fail": "Celeste loses her 1919 Paris Merchant Bank into joint Vienna-Rotterdam receivership and 22% of Bi-River Endowment European conservation wires lock.",
                    "why_now": "Henrik Lindholm just set a live sixteen-minute gavel deadline inside the open vault.",
                },
                "value_charge_flip": "archival_advantage: + -> statutory_forfeiture_precipice",
                "active_opposition_and_clock": "16-minute Geneva gavel window inside Scheepvaartkwartier Admiralty Vault; Van Dijk's 1602 VOC Seal waiting in his coat.",
                "someone_behaves_badly": "Konrad Weiss sneers publicly at Frau Ingrid Steiner's 1791 craft rubbing in front of Lake Geneva and demands immediate seizure of Celeste's Paris bank.",
            },
            "core_problem": "IS: Even with Ingrid Steiner's 1791 cancellation rubbing and Mevrouw Verhoeven sitting in the gallery, Weiss's black wax technically blocks the inner strongbox unless wet-ink Acquittance #NL-1791-09 hits camera; SHOULD: Hendrikus de Groot's 1698 Dutch bookkeeping honor forces the inner steel open.",
            "pressure_and_dilemma": "Triggering De Groot cleanly will draw Van Dijk's 1602 VOC Seal Exception One immediately, demanding razor-sharp timing from Gabriel, Celeste, and uncompelled Curator Verhoeven.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Weiss invokes Admiralty Statutory Forfeiture under Vienna-Rotterdam co-custody right on live Geneva cameras.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Savannah and Charleston watch live across Beatrice Moreau's chamber screen.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Van Dijk unbolted Rotterdam's outer vault on schedule while Weiss attempts to forfeit Celeste's attached Paris bank.",
                },
                {
                    "trigger_id": "trg_s4_degroot_delfshaven_acquittance_echo",
                    "status": "active_latent",
                    "targets": ["npc_hendrikus_de_groot"],
                    "interaction_or_collision": "Condition met: Van Dijk and Weiss opened the outer vault and invoked Vienna's 1791 Subrogation Deed to block the inner strongbox; poised to fire on Katarina's cue.",
                },
            ],
            "who_knows_what": {
                "npc_konrad_weiss": {
                    "knows": [
                        "Henrik Lindholm requires physical production of wet-ink Acquittance #NL-1791-09 inside sixteen minutes",
                        "Van Dijk stands ready beside him with the 1602 VOC Seal",
                    ],
                    "falsely_believes": ["Hendrikus de Groot will never defy Vienna's black wax in front of his own Syndic"],
                    "hides": ["Impatient glee expecting Celeste's 1919 Paris bank to fall into Haus Bruckner's lap before 10:30 AM"],
                    "must_not_know": ["That Katarina planted trg_s4_degroot_delfshaven_acquittance_echo on De Groot Friday evening"],
                },
                "npc_annelies_verhoeven": {
                    "knows": [
                        "She holds Rotterdam's certified public 1791 Delfshaven Foundry Register page twelve ready to present",
                        "Vienna's envoy just dismissed historical Dutch evidence as private scrap",
                    ],
                    "falsely_believes": ["She is witnessing an outrageous private international shipping arbitration"],
                    "hides": ["Fierce Dutch scholar's indignation ready to step forward the instant the chair gives her the floor"],
                    "must_not_know": ["Anything supernatural about De Groot's compulsion or the immortals present"],
                },
            },
            "cause_and_effect": "Beat 218 locked Celeste, Gabriel, and Katarina into their Monday daylight plan -> Because Van Dijk unbolted the outer vault and Weiss invoked Admiralty Statutory Forfeiture dismissing Ingrid Steiner's rubbing -> Henrik Lindholm opens a sixteen-minute window putting Katarina face to face with armed Hendrikus de Groot.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_konrad_weiss",
                    "obvious_cliche_reaction": "Crumble instantly upon hearing Ingrid Steiner's watermark rubbing mentioned.",
                    "original_chosen_reaction": "Dismiss the pencil rubbing crisply on strict evidentiary rules, insisting only physical wet-ink Acquittance #NL-1791-09 under Geneva's camera can stop Statutory Forfeiture.",
                    "new_light_reframe": "Forces Katarina to actually execute her vault-collision gambit rather than winning cheaply off a fax.",
                    "voice_fingerprint_check": "Ice-cold Ringstrasse litigator exploiting formal evidentiary burden.",
                },
                {
                    "character_id": "npc_henrik_lindholm",
                    "obvious_cliche_reaction": "Take Katarina's side immediately because he likes her from Tybee Dock.",
                    "original_chosen_reaction": "Maintain strict Bernese neutrality and put a real sixteen-minute gavel clock on Katarina to produce physical proof.",
                    "new_light_reframe": "Preserves Henrik Lindholm's incorruptible Season 1-3 institutional voice.",
                    "voice_fingerprint_check": "Clipped, impartial Swiss jurist measuring time and primary vellum.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Razor-still chamber focus; zero glance toward uncompelled Mevrouw Verhoeven.",
                    "whole_life_pressure": "Cold stone air rising through her boots inside the 17th-century underground chamber.",
                    "sensory_perceptions": {
                        "sight": "Empty outer shelf, De Groot's heavy brass key ring, Van Dijk's gloved hand hovering near his breast pocket.",
                        "hearing": "Henrik Lindholm's Bernese ruling echoing off iron vault walls.",
                        "touch_and_kinesthetics": "Beat 59 scarred palm steady on the cold slate rail.",
                        "smell": "Cold iron, damp stone, sealing wax.",
                        "taste": "Crisp dry air.",
                    },
                    "triggered_memories": ["Standing across Commissioner Rutledge's brass rail in Beat 203 sixteen minutes before Bram Vermeer broke open."],
                    "emotions": {
                        "surface_emotion": "ice_clear_poise",
                        "hidden_underlying_emotion": "coiled_surgical_focus",
                    },
                    "needs": ["Fire trg_s4_degroot_delfshaven_acquittance_echo cleanly without touching a single mortal", "Brace for Van Dijk's 1602 VOC Seal"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Coiled parity keeping Camille's 1791 ironwork rubbing and the cream Exception Two card ready in his coat.",
                    "whole_life_pressure": "Watching Van Dijk's left breast pocket where the 1602 VOC Seal waits.",
                    "sensory_perceptions": {
                        "sight": "Hendrikus de Groot's stiff jaw beside the locked inner iron box.",
                        "hearing": "Helena's sharp voice over Savannah's monitor.",
                        "touch_and_kinesthetics": "Camille's rubbing tube and Exception Two card warm in his palm.",
                        "smell": "Rusting iron and cold slate.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Stepping beside Helena on East Bay Street in Beat 204 to snap Bram Vermeer free."],
                    "emotions": {
                        "surface_emotion": "watchful_calm",
                        "hidden_underlying_emotion": "fierce_readiness_for_the_collision",
                    },
                    "needs": ["Hit Exception Two with Celeste the instant Acquittance #NL-1791-09 lands under camera"],
                    "intentions": "Step one half-pace closer to Celeste so both are ready the second Van Dijk draws the 1602 seal.",
                    "internal_monologue": "Sixteen minutes on Lindholm's clock. Van Dijk's hand is already hovering near his inner pocket. The second De Groot slams that wet-ink page down, Celeste and I hit Exception Two.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four hundred years of Parisian banking pride burning bright beside Paris Stub #NL-1791-09.",
                    "whole_life_pressure": "Her Paris bank trustees' noon solvency vote less than two hours away.",
                    "sensory_perceptions": {
                        "sight": "Weiss's smug face under Geneva's lamp beside her open leather folio.",
                        "hearing": "Mathilde von Sternberg challenging Weiss from Vienna.",
                        "touch_and_kinesthetics": "1791 Paris Stub #NL-1791-09 crisp between bare fingertips.",
                        "smell": "Cold stone and wax.",
                        "taste": "Sharp adrenaline.",
                    },
                    "triggered_memories": ["Standing on Vienna's marble floor in Beat 118 pressing her signet to 1711 wax."],
                    "emotions": {
                        "surface_emotion": "glacial_coiled_defiance",
                        "hidden_underlying_emotion": "electric_anticipation",
                    },
                    "needs": ["Keep Paris Stub #NL-1791-09 ready beside Gabriel for Exception Two"],
                    "intentions": "Hold fire until Katarina triggers De Groot and Van Dijk reveals his 1602 seal.",
                    "internal_monologue": "Look at Weiss smiling like he already owns Rue Saint-Honore. Sixteen minutes, darling; light the fuse under that Dutch archivist.",
                },
                {
                    "character_id": "npc_willem_van_dijk",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Arctic Dutch composure waiting for Katarina's exact stroke.",
                    "whole_life_pressure": "Keeping the heavy gold 1602 VOC Seal and Weiss's 1791 Warrant aligned inside his wool coat.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm gaze pivoting toward Hendrikus de Groot.",
                        "hearing": "Lindholm's sixteen-minute clock ticking across the chamber.",
                        "touch_and_kinesthetics": "Cold gold 1602 VOC seal solid against his gloved thumb.",
                        "smell": "Old iron and sea damp.",
                        "taste": "Dry composure.",
                    },
                    "triggered_memories": ["Watching Katarina break Bram Vermeer open in Charleston exactly seven days ago."],
                    "emotions": {
                        "surface_emotion": "unruffled_patrician_poise",
                        "hidden_underlying_emotion": "calculated_readiness_for_his_reverse_endorsement_trap",
                    },
                    "needs": ["Trip Exception One if De Groot breaks rank, then spring the reverse endorsement on #NL-1791-09"],
                    "intentions": "Watch De Groot's hand closely and let Katarina step into the inner vault's deeper secret.",
                    "internal_monologue": "She is looking straight at Hendrikus now, just as she looked at Bram Vermeer in Charleston. Let her pull NL-1791-09 into the light if she dares; the 1602 seal buys me the pause, and the back of that parchment buys Rotterdam the war.",
                },
                {
                    "character_id": "npc_hendrikus_de_groot",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "trg_s4_degroot_delfshaven_acquittance_echo coiled tight inside his authentic 1698 Delfshaven pride as Weiss sneers at Dutch archives.",
                    "whole_life_pressure": "Heavy brass inner-strongbox key burning cold against his right thumb.",
                    "sensory_perceptions": {
                        "sight": "Weiss calling Rotterdam's 1791 records meaningless scrap beside his locked Delfshaven box.",
                        "hearing": "Helena pointing straight at him over the Savannah speaker.",
                        "touch_and_kinesthetics": "Brass key notched hard against his palm.",
                        "smell": "Austrian black wax and old vellum.",
                        "taste": "Hot Dutch outrage.",
                    },
                    "triggered_memories": ["Katarina speaking 'Geen Penning Zonder Kwitantie' in Delfshaven fog Friday evening."],
                    "emotions": {
                        "surface_emotion": "rigid_simmering_indignation",
                        "hidden_underlying_emotion": "overwhelming_urge_to_set_the_paid_ledger_straight",
                    },
                    "needs": ["Defend Rotterdam's spotless 1698 ledger honor against Viennese lies"],
                    "intentions": "Wait one heartbeat on protocol until Katarina's question cracks his restraint.",
                    "internal_monologue": "Calling Dutch foundry books scrap right inside my own vault! And waving a cancelled Vienna paper while twenty-two thousand honest guilders sit paid right inside my brass box!",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_219_script},
        "player_handoff": {
            "active_dilemma": "Konrad Weiss just moved for Admiralty Statutory Forfeiture seizing Celeste's Paris bank unless wet-ink Acquittance #NL-1791-09 hits Henrik Lindholm's live camera inside sixteen minutes.",
            "prompt": "How do you fire trg_s4_degroot_delfshaven_acquittance_echo cleanly while bracing for Willem van Dijk's 1602 VOC Charter Seal Exception One?",
        },
    }

    # =========================================================================
    # BEAT 220: Scheepvaartkwartier Admiralty Vault - The 1602 Charter Seal Collides
    # =========================================================================
    move_220 = (
        "Holding completely motionless sixteen minutes into the sitting at Monday 10:16 AM CET "
        "without glancing once toward uncompelled Mevrouw Annelies Verhoeven in the public "
        "gallery, I keep my Beat 59 scarred left palm flat on the cold slate rail and ask Chief "
        "Vault Keeper Hendrikus de Groot calmly across the vault whether 'Geen Penning Zonder "
        "Kwitantie' truly permits a Vienna diplomatic courier to bury Rotterdam's own paid 1791 "
        "Delfshaven ledger behind Austrian black wax. As trg_s4_degroot_delfshaven_acquittance_echo "
        "fires live and De Groot slams wet-ink Acquittance #NL-1791-09 onto Henrik Lindholm's "
        "camera lectern, I stay razor-still watching Willem van Dijk strike back with Rotterdam's "
        "gold 1602 VOC Admiralty Chamber Charter Seal beside Konrad Weiss's authentic wet-ink "
        "1791 Co-Custody Warrant to trip Exception One."
    )

    beat_220_script = (
        "INT. ROTTERDAM SCHEEPVAARTKWARTIER ADMIRALTY VAULT - MORNING (MONDAY, JAN 11, 2027 - 10:16 AM CET / 4:16 AM EST)\n\n"
        "Hendrikus de Groot's hand halts dead over the outer register. Snapping his heavy brass "
        "Delfshaven key straight into the Inner Dual-Lock Strongbox, he wrenches the iron lid "
        "wide and lays the authentic wet-ink 1791 Delfshaven Acquittance NL-1791-09 squarely "
        "beneath Geneva's glowing camera lamp! "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s4_degroot_delfshaven_acquittance_echo",
            100,
            {
                "activation_status": "firing",
                "intensity_level": "peak_delfshaven_acquittance_exposure_vs_1602_voc_seal",
            },
            "trg_s4_degroot_delfshaven_acquittance_echo fired live forcing Hendrikus de Groot to produce wet-ink Acquittance #NL-1791-09 before Van Dijk tripped Exception One",
            trigger_id="trg_s4_degroot_delfshaven_acquittance_echo",
            targets=["npc_hendrikus_de_groot"],
        )
        + "\n\nDE GROOT\n"
        "No! Geen Penning Zonder Kwitantie! Nobody stands inside my vault calling Delfshaven's "
        "paid books scrap for Vienna's convenience! Read the wet ink yourself, Assessor Lindholm: "
        "Delfshaven Acquittance NL-1791-09, twenty-two thousand Dutch guilders received in full "
        "March fourteenth, 1791 via Paris Merchant Transfer from Clarisse Bouchard! "
        + sc(
            "W",
            "object",
            "obj_1791_delfshaven_acquittance_original",
            100,
            {
                "spatial_location": "rotterdam_admiralty_vault_geneva_camera_lectern",
                "physical_condition": "authentic_wet_ink_1791_delfshaven_acquittance_nl_1791_09_bearing_van_dijk_double_ledger_postscript_and_hidden_reverse_endorsement",
                "ownership_possession": "exposed_live_under_henrik_lindholm_camera_by_hendrikus_de_groot",
            },
            "Wet-ink 1791 Delfshaven Acquittance #NL-1791-09 hit Geneva's live camera proving Clarisse paid 22,000 guilders in full",
        )
        + " And read Willem van Dijk's own suppressed 1791 margin note right below my stamp: "
        "'De Maas General Average fully discharged; retain unindexed for future Atlantic levy!'\n\n"
        "CELESTE\n"
        "Caught in his own eighteenth-century ink on live camera! Assessor Lindholm, my 1791 "
        "Paris Counterfoil Stub matches wet-ink Acquittance NL-1791-09 down to the quill stroke! "
        "Konrad Weiss's Statutory Forfeiture is fraud!\n\n"
        "WEISS\n"
        "Close that iron drawer immediately, keeper! You broke co-custody protocol!\n\n"
        "Not a shred of heat cracks Willem van Dijk's glacial Dutch poise. Gliding two measured "
        "paces forward, he slams Rotterdam's gleaming gold 1602 VOC Admiralty Chamber Charter Seal "
        "directly beside Konrad Weiss's authentic wet-ink 1791 Vienna-Rotterdam Co-Custody "
        "Warrant dead inside Hendrikus de Groot's line of sight!\n\n"
        "VAN DIJK\n"
        "Surgical Friday dusk on Delfshaven quay, Katarina Petrova, just like King Street Wharf! "
        "Now look straight down at the slate, Hendrikus: Rotterdam's 1602 VOC Admiralty Chamber "
        "Charter Seal paired with Vienna's authentic wet-ink 1791 Co-Custody Warrant! "
        + sc(
            "W",
            "object",
            "obj_1602_voc_admiralty_seal",
            75,
            {
                "spatial_location": "rotterdam_admiralty_vault_slate_lectern",
                "physical_condition": "authentic_gold_1602_voc_charter_seal_paired_with_1791_co_custody_warrant",
                "ownership_possession": "invoked_by_willem_van_dijk_tripping_degroot_exception_one",
            },
            "Willem van Dijk invoked Rotterdam's 1602 VOC Charter Seal beside Weiss's 1791 Co-Custody Warrant tripping Exception One",
        )
        + " Statutory Admiralty Charter priority suspends your disclosure immediately; seal "
        "Acquittance NL-1791-09 back inside that iron box!\n\n"
        "Hendrikus de Groot snaps board-stiff, both hands clamping mechanically over the exposed "
        "1791 vellum to sweep it straight back into the dark strongbox.\n\n"
        "DE GROOT\n"
        "1602 VOC Charter Seal and authentic 1791 Co-Custody Warrant verified! I retract my "
        "unauthorized inner-box inspection as privileged Admiralty archive!\n\n"
        "GABRIEL\n"
        "Too late to wipe twenty-two thousand guilders off Lake Geneva's lens, Willem! Celeste, "
        "step straight onto the slate rail with Paris Stub NL-1791-09 right now! Exception Two!"
    )

    beat_220 = {
        "turn_metadata": {
            "beat_id": 220,
            "scene_title": "The 1602 Charter Seal Collides",
            "location_id": "rotterdam_admiralty_vault",
            "in_world_timestamp": "2027-01-11T09:16:00Z",
            "in_world_day_label": "Monday, Jan 11, 2027 - 10:16 AM CET / 4:16 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "16 minutes",
            "calendar_check": "Advances monotonically +16m from Beat 219 (2027-01-11T09:00:00Z -> 2027-01-11T09:16:00Z, Mon Jan 11, 10:16 AM CET / 4:16 AM EST).",
            "why_cut_here": "Executes the full live collision of trg_s4_degroot_delfshaven_acquittance_echo: De Groot exposes wet-ink Acquittance #NL-1791-09 and Van Dijk's suppressed double-ledger postscript on Geneva camera before Van Dijk slams down Rotterdam's 1602 VOC Seal + Weiss's 1791 Warrant to trip Exception One.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina forces wet-ink Acquittance #NL-1791-09 physically under Henrik Lindholm's live lens; Van Dijk invokes Rotterdam's 1602 VOC Charter Seal to snap the inner drawer shut before Geneva can certify it.",
                    "what_if_they_fail": "De Groot re-locks Acquittance #NL-1791-09 as privileged archive and Weiss's Statutory Forfeiture stands.",
                    "why_now": "Sixteen minutes just hit zero on Lindholm's clock and De Groot's stiff hands are closing around the vellum right now.",
                },
                "value_charge_flip": "vienna_forfeiture_grip: - -> explosive_vault_collision",
                "active_opposition_and_clock": "Split-second race before De Groot locks Acquittance #NL-1791-09 back inside iron; Gabriel and Celeste stepping up for Exception Two.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: trg_s4_degroot_delfshaven_acquittance_echo succeeded in putting wet-ink Acquittance #NL-1791-09 under Geneva's camera, yet Van Dijk's 1602 VOC Seal just tripped Exception One locking De Groot's hands onto the page; SHOULD: Exception Two plus uncompelled Curator Verhoeven and Ingrid Steiner's 1791 rubbing break the deadlock clean.",
            "pressure_and_dilemma": "Katarina must release De Groot completely via Exception Two right in front of Willem van Dijk, trusting daylight proof rather than keeping an immortal on a string.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Van Dijk's own 1791 suppressed margin note ('De Maas General Average fully discharged') hits Lake Geneva's permanent screen.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Zero innocent mortals touched anywhere in Rotterdam or South Carolina.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Wet-ink Acquittance #NL-1791-09 physically reached Henrik Lindholm's live lens inside Scheepvaartkwartier Vault.",
                },
                {
                    "trigger_id": "trg_s4_degroot_delfshaven_acquittance_echo",
                    "status": "firing",
                    "targets": ["npc_hendrikus_de_groot"],
                    "interaction_or_collision": "Fired live exposing Acquittance #NL-1791-09; instantly collided with Exception One (1602 VOC Seal + Weiss's 1791 Warrant); Gabriel and Celeste moving to invoke Exception Two next beat.",
                },
            ],
            "who_knows_what": {
                "npc_willem_van_dijk": {
                    "knows": [
                        "Katarina planted a conditional rule on Hendrikus de Groot Friday evening",
                        "His 1602 VOC Charter Seal + Weiss's 1791 Warrant just tripped Exception One cleanly",
                    ],
                    "falsely_believes": ["Katarina will panic at losing De Groot's compliance instead of releasing him openly"],
                    "hides": ["Total calm knowing the reverse side of Acquittance #NL-1791-09 holds his true Act II knockout card (sister ship De Schelde)"],
                    "must_not_know": ["That completely freed De Groot will turn on Van Dijk autonomously out of genuine 315-year-old Dutch outrage tomorrow"],
                },
                "npc_hendrikus_de_groot": {
                    "knows": [
                        "Wet-ink Acquittance #NL-1791-09 already sat directly under Geneva's camera",
                        "Van Dijk's 1602 VOC Seal locked his wrists mechanically onto the parchment",
                    ],
                    "falsely_believes": ["Admiralty Charter secrecy compels him to re-lock the strongbox right now"],
                    "hides": ["Furious bewilderment underneath the statutory freeze"],
                    "must_not_know": ["That Gabriel and Celeste are three seconds from snapping him 100% free via Exception Two"],
                },
            },
            "cause_and_effect": "Beat 219 opened a sixteen-minute Bernese gavel window -> Because Katarina spoke 'Geen Penning Zonder Kwitantie' across the slate -> trg_s4_degroot_delfshaven_acquittance_echo fires exposing wet-ink Acquittance #NL-1791-09 live before Van Dijk slams down Rotterdam's 1602 VOC Seal to trip Exception One.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_willem_van_dijk",
                    "obvious_cliche_reaction": "Lose his temper and shout at De Groot for betraying him.",
                    "original_chosen_reaction": "Compliment Katarina's Friday Delfshaven craft with arctic Dutch elegance while calmly tripping Exception One with his 1602 VOC Seal.",
                    "new_light_reframe": "Elevates Van Dijk as Katarina's sharpest intellectual antagonist yet, foreshadowing that he still holds a deeper card on the parchment.",
                    "voice_fingerprint_check": "Unruffled Dutch patrician speaking in surgical courtesy and 1602 maritime charter seals.",
                },
                {
                    "character_id": "npc_hendrikus_de_groot",
                    "obvious_cliche_reaction": "Robotically recite legal boilerplate without character heat.",
                    "original_chosen_reaction": "Burst out with authentic 315-year-old Dutch outrage exposing Van Dijk's own suppressed 1791 margin before snapping rigid strictly under 1602 charter priority.",
                    "new_light_reframe": "Makes both the firing and the Exception One freeze feel psychologically rooted in who De Groot actually is.",
                    "voice_fingerprint_check": "Gruff Delfshaven archivist oscillating between fiery bookkeeping honor and rigid charter obedience.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Total calm watching Van Dijk's 1602 VOC Seal land exactly where De Groot warned it would Friday dusk.",
                    "whole_life_pressure": "Cold iron scent filling the vaulted room under bright camera lamps.",
                    "sensory_perceptions": {
                        "sight": "Wet-ink Acquittance #NL-1791-09 gleaming under Geneva's camera beside Van Dijk's heavy gold 1602 seal.",
                        "hearing": "Celeste's sharp French triumph and Gabriel calling Exception Two.",
                        "touch_and_kinesthetics": "Hands open and relaxed on the slate edge.",
                        "smell": "Old vellum, iron dust, cold sealing wax.",
                        "taste": "Sharp dry air.",
                    },
                    "triggered_memories": ["Standing still on East Bay Street in Beat 204 as Helena and Gabriel dissolved Bram Vermeer cleanly."],
                    "emotions": {
                        "surface_emotion": "serene_unblinking_control",
                        "hidden_underlying_emotion": "sharp_curiosity_at_why_van_dijk_still_looks_so_calm",
                    },
                    "needs": ["Yield cleanly to Gabriel and Celeste's Exception Two release", "Watch Van Dijk's hands closely around Acquittance #NL-1791-09"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Adrenaline disciplined into exact split-second coordination with Celeste.",
                    "whole_life_pressure": "Gripping Camille's 1791 iron rubbing and the cream Exception Two card cleanly without dropping a corner.",
                    "sensory_perceptions": {
                        "sight": "De Groot's stiff hands reaching to sweep #NL-1791-09 back into iron.",
                        "hearing": "Weiss barking orders across the vault.",
                        "touch_and_kinesthetics": "Camille's rubbing tube solid in his palm.",
                        "smell": "Iron and old wax.",
                        "taste": "Dry focus.",
                    },
                    "triggered_memories": ["Speaking Exception Two beside Helena in Charleston one week ago."],
                    "emotions": {
                        "surface_emotion": "razor_focused_command",
                        "hidden_underlying_emotion": "electric_confidence_in_their_teamwork",
                    },
                    "needs": ["Lay Camille's rubbing beside Celeste's Paris stub and dissolve De Groot cleanly to zero"],
                    "intentions": "Step straight to the slate rail with Celeste and speak Exception Two before the iron lid shuts.",
                    "internal_monologue": "The wet ink already hit Henrik Lindholm's camera. Now let us snap Hendrikus de Groot cleanly off the hook and let Mevrouw Verhoeven and Ingrid Steiner's rubbing bury Weiss for good.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Blazing Parisian vindication seeing her 1791 Paris bank ink corroborated on wet vellum.",
                    "whole_life_pressure": "Holding Paris Stub #NL-1791-09 steady beside Gabriel's stride.",
                    "sensory_perceptions": {
                        "sight": "Her 1791 Paris counterfoil matching De Groot's wet-ink sheet line for line.",
                        "hearing": "Gabriel calling her onto the slate rail.",
                        "touch_and_kinesthetics": "Paris Stub #NL-1791-09 crisp between her fingers.",
                        "smell": "Vellum and iron.",
                        "taste": "Sweet vindication.",
                    },
                    "triggered_memories": ["March 14, 1791 sealing her own Paris bank counterfoil for Clarisse Bouchard."],
                    "emotions": {
                        "surface_emotion": "glittering_triumph",
                        "hidden_underlying_emotion": "deep_relief_for_her_1919_paris_bank",
                    },
                    "needs": ["Execute Exception Two cleanly beside Gabriel and demand Lindholm's ruling"],
                    "intentions": "Step onto the rail and speak Katarina's release phrase verbatim.",
                    "internal_monologue": "Not one dark alley needed, and Willem's own 1791 margin just confessed in front of Bern. Here goes Savannah's precious release phrase.",
                },
                {
                    "character_id": "npc_willem_van_dijk",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Arctic calculation savoring the exact moment he flips Acquittance #NL-1791-09 face down.",
                    "whole_life_pressure": "Keeping Konrad Weiss calm so Vienna plays its appellate card right on cue.",
                    "sensory_perceptions": {
                        "sight": "Gabriel and Celeste stepping forward carrying Camille's rubbing and the Paris stub.",
                        "hearing": "De Groot's clipped statutory retraction.",
                        "touch_and_kinesthetics": "Gold 1602 VOC seal heavy on the slate.",
                        "smell": "Wax and stone.",
                        "taste": "Cold poise.",
                    },
                    "triggered_memories": ["March 1791 watching Katarina Petrova and Gabriel board De Schelde under Dutch safe-conduct."],
                    "emotions": {
                        "surface_emotion": "glacial_amused_mastery",
                        "hidden_underlying_emotion": "quiet_thrill_holding_the_sister_ship_reverse_endorsement",
                    },
                    "needs": ["Let them dissolve De Groot cleanly, concede De Maas gracefully, and flip #NL-1791-09 over to expose De Schelde"],
                    "intentions": "Keep one gloved thumb ready to turn Acquittance #NL-1791-09 face down under Henrik Lindholm's lens.",
                    "internal_monologue": "Let them free Hendrikus and celebrate Paris. Let Henrik unfreeze their precious endowment wires. Ten seconds after they exhale, I turn that parchment over and show Lake Geneva sister ship De Schelde.",
                },
                {
                    "character_id": "npc_hendrikus_de_groot",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Locked rigid inside Exception One collision between his 1698 motto and the 1602 VOC Charter Seal.",
                    "whole_life_pressure": "Pulse pounding behind his ears under the sudden statutory clamp.",
                    "sensory_perceptions": {
                        "sight": "Gold 1602 VOC seal glaring beside Vienna's wet-ink warrant.",
                        "hearing": "Gabriel and Celeste stepping briskly toward his strongbox.",
                        "touch_and_kinesthetics": "Stiff fingers gripping the crisp edges of #NL-1791-09.",
                        "smell": "Old vellum and metal.",
                        "taste": "Metallic tension.",
                    },
                    "triggered_memories": ["Standing on Delfshaven quay Friday evening under amber lantern light."],
                    "emotions": {
                        "surface_emotion": "rigid_statutory_freeze",
                        "hidden_underlying_emotion": "growing_shock_realizing_someone_touched_his_mind",
                    },
                    "needs": ["Release from the unnatural stiffness clamping his wrists"],
                    "intentions": "Pull #NL-1791-09 back unless Exception Two breaks the lock.",
                    "internal_monologue": "My own fingers locked onto the sheet the second Willem dropped that 1602 seal! What did that woman do to me in the fog on Friday?!",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_220_script},
        "player_handoff": {
            "active_dilemma": "Wet-ink Acquittance #NL-1791-09 just hit Geneva's live camera, yet Willem van Dijk tripped Exception One with Rotterdam's 1602 VOC Seal, freezing De Groot's hands around the page.",
            "prompt": "How do you yield the slate rail to Gabriel, Celeste, and uncompelled Curator Verhoeven to dissolve trg_s4_degroot_delfshaven_acquittance_echo cleanly on Exception Two and face whatever Willem van Dijk is still hiding?",
        },
    }

    return [
        (move_217, beat_217),
        (move_218, beat_218),
        (move_219, beat_219),
        (move_220, beat_220),
    ]


def _build_beats_221_to_224() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 221-224: Exception Two dissolving trg_s4_degroot_delfshaven_acquittance_echo
    cleanly to expired while lifting Celeste's Paris bank attachment and unfreezing Bi-River
    Endowment wires, followed by Van Dijk's bombshell 1791 reverse endorsement naming sister
    ship De Schelde and Katarina + Gabriel's joint 1791 Safe-Conduct Bond; earned consenting
    adult night in Veerhaven Canal Inn fading into Tuesday morning's Geneva alarm; planting
    trg_s4_deschelde_1791_appellate_seat_lock (168h -> Tue Jan 19) linking Rotterdam, Vienna,
    and Harriet Hollis's Charleston Marine Safety Fund; and Act II's Veerhaven balcony curtain
    as wholly uncompelled Hendrikus de Groot drops the 1791 De Schelde Antwerp Customs Vault
    lead forty-eight hours ahead of Gruber and Rochefort's Thursday transfer."""

    # =========================================================================
    # BEAT 221: Scheepvaartkwartier Admiralty Vault - Twenty-Two Thousand Guilders
    # =========================================================================
    move_221 = (
        "Stepping one clean pace back from the slate rail twelve minutes later at Monday "
        "10:28 AM CET with both hands open and zero compulsion touching a single mortal in the "
        "gallery, I yield the floor smoothly to Gabriel and Celeste as they lay Camille's "
        "certified 1791 Delfshaven ironwork rubbing flush beside Paris Counterfoil Stub "
        "#NL-1791-09 and speak Exception Two aloud, 'Delfshaven Foundry, March 1791, Twenty-Two "
        "Thousand Guilders,' dissolving trg_s4_degroot_delfshaven_acquittance_echo cleanly to "
        "expired. Watching uncompelled Curator Mevrouw Annelies Verhoeven step forward voluntarily "
        "with Rotterdam's public 1791 Foundry Register beside Frau Ingrid Steiner's 1791 "
        "cancellation scan, I brace sharply the instant Willem van Dijk turns wet-ink Acquittance "
        "#NL-1791-09 face down beneath Henrik Lindholm's live Geneva lens."
    )

    beat_221_script = (
        "INT. ROTTERDAM SCHEEPVAARTKWARTIER ADMIRALTY VAULT - MORNING (MONDAY, JAN 11, 2027 - 10:28 AM CET / 4:28 AM EST)\n\n"
        "Gabriel and Celeste stride cleanly to the slate lectern, pressing Camille's certified "
        "1791 Delfshaven rubbing flush against Paris Counterfoil Stub NL-1791-09 in full camera "
        "light. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s4_degroot_delfshaven_acquittance_echo",
            100,
            {
                "activation_status": "firing -> expired",
                "intensity_level": "dissolved_cleanly_to_zero_via_exception_two",
            },
            "Gabriel and Celeste spoke Exception Two beside Camille's rubbing and Paris Stub #NL-1791-09, dissolving Hendrikus de Groot cleanly to expired",
            trigger_id="trg_s4_degroot_delfshaven_acquittance_echo",
            targets=["npc_hendrikus_de_groot"],
        )
        + "\n\nGABRIEL\n"
        "Delfshaven Foundry, March 1791, Twenty-Two Thousand Guilders! Keep your 1602 VOC seal "
        "dry, Willem; we are not hiding behind a vault keeper's wrist when Rotterdam's own museum "
        "curator is standing right behind you!\n\n"
        "Hendrikus de Groot blinks twice as every trace of mechanical rigidity drains completely "
        "out of his posture. Wholly clear-headed and uncompelled, he steps back from the slate "
        "staring in dark, silent Dutch outrage at both Van Dijk and Weiss. "
        + sc(
            "M",
            "person_or_agent",
            "npc_hendrikus_de_groot",
            50,
            {
                "location": "rotterdam_admiralty_vault",
                "emotional": "rigid_statutory_freeze -> stunned_autonomous_dutch_outrage",
                "psychological_defense": "compulsion_dissolved_cleanly_zero_residue_dutch_mind_wholly_free",
            },
            "Hendrikus de Groot's mind cleared 100% free via Exception Two with zero residue",
        )
        + " Uncompelled Curator Mevrouw Annelies Verhoeven steps crisply forward from the gallery "
        "laying Rotterdam's certified 1791 Foundry Register page twelve straight beside Helena's "
        "transmitted scan of Ingrid Steiner's 1791 Heinrich Bruckner cancellation rubbing.\n\n"
        "VERHOEVEN\n"
        "Public Rotterdam municipal record, Assessor Lindholm! Page twelve confirms twenty-two "
        "thousand Dutch guilders paid directly from Clarisse Bouchard's Paris Merchant Bank "
        "Stub NL-1791-09, corroborated verbatim by Heinrich Bruckner's cancelled 1791 Vienna "
        "watermark! Neither Rotterdam nor Vienna holds one unpaid cent on East Indiaman De Maas!\n\n"
        "LINDHOLM (V.O.)\n"
        "Authenticated under Geneva High Seat seal! Wet-ink Acquittance NL-1791-09 matches both "
        "Paris Stub NL-1791-09 and Rotterdam's municipal foundry roll! Konrad Weiss's Admiralty "
        "Statutory Forfeiture is DENIED! Effective immediately, Rotterdam's provisional attachment "
        "on Madame Celeste's 1919 Paris Merchant Bank is LIFTED, her Beat One-Twenty censure "
        "stays intact as signed, and European conservation wires of Savannah's Bi-River Endowment "
        "UNFREEZE today! "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            50,
            {
                "location": "rotterdam_admiralty_vault",
                "emotional": "glittering_triumph -> fierce_vindicated_relief",
                "knowledge_gained": "paris_1919_merchant_bank_attachment_lifted_and_endowment_wires_unfrozen_while_censure_intact",
            },
            "Henrik Lindholm lifted Rotterdam's provisional attachment on Celeste's 1919 Paris bank while keeping her Beat 120 censure intact",
        )
        + "\n\nCELESTE\n"
        "My Paris bank walks free before noon! Thank you, Mevrouw Verhoeven, and thank you, "
        "Frau Steiner! Better pack your black wax back up the Rhine, Konrad!\n\n"
        "Not one muscle twitches on Willem van Dijk's severe face. Wearing a thin, glacial Dutch "
        "smile, he reaches smoothly under Henrik Lindholm's camera lens and flips wet-ink "
        "Acquittance NL-1791-09 cleanly FACE DOWN, revealing dense 1791 Antwerp-Rotterdam "
        "Admiralty script stamped across the reverse! "
        + sc(
            "W",
            "object",
            "obj_1791_deschelde_reverse_endorsement",
            100,
            {
                "spatial_location": "rotterdam_admiralty_vault_geneva_camera_lectern",
                "physical_condition": "authentic_1791_reverse_endorsement_naming_sister_brigantine_de_schelde_savannah_foundry_deeds_and_katarina_gabriel_safe_conduct_bond",
                "ownership_possession": "exposed_under_live_geneva_camera_by_willem_van_dijk",
            },
            "Willem van Dijk flipped Acquittance #NL-1791-09 face down exposing the 1791 De Schelde reverse endorsement naming Katarina and Gabriel",
        )
        + "\n\nVAN DIJK\n"
        "Rotterdam concedes De Maas's twenty-two thousand guilders with compliments, Assessor "
        "Lindholm. Now kindly read the authentic March 1791 Reverse Endorsement stamped across the "
        "back of Clarisse's own receipt: 'Discharged strictly for hull De Maas; sister brigantine "
        "De Schelde remains under unsettled 1791 Antwerp-Rotterdam salvage bond carrying half of "
        "Savannah's founding foundry deeds PLUS an unlisted 1791 Dutch Safe-Conduct Bond co-signed "
        "in wet ink by Katarina Petrova AND Monsieur Gabriel!' Eight days remain until January "
        "nineteenth, Katarina; Vienna and Rotterdam hereby notice an emergency North Sea Appellate "
        "hearing tomorrow afternoon!"
    )

    beat_221 = {
        "turn_metadata": {
            "beat_id": 221,
            "scene_title": "Twenty-Two Thousand Guilders in Daylight",
            "location_id": "rotterdam_admiralty_vault",
            "in_world_timestamp": "2027-01-11T09:28:00Z",
            "in_world_day_label": "Monday, Jan 11, 2027 - 10:28 AM CET / 4:28 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "12 minutes",
            "calendar_check": "Advances monotonically +12m from Beat 220 (2027-01-11T09:16:00Z -> 2027-01-11T09:28:00Z, Mon Jan 11, 10:28 AM CET / 4:28 AM EST).",
            "why_cut_here": "Delivers a textbook HBO 'Yes, But At a Steep Cost' Season 4 Midpoint reversal: Exception Two cleanly dissolves De Groot to expired, Celeste's 1919 Paris bank and Bi-River Endowment wires are FREED today through uncompelled Dutch/Austrian craft, and then Van Dijk flips Acquittance #NL-1791-09 over to reveal the 1791 sister ship De Schelde carrying Clarisse's foundry deeds AND Katarina + Gabriel's joint 1791 Safe-Conduct Bond!",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina, Gabriel, and Celeste want De Groot freed cleanly and the De Maas attachment lifted; Willem van Dijk wants to pivot smoothly off his defeated 22,000-guilder claim into a far deadlier 1791 De Schelde sovereign challenge.",
                    "what_if_they_fail": "If they cannot prove De Schelde's 1791 landing discharge by Tue Jan 19, Vienna and Rotterdam claim a Joint North Sea Appellate Seat and cloud Savannah's foundry deeds.",
                    "why_now": "Acquittance #NL-1791-09 just landed under Henrik Lindholm's live lens, letting Van Dijk put its reverse endorsement straight onto Geneva's permanent docket.",
                },
                "value_charge_flip": "paris_bank_freed: + -> shocking_1791_sister_ship_ambush",
                "active_opposition_and_clock": "8 days remaining on trg_s4_rotterdam_general_average_escrow_lock (Tue Jan 19); emergency North Sea Appellate sitting noticed for Tue Jan 12 afternoon.",
                "someone_behaves_badly": "Willem van Dijk lets Celeste celebrate her Paris bank victory for ten full seconds before serenely flipping the wet-ink parchment over to blindside Katarina and Gabriel with their own 1791 signatures.",
            },
            "core_problem": "IS: Clarisse's De Maas debt is dead, Celeste's 1919 Paris bank is free, and Bi-River Endowment wires unfreeze for Ingrid Steiner's restoration work, YET sister ship De Schelde binds Katarina and Gabriel's own 1791 past directly into Vienna and Rotterdam's Appellate Seat bid; SHOULD: Facing 1791 honestly together breaks Van Dijk's second layer.",
            "pressure_and_dilemma": "Katarina and Gabriel must confront an unmentioned 1791 crossing they shared before they ever trusted each other, while countering Van Dijk and Gruber's Tuesday afternoon Geneva appellate filing.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Van Dijk shifts Rotterdam's 90-day North Sea salvage audit cleanly from discharged hull De Maas onto sister brigantine De Schelde's 1791 reverse endorsement.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Zero innocent mortals compelled across Charleston or Rotterdam; Harriet Hollis's Charleston docket stays poised to couple into Tuesday's appellate compact.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Paris 1919 bank attachment LIFTED and Bi-River Endowment European conservation wires UNFROZEN today (Celeste's Beat 120 censure intact); remaining 8 days through Tue Jan 19 now govern the De Schelde reverse endorsement inquiry.",
                },
                {
                    "trigger_id": "trg_s4_degroot_delfshaven_acquittance_echo",
                    "status": "expired_explicitly",
                    "targets": ["npc_hendrikus_de_groot"],
                    "interaction_or_collision": "Dissolved cleanly to expired via Exception Two spoken by Gabriel and Celeste beside Camille's rubbing and Paris Stub #NL-1791-09; Hendrikus de Groot is now 100% free and uncompelled.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Celeste's 1919 Paris bank is free and Savannah's European endowment wires just unfroze",
                        "Hendrikus de Groot walked free cleanly via Exception Two",
                        "Van Dijk just exposed the 1791 De Schelde reverse endorsement naming both Katarina Petrova and Gabriel",
                    ],
                    "falsely_believes": ["The 1791 De Schelde bond sank in the North Sea or lies buried beyond reach"],
                    "hides": ["Sharp jolt of memory recalling the freezing March 1791 crossing off Dover before either of them trusted a word the other spoke"],
                    "must_not_know": ["That completely uncompelled Hendrikus de Groot knows De Schelde actually unloaded in Antwerp's Old Scheldt Customs Vault"],
                },
                "npc_hendrikus_de_groot": {
                    "knows": [
                        "His mind is 100% clear and free again after Gabriel and Celeste spoke Exception Two",
                        "Willem van Dijk used his 1791 Delfshaven ledger as bait to hand Vienna's Konrad Weiss a North Sea appellate lever",
                    ],
                    "falsely_believes": ["Willem van Dijk assumes he will stay quietly obedient in the basement"],
                    "hides": ["Simmering 315-year-old autonomous Dutch fury at Van Dijk handing Rotterdam's Antwerp vault secrets to Vienna and Sebastian Rochefort"],
                    "must_not_know": ["What Katarina and Gabriel will say privately tonight at Veerhaven Inn"],
                },
                "npc_annelies_verhoeven": {
                    "knows": [
                        "Her certified 1791 Delfshaven Foundry Register helped free the Paris bank and historic preservation wires",
                        "Willem van Dijk just invoked an unlisted 1791 sister vessel named De Schelde",
                    ],
                    "falsely_believes": ["The two 1791 names 'Katarina Petrova' and 'Gabriel' on the reverse endorsement must be 18th-century ancestors of the visitors"],
                    "hides": ["Keen historian's curiosity to check Rotterdam's municipal Scheldt tide charts tomorrow"],
                    "must_not_know": ["That Katarina and Gabriel are the literal 1791 signatories"],
                },
            },
            "cause_and_effect": "Beat 220 saw Van Dijk freeze De Groot with the 1602 VOC Seal -> Because Gabriel and Celeste spoke Exception Two beside Camille's rubbing and Paris Stub #NL-1791-09 while uncompelled Verhoeven corroborated Ingrid Steiner's scan -> De Groot snaps free, Celeste's Paris bank and Savannah's endowment unfreeze today, and Van Dijk flips the parchment over to drop the 1791 De Schelde midpoint bombshell.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_willem_van_dijk",
                    "obvious_cliche_reaction": "Storm out angrily after losing the De Maas claim and Celeste's Paris bank.",
                    "original_chosen_reaction": "Concede De Maas with glacial maritime grace and calmly turn Acquittance #NL-1791-09 face down under Geneva's camera to spring his true Season 4 Midpoint trap.",
                    "new_light_reframe": "Turns an apparent clean victory into a thrilling HBO reversal that deepens both the 1791 mystery and Katarina + Gabriel's personal history.",
                    "voice_fingerprint_check": "Severe, surgical Dutch patrician who always keeps the sharper clause inked on the reverse.",
                },
                {
                    "character_id": "npc_annelies_verhoeven",
                    "obvious_cliche_reaction": "Shrink back frightened by wealthy European bankers arguing.",
                    "original_chosen_reaction": "Step crisply forward on her own uncompelled authority and cite Rotterdam's public museum folio straight into Geneva's camera.",
                    "new_light_reframe": "Rewards Katarina's zero-mortal-compulsion covenant with fearless ordinary Dutch civic courage.",
                    "voice_fingerprint_check": "Tart, factual Dutch maritime curator speaking in columns, guilders, and municipal rolls.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Jolt of 236-year-old memory colliding with quiet relief that Celeste's Paris bank and Whitaker's preservation wires just walked free.",
                    "whole_life_pressure": "Staring straight down at her own 1791 signature next to Gabriel's under Geneva's camera lens.",
                    "sensory_perceptions": {
                        "sight": "Dense 1791 Admiralty ink across the inverted face of #NL-1791-09 reading 'De Schelde', 'Katarina Petrova', and 'Gabriel'.",
                        "hearing": "Henrik Lindholm's gavel freeing Paris, followed by Van Dijk's calm Dutch pivot.",
                        "touch_and_kinesthetics": "Beat 59 scarred palm cool beside Gabriel's still shoulder.",
                        "smell": "Cold stone, old vellum, iron vault air.",
                        "taste": "Sharp shock.",
                    },
                    "triggered_memories": ["March 1791 icy salt spray off Dover aboard sister brigantine De Schelde when she and Gabriel barely knew whether to kiss or pull steel."],
                    "emotions": {
                        "surface_emotion": "composed_unflinching_alertness",
                        "hidden_underlying_emotion": "startled_recognition_of_1791_dover_and_pride_saving_paris",
                    },
                    "needs": ["Talk honestly with Gabriel tonight about March 1791 before Tuesday's appellate hearing", "Find where De Schelde's 1791 landing acquittance actually rests"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sudden jolt seeing March 1791's De Schelde crossing resurrected under Lake Geneva's camera right beside Katarina.",
                    "whole_life_pressure": "Keeping his face calm in front of Van Dijk and Weiss even as 1791 hits like cold river water.",
                    "sensory_perceptions": {
                        "sight": "His own young 1791 signature inked beside Katarina Petrova's on the inverted vellum.",
                        "hearing": "Van Dijk noticing tomorrow afternoon's North Sea Appellate hearing.",
                        "touch_and_kinesthetics": "Camille's rubbing resting flat on cold slate beneath his fingertips.",
                        "smell": "Old iron and parchment.",
                        "taste": "Bitter surprise.",
                    },
                    "triggered_memories": ["March 1791 freezing timber deck of De Schelde off Dover, swearing a hurried safe-conduct bond neither of them mentioned again for two centuries."],
                    "emotions": {
                        "surface_emotion": "stone_steady_composure",
                        "hidden_underlying_emotion": "raw_startled_memory_of_1791",
                    },
                    "needs": ["Speak straight with Katarina tonight at Veerhaven Inn", "Counter Van Dijk and Gruber's Tuesday appellate motion"],
                    "intentions": "Collect Camille's rubbing and walk Katarina and Celeste out of Van Dijk's vault without giving Rotterdam a single flinch.",
                    "internal_monologue": "De Schelde. March 1791 off Dover. Neither of us spoke that ship's name in two hundred thirty-six years, and Willem van Dijk just pinned it straight onto Lake Geneva's wall. Tonight we put 1791 on the table between us with zero shadows left.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Immense relief that her 1919 Paris bank is free before noon, instantly sharpened by Parisian fury at Van Dijk's second-ship pivot.",
                    "whole_life_pressure": "Wiring her Paris bank trustees immediately at 11:00 AM to clear their noon solvency vote.",
                    "sensory_perceptions": {
                        "sight": "Her 1791 Paris Stub #NL-1791-09 validated cleanly on screen while Van Dijk flips the reverse ink.",
                        "hearing": "Henrik Lindholm restoring her Paris bank while confirming her Beat 120 censure intact.",
                        "touch_and_kinesthetics": "Warmth returning to her gloved hands as she tucks her Paris stub safely home.",
                        "smell": "Vellum and winter slate.",
                        "taste": "Sweet relief undercut by sharp intrigue.",
                    },
                    "triggered_memories": ["Hearing rumors in 1791 Paris that Katarina Petrova crossed the Channel with a dark-eyed young immortal."],
                    "emotions": {
                        "surface_emotion": "fierce_relieved_defiance",
                        "hidden_underlying_emotion": "sharp_curiosity_about_katarina_and_gabriels_1791_ship",
                    },
                    "needs": ["Wire her Paris bank trustees immediately", "Coordinate Mathilde von Sternberg's Tuesday appellate counter-lock"],
                    "intentions": "Clear her Paris solvency wire before noon and telegraph Mathilde von Sternberg ahead of tomorrow.",
                    "internal_monologue": "My Paris bank is free before noon, my Beat One-Twenty censure stays clean on the wall, and Katarina's daylight method actually worked. Only trust Willem van Dijk to hide a second ship on the back of the receipt, and trust Katarina and Gabriel to have a 1791 secret neither of them mentioned!",
                },
                {
                    "character_id": "npc_hendrikus_de_groot",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "100% uncompelled and free; boiling 315-year-old Dutch archivist rage directed squarely at Willem van Dijk and Vienna.",
                    "whole_life_pressure": "Stiff cold hands resting on his 1698 brass key ring now that his mind is wholly his own again.",
                    "sensory_perceptions": {
                        "sight": "Konrad Weiss smiling smugly beside Van Dijk over Rotterdam's sacred 1791 vellum.",
                        "hearing": "Van Dijk handing Vienna an appellate foothold inside his chamber.",
                        "touch_and_kinesthetics": "Warmth flowing back cleanly through his freed wrists.",
                        "smell": "Austrian wax and Dutch iron.",
                        "taste": "Bitter indignation.",
                    },
                    "triggered_memories": ["Logging sister brigantine De Schelde's genuine Antwerp unloading receipt into his private 1791 keeper's logbook."],
                    "emotions": {
                        "surface_emotion": "silent_brooding_restraint",
                        "hidden_underlying_emotion": "fierce_autonomous_resolve_to_keep_vienna_out_of_rotterdam",
                    },
                    "needs": ["Verify whether Alois Gruber and Sebastian Rochefort really scheduled an emergency transfer at Antwerp's Old Scheldt Vault"],
                    "intentions": "Pull his private 1791 keeper's docking log tonight completely of his own free will and check Antwerp's vault wire.",
                    "internal_monologue": "Yes, Katarina Petrova touched my mind Friday, and then she freed me clean in broad daylight without hiding a word. Meanwhile Willem van Dijk just invited Vienna's snakes straight into Rotterdam's appellate chair! Wait until I check my private 1791 De Schelde docking log tonight.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_221_script},
        "player_handoff": {
            "active_dilemma": "Celeste's 1919 Paris bank is free and Savannah's Bi-River Endowment wires unfroze today while De Groot snapped cleanly free via Exception Two, yet Van Dijk flipped Acquittance #NL-1791-09 over to expose sister ship De Schelde carrying Clarisse's foundry deeds AND a 1791 Safe-Conduct Bond co-signed by you and Gabriel.",
            "prompt": "How do you face Gabriel tonight inside Veerhaven Canal Inn over the 1791 De Schelde ghost before Tuesday's emergency North Sea Appellate hearing?",
        },
    }

    # =========================================================================
    # BEAT 222: Veerhaven Canal Inn Parlor - Winter Glass Above the Maas
    # =========================================================================
    move_222 = (
        "Advancing twelve hours and twelve minutes to Monday night at 10:40 PM CET inside our "
        "candlelit Veerhaven Canal Inn parlor after Celeste wired her Paris bank clear before "
        "noon and Helena confirmed Whitaker Archive's European preservation shipment unfroze for "
        "Frau Ingrid Steiner, I lay Gabriel's closed Beat 1 silver pocket watch beside the "
        "photograph of Acquittance #NL-1791-09's inverted De Schelde endorsement. Stepping close "
        "into Gabriel's arms rather than letting a two-hundred-thirty-six-year-old Channel "
        "crossing build a fresh wall between us, I meet his candid eyes over March 1791, guide "
        "his warm hands beneath my silk collar as slow kisses trace jaw, throat, collarbone, and "
        "parted lips in unhurried adult parity, and let the night fade cleanly to black straight "
        "into Tuesday morning at 8:30 AM CET as Celeste raps briskly on our corridor door "
        "holding two urgent dispatches from Vienna and Savannah."
    )

    beat_222_script = (
        "INT. VEERHAVEN CANAL INN PARLOR - ROTTERDAM - NIGHT (MONDAY, JAN 11, 2027 - 10:40 PM CET)\n\n"
        "Amber candlelight warms frosted canal glass beside Beat 1's closed silver pocket watch "
        "and the photograph of De Schelde's 1791 reverse endorsement. Gabriel eases dark wool off "
        "Katarina's shoulders, warm palms framing her face as his thumb brushes soft along her "
        "cheekbone. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "rotterdam_veerhaven_inn_parlor",
                "emotional": "deeply_anchored_european_parity -> unshielded_1791_candor_and_closeness",
            },
            "Katarina faced the 1791 De Schelde crossing openly beside Gabriel in unguarded consenting closeness",
        )
        + "\n\nGABRIEL\n"
        "March 1791 off Dover, Katarina. Freezing spray over black canvas, neither of us trusting "
        "a single word the other spoke, signing a Dutch safe-conduct slip in wet ink just to keep "
        "Clarisse's cargo out of Channel privateers before bolting opposite directions at dawn. "
        "Funny how Willem van Dijk thought waving 1791 under a camera would split us apart "
        "tonight, when all it proves is we have been circling back to the same deck for two "
        "centuries.\n"
        "Leave Antwerp and Vienna outside that oak bolt until morning, love. Come flush into my "
        "hands while the candles burn low. Let my mouth linger slow along your jaw and down the "
        "warm line of your throat, kissing across the soft hollow above your collarbone while my "
        "palms slide warm along your waist, hips, and back beneath silk. Easy across your Beat "
        "One-Nineteen left ribs and your healed Bayou forearm; feel how quiet and steady your "
        "breath turns against my parted lips when not one century stays hidden between us.\n\n"
        "Katarina rests her Beat 59 scarred left palm warm over his permanent silver rib line as "
        "slow kisses and unhurried caresses deepen in golden candlelight. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "rotterdam_veerhaven_inn_parlor",
                "emotional": "steady_unshakeable_conviction -> deeply_anchored_1791_reconciled_devotion",
            },
            "Gabriel reconciled March 1791's De Schelde crossing honestly in unguarded adult intimacy with Katarina",
        )
        + "\n\nGABRIEL\n"
        "Two hundred thirty-six years from Dover to Rotterdam, Katarina Petrova, and zero masks "
        "left anywhere on deck. Stay warm right here against me until Tuesday breaks.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. VEERHAVEN CANAL INN PARLOR - ROTTERDAM - MORNING (TUESDAY, JAN 12, 2027 - 8:30 AM CET / 2:30 AM EST)\n\n"
        "Crisp Tuesday sunlight crosses two steaming black coffee mugs as Celeste steps cleanly "
        "through the opened door laying two crimson-crested cables flat on oak.\n\n"
        "CELESTE\n"
        "Good news first: my Paris Merchant Bank opened completely unencumbered thirty minutes "
        "ago, and Whitaker Archive's European binding supplies cleared customs for Frau Ingrid "
        "Steiner! "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            25,
            {
                "location": "rotterdam_veerhaven_inn_parlor",
                "emotional": "fierce_vindicated_relief -> razor_sharp_appellate_readiness",
                "knowledge_gained": "gruber_and_van_dijk_filed_joint_north_sea_appellate_seat_petition_for_220pm_cet",
            },
            "Celeste confirmed her Paris bank reopened clear and brought Mathilde von Sternberg's and Beatrice Moreau's Tuesday morning cables",
        )
        + " Now read Grafin Mathilde von Sternberg's and Beatrice Moreau's dawn wires: Alois "
        "Gruber and Willem van Dijk just formally petitioned Lake Geneva for their Joint North "
        "Sea Appellate Seat citing sister ship De Schelde! Live three-continent hearing opens at "
        "two-twenty sharp inside Rotterdam's neutral Maritime Library, and Mathilde says we need "
        "a counter-lock tying Harriet Hollis's Charleston fraud petition straight onto January "
        "nineteenth!"
    )

    beat_222 = {
        "turn_metadata": {
            "beat_id": 222,
            "scene_title": "Winter Glass Above the Maas",
            "location_id": "rotterdam_veerhaven_inn_parlor",
            "in_world_timestamp": "2027-01-12T07:30:00Z",
            "in_world_day_label": "Tuesday, Jan 12, 2027 - 8:30 AM CET / 2:30 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "22 hours 2 minutes",
            "calendar_check": "Advances monotonically +22h02m from Beat 221 (2027-01-11T09:28:00Z -> 2027-01-12T07:30:00Z, covering Mon Jan 11 10:40 PM CET night -> FADE OUT/IN -> Tue Jan 12 8:30 AM CET). Day-of-week verified: Jan 12, 2027 is Tuesday, exact 7 days before Tue Jan 19 expiry!",
            "why_cut_here": "Delivers Act II's second earned consenting adult intimacy sequence (50% non-graphic soft-erotic adult prose / 50% crisp HBO fade-to-black) while resolving March 1791's De Schelde personal reveal honestly between Gabriel and Katarina, then cuts crisp into Tuesday morning's 7-day appellate crucible.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel face their shared 1791 De Schelde past openly without flinching; Celeste arrives at dawn with Mathilde von Sternberg's and Beatrice Moreau's urgent strategy to counter Gruber and Van Dijk's Joint North Sea Appellate Seat petition at 2:20 PM CET.",
                    "what_if_they_fail": "Gruber and Van Dijk lock their Joint North Sea Appellate Seat on Geneva's floor before Jan 19, overturning Sternberg's moderate bench and clouding Savannah's 1791 foundry deeds.",
                    "why_now": "Exactly seven days (168 hours) remain until Tue Jan 19 noon CET, and Geneva convenes at 2:20 PM CET today.",
                },
                "value_charge_flip": "shared_1791_vulnerability: + -> unified_three_continent_counteroffensive",
                "active_opposition_and_clock": "Tue Jan 12 2:20 PM CET live Geneva hearing (5h50m away); 7-day / 168h Jan 19 deadline.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Van Dijk weaponized Katarina and Gabriel's 1791 De Schelde crossing hoping to divide them while Gruber pushes his Joint North Sea Appellate Seat petition; SHOULD: Honest intimacy turns their oldest shared secret into unbreakable solidarity ahead of 2:20 PM.",
            "pressure_and_dilemma": "Entering a binding 7-day reciprocal appellate counter-lock today puts Savannah's 1791 foundry deeds on the line in exchange for binding Rotterdam's Maas Exchange to Harriet Hollis's Charleston Marine Safety Fund.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Gruber and Van Dijk formally lodged their Joint North Sea Appellate Seat petition under the 90-day audit citing De Schelde's 1791 reverse endorsement.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Beatrice Moreau and Mathilde von Sternberg propose coupling Harriet Hollis's Charleston treble marine-fraud petition directly onto today's 7-day appellate counter-lock.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Celeste's 1919 Paris bank reopened unencumbered and Whitaker's European conservation supplies cleared customs; exact 7 days remain until Tue Jan 19 noon CET.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Celeste's 1919 Paris bank reopened clear and Ingrid Steiner's binding supplies cleared customs in Savannah",
                        "Gruber and Van Dijk petitioned Geneva for a Joint North Sea Appellate Seat citing De Schelde",
                        "Live three-continent hearing opens at 2:20 PM CET inside Rotterdam's neutral Maritime Library",
                    ],
                    "falsely_believes": ["Finding De Schelde's missing 1791 landing acquittance inside seven days will require hunting blind across Dover and Rotterdam public archives"],
                    "hides": ["Deep quiet steadiness having laid March 1791 out openly beside Katarina"],
                    "must_not_know": ["That uncompelled Hendrikus de Groot is already verifying Antwerp's Old Scheldt Customs Vault schedule right now"],
                },
                "npc_celeste": {
                    "knows": [
                        "Her 1919 Paris Merchant Bank is free and her Beat 120 censure stays scrupulously intact",
                        "Mathilde von Sternberg is ready to co-enter a 7-day reciprocal appellate counter-lock at 2:20 PM CET",
                    ],
                    "falsely_believes": ["Rotterdam's own vault holds zero remaining clues about where De Schelde unloaded in 1791"],
                    "hides": ["Genuine, rare warmth realizing Katarina kept every single promise that saved Rue Saint-Honore"],
                    "must_not_know": ["That Hendrikus de Groot will walk straight beneath their Veerhaven balcony tonight carrying Antwerp's vault log"],
                },
            },
            "cause_and_effect": "Beat 221 freed Celeste's Paris bank and unfroze Bi-River wires while springing Van Dijk's 1791 De Schelde twist -> Because Katarina and Gabriel reconcile March 1791 honestly overnight instead of letting old secrecy split them -> They wake clear-eyed to Celeste's Tuesday dawn cables ready to spring Mathilde von Sternberg's 7-day appellate counter-lock at 2:20 PM CET.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Grow jealous or resentful over the sudden 1791 past surfacing in public.",
                    "original_chosen_reaction": "Recall March 1791 off Dover with dry, warm tenderness, turning Van Dijk's wedge straight into proof of how long they have belonged on the same deck.",
                    "new_light_reframe": "Deepens their long-horizon history while reinforcing honest belonging over hollow suspicion.",
                    "voice_fingerprint_check": "Tactile, grounded Southern voice turning salt spray and wet ink into earned warmth.",
                },
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Gush with tearful gratitude over her restored Paris bank.",
                    "original_chosen_reaction": "Deliver the news of her unencumbered Paris bank in one crisp sentence and pivot straight into Sternberg's 2:20 PM appellate counter-lock.",
                    "new_light_reframe": "Stays 100% faithful to Celeste's razor-sharp four-century Parisian rhythm.",
                    "voice_fingerprint_check": "Brisk, unsentimental diplomatic cadence leading with clearinghouses and morning cables.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, settled warmth replacing two centuries of cautious silence over March 1791 off Dover.",
                    "whole_life_pressure": "Less than six hours until the 2:20 PM CET three-continent appellate hearing.",
                    "sensory_perceptions": {
                        "sight": "Candlelit canal frost giving way to crisp Tuesday sun over dark Dutch coffee and two crimson cables.",
                        "hearing": "Gabriel's low voice in the quiet dark, then Celeste's brisk heels on oak at 8:30 AM.",
                        "touch_and_kinesthetics": "Warm linen and steady hands along her jaw and collar at night; crisp coffee porcelain at dawn.",
                        "smell": "Beeswax, warm skin, dark roasted coffee.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["March 1791 freezing timber deck off Dover signing a rushed Dutch bond with Gabriel."],
                    "emotions": {
                        "surface_emotion": "centered_unmasked_resolve",
                        "hidden_underlying_emotion": "deep_reconciled_peace_with_gabriel",
                    },
                    "needs": ["Lock the 7-day reciprocal De Schelde appellate counter-compact at 2:20 PM CET", "Couple Harriet Hollis's Charleston Marine Safety Fund directly into Rotterdam's stakes"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Total emotional ease after laying 1791 Dover open beside Katarina, transitioning smoothly into sharp morning focus.",
                    "whole_life_pressure": "Buttoning his linen cuffs over Beat 59's rib scar as Tuesday's canal fog clears.",
                    "sensory_perceptions": {
                        "sight": "Two crimson cables spread next to his closed silver pocket watch.",
                        "hearing": "Celeste's crisp French cadence laying out Mathilde's 2:20 PM move.",
                        "touch_and_kinesthetics": "Warm coffee mug steady in his hand.",
                        "smell": "Roasted Dutch coffee and cold winter sunlight.",
                        "taste": "Strong coffee.",
                    },
                    "triggered_memories": ["Looking across Forsyth parlor's morning coffee in Beat 62 swearing to fight straight across the table."],
                    "emotions": {
                        "surface_emotion": "calm_clear_eyed_readiness",
                        "hidden_underlying_emotion": "deep_gratitude_crossing_1791_and_2027_together",
                    },
                    "needs": ["Back Celeste, Helena, and Sternberg at 2:20 PM CET inside Rotterdam's neutral Maritime Library"],
                    "intentions": "Grab his wool coat and prepare the 7-day De Schelde counter-lock draft with Katarina and Celeste.",
                    "internal_monologue": "Celeste's Paris bank is free, Ingrid's binding supplies cleared customs, and March 1791 holds zero shadows over this bed anymore. At two-twenty we turn Van Dijk's sister ship straight into a two-edged trap tied to Charleston.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries of Parisian prestige restored cleanly without cheating her Beat 120 censure.",
                    "whole_life_pressure": "Five hours and fifty minutes to coordinate Mathilde von Sternberg's parliamentary language before 2:20 PM.",
                    "sensory_perceptions": {
                        "sight": "Katarina and Gabriel utterly calm over morning coffee despite Van Dijk's 1791 ambush.",
                        "hearing": "Rotterdam church bells chiming eight-thirty.",
                        "touch_and_kinesthetics": "Crisp cable paper flat between gloved thumbs.",
                        "smell": "Dutch coffee and clean winter wool.",
                        "taste": "Sharp focus.",
                    },
                    "triggered_memories": ["Standing on Geneva's back bench in Beat 137 seconding Helena's Reciprocity Veto."],
                    "emotions": {
                        "surface_emotion": "brisk_parisian_command",
                        "hidden_underlying_emotion": "genuine_solidarity_with_savannah_and_katarina",
                    },
                    "needs": ["Lock trg_s4_deschelde_1791_appellate_seat_lock onto Geneva's permanent docket at 2:20 PM CET"],
                    "intentions": "Walk Katarina and Gabriel through Mathilde von Sternberg's exact counter-lock terms before heading to the Maritime Library.",
                    "internal_monologue": "Rue Saint-Honore opened clean thirty minutes ago without me breaking one syllable of my censure. Now let us see how Alois Gruber likes staking his precious North Sea Appellate Seat against Harriet Hollis's Charleston dockworkers.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hendrikus_de_groot",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "100% uncompelled; fierce autonomous 315-year-old Dutch archivist outrage after confirming an overnight Antwerp vault dispatch.",
                    "whole_life_pressure": "Hiding his private 1791 De Schelde docking log inside his heavy wool coat while checking Scheepvaartkwartier's morning telegraph strip.",
                    "sensory_perceptions": {
                        "sight": "An overnight Belgian telegraph slip confirming Director Alois Gruber and censured Sebastian Rochefort booked an emergency Thursday morning closed-door transfer at Antwerp's Old Scheldt Customs Vault.",
                        "hearing": "Konrad Weiss laughing quietly down the corridor.",
                        "touch_and_kinesthetics": "Brass-clipped 1791 De Schelde harbor log heavy inside his pocket.",
                        "smell": "Telegraph ink and damp brick.",
                        "taste": "Bitter outrage.",
                    },
                    "triggered_memories": ["Logging sister brigantine De Schelde safely into Antwerp's Old Scheldt Customs Vault in April 1791."],
                    "emotions": {
                        "surface_emotion": "stony_silent_composure",
                        "hidden_underlying_emotion": "blazing_dutch_determination_to_block_vienna_and_rochefort",
                    },
                    "needs": ["Deliver his private 1791 De Schelde log to Katarina and Gabriel at Veerhaven tonight without tipping off Van Dijk"],
                    "intentions": "Wait for Tuesday twilight mist along Veerhaven quay and toss the sealed log cleanly onto their sill.",
                    "internal_monologue": "Sebastian Rochefort and Alois Gruber booking a closed-door Thursday raid on Antwerp's Old Scheldt Customs Vault to bury De Schelde's real 1791 discharge! Willem sold Rotterdam's honor to Vienna. Tonight at dusk, wholly of my own free mind, I balance the ledger.",
                    "offscreen_activity": "Intercepts an overnight Antwerp vault transfer telegraph confirming Gruber and censured Sebastian Rochefort's Thursday morning raid, and retrieves his private 1791 De Schelde docking log to deliver tonight.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_222_script},
        "player_handoff": {
            "active_dilemma": "Celeste's 1919 Paris bank is free and Savannah's European supplies cleared customs, yet Alois Gruber and Willem van Dijk just filed their Joint North Sea Appellate Seat petition for today's 2:20 PM CET hearing.",
            "prompt": "How do you co-enter the seven-day reciprocal De Schelde appellate counter-lock inside Rotterdam's neutral Maritime Library at 2:20 PM CET?",
        },
    }

    # =========================================================================
    # BEAT 223: Scheepvaartkwartier Neutral Maritime Library - The Sister Ship
    # =========================================================================
    move_223 = (
        "Advancing five hours and fifty minutes to Tuesday afternoon, January 12, 2027 at 2:20 PM "
        "CET (8:20 AM EST / 7:20 AM CST) inside Rotterdam's neutral Scheepvaartkwartier Maritime "
        "Library where uncompelled Curator Mevrouw Annelies Verhoeven verifies public North Sea "
        "tide charts in the adjacent reading alcove, I stand openly under my sole true legal name "
        "beside Gabriel and censured Celeste before live three-continent cameras uniting Lake "
        "Geneva (Henrik Lindholm and Grafin Mathilde von Sternberg), Vienna and Rotterdam "
        "(Alois Gruber and Willem van Dijk), Savannah (Helena, Beatrice, Arthur, Margot, Lukas, "
        "and Frau Ingrid Steiner), and New Orleans (Camille). Facing Gruber and Van Dijk's Joint "
        "North Sea Appellate Seat petition without flinching over March 1791, I co-enter "
        "trg_s4_deschelde_1791_appellate_seat_lock alongside Celeste, Sternberg, and Sovereign "
        "Eighth Peer Helena on a binding seven-day clock expiring Tuesday Jan 19 noon CET."
    )

    beat_223_script = (
        "INT. ROTTERDAM SCHEEPVAARTKWARTIER NEUTRAL MARITIME LIBRARY - AFTERNOON (TUESDAY, JAN 12, 2027 - 2:20 PM CET / 8:20 AM EST / 7:20 AM CST)\n\n"
        "High timber shelves overlook gray river light while twin diplomatic monitors unite Lake "
        "Geneva, Vienna, Savannah, and New Orleans. Director Alois Gruber speaks glacial beside "
        "Willem van Dijk's screen as Grafin Mathilde von Sternberg and Senior Assessor Henrik "
        "Lindholm preside.\n\n"
        "GRUBER (V.O.)\n"
        "Entered jointly by Haus Bruckner and Rotterdam's North Sea Directorate, Assessor "
        "Lindholm: wet-ink Acquittance NL-1791-09 confirms sister brigantine De Schelde never "
        "settled its 1791 Antwerp-Rotterdam salvage rider while carrying half of Clarisse "
        "Bouchard's founding Savannah foundry deeds PLUS an unlisted 1791 Safe-Conduct Bond "
        "co-signed by Katarina Petrova and Gabriel! Unless Savannah produces De Schelde's "
        "authentic 1791 landing acquittance before Tuesday January nineteenth at twelve noon "
        "Central European, Vienna and Rotterdam claim a Joint North Sea Appellate Seat on "
        "Geneva's spring bench!\n\n"
        "HELENA (V.O.)\n"
        "Then sign the reciprocal half of your own seven-day wager right now, Director Gruber and "
        "Syndic van Dijk! "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s4_deschelde_1791_appellate_seat_lock",
            100,
            {
                "name": "1791 De Schelde Seven-Day Reciprocal North Sea Appellate Seat Lock",
                "activation_status": "active",
                "cooldown_or_timer_hours": 168.0,
                "intensity_level": "7_day_de_schelde_appellate_seat_and_charleston_restitution_convergence",
                "targets": [
                    "pc_katarina",
                    "npc_gabriel",
                    "npc_helena",
                    "npc_celeste",
                    "npc_willem_van_dijk",
                    "npc_alois_gruber",
                ],
                "condition": "Seven-day (168h) reciprocal North Sea appellate lock expiring Tuesday Jan 19, 2027 at 12:00 PM CET: if Savannah and New Orleans fail to substantiate sister brigantine De Schelde's 1791 landing acquittance by Jan 19 noon, Vienna and Rotterdam gain a Joint North Sea Appellate Seat; conversely, if Savannah proves De Schelde's clean 1791 discharge in open daylight by Jan 19, Vienna's Joint Appellate Seat petition dies permanently AND Rotterdam's Maas Exchange pays statutory treble 1986 marine-fraud restitution directly into Harriet Hollis's Charleston Dockworkers' Marine Safety Fund.",
                "exceptions": [
                    "Exception 1: Any breach of Helena's 1790 Bull Street Patent, Camille's 1842 Gulf Sanctuary Annex, or compulsion of any mortal official across Georgia, South Carolina, Louisiana, or Europe forfeits the offending house's entire appellate standing permanently.",
                    "Exception 2: Zero innocent mortals may be compelled by Savannah; Katarina Petrova and Gabriel retain full joint European safe-conduct under Senior Assessor Henrik Lindholm's Dec 26 vacatur.",
                ],
                "hard_invariants": [
                    "Zero innocent mortals may be compelled anywhere",
                    "Helena's 1790 Bull Street Patent, Camille's 1842 Gulf Sanctuary Annex, and 18,000 oz public Bi-River Endowment remain permanently inviolate",
                    "Celeste's Beat 120 Two-Year Geneva Enforcement Censure stays scrupulously intact while her 1919 Paris bank remains unencumbered",
                ],
            },
            "Celeste, Mathilde von Sternberg, Helena, and Katarina locked trg_s4_deschelde_1791_appellate_seat_lock (168h -> Tue Jan 19) binding Vienna's Appellate Seat and Rotterdam's Charleston restitution",
            trigger_id="trg_s4_deschelde_1791_appellate_seat_lock",
            targets=[
                "pc_katarina",
                "npc_gabriel",
                "npc_helena",
                "npc_celeste",
                "npc_willem_van_dijk",
                "npc_alois_gruber",
            ],
        )
        + " Savannah accepts your January nineteenth noon clock on strict parity! If we deliver "
        "De Schelde's authentic 1791 discharge in open daylight before noon Tuesday, Vienna's "
        "North Sea Appellate Seat dies forever AND Rotterdam's Maas Exchange pays statutory "
        "treble 1986 marine-fraud restitution straight into Harriet Hollis's Charleston "
        "Dockworkers' Marine Safety Fund!\n\n"
        "CELESTE\n"
        "Seconded on Geneva's parliamentary floor with my restored 1919 Paris bank standing clean "
        "and my Beat One-Twenty censure bolted untouched on the wall! Equal steel for both sides, "
        "Alois!\n\n"
        "STERNBERG (V.O.)\n"
        "Countersigned by House Sternberg! And read Exception One aloud before either side "
        "blinks, Henrik: touch one brick of Bull Street or Camille's 1842 studio, or compel a "
        "single mortal official across Georgia, South Carolina, Louisiana, or Europe, and the "
        "offending house forfeits on the stroke!\n\n"
        "LINDHOLM (V.O.)\n"
        "One hundred sixty-eight hours entered and sealed at two twenty-five Central European, "
        "expiring Tuesday January nineteenth at noon sharp! Exception Two confirms full joint "
        "European safe-conduct for Katarina Petrova and Gabriel! Sign the reciprocal parity "
        "bond, Director Gruber and Syndic van Dijk, or withdraw your appellate claim today.\n\n"
        "VAN DIJK (V.O.)\n"
        "Signed gladly by Rotterdam, Assessor Lindholm, and countersigned by Director Gruber. "
        "Seven winter days to locate a two-hundred-thirty-six-year-old brigantine that vanished "
        "in Channel fog, Katarina Petrova. Do keep your boots dry.\n\n"
        "ARTHUR (V.O.)\n"
        "Commissioner Eleanor Rutledge already confirmed by clerk wire, Miss Katarina: Charleston "
        "just merged Harriet Hollis's thirty-day treble-interest docket straight onto January "
        "nineteenth! Seven days, three harbors, zero innocent minds touched."
    )

    beat_223 = {
        "turn_metadata": {
            "beat_id": 223,
            "scene_title": "The Sister Ship and the Second Seat",
            "location_id": "rotterdam_maritime_library",
            "in_world_timestamp": "2027-01-12T13:20:00Z",
            "in_world_day_label": "Tuesday, Jan 12, 2027 - 2:20 PM CET / 8:20 AM EST / 7:20 AM CST",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 50 minutes",
            "calendar_check": "Advances monotonically +5h50m from Beat 222 (2027-01-12T07:30:00Z -> 2027-01-12T13:20:00Z, Tue Jan 12, 2:20 PM CET / 8:20 AM EST / 7:20 AM CST). Exactly 168 hours until Tue Jan 19 noon CET!",
            "why_cut_here": "Plants Act II's second tightly plotted conditional trigger (trg_s4_deschelde_1791_appellate_seat_lock, 168h -> Tue Jan 19) uniting all Season 4 fronts (Vienna's Appellate Seat, Rotterdam's De Schelde 1791 mystery, Charleston's Harriet Hollis Marine Safety Fund, and Geneva's moderate coalition) onto one crystal-clear 7-day finale clock.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gruber and Van Dijk want a 7-day default granting them a Joint North Sea Appellate Seat; Katarina, Helena, Celeste, and Sternberg bind Rotterdam's Maas Exchange to Harriet Hollis's Charleston Marine Safety Fund if Savannah proves De Schelde's 1791 discharge.",
                    "what_if_they_fail": "Vienna and Rotterdam gain a Joint North Sea Appellate Seat dismantling Sternberg's moderate bench and clouding half of Clarisse's 1791 Savannah foundry deeds.",
                    "why_now": "Exactly seven days remain on Rotterdam's Jan 19 umbrella clock, forcing both coalitions to lock final appellate stakes on live Geneva record.",
                },
                "value_charge_flip": "defensive_ambush: - -> symmetrical_three_harbor_showdown",
                "active_opposition_and_clock": "trg_s4_deschelde_1791_appellate_seat_lock (168h -> Tue Jan 19 noon CET); trg_s4_rotterdam_general_average_escrow_lock; trg_s4_rotterdam_antwerp_1790_syndicate_audit; trg_s4_charleston_1986_harbor_reckoning.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Gruber and Van Dijk believe sister ship De Schelde's 1791 discharge vanished in North Sea fog beyond seven days' reach; SHOULD: Coupling Charleston, Savannah, New Orleans, Paris, and Geneva onto one open 7-day compact turns their ambush into a decisive reckoning.",
            "pressure_and_dilemma": "Savannah now holds a crystal-clear win condition for both rivers AND Harriet Hollis's Charleston dockworkers, yet they still have zero physical lead on where De Schelde's 1791 landing acquittance actually rests.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Overarching 90-day North Sea salvage audit now converges directly on sister brigantine De Schelde's 1791 discharge.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Commissioner Eleanor Rutledge formally merged Harriet Hollis's Charleston Marine Safety Fund treble-interest docket onto the Jan 19 Rotterdam verdict.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "14-day clock enters its final 7 days governing safe-conduct and the De Schelde inquiry after freeing Celeste's Paris bank and Bi-River Endowment wires.",
                },
                {
                    "trigger_id": "trg_s4_deschelde_1791_appellate_seat_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_willem_van_dijk", "npc_alois_gruber"],
                    "interaction_or_collision": "Newly planted 168h reciprocal North Sea appellate lock expiring Tue Jan 19 noon CET uniting Vienna's Appellate Seat petition and Harriet Hollis's Charleston Marine Safety Fund restitution.",
                },
            ],
            "who_knows_what": {
                "npc_alois_gruber": {
                    "knows": [
                        "Vienna and Rotterdam are locked into a binding 7-day reciprocal appellate wager expiring Tue Jan 19 noon CET",
                        "Sebastian Rochefort already arranged a quiet Thursday morning vault transfer at Antwerp's Old Scheldt Customs Vault to secure De Schelde's 1791 discharge",
                    ],
                    "falsely_believes": ["Savannah has zero clue that De Schelde unloaded in Antwerp's Old Scheldt Customs Vault"],
                    "hides": ["Cold anticipation of sealing De Schelde's records in Antwerp forty-eight hours from now"],
                    "must_not_know": ["That completely uncompelled Hendrikus de Groot intercepted Antwerp's transfer telegraph and is carrying his 1791 docking log to Veerhaven tonight"],
                },
                "npc_helena": {
                    "knows": [
                        "All four Season 4 compacts now converge on Tue Jan 19 noon CET",
                        "Commissioner Eleanor Rutledge coupled Harriet Hollis's Charleston Dockworkers' Marine Safety Fund directly into the Rotterdam verdict",
                    ],
                    "falsely_believes": ["Katarina, Gabriel, and Celeste will have to search Dover and Rotterdam public archives from scratch over the next week"],
                    "hides": ["Fierce pride hearing Arthur confirm Charleston and Savannah stand squarely aligned in daylight"],
                    "must_not_know": ["That De Groot is about to hand them Antwerp's exact Thursday morning transfer target in four hours"],
                },
            },
            "cause_and_effect": "Beat 222 warned of Gruber and Van Dijk's Joint North Sea Appellate Seat petition -> Because Celeste, Sternberg, Helena, and Katarina co-enter trg_s4_deschelde_1791_appellate_seat_lock -> All four Season 4 clocks lock onto Tuesday Jan 19 noon CET tying Vienna's Appellate Seat straight to Harriet Hollis's Charleston Marine Safety Fund.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_willem_van_dijk",
                    "obvious_cliche_reaction": "Refuse to sign reciprocal terms out of cartoonish cowardice.",
                    "original_chosen_reaction": "Sign the 7-day parity bond with icy confidence, smugly wishing Katarina dry boots while hunting a ship he believes vanished in Channel fog.",
                    "new_light_reframe": "Makes his overconfidence genuinely earned (because he thinks Antwerp's vault is invisible to Savannah), setting up Beat 224's devastating cliffhanger.",
                    "voice_fingerprint_check": "Dry, patrician Dutch understatement masking quiet certainty.",
                },
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Ask defensively for more time to search for De Schelde.",
                    "original_chosen_reaction": "Turn Gruber's seven-day clock immediately into a two-edged blade that funds Harriet Hollis's Charleston dockworkers out of Rotterdam's own pocket.",
                    "new_light_reframe": "Demonstrates Helena's growth into a true Sovereign Eighth Peer who connects ordinary working harbors to high European law.",
                    "voice_fingerprint_check": "Crisp, fearless Savannah executive cadence rooted in parity and working ports.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Clear-eyed strategic focus accepting a seven-day race in broad daylight with zero velvet escape hatches.",
                    "whole_life_pressure": "Knowing they have 168 hours and not yet a physical coordinate for De Schelde's 1791 landing acquittance.",
                    "sensory_perceptions": {
                        "sight": "Twin diplomatic monitors glowing emerald across Rotterdam's wood-paneled library beside uncompelled Verhoeven's glass reading alcove.",
                        "hearing": "Henrik Lindholm sealing 168 hours and Arthur confirming Eleanor Rutledge's Charleston merger.",
                        "touch_and_kinesthetics": "Beat 59 palm scar resting warm on polished oak.",
                        "smell": "Polished library oak, aged Dutch maps, winter rain.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Locking Seven-Day Gulf-Atlantic Convergence in Beat 156 beside Beatrice Moreau's oak rail."],
                    "emotions": {
                        "surface_emotion": "steady_sovereign_determination",
                        "hidden_underlying_emotion": "sharp_hunger_to_find_de_scheldes_true_port",
                    },
                    "needs": ["Find where sister brigantine De Schelde actually unloaded Clarisse's foundry deeds in 1791"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp tactical concentration reviewing every memory of March 1791 off Dover.",
                    "whole_life_pressure": "Seven days ticking against European winter weather and two ancient houses.",
                    "sensory_perceptions": {
                        "sight": "Van Dijk's slight, satisfied Dutch smirk fading off the screen as Gruber countersigns.",
                        "hearing": "Arthur Pendelton confirming Charleston's treble-interest merger.",
                        "touch_and_kinesthetics": "Closed Beat 1 silver pocket watch warm in his coat.",
                        "smell": "Old vellum charts and cedar polish.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Watching De Schelde's dark sails vanish east toward Flanders mist in March 1791."],
                    "emotions": {
                        "surface_emotion": "composed_tactical_focus",
                        "hidden_underlying_emotion": "nagging_suspicion_that_van_dijk_signed_too_easily",
                    },
                    "needs": ["Trace why Van Dijk and Gruber signed so eagerly onto a 7-day clock"],
                    "intentions": "Walk Katarina and Celeste back to Veerhaven Inn and cross-check De Schelde's Channel headings.",
                    "internal_monologue": "Van Dijk signed way too smoothly. Nobody stakes a Joint North Sea Appellate Seat and treble Charleston fraud restitution unless they think De Schelde's 1791 landing paper is already safely under their own thumb.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Razor parliamentary poise savoring her restored 1919 Paris bank while keeping Beat 120's censure spotless.",
                    "whole_life_pressure": "Tracking both Geneva's moderate proxies and De Schelde's 1791 shipping lane.",
                    "sensory_perceptions": {
                        "sight": "Her Paris bank's clean status reflected in Henrik Lindholm's formal seal.",
                        "hearing": "Mathilde von Sternberg locking Exception One onto Alois Gruber.",
                        "touch_and_kinesthetics": "Plain dark wool sleeve calm beside her fountain pen.",
                        "smell": "Library oak and rain.",
                        "taste": "Crisp satisfaction.",
                    },
                    "triggered_memories": ["Standing on Vienna's marble floor in Beat 120 signing her own two-year censure."],
                    "emotions": {
                        "surface_emotion": "cool_parliamentary_command",
                        "hidden_underlying_emotion": "sharp_alertness_for_grubers_next_move",
                    },
                    "needs": ["Find De Schelde's actual 1791 port before Van Dijk and Gruber bury it"],
                    "intentions": "Join Katarina and Gabriel on Veerhaven's balcony for Savannah's evening check-in.",
                    "internal_monologue": "Seven days, three harbors, and Alois Gruber just staked his whole spring coalition on a ghost brigantine. Now where on earth did De Schelde actually drop anchor in April 1791?",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_223_script},
        "player_handoff": {
            "active_dilemma": "trg_s4_deschelde_1791_appellate_seat_lock now binds Rotterdam, Vienna, Savannah, New Orleans, Paris, and Harriet Hollis's Charleston Marine Safety Fund to Tuesday Jan 19 noon CET, yet Van Dijk signed far too calmly.",
            "prompt": "How do you close Tuesday evening on Veerhaven Canal Inn's iron balcony overlooking the Nieuwe Maas beside Gabriel, Celeste, and Helena's Savannah wire when an unexpected figure steps beneath the amber canal lamp below?",
        },
    }

    # =========================================================================
    # BEAT 224: Veerhaven Quay Balcony - Seven Days to the Antwerp Tide (ACT II CURTAIN)
    # =========================================================================
    move_224 = (
        "Advancing four hours and twenty-five minutes to Tuesday winter twilight at 6:45 PM CET "
        "(12:45 PM EST) on Veerhaven Canal Inn's iron balcony above the ice-gray Nieuwe Maas as "
        "Rotterdam's evening bells begin to ring, I stand wholly unmasked under my sole true legal "
        "name beside Gabriel and censured Celeste, setting Gabriel's closed Beat 1 silver pocket "
        "watch next to Camille's 1791 Delfshaven rubbing and Helena's live Savannah speaker. "
        "Listening warmly as Helena confirms Frau Ingrid Steiner just finished her first 1790 "
        "leather spine at Whitaker Archive and both sanctuaries stand inviolate, I lean quietly "
        "toward the frozen rail the instant a lone, uncompelled figure steps out of river mist "
        "beneath the amber canal lamp below."
    )

    beat_224_script = (
        "EXT. VEERHAVEN CANAL INN IRON BALCONY - ROTTERDAM - WINTER TWILIGHT (TUESDAY, JAN 12, 2027 - 6:45 PM CET / 12:45 PM EST)\n\n"
        "River fog curls amber beneath brick gables as Rotterdam's evening bells roll over gray "
        "Nieuwe Maas water. On the cold iron rail sit Gabriel's closed Beat 1 silver pocket "
        "watch, Camille's 1791 Delfshaven rubbing, and Helena's glowing Savannah speaker.\n\n"
        "HELENA (V.O.)\n"
        "Midday sun on Bull Street, you three, and listen to real daylight news: Frau Ingrid "
        "Steiner just finished sewing her first 1790 Whitaker Archive spine with our newly "
        "unfrozen European linen thread, Arthur confirmed Eleanor Rutledge locked Harriet "
        "Hollis's Charleston Marine Safety Fund right onto January nineteenth, and all eighteen "
        "thousand ounces of Clarisse's public Bi-River Endowment plus Bull Street and Camille's "
        "1842 studio stay bolted inviolate! "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            25,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "blunt_protective_accountability -> steady_sovereign_homefront_pride",
                "knowledge_gained": "ingrid_steiner_restored_first_1790_spine_and_eleanor_rutledge_merged_harriet_hollis_docket_onto_jan_19",
            },
            "Helena confirmed Savannah's home front, Ingrid Steiner's 1790 restoration, and Charleston's Jan 19 merger live across the Atlantic",
        )
        + " Only seven days left to locate sister ship De Schelde's 1791 discharge; tell me "
        "Dover's tide charts gave you a lead!\n\n"
        "CELESTE\n"
        "Not Dover, Helena; Channel ice blew east in April 1791, and my Paris bank is finally "
        "free while my Beat One-Twenty censure sits spotless on the wall. Hold one second! Look "
        "straight down beneath that amber canal lamp!\n\n"
        "Directly below the iron rail, wholly uncompelled Hendrikus de Groot pauses on wet brick "
        "with zero glassiness in his fierce Dutch eyes. Tossing a heavy brass-clipped 1791 "
        "harbor log cleanly up onto the stone balcony sill, he tips his wool cap once in dry, "
        "autonomous defiance before vanishing into Maas fog! "
        + sc(
            "W",
            "object",
            "obj_1791_deschelde_antwerp_docking_log",
            100,
            {
                "spatial_location": "rotterdam_veerhaven_balcony_stone_sill",
                "physical_condition": "authentic_1791_private_delfshaven_docking_log_proving_de_schelde_offloaded_in_antwerp_old_scheldt_customs_vault_plus_thursday_transfer_telegraph",
                "ownership_possession": "delivered_voluntarily_by_wholly_uncompelled_hendrikus_de_groot",
            },
            "Wholly uncompelled Hendrikus de Groot delivered his private 1791 De Schelde docking log and Antwerp transfer telegraph",
        )
        + "\n\nDE GROOT\n"
        "My head has been one hundred percent my own since yesterday morning, Mevrouw Petrova! "
        "Geen Penning Zonder Kwitantie! Willem van Dijk sold Rotterdam's honor to Vienna and "
        "Antwerp; read the telegraph clipped inside my private 1791 log before Thursday dawn!\n\n"
        "Gabriel snaps the brass clip open beneath the balcony lantern, reading fast as cold "
        "river wind catches his coat beside Katarina's scarred left hand. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "rotterdam_veerhaven_balcony",
                "emotional": "unshielded_1791_candor_and_closeness -> electric_antwerp_act_2_curtain_resolve",
                "knowledge_gained": "de_schelde_offloaded_in_antwerp_old_scheldt_customs_vault_where_gruber_and_rochefort_booked_thursday_transfer",
            },
            "Katarina Petrova closed Season 4 Act II on Veerhaven balcony uncovering De Schelde's Antwerp vault and Gruber + Rochefort's 48-hour Thursday transfer",
        )
        + "\n\nGABRIEL\n"
        "De Schelde never sank in Channel fog, Helena! De Groot's own 1791 log proves she "
        "offloaded Clarisse's missing Savannah foundry deeds AND our joint 1791 Safe-Conduct Bond "
        "straight inside Antwerp's Old Scheldt Customs Vault! And look at the overnight Belgian "
        "telegraph clipped behind it: Director Alois Gruber AND censured Sebastian Rochefort "
        "just booked an emergency closed-door vault transfer in Antwerp for Thursday morning, "
        "forty-eight hours from now! "
        + sc(
            "W",
            "location",
            "rotterdam_veerhaven_balcony",
            50,
            {
                "atmosphere": "fog_lit_maas_twilight_poised_for_48_hour_antwerp_act_3_sprint",
            },
            "Season 4 Act II closed on Rotterdam's Veerhaven balcony poised for the 48-hour sprint south to Antwerp's Old Scheldt Customs Vault",
        )
        + " Seven days to January nineteenth, forty-eight hours to Antwerp, zero border bars, and "
        "zero masks left. Pack warm wool, Celeste; tomorrow morning all three of us take the "
        "first train south to the Scheldt!\n\n"
        "FADE OUT."
    )

    beat_224 = {
        "turn_metadata": {
            "beat_id": 224,
            "scene_title": "Seven Days to the Antwerp Tide",
            "location_id": "rotterdam_veerhaven_balcony",
            "in_world_timestamp": "2027-01-12T17:45:00Z",
            "in_world_day_label": "Tuesday, Jan 12, 2027 - 6:45 PM CET / 12:45 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 25 minutes",
            "calendar_check": "Advances monotonically +4h25m from Beat 223 (2027-01-12T13:20:00Z -> 2027-01-12T17:45:00Z, Tue Jan 12, 6:45 PM CET / 12:45 PM EST). Exact 168h (7 days) remaining to Tue Jan 19 noon CET and 48h to Thu Jan 14 Antwerp transfer!",
            "why_cut_here": "Delivers an electric Season 4 Act II Curtain: pays off Katarina's clean Exception Two release of Hendrikus de Groot (just like Etienne Vasseur in Season 3!) as uncompelled De Groot voluntarily hands them the 1791 De Schelde Antwerp Customs Vault lead forty-eight hours before Alois Gruber and censured Sebastian Rochefort seize the vault Thursday morning!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina, Gabriel, and Celeste need De Schelde's actual 1791 landing acquittance before Jan 19; wholly uncompelled Hendrikus de Groot refuses to let Willem van Dijk sell Rotterdam's ledger honor to Vienna and Antwerp.",
                    "what_if_they_fail": "Alois Gruber and censured Sebastian Rochefort execute a closed-door transfer at Antwerp's Old Scheldt Customs Vault in 48 hours, burying De Schelde's 1791 discharge forever and locking Vienna's Joint North Sea Appellate Seat on Jan 19.",
                    "why_now": "Thursday morning's Antwerp vault transfer sits strictly forty-eight hours ahead.",
                },
                "value_charge_flip": "blind_search: - -> electric_48_hour_antwerp_sprint",
                "active_opposition_and_clock": "48-hour sprint to Antwerp's Old Scheldt Customs Vault (Thu Jan 14 morning) against Alois Gruber + Sebastian Rochefort + Willem van Dijk; 7 days to Tue Jan 19 noon CET across all four active Season 4 clocks.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Alois Gruber and censured Sebastian Rochefort are 48 hours from quietly emptying Antwerp's Old Scheldt Customs Vault before Jan 19; SHOULD: Honest daylight releases (De Groot choosing to balance the ledger freely) give Katarina, Gabriel, and Celeste the exact coordinate to strike back together.",
            "pressure_and_dilemma": "Racing south from Rotterdam to Antwerp inside 48 hours puts Katarina, Gabriel, and censured Celeste onto Sebastian Rochefort's home Scheldt turf while keeping zero innocent Belgian or Dutch mortals compelled.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "The 90-day Rotterdam-Antwerp syndicate audit literally returns to Antwerp's Old Scheldt Customs Vault for Act III.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Commissioner Eleanor Rutledge locked Harriet Hollis's Charleston Marine Safety Fund treble-interest docket cleanly onto the Jan 19 European verdict.",
                },
                {
                    "trigger_id": "trg_s4_rotterdam_general_average_escrow_lock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_celeste", "npc_willem_van_dijk", "npc_camille_bouchard"],
                    "interaction_or_collision": "Celeste's 1919 Paris bank stands free, Bi-River conservation wires run cleanly for Ingrid Steiner in Savannah, and 7 days remain on Jan 19's umbrella safe-conduct.",
                },
                {
                    "trigger_id": "trg_s4_deschelde_1791_appellate_seat_lock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_gabriel", "npc_helena", "npc_celeste", "npc_willem_van_dijk", "npc_alois_gruber"],
                    "interaction_or_collision": "7-day (168h) appellate lock collides immediately with Gruber and Sebastian Rochefort's 48-hour Thursday morning Antwerp vault transfer.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Uncompelled Hendrikus de Groot gave them his private 1791 De Schelde docking log voluntarily",
                        "Clarisse's missing 1791 Savannah foundry deeds and Katarina + Gabriel's joint 1791 Safe-Conduct Bond sit inside Antwerp's Old Scheldt Customs Vault",
                        "Alois Gruber and Sebastian Rochefort booked an emergency Thursday morning closed-door transfer 48 hours ahead",
                    ],
                    "falsely_believes": ["Pieter De Vries will simply stay sidelined in Antwerp rather than resurfacing inside his own Scheldt Customs Vault"],
                    "hides": ["Fierce quiet thrill crossing into Belgium side by side with Katarina under their real names"],
                    "must_not_know": ["What specific Belgian notary guard Gruber and Rochefort stationed inside Old Scheldt Customs Vault"],
                },
                "npc_celeste": {
                    "knows": [
                        "Her 1919 Paris bank is free while her Beat 120 censure stays intact",
                        "Gruber and Sebastian Rochefort plan to strip Antwerp's Old Scheldt Customs Vault Thursday morning",
                    ],
                    "falsely_believes": ["Rotterdam's Willem van Dijk will stay behind in Holland while Gruber handles Antwerp"],
                    "hides": ["Genuine, rare respect watching uncompelled De Groot choose Katarina's side purely because she freed him cleanly"],
                    "must_not_know": ["Whether Willem van Dijk is boarding the exact same Antwerp train tomorrow"],
                },
                "npc_hendrikus_de_groot": {
                    "knows": [
                        "He acted 100% of his own free Dutch mind after Exception Two cleared him yesterday",
                        "Katarina, Gabriel, and Celeste now hold both his 1791 De Schelde docking log and the Thursday Antwerp transfer telegraph",
                    ],
                    "falsely_believes": ["Willem van Dijk will not realize who tipped Antwerp until Thursday morning"],
                    "hides": ["Deep, stubborn 315-year-old Dutch archivist satisfaction balancing Rotterdam's books cleanly"],
                    "must_not_know": ["How fast Van Dijk audits Scheepvaartkwartier's telegraph strips tonight"],
                },
            },
            "cause_and_effect": "Beat 223 locked all four Season 4 compacts onto Tuesday Jan 19 noon CET -> Because Katarina released Hendrikus de Groot cleanly via Exception Two yesterday with zero lingering strings -> Wholly uncompelled De Groot delivers his private 1791 De Schelde docking log and overnight telegraph onto Veerhaven's balcony, launching Act III's 48-hour sprint south to Antwerp's Old Scheldt Customs Vault.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hendrikus_de_groot",
                    "obvious_cliche_reaction": "Climb onto the balcony to deliver a tearful speech pledging eternal loyalty.",
                    "original_chosen_reaction": "Stand dryly under the canal streetlamp on wet brick, toss the heavy brass-clipped log onto the sill declaring his mind 100% his own, tip his wool cap once, and melt into Maas fog.",
                    "new_light_reframe": "Pays off Katarina's ethical restraint with crisp, unsentimental HBO dignity.",
                    "voice_fingerprint_check": "Gruff 315-year-old Dutch vault keeper honoring 'Geen Penning Zonder Kwitantie' on his own free terms.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Hesitate anxiously over facing Sebastian Rochefort on Antwerp home turf.",
                    "original_chosen_reaction": "Read the 48-hour Thursday deadline flatly beneath the lantern and call tomorrow morning's first train south to the Scheldt with grounded certainty.",
                    "new_light_reframe": "Closes Act II on exhilarating forward momentum with Katarina, Gabriel, and Celeste fully united.",
                    "voice_fingerprint_check": "Clean, decisive Southern cadence linking seven days, forty-eight hours, and zero masks.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp recognition that freeing an enemy cleanly in daylight just handed them the key no compulsion could ever hold.",
                    "whole_life_pressure": "Cold Nieuwe Maas fog biting her wool sleeves forty-eight hours ahead of Antwerp.",
                    "sensory_perceptions": {
                        "sight": "De Groot's wool cap tipping once under the amber canal lamp; brass-clipped 1791 docking log open in Gabriel's hands.",
                        "hearing": "Rotterdam's 6:45 PM winter bells, Helena's bright Savannah voice, Maas tug horns.",
                        "touch_and_kinesthetics": "Beat 59 left-palm scar, Beat 119 left-rib scar, healed pale-pink Beat 182 forearm steady against cold iron.",
                        "smell": "Freezing canal brine, wet brick, old brass and vellum.",
                        "taste": "Crisp North Sea winter mist.",
                    },
                    "triggered_memories": ["Standing on Forsyth balcony in Beat 1 wearing a stolen pin versus standing unmasked on Rotterdam's Maas balcony beside Gabriel and Celeste."],
                    "emotions": {
                        "surface_emotion": "electric_unbowed_resolve",
                        "hidden_underlying_emotion": "deep_quiet_awe_at_what_free_will_returns",
                    },
                    "needs": ["Board tomorrow morning's first train south to Antwerp beside Gabriel and Celeste", "Intercept Gruber and Rochefort's Thursday vault transfer cleanly"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unshakeable steadiness standing on European twilight stone with zero border bars and a crystal-clear target in Antwerp.",
                    "whole_life_pressure": "Forty-eight hours to beat Alois Gruber and Sebastian Rochefort into Antwerp's Old Scheldt Customs Vault.",
                    "sensory_perceptions": {
                        "sight": "Belgian telegraph ink crisp beneath the amber balcony lamp beside Beat 1's closed pocket watch.",
                        "hearing": "Rotterdam's twilight bells fading across frozen canal water.",
                        "touch_and_kinesthetics": "Heavy 1791 brass-clipped log solid in his hands beside Katarina's steady shoulder.",
                        "smell": "Canal mist, wet wool, aged maritime paper.",
                        "taste": "Cold winter air.",
                    },
                    "triggered_memories": ["Standing beside Katarina on Forsyth balcony in Beat 208 holding two legal Rotterdam boarding passes."],
                    "emotions": {
                        "surface_emotion": "fierce_grounded_momentum",
                        "hidden_underlying_emotion": "deep_unmasked_partnership_pride",
                    },
                    "needs": ["Coordinate Antwerp's Scheldt vault approach with Savannah and Celeste overnight"],
                    "intentions": "Call the first morning train to Antwerp and keep Katarina's flank clear.",
                    "internal_monologue": "First Etienne Vasseur in New Orleans, now Hendrikus de Groot in Rotterdam. Free a proud craftsman cleanly in daylight, and empires cannot buy their silence. Forty-eight hours to Antwerp; let us go finish 1791 together.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Rare, genuine Parisian admiration watching Katarina's open-cards restraint pay off twice across two continents.",
                    "whole_life_pressure": "Packing warm wool for tomorrow morning's Brussels-Antwerp rail run while keeping her Beat 120 censure intact.",
                    "sensory_perceptions": {
                        "sight": "De Groot disappearing into yellow canal fog; Sebastian Rochefort's name printed crisp on the Antwerp telegraph.",
                        "hearing": "Gabriel calling tomorrow's first train south to the Scheldt.",
                        "touch_and_kinesthetics": "Cold iron balcony rail beneath her bare un-signeted wrist.",
                        "smell": "Maas brine and coal mist.",
                        "taste": "Sharp anticipation.",
                    },
                    "triggered_memories": ["Watching Sebastian Rochefort fall in Savannah in Beat 187 only for Alois Gruber to resurrect him in Belgium."],
                    "emotions": {
                        "surface_emotion": "razor_amused_readiness",
                        "hidden_underlying_emotion": "respect_for_katarinas_daylight_craft",
                    },
                    "needs": ["Check Antwerp's Old Scheldt Customs Vault statutory access rules before boarding tomorrow's train"],
                    "intentions": "Bring Paris Stub #NL-1791-09 and her parliamentary observer standing straight onto Antwerp's morning platform.",
                    "internal_monologue": "Sebastian Rochefort and Alois Gruber crawling back into Antwerp's Old Scheldt Customs Vault forty-eight hours ahead of us. Four centuries old and I am finally enjoying a winter trip south.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": beat_224_script},
        "player_handoff": {
            "active_dilemma": "Wholly uncompelled Hendrikus de Groot just handed you his private 1791 De Schelde docking log proving Clarisse's foundry deeds and your joint 1791 Safe-Conduct Bond sit inside Antwerp's Old Scheldt Customs Vault, where Alois Gruber and Sebastian Rochefort booked an emergency Thursday morning transfer 48 hours from now.",
            "prompt": "Season 4 Act II closes over Rotterdam's winter bells. Ready to board tomorrow morning's first train south to Antwerp beside Gabriel and Celeste for Act III?",
        },
    }

    return [
        (move_221, beat_221),
        (move_222, beat_222),
        (move_223, beat_223),
        (move_224, beat_224),
    ]


def build_chunk_16_beats() -> list[tuple[str, dict[str, Any]]]:
    """Assemble all 16 sequential beats (209-224) for Season 4 Act II."""
    return (
        _build_beats_209_to_212()
        + _build_beats_213_to_216()
        + _build_beats_217_to_220()
        + _build_beats_221_to_224()
    )


def _append_custom_chunk16_qa(
    out_jsonl: Path,
    preserved_prior_curated: list[dict[str, Any]],
) -> int:
    """Append curated multi-hop Season 4 Act II (Beat 1 -> Beat 224) QA benchmarks while
    preserving all prior Season 1-4 Act I curated QA items."""
    existing = [
        json.loads(ln)
        for ln in out_jsonl.read_text(encoding="utf-8").splitlines()
        if ln.strip()
    ]
    seen_questions = {row.get("question", "") for row in existing}
    next_id = len(existing) + 1

    custom_chunk16_items = [
        {
            "category": "season_4_act_2_rotterdam_crossing_and_vienna_subrogation",
            "target_entity": "npc_konrad_weiss",
            "evidence_beats": [23, 96, 187, 208, 209, 210, 211, 212, 216, 217],
            "question": (
                "Trace Katarina and Gabriel's first legal transatlantic crossing since Beat 23's "
                "vacated Austrian customs bar (Beat 209), what Director Alois Gruber's Vienna "
                "courier Konrad Weiss actually carried into Willem van Dijk's Rotterdam Admiralty "
                "Hall (Beats 210-211, 216), and how uncompelled Curator Mevrouw Annelies "
                "Verhoeven and Frau Ingrid Steiner's Jan 10 Savannah arrival disproved Vienna's "
                "1791 subrogation claim (Beats 212, 217)."
            ),
            "ground_truth": {
                "legal_crossing_and_weiss_trap": "Clearing Schiphol pre-clearance openly under both real names after Beat 187 permanently vacated Gabriel's Beat 23 Austrian customs bar (Beat 209), Katarina and Gabriel met censured Celeste on Rotterdam Centraal platform (Beat 210) before facing Willem van Dijk and Alois Gruber's 180-year-old Vienna courier Konrad Weiss at Scheepvaartkwartier Admiralty Hall (Beat 211). Weiss laid down a black-waxed 1791 Haus Bruckner Maritime Subrogation Deed blocking Rotterdam's Inner Dual-Lock Strongbox, later revealing on Scheepvaartkwartier quay that Gruber's real goal is trading subrogation for a Joint Vienna-Rotterdam North Sea Appellate Seat to outvote Mathilde von Sternberg while waving a 1922 Josefstadt guild ground-lease bluff aimed at Frau Ingrid Steiner (Beat 216).",
                "uncompelled_daylight_refutation": "Using Camille's certified 1791 'De Maas - Delfshaven 1791' ironwork rubbings on pure archival merit, uncompelled Curator Mevrouw Annelies Verhoeven matched the four-notch Delfshaven crown punch to page twelve of Rotterdam's public 1791 Harbor Ballast & Foundry Register proving Clarisse paid 22,000 Dutch guilders directly via Paris Stub #NL-1791-09 with zero Vienna subrogation (Beat 212). On Sunday Jan 10, uncompelled Frau Ingrid Steiner landed safely at Savannah's Whitaker Archive, shattered Weiss's 1922 lease bluff with her paid-in-full April 1958 freehold receipt, and produced a 1791 rag-paper watermark rubbing proving Heinrich Bruckner cancelled Vienna's De Maas subrogation in March 1791 (Beat 217).",
            },
        },
        {
            "category": "season_4_act_2_degroot_trigger_lifecycle_and_autonomous_payoff",
            "target_entity": "npc_hendrikus_de_groot",
            "evidence_beats": [163, 201, 211, 212, 214, 215, 218, 219, 220, 221, 224],
            "question": (
                "Audit the complete lifecycle of trg_s4_degroot_delfshaven_acquittance_echo across "
                "Beats 214-224, verifying Helena's Beat 163 open-cards written off-switch oath, "
                "zero innocent Dutch mortals touched, Van Dijk's 1602 VOC Charter Seal Exception 1 "
                "collision, Exception 2's clean dissolution to expired, and Hendrikus de Groot's "
                "wholly autonomous Act II Curtain action."
            ),
            "ground_truth": {
                "planting_and_safeguards": "After uncompelled Curator Verhoeven revealed Hendrikus de Groot's 1698 Delfshaven motto ('Geen Penning Zonder Kwitantie') and solitary Friday 6:15 PM tidal-gauge walk (Beat 212), Katarina honored Beat 163's open-cards oath live on Savannah's wire by handing Gabriel and Celeste the written Exception Two off-switch card ('Delfshaven Foundry, March 1791, Twenty-Two Thousand Guilders') in advance (Beat 214). With Gabriel holding Delfshaven's canal bridge ensuring zero Dutch mortals within four blocks, Katarina planted trg_s4_degroot_delfshaven_acquittance_echo strictly on culpable 315-year-old immortal De Groot (Beat 215), and restrained Celeste from mugging Konrad Weiss in a dark alley Sunday night (Beat 218).",
                "collision_dissolution_and_autonomous_return": "When Weiss invoked Admiralty Statutory Forfeiture Monday morning (Beat 219), De Groot's rule fired live forcing him to unbolt the inner strongbox and place wet-ink 1791 Delfshaven Acquittance #NL-1791-09 beneath Henrik Lindholm's live Geneva lens before Willem van Dijk slammed Rotterdam's gold 1602 VOC Admiralty Chamber Charter Seal beside Weiss's wet-ink 1791 Warrant to trip Exception 1 (Beat 220). Gabriel and Celeste stepped forward laying Camille's rubbing beside Paris Stub #NL-1791-09 and speaking Exception Two, dissolving De Groot cleanly to expired (Beat 221). Acting 100% of his own freed mind Tuesday twilight, De Groot tossed his private 1791 De Schelde docking log and Antwerp transfer telegraph onto Veerhaven's balcony exposing Gruber and censured Sebastian Rochefort's 48-hour Thursday morning raid on Antwerp's Old Scheldt Customs Vault (Beat 224).",
            },
        },
        {
            "category": "season_4_act_2_paris_bank_freed_and_deschelde_midpoint_reversal",
            "target_entity": "npc_willem_van_dijk",
            "evidence_beats": [120, 198, 206, 207, 221, 222, 223, 224],
            "question": (
                "Explain the 'Yes, But At a Steep Cost' Midpoint reversal inside Scheepvaartkwartier "
                "Admiralty Vault (Beat 221), verifying what was won for Celeste's 1919 Paris bank "
                "and Savannah's Bi-River Endowment, what hidden 1791 reverse endorsement Van Dijk "
                "exposed on Acquittance #NL-1791-09, and how trg_s4_deschelde_1791_appellate_seat_lock "
                "coupled Rotterdam, Vienna, and Charleston's Harriet Hollis docket onto Tue Jan 19."
            ),
            "ground_truth": {
                "midpoint_victory_and_reversal": "Corroborated by Paris Stub #NL-1791-09, uncompelled Mevrouw Verhoeven's municipal 1791 Foundry Register, and Frau Ingrid Steiner's 1791 Heinrich Bruckner cancellation rubbing, Henrik Lindholm denied Weiss's Statutory Forfeiture, LIFTED Rotterdam's provisional attachment on Celeste's 1919 Paris Merchant Bank (keeping her Beat 120 Two-Year Censure intact), and UNFROZE European conservation wires of Savannah's Bi-River Endowment on Mon Jan 11 (Beat 221). Van Dijk immediately conceded De Maas and flipped Acquittance #NL-1791-09 face down under Geneva's camera to reveal a genuine 1791 reverse endorsement naming sister brigantine De Schelde carrying half of Clarisse's Savannah foundry deeds plus a joint 1791 Dutch Safe-Conduct Bond co-signed by Katarina Petrova and Gabriel.",
                "appellate_seat_lock_and_charleston_coupling": "After Katarina and Gabriel reconciled March 1791 off Dover honestly overnight (Beat 222), Celeste, Grafin Mathilde von Sternberg, Sovereign Eighth Peer Helena, and Katarina co-entered trg_s4_deschelde_1791_appellate_seat_lock (168h expiring Tue Jan 19 noon CET): proving De Schelde's 1791 landing acquittance kills Vienna's Joint North Sea Appellate Seat permanently AND compels Rotterdam's Maas Exchange to pay statutory treble 1986 marine-fraud restitution straight into Harriet Hollis's Charleston Dockworkers' Marine Safety Fund (Beats 214, 223-224).",
            },
        },
        {
            "category": "zero_innocent_mortal_compulsion_season_4_act_2",
            "target_entity": "npc_annelies_verhoeven",
            "evidence_beats": [209, 212, 214, 215, 217, 219, 221, 223, 224],
            "question": (
                "Verify that zero innocent mortals were compelled anywhere across Season 4 Act II "
                "(Beats 209-224) across Savannah, Charleston, New Orleans, and Rotterdam."
            ),
            "ground_truth": {
                "zero_mortal_compulsion_verified": "Zero innocent mortals were compelled anywhere in Beats 209-224. Only culpable 315-year-old immortal Chief Vault Keeper Hendrikus de Groot was targeted (Beat 215) with Gabriel securing zero Dutch mortals within four blocks, and cleanly dissolved to expired via Exception 2 (Beat 221). Rotterdam Curator Mevrouw Annelies Verhoeven, Frau Ingrid Steiner, Harriet Hollis, Commissioner Eleanor Rutledge, Helena, Camille Bouchard-Dupre, Marcel, Dr. Margot Beauchamp, Arthur Pendelton, Raymond Cleary, Lukas Steiner, and Magistrate Beatrice Moreau all acted with 100% uncompelled autonomy.",
            },
        },
        {
            "category": "season_4_act_2_intimacy_scars_and_active_clocks_entering_chunk_17",
            "target_entity": "pc_katarina",
            "evidence_beats": [1, 59, 64, 119, 120, 182, 187, 213, 222, 223, 224],
            "question": (
                "Audit Season 4 Act II's two earned consensual adult sensual sequences (Beats 213 "
                "and 222) and verify all continuity invariants and active triggers entering Chunk "
                "17 (Antwerp Act III)."
            ),
            "ground_truth": {
                "intimacy_sequences": "Beat 213 (Thu Jan 7 night in candlelit Veerhaven Canal Inn on their first legal European night together in a century -> FADE OUT/IN -> Fri Jan 8 morning Gruber/Charleston alarm) and Beat 222 (Mon Jan 11 night reconciling March 1791's De Schelde crossing off Dover -> FADE OUT/IN -> Tue Jan 12 morning Paris reopening and Sternberg cables) both maintain 50% non-graphic soft-erotic adult prose and 50% crisp HBO fade-to-black.",
                "invariants_and_clocks_at_beat_224": "Katarina stands openly under her true legal name carrying Beat 59 silver left-palm scar, Beat 119 left-rib scar, and healed pale-pink Beat 182 Bayou St. John right-forearm scar. Gabriel carries Beat 59 silver rib scar with Beat 23 Austrian customs bar permanently lifted. Celeste's restored 1919 Paris Merchant Bank is unencumbered while her Beat 120 Two-Year Geneva Enforcement Censure stays scrupulously intact. Frau Ingrid Steiner is safely in Savannah restoring Whitaker Archive's 1790 bindings; Bull Street's 1790 Patent, Camille's 1842 Gulf Sanctuary Annex, and all 18,000 oz public Bi-River Endowment bullion remain inviolate. Four active Season 4 triggers enter Chunk 17 alongside the 48-hour sprint to Antwerp's Old Scheldt Customs Vault (Thu Jan 14): trg_s4_rotterdam_antwerp_1790_syndicate_audit, trg_s4_charleston_1986_harbor_reckoning, trg_s4_rotterdam_general_average_escrow_lock, and trg_s4_deschelde_1791_appellate_seat_lock.",
            },
        },
    ]

    for row in preserved_prior_curated + custom_chunk16_items:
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


def _write_chunk_17_handoff(engine: RPGStateEngine, out_path: Path) -> Path:
    """Emit chunk_17_handoff.md combining a crisp Season 4 Act II Complete Ledger & Act III
    Antwerp Launchpad Brief (Beats 225-240) with the deterministic Beat 224 folded state."""
    generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=17,
        beats_per_chunk=16,
        out_path=out_path,
    )
    base_md = out_path.read_text(encoding="utf-8")
    season4_act3_banner = """# Season 4 Act III Launchpad Handoff Brief - *Magnolia Vault: The Velvet Alibi* (Chunk 17, Beats 225-240)

## Season 4 Act II Complete Ledger (Beats 209-224 Settled - 224 Cumulative Beats!)
- **What Just Happened (Wednesday Jan 6, 2027 7:15 AM EST -> Tuesday Jan 12, 2027 6:45 PM CET):**
  - **Legal Atlantic Crossing & Rotterdam Admiralty Ambush (Beats 209-212):** With **Gabriel's Beat 23 Austrian customs bar permanently vacated**, Katarina and Gabriel cleared Schiphol European pre-clearance openly under both true legal names carrying **Camille's** certified 1791 *"De Maas - Delfshaven 1791"* ironwork rubbings after **Helena** held Katarina bluntly to her open-cards oath and **Marcel** tossed Gabriel a spare German-silver loupe (Beat 209). On sleet-lashed Rotterdam Centraal platform, a spiky, censured **Celeste** (1919 Paris bank under Dutch attachment, Beat 120 censure intact) identified **Alois Gruber's** Rhine courier as 180-year-old **Konrad Weiss** (Beat 210). Inside **Willem van Dijk's Scheepvaartkwartier Admiralty Hall** before live Geneva cameras (**Henrik Lindholm**), Weiss slapped down a black-waxed **1791 Haus Bruckner Maritime Subrogation Deed** blocking Rotterdam's Inner Dual-Lock Strongbox while brushing aside 315-year-old Chief Vault Keeper **Hendrikus de Groot's** Delfshaven key ring (Beat 211). Racing west to **Historic Delfshaven Maritime Museum**, Katarina presented Camille's four-notch ironwork rubbing strictly on archival merit to **100% uncompelled Curator Mevrouw Annelies Verhoeven**, who matched it to page twelve of Rotterdam's public **1791 Harbor Ballast & Foundry Register** proving Clarisse paid `22,000 guilders` directly via Paris Stub `#NL-1791-09` free of Vienna, while tipping De Groot's 1698 motto (*"Geen Penning Zonder Kwitantie"*) and solitary Friday 6:15 PM tidal-gauge walk (Beat 212).
  - **Open-Cards Oath, Charleston Addendum & Delfshaven Quay (Beats 213-216):** Following an earned unmasked night above Veerhaven canal fading into Gruber's midnight **Admiralty Statutory Forfeiture** alert (Beat 213), Savannah's Friday wire brought **Arthur Pendelton's** Charleston report: uncompelled **Harriet Hollis** accepted Katarina's `$64,000` principal into escrow without signing a fake waiver and petitioned **Commissioner Eleanor Rutledge** to attach Bram Vermeer's impounded Folio 19 fraud penalty to a **Charleston Dockworkers' Marine Safety Fund**; Katarina then honored Beat 163's open-cards oath by handing **Gabriel and Celeste** the written Exception Two card (*"Delfshaven Foundry, March 1791, Twenty-Two Thousand Guilders"*) verified live by Helena (Beat 214). On deserted Delfshaven Old Tidal Quay (Gabriel guarding zero Dutch mortals within four blocks), Katarina planted **`trg_s4_degroot_delfshaven_acquittance_echo`** strictly on culpable immortal **Hendrikus de Groot**, learning Van Dijk already locked Rotterdam's gold **1602 VOC Seal** beside Weiss's 1791 Warrant for Exception One (Beat 215). Saturday afternoon on Scheepvaartkwartier quay, **Konrad Weiss** revealed Gruber's real endgame, trading subrogation for a **Joint Vienna-Rotterdam North Sea Appellate Seat**, and waved a **1922 Josefstadt ground-lease** threat aimed at **Frau Ingrid Steiner** ahead of her Sunday landing (Beat 216).
  - **Ingrid Steiner's Jan 10 Arrival & The Admiralty Vault Reversal (Beats 217-221):** On **Sunday Jan 10**, **100% uncompelled Frau Ingrid Steiner** landed safely at Savannah's Whitaker Archive, shredded Weiss's 1922 lease bluff with her paid-in-full **April 1958 freehold receipt**, and produced a **1791 rag-paper watermark rubbing** proving Heinrich Bruckner himself cancelled Vienna's *De Maas* subrogation in March 1791 (Beat 217). After Katarina and Gabriel held **Celeste** cleanly off a dark-alley ambush of Weiss Sunday night (Beat 218), Van Dijk unbolted Rotterdam's outer Admiralty Vault Monday 10:00 AM CET as Weiss invoked Statutory Forfeiture (Beat 219). Sixteen minutes later `trg_s4_degroot_delfshaven_acquittance_echo` fired live forcing De Groot to expose wet-ink **Acquittance `#NL-1791-09`** and Van Dijk's suppressed 1791 double-ledger postscript before Van Dijk slammed the **1602 VOC Seal + Weiss's Warrant** tripping Exception One (Beat 220). Gabriel and Celeste spoke Exception Two beside Camille's rubbing and Paris Stub `#NL-1791-09`, **dissolving De Groot cleanly to `expired`**, while uncompelled Curator Verhoeven corroborated Ingrid Steiner's scan: **Henrik Lindholm denied Statutory Forfeiture, LIFTED the Dutch attachment on Celeste's 1919 Paris Merchant Bank (Beat 120 censure intact), and UNFROZE Bi-River Endowment European conservation wires!** Yet in an icy Midpoint reversal, Van Dijk conceded *De Maas* and flipped Acquittance `#NL-1791-09` face down exposing a genuine **1791 Reverse Endorsement** naming sister brigantine ***De Schelde*** carrying half of Clarisse's Savannah foundry deeds AND a **joint 1791 Dutch Safe-Conduct Bond co-signed by Katarina Petrova AND Gabriel** (Beat 221).
  - **Reconciling 1791, The Seven-Day Appellate Lock & Antwerp's 48-Hour Countdown (Beats 222-224):** Reconciling March 1791's *De Schelde* crossing off Dover in an earned unmasked night at Veerhaven Inn fading into Celeste's Tuesday confirmation that her Paris bank reopened clear (Beat 222), Celeste, **Grafin Mathilde von Sternberg**, **Helena**, and Katarina co-entered **`trg_s4_deschelde_1791_appellate_seat_lock`** (`168h` expiring **Tue Jan 19 noon CET**), coupling Vienna's Appellate Seat bid directly against statutory treble 1986 marine-fraud restitution straight into **Harriet Hollis's Charleston Dockworkers' Marine Safety Fund** (Beat 223). Closing Act II on Veerhaven's winter twilight balcony as Helena confirmed Frau Ingrid Steiner finished her first 1790 spine and Eleanor Rutledge merged Harriet's docket onto Jan 19, **wholly uncompelled Hendrikus de Groot** stepped under the canal lamp below and tossed his private **1791 *De Schelde* docking log + overnight Belgian telegraph** onto the sill: *De Schelde* never sank; she offloaded Clarisse's missing 1791 foundry deeds AND Katarina + Gabriel's joint 1791 bond inside **Antwerp's Old Scheldt Customs Vault**, where **Director Alois Gruber** AND censured **Sebastian Rochefort** just booked an emergency **Thursday morning closed-door transfer** (`48 hours` away) (Beat 224).

## Active Season 4 Triggers Entering Chunk 17 (Beat 225+)
1. **`trg_s4_deschelde_1791_appellate_seat_lock` (7-Day / 168h Clock -> Expires Tue Jan 19, 2027 12:00 PM CET):** Proving sister brigantine *De Schelde*'s 1791 Antwerp landing acquittance in daylight before Jan 19 kills Vienna's Joint North Sea Appellate Seat permanently AND forces Rotterdam's Maas Exchange to pay statutory treble 1986 marine-fraud restitution into Harriet Hollis's Charleston Dockworkers' Marine Safety Fund; failing grants Vienna & Rotterdam the Joint Appellate Seat.
2. **`trg_s4_rotterdam_general_average_escrow_lock` (14-Day / 336h Clock -> 7 Days Remaining to Tue Jan 19, 2027):** Paris 1919 bank attachment LIFTED and Bi-River Endowment European wires UNFROZEN in Beat 221; remaining 7 days preserve joint European safe-conduct for Katarina & Gabriel and strict sanctuary/zero-mortal-compulsion bounds through the Jan 19 *De Schelde* close.
3. **`trg_s4_rotterdam_antwerp_1790_syndicate_audit` (90-Day / 2160h Overarching Clock):** Now literally converging onto **Antwerp's Old Scheldt Customs Vault** inside 48 hours (Thu Jan 14 morning) against Alois Gruber, censured Sebastian Rochefort, and Willem van Dijk.
4. **`trg_s4_charleston_1986_harbor_reckoning` (30-Day / 720h Overarching Clock):** Commissioner Eleanor Rutledge formally merged uncompelled Harriet Hollis's Charleston Dockworkers' Marine Safety Fund treble-interest docket onto the Jan 19 European verdict.
5. *(`trg_s4_degroot_delfshaven_acquittance_echo` was planted strictly on culpable immortal Hendrikus de Groot in Beat 215, fired in Beat 220, and dissolved cleanly to `expired` via Exception 2 in Beat 221 with ZERO innocent mortals compelled!)*

## Permanent Costs, Scars & Hard Invariants Entering Chunk 17 (Beat 225+)
- **Zero innocent mortals compelled across all 224 beats** (Mevrouw Annelies Verhoeven, Frau Ingrid Steiner, Harriet Hollis, Commissioner Eleanor Rutledge, Helena, Camille Bouchard-Dupre, Maître Simone Broussard, Marcel, Margot Beauchamp, Arthur Pendelton, Owen Gallagher, Raymond Cleary, Lukas Steiner, and Beatrice Moreau remain 100% uncompelled; Hendrikus de Groot freed cleanly in Beat 221 and acted autonomously in Beat 224).
- **Katarina Petrova:** Standing openly under her true legal name (zero aliases); carries Beat 59 silver left-palm scar, Beat 119 left-rib scar, and healed pale-pink Beat 182 Bayou St. John right-forearm iron scar; heading south to Antwerp tomorrow morning beside Gabriel and Celeste carrying De Groot's 1791 *De Schelde* docking log and Camille's rubbings.
- **Gabriel:** Carries Beat 59 silver rib scar + faded Beat 182 forearm graze; **Beat 23 Austrian customs bar PERMANENTLY VACATED & LIFTED**; reconciled March 1791 off Dover honestly with Katarina.
- **Celeste de Montclair:** **1919 Paris Merchant Bank UNENCUMBERED AND FREE**; **Beat 120 Two-Year Geneva Enforcement Censure stays scrupulously intact**; heading south to Antwerp beside Katarina and Gabriel.
- **Savannah & New Orleans Home Front:** Helena's 1790 Bull Street Patent, Camille's 1842 Gulf Sanctuary Annex, and all 18,000 oz Bi-River Public Preservation Endowment bullion remain permanently inviolate; European conservation wires unfrozen; **Frau Ingrid Steiner** safely arrived Jan 10 and actively restoring Whitaker Archive's 1790 bindings.

---

"""
    out_path.write_text(season4_act3_banner + base_md, encoding="utf-8")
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
    if engine.beat_count != 208:
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_15.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 208, (
        f"Expected Chunk 15 checkpoint at beat_count == 208, got beat_count == {engine.beat_count}."
    )

    # Preserve existing curated non-auto Season 1-4 Act I QA items before export refreshes auto items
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

    beats = build_chunk_16_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 16 (Beats 209-224), got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_summaries: list[dict[str, Any]] = []
    chunk_16_records: list[dict[str, Any]] = []

    for offset, (player_move, beat_json) in enumerate(beats, start=209):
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
        chunk_16_records.append(rec)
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

    # Write chunk_16_beats.jsonl explicitly alongside cumulative beats.jsonl
    chunk_16_jsonl = OUT_DIR / "chunk_16_beats.jsonl"
    with chunk_16_jsonl.open("w", encoding="utf-8") as f:
        for rec in chunk_16_records:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    # Append crisp ~150-word Season 4 Act II chronicle summary for Chunk 16 (Beats 209-224)
    engine.arc_summaries.append({
        "chunk": 16,
        "beat_range": "209-224",
        "in_world_span": "2027-01-06T12:15:00Z -> 2027-01-12T17:45:00Z",
        "summary": (
            "Crossing the Atlantic legally together for the first time in a century after Beat "
            "23's vacated Austrian bar, Katarina and Gabriel joined censured Celeste in Rotterdam "
            "to confront Willem van Dijk and Alois Gruber's Vienna courier Konrad Weiss, who "
            "blocked the inner Admiralty strongbox with a 1791 Haus Bruckner Subrogation Deed "
            "to seek a Joint North Sea Appellate Seat. Uncompelled Curator Mevrouw Annelies "
            "Verhoeven matched Camille's 1791 Delfshaven iron rubbing to Rotterdam's public "
            "foundry register proving Clarisse paid 22,000 guilders free of Vienna, while "
            "uncompelled Frau Ingrid Steiner arrived in Savannah Jan 10, broke Weiss's 1922 "
            "lease bluff with her 1958 freehold receipt, and supplied Heinrich Bruckner's "
            "cancelled 1791 watermark. After planting and cleanly dissolving "
            "trg_s4_degroot_delfshaven_acquittance_echo on culpable immortal Hendrikus de Groot, "
            "Henrik Lindholm freed Celeste's 1919 Paris bank and Bi-River wires, only for Van "
            "Dijk to flip Acquittance #NL-1791-09 exposing sister ship De Schelde and Katarina "
            "and Gabriel's 1791 bond, locking trg_s4_deschelde_1791_appellate_seat_lock before "
            "freed De Groot tipped Gruber and Rochefort's 48-hour Antwerp vault raid."
        ),
    })

    # Save deterministic cumulative checkpoint (224 beats) and regenerate all exports
    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    sp_em_dashes = sp_text.count("\u2014")
    sp_en_dashes = sp_text.count("\u2013")
    assert sp_em_dashes == 0, f"FULL_SCREENPLAY.fountain contains {sp_em_dashes} em-dashes!"
    assert sp_en_dashes == 0, f"FULL_SCREENPLAY.fountain contains {sp_en_dashes} en-dashes!"

    qa_info = export_benchmark_qa(engine, qa_path)
    total_qa_items = _append_custom_chunk16_qa(qa_path, preserved_curated)
    assert total_qa_items >= 620, f"Expected >= 620 benchmark QA items, got {total_qa_items}"

    handoff_path = _write_chunk_17_handoff(engine, OUT_DIR / "chunk_17_handoff.md")

    chunk_16_visible_words = sum(b["visible_words"] for b in beat_summaries)
    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")]
    expired_triggers = [tid for tid, tr in engine.triggers.items() if tr.status == "expired"]

    assert active_triggers == [
        "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
        "trg_s4_charleston_1986_harbor_reckoning",
        "trg_s4_rotterdam_general_average_escrow_lock",
        "trg_s4_deschelde_1791_appellate_seat_lock",
    ], f"Unexpected active triggers at Beat 224: {active_triggers}"
    assert "trg_s4_degroot_delfshaven_acquittance_echo" in expired_triggers, (
        "Expected trg_s4_degroot_delfshaven_acquittance_echo to be cleanly expired at Beat 221!"
    )
    assert engine.rolling_lexicon_counts == {"bare_body": 1}, (
        f"Expected rolling_lexicon_counts == {{'bare_body': 1}}, got {engine.rolling_lexicon_counts}"
    )

    summary = {
        "status": "SUCCESS",
        "season_4_act_2_complete": True,
        "validation_errors": total_errors,
        "validation_warnings": total_warnings,
        "beat_count": engine.beat_count,
        "chunk_16_visible_words": chunk_16_visible_words,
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
            "chunk_16_beats_jsonl": str(chunk_16_jsonl),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": qa_info["out_path"],
            "chunk_17_handoff": str(handoff_path),
        },
        "per_beat": beat_summaries,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
