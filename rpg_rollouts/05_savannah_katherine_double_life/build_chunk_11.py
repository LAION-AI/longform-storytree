#!/usr/bin/env python3
"""Build, validate, fold, and export Chunk 11 - Season 3 Act I (Beats 129-144) of:
Magnolia Vault: The Velvet Alibi (05_savannah_katherine_double_life).

Season 3 Act I: New Orleans Probate 1919-B & The Biennial Atlantic Audit.
Resumes deterministically from the verified Chunk 10 Season 2 Finale checkpoint
(beat_count == 128) via RPGStateEngine.load_checkpoint(OUT_DIR) (auto-rebuilding via
build_chunk_10.py if beat_count != 128 for 100% reproducibility), advances 16 sequential
HBO-grade beats (Beats 129-144) with monotonic ISO timestamps starting ten days after
Beat 128 (Tuesday, Dec 15, 2026 onward), validates every beat with 0 errors and 0 warnings,
plants 2 new intricate conditional triggers while colliding active Season 3 triggers live
(with zero innocent Savannah or New Orleans mortals compelled), saves cumulative
world_state.json and beats.jsonl (144 beats), and exports FULL_SCREENPLAY.fountain
(zero em-dashes), benchmark_qa.jsonl (appending rich Beat 1->144 cross-season multi-hop &
trigger QA items), and chunk_12_handoff.md (clean Season 3 Act II handoff brief).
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


def _build_beats_129_to_132() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 129-132: Quarter Syndicate advance envoy Olivier Lemaire knocking above
    Forsyth's bolted brass sill to accelerate 1919-B to Friday Dec 18; Gruber nominating
    Antwerp jurist Sebastian Rochefort for the Atlantic Audit; Katarina finally unmasking
    the buried October 1919 New Orleans truth before Helena and Gabriel; and an unguarded
    pre-departure Forsyth gallery night fading into Wednesday morning's departure south."""

    # =========================================================================
    # BEAT 129: Forsyth Square Parlor - The Knock Above the Bolted Sill
    # =========================================================================
    move_129 = (
        "Advancing ten days after our Forsyth balcony toast to Tuesday morning, December 15 at "
        "9:20 AM EST, four days before Vienna's preliminary Atlantic commissioner deadline, I stand "
        "openly beside Gabriel, Helena, Marcel, and Raymond Cleary as three crisp knuckles rap our "
        "oak front door directly above Beat 64's bolted brass threshold sill. Keeping my freshly "
        "healed left ribs quiet beneath tailored wool and resting my Beat 59 scarred left palm on "
        "the mahogany rail, I swing the door open under my true legal name without inviting our "
        "unannounced New Orleans visitor across the consecrated sill and ask him plainly who sent "
        "him onto Savannah brick."
    )

    beat_129_script = (
        "INT. FORSYTH SQUARE TOWNHOUSE PARLOR - MORNING (TUESDAY, DEC 15, 2026 - 9:20 AM EST)\n\n"
        "Winter sun warms the two solid brass screws holding the threshold plate flush in heart-pine. "
        "Olivier Lemaire, thirty-eight in outward years with charcoal Creole tailoring and a silver-tipped "
        "folio, pauses respectfully outside the oak sill, lifting a crimson-ribboned Louisiana notice. "
        + sc(
            "W",
            "person_or_agent",
            "npc_olivier_lemaire",
            50,
            {
                "location": "forsyth_parlor",
                "age": 210,
                "role": "new_orleans_quarter_syndicate_senior_solicitor",
                "emotional": "silk_dry_creole_scrutiny -> poised_legal_provocation",
                "knowledge_gained": "katarina_stands_openly_at_forsyth_square_beside_sovereign_helena_and_gabriel",
            },
            "Quarter Syndicate Senior Solicitor Olivier Lemaire arrived at Forsyth Square's bolted brass sill to serve an accelerated Orleans Parish inspection notice",
        )
        + "\n\nLEMAIRE\n"
        "Good morning, Madame Petrova, and compliments to your carpenter on those two brass threshold "
        "screws. Nobody slips an anonymous warning under this parlor door anymore. Olivier Lemaire, "
        "Senior Solicitor to the Royal Street Quarter Syndicate in New Orleans, acting for Executor "
        "Henri Delacroix on Orleans Parish Succession Docket 1919-B.\n"
        "I will not ask to step across a consecrated Savannah sill uninvited. Simply accept personal "
        "service of our Acte de Mise en Demeure. Because Vienna extinguished your October 1919 Haus "
        "Bruckner credit slip on the stroke of ten, Executor Delacroix exercised his Louisiana civil-law "
        "option advancing preliminary notarial inspection to Friday morning, December eighteenth, at "
        "nine-thirty sharp inside Maître Simone Broussard's Royal Street vault.\n\n"
        "Marcel flexes his newly unslung left shoulder beside the parlor table, squinting dryly past "
        "Helena's sapphire brooch at the crimson parish ribbon. "
        + sc(
            "W",
            "person_or_agent",
            "npc_marcel",
            25,
            {
                "location": "forsyth_parlor",
                "medical_injury": "canvas_sling_removed_tuesday_dec_8_mild_rain_stiffness_remaining",
                "emotional": "wry_relieved_bay_street_warmth -> prickly_protective_lowcountry_guard",
            },
            "Marcel stood unslung beside Forsyth parlor's table clocking the accelerated Louisiana probate notice",
        )
        + "\n\nMARCEL\n"
        "Sling came off last Tuesday, buddy, so I can carry heavy furniture again if you step across "
        "that pine sill. What kind of Louisiana court jumps a twenty-one-day probate calendar straight "
        "to Friday morning?\n\n"
        "RAYMOND\n"
        "One timed deliberately twenty-four hours ahead of Saturday's Atlantic audit commissioner "
        "deadline, Mister Marcel. Look at the parish docket date stamp, Miss Helena. If New Orleans "
        "encumbers Clarisse Bouchard's Gulf trust on Friday, Vienna hears about it before Saturday noon.\n\n"
        "HELENA\n"
        "Tell Executor Delacroix we read calendars in Savannah too, Monsieur Lemaire. Wait before you "
        "turn down the steps. Does your Friday morning inspection name only my ancestor's 1919 trust, "
        "or are you bringing something else out of Henri Delacroix's safe?\n\n"
        "Lemaire's cool dark eyes flick once from Katarina's stitched left rib line to Gabriel's "
        "unmoving stance beside the mantel. "
        + sc(
            "W",
            "object",
            "obj_nola_1919_acceleration_writ",
            50,
            {
                "spatial_location": "forsyth_parlor_table_beside_1919_letter",
                "physical_condition": "crimson_ribboned_orleans_parish_acte_de_mise_en_demeure_for_friday_dec_18",
                "ownership_possession": "served_personally_on_katarina_and_helena_by_olivier_lemaire",
            },
            "Lemaire served Delacroix's accelerated Friday Dec 18 notarial inspection writ directly onto Forsyth Square",
        )
        + "\n\nLEMAIRE\n"
        "My principal is a thorough civil-law gentleman, Mademoiselle Bouchard. He asks only that "
        "Madame Petrova remember to keep her ribs dry on the flight south, and that she tell Monsieur "
        "Gabriel what wet-ink promise sits sealed beside her October 1919 credit receipt before Friday "
        "morning's bell. Nine-thirty sharp on Royal Street. Good day to you all.\n\n"
        "GABRIEL\n"
        "Henri Delacroix. Four centuries in the French Quarter, and he still sends lawyers to drop "
        "needles on a front porch. Magistrate Moreau expects us at River Street Exchange at eleven-ten "
        "for Geneva's commissioner call, Katarina, and right after that you and I are finally reading "
        "October 1919 without a single skipped line."
    )

    beat_129 = {
        "turn_metadata": {
            "beat_id": 129,
            "scene_title": "The Knock Above the Bolted Sill",
            "location_id": "forsyth_parlor",
            "in_world_timestamp": "2026-12-15T14:20:00Z",
            "in_world_day_label": "Tuesday, Dec 15, 2026 - 9:20 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "9 days 15 hours 30 minutes",
            "calendar_check": "Advances monotonically from Beat 128 (Sat Dec 05, 2026 22:50 UTC) to Tue Dec 15, 2026 14:20 UTC (9:20 AM EST). 96h 20m remain to Dec 19 Atlantic commissioner deadline; 264h 20m remain to Dec 26 Orleans Parish outer deadline.",
            "why_cut_here": "Pays off Beat 128's Fog of War hint (Quarter Syndicate courier on Savannah's riverfront), honors Beat 64's bolted brass sill and Beat 124's removed shoulder sling, names Henri Delacroix as Season 3's Louisiana adversary, and compresses the probate collision straight into Friday Dec 18.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Olivier Lemaire wants to force Katarina and Helena into Friday's accelerated Royal Street inspection while rattling Gabriel; Katarina and Helena want full legal clarity without letting Syndicate proxies inside Forsyth Square.",
                    "what_if_they_fail": "Missing Friday morning's accelerated Orleans Parish inspection lets Henri Delacroix petition for provisional partition one day before Saturday's Atlantic commissioner vote.",
                    "why_now": "Ten days after Vienna, Delacroix timed his Louisiana acceleration writ to hit 24 hours before Vienna's Dec 19 commissioner selection clock closes.",
                },
                "value_charge_flip": "season_3_runway: calm_ten_day_breather -> compressed_dual_front_collision",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (accelerated to Fri Dec 18 9:30 AM CST inside Dec 26 window); trg_s3_atlantic_eighth_seat_governance_audit (4 days / 96h 20m left to Sat Dec 19 14:40 UTC).",
                "someone_behaves_badly": "Olivier Lemaire smoothly needles Katarina's fresh Beat 119 left-rib scar and baits Gabriel publicly about a concealed October 1919 wet-ink promise.",
            },
            "core_problem": "IS: Henri Delacroix just weaponized Louisiana civil-law acceleration to collide Orleans Parish 1919-B directly into Savannah's Dec 19 Atlantic commissioner vote while hinting at Katarina's buried 1919 secret; SHOULD: Katarina, Helena, and Gabriel must face both fronts unmasked without touching an innocent mortal mind.",
            "pressure_and_dilemma": "Flying to New Orleans by Friday risks leaving Savannah exposed during Saturday's Atlantic commissioner vote, while staying in Georgia hands Henri Delacroix an unopposed provisional partition.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "239.67h / 504.0h elapsed; Delacroix's Acte de Mise en Demeure accelerates physical notarial inspection to Friday Dec 18 9:30 AM CST, colliding directly with the Dec 19 Atlantic commissioner deadline.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "239.67h / 336.0h elapsed (96h 20m remaining); River Street Exchange commissioner wire convenes at 11:10 AM EST.",
                },
            ],
            "who_knows_what": {
                "npc_olivier_lemaire": {
                    "knows": [
                        "Katarina Petrova lives openly at Forsyth Square beside Gabriel and Sovereign Eighth Peer Helena",
                        "Delacroix holds Katarina's original October 1919 wet-ink Bourbon Street Silence Covenant inside his Royal Street vault",
                    ],
                    "falsely_believes": ["Katarina will still try to buy a quiet back-channel settlement once Gabriel hears about the 1919 covenant"],
                    "hides": ["Quiet professional irritation at Henri Delacroix sending him to Savannah like a process server instead of letting him lead the notarial brief"],
                    "must_not_know": ["How completely Katarina abandoned hidden aliases and escape kits during Seasons 1 and 2"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Henri Delacroix is the 380-year-old Quarter Syndicate executor behind Orleans Parish 1919-B",
                        "Lemaire just hinted that Katarina signed a second October 1919 wet-ink promise beside Haus Bruckner's credit slip",
                    ],
                    "falsely_believes": ["Katarina's 1919 promise to Delacroix was merely a commercial collateral pledge rather than a pact bought to save Gabriel's own life"],
                    "hides": ["Cold prickle of 107-year-old memory hearing Henri Delacroix's name on Savannah brick"],
                    "must_not_know": ["That Katarina bought off Delacroix's daytime bounty on Gabriel in October 1919"],
                },
                "npc_helena": {
                    "knows": [
                        "Preliminary notarial inspection in New Orleans is now accelerated to Friday Dec 18 at 9:30 AM CST inside Maître Simone Broussard's Royal Street vault",
                        "Friday's date was chosen specifically to precede Saturday's Atlantic commissioner deadline by twenty-four hours",
                    ],
                    "falsely_believes": ["Vienna's Atlantic audit and New Orleans 1919-B are only opportunistically adjacent rather than financially linked through Antwerp"],
                    "hides": ["Sharp protective vigilance over her ancestor's Louisiana trust and Katarina's healing ribs"],
                    "must_not_know": ["That Director Alois Gruber's Antwerp commissioner nominee holds a silent 1919 tariff stake inside Delacroix's Syndicate"],
                },
                "npc_marcel": {
                    "knows": [
                        "His shoulder sling came off last Tuesday and Bay Street's underwriting stays solid",
                        "A sharp-dressed New Orleans estate lawyer just accelerated Helena's family probate hearing to Friday morning",
                    ],
                    "falsely_believes": ["Henri Delacroix is merely a ruthless old-money Creole real-estate trustee"],
                    "hides": ["Genuine protective grit watching out for Helena and Katarina"],
                    "must_not_know": ["That vampires, compulsion, or Henri Delacroix's 380-year Syndicate exist"],
                },
            },
            "cause_and_effect": "Discharging Katarina's 1919 voucher in Vienna unsealed Orleans Parish 1919-B -> Because Henri Delacroix accelerated notarial inspection to Friday Dec 18 via Olivier Lemaire -> Katarina, Helena, and Gabriel face an immediate collision with Saturday's Atlantic commissioner vote and Katarina's buried 1919 truth.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_olivier_lemaire",
                    "obvious_cliche_reaction": "Sneer like a melodramatic gothic henchman and threaten to murder everyone in Savannah.",
                    "original_chosen_reaction": "Compliment the bolted brass sill with immaculate Creole civil-law courtesy, serve crisp personal notice outside consecrated threshold rules, and drop one surgical reminder of October 1919.",
                    "new_light_reframe": "Establishes New Orleans's Quarter Syndicate as a sophisticated, legally formidable Napoleonic Code adversary rather than cartoonish thugs.",
                    "voice_fingerprint_check": "Polished Tulane-and-Paris Creole solicitor blending French civil-law terms with razor courtroom poise.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Henri Delacroix's name pulls up the exact scent of wet Bourbon Street magnolia and iron rain from October 1919 while her newly knitted Beat 119 left-rib scar tightens beneath wool.",
                    "whole_life_pressure": "Stitches came out two days ago; must face Beatrice Moreau's 11:10 AM Geneva call and finally speak October 1919 aloud before booking New Orleans.",
                    "sensory_perceptions": {
                        "sight": "Red Orleans Parish wax ribbon gleaming crisp against Lemaire's charcoal sleeve above the bolted brass sill.",
                        "hearing": "Morning streetcars rumbling past Forsyth Park live oaks.",
                        "touch_and_kinesthetics": "Warm oak doorframe beneath her Beat 59 scarred left palm; taut healing ridge along her left ribs.",
                        "smell": "Fresh chicory coffee, pine wax, and cool cedar.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Signing her true name across Henri Delacroix's wet-ink sheet in October 1919 twenty minutes before the port authority raided Bourbon Street."],
                    "emotions": {
                        "surface_emotion": "ice_calm_unmasked_composure",
                        "hidden_underlying_emotion": "sober_determination_to_stop_hiding_1919_from_gabriel_and_helena",
                    },
                    "needs": ["Hear Vienna's commissioner nomination at 11:10 AM", "Tell Gabriel and Helena the unvarnished October 1919 truth before leaving Savannah"],
                    "intentions": "Await player move advancing to River Street Exchange for Beatrice Moreau's 11:10 AM Geneva call.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old 1919 instincts flare sharply at Henri Delacroix's name, yet his Beat 62 kitchen-table pact keeps him anchored beside Katarina instead of retreating into century-old silence.",
                    "whole_life_pressure": "His Austrian customs bar remains logged until the First Biennial Audit clears, meaning he can fly straight into Louisiana beside them with zero border barriers.",
                    "sensory_perceptions": {
                        "sight": "His closed Beat 1 silver pocket watch resting beside the yellowed 1919 letter on the mantel.",
                        "hearing": "Olivier Lemaire's polished leather heels retreating cleanly down brick steps.",
                        "touch_and_kinesthetics": "Old Beat 59 silver rib scar warm under crisp linen.",
                        "smell": "Coffee, oak smoke, and damp Spanish moss.",
                        "taste": "Dry chicory.",
                    },
                    "triggered_memories": ["Finding Katarina's unburned 1919 hotel note slipped beneath his Bourbon Street door minutes before federal sirens filled the street."],
                    "emotions": {
                        "surface_emotion": "granite_quiet_focus",
                        "hidden_underlying_emotion": "braced_unease_wondering_what_katarina_promised_henri_delacroix_in_1919",
                    },
                    "needs": ["Hear Beatrice and Celeste's 11:10 AM Geneva update", "Hear October 1919 straight from Katarina's own mouth this afternoon"],
                    "intentions": "Walk down to River Street Exchange beside Katarina and Helena at eleven-ten.",
                    "internal_monologue": "Henri Delacroix never forgot an unpaid margin in four centuries. Whatever Katarina signed beside his desk in October 1919, this time I am walking straight into New Orleans beside her instead of reading a note on an empty floor.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain tea keeps her thoughts razor-clear as Sovereign Eighth Peer duties collide with sudden family probate pressure.",
                    "whole_life_pressure": "Three private Savannah canvas restorations sit half-varnished on her Bull Street easel while European and Gulf dockets demand her full week.",
                    "sensory_perceptions": {
                        "sight": "Orleans Parish Succession Docket 1919-B's fresh acceleration stamp beside her sapphire brooch.",
                        "hearing": "Marcel flexing his unslung left shoulder with dry Bay Street grit.",
                        "touch_and_kinesthetics": "Warm steel vervain thermos against her wrist.",
                        "smell": "Steeped vervain and mahogany polish.",
                        "taste": "Sharp herbal tea.",
                    },
                    "triggered_memories": ["Standing at Palais Bruckner's marble table realizing Clarisse Bouchard left footprints across two continents."],
                    "emotions": {
                        "surface_emotion": "crisp_sovereign_command",
                        "hidden_underlying_emotion": "prickly_frustration_that_katarina_still_holds_one_unspoken_1919_piece",
                    },
                    "needs": ["Coordinate the Dec 19 commissioner fight with Beatrice Moreau", "Demand the complete October 1919 truth in her studio before booking flights"],
                    "intentions": "Head straight to River Street Exchange for Beatrice's 11:10 AM Geneva call.",
                    "internal_monologue": "Friday morning in New Orleans, Saturday morning on Vienna's clock. Nobody times two hearings twenty-four hours apart by coincidence, and before we board a plane south, Katarina is laying every line of 1919 flat on my worktable.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp judicial vigilance reading Alois Gruber's sudden minority commissioner filing from Vienna overnight.",
                    "whole_life_pressure": "Balancing Chatham County Superior dockets alongside Savannah's brand-new Eighth-Peer diplomatic desk.",
                    "sensory_perceptions": {
                        "sight": "Uncompelled Lukas Steiner matching an Antwerp maritime brokerage serial inside Ingrid's gray notebook against Whitaker Archive's 1919 Gulf rolls.",
                        "hearing": "Encrypted Geneva ticker warming up for Celeste and Mathilde von Sternberg's 11:10 AM call.",
                        "touch_and_kinesthetics": "Brass chambers bell cold under her fingertips.",
                        "smell": "Old vellum and river breeze.",
                        "taste": "Strong black tea.",
                    },
                    "triggered_memories": ["Closing Dietrich Hofmann's escrow safe ten days ago knowing Alois Gruber never plays only one board."],
                    "emotions": {
                        "surface_emotion": "composed_judicial_alertness",
                        "hidden_underlying_emotion": "dry_satisfaction_seeing_lukas_steiner_spot_grubers_antwerp_link_uncompelled",
                    },
                    "needs": ["Brief Helena, Katarina, and Gabriel on Gruber's commissioner nominee Sebastian Rochefort at 11:10 AM"],
                    "intentions": "Open the live Geneva bridge with Celeste and Mathilde von Sternberg the moment Helena arrives.",
                    "internal_monologue": "Alois Gruber blocked Sternberg's moderate candidate overnight and pushed Antwerp's Sebastian Rochefort straight to the top of the ballot. Let us see how quickly he explains why his nominee's brokerage appears in Margot's 1919 Gulf rolls.",
                    "offscreen_activity": "Inside River Street Exchange chambers, Magistrate Beatrice Moreau reviews Director Alois Gruber's overnight nomination of Antwerp maritime jurist Sebastian Rochefort with Dr. Margot Beauchamp and uncompelled Appellate Fellow Lukas Steiner ahead of the 11:10 AM Geneva call.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_129_script},
        "player_handoff": {
            "active_dilemma": "Quarter Syndicate solicitor Olivier Lemaire just accelerated Orleans Parish 1919-B inspection to Friday morning Dec 18, colliding straight into Saturday's Dec 19 Atlantic audit commissioner deadline while hinting at Katarina's concealed 1919 promise.",
            "prompt": "Advancing one hour and fifty minutes to Tuesday at 11:10 AM EST inside Magistrate Beatrice Moreau's River Street Exchange chambers beside Helena, Gabriel, Margot Beauchamp, and uncompelled Lukas Steiner as Geneva's line opens live with censured Celeste and Grafin Mathilde von Sternberg, how do you confront Director Alois Gruber's surprise commissioner play?",
        },
    }

    # =========================================================================
    # BEAT 130: River Street Exchange - The Antwerp Nominee on the Wire
    # =========================================================================
    move_130 = (
        "Advancing one hour and fifty minutes to Tuesday morning at 11:10 AM EST inside Magistrate "
        "Beatrice Moreau's sunlit River Street Exchange chambers beside Helena and Gabriel, I lay "
        "Olivier Lemaire's accelerated Friday Louisiana writ flat beside Beatrice's brass chambers "
        "bell. Greeting uncompelled Dr. Margot Beauchamp and Chatham County Appellate Fellow Lukas "
        "Steiner openly with zero velvet gloss, I ask Beatrice to click Geneva's diplomatic speaker "
        "live so censured observer Celeste and Grafin Mathilde von Sternberg can explain whom "
        "Director Alois Gruber just nominated to chair Savannah's First Biennial Audit."
    )

    beat_130_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - DAY (TUESDAY, DEC 15, 2026 - 11:10 AM EST)\n\n"
        "River sun gleams across oak tables stacked with Whitaker Archive shipping ledgers. Uncompelled "
        "Lukas Steiner flips open his mother Ingrid's waxed-hemp gray notebook beside Dr. Margot Beauchamp "
        "as Magistrate Beatrice Moreau switches Geneva's encrypted diplomatic line live. "
        + sc(
            "M",
            "person_or_agent",
            "npc_lukas_steiner",
            50,
            {
                "location": "river_street_exchange",
                "emotional": "deeply_moved_anchored_belonging -> sharp_focused_fellowship_mastery",
                "knowledge_gained": "antwerp_brokerage_rochefort_maritime_appears_on_1919_gulf_indigo_reinsurance_rolls",
            },
            "Uncompelled Lukas Steiner cross-indexed his mother's Viennese bindings against Margot's 1919 Gulf rolls to spot Sebastian Rochefort's Antwerp underwriting link",
        )
        + "\n\nCELESTE (V.O.)\n"
        "Good morning, Savannah, from Geneva's cold back bench where my two-year censure still lets "
        "me read every ballot slip aloud. Four hours ago Director Alois Gruber rallied his two "
        "minority houses plus one wavering Zurich proxy to deadlock Mathilde's moderate commissioner "
        "candidate. In his place, Gruber formally nominated Antwerp maritime jurist Sebastian Rochefort "
        "to chair Savannah's First Biennial Reciprocal Atlantic Audit.\n\n"
        "STERNBERG (V.O.)\n"
        "Before you bristle, Fraulein Bouchard, listen to why my moderate houses did not laugh "
        "Rochefort off the floor. Sebastian Rochefort holds an immaculate forty-year Antwerp marine "
        "arbitration record and zero visible shares in Haus Bruckner. Unless Savannah produces hard "
        "grounds for recusal before Saturday at nine-forty Eastern, our preliminary ballot locks "
        "Rochefort into the chair for ninety days, giving him first subpoena over Bull Street, Bay "
        "Street, and Monsieur Gabriel's Austrian customs bar.\n\n"
        "Uncompelled Lukas Steiner slides a crisp pencil margin note out of his mother's gray notebook "
        "straight beside Olivier Lemaire's accelerated Friday Louisiana writ on Beatrice's blotter. "
        + sc(
            "W",
            "person_or_agent",
            "npc_sebastian_rochefort",
            50,
            {
                "location": "antwerp_maritime_chambers",
                "age": 290,
                "role": "antwerp_maritime_jurist_and_gruber_biennial_audit_nominee",
                "emotional": "silky_flemish_austrian_poise -> calculating_atlantic_ambition",
                "knowledge_gained": "nominated_by_gruber_to_chair_savannah_first_biennial_audit_pending_dec_19_ballot",
            },
            "Director Alois Gruber nominated Antwerp maritime jurist Sebastian Rochefort to chair Savannah's First Biennial Audit",
        )
        + "\n\nLUKAS STEINER\n"
        "Wait a second, Judge Moreau, look at the date on that New Orleans writ beside Dr. Beauchamp's "
        "1919 Gulf manifest index. My mother stitched an old Antwerp marine reinsurance ledger back "
        "in Vienna twenty years ago; I still remember the house cipher: R-M-19, Rochefort Maritime of "
        "Antwerp. Dr. Beauchamp and I found that exact R-M-19 counter-stamp sitting inside two October "
        "1919 Mississippi quarantine bonds tied to Clarisse Bouchard's Louisiana trust!\n\n"
        "MARGOT\n"
        "Public Savannah customhouse copies, clean as daylight, Beatrice. If this Antwerp gentleman "
        "held silent reinsurance paper inside New Orleans's 1919 Gulf tariffs, then Friday morning's "
        "accelerated probate hearing in Louisiana and Saturday's Atlantic audit ballot are two halves "
        "of the exact same squeeze!\n\n"
        "BEATRICE\n"
        "Hear that clearly, Geneva? Grafin von Sternberg, if Henri Delacroix forces a provisional "
        "partition on Clarisse Bouchard's Gulf trust Friday morning, Savannah's Eighth Seat walks "
        "into Saturday's commissioner ballot with an encumbered Gulf charter, handing Sebastian "
        "Rochefort an uncontested gavel.\n\n"
        "CELESTE (V.O.)\n"
        "Which means two things, Katarina Petrova. First, I will hold Geneva's parliamentary floor "
        "for a conflict-of-interest reciprocity rule once you give me authenticated Louisiana paper "
        "proving Rochefort's Gulf equity. Second, you three had better be standing inside Royal "
        "Street Archive before Henri Delacroix breaks wax Friday morning.\n\n"
        "HELENA\n"
        "We fly south tomorrow morning, Beatrice, with Gabriel right beside us. First, though, "
        "Katarina and I have an overdue appointment under my Bull Street raking lamp at three-forty-five."
    )

    beat_130 = {
        "turn_metadata": {
            "beat_id": 130,
            "scene_title": "The Antwerp Nominee on the Wire",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-12-15T16:10:00Z",
            "in_world_day_label": "Tuesday, Dec 15, 2026 - 11:10 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 50 minutes",
            "calendar_check": "Advances monotonically +1h 50m from Beat 129 (14:20 -> 16:10 UTC, Tuesday Dec 15, 2026). 94h 30m remain to Dec 19 Atlantic commissioner deadline.",
            "why_cut_here": "Connects Season 3's two seemingly separate hooks into one grounded institutional conspiracy via uncompelled Lukas Steiner and Margot Beauchamp, introduces Gruber's Antwerp nominee Sebastian Rochefort, and hands Helena the floor to demand Katarina's full October 1919 confession.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah needs concrete proof of Sebastian Rochefort's hidden Gulf conflict before Saturday's ballot; Gruber and Sternberg want Savannah bound by Vienna's commissioner chair.",
                    "what_if_they_fail": "Sebastian Rochefort takes the 90-day audit chair uncontested, gains subpoena power over Bull & Bay Street, and leaves Gabriel's Austrian customs bar locked.",
                    "why_now": "Gruber deadlocked Sternberg's candidate four hours ago and Delacroix accelerated New Orleans probate to Friday morning, 24 hours before Saturday's ballot.",
                },
                "value_charge_flip": "atlantic_governance: distant_bureaucratic_audit -> live_coordinated_antwerp_nola_pincer",
                "active_opposition_and_clock": "trg_s3_atlantic_eighth_seat_governance_audit (94h 30m to Sat Dec 19 14:40 UTC); trg_s3_nola_1919_bouchard_probate_dock (accelerated to Fri Dec 18 9:30 AM CST).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Director Gruber's minority nominee Sebastian Rochefort looks spotless in Europe while quietly holding 1919 Gulf tariff ties linked to Henri Delacroix's Royal Street Syndicate; SHOULD: Savannah must secure authenticated 1919 Louisiana archive proof before Saturday without compelling a single mortal clerk.",
            "pressure_and_dilemma": "Proving Rochefort's conflict requires unsealing the exact October 1919 New Orleans trust Katarina spent a century hiding.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Now visibly interlocked with Vienna's Dec 19 audit ballot through Lukas Steiner's R-M-19 Gulf reinsurance lead.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "241.5h / 336.0h elapsed; Gruber nominated Sebastian Rochefort, forcing Savannah to prove Gulf conflict of interest before Dec 19.",
                },
            ],
            "who_knows_what": {
                "npc_lukas_steiner": {
                    "knows": [
                        "Antwerp brokerage cipher R-M-19 appears on two 1919 Mississippi quarantine bonds tied to Clarisse Bouchard's estate",
                        "His mother Ingrid once rebound an Antwerp marine reinsurance ledger carrying that exact stamp in Vienna",
                    ],
                    "falsely_believes": ["This is strictly an international commercial reinsurance cartel rigging maritime estate arbitration"],
                    "hides": ["Quiet pride proving his Chatham County appellate fellowship earns real daylight value for Savannah"],
                    "must_not_know": ["Anything about vampires, Henri Delacroix's immortal Syndicate, or supernatural compulsion"],
                },
                "npc_celeste": {
                    "knows": [
                        "Gruber deadlocked Sternberg's candidate and nominated Sebastian Rochefort four hours ago",
                        "Her two-year censure bars unilateral warrants yet preserves her parliamentary floor voice to call a conflict-of-interest vote",
                    ],
                    "falsely_believes": ["Rochefort's Antwerp link will be straightforward to pull once Helena inspects Royal Street Archive"],
                    "hides": ["Sharp parliamentary relish preparing to ambush Alois Gruber legally from Geneva's back bench"],
                    "must_not_know": ["That Katarina signed a personal 1919 Bourbon Street Silence Covenant sitting inside Delacroix's safe"],
                },
                "npc_mathilde_sternberg": {
                    "knows": [
                        "Gruber's nominee Sebastian Rochefort appears clean on European paper",
                        "Savannah now claims a 1919 Gulf tariff tie linking Rochefort to New Orleans",
                    ],
                    "falsely_believes": ["Savannah may be grasping at provincial footnotes to stall her biennial audit"],
                    "hides": ["Cool curiosity watching whether Clarisse Bouchard's granddaughter can outmaneuver Alois Gruber a second time"],
                    "must_not_know": ["How deeply Delacroix and Gruber already coordinated Friday's New Orleans probate strike"],
                },
                "npc_beatrice_moreau": {
                    "knows": [
                        "Delacroix's Friday Dec 18 Louisiana hearing and Gruber's Saturday Dec 19 ballot form a coordinated pincer",
                        "Margot Beauchamp and Lukas Steiner hold clean public Georgia customhouse citations linking R-M-19 to 1919 Gulf bonds",
                    ],
                    "falsely_believes": ["She can hold Savannah's chambers calm until Helena returns from New Orleans"],
                    "hides": ["Fierce constitutional resolve protecting Savannah's brand-new Eighth Seat"],
                    "must_not_know": ["That Sebastian Rochefort will fly straight to Savannah's riverfront before Friday evening"],
                },
            },
            "cause_and_effect": "Gruber deadlocks Vienna's moderate ballot to nominate Antwerp jurist Sebastian Rochefort -> Because uncompelled Lukas Steiner and Margot Beauchamp match R-M-19 to 1919 Gulf quarantine bonds -> Katarina, Helena, and Gabriel must fly to New Orleans tomorrow to defeat Delacroix AND uncover the authenticated Antwerp conflict rider before Saturday.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lukas_steiner",
                    "obvious_cliche_reaction": "Fade into the background as a grateful rescued sidekick.",
                    "original_chosen_reaction": "Use his real Graz appellate training and his mother Ingrid's bookbinding memory to crack Gruber's Antwerp nominee link completely uncompelled.",
                    "new_light_reframe": "Rewards Season 2's zero-compulsion investment in both Lukas and Ingrid Steiner with organic Season 3 investigative payoff.",
                    "voice_fingerprint_check": "Exact, methodical Austrian appellate scholar speaking brisk Georgia courthouse English.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seeing Lukas Steiner crack an Antwerp link using his mother's notebook reinforces how fiercely earned daylight loyalty outperforms centuries of velvet coercion.",
                    "whole_life_pressure": "Must step into Helena's Bull Street studio at 3:45 PM and finally lay bare every word of October 1919 without flinching.",
                    "sensory_perceptions": {
                        "sight": "Lukas Steiner's neat graphite citation sitting beside Lemaire's red-ribboned Louisiana writ.",
                        "hearing": "Celeste's dry alpine cadence crackling over Beatrice's brass speaker.",
                        "touch_and_kinesthetics": "Cool oak table edge under her scarred left palm.",
                        "smell": "Old cedar archives and warm river damp.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Listening to Henri Delacroix boast in October 1919 that Antwerp and New Orleans shared the same Gulf freight rates."],
                    "emotions": {
                        "surface_emotion": "razor_analytical_poise",
                        "hidden_underlying_emotion": "quiet_resolve_facing_the_hardest_confession_left_between_her_gabriel_and_helena",
                    },
                    "needs": ["Speak the full October 1919 truth in Helena's studio", "Prepare clean Louisiana civil-law strategy before flying south"],
                    "intentions": "Await player move advancing to Helena's Bull Street restoration studio at 3:45 PM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Mathilde von Sternberg test her governance steadies her spine; she refuses to board a New Orleans plane carrying half-truths.",
                    "whole_life_pressure": "Must arrange for Raymond Cleary and Marcel to watch her Bull Street studio while she travels to Louisiana.",
                    "sensory_perceptions": {
                        "sight": "Her sapphire brooch reflecting pale river glare beside Clarisse Bouchard's calfskin charter case.",
                        "hearing": "Margot Beauchamp snapping her archive folder shut with Georgia pride.",
                        "touch_and_kinesthetics": "Marcel's German-silver dividers resting solid inside her wool coat pocket.",
                        "smell": "Beeswax, vellum, and lemon vervain.",
                        "taste": "Herbal tea.",
                    },
                    "triggered_memories": ["Forcing Katarina to stop lying about Charleston 1986 back in Beat 9."],
                    "emotions": {
                        "surface_emotion": "steady_sovereign_command",
                        "hidden_underlying_emotion": "braced_unease_over_what_katarina_kept_quiet_about_1919",
                    },
                    "needs": ["Hear the unvarnished October 1919 truth on her own worktable before tomorrow's flight"],
                    "intentions": "Bring Katarina and Gabriel straight to Bull Street studio at 3:45 PM.",
                    "internal_monologue": "Gruber and Delacroix are working the same ledger from opposite sides of the ocean. Fine. We will beat them both in daylight, right after Katarina tells Gabriel and me why Delacroix thinks he owns her signature from 1919.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Sternberg remind him his Austrian bar hangs on Rochefort's ballot hardens his focus, yet his eyes stay chiefly on Katarina's quiet posture.",
                    "whole_life_pressure": "Must coordinate Bay Street watch with Marcel and Raymond before leaving Savannah tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "The red Orleans Parish wax resting inches from Margot's 1919 manifest index.",
                        "hearing": "River tugboats rumbling low past Exchange windows.",
                        "touch_and_kinesthetics": "Steady pulse beneath his wool cuffs.",
                        "smell": "Cedar, ink, and winter marsh air.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Standing on Beat 1's Forsyth balcony thinking Katarina only ever looked out for herself."],
                    "emotions": {
                        "surface_emotion": "calm_tactical_vigilance",
                        "hidden_underlying_emotion": "raw_quiet_tension_waiting_for_three_forty_five_at_bull_street",
                    },
                    "needs": ["Keep Savannah's home circle protected while they fly to Louisiana", "Hear the whole truth of October 1919"],
                    "intentions": "Walk straight to Bull Street studio with Katarina and Helena.",
                    "internal_monologue": "Rochefort wants Savannah's gavel, Gruber wants my border bar kept shut, and Delacroix wants Clarisse Bouchard's Gulf slips. One clean afternoon on Bull Street, and then we walk straight back into New Orleans together.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henri_delacroix",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Three centuries of Creole patience savoring the exact moment an unmasked Katarina Petrova has to explain October 1919 to both Clarisse Bouchard's heir and Gabriel.",
                    "whole_life_pressure": "Coordinating Friday's 9:30 AM Royal Street vault opening with Maître Simone Broussard while keeping Antwerp's Sebastian Rochefort discreetly briefed.",
                    "sensory_perceptions": {
                        "sight": "Katarina's yellowed October 1919 wet-ink Bourbon Street Silence Covenant locked inside his rosewood desk.",
                        "hearing": "Rain dripping off wrought-iron magnolia leaves onto Pirate's Alley flagstone.",
                        "touch_and_kinesthetics": "Silver cane handle cool beneath dry gloved knuckles.",
                        "smell": "Dark roasted chicory, damp brick, and cedar wax.",
                        "taste": "Bitter Creole coffee.",
                    },
                    "triggered_memories": ["Watching Katarina sign his Silence Covenant in October 1919 without shedding a single tear so Gabriel would walk off Bourbon Street alive."],
                    "emotions": {
                        "surface_emotion": "immaculate_creole_amusement",
                        "hidden_underlying_emotion": "razor_predatory_appreciation_for_a_worthy_century_rival_returning_under_her_own_name",
                    },
                    "needs": ["Force provisional sequestration Friday morning before Savannah can expose Antwerp's 1919 Gulf rider"],
                    "intentions": "Prepare the Royal Street vault brief for Maître Simone Broussard ahead of Olivier Lemaire's return flight from Savannah.",
                    "internal_monologue": "Ten days ago she beat Vienna without a single false passport. Let us see whether her new daylight virtues survive reading her own October 1919 ink aloud in front of the man she lied to for a century.",
                    "offscreen_activity": "Inside his rain-shaded French Quarter courtyard salon, Henri Delacroix locks Katarina's wet-ink October 1919 Silence Covenant into his leather docket case and cables Antwerp's Sebastian Rochefort confirming Friday morning's 9:30 AM Royal Street sequestration schedule.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_130_script},
        "player_handoff": {
            "active_dilemma": "Lukas Steiner and Margot Beauchamp tied Gruber's Antwerp commissioner nominee Sebastian Rochefort straight to 1919 Gulf quarantine bonds, uniting both Season 3 clocks; now Helena expects the full unvarnished truth of October 1919 under her Bull Street raking lamp before they fly south.",
            "prompt": "Advancing four hours and thirty-five minutes to Tuesday afternoon at 3:45 PM EST inside Helena's Bull Street art restoration studio beside Gabriel and Helena, with the unburned 1919 New Orleans letter lying open beside Clarisse Bouchard's 1790 brass seal, how do you finally speak the buried October 1919 truth aloud?",
        },
    }

    # =========================================================================
    # BEAT 131: Helena's Bull Street Studio - October 1919 Unmasked
    # =========================================================================
    move_131 = (
        "Advancing four hours and thirty-five minutes to Tuesday afternoon at 3:45 PM EST inside "
        "Helena's sunlit Bull Street restoration studio, I set Gabriel's Beat 7 unburned 1919 New "
        "Orleans letter openly beside Clarisse Bouchard's 1790 brass seal and Marcel's German-silver "
        "dividers under Helena's raking lamp. Holding both their gazes without a single velvet excuse, "
        "I speak the buried October 1919 truth aloud: I did not borrow Haus Bruckner's coin to buy a "
        "selfish escape boat; when Henri Delacroix tipped off the Bourbon Street raid to burn Gabriel "
        "in daylight and seize the Bouchard Gulf trust, I secretly pledged Clarisse Bouchard's Royal "
        "Street collateral behind a hundred-year fideicommissum lock alongside my Haus Bruckner credit "
        "slip to pay off Delacroix's bounty on Gabriel's head, signing Delacroix's Silence Covenant "
        "swearing to vanish before Tuesday and let Gabriel believe I chose the fire escape."
    )

    beat_131_script = (
        "INT. HELENA'S BULL STREET ART RESTORATION STUDIO - LATE AFTERNOON (TUESDAY, DEC 15, 2026 - 3:45 PM EST)\n\n"
        "Low amber sunlight cuts across pine workbenches smelling of walnut varnish and lemon vervain. "
        "Not a sound moves for four clipped seconds after Katarina finishes. Helena sets her steel "
        "vervain cup down hard enough to ring against oak, her twenty-six-year-old chin lifting sharp "
        "and uncompromising across the raking lamp. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            50,
            {
                "location": "savannah_art_restoration_studio",
                "emotional": "grounded_luminous_sovereign_authority -> stung_fierce_candid_reproach",
                "knowledge_gained": "katarina_mortgaged_clarisse_bouchard_1919_gulf_trust_behind_century_lock_to_buy_off_delacroix_bounty_on_gabriel",
            },
            "Helena learned Katarina secretly encumbered Clarisse Bouchard's Royal Street collateral trust in October 1919 without telling the Bouchard family",
        )
        + "\n\nHELENA\n"
        "Wait a minute. Do not look at me expecting soft gratitude because you saved Gabriel's neck, "
        "Katarina. You walked into Henri Delacroix's parlor in October 1919, mortgaged my ancestor's "
        "French Quarter maritime trust behind a hundred-year civil-law padlock without asking a single "
        "Bouchard alive, and left a century time-bomb buried under Royal Street!\n"
        "That is the exact same velvet habit you almost pulled on me two weeks ago with your solo "
        "Vienna petition: decide alone who needs saving, lock everybody else in the dark, and pay "
        "with somebody else's deed!\n\n"
        "Beside the tall shuttered window, Gabriel stares down at the yellowed 1919 hotel note beneath "
        "the raking lamp. He picks it up slowly between two steady fingers, turning cold, raw eyes "
        "straight back to Katarina. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            75,
            {
                "location": "savannah_art_restoration_studio",
                "emotional": "enduring_unshielded_savannah_devotion -> jarred_bruised_century_reckoning",
                "knowledge_gained": "katarina_paid_delacroix_bounty_to_save_his_life_in_october_1919_and_signed_silence_covenant_letting_him_think_she_fled",
            },
            "Gabriel learned Katarina bought his life off Henri Delacroix in October 1919 and let him carry 107 years of belief that she simply preferred the fire escape",
        )
        + "\n\nGABRIEL\n"
        "One hundred and seven years, Katarina. A full century I carried this creased hotel paper in "
        "my coat wondering if you meant the last line about being tired of running, or if you just "
        "got bored of Bourbon Street twenty minutes before the sirens hit.\n"
        "And all along you bought my head off Henri Delacroix, signed a gag covenant in your own "
        "blood-ink, and walked away letting me think you were heartless so I would never walk back "
        "into his trap? Do not tell me that was mercy. Mercy lets a grown man choose his own risk!\n\n"
        "HELENA\n"
        "Both of us have every right to be furious right now, Katarina, and neither of us is slamming "
        "a door. Look at what changed between October 1919 and December 2026: today you put the ugly "
        "receipt flat under my raking lamp before Henri Delacroix could wave it in our faces on "
        "Royal Street. That buys you honesty, not a free pass.\n\n"
        "GABRIEL\n"
        "She is right. I am not packing a bag, and I am not letting you face Delacroix alone on "
        "Friday morning. Only I need two hours of cold Savannah air down by the river before we talk "
        "tonight, Katarina. Pack your real passport and zero clever secrets; our New Orleans flight "
        "leaves at nine-fifteen tomorrow morning."
    )

    beat_131 = {
        "turn_metadata": {
            "beat_id": 131,
            "scene_title": "October 1919 Unmasked",
            "location_id": "savannah_art_restoration_studio",
            "in_world_timestamp": "2026-12-15T20:45:00Z",
            "in_world_day_label": "Tuesday, Dec 15, 2026 - 3:45 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 35 minutes",
            "calendar_check": "Advances monotonically +4h 35m from Beat 130 (16:10 -> 20:45 UTC, Tuesday Dec 15, 2026).",
            "why_cut_here": "Delivers Season 3's grounded emotional reveal without melodramatic forgiveness; both Helena and Gabriel react with sharp, character-authentic adult friction rather than polite applause, honoring the implicit theme of unilateral velvet control vs. honest chosen parity.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants to clear the last century-old shadow before Louisiana; Helena wants accountability for her family's collateral; Gabriel wants honest adult parity instead of unilateral martyrdom.",
                    "what_if_they_fail": "Unspoken resentment fractures their three-way front right before walking into Henri Delacroix's French Quarter court.",
                    "why_now": "Olivier Lemaire already threatened to expose the 1919 wet-ink promise in front of Gabriel on Friday morning.",
                },
                "value_charge_flip": "relational_trust: unchallenged_calm -> stung_raw_honest_reckoning",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (Fri Dec 18 9:30 AM CST); trg_s3_atlantic_eighth_seat_governance_audit (Sat Dec 19 14:40 UTC).",
                "someone_behaves_badly": "Helena sharply calls out Katarina's unilateral 1919 mortgage of her family's trust without softening the blow, and Gabriel refuses instant forgiveness, taking two hours of cold river air to process 107 years of engineered hurt.",
            },
            "core_problem": "IS: Even Katarina's most selfless act in 1919 used her old velvet playbook of secret unilateral sacrifice, hurting both Gabriel and Helena's bloodline; SHOULD: Real belonging demands bearing the sting of honest anger together instead of hiding behind polished exits.",
            "pressure_and_dilemma": "Speaking the truth disarms Delacroix's Friday blackmail at the immediate cost of bruising the two people Katarina cares for most.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "The true historical cause of 1919-B (Katarina's century fideicommissum lock and Silence Covenant with Delacroix) is now openly known to all three targets.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "89h 55m remaining to Saturday Dec 19 preliminary commissioner ballot.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "Katarina secretly locked Clarisse Bouchard's Royal Street trust behind a 100-year fideicommissum alongside Haus Bruckner's 1919 credit slip to buy Gabriel's life off Henri Delacroix",
                        "Delacroix holds Katarina's wet-ink 1919 Bourbon Street Silence Covenant",
                    ],
                    "falsely_believes": ["Clarisse Bouchard's 1919 trust only has Savannah's Eighth Peer as living Bouchard beneficiary"],
                    "hides": ["Genuine sting over her family's trust mingled with grudging respect that Katarina finally spoke up before Friday"],
                    "must_not_know": ["That a living New Orleans Bouchard collateral line was named Third Co-Executor inside the inner cedar deposit box"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Katarina did not abandon him casually in 1919; she bought his life off Henri Delacroix and signed a Silence Covenant to keep him away from the raid",
                        "She finally told him the unvarnished truth in daylight before facing Delacroix together",
                    ],
                    "falsely_believes": ["He needs two hours alone by the river to keep his temper from sounding like 1919"],
                    "hides": ["Deep, shaken tenderness fighting fierce pride over having been protected without his consent for a century"],
                    "must_not_know": ["What specific legal flaw Maître Simone Broussard will spot on Delacroix's 1919 covenant Friday morning"],
                },
            },
            "cause_and_effect": "Katarina lays bare her buried October 1919 sacrifice and fideicommissum lock under Helena's raking lamp -> Because she chose daylight honesty over velvet evasion -> Both Helena and Gabriel hit back with sharp, earned anger yet commit to standing beside her in New Orleans tomorrow.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Immediately sweep Katarina into a tearful hug thanking her for saving his life.",
                    "original_chosen_reaction": "Feel both rattled and genuinely angry that she chose unilateral martyrdom and let him mourn for a century, stepping out for two hours of cold river air while still refusing to abandon her.",
                    "new_light_reframe": "Deepens their adult parity by treating unilateral rescue-by-deception as a real relational flaw rather than romantic perfection.",
                    "voice_fingerprint_check": "Grounded, unsentimental, sharp-edged Southern immortal who keeps his promises even when angry.",
                },
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Forgive the 1919 mortgage instantly because it was romantic.",
                    "original_chosen_reaction": "Call out the exact parallel to Katarina's Beat 90 solo Vienna petition and hold Katarina strictly accountable for using Bouchard collateral without consent.",
                    "new_light_reframe": "Protects Helena's sovereign twenty-six-year-old agency as Equal Eighth Peer.",
                    "voice_fingerprint_check": "Art-restorer precision and crisp Georgia candor.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Taking Helena's sharp reproach and Gabriel's raw anger without reaching for a witty dodge feels strangely lighter than a century of silence.",
                    "whole_life_pressure": "Flight to New Orleans leaves at 9:15 AM tomorrow; must pack clean legal copies and keep her freshly knitted left ribs rested.",
                    "sensory_perceptions": {
                        "sight": "The yellowed 1919 hotel letter resting flat beneath Helena's warm raking lamp beside Clarisse's brass seal.",
                        "hearing": "The studio alley gate latching softly behind Gabriel's deliberate boots.",
                        "touch_and_kinesthetics": "Her Beat 59 scarred left palm warm against dry oak.",
                        "smell": "Walnut varnish, lemon vervain, and crisp December dust.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Standing on Beat 1's balcony hiding behind Helena's brooch, versus standing unmasked under Helena's lamp today."],
                    "emotions": {
                        "surface_emotion": "steady_unflinching_candor",
                        "hidden_underlying_emotion": "quiet_ache_watching_gabriel_absorb_a_century_of_unspoken_truth",
                    },
                    "needs": ["Give Gabriel his two hours of river air cleanly", "Meet him tonight in Forsyth gallery with zero walls left"],
                    "intentions": "Await player move advancing to Tuesday night at Forsyth Square gallery.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Saying the blunt truth aloud cleared the static out of her chest; her respect for Katarina actually grew once Katarina stood still and took the hit.",
                    "whole_life_pressure": "Must hand Raymond Cleary her studio key list and pack Marcel's German-silver dividers plus her vervain thermos tonight.",
                    "sensory_perceptions": {
                        "sight": "Katarina's steady eyes under the raking lamp with zero velvet polish.",
                        "hearing": "Bull Street traffic humming softly outside shuttered glass.",
                        "touch_and_kinesthetics": "Warm porcelain mug resting against her thumb.",
                        "smell": "Oil varnish and crushed vervain.",
                        "taste": "Sharp herbal brew.",
                    },
                    "triggered_memories": ["Signing the Vienna Article Twelve bond side by side with Katarina in Beat 93."],
                    "emotions": {
                        "surface_emotion": "crisp_unvarnished_accountability",
                        "hidden_underlying_emotion": "fierce_loyal_resolve_to_beat_delacroix_in_louisiana_together",
                    },
                    "needs": ["Pack Clarisse Bouchard's 1790 brass seal and calfskin charter for tomorrow's flight", "Give Gabriel and Katarina the evening at Forsyth Square"],
                    "intentions": "Confirm Savannah coverage with Raymond and Marcel before locking Bull Street for the night.",
                    "internal_monologue": "She took every word of that without spinning one alibi. Fine. Now Henri Delacroix has zero ammunition left to split us in New Orleans, and tomorrow morning Clarisse Bouchard's heir goes to see what sits on Royal Street.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Every memory of 1919 Bourbon Street is reframing itself in real time; walking by the Savannah River keeps his hands steady.",
                    "whole_life_pressure": "Must check Marcel's Bay Street locks once before walking back to Forsyth Square tonight.",
                    "sensory_perceptions": {
                        "sight": "His own handwriting creased on the corner of the 1919 envelope he tucked back into his coat.",
                        "hearing": "Helena's firm, fearless voice holding Katarina to the exact standard he set in Beat 62.",
                        "touch_and_kinesthetics": "Cool evening wind hitting his collar as he steps out onto Bull Street.",
                        "smell": "River salt and winter oak leaves.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Walking past that burned Charleston pier in 1986 and that raided Bourbon Street hotel in 1919."],
                    "emotions": {
                        "surface_emotion": "taut_measured_restraint",
                        "hidden_underlying_emotion": "overwhelming_fierce_devotion_colliding_with_bruised_century_pride",
                    },
                    "needs": ["Walk off the shock along the riverfront", "Come home to Forsyth Square tonight and look Katarina in the eye honestly"],
                    "intentions": "Walk two hours along the Savannah River before returning to Forsyth Square gallery.",
                    "internal_monologue": "She mortgaged a dynasty and swallowed a century of my cold silence just to keep Delacroix's daylight hunters off my throat. Damn her stubborn velvet soul, and thank God she finally stopped hiding it before we hit Louisiana.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone_broussard",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp Tulane-and-Paris notarial annoyance at Henri Delacroix trying to hustle an accelerated Friday inventory onto her Royal Street docket.",
                    "whole_life_pressure": "Three ordinary Orleans Parish family successions waiting on her desk before Christmas week.",
                    "sensory_perceptions": {
                        "sight": "The heavy linen-tied carton marked Succession 1919-B resting on her mahogany vault table.",
                        "hearing": "Rain tapping Royal Street iron shutters outside her archive.",
                        "touch_and_kinesthetics": "Brass-rimmed spectacles cool on the bridge of her nose.",
                        "smell": "Aged rag paper, beeswax, and roasted chicory.",
                        "taste": "Black New Orleans coffee.",
                    },
                    "triggered_memories": ["Her late father telling her never to let a rich Chartres Street family rush a notarial seal."],
                    "emotions": {
                        "surface_emotion": "brisk_creole_skepticism",
                        "hidden_underlying_emotion": "keen_archival_curiosity_about_savannahs_living_bouchard_heir",
                    },
                    "needs": ["Verify every signature on 1919-B strictly under Louisiana Civil Code without favoring Delacroix or out-of-state visitors"],
                    "intentions": "Pull the 1919 Royal Street notarial minute register before tomorrow afternoon's Savannah visitors arrive.",
                    "internal_monologue": "Henri Delacroix thinks an Acte de Mise en Demeure turns my archive into his private auction room. Let Savannah's Bouchard heir show up with real paper tomorrow, and everybody reads Louisiana law word for word.",
                    "offscreen_activity": "Inside her Royal Street Notarial Archive in New Orleans, uncompelled Maître Simone Broussard pulls the original 1919 minute register onto her oak reading table and refuses Henri Delacroix's clerk early private inspection prior to Savannah's arrival.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_131_script},
        "player_handoff": {
            "active_dilemma": "Katarina finally spoke the raw October 1919 truth aloud; Helena held her accountable without walking away, and Gabriel walked down to the river for two hours to reckon with a century of hidden sacrifice before tomorrow morning's flight to New Orleans.",
            "prompt": "Advancing six hours and thirty-five minutes to Tuesday night at 10:20 PM EST inside our hearthlit Forsyth Square upstairs gallery when Gabriel returns from the river and finds two packed leather valises beside our brass key and the 1919 letter, how do you meet him in honest, unshielded closeness before fading into Wednesday morning's departure?",
        },
    }

    # =========================================================================
    # BEAT 132: Forsyth Square Gallery - The Scar Below the Ribs (Adult Intimacy #1)
    # =========================================================================
    move_132 = (
        "Advancing six hours and thirty-five minutes to Tuesday night at 10:20 PM EST inside our "
        "hearthlit Forsyth Square upstairs gallery, I leave our two packed travel valises beside the "
        "door with zero false passports inside and step calmly to meet Gabriel as he returns from "
        "the river carrying cold night air on his wool coat. Meeting his candid gaze without a "
        "single clever dodge, I let his warm hand lift my linen hem gently to trace the newly knitted "
        "Beat 119 silver-pin scar along my left ribs while my Beat 59 scarred palm rests steady over "
        "his Beat 59 silver rib line, answering his slow kisses across jaw, throat, collarbone, and "
        "parted lips in unhurried, unmasked parity before fading cleanly to black into Wednesday "
        "morning at 7:15 AM EST over steaming chicory coffee as Helena knocks downstairs for New Orleans."
    )

    beat_132_script = (
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (TUESDAY, DEC 15, 2026 - 10:20 PM EST)\n\n"
        "Oak firelight warms packed leather valises beside the brass house key and open 1919 letter. "
        "Gabriel slips off his cold wool coat, stepping close to cup Katarina's face with both warm "
        "palms while his thumb brushes slowly beneath her ear. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "location": "forsyth_gallery",
                "emotional": "jarred_bruised_century_reckoning -> fiercely_tender_unmasked_parity",
                "social_relational": "century_1919_wound_healed_into_equal_no_solo_martyrdom_pact",
            },
            "Gabriel returned from the river reconciling 1919's hidden sacrifice into unguarded consenting closeness beside Forsyth's hearth",
        )
        + "\n\nGABRIEL\n"
        "Two hours walking River Street in December wind, Katarina, and here is the honest ledger. "
        "I am still furious you bought my neck behind my back in 1919 and let me walk away thinking "
        "you preferred the fire escape. And I am half undone realizing you carried that silence a "
        "hundred and seven years without once asking me to pay it back.\n"
        "Never again, love. No solo covenants, no secret rescues. Stand still and let me see how "
        "those Vienna stitches knitted along your left ribs.\n\n"
        "His warm fingers ease the dark linen hem upward with unhurried care, tracing softly along "
        "the pale newly closed Beat 119 silver ridge while Katarina's scarred left palm rests steady "
        "over the permanent silver line across his own ribs. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "forsyth_gallery",
                "medical_injury": "beat_59_silver_left_palm_scar_plus_newly_knitted_beat_119_silver_left_rib_scar",
                "emotional": "permanent_unmasked_sovereign_belonging_ready_for_season_3 -> deeply_anchored_unshielded_parity_after_1919_truth",
            },
            "Katarina let every last century-old barrier from October 1919 dissolve in slow consenting intimacy with Gabriel",
        )
        + "\n\nGABRIEL\n"
        "Look at us, matching silver lines and zero lies left on the desk. Come closer into my hands, "
        "Katarina. Let my mouth stay slow along your jaw, down the warm hollow of your throat and "
        "collarbone, feeling your breath steady against my skin while my palms smooth slow across "
        "your waist and shoulders. No rushing before morning, no masks between our mouths, just warm "
        "skin and equal weight until the fire burns down.\n\n"
        "Unhurried kisses deepen along neck, collarbone, and parted lips in amber firelight as warm "
        "hands caress gently in quiet closeness.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - MORNING (WEDNESDAY, DEC 16, 2026 - 7:15 AM EST)\n\n"
        "Crisp Wednesday sun slants across two steaming chicory mugs beside Gabriel's Beat 1 silver "
        "pocket watch. Buttoning his linen cuffs cleanly, Gabriel glances down as three brisk knocks "
        "ring on the parlor oak below.\n\n"
        "GABRIEL\n"
        "Seven-fifteen sharp, coffee black, zero hidden passports in either bag, and Helena already "
        "on the porch with her vervain thermos. Beatrice, Margot, Marcel, Raymond, and Lukas have "
        "Savannah bolted tight behind us. Ready to walk back into New Orleans together under open "
        "sky, Katarina Petrova?\n\n"
        "HELENA (O.S.)\n"
        "Car is idling at the curb, you two! Maître Simone Broussard gave us a one-thirty Royal "
        "Street appointment in New Orleans, and I am not letting Henri Delacroix get one hour's "
        "head start!"
    )

    beat_132 = {
        "turn_metadata": {
            "beat_id": 132,
            "scene_title": "The Scar Below the Ribs",
            "location_id": "forsyth_gallery",
            "in_world_timestamp": "2026-12-16T12:15:00Z",
            "in_world_day_label": "Wednesday, Dec 16, 2026 - 7:15 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "15 hours 30 minutes",
            "calendar_check": "Advances monotonically across Tuesday night 10:20 PM EST intimacy and crisp fade-to-black into Wednesday morning Dec 16, 2026 12:15 UTC (7:15 AM EST). 74h 25m remain to Dec 19 Atlantic commissioner deadline.",
            "why_cut_here": "Delivers Chunk 11's first earned consensual adult soft-erotic sequence (50% non-graphic sensual prose / 50% crisp HBO fade-to-black) reconciling October 1919's emotional wound into adult power parity before launching directly into New Orleans.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gabriel and Katarina want unshielded physical and emotional parity after finally clearing 1919's last shadow before stepping into Henri Delacroix's city.",
                    "what_if_they_fail": "Leaving Savannah bruised or guarded hands Delacroix emotional leverage inside his own French Quarter parlor.",
                    "why_now": "Their New Orleans flight leaves at 9:15 AM Wednesday morning.",
                },
                "value_charge_flip": "partnership: bruised_by_1919_truth -> fiercely_healed_unmasked_parity",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (Maître Simone Broussard 1:30 PM CST appointment today; Fri Dec 18 inspection); trg_s3_atlantic_eighth_seat_governance_audit (74h 25m left to Sat Dec 19).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Century-old scars and unilateral 1919 sacrifices left real bruises between equals; SHOULD: Choosing open truth and unhurried presence lets them face New Orleans together without velvet armor.",
            "pressure_and_dilemma": "Balancing brief earned hearth warmth against two converging clocks across Georgia and Louisiana.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "All three depart Savannah this morning for Maître Simone Broussard's 1:30 PM CST Royal Street appointment.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "74h 25m remaining; Beatrice, Margot, Marcel, Raymond, and Lukas hold Savannah's home front while they fly south.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Katarina's Beat 119 left-rib scar has knitted clean and zero false passports sit in her valise",
                        "Neither of them is carrying an unspoken 1919 shadow onto the plane to New Orleans",
                    ],
                    "falsely_believes": ["Maître Simone Broussard will simply let Helena inspect 1919-B calmly this afternoon"],
                    "hides": ["Deep steady relief waking up beside Katarina without a single secret left between them"],
                    "must_not_know": ["That Henri Delacroix is already waiting along Pirate's Alley to test all three of them under the iron magnolias"],
                },
                "npc_helena": {
                    "knows": [
                        "Maître Simone Broussard scheduled a 1:30 PM CST preliminary document review at Royal Street Archive today",
                        "Raymond and Marcel are guarding Bull and Bay Street in Savannah",
                    ],
                    "falsely_believes": ["Today's New Orleans trip is purely about beating Delacroix's Friday sequestration bid"],
                    "hides": ["Quiet excitement seeing New Orleans's historic Bouchard archives for the first time"],
                    "must_not_know": ["That an unrevealed living Louisiana Bouchard Third Co-Executor sits named inside the inner cedar deposit box"],
                },
            },
            "cause_and_effect": "Katarina and Gabriel reconcile 1919's raw hurt in unguarded consenting parity -> Because zero hidden secrets remain between them -> They depart Savannah unified beside Helena for Maître Simone Broussard's 1:30 PM Royal Street appointment.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Pretend his anger vanished completely with syrupy speeches.",
                    "original_chosen_reaction": "Hold both truths simultaneously in his voice, still ticked off at 1919's secrecy yet deeply tender tracing her healing Vienna scar in honest adult parity.",
                    "new_light_reframe": "Grounds their sensual reunion in mature emotional realism rather than soapy erasure.",
                    "voice_fingerprint_check": "Low, candid, unhurried Southern voice balancing dry honesty with fierce warmth.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Waking unguarded beside Gabriel after finally putting 1919 on the table replaces five centuries of flight reflexes with steady poise.",
                    "whole_life_pressure": "9:15 AM flight to Louis Armstrong International Airport; must keep her freshly knitted left ribs comfortable in travel wool.",
                    "sensory_perceptions": {
                        "sight": "Morning sun glinting off Gabriel's Beat 1 silver pocket watch beside two black coffee mugs.",
                        "hearing": "Helena's brisk Savannah call rising from the front hall.",
                        "touch_and_kinesthetics": "Lingering warmth along collarbone and ribs beneath crisp linen.",
                        "smell": "Chicory coffee, wood ash, and winter oak.",
                        "taste": "Dark roasted coffee.",
                    },
                    "triggered_memories": ["Slipping out of New Orleans alone in October 1919 contrasted with walking down Forsyth's stairs beside Gabriel today."],
                    "emotions": {
                        "surface_emotion": "serene_unhurried_clarity",
                        "hidden_underlying_emotion": "deep_quiet_gratitude_for_equal_unmasked_belonging",
                    },
                    "needs": ["Reach Royal Street Archive by 1:30 PM CST", "Win uncompelled Maître Simone Broussard strictly on craft and clean law"],
                    "intentions": "Await player move advancing to New Orleans's Royal Street Notarial Archive.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Full physical and emotional parity restores his calmest tactical sharpness before stepping back into Henri Delacroix's city.",
                    "whole_life_pressure": "Carrying the original unburned 1919 hotel letter inside his breast pocket back to the city where it was written.",
                    "sensory_perceptions": {
                        "sight": "Katarina dressed in dark travel wool with zero disguise and zero hesitation.",
                        "hearing": "The sedan idling softly out beyond Forsyth Park's iron fence.",
                        "touch_and_kinesthetics": "Silver pocket watch solid inside his vest.",
                        "smell": "Fresh chicory and crisp morning air.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Holding Katarina's hand across Forsyth's bolted sill ten days ago."],
                    "emotions": {
                        "surface_emotion": "steady_warm_readiness",
                        "hidden_underlying_emotion": "quiet_fierce_pride_walking_into_louisiana_at_her_side",
                    },
                    "needs": ["Protect Helena and Katarina inside French Quarter territory", "Keep zero innocent Louisiana mortals touched"],
                    "intentions": "Carry both valises downstairs and ride to the airfield with Helena.",
                    "internal_monologue": "First time in a hundred and seven years we walk onto Royal Street together in broad daylight. Let Henri Delacroix bring every civil-law trick in his safe; he cannot touch what we settled in this room.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sebastian_rochefort",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Crisp Flemish-Austrian amusement learning Beatrice Moreau's clerk already began sniffing Antwerp's 1919 marine rolls.",
                    "whole_life_pressure": "Preparing a private Atlantic charter straight from Brussels to Savannah ahead of Friday's New Orleans hearing so he can sit in Beatrice Moreau's lobby personally.",
                    "sensory_perceptions": {
                        "sight": "Alois Gruber's encrypted diplomatic courier packet detailing Saturday's Dec 19 ballot rules.",
                        "hearing": "Rain ticking against Antwerp harbor windows.",
                        "touch_and_kinesthetics": "Gold cufflinks cool against starched cuffs.",
                        "smell": "Cold North Sea mist and leather valises.",
                        "taste": "Dry Dutch gin.",
                    },
                    "triggered_memories": ["Auditing Marseilles shipping dynasties alongside Haus Bruckner back in 1924."],
                    "emotions": {
                        "surface_emotion": "polished_patrician_confidence",
                        "hidden_underlying_emotion": "keen_appetite_to_lock_savannahs_eighth_seat_under_antwerp_oversight",
                    },
                    "needs": ["Keep his 1919 Gulf tariff participation hidden until Friday's New Orleans sequestration strips Savannah's veto"],
                    "intentions": "Join Thursday's three-continent Geneva call calmly and book an immediate flight to Savannah for Friday.",
                    "internal_monologue": "Gruber warned me Savannah's new Eighth Peer has sharp teeth. Let her waste forty-eight hours chasing Creole wax on Royal Street while I put my boots straight onto River Street Exchange.",
                    "offscreen_activity": "In Antwerp, commissioner nominee Sebastian Rochefort reviews Director Alois Gruber's encrypted Atlantic ballot brief and books a direct transatlantic flight to Savannah arriving Friday afternoon.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_132_script},
        "player_handoff": {
            "active_dilemma": "Reconciled after 1919's raw truth, Katarina, Gabriel, and Helena fly south to New Orleans to meet fiercely independent, uncompelled civil-law notary Maître Simone Broussard before Henri Delacroix locks Friday's hearing.",
            "prompt": "Advancing seven hours and fifteen minutes to Wednesday afternoon at 1:30 PM CST (2:30 PM EST) inside Maître Simone Broussard's rain-washed Royal Street Notarial Archive in New Orleans's French Quarter, how do you earn the mortal notary's uncompelled trust under your true legal name?",
        },
    }

    return [
        (move_129, beat_129),
        (move_130, beat_130),
        (move_131, beat_131),
        (move_132, beat_132),
    ]


def _build_beats_133_to_136() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 133-136: Earning uncompelled Maître Simone Broussard's respect on pure
    craft and Louisiana civil law inside Royal Street Notarial Archive; facing Henri Delacroix
    beneath Pirate's Alley's iron magnolias; planting trg_s3_lemaire_notarial_recusal_lock
    strictly on culpable Syndicate solicitor Olivier Lemaire (zero innocent mortals touched);
    and receiving Savannah and Geneva's confirmed Antwerp reinsurance trail Thursday morning."""

    # =========================================================================
    # BEAT 133: Royal Street Notarial Archive - The Royal Street Notary
    # =========================================================================
    move_133 = (
        "Advancing seven hours and fifteen minutes across our flight south to Wednesday afternoon "
        "at 1:30 PM CST inside humid, rain-washed New Orleans, I walk openly under my true legal "
        "name beside Sovereign Eighth Peer Helena and Gabriel into Maître Simone Broussard's "
        "mahogany Royal Street Notarial Archive. Keeping my hands visibly resting on the brass "
        "rail with zero eye-contact glamour anywhere near an innocent Louisiana citizen, I let "
        "Helena lay Clarisse Bouchard's ratified 1790 calfskin slipcase, her brass seal, and "
        "Marcel's Beat 96 German-silver dividers flat on Broussard's desk and ask the notary "
        "straight what Henri Delacroix filed for Friday morning."
    )

    beat_133_script = (
        "INT. ROYAL STREET NOTARIAL ARCHIVE - FRENCH QUARTER, NEW ORLEANS - DAY (WEDNESDAY, DEC 16, 2026 - 1:30 PM CST)\n\n"
        "Ceiling fans turn slow above tall cypress shelves of leather-bound Creole notarial acts. "
        "Uncompelled Maître Simone Broussard, fifty-two with brass-rimmed spectacles and a black "
        "linen jacket, ignores Katarina's formal court greeting first and checks Helena's calfskin "
        "slipcase with crisp Tulane civil-law skepticism. "
        + sc(
            "W",
            "location",
            "nola_royal_street_archive",
            50,
            {
                "atmosphere": "mahogany_creole_notarial_vault_smelling_of_chicory_and_rag_paper",
                "access_security": "orleans_parish_succession_1919_b_sealed_under_maitre_simone_broussard_custody",
            },
            "Katarina, Helena, and Gabriel entered Maître Simone Broussard's Royal Street Notarial Archive in New Orleans",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_simone_broussard",
            50,
            {
                "location": "nola_royal_street_archive",
                "age": 52,
                "role": "mortal_orleans_parish_civil_law_notary_uncompelled",
                "emotional": "brisk_creole_skepticism -> keen_impressed_notarial_rigor",
                "knowledge_gained": "helena_bouchard_and_katarina_petrova_appeared_jointly_in_person_freezing_unilateral_partition",
            },
            "Uncompelled Maître Simone Broussard verified Helena's 1790 brass seal and Katarina's legal appearance on pure archival merit",
        )
        + "\n\nBROUSSARD\n"
        "Sit down, all three of you, and do not waste my afternoon trying out Georgia manners on "
        "Orleans Parish. Louisiana runs on the Civil Code, not common-law storytelling. One hundred "
        "and seven years nobody from Savannah signs my minute book; then Vienna clears an old bank "
        "voucher, and suddenly every financier on Chartres Street wants my vault door pried open "
        "before Christmas.\n"
        "Wait a second, Mademoiselle Bouchard. Hold that brass octagon right under my north window "
        "and hand me those German-silver dividers. My God, look at that thirty-four-millimeter bevel "
        "and the crisp seven-star rag watermark. That matches our 1790 Spanish-period Acte de Dépôt "
        "bound in Volume Twelve down to the thread!\n\n"
        "HELENA\n"
        "Bound in Vienna by a master bookbinder two weeks ago, Maître Broussard, and measured to "
        "the millimeter with my Savannah neighbor's dividers. I am Clarisse Bouchard's living Eighth "
        "Peer, and this is Katarina Petrova under her sole legal name. By showing up jointly in "
        "person today, we legally freeze any unilateral Syndicate partition under Docket 1919-B.\n\n"
        "BROUSSARD\n"
        "Freeze unilateral partition, yes, Mademoiselle, which makes me quietly glad because Henri "
        "Delacroix's clerk annoyed my receptionist twice since sunrise. Only do not celebrate before "
        "reading Friday morning's calendar. Executor Delacroix is not relying on simple non-appearance "
        "anymore. At nine-thirty Friday morning he has noticed a formal motion for Immediate Provisional "
        "Sequestration of your family's Gulf maritime slips.\n\n"
        "GABRIEL\n"
        "On what civil-law grounds, Maître Broussard? Clarisse Bouchard's 1919 credit guarantee in "
        "Vienna was paid off cleanly in Swiss francs two weeks ago.\n\n"
        "BROUSSARD\n"
        "Precisely his hook, Monsieur. Delacroix claims the October 1919 fideicommissum lock was "
        "triggered by an active commercial default that never obtained co-heir ratification, and he "
        "cites an undisclosed 1919 Quarter Syndicate collateral rider sealed inside my inner vault "
        "carton. I do not break the parish wax until nine-thirty Friday in front of both parties.\n\n"
        "HELENA\n"
        "Thank you for holding the wax honest, Maître Broussard. Nobody here is asking for favors, "
        "only clean daylight Friday morning. And since Henri Delacroix sent his solicitor all the "
        "way to Savannah yesterday, let us walk three blocks down to Pirate's Alley at four-fifteen "
        "and pay our respects to the man himself."
    )

    beat_133 = {
        "turn_metadata": {
            "beat_id": 133,
            "scene_title": "The Royal Street Notary",
            "location_id": "nola_royal_street_archive",
            "in_world_timestamp": "2026-12-16T19:30:00Z",
            "in_world_day_label": "Wednesday, Dec 16, 2026 - 1:30 PM CST",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 15 minutes",
            "calendar_check": "Advances monotonically +7h 15m from Beat 132 (12:15 -> 19:30 UTC, Wednesday Dec 16, 2026 = 1:30 PM CST in New Orleans). 67h 10m remain to Dec 19 Atlantic commissioner deadline.",
            "why_cut_here": "Introduces uncompelled mortal Maître Simone Broussard honoring the zero-mortal-compulsion hard invariant, activates trg_s3_nola_1919_bouchard_probate_dock Exception 1 cleanly via joint physical appearance, and reveals Delacroix's smarter civil-law pivot: Friday's Immediate Provisional Sequestration motion citing an undisclosed 1919 Syndicate collateral rider.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Helena want Maître Broussard to log their joint appearance and freeze unilateral partition; Broussard insists on strict Napoleonic civil-law proof and warns of Delacroix's deeper Friday sequestration trap.",
                    "what_if_they_fail": "If Delacroix wins Provisional Sequestration Friday morning, Clarisse's Gulf trust is encumbered before Saturday's Atlantic commissioner ballot.",
                    "why_now": "Broussard breaks parish wax on Carton 1919-B at 9:30 AM Friday in front of both parties.",
                },
                "value_charge_flip": "probate_standing: unilateral_default_frozen -> exposed_to_provisional_sequestration_motion",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (44h to Fri Dec 18 9:30 AM CST vault opening); trg_s3_atlantic_eighth_seat_governance_audit (67h 10m to Sat Dec 19).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Showing up jointly blocked Delacroix's crude default partition, yet Delacroix pivoted to an Immediate Provisional Sequestration motion anchored in a sealed 1919 Syndicate collateral rider; SHOULD: Katarina and Helena must honor Louisiana civil law with zero mortal compulsion while finding out what Delacroix hid inside that 1919 rider.",
            "pressure_and_dilemma": "They cannot touch Maître Broussard's mind without voiding Savannah's Geneva shield across Louisiana, yet waiting passively until Friday morning lets Delacroix spring the sealed rider blind.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Exception 1 satisfied (joint physical appearance by Helena and Katarina logged under true names freezes unilateral partition), forcing Delacroix onto his Friday 9:30 AM Provisional Sequestration track.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "67h 10m remaining; Delacroix's Friday sequestration bid directly threatens Savannah's unencumbered standing before Saturday's ballot.",
                },
            ],
            "who_knows_what": {
                "npc_simone_broussard": {
                    "knows": [
                        "Helena Bouchard carries genuine 1790 brass and rag-paper matching Orleans Parish Volume Twelve",
                        "Katarina Petrova and Helena appeared jointly in person, blocking unilateral default partition",
                        "Henri Delacroix filed for Immediate Provisional Sequestration at 9:30 AM Friday citing a sealed 1919 collateral rider",
                    ],
                    "falsely_believes": ["This is strictly a high-stakes century-old maritime trust feud between Savannah heirs and Creole Quarter bankers"],
                    "hides": ["Genuine artisanal admiration for Helena's 1790 conservation work and Ingrid's linen binding"],
                    "must_not_know": ["Anything about vampires, immortality, or supernatural compulsion"],
                },
                "npc_helena": {
                    "knows": [
                        "Her 1790 brass seal and Marcel's dividers matched New Orleans's 1790 Volume Twelve on pure archival merit",
                        "Delacroix pivoted to Immediate Provisional Sequestration Friday at 9:30 AM citing a sealed 1919 Syndicate collateral rider",
                    ],
                    "falsely_believes": ["Delacroix's sealed 1919 rider only concerns local Quarter shipping slips"],
                    "hides": ["Fierce satisfaction winning Maître Broussard's respect purely through real craft"],
                    "must_not_know": ["That Sebastian Rochefort's Antwerp signature sits directly inside that sealed 1919 Syndicate collateral rider"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Maître Simone Broussard is incorruptible and utterly unimpressed by Henri Delacroix's influence",
                        "They have forty-four hours to uncover what Delacroix hid inside the 1919 rider before Friday morning",
                    ],
                    "falsely_believes": ["Henri Delacroix will try to keep Pirate's Alley purely civil at 4:15 PM"],
                    "hides": ["Sharp watchfulness walking past French Quarter iron gates he last saw in 1919"],
                    "must_not_know": ["That Olivier Lemaire already resents Henri Delacroix treating him like a common messenger"],
                },
            },
            "cause_and_effect": "Katarina and Helena appear jointly before uncompelled Maître Broussard using genuine 1790 craft -> Because their appearance blocks unilateral partition under Exception 1 -> Broussard warns them of Delacroix's Friday 9:30 AM Provisional Sequestration motion, sending them straight to Pirate's Alley at 4:15 PM to face Henri Delacroix.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone_broussard",
                    "obvious_cliche_reaction": "Act awestruck or instantly terrified of rich New Orleans mobsters.",
                    "original_chosen_reaction": "Test Helena's 1790 brass seal and Marcel's German-silver dividers under her north window like a seasoned Tulane civil-law notary and enforce strict procedural neutrality.",
                    "new_light_reframe": "Elevates Louisiana's Napoleonic Civil Code into an active, grounded arena where craft and honesty matter.",
                    "voice_fingerprint_check": "Brisk, crisp, unsentimental Creole civil-law notary.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Smelling Royal Street rain and roasted chicory pulls back October 1919 cleanly, yet watching Helena win Maître Broussard without a drop of compulsion confirms how much stronger daylight truth is.",
                    "whole_life_pressure": "Freshly knitted left-rib scar pulls faintly in Gulf humidity; must face Henri Delacroix at 4:15 PM without handing him a single emotional crack.",
                    "sensory_perceptions": {
                        "sight": "Tall cypress archive stacks and Broussard's brass spectacles glinting above Helena's 1790 brass seal.",
                        "hearing": "Slow wooden ceiling fans ticking over French Quarter rain.",
                        "touch_and_kinesthetics": "Warm humid air clinging to wool cuffs; Beat 59 palm scar resting calm on brass.",
                        "smell": "Old Spanish rag paper, beeswax, and black chicory.",
                        "taste": "Humid river air.",
                    },
                    "triggered_memories": ["Standing on Royal Street in 1919 believing no honest court would ever side with her real name."],
                    "emotions": {
                        "surface_emotion": "cool_poised_vigilance",
                        "hidden_underlying_emotion": "quiet_pride_watching_helena_command_another_city_on_craft_alone",
                    },
                    "needs": ["Confront Henri Delacroix at Pirate's Alley at 4:15 PM", "Find an angle to expose the sealed 1919 Syndicate collateral rider without touching any innocent mortal"],
                    "intentions": "Await player move walking three blocks down to Henri Delacroix's courtyard off Pirate's Alley.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing her 1790 brass seal match New Orleans's Volume Twelve to the thread makes Clarisse Bouchard's Atlantic legacy tangible beneath her fingertips.",
                    "whole_life_pressure": "Must call Beatrice Moreau in Savannah once they finish checking into their Royal Street hotel.",
                    "sensory_perceptions": {
                        "sight": "Marcel's German-silver dividers resting beside Orleans Parish Volume Twelve.",
                        "hearing": "Broussard's crisp fountain pen scratching their joint appearance onto the official minute book.",
                        "touch_and_kinesthetics": "Sapphire brooch cool at her collar.",
                        "smell": "Cypress shelving, damp slate, and bitter vervain from her thermos.",
                        "taste": "Lemon vervain.",
                    },
                    "triggered_memories": ["Matching the thirty-four-millimeter copper bevel inside Palais Bruckner's Reading Hall in Beat 108."],
                    "emotions": {
                        "surface_emotion": "sharp_grounded_authority",
                        "hidden_underlying_emotion": "fierce_curiosity_to_meet_henri_delacroix_face_to_face",
                    },
                    "needs": ["Gauge Henri Delacroix's true leverage in person at 4:15 PM", "Keep Maître Broussard 100 percent uncompelled and protected"],
                    "intentions": "Walk straight down Royal Street to Pirate's Alley with Katarina and Gabriel.",
                    "internal_monologue": "Wait until Marcel hears his German-silver dividers just passed inspection in a New Orleans parish archive too. Now let us go see what Henri Delacroix looks like in daylight.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Being back in the French Quarter beside Katarina instead of hunting her shadow settles a hundred-year-old ache cleanly into sharp readiness.",
                    "whole_life_pressure": "Keeping the unburned 1919 letter dry inside his breast pocket in December Gulf rain.",
                    "sensory_perceptions": {
                        "sight": "Wet iron balconies dripping over Royal Street cobblestones beyond the archive glass.",
                        "hearing": "Distant brass horn drifting off the Mississippi River levee.",
                        "touch_and_kinesthetics": "Silver pocket watch solid against his ribs.",
                        "smell": "Wet brick, sweet olive, and dark coffee.",
                        "taste": "Warm humid air.",
                    },
                    "triggered_memories": ["Walking out of his Bourbon Street hotel in October 1919 with nothing left except Katarina's note."],
                    "emotions": {
                        "surface_emotion": "quiet_iron_poise",
                        "hidden_underlying_emotion": "coiled_protective_edge_approaching_delacroixs_courtyard",
                    },
                    "needs": ["Read Henri Delacroix's eyes when he sees all three of them walk in united", "Watch Olivier Lemaire's reaction closely"],
                    "intentions": "Flank Katarina and Helena into Delacroix's courtyard at 4:15 PM.",
                    "internal_monologue": "Delacroix expects us rattled by a century-old secret. Wait until he sees that Katarina already put October 1919 on the table yesterday.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_olivier_lemaire",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Stung pride simmering beneath smooth Creole polish after Henri Delacroix brushed aside his civil-law draft and ordered him to run an errand to Savannah and now fetch coffee.",
                    "whole_life_pressure": "Must file Delacroix's supplementary Friday sequestration exhibit sheet at the Royal Street Notarial Club before 7:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Delacroix's crimson-sealed 1919 Syndicate Collateral Rider bearing an Antwerp counter-signature sitting inside his own leather satchel.",
                        "hearing": "St. Louis Cathedral bells chiming half past one across Jackson Square.",
                        "touch_and_kinesthetics": "Damp rain beading across his charcoal sleeve.",
                        "smell": "Wet iron magnolias and cigar ash.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Passing the Paris Civil Law examination in 1848 only to spend a century carrying Henri Delacroix's leather folders."],
                    "emotions": {
                        "surface_emotion": "polished_creole_deference",
                        "hidden_underlying_emotion": "brittle_wounded_vanity_resenting_delacroixs_casual_condescension",
                    },
                    "needs": ["Keep Delacroix's Friday sequestration brief tight while nursing his bruised jurist ego"],
                    "intentions": "Wait beside Henri Delacroix inside the Pirate's Alley courtyard when Savannah arrives at 4:15 PM.",
                    "internal_monologue": "Two hundred years practicing Napoleonic Code, and Henri still treats me like a junior notary runner whenever an old rival walks back into the Quarter. Fine. Let us see how smoothly his nostalgia handles Clarisse Bouchard's granddaughter.",
                    "offscreen_activity": "Back in New Orleans from Savannah, Olivier Lemaire prepares the Friday sequestration exhibit folder containing the hidden 1919 Antwerp-Syndicate Collateral Rider inside Henri Delacroix's courtyard salon.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_133_script},
        "player_handoff": {
            "active_dilemma": "Uncompelled Maître Simone Broussard logged your joint appearance cleanly and warned that Henri Delacroix pivoted to a Friday 9:30 AM Provisional Sequestration motion resting on a sealed 1919 Syndicate collateral rider.",
            "prompt": "Advancing two hours and forty-five minutes to Wednesday afternoon at 4:15 PM CST as you, Helena, and Gabriel step openly into Henri Delacroix's rain-shaded wrought-iron courtyard off Pirate's Alley beneath the exact iron magnolias from your 1919 letter, how do you meet Delacroix's velvet buyout?",
        },
    }

    # =========================================================================
    # BEAT 134: Pirate's Alley Courtyard - The Iron Magnolias of Pirate's Alley
    # =========================================================================
    move_134 = (
        "Advancing two hours and forty-five minutes to Wednesday afternoon at 4:15 PM CST, I walk "
        "openly beside Sovereign Eighth Peer Helena and Gabriel through the cast-iron arch of "
        "Henri Delacroix's rain-shaded courtyard off Pirate's Alley beneath the exact wrought-iron "
        "magnolias named in my October 1919 letter. Keeping my Beat 59 scarred left palm clearly "
        "visible and offering zero flinch when Delacroix greets us beside Olivier Lemaire, I tell "
        "him plainly that both Gabriel and Helena already know every syllable of October 1919, so "
        "he can skip the theatrical blackmail and lay his actual Gulf terms on the stone."
    )

    beat_134_script = (
        "EXT. HENRI DELACROIX'S COURTYARD SALON, PIRATE'S ALLEY - LATE AFTERNOON (WEDNESDAY, DEC 16, 2026 - 4:15 PM CST)\n\n"
        "Rain beads along black wrought-iron magnolia railings enclosing a flagstone courtyard "
        "scented with wet brick and chicory. Henri Delacroix, early fifties in outward appearance "
        "with silver-streaked Creole hair and an ivory linen suit beneath a dark cloak, rises slowly "
        "beside Olivier Lemaire, his silk-dry smile sharpening as he takes in all three visitors. "
        + sc(
            "W",
            "location",
            "nola_delacroix_courtyard",
            50,
            {
                "atmosphere": "rain_beaded_creole_iron_magnolia_courtyard_echoing_october_1919",
                "access_security": "private_quarter_syndicate_sanctuary_guarded_by_delacroix_and_lemaire",
            },
            "Katarina, Helena, and Gabriel entered Henri Delacroix's wrought-iron magnolia courtyard off Pirate's Alley",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_henri_delacroix",
            50,
            {
                "location": "nola_delacroix_courtyard",
                "age": 380,
                "role": "new_orleans_quarter_syndicate_patriarch_and_1919_b_executor",
                "emotional": "immaculate_creole_amusement -> sharp_recalculating_respect",
                "knowledge_gained": "katarina_already_confessed_october_1919_to_gabriel_and_helena_disarming_his_private_blackmail",
            },
            "Henri Delacroix realized Katarina already stripped his 1919 Bourbon Street Silence Covenant of private shock value",
        )
        + "\n\nDELACROIX\n"
        "Mon Dieu, Katarina Petrova, standing beneath the iron magnolias a hundred and seven years "
        "late without a borrowed passport in her pocket. And Monsieur Gabriel beside you, finally "
        "told what his Tuesday steamboat cost back in 1919. Do sit down, please. Olivier, stop "
        "fussing over your leather folder like a junior clerk and pour Mademoiselle Bouchard some "
        "chicory coffee.\n"
        "Forgive an old Creole gentleman, Mademoiselle Helena, yet Savannah's charming restoration "
        "bench is a long way from Napoleonic forced-heirship law. Sign a quiet cession of Clarisse "
        "Bouchard's Mississippi River quarantine slips to the Quarter Syndicate before Friday "
        "morning's bell, and look how generous I remain: I withdraw Provisional Sequestration on "
        "the spot, and I strike a match to Katarina's wet-ink October 1919 Silence Covenant right "
        "here in this silver ashtray.\n\n"
        "Olivier Lemaire stiffens almost imperceptibly as Delacroix gestures dismissively at the "
        "coffee pot, setting the silver tray down with clipped precision before stepping back behind "
        "his principal's chair. "
        + sc(
            "M",
            "person_or_agent",
            "npc_olivier_lemaire",
            25,
            {
                "location": "nola_delacroix_courtyard",
                "emotional": "poised_legal_provocation -> clipped_bruised_jurist_pride",
                "knowledge_gained": "delacroix_humiliated_him_as_coffee_clerk_in_front_of_savannahs_eighth_peer",
            },
            "Henri Delacroix publicly dismissed Olivier Lemaire like a junior coffee clerk in front of Katarina, Helena, and Gabriel",
        )
        + "\n\nHELENA\n"
        "Keep your coffee and your silver ashtray, Monsieur Delacroix. I brought my own Savannah "
        "vervain, and I already matched Clarisse Bouchard's 1790 brass die against Orleans Parish "
        "Volume Twelve two hours ago. Not one piling on the Mississippi goes to your Syndicate "
        "behind closed curtains, and if you want to wave Katarina's 1919 signature on Royal Street "
        "Friday morning, bring extra spectacles for Maître Simone Broussard.\n\n"
        "GABRIEL\n"
        "Two weeks ago Dietrich Hofmann tried selling Katarina that exact same quiet buyout over "
        "plum tea in Savannah, Henri. Cost Haus Bruckner twenty-three million Swiss francs. Tell "
        "us something more interesting instead: why does Antwerp's Sebastian Rochefort care so "
        "keenly whether you encumber Savannah's Gulf slips twenty-four hours before Saturday's "
        "Atlantic audit ballot?\n\n"
        "For one razor heartbeat, Delacroix's silk-dry smile stops entirely before smoothing back "
        "into polite Creole frost.\n\n"
        "DELACROIX\n"
        "My word, Savannah reads transatlantic shipping manifests now. Enjoy your wet stroll back "
        "to Royal Street, all three of you. Olivier will file our final Friday sequestration brief "
        "at the Notarial Club before seven o'clock, and at nine-thirty Friday morning we shall "
        "discover whether Louisiana civil law bows to Georgia sentiment."
    )

    beat_134 = {
        "turn_metadata": {
            "beat_id": 134,
            "scene_title": "The Iron Magnolias of Pirate's Alley",
            "location_id": "nola_delacroix_courtyard",
            "in_world_timestamp": "2026-12-16T22:15:00Z",
            "in_world_day_label": "Wednesday, Dec 16, 2026 - 4:15 PM CST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 45 minutes",
            "calendar_check": "Advances monotonically +2h 45m from Beat 133 (19:30 -> 22:15 UTC, Wednesday Dec 16, 2026 = 4:15 PM CST).",
            "why_cut_here": "Pays off the Beat 10 'iron magnolias' motif physically in New Orleans, introduces 380-year-old adversary Henri Delacroix in full Creole prestige-TV texture, confirms Delacroix's flinch at Sebastian Rochefort's name, and visibly exposes Olivier Lemaire's bruised jurist pride ahead of Lemaire's solo walk to the Notarial Club before 7:00 PM.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Henri Delacroix wants Helena to trade Clarisse's Mississippi quarantine slips for private destruction of Katarina's 1919 covenant; Katarina, Helena, and Gabriel want to confirm Delacroix's Antwerp link and spot a clean crack in his Syndicate.",
                    "what_if_they_fail": "Delacroix files his Friday sequestration brief unopposed at the Notarial Club before 7:00 PM.",
                    "why_now": "Katarina's candid Beat 131 confession just disarmed Delacroix's century-old blackmail weapon right in his own courtyard.",
                },
                "value_charge_flip": "delacroix_leverage: private_blackmail_advantage -> stripped_and_forced_onto_exposed_antwerp_link",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (Lemaire filing at Notarial Club before 7:00 PM; Friday 9:30 AM hearing); trg_s3_atlantic_eighth_seat_governance_audit (64h 25m to Sat Dec 19).",
                "someone_behaves_badly": "Henri Delacroix casually humiliates his 210-year-old senior solicitor Olivier Lemaire as a junior coffee clerk in front of rivals and patronizes Helena as out of her depth in Napoleonic law.",
            },
            "core_problem": "IS: Delacroix's velvet buyout failed, leaving him determined to slam Provisional Sequestration through Friday morning while hiding his 1919 Antwerp rider until the last minute; SHOULD: Katarina spotted the exact bruised-pride fracture between Delacroix and culpable immortal solicitor Olivier Lemaire without touching any innocent Louisiana mortal.",
            "pressure_and_dilemma": "Letting Lemaire file uncontested traps them blind Friday morning, whereas surgically targeting culpable immortal Lemaire tonight preserves 100 percent zero compulsion on every innocent New Orleans mortal.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Delacroix rejected compromise and sends Lemaire to file the Friday sequestration notice at the Royal Street Notarial Club before 7:00 PM.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Delacroix's micro-flinch at Sebastian Rochefort's name confirms live Antwerp-New Orleans coordination.",
                },
            ],
            "who_knows_what": {
                "npc_henri_delacroix": {
                    "knows": [
                        "Katarina already confessed October 1919 to Gabriel and Helena, neutralizing his private blackmail",
                        "Savannah already traced Sebastian Rochefort's Antwerp connection to New Orleans",
                    ],
                    "falsely_believes": ["Olivier Lemaire will loyally bury the 1919 Antwerp collateral rider inside Friday's ex parte sequestration packet"],
                    "hides": ["Chilled genuine admiration that Katarina Petrova grew far more dangerous once she dropped velvet secrecy"],
                    "must_not_know": ["That Katarina just clocked Lemaire's wounded jurist vanity and plans to intercept Lemaire on Royal Street before 7:00 PM"],
                },
                "npc_olivier_lemaire": {
                    "knows": [
                        "Henri Delacroix just treated him like a tea boy in front of Savannah's Eighth Peer and Katarina Petrova",
                        "He carries the Friday sequestration filing straight to the Royal Street Notarial Club before 7:00 PM",
                    ],
                    "falsely_believes": ["Katarina and Gabriel are heading straight back to their hotel to call Savannah"],
                    "hides": ["Simmering two-century pride bruised raw by Delacroix's casual condescension"],
                    "must_not_know": ["That Katarina is about to corner him alone along the Royal Street gallery"],
                },
            },
            "cause_and_effect": "Katarina and Helena reject Delacroix's buyout while Gabriel drops Sebastian Rochefort's name -> Because Delacroix casually belittles his own senior solicitor Olivier Lemaire during the standoff -> Katarina spots Lemaire's bruised Napoleonic civil-law pride and prepares to intercept the culpable immortal outside the Notarial Club at 6:40 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_henri_delacroix",
                    "obvious_cliche_reaction": "Explode in theatrical vampire rage and summon fangs in the courtyard.",
                    "original_chosen_reaction": "Absorb the loss of his 1919 blackmail with impeccable silk-dry Creole urbanity, accidentally betraying his blind spot only by snapping casually at his subordinate Lemaire.",
                    "new_light_reframe": "Shows how a 380-year-old aristocrat's quiet disdain for his own lieutenant creates the exact human-scale crack a master strategist exploits.",
                    "voice_fingerprint_check": "Velvet-edged French Quarter patrician mixing courtly Louisiana hospitality with lethal civil-law calculus.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Standing under the real iron magnolias of 1919 with Gabriel at her elbow drains the last drop of ghost-power out of Henri Delacroix's courtyard.",
                    "whole_life_pressure": "Two hours and twenty-five minutes before Olivier Lemaire walks alone to the Royal Street Notarial Club.",
                    "sensory_perceptions": {
                        "sight": "Black wrought-iron magnolia blossoms wet with rain above Delacroix's silver ashtray.",
                        "hearing": "The sharp porcelain clink when Olivier Lemaire set down the coffee tray.",
                        "touch_and_kinesthetics": "Gabriel's steady shoulder warmth half a pace to her right.",
                        "smell": "Wet brick, roasted chicory, and jasmine vines.",
                        "taste": "Damp rain air.",
                    },
                    "triggered_memories": ["Signing Delacroix's paper under these exact iron arches in October 1919 believing she would never walk back."],
                    "emotions": {
                        "surface_emotion": "cool_unruffled_command",
                        "hidden_underlying_emotion": "razor_satisfaction_clocking_lemaires_exact_pride_fracture",
                    },
                    "needs": ["Intercept culpable immortal Olivier Lemaire at 6:40 PM leaving zero innocent Louisiana mortals touched"],
                    "intentions": "Await player move advancing to 6:40 PM along the gaslit Royal Street gallery.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain keeps Delacroix's subtle parlor magnetism bouncing harmlessly off her like rain off slate.",
                    "whole_life_pressure": "Must brief Beatrice Moreau and Celeste tomorrow morning once Lukas and Margot send their verified Antwerp archive scans.",
                    "sensory_perceptions": {
                        "sight": "Delacroix's silver ashtray gleaming beside his linen sleeve.",
                        "hearing": "Gabriel's dry, surgical mention of Sebastian Rochefort freezing the courtyard.",
                        "touch_and_kinesthetics": "Her Beat 1 sapphire brooch solid against her dark coat.",
                        "smell": "Wet magnolias and chicory smoke.",
                        "taste": "Bitter vervain.",
                    },
                    "triggered_memories": ["Pushing Alois Gruber's lime-blossom tea back across green marble in Beat 100."],
                    "emotions": {
                        "surface_emotion": "unblinking_sovereign_steel",
                        "hidden_underlying_emotion": "keen_respect_for_how_cleanly_their_united_front_unnerved_delacroix",
                    },
                    "needs": ["Confirm Beatrice's Thursday morning Antwerp wire", "Keep Maître Broussard's Friday vault clean"],
                    "intentions": "Return to their Royal Street hotel parlor with Gabriel while Katarina prepares her 6:40 PM move.",
                    "internal_monologue": "Delacroix blinked when Gabriel said Rochefort's name. That means the Antwerp proof is sitting right inside Lemaire's sealed 1919 collateral rider.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Delacroix flinch at Rochefort's name confirms the Atlantic pincer; his eyes also caught Lemaire's stiff jaw at the coffee tray.",
                    "whole_life_pressure": "Checking that neither Syndicate shadows nor hotel clerks trail them back up Royal Street.",
                    "sensory_perceptions": {
                        "sight": "Lemaire's tight knuckles gripping his leather legal satchel.",
                        "hearing": "Cathedral chimes rolling across Pirate's Alley rain.",
                        "touch_and_kinesthetics": "Unburned 1919 hotel letter crisp inside his coat.",
                        "smell": "Wet limestone and dark Creole roast.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Spotting the crack between Dietrich Hofmann and Lukas Steiner back in Beat 71."],
                    "emotions": {
                        "surface_emotion": "dry_watchful_poise",
                        "hidden_underlying_emotion": "quiet_amusement_knowing_katarina_already_picked_her_target_without_touching_one_mortal",
                    },
                    "needs": ["Back Katarina's clean play on culpable immortal Olivier Lemaire tonight"],
                    "intentions": "Walk Helena safely back to the Royal Street suite and watch the street arch for Katarina at 6:40 PM.",
                    "internal_monologue": "Delacroix made the exact same mistake Dietrich Hofmann made in Savannah: treating a proud jurist like luggage in front of Katarina Petrova. And best of all, Olivier Lemaire is two hundred ten years old and neck-deep in Syndicate dirt, so not a single mortal soul gets touched.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Grandmaster icy patience in snowy Vienna checking his pocket chronometer against New Orleans and Geneva.",
                    "whole_life_pressure": "Coordinating tomorrow's three-continent diplomatic session with Sebastian Rochefort so Savannah's reciprocity veto gets caught in Exception 1.",
                    "sensory_perceptions": {
                        "sight": "Draft text of a conditional Gulf Standing Counter-Clause resting beside his gold signet.",
                        "hearing": "Vienna snow plows scraping along the Ringstrasse.",
                        "touch_and_kinesthetics": "Warm porcelain tea cup against dry knuckles.",
                        "smell": "Beeswax, pine smoke, and winter frost.",
                        "taste": "Bitter Viennese tea.",
                    },
                    "triggered_memories": ["Bowing coldly to Katarina Petrova beneath Palais Bruckner's snowy gate ten days ago."],
                    "emotions": {
                        "surface_emotion": "glacial_strategic_calm",
                        "hidden_underlying_emotion": "sharp_predatory_enjoyment_watching_his_transatlantic_pincer_close",
                    },
                    "needs": ["Ensure Sebastian Rochefort stays legally seated if Delacroix encumbers Clarisse's Gulf trust Friday morning"],
                    "intentions": "Join tomorrow's three-continent Geneva-Savannah call and attach the Gulf Standing Counter-Clause to Helena's reciprocity motion.",
                    "internal_monologue": "Let Savannah think their Eighth Seat means peace. If Helena Bouchard demands a conflict-of-interest rule tomorrow, I will sign it gladly, right after inserting one clean clause tying her Gulf standing to Orleans Parish Friday morning.",
                    "offscreen_activity": "In Vienna, Director Alois Gruber drafts a razor-sharp Gulf Standing Counter-Clause to attach to Savannah's expected reciprocity veto on Thursday's three-continent call.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_134_script},
        "player_handoff": {
            "active_dilemma": "Henri Delacroix confirmed his Antwerp link with a micro-flinch and humiliated his 210-year-old Senior Solicitor Olivier Lemaire in front of you; Lemaire walks alone to the Royal Street Notarial Club before 7:00 PM carrying Friday's sequestration brief.",
            "prompt": "Advancing two hours and twenty-five minutes to Wednesday dusk at 6:40 PM CST along the rain-glossed Royal Street gallery outside the Notarial Club, leaving every innocent New Orleans mortal untouched while Gabriel guards the corner arch, how do you intercept culpable immortal Olivier Lemaire and plant your first Season 3 conditional rule?",
        },
    }

    # =========================================================================
    # BEAT 135: Royal Street Gallery - The Contradictory Inventory Rule (Trigger #1 Planted!)
    # =========================================================================
    move_135 = (
        "Advancing two hours and twenty-five minutes to Wednesday dusk at 6:40 PM CST along the "
        "gaslit Royal Street arcade outside the Notarial Club while Gabriel watches the wet corner "
        "and zero innocent New Orleans mortals are anywhere near us, I step smoothly into culpable "
        "immortal Quarter Syndicate Solicitor Olivier Lemaire's path under my true legal name. "
        "Addressing his genuine Paris Civil Law scholarship with the professional respect Henri "
        "Delacroix denied him at the coffee tray, I hold three calm seconds of eye contact and "
        "plant trg_s3_lemaire_notarial_recusal_lock cleanly onto his own fierce Napoleonic Code "
        "pride: whenever Delacroix attempts to press an ex parte Provisional Sequestration on "
        "Docket 1919-B before full inspection, Lemaire's civil-law honor compels him to demand a "
        "formal forty-eight-hour contradictory inventory reading in open daylight and wire a "
        "certified duplicate of the hidden 1919 Syndicate Collateral Rider straight to Helena "
        "Bouchard and Magistrate Beatrice Moreau, suspending immediately under Exception One if "
        "Delacroix lays my original wet-ink October 1919 Bourbon Street Silence Covenant into "
        "Lemaire's line of sight, and dissolving cleanly to zero under Exception Two the instant "
        "Helena lays Clarisse Bouchard's 1790 brass seal beside Marcel's German-silver dividers "
        "on Maître Broussard's desk and speaks 'Acte Authentique, Royal Street, October 1919' aloud."
    )

    beat_135_script = (
        "EXT. ROYAL STREET ARCADE OUTSIDE NOTARIAL CLUB - DUSK (WEDNESDAY, DEC 16, 2026 - 6:40 PM CST)\n\n"
        "Gaslamps pool gold across rain-slick flagstone beneath quiet iron galleries. Olivier "
        "Lemaire halts two paces from the Notarial Club's brass entry, leather brief tight beneath "
        "his arm, his clipped Creole glare meeting Katarina's level eyes across three hushed seconds. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s3_lemaire_notarial_recusal_lock",
            75,
            {
                "name": "Lemaire Contradictory Inventory & Collateral Rider Recusal Lock",
                "activation_status": "active",
                "condition": "Whenever Henri Delacroix or the Quarter Syndicate attempts to file or execute an ex parte Provisional Sequestration Writ on Orleans Parish Succession Docket 1919-B before full notarial inspection, Olivier Lemaire's Paris civil-law pride compels him to demand a formal 48-hour contradictory inventory reading in open Royal Street daylight and transmit a certified duplicate of the hidden 1919 Syndicate Collateral Rider straight to Helena Bouchard and Magistrate Beatrice Moreau.",
                "exceptions": [
                    "Exception 1: Suspends immediately if Henri Delacroix displays Katarina Petrova's authentic wet-ink October 1919 Bourbon Street Silence Covenant in Lemaire's line of sight, flipping Lemaire back into immediate Syndicate execution.",
                    "Exception 2: Dissolves permanently to expired with zero residue the instant Sovereign Eighth Peer Helena Bouchard lays Clarisse Bouchard's 1790 brass seal beside Marcel's German-silver dividers on Maître Simone Broussard's desk and speaks 'Acte Authentique, Royal Street, October 1919' aloud.",
                ],
                "hard_invariants": [
                    "Zero innocent Savannah or New Orleans mortals may be compelled",
                    "Olivier Lemaire's sharp Tulane-and-Paris civil-law intellect remains wholly intact",
                    "Katarina Petrova acts openly under her true legal name with zero false aliases",
                ],
                "intensity_driver": "wounded_creole_jurist_pride_vs_delacroix_syndicate_loyalty",
                "cooldown_or_timer_hours": 48.0,
            },
            "Katarina planted trg_s3_lemaire_notarial_recusal_lock strictly on culpable immortal Quarter Syndicate Senior Solicitor Olivier Lemaire leaving every Louisiana mortal untouched",
            trigger_id="trg_s3_lemaire_notarial_recusal_lock",
            targets=["npc_olivier_lemaire", "npc_henri_delacroix", "npc_helena"],
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_olivier_lemaire",
            50,
            {
                "location": "nola_french_quarter_parlor",
                "emotional": "clipped_bruised_jurist_pride -> crisp_principled_napoleonic_resolve",
                "psychological_defense": "compelled_contradictory_inventory_rule_with_clean_dual_exceptions_intellect_intact",
            },
            "Lemaire absorbed the contradictory inventory rule straight into his fierce Paris Civil Law pride",
        )
        + "\n\nLEMAIRE\n"
        "You remember the 1848 Paris civil-law cohort, Madame Petrova? Henri Delacroix has not "
        "bothered recalling my faculty honors since Woodrow Wilson sat in Washington. He thinks "
        "two hundred years of Quarter patronage turns a senior solicitor into a valet carrying "
        "silver coffee pots!\n"
        "Do not misread me, Madame: I remain faithful to the Royal Street Syndicate, and I will "
        "not hand Savannah a gift. Yet an ex parte Provisional Sequestration rushed past Maître "
        "Simone Broussard without a proper forty-eight-hour contradictory inventory reading is "
        "sloppy back-alley lawyering. Should Henri try railroading Friday morning's docket without "
        "entering the full 1919 Syndicate Collateral Rider into open daylight and wiring certified "
        "notice to Mademoiselle Bouchard and Magistrate Moreau, my own notary license demands I "
        "hold the floor myself!\n\n"
        "Lemaire adjusts his rain-beaded lapels with cool, razor-sharp legal dignity, glancing "
        "once down the dark gallery toward Pirate's Alley.\n\n"
        "LEMAIRE\n"
        "Naturally, should Henri produce your authentic wet-ink October 1919 Bourbon Street "
        "Silence Covenant right across Maître Broussard's marble desk, contractual estoppel binds "
        "every civil-law jurist in Louisiana and my hesitation ends immediately. Now kindly clear "
        "my gallery, Madame Petrova, before the rain ruins my filing stamps.\n\n"
        "Lemaire sweeps briskly through the Notarial Club's brass door. Ten seconds later Gabriel "
        "steps cleanly out of the corner archway beside Katarina, adjusting his damp wool collar.\n\n"
        "GABRIEL\n"
        "Not a mortal soul on the block, three quiet seconds on a two-hundred-year-old Syndicate "
        "shark, and an off-switch sitting right inside Helena's brass seal and Marcel's dividers. "
        "Only hear what Lemaire just warned us without even meaning to: Henri Delacroix really "
        "is carrying your original wet-ink 1919 Silence Covenant straight into Maître Broussard's "
        "vault on Friday morning.\n"
        "Come on back to our Royal Street parlor before the rain breaks heavy. Tomorrow morning at "
        "nine-ten Beatrice Moreau and Celeste open our Savannah-Geneva wire, and we need Antwerp's "
        "reinsurance proof locked tight before noon."
    )

    beat_135 = {
        "turn_metadata": {
            "beat_id": 135,
            "scene_title": "The Contradictory Inventory Rule",
            "location_id": "nola_french_quarter_parlor",
            "in_world_timestamp": "2026-12-17T00:40:00Z",
            "in_world_day_label": "Wednesday, Dec 16, 2026 - 6:40 PM CST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 25 minutes",
            "calendar_check": "Advances monotonically +2h 25m from Beat 134 (22:15 UTC Wed -> 00:40 UTC Thu Dec 17, 2026 = 6:40 PM CST Wed Dec 16 in New Orleans).",
            "why_cut_here": "Plants Season 3's first new intricate conditional trigger (trg_s3_lemaire_notarial_recusal_lock) strictly on a culpable 210-year-old Syndicate operative with zero innocent mortals touched, honoring Lemaire's full jurist intelligence while arming both Exception 1 (Delacroix's 1919 Silence Covenant) and Exception 2 (Helena's 1790 seal + Marcel's dividers).",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants a clean legal wedge inside Henri Delacroix's Friday ex parte ambush without touching Maître Simone Broussard; Lemaire wants professional dignity after Delacroix treated him like a valet.",
                    "what_if_they_fail": "Delacroix springs the sealed 1919 rider unopposed Friday morning and encumbers Clarisse's Gulf trust before Saturday's ballot.",
                    "why_now": "Lemaire is filing Delacroix's Friday sequestration brief before 7:00 PM tonight.",
                },
                "value_charge_flip": "friday_vault_readiness: flying_blind -> armed_with_clean_dual_exception_counter_lock",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (38h 50m to Fri Dec 18 9:30 AM CST); trg_s3_atlantic_eighth_seat_governance_audit (62h to Sat Dec 19); trg_s3_lemaire_notarial_recusal_lock (planted 48h window).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Delacroix holds Katarina's wet-ink 1919 Silence Covenant ready for Friday morning while concealing Antwerp's 1919 tariff rider inside his sequestration brief; SHOULD: Katarina's rule forces Lemaire's own Napoleonic pride to expose the hidden rider in open daylight while preserving a clean release switch so nobody stays bound.",
            "pressure_and_dilemma": "Even with Lemaire's rule live, Delacroix's 1919 Silence Covenant sits ready to trip Exception 1 directly inside Maître Broussard's vault.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Zero innocent New Orleans mortals compelled; Magnolia Vault's dual Savannah-Geneva Sanctuary shield across Louisiana stays 100% intact.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "62h remaining; Lemaire's rule is engineered to transmit certified 1919 Antwerp rider proof directly to Beatrice Moreau before Saturday's ballot.",
                },
                {
                    "trigger_id": "trg_s3_lemaire_notarial_recusal_lock",
                    "status": "active_latent",
                    "targets": ["npc_olivier_lemaire", "npc_henri_delacroix", "npc_helena"],
                    "interaction_or_collision": "Newly planted strictly on culpable immortal Olivier Lemaire with explicit Exception 1 (1919 Silence Covenant) and Exception 2 (Helena's 1790 brass seal + Marcel's dividers).",
                },
            ],
            "who_knows_what": {
                "npc_olivier_lemaire": {
                    "knows": [
                        "He holds genuine Paris civil-law standards that forbid sloppy ex parte sequestrations without open contradictory inventory",
                        "Delacroix carries Katarina's wet-ink October 1919 Silence Covenant for Friday morning",
                    ],
                    "falsely_believes": ["His sudden insistence on a 48-hour contradictory inventory reading is purely his own bruised Paris jurist pride"],
                    "hides": ["Sharp annoyance at Henri Delacroix's coffee-tray slight"],
                    "must_not_know": ["That Katarina Petrova just planted trg_s3_lemaire_notarial_recusal_lock onto his pride"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Katarina targeted strictly a culpable 210-year-old Syndicate lawyer and left every New Orleans mortal untouched",
                        "Delacroix intends to lay Katarina's original 1919 Silence Covenant across Maître Broussard's marble desk Friday morning",
                    ],
                    "falsely_believes": ["Exposing the 1919 rider Friday morning will settle Rochefort's nomination cleanly before Saturday"],
                    "hides": ["Steady admiration for Katarina's surgical restraint and built-in release clause"],
                    "must_not_know": ["That Sebastian Rochefort is already flying to Savannah in person to confront Beatrice Moreau"],
                },
            },
            "cause_and_effect": "Katarina intercepts culpable immortal Olivier Lemaire outside the Notarial Club -> Because she anchors trg_s3_lemaire_notarial_recusal_lock strictly inside his bruised Napoleonic pride with zero innocent mortals touched -> Friday's sequestration bid now carries a live counter-lock primed to wire Antwerp's hidden 1919 rider straight to Beatrice Moreau.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_olivier_lemaire",
                    "obvious_cliche_reaction": "Turn glassy-eyed and drone 'Yes, mistress, I obey.'",
                    "original_chosen_reaction": "Keep every ounce of his caustic Creole loyalty to the Syndicate intact while fiercely defending his 1848 Paris civil-law pedigree against sloppy ex parte shortcuts.",
                    "new_light_reframe": "Exemplifies intellectual psychological leverage where the target's authentic intellect and self-respect remain wholly intact.",
                    "voice_fingerprint_check": "Proud, caustic, Napoleonic-Code Creole jurist.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Building a clean Exception Two release straight into Helena's hands feels completely natural now rather than a reluctant concession.",
                    "whole_life_pressure": "Must brief Helena cleanly tonight so Helena knows the exact Exception Two release phrase before Friday morning.",
                    "sensory_perceptions": {
                        "sight": "Amber gaslight shining on wet French Quarter flagstones as the Notarial Club brass door clicks shut.",
                        "hearing": "Rain drumming softly along iron balconies above Royal Street.",
                        "touch_and_kinesthetics": "Warm collar pulled neat above her freshly healed left ribs.",
                        "smell": "Wet brick, night-blooming jasmine, and candle wax.",
                        "taste": "Cool Gulf rain mist.",
                    },
                    "triggered_memories": ["Planting trg_hofer_bruckner_seal_countersign in Vienna with Helena's dividers as the exact clean off-switch."],
                    "emotions": {
                        "surface_emotion": "surgical_calm_satisfaction",
                        "hidden_underlying_emotion": "steady_confidence_heading_into_thursdays_three_continent_wire",
                    },
                    "needs": ["Brief Helena on Exception Two tonight", "Connect with Savannah and Geneva tomorrow morning at 9:10 AM CST"],
                    "intentions": "Await player move advancing to Thursday morning's encrypted Savannah-Geneva wire.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Katarina keep her Beat 62 kitchen-table discipline even inside Henri Delacroix's city warms his quiet steadiness.",
                    "whole_life_pressure": "Needs to check that Helena's Royal Street hotel windows bolt securely before turning in.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm profile beneath the wet iron arcade.",
                        "hearing": "Distant jazz trumpet drifting faintly off Bourbon Street three blocks east.",
                        "touch_and_kinesthetics": "Cool rain on the back of his hand.",
                        "smell": "Wet cypress, rain, and brass.",
                        "taste": "Damp winter air.",
                    },
                    "triggered_memories": ["Standing outside Whitaker Street watching Katarina hold her restraint."],
                    "emotions": {
                        "surface_emotion": "measured_tactical_approval",
                        "hidden_underlying_emotion": "quiet_warmth_looking_forward_to_their_french_quarter_balcony_tomorrow_night",
                    },
                    "needs": ["Escort Katarina back to Helena cleanly", "Hear Margot and Lukas's Antwerp findings tomorrow morning"],
                    "intentions": "Walk back up Royal Street beside Katarina to brief Helena.",
                    "internal_monologue": "Zero innocent mortals touched, Lemaire's own brain still humming at full speed, and an off-switch resting in Helena's palm. Now let us hear what Lukas Steiner dug out of Whitaker Archive by morning.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_margot_beauchamp",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce archival determination working late under Whitaker Archive's newly funded conservation lamps alongside uncompelled Lukas Steiner.",
                    "whole_life_pressure": "Three municipal preservation grants due next week while she helps Helena track Antwerp's 1919 marine syndicate papers.",
                    "sensory_perceptions": {
                        "sight": "Yellowed 1919 Gulf customs bond ledgers laid beside Lukas Steiner's mother's gray notebook.",
                        "hearing": "Rain pattering against Whitaker Street live oaks in Savannah.",
                        "touch_and_kinesthetics": "Cotton conservation gloves soft over fragile paper.",
                        "smell": "Cedar archive drawers and warm peppermint tea.",
                        "taste": "Hot tea.",
                    },
                    "triggered_memories": ["Watching Vienna's auction lien get torn up cleanly at Beat 124."],
                    "emotions": {
                        "surface_emotion": "focused_scholarly_intensity",
                        "hidden_underlying_emotion": "fierce_savannah_pride_beating_european_cartels_with_clean_public_records",
                    },
                    "needs": ["Hand Beatrice Moreau the verified Antwerp reinsurance cross-index by 9:10 AM CST tomorrow"],
                    "intentions": "Finalize certified photographic scans of the 1919 R-M-19 Gulf quarantine bonds with Lukas Steiner tonight.",
                    "internal_monologue": "Rochefort Maritime of Antwerp collected four percent silent tariff brokerage on every Mississippi slip Clarisse Bouchard chartered in 1919. Wait until Beatrice Moreau lays this scan on Geneva's table tomorrow morning.",
                    "offscreen_activity": "Late Wednesday night in Savannah's Whitaker Maritime Archive, uncompelled Dr. Margot Beauchamp and Lukas Steiner pull certified scans proving Rochefort Maritime of Antwerp held a silent 4% tariff share inside Henri Delacroix's 1919 Quarter Syndicate bonds.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_135_script},
        "player_handoff": {
            "active_dilemma": "You planted trg_s3_lemaire_notarial_recusal_lock cleanly on culpable immortal Olivier Lemaire with zero Louisiana mortals touched, while Savannah's uncompelled archive circle races overnight to verify Sebastian Rochefort's Antwerp stake.",
            "prompt": "Advancing fourteen hours and thirty minutes to Thursday morning at 9:10 AM CST (10:10 AM EST) inside your Royal Street hotel parlor beside Helena and Gabriel as Magistrate Beatrice Moreau's encrypted three-continent wire clicks live with Savannah and Geneva, how do you turn Margot and Lukas's verified Antwerp proof into a formal diplomatic trap?",
        },
    }

    # =========================================================================
    # BEAT 136: Royal Street Hotel Parlor - The Savannah Home Front and the Antwerp Trail
    # =========================================================================
    move_136 = (
        "Advancing fourteen hours and thirty minutes to Thursday morning, December 17 at 9:10 AM CST "
        "(10:10 AM EST) inside our sunlit Royal Street hotel parlor beside Helena and Gabriel, I lay "
        "Helena's written copy of Exception Two beside our encrypted diplomatic speaker and open the "
        "morning check-in straight to Magistrate Beatrice Moreau, uncompelled Dr. Margot Beauchamp, "
        "Lukas Steiner, Marcel, Raymond Cleary, and Geneva observer Celeste de Montclair. Asking "
        "Margot and Lukas straight what their overnight Whitaker Archive ledger scan proved about "
        "Sebastian Rochefort's Antwerp house, I invite Celeste to tell us what Grafin Mathilde von "
        "Sternberg needs on Geneva's floor at twelve-thirty today to break Gruber's commissioner bid."
    )

    beat_136_script = (
        "INT. ROYAL STREET HOTEL PARLOR - FRENCH QUARTER, NEW ORLEANS - MORNING (THURSDAY, DEC 17, 2026 - 9:10 AM CST / 10:10 AM EST)\n\n"
        "Pale Gulf light stripes tall French doors overlooking wet magnolia leaves. Helena sets "
        "Marcel's German-silver dividers cleanly beside Clarisse's 1790 brass seal as Beatrice "
        "Moreau's Savannah speaker hums alive across four thousand miles to Lake Geneva. "
        + sc(
            "W",
            "location",
            "nola_french_quarter_parlor",
            25,
            {
                "atmosphere": "sun_striped_royal_street_diplomatic_war_room_above_iron_magnolias",
                "access_security": "encrypted_savannah_geneva_speaker_bridge_live_beside_1790_brass_seal",
            },
            "Savannah, New Orleans, and Geneva connected live inside the Royal Street parlor war room",
        )
        + "\n\nMARGOT (V.O.)\n"
        "Morning, Helena and Katarina! Lukas and I stayed under the conservation lamps until "
        "midnight, and you are going to love Chatham County's 1919 customhouse receipts. Rochefort "
        "Maritime of Antwerp did not merely insure random Gulf hulls. Bond Schedule Four-Twelve "
        "lists Sebastian Rochefort's family house as four-percent silent tariff beneficiary on every "
        "Mississippi quarantine slip under Henri Delacroix's Quarter Syndicate trust!\n\n"
        "LUKAS STEINER (V.O.)\n"
        "And I cross-checked the exact Antwerp notary serial against my mother's old Viennese "
        "binding index in my gray notebook, Miss Helena. If Monsieur Rochefort chairs Savannah's "
        "First Biennial Audit on Saturday while his own Antwerp brokerage still collects silent "
        "Gulf tariff shares tied to Docket 1919-B, that is a textbook continental conflict of "
        "interest under Geneva Charter Article Six.\n\n"
        "MARCEL (V.O.)\n"
        "Plus Raymond and I checked Bay Street locks before sunrise, Helena; my shoulder barely "
        "twinged once, and Bull Street's shutters are dry as bone. You tell that fancy Creole "
        "banker my German-silver dividers measure straight in two states.\n\n"
        "RAYMOND (V.O.)\n"
        "Wait one moment before Geneva jumps in, Miss Katarina. My old bell captain down at River "
        "Street Hotel just called my desk: somebody booked the exact Riverview Suite Doctor "
        "Hofmann vacated two weeks ago for Friday afternoon under an Antwerp diplomatic courier "
        "pass. Looks like Sebastian Rochefort is not planning to wait for Saturday's ballot in Belgium.\n\n"
        "CELESTE (V.O.)\n"
        "Typical Antwerp arrogance, Raymond, and exquisitely useful news. Listen closely, Katarina "
        "and Helena, because Grafin Mathilde von Sternberg convenes our preliminary three-continent "
        "ballot review in three hours and twenty minutes at twelve-thirty New Orleans time. Mathilde "
        "is nervous that Alois Gruber will deadlock Saturday's audit into spring unless she holds "
        "a clean statutory hammer.\n"
        "Move formally on open Geneva record at twelve-thirty for a binding Reciprocity Conflict-of-"
        "Interest Veto requiring every commissioner nominee to disclose all Gulf tariff equity "
        "under oath before Saturday's bell. My two-year censure strips my hunter's whip, darling, "
        "not my parliamentary floor vote, and I will second Helena's motion before Alois finishes "
        "clearing his throat.\n\n"
        "BEATRICE (V.O.)\n"
        "Careful, both of you. Alois Gruber knows how to read your moves by now. If Helena enters "
        "a Reciprocity Veto at twelve-thirty today, expect Gruber to slip a Gulf standing condition "
        "right back into the compact tying Savannah's veto straight to Friday morning's New Orleans "
        "vault.\n\n"
        "HELENA\n"
        "Let him try, Beatrice. We already know why Delacroix accelerated Friday to nine-thirty, "
        "and Katarina gave me the exact clean release phrase for Lemaire last night. At twelve-thirty "
        "we put Sebastian Rochefort under oath in front of Vienna and Geneva."
    )

    beat_136 = {
        "turn_metadata": {
            "beat_id": 136,
            "scene_title": "The Savannah Home Front and the Antwerp Trail",
            "location_id": "nola_french_quarter_parlor",
            "in_world_timestamp": "2026-12-17T15:10:00Z",
            "in_world_day_label": "Thursday, Dec 17, 2026 - 9:10 AM CST / 10:10 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "14 hours 30 minutes",
            "calendar_check": "Advances monotonically +14h 30m from Beat 135 (Thu 00:40 -> Thu 15:10 UTC, Dec 17, 2026 = 9:10 AM CST New Orleans / 10:10 AM EST Savannah / 4:10 PM CET Geneva). 47h 30m remain to Dec 19 Atlantic commissioner deadline.",
            "why_cut_here": "Delivers Margot Beauchamp and Lukas Steiner's verified uncompelled smoking gun (4% silent Antwerp tariff share inside Delacroix's Quarter Syndicate bonds), reveals via Raymond Cleary that Sebastian Rochefort booked Dietrich Hofmann's old Riverview Suite in Savannah for Friday afternoon, and sets up Thursday 12:30 PM CST's three-continent diplomatic trigger planting.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah and New Orleans need to lock a binding Conflict-of-Interest Reciprocity Veto onto Geneva's ballot at 12:30 PM CST; Rochefort is already flying straight to Savannah's River Street Hotel for Friday afternoon.",
                    "what_if_they_fail": "Rochefort walks onto Savannah soil uncontested Saturday morning with subpoena authority over Bull & Bay Street.",
                    "why_now": "Only 47 hours and 30 minutes remain until Saturday's commissioner ballot, and Sternberg convenes the three-continent review in 3h 20m.",
                },
                "value_charge_flip": "antwerp_intel: unverified_lead -> verified_4_percent_gulf_conflict_plus_rochefort_en_route_to_savannah",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (24h 20m to Fri Dec 18 9:30 AM CST); trg_s3_atlantic_eighth_seat_governance_audit (47h 30m to Sat Dec 19 14:40 UTC); trg_s3_lemaire_notarial_recusal_lock (active 14.5h / 48.0h).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Margot and Lukas proved Rochefort Maritime holds a 4% silent Gulf tariff stake, yet Savannah's public customhouse copies alone need New Orleans's original 1919 Syndicate Collateral Rider to force disqualification while Rochefort flies straight into Savannah; SHOULD: Helena, Katarina, Beatrice, and Celeste must plant a formal diplomatic reciprocity rule at 12:30 PM CST to weaponize Friday's vault opening.",
            "pressure_and_dilemma": "Planting a binding reciprocity veto exposes Savannah to whatever counter-condition Gruber attaches, yet doing nothing lets Sternberg confirm Rochefort by default.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "24h 20m to Friday 9:30 AM CST Royal Street vault opening where Lemaire's certified 1919 Syndicate rider can prove Rochefort's conflict.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "47h 30m to Dec 19 deadline; Celeste preps Geneva parliamentary floor motion for 12:30 PM CST while Rochefort books River Street Hotel's Riverview Suite.",
                },
                {
                    "trigger_id": "trg_s3_lemaire_notarial_recusal_lock",
                    "status": "active_latent",
                    "targets": ["npc_olivier_lemaire", "npc_henri_delacroix", "npc_helena"],
                    "interaction_or_collision": "14.5h / 48.0h elapsed; Helena now knows the exact Exception Two release phrase for Friday morning.",
                },
            ],
            "who_knows_what": {
                "npc_celeste": {
                    "knows": [
                        "Rochefort Maritime holds a 4% silent tariff share in Henri Delacroix's 1919 Gulf bonds per Whitaker Archive Schedule 4-12",
                        "Sebastian Rochefort booked River Street Hotel's Riverview Suite in Savannah for Friday afternoon",
                    ],
                    "falsely_believes": ["Mathilde von Sternberg will immediately abandon Rochefort once the 1919 rider is verified"],
                    "hides": ["Keen parliamentary relish using her censured back-bench floor vote to corner Alois Gruber"],
                    "must_not_know": ["That Sternberg will later propose Emergency Dual-Chair Parity rather than handing Savannah unchecked Vienna subpoena power"],
                },
                "npc_raymond_cleary": {
                    "knows": [
                        "An Antwerp diplomatic courier pass booked River Street Hotel's Riverview Suite (Hofmann's old suite) for Friday afternoon",
                        "Bull Street and Bay Street remain bolted tight and completely uncompelled",
                    ],
                    "falsely_believes": ["Rochefort is purely a wealthy Belgian maritime arbitrator coming to audit port tariffs"],
                    "hides": ["Quiet pride that his River Street bell-captain network still watches Savannah's back freely"],
                    "must_not_know": ["That Rochefort is a 290-year-old Old-World immortal"],
                },
                "npc_margot_beauchamp": {
                    "knows": [
                        "Savannah Customhouse Schedule 4-12 ties Rochefort Maritime of Antwerp to 4% silent brokerage on Delacroix's 1919 Mississippi slips",
                    ],
                    "falsely_believes": ["Clean Georgia archival scans will settle the diplomatic tariff conflict cleanly"],
                    "hides": ["Warm delight partnering with Lukas Steiner in her newly restored conservation lab"],
                    "must_not_know": ["Anything supernatural about Vienna, Geneva, or New Orleans"],
                },
            },
            "cause_and_effect": "Uncompelled Margot Beauchamp, Lukas Steiner, and Raymond Cleary uncover Rochefort's 4% Gulf tariff share and his Friday Savannah booking -> Because Celeste can call a Geneva parliamentary floor verification despite her censure -> Helena and Katarina prepare to plant a formal Reciprocity Conflict-of-Interest Veto at 12:30 PM CST.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Complain bitterly about being powerless under her two-year Geneva censure.",
                    "original_chosen_reaction": "Turn her censured parliamentary back-bench seat into a razor-sharp procedural weapon, using floor seconds and statute citations with aristocratic relish.",
                    "new_light_reframe": "Honors Season 2's permanent two-year censure cost while making Celeste even more fascinating as a political operator.",
                    "voice_fingerprint_check": "Dry, alpine, razor-witted Geneva parliamentarian.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Marcel, Raymond, Margot, and Lukas hold Savannah's front line completely free and uncompelled grounds her more deeply than any safe house ever did.",
                    "whole_life_pressure": "Three hours and twenty minutes to draft clean reciprocity language before Gruber and Rochefort join Geneva's line at 12:30 PM CST.",
                    "sensory_perceptions": {
                        "sight": "Helena's handwritten Exception Two card resting beside Marcel's gleaming German-silver dividers.",
                        "hearing": "Four familiar Savannah voices trading warm, sharp updates across the speaker.",
                        "touch_and_kinesthetics": "Mild Gulf warmth through open French shutters easing her healed ribs.",
                        "smell": "Fresh chicory coffee and sweet olive drifting up from Royal Street.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Hearing Raymond Cleary dread her name on Bay Street in Beat 18, contrasted with him volunteering hotel intelligence freely today."],
                    "emotions": {
                        "surface_emotion": "crisp_tactical_command",
                        "hidden_underlying_emotion": "deep_quiet_warmth_for_the_free_circle_holding_savannah_behind_them",
                    },
                    "needs": ["Plant trg_s3_atlantic_commissioner_reciprocity_veto cleanly on open record at 12:30 PM CST"],
                    "intentions": "Await player move advancing to 12:30 PM CST's three-continent Geneva-Vienna-Savannah session.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Learning Katarina already wrote down Exception Two for Lemaire without being asked strengthens her trust in their equal partnership.",
                    "whole_life_pressure": "Drafting Savannah's first official Eighth-Peer diplomatic motion before 12:30 PM CST.",
                    "sensory_perceptions": {
                        "sight": "Clarisse Bouchard's 1790 brass seal catching morning light beside the brass speaker.",
                        "hearing": "Celeste's crisp Geneva coaching over the transatlantic hum.",
                        "touch_and_kinesthetics": "Fountain pen steady in her right hand.",
                        "smell": "Lemon vervain and fresh linen paper.",
                        "taste": "Herbal tea.",
                    },
                    "triggered_memories": ["Standing beside Katarina in Beat 115 countering Mathilde von Sternberg's audit demand with reciprocal parity."],
                    "emotions": {
                        "surface_emotion": "poised_sovereign_focus",
                        "hidden_underlying_emotion": "quiet_exhilaration_governing_openly_against_european_giants",
                    },
                    "needs": ["Anchor Savannah's Reciprocity Veto onto Geneva's ballot at 12:30 PM CST without giving Gruber an easy technical loophole"],
                    "intentions": "Draft the exact Geneva Article Six motion with Katarina and Gabriel before noon.",
                    "internal_monologue": "Rochefort booked Hofmann's old suite on River Street because he thinks Friday morning in New Orleans hands him Savannah on a silver tray. At twelve-thirty we put him on sworn record in front of Mathilde von Sternberg.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Sebastian Rochefort booked River Street Hotel puts his protective instinct on crisp alert for Savannah's mortal circle.",
                    "whole_life_pressure": "Must make sure Beatrice Moreau keeps Marcel, Margot, and Lukas well inside Savannah's consecrated sanctuary rules once Rochefort lands Friday.",
                    "sensory_perceptions": {
                        "sight": "Wet wrought-iron balcony railing just outside the parlor shutters.",
                        "hearing": "Marcel's dry Bay Street drawl confirming his shoulder barely aches anymore.",
                        "touch_and_kinesthetics": "Warm porcelain mug in his palm.",
                        "smell": "Roasted chicory and damp magnolia leaves.",
                        "taste": "Bitter Creole coffee.",
                    },
                    "triggered_memories": ["Standing watch over Beatrice's courtroom safe while Katarina and Helena fought in Vienna."],
                    "emotions": {
                        "surface_emotion": "steady_watchful_clarity",
                        "hidden_underlying_emotion": "fierce_determination_to_clear_both_new_orleans_and_his_austrian_bar_cleanly",
                    },
                    "needs": ["Back Helena and Katarina on the 12:30 PM CST three-continent wire"],
                    "intentions": "Listen closely to Sebastian Rochefort's exact phrasing at 12:30 PM CST.",
                    "internal_monologue": "Rochefort is flying straight to Beatrice's porch because Alois Gruber expects Delacroix to win Friday morning. Good. Let him spend the price of an Antwerp charter to walk straight into Margot's Schedule Four-Twelve.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henri_delacroix",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Smooth Creole confidence preparing Friday morning's Royal Street vault opening, wholly unaware Olivier Lemaire now carries a live contradictory-inventory rule.",
                    "whole_life_pressure": "Confirming parish bailiff escort for 9:30 AM Friday at Maître Broussard's archive and checking the inner cedar deposit box's parish registry number.",
                    "sensory_perceptions": {
                        "sight": "His private copy of Clarisse Bouchard's 1919 inner cedar box key resting beside Katarina's wet-ink Silence Covenant.",
                        "hearing": "Rain easing across Chartres Street slate roofs.",
                        "touch_and_kinesthetics": "Heavy gold signet cool on his finger.",
                        "smell": "Cedar wood and dry bourbon.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Sealing the inner cedar deposit box beside Clarisse Bouchard's Louisiana branch in 1919."],
                    "emotions": {
                        "surface_emotion": "unhurried_patrician_assurance",
                        "hidden_underlying_emotion": "guarded_alertness_preparing_his_backup_play_in_case_provisional_sequestration_stalls",
                    },
                    "needs": ["Win Friday's 9:30 AM sequestration motion or unveil the 1919 Third Co-Executor inside the inner cedar box"],
                    "intentions": "Dispatch a discreet courier to the Garden District reminding Clarisse Bouchard's living Louisiana collateral heir to stand ready by Friday dusk.",
                    "internal_monologue": "Should Katarina somehow block Provisional Sequestration on Friday morning, I still hold the trump card neither Savannah nor Vienna has read yet: the Third Co-Executor sitting right here in Orleans Parish.",
                    "offscreen_activity": "In New Orleans, Henri Delacroix dispatches a sealed courier note to Clarisse Bouchard's living Louisiana collateral line in the Garden District, alerting the Third Co-Executor to stand ready by Friday dusk if Friday morning's sequestration stalls.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_136_script},
        "player_handoff": {
            "active_dilemma": "Margot Beauchamp and Lukas Steiner verified Rochefort Maritime's 4% silent tariff share in Delacroix's 1919 Gulf bonds, while Raymond discovered Rochefort booked Dietrich Hofmann's old Savannah suite for Friday afternoon.",
            "prompt": "Advancing three hours and twenty minutes to Thursday midday at 12:30 PM CST (1:30 PM EST / 7:30 PM CET) as Grafin Mathilde von Sternberg, Director Alois Gruber, Antwerp nominee Sebastian Rochefort, Magistrate Beatrice Moreau, and censured Geneva observer Celeste de Montclair convene live on the three-continent wire, how do you and Helena lock your second Season 3 conditional rule onto open diplomatic record?",
        },
    }

    return [
        (move_133, beat_133),
        (move_134, beat_134),
        (move_135, beat_135),
        (move_136, beat_136),
    ]


def _build_beats_137_to_140() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 137-140: Planting trg_s3_atlantic_commissioner_reciprocity_veto on the
    three-continent Geneva-Savannah-New Orleans wire against Gruber and Sebastian Rochefort;
    an earned consensual French Quarter iron-magnolia night fading into Friday morning's
    warning; opening parish wax inside Maître Simone Broussard's Royal Street vault; and
    the live multi-trigger collision as trg_s3_lemaire_notarial_recusal_lock fires to expose
    Rochefort's 1919 Antwerp signature before Delacroix trips Exception 1 with Katarina's
    original 1919 Bourbon Street Silence Covenant."""

    # =========================================================================
    # BEAT 137: Three-Continent Wire - The Reciprocity Veto (Trigger #2 Planted!)
    # =========================================================================
    move_137 = (
        "Advancing three hours and twenty minutes to Thursday midday at 12:30 PM CST (1:30 PM EST / "
        "7:30 PM CET) inside our sunlit Royal Street hotel parlor beside Sovereign Eighth Peer Helena "
        "and Gabriel, I open the encrypted three-continent diplomatic speaker straight to Magistrate "
        "Beatrice Moreau in Savannah, censured parliamentary observer Celeste and Grafin Mathilde von "
        "Sternberg in Europe, and Director Alois Gruber flanking his Antwerp nominee Sebastian "
        "Rochefort. Standing openly under my true legal name beside Helena as she invokes Savannah's "
        "Beat 115 reciprocal parity clause, I co-enter trg_s3_atlantic_commissioner_reciprocity_veto "
        "onto open Geneva record requiring every Biennial Audit nominee to file a sworn Gulf Conflict-"
        "of-Interest Disclosure prior to Saturday Dec 19 or forfeit the chair's subpoena gavel to "
        "Savannah and House Sternberg, and listen calmly as Gruber and Rochefort lay down their counter-claw."
    )

    beat_137_script = (
        "INT. ROYAL STREET HOTEL PARLOR - NEW ORLEANS - MIDDAY (THURSDAY, DEC 17, 2026 - 12:30 PM CST / 1:30 PM EST / 7:30 PM CET)\n\n"
        "The emerald diplomatic lamp burns steady beside Helena's sapphire brooch and Margot's Schedule "
        "4-12 fax. Helena reads Savannah's formal Geneva Article Six Reciprocity Veto crisp into the "
        "brass microphone as Celeste's alpine voice seconds it instantly across Lake Geneva. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s3_atlantic_commissioner_reciprocity_veto",
            75,
            {
                "name": "Atlantic Commissioner Gulf Conflict-of-Interest Reciprocity Veto",
                "activation_status": "active",
                "condition": "Any commissioner nominated to chair Savannah's First Biennial Reciprocal Atlantic Charter Audit (including Gruber's Antwerp nominee Sebastian Rochefort) must execute a sworn Gulf Conflict-of-Interest Disclosure on Geneva's parliamentary floor before Saturday Dec 19, 2026 (14:40 UTC) certifying zero beneficial holdings in Gulf maritime trusts or New Orleans Quarter Syndicate tariffs; failure or proven undisclosed Gulf equity automatically disqualifies the nominee and transfers the chair's subpoena gavel to Savannah's Eighth Seat and House Sternberg to inspect Haus Bruckner's 1790-1919 Atlantic books.",
                "exceptions": [
                    "Exception 1: If Orleans Parish Probate Court enters a formal default or Provisional Sequestration order encumbering Clarisse Bouchard's 1919 Gulf trust prior to Dec 19 (14:40 UTC), Savannah's Eighth Seat loses unencumbered Gulf arbiter standing, suspending the Reciprocity Veto and seating Rochefort automatically.",
                    "Exception 2: Censured parliamentary observer Celeste de Montclair holds formal Geneva floor standing to call a live verification vote on any nominee's disclosed or exposed Gulf shipping equity despite her two-year unilateral enforcement censure.",
                ],
                "hard_invariants": [
                    "Helena's ratified 1790 Bull Street and Bay Street Sanctuary Patent remains permanently inviolate",
                    "Gabriel's Season 1 Beat 23 Austrian customs bar remains logged until the First Biennial Audit clears",
                ],
                "intensity_driver": "44_hour_transatlantic_conflict_veto_colliding_with_friday_nola_probate",
                "cooldown_or_timer_hours": 44.17,
            },
            "Helena, Katarina, Beatrice, and Celeste formally entered trg_s3_atlantic_commissioner_reciprocity_veto onto open Geneva record while Alois Gruber attached Exception 1 tying Savannah's standing to Friday's New Orleans vault",
            trigger_id="trg_s3_atlantic_commissioner_reciprocity_veto",
            targets=["npc_sebastian_rochefort", "npc_alois_gruber", "npc_mathilde_sternberg", "npc_helena", "pc_katarina"],
        )
        + "\n\nHELENA\n"
        "Entered under Savannah's ratified Reciprocal Biennial Parity Charter, Grafin von Sternberg: "
        "before Saturday's nine-forty Eastern ballot, any nominee seeking to audit Magnolia Vault "
        "must swear zero beneficial equity in Gulf maritime trusts or New Orleans Quarter Syndicate "
        "tariffs. Concealed equity disqualifies the nominee and hands Savannah and House Sternberg "
        "joint subpoena authority over Haus Bruckner's 1790 through 1919 Atlantic books.\n\n"
        "CELESTE (V.O.)\n"
        "Seconded on Geneva's parliamentary floor under Article Six. My two-year censure bars private "
        "warrants, Alois, not calling roll on a conflict-of-interest oath. Record my floor verification "
        "clause right beneath Helena's seal.\n\n"
        "STERNBERG (V.O.)\n"
        "Clean statutory symmetry, Fraulein Bouchard. House Sternberg countersigns. If Monsieur "
        "Rochefort holds spotless books as Vienna promised, signing a two-line Gulf disclosure costs "
        "him nothing.\n\n"
        "Not a tremor breaks Director Alois Gruber's winter cadence across Vienna's wire; beside him "
        "in Antwerp, Sebastian Rochefort's silky Flemish-Austrian baritone chimes in with polite, "
        "razor-edged amusement. "
        + sc(
            "M",
            "person_or_agent",
            "npc_sebastian_rochefort",
            50,
            {
                "emotional": "calculating_atlantic_ambition -> silky_patronizing_confidence",
                "knowledge_gained": "savannah_entered_reciprocity_veto_and_gruber_locked_exception_1_onto_fridays_orleans_parish_ruling",
            },
            "Sebastian Rochefort accepted the Reciprocity Veto gladly once Gruber attached Exception 1 tying Savannah's standing to Friday's New Orleans probate ruling",
        )
        + "\n\nGRUBER (V.O.)\n"
        "Haus Bruckner accepts your Reciprocity Veto gladly, Mathilde, with one standard reciprocal "
        "safeguard entered as Exception One: should Orleans Parish Probate Court enter default or "
        "Provisional Sequestration against Clarisse Bouchard's Gulf trust prior to Saturday's bell, "
        "Savannah ceases to sit as an unencumbered Gulf peer, suspending the veto and confirming "
        "Monsieur Rochefort immediately. Equal standards cut both ways.\n\n"
        "ROCHEFORT (V.O.)\n"
        "Such enthusiastic colonial governance, Mademoiselle Bouchard; Antwerp truly applauds your "
        "energy. I will sign your charming Gulf oath Saturday morning in person right inside "
        "Magistrate Moreau's Savannah chambers. My private flight lifts from Brussels tonight, so "
        "do keep a pot of that famous Georgia tea warm for me once New Orleans finishes its morning "
        "business tomorrow.\n\n"
        "BEATRICE (V.O.)\n"
        "You heard both hammers lock onto the exact same anvil, Katarina and Helena. Forty-four "
        "hours until Saturday's ballot, twenty-one hours until nine-thirty tomorrow morning in "
        "Maître Simone Broussard's vault. Beat Delacroix's Provisional Sequestration AND pull "
        "authenticated Antwerp ink off Royal Street, and Rochefort walks straight into my courtroom "
        "into his own trap."
    )

    beat_137 = {
        "turn_metadata": {
            "beat_id": 137,
            "scene_title": "The Reciprocity Veto",
            "location_id": "nola_french_quarter_parlor",
            "in_world_timestamp": "2026-12-17T18:30:00Z",
            "in_world_day_label": "Thursday, Dec 17, 2026 - 12:30 PM CST / 1:30 PM EST / 7:30 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 20 minutes",
            "calendar_check": "Advances monotonically +3h 20m from Beat 136 (15:10 -> 18:30 UTC, Thursday Dec 17, 2026 = 12:30 PM CST New Orleans). 44h 10m remain to Dec 19 14:40 UTC Atlantic commissioner deadline.",
            "why_cut_here": "Plants Season 3's second new intricate conditional trigger (trg_s3_atlantic_commissioner_reciprocity_veto), gives Sebastian Rochefort his first live spoken scene full of silky Flemish-Austrian arrogance, and mechanically welds Friday morning's New Orleans vault directly to Saturday morning's Atlantic audit ballot via Gruber's Exception 1.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah and Celeste want to trap Rochefort's concealed 4% Gulf stake under sworn oath; Gruber and Rochefort want Exception 1 to convert Friday's New Orleans sequestration into an instant Savannah disqualification.",
                    "what_if_they_fail": "If Delacroix wins Provisional Sequestration Friday at 9:30 AM CST, Exception 1 fires immediately, seating Rochefort uncontested Saturday morning.",
                    "why_now": "44 hours and 10 minutes remain to Saturday's ballot and Rochefort boards his flight to Savannah tonight.",
                },
                "value_charge_flip": "diplomatic_veto: clean_savannah_trap -> double_edged_crucible_bound_to_friday_vault",
                "active_opposition_and_clock": "trg_s3_atlantic_commissioner_reciprocity_veto (44h 10m to Sat Dec 19 14:40 UTC); trg_s3_nola_1919_bouchard_probate_dock (21h to Fri Dec 18 9:30 AM CST); trg_s3_lemaire_notarial_recusal_lock (17.83h / 48.0h).",
                "someone_behaves_badly": "Sebastian Rochefort patronizes Helena's 'enthusiastic colonial governance' live on a three-continent wire while brazenly announcing he is flying straight into Beatrice Moreau's Savannah chambers before Friday's New Orleans ruling even lands.",
            },
            "core_problem": "IS: All four Season 3 triggers are now locked into one razor-tight 21-hour fuse culminating inside Maître Simone Broussard's Royal Street vault at 9:30 AM Friday; SHOULD: Katarina, Helena, and Gabriel must beat Delacroix on clean Louisiana civil law without touching Maître Broussard's mind.",
            "pressure_and_dilemma": "Everything on both continents now pivots on Friday morning's 9:30 AM Royal Street vault opening: lose sequestration and Rochefort wins Savannah; expose the 1919 Antwerp rider and keep Broussard uncompelled and Rochefort walks straight into disqualification.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Now legally wired into trg_s3_atlantic_commissioner_reciprocity_veto via Gruber's Exception 1.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "44h 10m to Saturday Dec 19 preliminary commissioner deadline; Rochefort flies to Savannah tonight.",
                },
                {
                    "trigger_id": "trg_s3_lemaire_notarial_recusal_lock",
                    "status": "active_latent",
                    "targets": ["npc_olivier_lemaire", "npc_henri_delacroix", "npc_helena"],
                    "interaction_or_collision": "17.83h / 48.0h elapsed; armed to force the hidden 1919 Antwerp-Syndicate Collateral Rider into open daylight tomorrow at 9:30 AM CST.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_commissioner_reciprocity_veto",
                    "status": "active_latent",
                    "targets": ["npc_sebastian_rochefort", "npc_alois_gruber", "npc_mathilde_sternberg", "npc_helena", "pc_katarina"],
                    "interaction_or_collision": "Newly entered onto open Geneva-Savannah record with Gruber's Exception 1 and Celeste's Exception 2.",
                },
            ],
            "who_knows_what": {
                "npc_alois_gruber": {
                    "knows": [
                        "Helena and Celeste locked a Gulf Conflict-of-Interest Veto onto Saturday's ballot",
                        "His Exception 1 ties Savannah's veto directly to whether Delacroix wins Provisional Sequestration Friday morning",
                    ],
                    "falsely_believes": ["Delacroix and Lemaire will easily secure Provisional Sequestration Friday at 9:30 AM CST using Katarina's 1919 Silence Covenant"],
                    "hides": ["Cold grandmaster amusement letting Rochefort draw Savannah's fire"],
                    "must_not_know": ["That Olivier Lemaire carries trg_s3_lemaire_notarial_recusal_lock ready to broadcast Rochefort's wet-ink 1919 Antwerp signature straight to Beatrice Moreau"],
                },
                "npc_sebastian_rochefort": {
                    "knows": [
                        "He flies from Brussels to Savannah tonight to sit on Beatrice Moreau's doorstep Friday afternoon",
                        "If Delacroix wins sequestration Friday morning, he assumes the 90-day Atlantic audit chair automatically Saturday",
                    ],
                    "falsely_believes": ["Nobody outside Delacroix's sealed carton holds his wet-ink 1919 Antwerp tariff signature"],
                    "hides": ["Genuine disdain for colonial upstarts lecturing European maritime jurists"],
                    "must_not_know": ["That uncompelled Margot Beauchamp and Lukas Steiner already matched his R-M-19 cipher in Savannah Customhouse Schedule 4-12"],
                },
                "npc_mathilde_sternberg": {
                    "knows": [
                        "Both Savannah's Gulf disclosure rule and Gruber's Exception 1 now stand formally ratified on Geneva's docket",
                        "Friday morning's Orleans Parish ruling will decide whether Rochefort faces a sworn floor challenge Saturday",
                    ],
                    "falsely_believes": ["Whichever side wins Friday morning will give House Sternberg a clean, predictable Saturday ballot"],
                    "hides": ["Quiet preparation of a backup Dual-Chair Parity compromise so neither Savannah nor Gruber holds unchecked subpoena power over Vienna"],
                    "must_not_know": ["What third Bouchard co-executor sits hidden inside Maître Broussard's inner cedar box"],
                },
            },
            "cause_and_effect": "Helena, Katarina, and Celeste lock trg_s3_atlantic_commissioner_reciprocity_veto onto Geneva's ballot -> Because Alois Gruber attaches Exception 1 tying Savannah's veto to Orleans Parish Friday morning while Rochefort flies straight to Savannah -> All four Season 3 triggers converge directly on 9:30 AM Friday inside Royal Street Archive.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_sebastian_rochefort",
                    "obvious_cliche_reaction": "Deny any wrongdoing frantically or sound like a generic Bond villain.",
                    "original_chosen_reaction": "Greet Helena's statutory trap with velvety Flemish-Austrian urbanity, casually announcing he is boarding a plane to drink Georgia tea inside Beatrice Moreau's chambers while Delacroix finishes New Orleans.",
                    "new_light_reframe": "Establishes Rochefort as an icy, infuriatingly composed European peer who matches Gruber's polish.",
                    "voice_fingerprint_check": "Velvety, condescending Antwerp maritime jurist.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Alois Gruber and Henri Delacroix interlock their boards across an ocean wakes her sharpest, clearest tactical poise without a shred of old panic.",
                    "whole_life_pressure": "Twenty-one hours until Maître Broussard breaks parish wax; tonight is their first quiet New Orleans evening overlooking iron magnolias in 107 years.",
                    "sensory_perceptions": {
                        "sight": "Emerald speaker light reflecting off Clarisse Bouchard's 1790 brass seal.",
                        "hearing": "Rochefort's smooth Antwerp drawl fading as Beatrice closes the encrypted line.",
                        "touch_and_kinesthetics": "Warm brass desk rim cool beneath her scarred left palm.",
                        "smell": "Rain-damp magnolias and lemon vervain.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing on Vienna's winter marble realizing Clarisse's footnote beat Gruber's Clause Nine on the exact tenth chime."],
                    "emotions": {
                        "surface_emotion": "ice_bright_strategic_calm",
                        "hidden_underlying_emotion": "fierce_quiet_anticipation_for_tonight_on_the_balcony_and_tomorrow_at_nine_thirty",
                    },
                    "needs": ["Keep Helena rested and focused for tomorrow's 9:30 AM Royal Street showdown", "Take one honest, unhurried evening beneath the iron magnolias with Gabriel"],
                    "intentions": "Await player move advancing to Thursday night beneath the French Quarter iron magnolias.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Sebastian Rochefort's 'colonial governance' sneer only sharpens her lowcountry grit; she is not giving Antwerp a single inch of Bull Street or Royal Street.",
                    "whole_life_pressure": "Must review Maître Broussard's 1790 Volume Twelve citations tonight before sleeping early in the adjoining suite.",
                    "sensory_perceptions": {
                        "sight": "Marcel's German-silver dividers gleaming neat beside her vervain thermos.",
                        "hearing": "Gabriel's low dry chuckle as Rochefort signs off.",
                        "touch_and_kinesthetics": "Her sapphire brooch steady at her throat.",
                        "smell": "Vervain herbs and humid cedar.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Smiling across Palais Sternberg's glass table while Mathilde von Sternberg signed reciprocal audit parity."],
                    "emotions": {
                        "surface_emotion": "cool_incisive_resolve",
                        "hidden_underlying_emotion": "sharp_delight_ready_to_wipe_that_antwerp_smile_off_rocheforts_face",
                    },
                    "needs": ["Double-check Exception Two's exact wording for tomorrow morning", "Sleep steady before nine-thirty"],
                    "intentions": "Prepare her conservation folio for Friday morning and give Katarina and Gabriel the balcony tonight.",
                    "internal_monologue": "Enthusiastic colonial governance. Fine, Monsieur Rochefort. Fly all the way from Brussels to Savannah, and tomorrow at nine-thirty we will mail your own wet-ink 1919 tariff signature straight into Beatrice Moreau's lap.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Gruber tie Saturday's ballot directly to tomorrow morning in New Orleans makes his quiet certainty lock in solid.",
                    "whole_life_pressure": "Watching the wet iron balcony outside as Gulf rain begins drifting over Royal Street roofs.",
                    "sensory_perceptions": {
                        "sight": "Raindrops gathering along black wrought-iron magnolia leaves beyond the parlor glass.",
                        "hearing": "Distant streetcar bells rattling along Canal Street.",
                        "touch_and_kinesthetics": "Beat 1 silver pocket watch resting steady in his vest.",
                        "smell": "Humid sweet olive and coffee.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Reading Katarina's 1919 note about meeting under the iron magnolias."],
                    "emotions": {
                        "surface_emotion": "composed_protective_calm",
                        "hidden_underlying_emotion": "deep_unhurried_tenderness_waiting_for_nightfall_on_this_french_quarter_balcony",
                    },
                    "needs": ["Stand beside Katarina under New Orleans's iron magnolias tonight with zero ghosts left between them"],
                    "intentions": "Check the Royal Street parlor doors and meet Katarina on the candlelit iron balcony tonight at 10:45 PM.",
                    "internal_monologue": "Everything hits the iron at nine-thirty tomorrow morning. Tonight, one hundred and seven years after Bourbon Street, Katarina and I finally keep that appointment under the iron magnolias.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henri_delacroix",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Razor Creole calculation receiving Alois Gruber's coded cable confirming Exception 1 is locked onto Friday morning's sequestration motion.",
                    "whole_life_pressure": "Summoning an official Orleans Parish civil bailiff for 8:30 AM sharp tomorrow so his party stands first on Maître Broussard's doorstep.",
                    "sensory_perceptions": {
                        "sight": "Gruber's short Viennese telegram sitting beside Katarina's 1919 wet-ink Silence Covenant.",
                        "hearing": "Evening rain pattering on Pirate's Alley bricks.",
                        "touch_and_kinesthetics": "Crisp vellum under manicured knuckles.",
                        "smell": "Aged bourbon and cedar smoke.",
                        "taste": "Smooth rye.",
                    },
                    "triggered_memories": ["Negotiating Antwerp's silent 4% tariff credit in 1919 while Europe rebuilt after the war."],
                    "emotions": {
                        "surface_emotion": "silk_smooth_certainty",
                        "hidden_underlying_emotion": "quiet_impatience_to_seal_provisional_sequestration_before_ten_tomorrow",
                    },
                    "needs": ["Arrive at Maître Broussard's archive an hour early tomorrow with Lemaire and a parish bailiff"],
                    "intentions": "Meet Olivier Lemaire at 8:15 AM Friday and march straight to Royal Street Archive ahead of Savannah.",
                    "internal_monologue": "Alois locked Exception One into Geneva's ledger. One clean Provisional Sequestration stamp from Maître Broussard tomorrow at nine-thirty, and both New Orleans and Savannah fall before noon.",
                    "offscreen_activity": "Receiving Gruber's coded confirmation, Henri Delacroix schedules an official parish bailiff for 8:30 AM Friday to arrive an hour early at Maître Simone Broussard's Royal Street vault alongside Olivier Lemaire.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_137_script},
        "player_handoff": {
            "active_dilemma": "All four Season 3 triggers are now locked into a 21-hour fuse converging at 9:30 AM Friday inside Maître Broussard's Royal Street vault while Sebastian Rochefort flies straight to Savannah.",
            "prompt": "Advancing ten hours and fifteen minutes to Thursday night at 10:45 PM CST on your rain-scented Royal Street iron balcony overlooking dark wet magnolias beside Gabriel, 107 years after the Beat 10 letter, how do you claim this unguarded night before fading into Friday morning's Royal Street warning?",
        },
    }

    # =========================================================================
    # BEAT 138: French Quarter Iron Balcony - Under the Iron Magnolias (Adult Intimacy #2)
    # =========================================================================
    move_138 = (
        "Advancing ten hours and fifteen minutes to Thursday night at 10:45 PM CST while Helena "
        "sleeps soundly in the adjoining suite behind bolted shutters, I step through tall French "
        "doors onto our rain-scented Royal Street iron balcony overlooking dark wet magnolia leaves "
        "with Gabriel. Setting his Beat 1 silver pocket watch gently beside the unburned 1919 New "
        "Orleans letter on the damp iron rail, I turn cleanly into his arms without a single escape "
        "boat waiting on the Mississippi, guiding his warm hands beneath my silk collar as slow "
        "kisses trace jaw, throat, collarbone, and parted lips in humid candlelit closeness and "
        "unmasked parity, before fading cleanly to black straight into Friday morning at 7:40 AM "
        "CST over hot chicory coffee and powdered beignets as Maître Simone Broussard's runner "
        "raps sharply on our parlor door."
    )

    beat_138_script = (
        "EXT. ROYAL STREET HOTEL IRON BALCONY - FRENCH QUARTER, NEW ORLEANS - NIGHT (THURSDAY, DEC 17, 2026 - 10:45 PM CST)\n\n"
        "Gulf rain hushes over wet magnolia leaves beside Gabriel's Beat 1 silver pocket watch and "
        "the unburned 1919 letter as Gabriel draws Katarina close against unbuttoned linen. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "location": "nola_french_quarter_parlor",
                "emotional": "fiercely_tender_unmasked_parity -> deeply_fulfilled_new_orleans_devotion",
            },
            "Gabriel finally kept the October 1919 iron-magnolia promise beside Katarina in unguarded candlelit closeness",
        )
        + "\n\nGABRIEL\n"
        "Read the ironwork beneath our elbows, Katarina. One hundred and seven years late, rain "
        "on magnolia leaves, zero port-authority sirens on Bourbon Street, and nobody sliding a "
        "farewell note under a locked door tonight.\n"
        "Stay right here in my reach while the candle burns low. Let my lips move unhurried down "
        "the warm line of your jaw and throat, lingering slow across your collarbone while my "
        "palms slide warm along your waist and silk shoulders. Easy against those newly healed "
        "ribs, love. Feel how quiet your breath stays against my mouth when every mask is gone and "
        "every promise is finally kept.\n\n"
        "Warm hands caress softly along neck, spine, and hips in humid golden lamplight as slow, "
        "unguarded kisses deepen beneath rain-softened magnolias. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "nola_french_quarter_parlor",
                "emotional": "deeply_anchored_unshielded_parity_after_1919_truth -> radiant_centered_resolve_for_friday_vault",
            },
            "Katarina redeemed 1919's unfinished promise beneath French Quarter iron magnolias in full adult power parity",
        )
        + "\n\nGABRIEL\n"
        "Nine-thirty tomorrow belongs to Royal Street and Antwerp. Tonight belongs strictly to the "
        "two of us right here in the warmth, breathing easy together until rain clears off the iron.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. ROYAL STREET HOTEL PARLOR - MORNING (FRIDAY, DEC 18, 2026 - 7:40 AM CST)\n\n"
        "Friday sun warms chicory mugs and beignets as Helena steps in holding a cream envelope.\n\n"
        "HELENA\n"
        "Morning, you two. Eat those beignets fast and grab your coats, because Maître Simone "
        "Broussard's clerk just ran over from Royal Street looking thoroughly steamed. Henri "
        "Delacroix did not wait for nine-thirty: he showed up on her sidewalk ten minutes ago with "
        "Olivier Lemaire and a uniformed Orleans Parish civil bailiff demanding early seating inside "
        "her vault! Broussard kept the wax door bolted, though she wants us on her marble rug "
        "sharp before Delacroix tries bullying her clerk twice.\n\n"
        "GABRIEL\n"
        "An hour early with a parish bailiff hoping to rattle Broussard before Savannah even walks "
        "through the glass. Good thing we already gave Helena Exception Two on paper and kept "
        "Clarisse's brass seal dry. One hour and fifty minutes to nine-thirty, Katarina; let us "
        "go walk straight into Royal Street Archive under our own names."
    )

    beat_138 = {
        "turn_metadata": {
            "beat_id": 138,
            "scene_title": "Under the Iron Magnolias",
            "location_id": "nola_french_quarter_parlor",
            "in_world_timestamp": "2026-12-18T13:40:00Z",
            "in_world_day_label": "Friday, Dec 18, 2026 - 7:40 AM CST",
        },
        "author_simulation": {
            "time_step_duration": "19 hours 10 minutes",
            "calendar_check": "Advances monotonically across Thursday night 10:45 PM CST iron-balcony intimacy and crisp HBO fade-to-black into Friday morning Dec 18, 2026 13:40 UTC (7:40 AM CST). 1h 50m remain to Royal Street vault opening; 25h remain to Sat Dec 19 Atlantic commissioner deadline.",
            "why_cut_here": "Delivers Chunk 11's second earned consensual adult soft-erotic sequence (50% non-graphic sensual prose / 50% crisp fade-to-black) paying off Beat 10's 1919 'iron magnolias' letter directly in New Orleans before cutting hard into Friday morning's urgent bailiff ambush warning.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel redeem 1919's unfinished promise in unguarded intimacy before waking to Delacroix's early bailiff play at Maître Broussard's doorstep.",
                    "what_if_they_fail": "Arriving late or rattled lets Delacroix frame Friday morning's sequestration hearing on his terms.",
                    "why_now": "Delacroix already arrived an hour early at Royal Street Archive with a parish bailiff and Olivier Lemaire.",
                },
                "value_charge_flip": "morning_calm: candlelit_1919_redemption -> immediate_friday_vault_mobilization",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (1h 50m to 9:30 AM CST vault opening); trg_s3_atlantic_eighth_seat_governance_audit (25h to Sat Dec 19); trg_s3_lemaire_notarial_recusal_lock (37h / 48h); trg_s3_atlantic_commissioner_reciprocity_veto (25h).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Henri Delacroix brought a uniformed parish bailiff early to intimidate Royal Street Archive before 9:30 AM; SHOULD: Katarina, Helena, and Gabriel must enter completely composed, keep Maître Broussard 100% uncompelled, and survive the imminent multi-trigger collision cleanly.",
            "pressure_and_dilemma": "Everything on both continents now comes down to ninety minutes inside Maître Simone Broussard's vault.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "1h 50m to Royal Street vault opening; Delacroix arrived early with a parish bailiff.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "25h remaining to Saturday Dec 19 preliminary commissioner deadline.",
                },
                {
                    "trigger_id": "trg_s3_lemaire_notarial_recusal_lock",
                    "status": "active_latent",
                    "targets": ["npc_olivier_lemaire", "npc_henri_delacroix", "npc_helena"],
                    "interaction_or_collision": "37.0h / 48.0h elapsed; Lemaire is already on Royal Street poised for 9:30 AM.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_commissioner_reciprocity_veto",
                    "status": "active_latent",
                    "targets": ["npc_sebastian_rochefort", "npc_alois_gruber", "npc_mathilde_sternberg", "npc_helena", "pc_katarina"],
                    "interaction_or_collision": "25h remaining; Rochefort's transatlantic flight lands in Savannah this afternoon.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "Henri Delacroix arrived early at Royal Street Archive with Olivier Lemaire and a uniformed parish bailiff",
                        "She carries Clarisse's 1790 brass seal, Marcel's German-silver dividers, and Exception Two's exact release phrase",
                    ],
                    "falsely_believes": ["Defeating Provisional Sequestration at 9:30 AM will leave Carton 1919-B cleanly in Savannah's hands"],
                    "hides": ["Fierce cool focus stepping into her first major Louisiana civil-law showdown"],
                    "must_not_know": ["That an inner cedar deposit box inside Carton 1919-B names a living Louisiana Third Co-Executor"],
                },
                "npc_gabriel": {
                    "knows": [
                        "1919's unfinished promise under the iron magnolias is finally closed cleanly between him and Katarina",
                        "Delacroix's early bailiff play is pure courtroom pressure aimed at Maître Broussard",
                    ],
                    "falsely_believes": ["Broussard's clerk warning means Broussard is firmly annoyed at Delacroix already"],
                    "hides": ["Quiet iron steadiness walking into Royal Street Archive beside Katarina and Helena"],
                    "must_not_know": ["What specific legal surprise awaits inside the inner cedar deposit box this afternoon"],
                },
            },
            "cause_and_effect": "Katarina and Gabriel fulfill 1919's iron-magnolia promise in unguarded intimacy -> Because Maître Broussard's clerk alerts them that Delacroix brought a parish bailiff early -> All three move out immediately for Friday's 9:30 AM Royal Street vault opening.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Act embarrassed interrupting a morning couple or panic over the parish bailiff.",
                    "original_chosen_reaction": "Deliver Broussard's clerk warning crisp over warm beignets like a seasoned Savannah sovereign peer ready for battle.",
                    "new_light_reframe": "Maintains brisk HBO morning-after momentum straight from quiet romance into legal combat.",
                    "voice_fingerprint_check": "Brisk, unruffled Georgia craftswoman and Sovereign Eighth Peer.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Fulfilling the 1919 iron-magnolia promise honestly leaves zero guilt or flinch left for Henri Delacroix to exploit inside the vault.",
                    "whole_life_pressure": "Must keep Beatrice Moreau's encrypted handset charged inside her coat pocket so Lemaire's certified transmission reaches Savannah live.",
                    "sensory_perceptions": {
                        "sight": "Powdered sugar dusting warm beignets beside Helena's cream clerk envelope.",
                        "hearing": "Royal Street shop shutters clattering open across morning cobbles.",
                        "touch_and_kinesthetics": "Freshly healed Beat 119 ribs steady beneath dark wool.",
                        "smell": "Fried dough, black chicory, and wet cypress.",
                        "taste": "Rich black coffee.",
                    },
                    "triggered_memories": ["Waking beside Gabriel in Beat 33 before Monday's River Street Exchange showdown."],
                    "emotions": {
                        "surface_emotion": "serene_razor_readiness",
                        "hidden_underlying_emotion": "deep_centered_certainty_that_1919_no_longer_owns_her",
                    },
                    "needs": ["Enter Royal Street Archive cleanly at 9:30 AM CST", "Trigger Lemaire's contradictory inventory cleanly and keep Maître Broussard uncompelled"],
                    "intentions": "Await player move advancing to 9:30 AM CST inside Maître Simone Broussard's Royal Street vault.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Carrying last night's quiet iron-magnolia memory into Royal Street Archive strips every drop of 1919 bitterness out of his posture.",
                    "whole_life_pressure": "Watching the parish bailiff's badge and Delacroix's hands the moment they cross Broussard's door.",
                    "sensory_perceptions": {
                        "sight": "His closed Beat 1 silver pocket watch glinting crisp on the parlor table before he slips it into his vest.",
                        "hearing": "Helena snapping her leather satchel buckles tight.",
                        "touch_and_kinesthetics": "Warm linen sleeve against his wrist.",
                        "smell": "Chicory coffee and damp French Quarter air.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Pouring neat rye gladly on Forsyth balcony in Beat 128."],
                    "emotions": {
                        "surface_emotion": "calm_watchful_poise",
                        "hidden_underlying_emotion": "deep_settled_devotion_standing_beside_katarina_in_new_orleans_daylight",
                    },
                    "needs": ["Guard Helena and Katarina inside the notarial vault while letting Louisiana civil law crush Delacroix"],
                    "intentions": "Walk straight down Royal Street to Maître Simone Broussard's vault.",
                    "internal_monologue": "Delacroix brought a parish bailiff an hour early because he knows his neat buyout failed. Let him try intimidating Simone Broussard.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone_broussard",
                    "entity_type": "human",
                    "unconscious_effects": "Thorough Creole notarial irritation at Henri Delacroix parking a uniformed bailiff on her Royal Street mahogany rug forty minutes before docket hour.",
                    "whole_life_pressure": "Refusing to let a wealthy Chartres Street syndicate turn her century-old parish archive into private theater.",
                    "sensory_perceptions": {
                        "sight": "The intact crimson parish wax seal on Succession Carton 1919-B resting squarely beneath her marble lamp.",
                        "hearing": "Henri Delacroix tapping his silver cane softly against her outer waiting-room rail.",
                        "touch_and_kinesthetics": "Heavy wooden Orleans Parish notarial seal solid beside her blotter.",
                        "smell": "Aged rag linen, wax, and strong chicory.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Swearing her Orleans Parish notary commission oath thirty years ago never to bend a seal for money."],
                    "emotions": {
                        "surface_emotion": "crisp_ice_proper_dignity",
                        "hidden_underlying_emotion": "fierce_quiet_determination_to_read_every_line_of_1919_b_strictly_by_the_code",
                    },
                    "needs": ["Keep Carton 1919-B strictly sealed until 9:30 AM sharp when Savannah's Eighth Peer arrives"],
                    "intentions": "Open the vault room doors at 9:30 AM sharp and enforce equal Louisiana Civil Code procedure.",
                    "internal_monologue": "Henri Delacroix brought a bailiff to my parlor at eight-thirty thinking brass buttons make a notary hurry. Not on Royal Street, Monsieur. Not today.",
                    "offscreen_activity": "Inside Royal Street Notarial Archive, uncompelled Maître Simone Broussard holds Succession Carton 1919-B untouched behind her locked oak rail until Savannah arrives at 9:30 AM sharp.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_138_script},
        "player_handoff": {
            "active_dilemma": "Henri Delacroix arrived at Royal Street Archive an hour early with Olivier Lemaire and a parish bailiff to push Provisional Sequestration through before Savannah can expose Antwerp's 1919 rider.",
            "prompt": "Advancing one hour and fifty minutes to Friday morning at 9:30 AM CST inside Maître Simone Broussard's mahogany Royal Street Notarial Vault as Broussard slices the century-old parish wax off Succession Carton 1919-B in front of both parties, how do you meet Delacroix's Immediate Provisional Sequestration motion?",
        },
    }

    # =========================================================================
    # BEAT 139: Royal Street Notarial Vault - The Wax Seal of Royal Street
    # =========================================================================
    move_139 = (
        "Advancing one hour and fifty minutes to Friday morning at 9:30 AM CST inside Maître Simone "
        "Broussard's mahogany Royal Street Notarial Vault, I take my place openly under my true "
        "legal name beside Sovereign Eighth Peer Helena and Gabriel opposite Henri Delacroix, "
        "Olivier Lemaire, and the silent parish bailiff. Keeping Beatrice Moreau's Savannah wire "
        "quietly armed in my pocket and leaving uncompelled Maître Broussard 100 percent untouched, "
        "I watch Broussard slice the century-old parish wax off Succession Carton 1919-B and hold "
        "Delacroix's cool gaze without blinking as he moves immediately for Provisional Sequestration "
        "to trip Gruber's Exception One in Savannah."
    )

    beat_139_script = (
        "INT. ROYAL STREET NOTARIAL VAULT - NEW ORLEANS - MORNING (FRIDAY, DEC 18, 2026 - 9:30 AM CST)\n\n"
        "High shuttered glass casts cool pearl light over a long veined-marble archive table. "
        "Uncompelled Maître Simone Broussard slices the cracked 1919 Orleans Parish wax cleanly "
        "with a bone knife, lifting out a brittle ribboned Acte de Dépôt beside a locked inner cedar "
        "deposit box while Henri Delacroix rests gloved fingertips calmly atop his silver cane. "
        + sc(
            "W",
            "object",
            "obj_1919_act_of_deposit",
            50,
            {
                "spatial_location": "royal_street_notarial_vault_marble_table",
                "physical_condition": "unsealed_authentic_october_1919_fideicommissum_deposit_paired_with_locked_inner_cedar_box",
                "ownership_possession": "opened_on_open_orleans_parish_record_by_uncompelled_maitre_simone_broussard",
            },
            "Maître Simone Broussard formally broke the century-old parish wax on Succession Carton 1919-B in front of both parties",
        )
        + "\n\nBROUSSARD\n"
        "Nine-thirty sharp, both parties present in person, and kindly tell your parish bailiff to "
        "stand behind my brass rail, Monsieur Delacroix; this is a civil-law notarial inventory, "
        "not a sheriff's auction. Logged onto the permanent minute book: Sovereign Eighth Peer "
        "Helena Bouchard and Katarina Petrova appear under verified legal identity, barring "
        "unilateral partition. Now, Monsieur Delacroix, state your preliminary motion concisely.\n\n"
        "DELACROIX\n"
        "With absolute courtesy, Maître Broussard. Examine the top ribboned page of Clarisse "
        "Bouchard's October 1919 Acte de Dépôt. Madame Petrova pledged Bouchard's Gulf maritime "
        "quarantine slips as co-collateral beneath a hundred-year fideicommissum lock alongside a "
        "Haus Bruckner credit voucher redeemed only two weeks ago in Vienna.\n"
        "Because zero living Bouchard co-heirs signed ratification in 1919, Louisiana Civil Code "
        "Article 1520 classifies the collateral trust as legally encumbered upon unsealing. I move "
        "for Immediate Provisional Sequestration placing all Gulf slips into Quarter Syndicate "
        "receivership pending Christmas succession trial. Olivier, lay our certified sequestration "
        "writ across Maître Broussard's desk right now so Geneva and Savannah receive clean notice "
        "before noon.\n\n"
        "HELENA\n"
        "Wait one second, Maître Broussard! Monsieur Delacroix just conveniently skipped the "
        "second ribboned sheet clipped beneath that deposit act. Ask his senior solicitor why "
        "he wants an emergency sequestration stamped before anybody reads the full 1919 Syndicate "
        "Collateral Rider into your open minute book!\n\n"
        "GABRIEL\n"
        "And notice who gets notified in Savannah if that sequestration stamp hits paper before "
        "tomorrow morning, Maître Broussard: a Belgian maritime arbitrator flying into Georgia "
        "today who happens to hold an undisclosed four-percent financial stake inside Monsieur "
        "Delacroix's Gulf tariff bonds.\n\n"
        "Delacroix's silver cane does not move an inch, his smooth Creole gaze turning straight "
        "onto Olivier Lemaire's raised hand holding the crimson sequestration folder.\n\n"
        "DELACROIX\n"
        "Spare Maître Broussard Georgia gossip, Monsieur Gabriel. Olivier, enter the ex parte "
        "Provisional Sequestration writ onto the marble table immediately. We finish this inventory "
        "in five minutes."
    )

    beat_139 = {
        "turn_metadata": {
            "beat_id": 139,
            "scene_title": "The Wax Seal of Royal Street",
            "location_id": "nola_royal_street_archive",
            "in_world_timestamp": "2026-12-18T15:30:00Z",
            "in_world_day_label": "Friday, Dec 18, 2026 - 9:30 AM CST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 50 minutes",
            "calendar_check": "Advances monotonically +1h 50m from Beat 138 (13:40 -> 15:30 UTC, Friday Dec 18, 2026 = 9:30 AM CST). 23h 10m remain to Sat Dec 19 Atlantic commissioner deadline.",
            "why_cut_here": "Unseals Succession Carton 1919-B on open record (seeding the locked inner cedar deposit box visibly for Beat 143!) and brings Delacroix's Provisional Sequestration order straight down onto Olivier Lemaire's hand, setting up Beat 140's explosive multi-trigger collision.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Henri Delacroix commands Olivier Lemaire to enter an ex parte Provisional Sequestration writ immediately; Katarina and Helena need Lemaire's contradictory-inventory rule to halt the stamp and expose Antwerp's hidden 1919 rider.",
                    "what_if_they_fail": "If Lemaire stamps Provisional Sequestration, Exception 1 of trg_s3_atlantic_commissioner_reciprocity_veto fires automatically, seating Sebastian Rochefort in Savannah.",
                    "why_now": "Delacroix just gave the exact direct command triggering trg_s3_lemaire_notarial_recusal_lock.",
                },
                "value_charge_flip": "vault_hearing: neutral_opening -> five_minutes_from_sequestration_and_atlantic_loss",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (live vault hearing); trg_s3_lemaire_notarial_recusal_lock (imminent firing); trg_s3_atlantic_commissioner_reciprocity_veto (Exception 1 poised to trigger if sequestration passes); trg_s3_atlantic_eighth_seat_governance_audit (23h 10m to Dec 19).",
                "someone_behaves_badly": "Henri Delacroix attempts to steamroll an uncompelled Louisiana notary with a uniformed bailiff and an ex parte five-minute sequestration blitz.",
            },
            "core_problem": "IS: Delacroix ordered Lemaire to slam an ex parte Provisional Sequestration writ onto Broussard's marble desk to trigger Gruber's Exception 1 before noon; SHOULD: Lemaire's own Napoleonic Code pride must halt the writ and expose the hidden 1919 Antwerp rider without compromising Maître Broussard.",
            "pressure_and_dilemma": "Everything rests on whether Lemaire's contradictory-inventory lock fires cleanly before Delacroix reaches into his waistcoat for Katarina's 1919 Silence Covenant.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Carton 1919-B unsealed; Delacroix invokes Louisiana Civil Code Art. 1520 for Immediate Provisional Sequestration.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "23h 10m to Saturday Dec 19 preliminary commissioner deadline.",
                },
                {
                    "trigger_id": "trg_s3_lemaire_notarial_recusal_lock",
                    "status": "firing",
                    "targets": ["npc_olivier_lemaire", "npc_henri_delacroix", "npc_helena"],
                    "interaction_or_collision": "Delacroix's direct order to file an ex parte Provisional Sequestration without full inventory reading triggers Lemaire's rule right now.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_commissioner_reciprocity_veto",
                    "status": "active_latent",
                    "targets": ["npc_sebastian_rochefort", "npc_alois_gruber", "npc_mathilde_sternberg", "npc_helena", "pc_katarina"],
                    "interaction_or_collision": "Exception 1 stands seconds from firing if Delacroix's sequestration motion clears.",
                },
            ],
            "who_knows_what": {
                "npc_simone_broussard": {
                    "knows": [
                        "Carton 1919-B holds the October 1919 Acte de Dépôt plus a separate locked inner cedar deposit box",
                        "Gabriel just accused a Belgian maritime arbitrator of holding an undisclosed 4% share inside Delacroix's Gulf bonds",
                    ],
                    "falsely_believes": ["Olivier Lemaire will dutifully hand her Delacroix's sequestration writ as usual"],
                    "hides": ["Sharp civil-law curiosity wanting to see what lies inside that second clipped rider"],
                    "must_not_know": ["Anything about Katarina's supernatural rule on Olivier Lemaire"],
                },
                "npc_henri_delacroix": {
                    "knows": [
                        "He holds Katarina's original wet-ink October 1919 Silence Covenant tucked inside his ivory waistcoat as backup",
                        "Securing Provisional Sequestration right now triggers Gruber's Exception 1 and seats Sebastian Rochefort in Savannah",
                    ],
                    "falsely_believes": ["Olivier Lemaire will slam the sequestration writ down in five seconds flat"],
                    "hides": ["Smooth satisfaction watching all three Savannah visitors stand silent before Louisiana Article 1520"],
                    "must_not_know": ["That Lemaire is about to rebel on Paris civil-law principle right across the marble desk"],
                },
            },
            "cause_and_effect": "Maître Broussard breaks parish wax on Carton 1919-B and Delacroix orders Olivier Lemaire to execute Immediate Provisional Sequestration -> Because Delacroix bypassed full contradictory inventory -> trg_s3_lemaire_notarial_recusal_lock ignites directly across the marble vault table.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone_broussard",
                    "obvious_cliche_reaction": "Cower before Delacroix's parish bailiff and stamp whatever he demands.",
                    "original_chosen_reaction": "Order the uniformed bailiff crisp behind her brass rail and enforce calm Orleans Parish notarial authority in her own vault.",
                    "new_light_reframe": "Reinforces that uncompelled ordinary professionals have real institutional backbone.",
                    "voice_fingerprint_check": "Commanding, brisk, razor-precise Louisiana civil-law notary.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching the exact second Delacroix triggers her trap without a single innocent mortal touched steadies her pulse to pure stillness.",
                    "whole_life_pressure": "Must watch Delacroix's left waistcoat pocket the instant Lemaire halts; she knows the 1919 Silence Covenant is coming out next.",
                    "sensory_perceptions": {
                        "sight": "The locked inner cedar deposit box resting quietly beside the cracked 1919 wax ribbon.",
                        "hearing": "The crisp rustle of Lemaire's crimson folder pausing mid-air.",
                        "touch_and_kinesthetics": "Warm steel handset inside her coat pocket.",
                        "smell": "Old cedar, sealing wax, and damp Royal Street plaster.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Waiting for Matthias Keller's brass stamp to halt mid-air in Beat 88."],
                    "emotions": {
                        "surface_emotion": "composed_watching_stillness",
                        "hidden_underlying_emotion": "braced_readiness_for_delacroixs_1919_covenant_counterstrike",
                    },
                    "needs": ["Let Lemaire transmit Antwerp's 1919 rider live to Beatrice Moreau", "Prepare Helena to fire Exception Two cleanly the second Delacroix trips Exception One"],
                    "intentions": "Await player move pressing the live collision inside Royal Street Vault.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_olivier_lemaire",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "trg_s3_lemaire_notarial_recusal_lock surges straight through his wounded 1848 Paris Civil Law pride the instant Delacroix barks an order like he is still carrying coffee.",
                    "whole_life_pressure": "Holding both the sequestration writ and the certified 1919 Syndicate Collateral Rider inside his leather folio.",
                    "sensory_perceptions": {
                        "sight": "Delacroix's dismissive flick of the cane across the marble desk.",
                        "hearing": "Helena naming the exact clipped second sheet he himself notarized a century ago.",
                        "touch_and_kinesthetics": "Heavy crimson folder suddenly feeling beneath his Paris training.",
                        "smell": "Aged rag paper and polished mahogany.",
                        "taste": "Sharp chicory.",
                    },
                    "triggered_memories": ["Receiving his Paris civil-law honors in 1848 before swearing to uphold proper contradictory inventory."],
                    "emotions": {
                        "surface_emotion": "stiff_indignant_jurist_pride",
                        "hidden_underlying_emotion": "fierce_refusal_to_stamp_a_sloppy_ex_parte_shortcut_for_a_man_who_calls_him_a_clerk",
                    },
                    "needs": ["Halt Delacroix's five-minute rush and read the full 1919 Syndicate Collateral Rider into Maître Broussard's record"],
                    "intentions": "Withdraw the sequestration stamp and open the 1919 Syndicate Collateral Rider straight onto the marble desk.",
                    "internal_monologue": "Five minutes? An ex parte blitz past Simone Broussard without contradictory inventory or reading the 1919 collateral rider? I did not pass the Paris bar in 1848 to stamp back-alley shortcuts for Henri Delacroix.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Her fingers rest calm on Marcel's German-silver dividers inside her coat, ready for Exception Two.",
                    "whole_life_pressure": "Watching both Lemaire's hands and that mysterious locked inner cedar box beside Broussard's lamp.",
                    "sensory_perceptions": {
                        "sight": "Clarisse Bouchard's crisp 1919 ribboned handwriting gleaming under pearl light.",
                        "hearing": "Broussard's brisk rebuke putting the bailiff back behind the brass rail.",
                        "touch_and_kinesthetics": "Solid brass 1790 seal warm inside her satchel.",
                        "smell": "Old vellum and lemon vervain.",
                        "taste": "Herbal tea.",
                    },
                    "triggered_memories": ["Stepping up to Palais Bruckner's marble table in Beat 108 with Marcel's dividers."],
                    "emotions": {
                        "surface_emotion": "cool_poised_command",
                        "hidden_underlying_emotion": "razor_alertness_watching_lemaires_wrist_freeze_above_the_table",
                    },
                    "needs": ["Let Lemaire expose Antwerp's 1919 signature and keep Broussard strictly uncompelled"],
                    "intentions": "Wait for the exact beat to lay Clarisse's brass seal and Marcel's dividers onto the marble.",
                    "internal_monologue": "Look at Lemaire's wrist stopping dead above the marble. Katarina's trap just bit straight into Henri Delacroix's hand.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Coiled courtroom vigilance inside sunlit Savannah chambers waiting for New Orleans's live wire while keeping an eye on River Street Hotel.",
                    "whole_life_pressure": "Sebastian Rochefort's charter jet touches down at Savannah Airport in four hours.",
                    "sensory_perceptions": {
                        "sight": "Her live encrypted fax printer idling green beside Arthur Pendelton and uncompelled Lukas Steiner.",
                        "hearing": "Savannah harbor bells tolling ten-thirty Eastern.",
                        "touch_and_kinesthetics": "Iron gavel resting cool beside her palm.",
                        "smell": "Fresh oak polish and black tea.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Waiting on stroke ten in Beat 118 beside her steel courtroom safe."],
                    "emotions": {
                        "surface_emotion": "steady_judicial_readiness",
                        "hidden_underlying_emotion": "keen_expectation_waiting_for_authenticated_new_orleans_ink",
                    },
                    "needs": ["Receive certified proof of Rochefort's 1919 Antwerp signature before Rochefort lands in Savannah"],
                    "intentions": "Stand ready beside the encrypted wire to transmit any New Orleans proof straight to Geneva.",
                    "internal_monologue": "Come on, Katarina and Helena. Give me wet-ink Antwerp proof out of Royal Street before Sebastian Rochefort steps off his Brussels plane.",
                    "offscreen_activity": "In Savannah's River Street Exchange chambers, Magistrate Beatrice Moreau keeps her encrypted facsimile and Geneva diplomatic bridge standing hot alongside uncompelled Lukas Steiner and Dr. Margot Beauchamp.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_139_script},
        "player_handoff": {
            "active_dilemma": "Henri Delacroix just commanded Olivier Lemaire to slam an ex parte Provisional Sequestration writ onto Maître Broussard's desk, triggering trg_s3_lemaire_notarial_recusal_lock live across the vault.",
            "prompt": "Eighteen minutes into the hearing at Friday 9:48 AM CST as Olivier Lemaire's wrist freezes mid-air above the marble table, how do you press the live collision to force Antwerp's hidden 1919 rider onto Beatrice Moreau's Savannah wire while bracing for Delacroix's Exception One counterstrike?",
        },
    }

    # =========================================================================
    # BEAT 140: Royal Street Notarial Vault - The Contradictory Inventory Collides
    # =========================================================================
    move_140 = (
        "Holding my ground calmly eighteen minutes into the vault hearing at Friday 9:48 AM CST "
        "without speaking a single word to uncompelled Maître Simone Broussard's mind, I keep my "
        "Beat 59 scarred left palm flat on the marble edge and ask Olivier Lemaire dryly whether "
        "the 1848 Paris Civil Law faculty really stamps five-minute ex parte sequestrations while "
        "hiding a 1919 Syndicate Collateral Rider from the presiding notary. As trg_s3_lemaire_"
        "notarial_recusal_lock fires cleanly, pushing Lemaire to read Sebastian Rochefort's wet-ink "
        "Antwerp signature onto open record and wire a certified duplicate straight to Helena and "
        "Magistrate Beatrice Moreau, I brace without flinching when Henri Delacroix pulls my "
        "original October 1919 Bourbon Street Silence Covenant out of his ivory waistcoat to trip "
        "Exception One directly before Gabriel and Helena."
    )

    beat_140_script = (
        "INT. ROYAL STREET NOTARIAL VAULT - NEW ORLEANS - MORNING (FRIDAY, DEC 18, 2026 - 9:48 AM CST)\n\n"
        "Olivier Lemaire's crimson sequestration folder halts dead two inches above the marble desk. "
        "Slowly, deliberately, he sets the writ aside and unfolds a brittle, wax-stamped 1919 "
        "vellum sheet straight beneath Maître Simone Broussard's north window lamp while tapping "
        "his encrypted courier tablet once toward Savannah. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s3_lemaire_notarial_recusal_lock",
            50,
            {
                "activation_status": "firing",
            },
            "trg_s3_lemaire_notarial_recusal_lock fired live inside Maître Broussard's vault, halting Delacroix's ex parte blitz and wiring Antwerp's 1919 rider to Savannah",
            trigger_id="trg_s3_lemaire_notarial_recusal_lock",
        )
        + sc(
            "W",
            "object",
            "obj_1919_antwerp_syndicate_rider",
            75,
            {
                "spatial_location": "royal_street_notarial_vault_marble_table_and_beatrice_savannah_wire",
                "physical_condition": "authentic_1919_syndicate_collateral_rider_bearing_sebastian_rochefort_wet_ink_4_percent_tariff_signature",
                "ownership_possession": "entered_onto_open_orleans_parish_record_and_transmitted_to_beatrice_moreau",
            },
            "Olivier Lemaire entered the hidden 1919 Syndicate Collateral Rider into open record and transmitted a certified duplicate to Beatrice Moreau exposing Sebastian Rochefort's wet-ink signature",
        )
        + "\n\nLEMAIRE\n"
        "No, Henri! Paris 1848 does not stamp a five-minute ex parte sequestration while burying "
        "a material collateral rider underneath the ribbon! Maître Broussard, I formally invoke a "
        "mandatory forty-eight-hour contradictory inventory reading under Civil Code procedure and "
        "enter the complete 1919 Quarter Syndicate Collateral Rider into your minute book, with "
        "certified duplicate transmitted right now to Mademoiselle Bouchard and Magistrate Moreau!\n"
        "Read line seven aloud, Maître: 'Four percent perpetual Gulf quarantine tariff equity "
        "assigned jointly to Rochefort Maritime, Antwerp, counter-signed personally in wet ink by "
        "Sebastian Rochefort.' There! Now nobody can accuse my license of hiding a foreign "
        "beneficiary from Orleans Parish!\n\n"
        "BROUSSARD\n"
        "Four percent silent foreign tariff equity concealed inside a Louisiana family succession "
        "motion?! Monsieur Delacroix, did you seriously bring a parish bailiff into my vault hoping "
        "I would sequester Clarisse Bouchard's trust without seeing Antwerp's wet ink?!\n\n"
        "Every drop of courtly warmth leaves Henri Delacroix's Creole smile. Moving with lethal, "
        "unhurried grace, he reaches inside his ivory waistcoat and lays a yellowed, unmistakable "
        "October 1919 wet-ink covenant straight across the marble table dead inside Olivier "
        "Lemaire's sightline. "
        + sc(
            "W",
            "object",
            "obj_1919_bourbon_street_silence_covenant",
            75,
            {
                "spatial_location": "royal_street_notarial_vault_marble_table",
                "physical_condition": "authentic_october_1919_wet_ink_silence_covenant_signed_katarina_petrova",
                "ownership_possession": "laid_onto_marble_desk_by_henri_delacroix_tripping_lemaire_exception_1",
            },
            "Henri Delacroix laid Katarina's original October 1919 wet-ink Bourbon Street Silence Covenant directly in Olivier Lemaire's line of sight, tripping Exception 1",
        )
        + "\n\nDELACROIX\n"
        "Admirable little parlor trick you tucked behind my solicitor's pride, Katarina Petrova, "
        "even if it just mailed Antwerp's name up to Georgia. Now let us see how your civil-law "
        "prodigy reacts to original wet ink. Look down at the marble, Olivier: Katarina Petrova's "
        "authentic October 1919 Bourbon Street Silence Covenant, signed under her true legal name "
        "waiving all personal challenge to Syndicate receivership in exchange for Monsieur Gabriel's "
        "safe passage!\n\n"
        "Olivier Lemaire snaps utterly rigid staring at Katarina's authentic 1919 cursive, his "
        "right hand dropping mechanically back onto the crimson sequestration writ.\n\n"
        "LEMAIRE\n"
        "Original wet-ink personal estoppel signed Katarina Petrova! Under contractual estoppel, "
        "my forty-eight-hour contradictory hold suspends immediately! Maître Broussard, I re-enter "
        "Provisional Sequestration on the spot!\n\n"
        "GABRIEL\n"
        "Look at her eyes, Henri; she is not even flinching at her own 1919 ink because she already "
        "told us every word two days ago. Helena, pull out Marcel's dividers and Clarisse's seal "
        "right now!"
    )

    beat_140 = {
        "turn_metadata": {
            "beat_id": 140,
            "scene_title": "The Contradictory Inventory Collides",
            "location_id": "nola_royal_street_archive",
            "in_world_timestamp": "2026-12-18T15:48:00Z",
            "in_world_day_label": "Friday, Dec 18, 2026 - 9:48 AM CST",
        },
        "author_simulation": {
            "time_step_duration": "18 minutes",
            "calendar_check": "Advances monotonically +18m from Beat 139 (15:30 -> 15:48 UTC, Friday Dec 18, 2026 = 9:48 AM CST). 22h 52m remain to Sat Dec 19 Atlantic commissioner deadline.",
            "why_cut_here": "Executes Chunk 11's centerpiece live multi-trigger collision: trg_s3_lemaire_notarial_recusal_lock fires live to transmit Sebastian Rochefort's wet-ink 1919 Antwerp signature straight to Beatrice Moreau (arming trg_s3_atlantic_commissioner_reciprocity_veto!), only for Henri Delacroix to trip Exception 1 on the exact same marble table with Katarina's 1919 Silence Covenant!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Helena needed Antwerp's 1919 rider wired to Savannah; Delacroix trips Exception 1 with Katarina's 1919 Silence Covenant to snap Lemaire straight back into re-entering Provisional Sequestration.",
                    "what_if_they_fail": "If Maître Broussard accepts the re-entered Provisional Sequestration writ, Gruber's Exception 1 wipes out Savannah's Atlantic Reciprocity Veto before Beatrice can even use the Antwerp proof.",
                    "why_now": "Lemaire's hand is back on the sequestration writ and Broussard is staring at both conflicting 1919 documents right now.",
                },
                "value_charge_flip": "vault_momentum: antwerp_proof_captured -> countered_by_1919_covenant_exception_1",
                "active_opposition_and_clock": "trg_s3_lemaire_notarial_recusal_lock (fired -> Exception 1 tripped!); trg_s3_nola_1919_bouchard_probate_dock (live sequestration crisis); trg_s3_atlantic_commissioner_reciprocity_veto (armed with Antwerp proof yet threatened by Exception 1); trg_s3_atlantic_eighth_seat_governance_audit (22h 52m).",
                "someone_behaves_badly": "Henri Delacroix weaponizes Katarina's century-old selfless covenant written to save Gabriel's life directly across the marble table in front of Gabriel.",
            },
            "core_problem": "IS: Lemaire's transmission already landed Rochefort's wet-ink signature in Savannah, yet Delacroix's Exception 1 snapped Lemaire straight back into pressing Provisional Sequestration; SHOULD: Helena must cleanly fire Exception 2 to dissolve Lemaire's rule to zero while uncompelled Maître Broussard judges both 1919 documents strictly on Louisiana Civil Code.",
            "pressure_and_dilemma": "Dissolving Lemaire's rule leaves Savannah trusting 100% in uncompelled mortal Maître Simone Broussard's legal integrity rather than magic.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Both the concealed 1919 Antwerp rider and Katarina's 1919 Silence Covenant now sit openly on Maître Broussard's marble desk.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "22h 52m to Saturday Dec 19 ballot; Beatrice Moreau now holds certified wet-ink proof of Rochefort's 4% Gulf stake.",
                },
                {
                    "trigger_id": "trg_s3_lemaire_notarial_recusal_lock",
                    "status": "blocked_by_exception",
                    "targets": ["npc_olivier_lemaire", "npc_henri_delacroix", "npc_helena"],
                    "interaction_or_collision": "Fired cleanly to transmit Rochefort's 1919 signature to Savannah, then immediately suspended via Exception 1 when Delacroix produced Katarina's 1919 Silence Covenant.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_commissioner_reciprocity_veto",
                    "status": "firing",
                    "targets": ["npc_sebastian_rochefort", "npc_alois_gruber", "npc_mathilde_sternberg", "npc_helena", "pc_katarina"],
                    "interaction_or_collision": "Direct collision: Savannah now has the exact disqualifying Antwerp ink, yet Delacroix's re-entered sequestration threatens to trip Gruber's Exception 1 unless Broussard rejects it.",
                },
            ],
            "who_knows_what": {
                "npc_henri_delacroix": {
                    "knows": [
                        "Katarina planted a conditional rule on Olivier Lemaire that just wired Sebastian Rochefort's 1919 signature to Savannah",
                        "His 1919 Silence Covenant snapped Lemaire straight back into re-entering Provisional Sequestration",
                    ],
                    "falsely_believes": ["Maître Simone Broussard will be forced to honor Katarina's 1919 personal estoppel signature"],
                    "hides": ["Cold rage that Antwerp's wet-ink 1919 rider just hit Beatrice Moreau's Savannah desk"],
                    "must_not_know": ["That Helena is about to dissolve Lemaire's rule cleanly while Broussard spots a fatal Louisiana co-heir defect on Delacroix's 1919 Silence Covenant"],
                },
                "npc_simone_broussard": {
                    "knows": [
                        "Delacroix concealed a 4% foreign Antwerp tariff beneficiary inside his 1919 Syndicate rider",
                        "Katarina Petrova signed a 1919 Silence Covenant waiving personal challenge, though Helena Bouchard never signed it",
                    ],
                    "falsely_believes": ["Lemaire's sudden reversal is merely an anxious Syndicate attorney scrambling under his boss's glare"],
                    "hides": ["White-hot Tulane civil-law fury at Henri Delacroix trying to conceal Antwerp's rider inside her archive"],
                    "must_not_know": ["Anything about vampires or Katarina's supernatural rule on Lemaire"],
                },
            },
            "cause_and_effect": "trg_s3_lemaire_notarial_recusal_lock fires live exposing Sebastian Rochefort's wet-ink 1919 signature onto Beatrice Moreau's Savannah wire -> Because Delacroix immediately counters with Katarina's 1919 Silence Covenant tripping Exception 1 -> Gabriel cues Helena to invoke Exception 2 and put Louisiana Civil Code squarely in uncompelled Maître Broussard's hands.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_henri_delacroix",
                    "obvious_cliche_reaction": "Scream at Lemaire for betraying him and lunge across the marble table.",
                    "original_chosen_reaction": "Diagnose Katarina's psychological rule in two cool seconds, swallow the Savannah leak without flinching, and smoothly drop her original 1919 Silence Covenant right into Lemaire's sightline to flip the board back.",
                    "new_light_reframe": "Proves Henri Delacroix is a 380-year-old equal to Katarina and Alois Gruber in cool tactical counters.",
                    "voice_fingerprint_check": "Silk-cold Creole grandmaster turning betrayal into instant counter-leverage.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seeing her own 1919 handwriting laid flat in front of Gabriel with zero fear left in her chest proves how thoroughly Beat 131's honesty disarmed Henri Delacroix.",
                    "whole_life_pressure": "Beatrice Moreau's phone just buzzed silently in her coat confirming receipt of Lemaire's Antwerp scan.",
                    "sensory_perceptions": {
                        "sight": "Her own 1919 cursive beside Sebastian Rochefort's wet-ink Antwerp signature on cool veined marble.",
                        "hearing": "Maître Simone Broussard's sharp, outraged intake of breath over Antwerp's concealed 4% stake.",
                        "touch_and_kinesthetics": "Silent confirmation buzz from Savannah pulsing once against her coat pocket.",
                        "smell": "Old vellum, wax, and rain-damp mahogany.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Watching Dietrich Hofmann slam Henrik Lindholm's courtesy stay down in Beat 88 right before Helena's lamp shattered it."],
                    "emotions": {
                        "surface_emotion": "unblinking_ice_calm",
                        "hidden_underlying_emotion": "fierce_trust_handing_the_exact_decisive_beat_to_helena_and_broussard",
                    },
                    "needs": ["Let Helena fire Exception Two cleanly dissolving Lemaire's rule", "Let uncompelled Maître Broussard rule on pure Louisiana Civil Code"],
                    "intentions": "Await player move executing Exception Two in Beat 141.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Noting instantly that Katarina's 1919 Silence Covenant binds Katarina personally and NEVER bears a single Bouchard heir's seal ignites her sharpest artisan-sovereign clarity.",
                    "whole_life_pressure": "Reaching straight into her satchel for Clarisse Bouchard's 1790 brass seal and Marcel's German-silver dividers.",
                    "sensory_perceptions": {
                        "sight": "The glaringly blank Bouchard heir counter-signature line beneath Katarina's 1919 ink.",
                        "hearing": "Gabriel's steady cue right beside her left shoulder.",
                        "touch_and_kinesthetics": "Heavy 1790 brass octagon and cool German-silver dividers firm in her fingers.",
                        "smell": "Aged rag paper and lemon vervain.",
                        "taste": "Herbal tea.",
                    },
                    "triggered_memories": ["Dissolving Franziska Hofer's rule cleanly in Beat 108 using Marcel's exact German-silver dividers."],
                    "emotions": {
                        "surface_emotion": "fierce_sovereign_poise",
                        "hidden_underlying_emotion": "electric_confidence_spotting_delacroixs_civil_law_flaw",
                    },
                    "needs": ["Speak Exception Two aloud cleanly, dissolve Lemaire's rule, and hand Maître Broussard the exact Louisiana Civil Code grounds to crush sequestration"],
                    "intentions": "Step up to Maître Broussard's marble desk with Clarisse's brass seal and Marcel's dividers right now.",
                    "internal_monologue": "Katarina signed away her own voice in 1919, not Clarisse Bouchard's heirs. Time to wake Lemaire clean and let Maître Simone Broussard teach Henri Delacroix Louisiana Civil Code.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seeing Katarina's real 1919 signature written to save his neck triggers fierce quiet pride instead of a shred of doubt.",
                    "whole_life_pressure": "Watching Delacroix's gloved hand beside his silver cane in case Creole manners slip.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm, unmasked profile beside his shoulder.",
                        "hearing": "The parish bailiff shifting uneasily behind the brass rail.",
                        "touch_and_kinesthetics": "Beat 59 rib scar warm beneath linen.",
                        "smell": "Old cedar and damp limestone.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing behind Helena's easel while she broke Vienna's unanimous seal."],
                    "emotions": {
                        "surface_emotion": "granite_unmoved_focus",
                        "hidden_underlying_emotion": "quiet_devotion_watching_katarina_own_1919_without_flinching",
                    },
                    "needs": ["Back Helena's Exception Two move and watch Broussard bury Provisional Sequestration"],
                    "intentions": "Hold the flank cleanly while Helena steps up to the marble table.",
                    "internal_monologue": "You tried using a century-old sacrifice to split us, Henri, and you are three days too late. Now watch Clarisse Bouchard's heir finish the hand.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Electric judicial triumph as Olivier Lemaire's certified 1919 Antwerp-Syndicate Collateral Rider rolls straight off her encrypted Savannah printer bearing Sebastian Rochefort's wet-ink signature.",
                    "whole_life_pressure": "Must alert Celeste in Geneva immediately and prepare her chambers for Sebastian Rochefort's afternoon arrival in Savannah.",
                    "sensory_perceptions": {
                        "sight": "Line seven gleaming crisp in black ink: '4% perpetual Gulf quarantine tariff equity - Sebastian Rochefort, Antwerp.'",
                        "hearing": "Uncompelled Lukas Steiner letting out a sharp whistle of Austrian legal amazement beside Margot Beauchamp.",
                        "touch_and_kinesthetics": "Warm printer paper crisp in her palm.",
                        "smell": "Thermal ink and river air.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Receiving Geneva's teleprinter strip on stroke ten in Beat 118."],
                    "emotions": {
                        "surface_emotion": "razor_judicial_satisfaction",
                        "hidden_underlying_emotion": "keen_readiness_for_rocheforts_arrival_at_river_street_exchange",
                    },
                    "needs": ["Relay the authenticated 1919 rider to Celeste and Mathilde von Sternberg the instant Broussard denies Provisional Sequestration"],
                    "intentions": "Dial Geneva's High Seat clerk line right now so Celeste holds the floor ready by 1:15 PM CST.",
                    "internal_monologue": "Sebastian Rochefort's own wet-ink signature on a four-percent New Orleans Syndicate bond. Hold off Delacroix's sequestration for ten more minutes, Helena, and Geneva hands us Antwerp on a silver platter.",
                    "offscreen_activity": "In Savannah, Magistrate Beatrice Moreau receives Olivier Lemaire's certified 1919 Antwerp-Syndicate Collateral Rider bearing Sebastian Rochefort's signature and alerts Celeste in Geneva to stand ready for a live floor disqualification call.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_140_script},
        "player_handoff": {
            "active_dilemma": "Lemaire's rule already transmitted Sebastian Rochefort's wet-ink 1919 signature straight to Beatrice Moreau, yet Delacroix tripped Exception 1 with Katarina's 1919 Silence Covenant snapping Lemaire back onto Provisional Sequestration.",
            "prompt": "Seventeen minutes later at Friday 10:05 AM CST inside Maître Simone Broussard's vault, how do you own your 1919 signature openly and signal Helena to invoke Exception Two, dissolving Lemaire's rule cleanly to zero while trusting uncompelled Maître Broussard's Louisiana civil-law judgment?",
        },
    }

    return [
        (move_137, beat_137),
        (move_138, beat_138),
        (move_139, beat_139),
        (move_140, beat_140),
    ]


def _build_beats_141_to_144() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 141-144: Executing Exception Two to cleanly expire trg_s3_lemaire_notarial_recusal_lock
    while uncompelled Maître Simone Broussard denies Provisional Sequestration on pure Louisiana Civil Code;
    firing trg_s3_atlantic_commissioner_reciprocity_veto across Geneva and Savannah only for Mathilde von
    Sternberg to force Dual-Chair Parity as Sebastian Rochefort lands in Savannah; unsealing the inner
    cedar deposit box of 1919-B revealing Clarisse Bouchard's living Louisiana Third Co-Executor; and
    closing Season 3 Act I on a taut two-river cliffhanger."""

    # =========================================================================
    # BEAT 141: Royal Street Notarial Vault - Acte Authentique, October 1919
    # =========================================================================
    move_141 = (
        "Holding completely steady seventeen minutes later at Friday 10:05 AM CST inside Maître "
        "Simone Broussard's mahogany vault without a single flinch over my own 1919 signature, I "
        "acknowledge openly before Gabriel, Helena, and Broussard that yes, I signed that October "
        "1919 Silence Covenant under my true name, yet I never owned a millimeter of Clarisse "
        "Bouchard's bloodline authority. Stepping one clean pace aside so Sovereign Eighth Peer "
        "Helena holds the floor, I watch Helena lay Clarisse Bouchard's 1790 brass seal beside "
        "Marcel's German-silver dividers on Maître Broussard's marble desk and speak Exception Two "
        "aloud, 'Acte Authentique, Royal Street, October 1919,' cleanly dissolving trg_s3_lemaire_"
        "notarial_recusal_lock to zero while leaving uncompelled Maître Broussard wholly free to "
        "judge both 1919 documents under Louisiana Civil Code."
    )

    beat_141_script = (
        "INT. ROYAL STREET NOTARIAL VAULT - NEW ORLEANS - MORNING (FRIDAY, DEC 18, 2026 - 10:05 AM CST)\n\n"
        "Helena steps squarely to the veined-marble desk, laying Clarisse Bouchard's dark 1790 "
        "brass octagon straight beside Marcel's gleaming German-silver pocket dividers directly "
        "across the blank Bouchard co-heir margin of Delacroix's 1919 sheet. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s3_lemaire_notarial_recusal_lock",
            75,
            {
                "activation_status": "active -> expired",
            },
            "Helena Bouchard laid Clarisse's 1790 brass seal beside Marcel's German-silver dividers and spoke Exception Two aloud, cleanly dissolving trg_s3_lemaire_notarial_recusal_lock to zero",
            trigger_id="trg_s3_lemaire_notarial_recusal_lock",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_olivier_lemaire",
            50,
            {
                "location": "nola_royal_street_archive",
                "emotional": "crisp_principled_napoleonic_resolve -> chilled_clear_eyed_humiliation",
                "psychological_defense": "compulsion_dissolved_cleanly_zero_residue_creole_jurist_mind_wholly_free",
            },
            "Olivier Lemaire snapped 100 percent free of trg_s3_lemaire_notarial_recusal_lock with full clear-headed awareness",
        )
        + "\n\nHELENA\n"
        "Acte Authentique, Royal Street, October 1919! Set your brass loupe straight across that "
        "bottom signature margin, Maître Broussard, and measure the blank co-heir block with these "
        "German-silver dividers. Katarina Petrova signed away her own personal protest in 1919; "
        "not a single Bouchard heir ever co-signed Henri Delacroix's private waiver!\n\n"
        "Olivier Lemaire blinks twice, every trace of unnatural rigidity draining out of his "
        "shoulders as his mind clears completely. Staring from his own sent Savannah transmission "
        "to Delacroix's arctic profile, he steps back one stiff inch without speaking.\n\n"
        "Uncompelled Maître Simone Broussard lifts her tortoiseshell magnifier over the blank "
        "co-heir line, checks the 1919 Antwerp tariff rider once more, and brings her heavy wooden "
        "Orleans Parish notarial seal down across Delacroix's sequestration writ with resounding "
        "Creole finality. "
        + sc(
            "M",
            "person_or_agent",
            "npc_simone_broussard",
            50,
            {
                "emotional": "keen_impressed_notarial_rigor -> fierce_vindicated_creole_judicial_command",
                "knowledge_gained": "delacroix_1919_covenant_lacks_bouchard_co_heir_ratification_and_concealed_antwerp_foreign_equity",
            },
            "100 percent uncompelled Maître Simone Broussard denied Delacroix's Provisional Sequestration motion on strict Louisiana Civil Code",
        )
        + "\n\nBROUSSARD\n"
        "Provisional Sequestration DENIED on the permanent minute book of Orleans Parish! Listen "
        "closely, Monsieur Delacroix, because I do not appreciate wealthy Chartres Street syndicates "
        "playing games in my vault. First, a third-party personal estoppel signed solely by Katarina "
        "Petrova cannot alienate Clarisse Bouchard's forced-heirship maritime trust without living "
        "Bouchard co-heir attestation. Second, you concealed a four-percent perpetual foreign tariff "
        "assignment to Antwerp inside a Louisiana succession filing!\n"
        "Succession Docket 1919-B stays unencumbered and advances cleanly to formal evidentiary "
        "hearing December twenty-fourth through twenty-sixth. Both parties return right here at "
        "three-forty sharp this afternoon while I unbolt the locked inner cedar deposit box under "
        "equal witness.\n\n"
        "Henri Delacroix inclines his silver-streaked head with bone-dry urbanity, sliding "
        "Katarina's yellowed 1919 covenant calmly back into his ivory waistcoat.\n\n"
        "DELACROIX\n"
        "Impeccable civil-law rigor as always, Maître Broussard, and remarkably clean theater "
        "with those Savannah dividers, Mademoiselle Helena. Enjoy your afternoon triumph on the "
        "telephone to Geneva. At three-forty sharp, when Maître Broussard turns her key in that "
        "inner cedar box, I do hope Savannah enjoys reading who else Clarisse Bouchard named beside "
        "you.\n\n"
        "GABRIEL\n"
        "Sequestration is dead, Lemaire walks free without a string left on him, and Beatrice "
        "Moreau already holds Antwerp's wet-ink signature in Savannah. Let us get straight back to "
        "our parlor speaker before Sebastian Rochefort steps off his plane."
    )

    beat_141 = {
        "turn_metadata": {
            "beat_id": 141,
            "scene_title": "Acte Authentique, October 1919",
            "location_id": "nola_royal_street_archive",
            "in_world_timestamp": "2026-12-18T16:05:00Z",
            "in_world_day_label": "Friday, Dec 18, 2026 - 10:05 AM CST",
        },
        "author_simulation": {
            "time_step_duration": "17 minutes",
            "calendar_check": "Advances monotonically +17m from Beat 140 (15:48 -> 16:05 UTC, Friday Dec 18, 2026 = 10:05 AM CST). 22h 35m remain to Sat Dec 19 Atlantic commissioner deadline.",
            "why_cut_here": "Cleanly dissolves trg_s3_lemaire_notarial_recusal_lock via Exception Two (zero innocent mortals ever touched!), rewards zero-compulsion integrity as uncompelled Maître Broussard denies Provisional Sequestration on pure Louisiana Civil Code (defeating Gruber's Exception 1!), and plants Delacroix's ominous 3:40 PM inner cedar box hook.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Helena need Maître Broussard to deny Provisional Sequestration purely on Louisiana law so Savannah enters Geneva's afternoon floor unencumbered; Delacroix loses sequestration yet pivots calmly toward the 3:40 PM inner cedar box.",
                    "what_if_they_fail": "If Broussard granted sequestration, Gruber's Exception 1 would auto-seat Sebastian Rochefort in Savannah.",
                    "why_now": "Broussard's wooden seal decides both New Orleans's morning motion and Savannah's standing on Geneva's afternoon call.",
                },
                "value_charge_flip": "sequestration_crisis: cornered_by_exception_1 -> defeated_cleanly_on_pure_civil_code",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (inner cedar box unbolting at 3:40 PM CST; Dec 26 trial); trg_s3_atlantic_commissioner_reciprocity_veto (Gruber's Exception 1 neutralized -> veto now armed for 1:15 PM CST floor!); trg_s3_atlantic_eighth_seat_governance_audit (22h 35m).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Uncompelled Maître Broussard defeated Delacroix's Provisional Sequestration on pure civil law, clearing Savannah to strike Sebastian Rochefort on Geneva's wire, yet Delacroix remains chillingly calm about the 3:40 PM inner cedar box; SHOULD: Savannah must press its Atlantic Reciprocity Veto immediately at 1:15 PM CST before returning to Royal Street Vault at 3:40 PM.",
            "pressure_and_dilemma": "Winning the morning hearing armed Beatrice and Celeste against Antwerp, yet Delacroix clearly holds a second civil-law bomb inside that locked inner cedar box.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Provisional Sequestration formally denied by uncompelled Maître Broussard; trust remains unencumbered heading into 3:40 PM inner cedar box opening and Dec 24-26 hearing.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "22h 35m to Saturday Dec 19 commissioner ballot; Savannah holds verified Antwerp proof.",
                },
                {
                    "trigger_id": "trg_s3_lemaire_notarial_recusal_lock",
                    "status": "expired_explicitly",
                    "targets": ["npc_olivier_lemaire", "npc_henri_delacroix", "npc_helena"],
                    "interaction_or_collision": "Dissolved cleanly to expired via Exception 2 when Helena spoke 'Acte Authentique, Royal Street, October 1919' beside Clarisse's brass seal and Marcel's dividers.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_commissioner_reciprocity_veto",
                    "status": "firing",
                    "targets": ["npc_sebastian_rochefort", "npc_alois_gruber", "npc_mathilde_sternberg", "npc_helena", "pc_katarina"],
                    "interaction_or_collision": "Gruber's Exception 1 failed because Broussard denied sequestration; Beatrice and Celeste now hold authenticated wet-ink Antwerp proof to fire the Reciprocity Veto live at 1:15 PM CST.",
                },
            ],
            "who_knows_what": {
                "npc_olivier_lemaire": {
                    "knows": [
                        "His mind is completely free again and he just transmitted Rochefort's wet-ink 1919 signature straight to Savannah under Katarina's rule",
                        "Henri Delacroix is icily furious yet still holding his 3:40 PM inner cedar box trump card",
                    ],
                    "falsely_believes": ["Delacroix might cut him loose after today's humiliation unless he proves useful by Christmas"],
                    "hides": ["Chilled, humiliated vigilance swearing never to meet Katarina Petrova's gaze unprotected again"],
                    "must_not_know": ["What specific compromise Mathilde von Sternberg is about to propose on Geneva's 1:15 PM CST floor"],
                },
                "npc_simone_broussard": {
                    "knows": [
                        "Delacroix's Provisional Sequestration is formally denied under Louisiana Civil Code",
                        "Both sides return at 3:40 PM to witness her opening the locked inner cedar deposit box of Carton 1919-B",
                    ],
                    "falsely_believes": ["She simply stopped an arrogant Chartres Street financier from steamrolling her parish archive"],
                    "hides": ["Deep quiet satisfaction seeing Savannah's young restorer hold her ground cleanly under Louisiana law"],
                    "must_not_know": ["Anything supernatural about vampires, blood-oaths, or Lemaire's expired compulsion"],
                },
            },
            "cause_and_effect": "Helena invokes Exception 2 dissolving trg_s3_lemaire_notarial_recusal_lock cleanly -> Because uncompelled Maître Broussard rejects Delacroix's unratified 1919 covenant and concealed Antwerp rider under pure Louisiana Civil Code -> Provisional Sequestration fails, neutralizing Gruber's Exception 1 and arming Beatrice and Celeste to fire trg_s3_atlantic_commissioner_reciprocity_veto live at 1:15 PM CST.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone_broussard",
                    "obvious_cliche_reaction": "Thank Katarina warmly and act like an instant loyal sidekick.",
                    "original_chosen_reaction": "Deliver a brisk, unvarnished Orleans Parish civil-law ruling citing forced-heirship attestation and undisclosed foreign equity, then briskly order both sides back at 3:40 PM sharp like a sovereign professional.",
                    "new_light_reframe": "Keeps Maître Broussard authentically independent and unbought.",
                    "voice_fingerprint_check": "Sharp, unsentimental Tulane-and-Paris Louisiana notary.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Maître Broussard crush Delacroix's motion 100 percent uncompelled while Lemaire wakes clean reinforces every lesson of Seasons 1 and 2, yet Delacroix's parting smile over that inner cedar box sets her sharpest instincts humming.",
                    "whole_life_pressure": "Three hours and ten minutes until Beatrice and Celeste call the live Geneva disqualification floor at 1:15 PM CST.",
                    "sensory_perceptions": {
                        "sight": "The heavy locked inner cedar deposit box resting beneath Broussard's lamp.",
                        "hearing": "The clean wooden thud of Broussard's parish denial seal ringing across marble.",
                        "touch_and_kinesthetics": "Warm brass pocket edge cool under her scarred left palm.",
                        "smell": "Sealing wax, old cedar, and damp French Quarter plaster.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Watching Franziska Hofer wake clean in Vienna and shatter Gruber's unanimous seal on pure archival conscience."],
                    "emotions": {
                        "surface_emotion": "cool_poised_alertness",
                        "hidden_underlying_emotion": "wary_respect_for_delacroixs_calm_340pm_promise",
                    },
                    "needs": ["Fire trg_s3_atlantic_commissioner_reciprocity_veto cleanly with Beatrice and Celeste at 1:15 PM CST", "Prepare for whatever sits inside the inner cedar box at 3:40 PM"],
                    "intentions": "Await player move advancing to 1:15 PM CST's live Geneva-Savannah disqualification session.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing Marcel's German-silver dividers win a second city on pure craftsmanship fills her with quiet, steady sovereign poise.",
                    "whole_life_pressure": "Wondering what living name Clarisse Bouchard locked inside that inner cedar box a century ago.",
                    "sensory_perceptions": {
                        "sight": "Red denial ink gleaming across Delacroix's sequestration sheet.",
                        "hearing": "Delacroix's silky parting hint about 'who else Clarisse Bouchard named beside you.'",
                        "touch_and_kinesthetics": "Clarisse's 1790 brass octagon warm back inside her satchel.",
                        "smell": "Old cedar and bitter vervain.",
                        "taste": "Herbal tea.",
                    },
                    "triggered_memories": ["Discovering Clarisse Bouchard's seven-star watermark against Beatrice's sunlit window in Beat 63."],
                    "emotions": {
                        "surface_emotion": "sharp_composed_triumph",
                        "hidden_underlying_emotion": "prickle_of_curiosity_over_what_her_great_grandmother_left_inside_that_cedar_box",
                    },
                    "needs": ["Back Beatrice and Celeste on the 1:15 PM CST Geneva floor", "Return to Broussard's vault at 3:40 PM"],
                    "intentions": "Walk briskly back to the Royal Street parlor with Katarina and Gabriel for the 1:15 PM wire.",
                    "internal_monologue": "One down: sequestration denied, and Antwerp's wet ink is already sitting on Beatrice Moreau's blotter. Now let us hear Sebastian Rochefort explain four percent silent Gulf brokerage to Mathilde von Sternberg.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet pride seeing Helena and Katarina dismantle Delacroix's morning ambush cleanly without touching a single mortal mind.",
                    "whole_life_pressure": "Keeping a careful eye on cleared, humiliated Olivier Lemaire trailing Delacroix out onto Royal Street.",
                    "sensory_perceptions": {
                        "sight": "Lemaire's cold, shaken backward glance as Delacroix leads him through the brass door.",
                        "hearing": "Rain easing to bright Gulf mist across Royal Street gutters.",
                        "touch_and_kinesthetics": "His Beat 1 silver pocket watch solid in his vest.",
                        "smell": "Aged mahogany, wet stone, and black coffee.",
                        "taste": "Crisp air.",
                    },
                    "triggered_memories": ["Standing in River Street Exchange watching Dietrich Hofmann lose Beat 89 by four minutes."],
                    "emotions": {
                        "surface_emotion": "steady_dry_satisfaction",
                        "hidden_underlying_emotion": "coiled_watchfulness_knowing_neither_gruber_nor_delacroix_ever_rolls_over_cheaply",
                    },
                    "needs": ["Hear Geneva's ruling at 1:15 PM CST and check whether Rochefort already landed in Savannah"],
                    "intentions": "Escort Katarina and Helena back to their Royal Street parlor speaker immediately.",
                    "internal_monologue": "Delacroix smiled too easily walking out that door. Let us lock Geneva down at one-fifteen, because three-forty inside that vault is going to bite.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sebastian_rochefort",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Silky Antwerp composure stepping off a private harbor launch onto sunlit Savannah riverfront cobbles just as his phone chimes with Gruber's furious update from New Orleans.",
                    "whole_life_pressure": "Must pivot cleanly inside Beatrice Moreau's River Street Exchange lobby before Mathilde von Sternberg calls roll on Geneva's 1:15 PM CST wire.",
                    "sensory_perceptions": {
                        "sight": "Savannah's brick River Street Exchange arches rising bright against December sky as Raymond Cleary clocks him from the steps.",
                        "hearing": "Alois Gruber's coded call warning that Lemaire leaked the 1919 Antwerp rider straight to Beatrice Moreau.",
                        "touch_and_kinesthetics": "Crisp salt breeze brushing tailored Flemish cashmere.",
                        "smell": "River salt, damp brick, and roasted pralines.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Watching Antwerp's guild lords turn a public conflict audit into a lucrative dual-chair treaty in 1952."],
                    "emotions": {
                        "surface_emotion": "unruffled_patrician_charm",
                        "hidden_underlying_emotion": "razor_fast_adaptation_shifting_from_sole_chair_to_sternbergs_dual_chair_parity_and_a_joint_gulf_tariff_stay",
                    },
                    "needs": ["Enter River Street Exchange openly ahead of tomorrow's 9:40 AM EST deadline and coordinate a Joint Antwerp-New Orleans Gulf Tariff Stay"],
                    "intentions": "Present his Antwerp diplomatic credentials to Magistrate Beatrice Moreau in person during the 1:15 PM CST wire.",
                    "internal_monologue": "Henri's solicitor leaked our 1919 rider straight onto Moreau's blotter? Sloppy Creole housekeeping. No matter: Mathilde von Sternberg will never hand Savannah unchecked subpoena power over Vienna alone, and my boots are already on Georgia brick.",
                    "offscreen_activity": "Sebastian Rochefort lands in Savannah and arrives at River Street Exchange in person, ready to exploit Mathilde von Sternberg's fear of unchecked Savannah subpoena authority.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_141_script},
        "player_handoff": {
            "active_dilemma": "Uncompelled Maître Broussard denied Provisional Sequestration cleanly on Louisiana Civil Code, neutralizing Gruber's Exception 1 and arming Beatrice and Celeste with Rochefort's wet-ink 1919 Antwerp signature.",
            "prompt": "Advancing three hours and ten minutes to Friday afternoon at 1:15 PM CST (2:15 PM EST / 8:15 PM CET) as Magistrate Beatrice Moreau and censured Geneva observer Celeste de Montclair fire trg_s3_atlantic_commissioner_reciprocity_veto live across Vienna and Geneva, how do you meet Mathilde von Sternberg's surprise compromise and the arrival knocking on Beatrice's Savannah doors?",
        },
    }

    # =========================================================================
    # BEAT 142: Three-Continent Wire - The Disqualification Floor (Collision #2!)
    # =========================================================================
    move_142 = (
        "Advancing three hours and ten minutes to Friday afternoon at 1:15 PM CST (2:15 PM EST / "
        "8:15 PM CET) inside our Royal Street hotel parlor beside Sovereign Eighth Peer Helena and "
        "Gabriel, I switch the three-continent Geneva-Savannah speaker live while Beatrice Moreau "
        "transmits Olivier Lemaire's certified 1919 Antwerp-Syndicate Collateral Rider plus Maître "
        "Simone Broussard's signed denial of Provisional Sequestration straight onto Lake Geneva's "
        "parliamentary bench. Pressing trg_s3_atlantic_commissioner_reciprocity_veto cleanly under "
        "my true legal name alongside Helena and censured observer Celeste to disqualify Sebastian "
        "Rochefort and claim Savannah's subpoena gavel over Haus Bruckner's 1790-1919 Atlantic books, "
        "I listen razor-sharp as Grafin Mathilde von Sternberg refuses unchecked Savannah power and "
        "Raymond Cleary breaks in from River Street Exchange's sunlit steps."
    )

    beat_142_script = (
        "INT. ROYAL STREET HOTEL PARLOR - NEW ORLEANS - AFTERNOON (FRIDAY, DEC 18, 2026 - 1:15 PM CST / 2:15 PM EST / 8:15 PM CET)\n\n"
        "Rain clears into bright glare across the iron balcony outside as Geneva's teleprinter hums "
        "over the encrypted speaker. Celeste de Montclair's alpine voice slices crisp across the "
        "three-continent bench, exercising Exception Two's parliamentary floor standing cleanly. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s3_atlantic_commissioner_reciprocity_veto",
            75,
            {
                "activation_status": "firing",
                "intensity_level": "sole_chair_disqualified_escalated_to_sternberg_dual_chair_parity_tribunal",
            },
            "trg_s3_atlantic_commissioner_reciprocity_veto fired live via Celeste's parliamentary floor vote and Beatrice's certified 1919 Antwerp rider, disqualifying Rochefort as sole chair while Sternberg forced Dual-Chair Parity",
            trigger_id="trg_s3_atlantic_commissioner_reciprocity_veto",
        )
        + "\n\nCELESTE (V.O.)\n"
        "Entered verbatim onto Lake Geneva's parliamentary record at eight-fifteen Central European! "
        "Orleans Parish denied Provisional Sequestration cleanly, leaving Savannah's Eighth Seat "
        "unencumbered and burying Alois Gruber's Exception One. Beside it sits certified Orleans "
        "Parish proof of Sebastian Rochefort's wet-ink four-percent perpetual Gulf tariff equity "
        "inside Henri Delacroix's Syndicate!\n"
        "Under Exception Two of Savannah's Reciprocity Veto, I call roll on disqualification: "
        "Sebastian Rochefort is hereby stripped of sole commissioner standing for Savannah's First "
        "Biennial Reciprocal Atlantic Audit!\n\n"
        "GRUBER (V.O.)\n"
        "A minor archival disclosure oversight from 1919, Celeste, not grounds to hand a twenty-six-"
        "year-old Savannah restorer unchecked unilateral subpoena power over Vienna's Seven Houses! "
        "Mathilde, surely House Sternberg is not naive enough to hand Georgia the lone gavel over "
        "Adriatic and Atlantic shipping books!\n\n"
        "STERNBERG (V.O.)\n"
        "Do not lecture House Sternberg on naivete, Alois; your own nominee concealed four percent "
        "Gulf equity from my moderate houses. Rochefort's sole chair is dead. However, Fraulein "
        "Bouchard, I am nobody's charity patron either: House Sternberg will not transfer unchecked "
        "Atlantic subpoena authority to Savannah alone.\n"
        "Instead, I invoke Emergency Dual-Chair Parity: tomorrow morning at nine-forty Eastern, "
        "Magistrate Moreau convenes a formal live commissioner panel in Savannah where Rochefort's "
        "Antwerp house answers under sworn oath beside a joint Savannah-Sternberg co-chair, or the "
        "entire biennial audit freezes for ninety days, leaving Monsieur Gabriel's Austrian customs "
        "bar locked until spring!\n\n"
        "Across Beatrice Moreau's Savannah line, heavy mahogany courtroom doors swing wide behind "
        "Raymond Cleary's crisp, dry warning and smooth Belgian footsteps across oak floorboards. "
        + sc(
            "W",
            "person_or_agent",
            "npc_sebastian_rochefort",
            50,
            {
                "location": "river_street_exchange",
                "emotional": "silky_patronizing_confidence -> razor_poised_savannah_landfall",
                "knowledge_gained": "sole_chair_vetoed_but_sternberg_opened_dual_chair_parity_hearing_tomorrow_at_940am_est",
            },
            "Sebastian Rochefort walked straight into Beatrice Moreau's sunlit River Street Exchange chambers in Savannah",
        )
        + "\n\nRAYMOND (V.O.)\n"
        "Magistrate Moreau, forgive the interruption, yet Monsieur Sebastian Rochefort just stepped "
        "off a private harbor launch straight into your marble vestibule flanked by two Antwerp "
        "notaries! Doctor Beauchamp, Mister Marcel, and Mister Steiner are watching from the clerk's "
        "gallery.\n\n"
        "ROCHEFORT (V.O.)\n"
        "Good afternoon, Magistrate Moreau, and greetings to New Orleans over the wire! My sole "
        "chair may be retired, Fraulein Helena, yet Dual-Chair Parity requires your physical "
        "presence or sworn Savannah proxy right here at nine-forty tomorrow morning. I look forward "
        "to welcoming you back to Georgia, provided Royal Street does not keep you tied up past "
        "dusk.\n\n"
        "HELENA\n"
        "Nineteen hours to Savannah's nine-forty Dual-Chair hearing, and two hours until Maître "
        "Broussard unbolts Clarisse Bouchard's inner cedar box right here at three-forty. Grab our "
        "satchel, Katarina; let us find out what Henri Delacroix is smiling about before we book a "
        "flight home."
    )

    beat_142 = {
        "turn_metadata": {
            "beat_id": 142,
            "scene_title": "The Disqualification Floor",
            "location_id": "nola_french_quarter_parlor",
            "in_world_timestamp": "2026-12-18T19:15:00Z",
            "in_world_day_label": "Friday, Dec 18, 2026 - 1:15 PM CST / 2:15 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 10 minutes",
            "calendar_check": "Advances monotonically +3h 10m from Beat 141 (16:05 -> 19:15 UTC, Friday Dec 18, 2026 = 1:15 PM CST New Orleans / 2:15 PM EST Savannah / 8:15 PM CET Geneva). 19h 25m remain to Sat Dec 19 14:40 UTC Atlantic commissioner deadline.",
            "why_cut_here": "Delivers a crisp prestige-TV 'yes, but at a steep cost' victory: trg_s3_atlantic_commissioner_reciprocity_veto fires live via Celeste's floor vote to kill Rochefort's sole chair, yet Mathilde von Sternberg refuses unchecked Savannah power and invokes Dual-Chair Parity at 9:40 AM EST tomorrow — right as Sebastian Rochefort physically enters Beatrice Moreau's Savannah chambers!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah and Celeste want Rochefort disqualified and subpoena authority over Haus Bruckner; Sternberg wants institutional balance via Dual-Chair Parity while Rochefort lands physically in Savannah to force Helena back from New Orleans.",
                    "what_if_they_fail": "Missing tomorrow's 9:40 AM EST Dual-Chair hearing freezes the audit 90 days and locks Gabriel's Austrian customs bar until spring.",
                    "why_now": "Only 19h 25m remain before Saturday's commissioner deadline and Rochefort just stepped into River Street Exchange.",
                },
                "value_charge_flip": "atlantic_audit: sole_chair_defeated -> locked_into_dual_chair_savannah_showdown_tomorrow_morning",
                "active_opposition_and_clock": "trg_s3_atlantic_commissioner_reciprocity_veto (fired -> Dual-Chair Parity panel Sat Dec 19 9:40 AM EST); trg_s3_atlantic_eighth_seat_governance_audit (19h 25m left); trg_s3_nola_1919_bouchard_probate_dock (inner cedar box opening in 2h 25m at 3:40 PM CST).",
                "someone_behaves_badly": "Sebastian Rochefort sweeps smoothly into Beatrice Moreau's Savannah chambers unannounced flanked by two Antwerp notaries and mocks whether Royal Street will trap Helena past dusk.",
            },
            "core_problem": "IS: Disqualifying Rochefort's sole chair triggered Sternberg's Dual-Chair Parity demanding Helena in Savannah by 9:40 AM EST tomorrow while Maître Broussard opens the mysterious inner cedar box in New Orleans at 3:40 PM today; SHOULD: Katarina, Helena, and Gabriel must survive 3:40 PM in Royal Street Vault before deciding how to split or hold two cities at once.",
            "pressure_and_dilemma": "Flying back to Savannah tonight abandons New Orleans right as Clarisse's inner cedar box opens; staying in New Orleans risks Rochefort taking advantage of Helena's absence in Savannah tomorrow morning.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "2h 25m until Maître Simone Broussard opens the locked inner cedar deposit box of 1919-B.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "19h 25m to Saturday 9:40 AM EST Dual-Chair Parity panel in Savannah; Rochefort is now physically inside River Street Exchange.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_commissioner_reciprocity_veto",
                    "status": "firing",
                    "targets": ["npc_sebastian_rochefort", "npc_alois_gruber", "npc_mathilde_sternberg", "npc_helena", "pc_katarina"],
                    "interaction_or_collision": "Fired cleanly via Celeste's Exception 2 floor roll-call, stripping Rochefort's sole chair and pivoting directly into Sternberg's Dual-Chair Parity confrontation.",
                },
            ],
            "who_knows_what": {
                "npc_mathilde_sternberg": {
                    "knows": [
                        "Rochefort concealed 4% Gulf tariff equity inside Henri Delacroix's Syndicate",
                        "She stripped Rochefort's sole chair while protecting Vienna's balance via Emergency Dual-Chair Parity at 9:40 AM EST tomorrow",
                    ],
                    "falsely_believes": ["Dual-Chair Parity forces both Gruber and Savannah into civilized institutional compromise"],
                    "hides": ["Sharp political satisfaction watching both Alois Gruber and Helena Bouchard sweat equally"],
                    "must_not_know": ["That Rochefort is already drafting a Joint Antwerp-New Orleans Gulf Tariff Stay to drop on Beatrice Moreau's bench at dusk"],
                },
                "npc_sebastian_rochefort": {
                    "knows": [
                        "His sole chair is dead, yet Sternberg's Dual-Chair Parity gives him a live Savannah floor tomorrow at 9:40 AM EST",
                        "He now stands physically inside Beatrice Moreau's River Street Exchange chambers watched by Savannah's uncompelled circle",
                    ],
                    "falsely_believes": ["Helena cannot physically be in two cities at once once Delacroix springs the 3:40 PM inner cedar box"],
                    "hides": ["Cold delight holding a prepared Joint Antwerp-New Orleans Gulf Tariff Stay inside his briefcase"],
                    "must_not_know": ["How fiercely uncompelled Lukas Steiner, Margot Beauchamp, Marcel, and Beatrice Moreau defend Savannah when Helena travels"],
                },
                "npc_celeste": {
                    "knows": [
                        "Her parliamentary floor vote stripped Rochefort's sole chair cleanly despite her two-year enforcement censure",
                        "Rochefort just landed physically in Savannah ahead of tomorrow's 9:40 AM EST Dual-Chair hearing",
                    ],
                    "falsely_believes": ["Savannah's Eighth Peer will fly straight back to Georgia tonight once 3:40 PM wraps"],
                    "hides": ["Crisp alpine pride realizing her censured back-bench seat still bites hard"],
                    "must_not_know": ["That Clarisse Bouchard's inner cedar box names a living New Orleans Third Co-Executor waiting in the Quarter"],
                },
            },
            "cause_and_effect": "Beatrice and Celeste fire trg_s3_atlantic_commissioner_reciprocity_veto using Lemaire's certified 1919 Antwerp rider -> Because Mathilde von Sternberg refuses unchecked Savannah subpoena power and invokes Dual-Chair Parity for Saturday 9:40 AM EST while Rochefort enters Savannah in person -> Helena, Katarina, and Gabriel face an acute two-city squeeze right before 3:40 PM's inner cedar box opening.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_mathilde_sternberg",
                    "obvious_cliche_reaction": "Cheer wildly for Helena and hand Savannah total power over Vienna.",
                    "original_chosen_reaction": "Coldly execute Rochefort's sole chair for lying to House Sternberg while immediately blocking unchecked Savannah subpoena power through Emergency Dual-Chair Parity.",
                    "new_light_reframe": "Preserves Sternberg's grounded Season 2 political realism: allies of convenience still protect their own institutional leverage.",
                    "voice_fingerprint_check": "Glacial, pragmatic Viennese power-broker.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Sebastian Rochefort's smooth voice echo right inside Beatrice Moreau's Savannah chambers makes her protective edge sharpen immediately for Marcel, Margot, Raymond, and Lukas.",
                    "whole_life_pressure": "Two hours and twenty-five minutes until Maître Broussard unlocks the inner cedar deposit box of 1919-B.",
                    "sensory_perceptions": {
                        "sight": "Bright winter glare drying wet iron magnolias outside the parlor windows.",
                        "hearing": "Rochefort's velvety Antwerp drawl drifting out of Beatrice's Savannah speaker.",
                        "touch_and_kinesthetics": "Warm brass desk rim steady under her scarred palm.",
                        "smell": "Fresh rain evaporating off brick and lemon vervain.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Hearing Dietrich Hofmann's silver cane tap Beatrice's oak floor in Season 2 while she was trapped in Vienna."],
                    "emotions": {
                        "surface_emotion": "cool_incisive_command",
                        "hidden_underlying_emotion": "taut_anticipation_bracing_for_delacroixs_340pm_cedar_box_reveal",
                    },
                    "needs": ["Witness the 3:40 PM inner cedar box opening in Maître Broussard's vault", "Decide before dusk whether to split or hold Savannah and New Orleans"],
                    "intentions": "Await player move returning to Maître Simone Broussard's vault at 3:40 PM CST.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Sternberg's Dual-Chair Parity actually feels fair to her artisan instincts, yet Rochefort landing in Savannah right before 3:40 PM smells unmistakably coordinated with Henri Delacroix.",
                    "whole_life_pressure": "Checking evening flight schedules from New Orleans back to Savannah on her phone while packing her 1790 brass seal.",
                    "sensory_perceptions": {
                        "sight": "Two evening flight times glowing on her phone beside Clarisse's calfskin case.",
                        "hearing": "Celeste's dry parting reminder from Geneva not to underestimate Antwerp.",
                        "touch_and_kinesthetics": "Her Beat 1 sapphire brooch solid at her collar.",
                        "smell": "Steeped vervain and humid Royal Street air.",
                        "taste": "Sharp herbal tea.",
                    },
                    "triggered_memories": ["Standing on Savannah's riverfront launch in Beat 96 knowing two cities needed guarding at once."],
                    "emotions": {
                        "surface_emotion": "steady_sovereign_grit",
                        "hidden_underlying_emotion": "sharp_suspicion_about_why_rochefort_hinted_royal_street_would_hold_her_past_dusk",
                    },
                    "needs": ["See what sits inside Clarisse's inner cedar box at 3:40 PM", "Keep Savannah's 9:40 AM Dual-Chair seat covered tomorrow"],
                    "intentions": "Walk straight back down Royal Street to Maître Simone Broussard's vault.",
                    "internal_monologue": "Rochefort said 'provided Royal Street does not keep you tied up past dusk.' He already knows what sits inside that inner cedar box. Time to open it and read every word.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Sternberg link his Austrian customs bar directly to tomorrow's Dual-Chair Parity panel locks his jaw into quiet granite resolve.",
                    "whole_life_pressure": "Checking Beatrice's text confirming Marcel, Margot, Raymond, and Lukas are staying well inside consecrated River Street Exchange.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm, focused profile beside the humming speaker.",
                        "hearing": "Savannah harbor bells chiming faintly behind Beatrice's closing click.",
                        "touch_and_kinesthetics": "Silver pocket watch cool inside his coat.",
                        "smell": "Chicory coffee and damp jasmine.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Watching Dietrich Hofmann taunt him about the Austrian border bar back in Beat 123."],
                    "emotions": {
                        "surface_emotion": "calm_iron_steadiness",
                        "hidden_underlying_emotion": "quiet_protective_fire_refusing_to_let_antwerp_split_them_apart_again",
                    },
                    "needs": ["Stand beside Katarina and Helena inside Broussard's vault at 3:40 PM"],
                    "intentions": "Walk down to Royal Street Notarial Archive with Katarina and Helena.",
                    "internal_monologue": "Gruber and Delacroix timed this down to the hour. Whatever Clarisse Bouchard locked inside that cedar box in 1919, we face it wide awake.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henri_delacroix",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cool, unhurried Creole precision walking back toward Royal Street Archive beside a newly silent, newly wary Olivier Lemaire.",
                    "whole_life_pressure": "Confirming by discreet courier that Clarisse Bouchard's living Louisiana Third Co-Executor is stepping out of her Garden District carriage toward St. Louis Cathedral by 5:45 PM.",
                    "sensory_perceptions": {
                        "sight": "His antique brass parish deposit key glinting neat beside his silver cane.",
                        "hearing": "Olivier Lemaire's clipped, careful footsteps half a pace behind him on wet cobbles.",
                        "touch_and_kinesthetics": "Dry silk lining inside his linen coat.",
                        "smell": "Wet brick, sweet olive, and cigar leaf.",
                        "taste": "Bitter Creole roast.",
                    },
                    "triggered_memories": ["Witnessing Clarisse Bouchard's younger Louisiana sister seal that inner cedar box in October 1919."],
                    "emotions": {
                        "surface_emotion": "immaculate_creole_poise",
                        "hidden_underlying_emotion": "sharp_enjoyment_about_to_unveil_a_living_louisiana_bouchard_heir_savannah_never_knew_existed",
                    },
                    "needs": ["Let Maître Broussard read the 1919 holographic codicil aloud at 3:40 PM and pin Helena inside New Orleans past dusk"],
                    "intentions": "Step calmly into Royal Street Vault at 3:40 PM and watch Savannah absorb the Third Co-Executor clause.",
                    "internal_monologue": "Rochefort lost his sole chair in Geneva, exactly as expected. Now let us see how smoothly Helena Bouchard catches a night flight to Savannah once she learns her own living Louisiana cousin holds the second half of Clarisse's Gulf key.",
                    "offscreen_activity": "Walking to Maître Broussard's vault with newly free Olivier Lemaire, Henri Delacroix confirms that Clarisse Bouchard's living Louisiana collateral heir will arrive at the St. Louis Cathedral steps by 5:55 PM dusk.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_142_script},
        "player_handoff": {
            "active_dilemma": "You killed Sebastian Rochefort's sole chair on Geneva's wire, yet Mathilde von Sternberg forced Emergency Dual-Chair Parity in Savannah tomorrow at 9:40 AM EST where Rochefort just landed in person, right before Maître Broussard unbolts the inner cedar box at 3:40 PM.",
            "prompt": "Advancing two hours and twenty-five minutes to Friday afternoon at 3:40 PM CST inside Maître Simone Broussard's mahogany Royal Street Notarial Vault beside Helena, Gabriel, Henri Delacroix, and newly uncompelled Olivier Lemaire as Broussard turns her key in the locked inner cedar deposit box of 1919-B, how do you meet what Clarisse Bouchard sealed inside a century ago?",
        },
    }

    # =========================================================================
    # BEAT 143: Royal Street Notarial Vault - The Inner Cedar Box of 1919-B
    # =========================================================================
    move_143 = (
        "Advancing two hours and twenty-five minutes to Friday afternoon at 3:40 PM CST inside "
        "Maître Simone Broussard's mahogany Royal Street Notarial Vault beside Sovereign Eighth Peer "
        "Helena and Gabriel, I keep my scarred left palm calm on the marble rim opposite Henri "
        "Delacroix and newly uncompelled, razor-wary Olivier Lemaire. Watching uncompelled Maître "
        "Broussard turn her antique notary key inside the locked inner cedar deposit box of "
        "Succession Carton 1919-B, I hold steady without blinking as she lifts out a silver-chased "
        "Gulf Sanctuary Key and reads Clarisse Bouchard's authentic 1919 holographic codicil aloud "
        "onto Orleans Parish's permanent record."
    )

    beat_143_script = (
        "INT. ROYAL STREET NOTARIAL VAULT - NEW ORLEANS - LATE AFTERNOON (FRIDAY, DEC 18, 2026 - 3:40 PM CST)\n\n"
        "Brass tumblers click crisp inside dark aromatic cedar. Uncompelled Maître Simone Broussard "
        "lifts the lid under bright desk lamps, revealing a silver-chased Gulf Sanctuary Key resting "
        "atop a folded, authentic 1919 holographic codicil written in steady Creole French cursive. "
        "Beside Henri Delacroix, newly free Olivier Lemaire keeps his gaze fixed strictly on the "
        "paper, refusing to look anywhere near Katarina's eyes. "
        + sc(
            "W",
            "object",
            "obj_1919_inner_cedar_codicil_and_key",
            75,
            {
                "spatial_location": "royal_street_notarial_vault_marble_table",
                "physical_condition": "authentic_1919_holographic_codicil_plus_silver_chased_gulf_sanctuary_key_naming_living_louisiana_third_co_executor",
                "ownership_possession": "unsealed_on_open_orleans_parish_record_by_uncompelled_maitre_simone_broussard",
            },
            "Maître Simone Broussard unlocked the inner cedar deposit box of 1919-B revealing Clarisse Bouchard's silver-chased Gulf Sanctuary Key and 1919 holographic codicil naming a living Louisiana Third Co-Executor",
        )
        + "\n\nBROUSSARD\n"
        "Three-forty sharp, lock intact since October 1919, wax verified genuine. Listen carefully "
        "to every word of this authentic Louisiana holographic codicil, Mademoiselle Bouchard, "
        "signed jointly by Clarisse Bouchard's younger sister's line, Adeline Bouchard of Orleans "
        "Parish: 'Upon the unsealing of Succession 1919-B, Savannah's Eighth Peer does NOT inherit "
        "the Gulf maritime quarantine trust alone.'\n"
        "Read the operative sentence twice: 'Release of the silver-chased Gulf Sanctuary Key and "
        "discharge of all Mississippi quarantine liens prior to December twenty-sixth requires the "
        "joint sworn appearance and wet-ink consent of BOTH Savannah's Eighth Peer AND the living "
        "adult heir of Adeline Bouchard's New Orleans collateral line as Third Co-Executor. Failing "
        "joint consent by December twenty-sixth, Gulf quarantine jurisdiction escheats automatically "
        "into joint Quarter Syndicate and Antwerp Maritime Receivership.'\n\n"
        "Absolute silence settles over the mahogany vault. Helena leans slowly over the crisp 1919 "
        "cursive, her hand resting lightly beside her Beat 1 sapphire brooch as shock sharpens into "
        "clear-eyed focus. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            50,
            {
                "location": "nola_royal_street_archive",
                "emotional": "sharp_composed_triumph -> stunned_electric_family_discovery",
                "knowledge_gained": "adeline_bouchard_living_new_orleans_collateral_heir_is_required_third_co_executor_for_1919_b",
            },
            "Helena learned she has a living adult New Orleans Bouchard collateral cousin named as mandatory Third Co-Executor of Clarisse's Gulf trust",
        )
        + "\n\nHELENA\n"
        "Adeline Bouchard? My grandmother never spoke a word about a surviving New Orleans branch! "
        "You mean there is a living adult Bouchard cousin right here in Louisiana whose signature "
        "is legally mandatory before December twenty-sixth, or our entire Gulf charter falls straight "
        "into Henri Delacroix and Sebastian Rochefort's hands?!\n\n"
        "LEMAIRE\n"
        "Strict Louisiana forced-heirship succession law, Mademoiselle Bouchard, wholly beyond "
        "Geneva's reach and completely free of any clever courtroom shortcuts. Without Adeline "
        "Bouchard's living heir signing beside you before December twenty-sixth, Maître Broussard "
        "cannot release that silver-chased key.\n\n"
        "DELACROIX\n"
        "And notice the graceful symmetry of the calendar, Katarina Petrova. Tomorrow at nine-forty "
        "Eastern, Antwerp's Sebastian Rochefort awaits Mademoiselle Helena inside Savannah's "
        "River Street Exchange for Dual-Chair Parity. Meanwhile, right here in New Orleans, "
        "Adeline Bouchard's living heir has spent the last ten days reading every Vienna and "
        "Savannah dispatch we forwarded to her Garden District parlor.\n\n"
        "GABRIEL\n"
        "You already reached Helena's New Orleans cousin before we even stepped off the plane, "
        "Henri. That is why you did not lose an ounce of sleep when Maître Broussard killed your "
        "sequestration motion this morning.\n\n"
        "BROUSSARD\n"
        "The inner cedar box and silver Gulf key remain locked under my parish seal until December "
        "twenty-fourth or joint sworn appearance of both Bouchard co-executors. Good afternoon, "
        "all of you; my vault closes at four."
    )

    beat_143 = {
        "turn_metadata": {
            "beat_id": 143,
            "scene_title": "The Inner Cedar Box of 1919-B",
            "location_id": "nola_royal_street_archive",
            "in_world_timestamp": "2026-12-18T21:40:00Z",
            "in_world_day_label": "Friday, Dec 18, 2026 - 3:40 PM CST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 25 minutes",
            "calendar_check": "Advances monotonically +2h 25m from Beat 142 (19:15 -> 21:40 UTC, Friday Dec 18, 2026 = 3:40 PM CST). 17h remain to Sat Dec 19 14:40 UTC Atlantic commissioner deadline.",
            "why_cut_here": "Delivers Season 3 Act I's seismic grounded civil-law twist: Clarisse Bouchard's inner cedar box reveals a silver-chased Gulf Sanctuary Key and a living adult New Orleans collateral cousin (Adeline Bouchard's heir) whose mandatory co-executor consent is required by Dec 26, whom Henri Delacroix has already been briefing for ten days!",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah needs the silver-chased Gulf Sanctuary Key and discharge of 1919-B by Dec 26; Delacroix already briefed Helena's unknown living Louisiana cousin to split Helena between New Orleans and Savannah.",
                    "what_if_they_fail": "Without Adeline Bouchard's living heir co-signing by Dec 26, Gulf quarantine jurisdiction escheats jointly to Delacroix's Syndicate and Rochefort's Antwerp house.",
                    "why_now": "Maître Broussard just unsealed the authentic 1919 holographic codicil seventeen hours before Savannah's 9:40 AM EST Dual-Chair hearing.",
                },
                "value_charge_flip": "bouchard_succession: two_way_legal_duel -> three_way_family_and_two_city_crucible",
                "active_opposition_and_clock": "trg_s3_nola_1919_bouchard_probate_dock (8 days to Dec 26; now requires Third Co-Executor joint wet-ink consent); trg_s3_atlantic_eighth_seat_governance_audit & trg_s3_atlantic_commissioner_reciprocity_veto (17h to Sat Dec 19 9:40 AM EST Dual-Chair panel).",
                "someone_behaves_badly": "Henri Delacroix reveals with silk-smooth Creole cruelty that he spent ten days poisoning the well with Helena's living New Orleans cousin before Helena even knew she had family in Louisiana.",
            },
            "core_problem": "IS: Clarisse Bouchard's 1919 trust requires joint wet-ink consent from a living adult New Orleans collateral cousin whom Delacroix already briefed, while Sebastian Rochefort waits in Savannah tomorrow at 9:40 AM EST; SHOULD: Katarina, Helena, and Gabriel must navigate a genuine bloodline mystery AND an Atlantic diplomatic siege simultaneously without compelling a single innocent mortal.",
            "pressure_and_dilemma": "Helena cannot ignore her own newly discovered living New Orleans cousin, nor can Savannah leave Sebastian Rochefort uncontested inside River Street Exchange tomorrow morning.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Inner cedar box revealed mandatory Third Co-Executor clause (living adult heir of Adeline Bouchard) under penalty of joint Quarter Syndicate / Antwerp Maritime Receivership on Dec 26.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "17h to Saturday 9:40 AM EST Dual-Chair Parity panel in Savannah.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_commissioner_reciprocity_veto",
                    "status": "active_latent",
                    "targets": ["npc_sebastian_rochefort", "npc_alois_gruber", "npc_mathilde_sternberg", "npc_helena", "pc_katarina"],
                    "interaction_or_collision": "Antwerp Maritime Receivership is explicitly named right inside Clarisse's 1919 escheat clause, welding Rochefort and Delacroix together across both cities.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "Adeline Bouchard's living adult New Orleans heir is mandatory Third Co-Executor of 1919-B",
                        "Henri Delacroix has been forwarding Vienna and Savannah dispatches to her Louisiana cousin for ten days",
                    ],
                    "falsely_believes": ["Her New Orleans cousin might refuse to meet her until next week's hearing"],
                    "hides": ["Startled emotional surge realizing she is not the last living Bouchard in America after all"],
                    "must_not_know": ["That her cousin is already stepping out toward St. Louis Cathedral asking specifically to speak alone with Helena at dusk"],
                },
                "npc_olivier_lemaire": {
                    "knows": [
                        "He is 100 percent uncompelled and keeping strict visual discipline clear of Katarina's gaze",
                        "The Third Co-Executor clause gives the Quarter Syndicate and Antwerp a lawful civil-law vise",
                    ],
                    "falsely_believes": ["Staying strictly formal and avoiding eye contact keeps him safe from Katarina Petrova"],
                    "hides": ["Sharp wounded pride determined to redeem himself in Delacroix's eyes"],
                    "must_not_know": ["What personal motive actually drives Adeline Bouchard's living heir once she meets Helena"],
                },
                "npc_simone_broussard": {
                    "knows": [
                        "Both the silver-chased Gulf Sanctuary Key and the 1919 holographic codicil remain sealed inside her vault until joint consent or Dec 24-26 trial",
                    ],
                    "falsely_believes": ["The newly revealed New Orleans heir will simply negotiate a standard forced-heirship settlement"],
                    "hides": ["Warm quiet sympathy for Helena learning about a living cousin in front of Henri Delacroix"],
                    "must_not_know": ["Anything supernatural about any person in the room"],
                },
            },
            "cause_and_effect": "Maître Broussard unbolts the inner cedar box revealing Clarisse Bouchard's 1919 holographic codicil and silver-chased Gulf Sanctuary Key -> Because release by Dec 26 requires joint wet-ink consent from Adeline Bouchard's living New Orleans heir whom Delacroix already briefed -> Helena, Katarina, and Gabriel return to Royal Street facing an impossible two-city choice at dusk.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_olivier_lemaire",
                    "obvious_cliche_reaction": "Act sheepish or immediately switch sides to help Katarina.",
                    "original_chosen_reaction": "Maintain icy, guarded eye-discipline after waking from compulsion and deliver Louisiana forced-heirship law with crisp, recovered professional menace.",
                    "new_light_reframe": "Shows a smart immortal opponent learning immediately from Katarina's eye-contact play rather than falling for the same trick twice.",
                    "voice_fingerprint_check": "Guarded, clipped, formal Creole jurist.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seeing Helena discover a living Bouchard relative in front of Henri Delacroix stirs fierce protective steadiness while noticing Lemaire carefully avoiding her eyes confirms New Orleans respects her reach.",
                    "whole_life_pressure": "Less than seventeen hours until Savannah's Dual-Chair Parity panel; must check Beatrice Moreau's Savannah line before dusk.",
                    "sensory_perceptions": {
                        "sight": "The silver-chased Gulf Sanctuary Key glinting cool inside aromatic dark cedar.",
                        "hearing": "The crisp click of Broussard's vault bolt securing the inner box again.",
                        "touch_and_kinesthetics": "Her Beat 59 palm scar resting calm beside Helena's tense forearm.",
                        "smell": "Aromatic cedar, old French rag paper, and winter rain.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Realizing Clarisse Bouchard never built a single vault without a second human safeguard."],
                    "emotions": {
                        "surface_emotion": "steady_watchful_poise",
                        "hidden_underlying_emotion": "sharp_protectiveness_over_helena_facing_a_poisoned_family_reunion",
                    },
                    "needs": ["Check Beatrice Moreau's Savannah wire at dusk", "Keep Helena grounded before whatever Henri Delacroix sends next"],
                    "intentions": "Await player move advancing to Friday twilight on their Royal Street balcony for Beat 144's Act I Cliffhanger.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Growing up believing she was the very last Bouchard custodian makes learning Adeline Bouchard's living heir sits ten minutes away in the Garden District hit straight beneath her ribs.",
                    "whole_life_pressure": "Torn directly between tomorrow's 9:40 AM EST Dual-Chair hearing in Savannah and meeting her own living Louisiana cousin.",
                    "sensory_perceptions": {
                        "sight": "Adeline Bouchard's steady 1919 cursive burned cleanly into her artist's memory.",
                        "hearing": "Royal Street bells chiming four o'clock as Broussard locks her vault.",
                        "touch_and_kinesthetics": "Her grandmother's Beat 1 sapphire brooch warm beneath her fingertips.",
                        "smell": "Cedar wood and damp French Quarter air.",
                        "taste": "Sharp vervain.",
                    },
                    "triggered_memories": ["Discovering her identical twin face in Katarina back in Beat 5, now echoed by discovering living family in Louisiana."],
                    "emotions": {
                        "surface_emotion": "composed_sovereign_concentration",
                        "hidden_underlying_emotion": "raw_shaken_curiosity_to_meet_adeline_bouchards_living_heir_in_person",
                    },
                    "needs": ["Hear Beatrice Moreau's evening report on Rochefort in Savannah", "Decide tonight how to reach her Louisiana cousin before Dec 26"],
                    "intentions": "Return to the Royal Street balcony parlor with Katarina and Gabriel and open Beatrice's Savannah bridge.",
                    "internal_monologue": "I have living family in New Orleans, and Henri Delacroix spent ten days telling her his version of Savannah and Vienna before I even knew her name. I am not letting him write that introduction.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seeing Antwerp Maritime Receivership inked straight into Clarisse's 1919 escheat clause clarifies the entire century-long chessboard in one cold flash.",
                    "whole_life_pressure": "Watching the wet twilight settle across Royal Street while Beatrice's encrypted handset begins ringing inside Katarina's coat.",
                    "sensory_perceptions": {
                        "sight": "Henri Delacroix stepping smoothly into an idling black town car down Royal Street.",
                        "hearing": "Beatrice Moreau's priority Savannah chime ringing twice.",
                        "touch_and_kinesthetics": "Cool dusk breeze lifting across wet stone.",
                        "smell": "Rain-washed cypress and chicory.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Watching Vienna's double-front trap lock tight on Eve of Conclave in Beat 112."],
                    "emotions": {
                        "surface_emotion": "granite_tactical_clarity",
                        "hidden_underlying_emotion": "fierce_resolve_refusing_to_let_antwerp_and_new_orleans_pull_helena_and_katarina_apart",
                    },
                    "needs": ["Answer Beatrice's priority Savannah call immediately at their Royal Street parlor"],
                    "intentions": "Get back upstairs to the encrypted speaker before six o'clock dusk.",
                    "internal_monologue": "Antwerp Maritime Receivership written straight into the 1919 escheat clause. That explains every penny of why Gruber, Rochefort, and Delacroix are moving on the exact same clock.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Ice-cold courtroom wrath as Sebastian Rochefort lays a freshly countersigned Joint Antwerp-New Orleans Gulf Tariff Stay right across her Savannah oak blotter at 6:45 PM EST.",
                    "whole_life_pressure": "Less than fifteen hours until tomorrow's 9:40 AM EST Dual-Chair Parity panel; Margot Beauchamp, Marcel, Raymond Cleary, and Lukas Steiner stand ready behind her rail.",
                    "sensory_perceptions": {
                        "sight": "Dual Antwerp-and-New-Orleans wax seals gleaming arrogant atop her oak blotter.",
                        "hearing": "Lukas Steiner sharply citing Georgia port precedence beside Margot Beauchamp.",
                        "touch_and_kinesthetics": "Iron gavel gripped solid in her palm.",
                        "smell": "Old oak, river damp, and hot black tea.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Standing on River Street Exchange steps at 1:15 AM repelling Dietrich Hofmann's federal courier in Beat 114."],
                    "emotions": {
                        "surface_emotion": "arctic_judicial_command",
                        "hidden_underlying_emotion": "urgent_alarm_needing_helena_or_sworn_proxy_by_940am_tomorrow",
                    },
                    "needs": ["Alert Katarina, Helena, and Gabriel immediately at 5:55 PM CST / 6:55 PM EST"],
                    "intentions": "Call New Orleans's encrypted parlor line right now with Celeste on the Geneva bridge.",
                    "internal_monologue": "Rochefort just dropped a Joint Antwerp-New Orleans Gulf Tariff Stay demanding Helena's physical seat or sworn Savannah proxy by nine-forty tomorrow morning. Pick up the wire, Katarina; both rivers just hit high tide at once.",
                    "offscreen_activity": "In Savannah's River Street Exchange chambers, Magistrate Beatrice Moreau logs Sebastian Rochefort's surprise Joint Antwerp-New Orleans Gulf Tariff Stay and rings Katarina and Helena's New Orleans parlor line with Celeste live from Geneva.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_143_script},
        "player_handoff": {
            "active_dilemma": "Clarisse Bouchard's inner cedar box revealed a living adult New Orleans Bouchard cousin whose mandatory co-executor consent is required by Dec 26 to prevent joint Quarter Syndicate and Antwerp receivership, right as Beatrice Moreau's priority Savannah chime rings.",
            "prompt": "Advancing two hours and fifteen minutes to Friday twilight at 5:55 PM CST (6:55 PM EST) on your lantern-lit Royal Street iron balcony overlooking damp cobblestones as Beatrice Moreau's urgent Savannah call collides head-on with a carriage stopping beneath your iron rail, how do you face Season 3 Act I's twin-river cliffhanger?",
        },
    }

    # =========================================================================
    # BEAT 144: Royal Street Iron Balcony - Two Rivers at Dusk (Season 3 Act I Cliffhanger!)
    # =========================================================================
    move_144 = (
        "Advancing two hours and fifteen minutes to Friday twilight at 5:55 PM CST (6:55 PM EST), "
        "fourteen hours and forty-five minutes before Savannah's Saturday morning Dual-Chair Parity "
        "panel, I step out onto our lantern-lit Royal Street iron balcony beside Sovereign Eighth "
        "Peer Helena and Gabriel holding Beatrice Moreau's live encrypted speaker. Listening razor-"
        "still with my Beat 59 scarred left palm resting steady on wet wrought iron as Beatrice, "
        "Celeste, and uncompelled Lukas Steiner report Sebastian Rochefort's surprise Joint "
        "Antwerp-New Orleans Gulf Tariff Stay on Savannah's bench, I look straight down to the damp "
        "cobbles below as Henri Delacroix's carriage lamp halts beneath our iron rail and a "
        "crimson-sealed Creole invitation climbs up to our parlor door."
    )

    beat_144_script = (
        "EXT. ROYAL STREET HOTEL IRON BALCONY - NEW ORLEANS - TWILIGHT (FRIDAY, DEC 18, 2026 - 5:55 PM CST / 6:55 PM EST)\n\n"
        "St. Louis Cathedral's six o'clock twilight bells gather across damp French Quarter slate. "
        "On the wet iron rail beside Gabriel's closed Beat 1 silver pocket watch, Beatrice Moreau's "
        "encrypted speaker crackles urgent from Savannah alongside Celeste's alpine wire from Geneva. "
        + sc(
            "W",
            "location",
            "river_street_exchange",
            50,
            {
                "atmosphere": "twilight_savannah_chambers_locked_in_antwerp_tariff_standoff",
                "access_security": "rochefort_antwerp_notaries_served_joint_gulf_tariff_stay_guarded_by_beatrice_and_uncompelled_savannah_circle",
            },
            "Sebastian Rochefort served a surprise Joint Antwerp-New Orleans Gulf Tariff Stay on Beatrice Moreau's Savannah bench fourteen hours before Dual-Chair Parity",
        )
        + "\n\nBEATRICE (V.O.)\n"
        "Listen fast, Helena and Katarina! Fourteen hours and forty-five minutes to nine-forty "
        "Eastern tomorrow, and Sebastian Rochefort just slapped a countersigned Joint Antwerp-New "
        "Orleans Gulf Tariff Stay onto my oak bench! Under Vienna-Antwerp reciprocity rules, if "
        "Savannah's Eighth Peer fails to appear physically inside River Street Exchange tomorrow "
        "morning OR lodge a verified sworn Savannah proxy on the record, Rochefort freezes all "
        "spring Atlantic tariff arbitration for ninety days and locks Gabriel's Austrian bar cold!\n\n"
        "LUKAS STEINER (V.O.)\n"
        "Doctor Beauchamp, Mister Marcel, Raymond, and I verified his notary stamps right here on "
        "the clerk's desk, Miss Helena! They are authentic Antwerp-Vienna seals, zero hotel forgery "
        "this time, though our Bay Street and Bull Street sanctuary deeds remain completely untouched!\n\n"
        "CELESTE (V.O.)\n"
        "Mathilde von Sternberg will hold the Dual-Chair gavel open until nine-forty sharp Eastern "
        "tomorrow, Katarina, not one second past. Either Helena boards tonight's Savannah flight, "
        "or one of you faces Antwerp alone across Beatrice's desk while the other stays in Louisiana!\n\n"
        "Directly below the iron magnolia balcony, a black French Quarter carriage halts beside the "
        "gaslamp. Henri Delacroix steps onto wet cobbles, tipping his charcoal hat cleanly up toward "
        "Katarina, Helena, and Gabriel as the hotel concierge taps softly at the open French doors "
        "carrying a crimson-waxed Creole calling card on silver. "
        + sc(
            "W",
            "object",
            "obj_adeline_bouchard_cathedral_summons",
            75,
            {
                "spatial_location": "nola_french_quarter_parlor_silver_tray",
                "physical_condition": "crimson_waxed_creole_card_from_adeline_bouchard_living_heir_requesting_helena_alone_at_st_louis_cathedral_steps",
                "ownership_possession": "delivered_to_helena_bouchard_at_friday_twilight",
            },
            "Adeline Bouchard's living New Orleans heir sent a crimson-waxed twilight summons asking specifically to meet Helena Bouchard alone at the St. Louis Cathedral steps",
        )
        + "\n\nHELENA\n"
        "Hold Geneva one second, Beatrice. Read this crimson card the concierge just handed me, "
        "Katarina, written in neat French Quarter ink: 'Cousin Helena, I am waiting alone beneath "
        "the lantern on the St. Louis Cathedral steps for thirty minutes. Come without Henri "
        "Delacroix, and come without Katarina Petrova. Decide tonight whether Savannah and New "
        "Orleans stand together or split our ancestor's key.'\n\n"
        "GABRIEL\n"
        "Two rivers at dusk, Katarina. Fourteen hours until Sebastian Rochefort calls Savannah's "
        "Dual-Chair roll in front of Beatrice Moreau and Lukas Steiner, eight days until December "
        "twenty-sixth decides Clarisse's Gulf trust, zero aliases left, and Helena's own living "
        "Louisiana cousin waiting under the cathedral lantern right now asking for Helena alone. "
        "Tell us cleanly: how do we split the night without handing either city to Vienna or "
        "Henri Delacroix?\n\n"
        "Six slow bronze strokes roll out from St. Louis Cathedral across wet iron magnolias as "
        "Henri Delacroix watches serenely from the gaslamp below.\n\n"
        "FADE OUT."
    )

    beat_144 = {
        "turn_metadata": {
            "beat_id": 144,
            "scene_title": "Two Rivers at Dusk",
            "location_id": "nola_french_quarter_parlor",
            "in_world_timestamp": "2026-12-18T23:55:00Z",
            "in_world_day_label": "Friday, Dec 18, 2026 - 5:55 PM CST / 6:55 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 15 minutes",
            "calendar_check": "Advances monotonically +2h 15m from Beat 143 (21:40 -> 23:55 UTC, Friday Dec 18, 2026 = 5:55 PM CST New Orleans / 6:55 PM EST Savannah). Exactly 14h 45m remain to Sat Dec 19 14:40 UTC Atlantic commissioner deadline; 7d 14h 45m remain to Sat Dec 26 14:40 UTC Orleans Parish outer cutoff.",
            "why_cut_here": "Closes Season 3 Act I (Chunk 11) on an electric, grounded HBO two-city diplomatic and gothic cliffhanger: Sebastian Rochefort's Joint Antwerp-New Orleans Tariff Stay demands Savannah representation in 14h 45m, while Helena's newly revealed living Louisiana cousin awaits beneath St. Louis Cathedral's lantern asking for Helena WITHOUT Katarina Petrova!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Rochefort wants to force Helena out of New Orleans or freeze Savannah's Atlantic arbitration in 14h 45m; Adeline Bouchard's living heir wants to judge Helena alone without Katarina's shadow in the next 30 minutes.",
                    "what_if_they_fail": "Missing Savannah's 9:40 AM EST Dual-Chair hearing locks spring Atlantic arbitration and Gabriel's Austrian bar; alienating Helena's Louisiana cousin hands Clarisse's Gulf trust to joint Syndicate/Antwerp receivership on Dec 26.",
                    "why_now": "Both clocks collide at Friday 6:00 PM twilight with zero innocent mortals compelled and zero aliases left.",
                },
                "value_charge_flip": "season_3_act_1_close: united_front -> taut_two_city_split_choice_at_cathedral_bells",
                "active_opposition_and_clock": "trg_s3_atlantic_eighth_seat_governance_audit & trg_s3_atlantic_commissioner_reciprocity_veto (14h 45m to Sat Dec 19 9:40 AM EST); trg_s3_nola_1919_bouchard_probate_dock (30-min cathedral window tonight; Dec 26 outer cutoff).",
                "someone_behaves_badly": "Henri Delacroix calmly parks his carriage beneath their Royal Street iron balcony in plain sight to watch Savannah sweat over a two-city trap.",
            },
            "core_problem": "IS: Sebastian Rochefort's authentic Antwerp-New Orleans Tariff Stay demands Savannah representation in 14h 45m while Helena's living New Orleans cousin refuses to meet Helena with Katarina present; SHOULD: Season 3 Act II (Chunk 12) must solve both Savannah's Dual-Chair Parity panel AND Helena's living Louisiana bloodline test cleanly in daylight without compelling a single mortal.",
            "pressure_and_dilemma": "Can Katarina trust Helena to walk alone to St. Louis Cathedral while Katarina and/or Gabriel fly back to Savannah to confront Sebastian Rochefort beside Beatrice Moreau, Margot, Marcel, Raymond, and Lukas Steiner?",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "319.25h / 504.0h elapsed; living New Orleans Third Co-Executor (Adeline Bouchard's heir) just summoned Helena alone to St. Louis Cathedral steps.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "321.25h / 336.0h elapsed (14h 45m remaining to Sat Dec 19 9:40 AM EST Dual-Chair Parity showdown in Savannah).",
                },
                {
                    "trigger_id": "trg_s3_atlantic_commissioner_reciprocity_veto",
                    "status": "firing",
                    "targets": ["npc_sebastian_rochefort", "npc_alois_gruber", "npc_mathilde_sternberg", "npc_helena", "pc_katarina"],
                    "interaction_or_collision": "Rochefort's Joint Antwerp-New Orleans Gulf Tariff Stay forces physical appearance or sworn Savannah proxy by 9:40 AM EST tomorrow or freezes spring Atlantic arbitration and Gabriel's Austrian bar.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "Sebastian Rochefort served an authentic Joint Antwerp-New Orleans Gulf Tariff Stay demanding her or a sworn proxy inside River Street Exchange by 9:40 AM EST tomorrow",
                        "Her living New Orleans cousin (Adeline Bouchard's heir) is waiting alone beneath St. Louis Cathedral's lantern right now asking to speak without Delacroix or Katarina",
                    ],
                    "falsely_believes": ["Her New Orleans cousin suspects Katarina solely because of Henri Delacroix's ten days of Vienna dispatches"],
                    "hides": ["Fierce twenty-six-year-old readiness to meet her living cousin face to face on her own sovereign terms"],
                    "must_not_know": ["What personal 1919 family heirloom or rival loyalty Adeline Bouchard's heir carries onto the cathedral steps"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Savannah's uncompelled circle (Beatrice, Margot, Marcel, Raymond, Lukas) verified Rochefort's Antwerp seals are genuine and Bull/Bay Street deeds stay inviolate",
                        "They have 14 hours and 45 minutes to answer Rochefort in Savannah while navigating Helena's cathedral meeting in New Orleans",
                    ],
                    "falsely_believes": ["Henri Delacroix is parked under the gaslamp purely to gloat"],
                    "hides": ["Rock-solid faith in Katarina and Helena solving both cities without reaching back for velvet masks"],
                    "must_not_know": ["Whether Adeline Bouchard's heir is truly unaligned or secretly testing both Savannah and the Syndicate"],
                },
                "npc_henri_delacroix": {
                    "knows": [
                        "Rochefort's Tariff Stay hit Beatrice Moreau's bench right on schedule as cathedral twilight struck six",
                        "Adeline Bouchard's living heir refused his escort too, insisting on speaking to Helena alone at St. Louis Cathedral",
                    ],
                    "falsely_believes": ["Splitting Helena and Katarina tonight will hand Antwerp and the Syndicate decisive leverage by sunrise"],
                    "hides": ["Tiny flicker of Creole unease because Adeline Bouchard's heir also barred Delacroix himself from the cathedral steps"],
                    "must_not_know": ["That Helena and Katarina already cleared every 1919 secret between them three days ago"],
                },
            },
            "cause_and_effect": "Rochefort serves a Joint Antwerp-New Orleans Gulf Tariff Stay demanding Savannah appearance in 14h 45m -> Because Adeline Bouchard's living Louisiana heir simultaneously summons Helena alone to St. Louis Cathedral for 30 minutes -> Season 3 Act I closes on a razor-taut twin-river cliffhanger launching Chunk 12.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Demand Katarina protect her or hesitate helplessly over the crimson card.",
                    "original_chosen_reaction": "Read her living cousin's exact condition aloud cleanly without flinching, treating the twin-river squeeze like an equal sovereign peer ready to choose her own ground.",
                    "new_light_reframe": "Elevates Helena's Season 3 arc from defending Savannah to actively uniting (or contesting) her wider Bouchard bloodline.",
                    "voice_fingerprint_check": "Direct, poised, unblinking Sovereign Eighth Peer.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Six o'clock bells over wet iron magnolias echo Beat 1 and Beat 128 across Forsyth Square, sharpening the quiet contrast between who she was alone and the circle standing with her now.",
                    "whole_life_pressure": "Thirty minutes on the St. Louis Cathedral lantern window; 14 hours and 45 minutes until Savannah's 9:40 AM EST Dual-Chair Parity panel.",
                    "sensory_perceptions": {
                        "sight": "Henri Delacroix's carriage lamp glowing gold on wet Royal Street cobbles beneath the balcony.",
                        "hearing": "St. Louis Cathedral's six slow bronze twilight strokes blending with Beatrice's quiet Savannah wire.",
                        "touch_and_kinesthetics": "Wet wrought iron cool beneath her Beat 59 scarred left palm; Beat 119 left-rib scar steady under dark wool.",
                        "smell": "Wet magnolia leaves, candle wax, and humid river dusk.",
                        "taste": "Clean evening air.",
                    },
                    "triggered_memories": ["Standing on Forsyth balcony in Beat 128 beside Helena and Gabriel as six o'clock rang across Savannah."],
                    "emotions": {
                        "surface_emotion": "razor_poised_sovereign_calm",
                        "hidden_underlying_emotion": "fierce_readiness_for_season_3_act_ii_two_city_strategy",
                    },
                    "needs": ["Decide with Helena and Gabriel who steps onto St. Louis Cathedral steps and who answers Sebastian Rochefort in Savannah by 9:40 AM EST"],
                    "intentions": "Await player move launching Season 3 Act II (Chunk 12, Beat 145).",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Notice that her unknown cousin barred BOTH Henri Delacroix AND Katarina — meaning this Louisiana Bouchard thinks strictly for herself, just like Clarisse.",
                    "whole_life_pressure": "Thirty minutes before the cathedral steps clear; must decide whether to walk over alone while Katarina takes Savannah's morning sworn proxy.",
                    "sensory_perceptions": {
                        "sight": "Crimson wax gleaming on the silver tray beside her own Beat 1 sapphire brooch.",
                        "hearing": "Six cathedral bells rolling across wet slate roofs.",
                        "touch_and_kinesthetics": "Marcel's German-silver dividers solid inside her wool coat pocket.",
                        "smell": "Wet magnolias and lemon vervain.",
                        "taste": "Dry twilight air.",
                    },
                    "triggered_memories": ["Choosing freely in Beat 7 to sit beside Katarina on her own terms rather than hiding in Charleston."],
                    "emotions": {
                        "surface_emotion": "luminous_unflinching_resolve",
                        "hidden_underlying_emotion": "electric_recognition_that_adeline_bouchards_heir_refused_delacroixs_escort_too",
                    },
                    "needs": ["Meet Adeline Bouchard's living heir beneath St. Louis Cathedral's lantern", "Ensure Savannah holds 9:40 AM EST tomorrow"],
                    "intentions": "Look straight to Katarina and Gabriel to lock their split-city plan before the sixth bell dies.",
                    "internal_monologue": "She told Henri Delacroix to stay off the cathedral steps too. That sounds like a real Bouchard. If Katarina flies tonight to hold Savannah's Dual-Chair seat beside Beatrice Moreau, I can look my own cousin in the eye right here.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Clicking his Beat 1 silver pocket watch shut beside Katarina's scarred palm anchors him completely as both rivers rise.",
                    "whole_life_pressure": "Checking flight times to Savannah and keeping eyes squarely on Delacroix's carriage below.",
                    "sensory_perceptions": {
                        "sight": "Henri Delacroix tipping his hat politely from wet Royal Street cobbles.",
                        "hearing": "Beatrice Moreau holding the Savannah wire steady from four states away.",
                        "touch_and_kinesthetics": "Warm steel watch lid smooth beneath his thumb.",
                        "smell": "Rain-damp jasmine and iron.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Swearing on Forsyth balcony ten days ago to walk through every front door together under open sky."],
                    "emotions": {
                        "surface_emotion": "steady_granite_command",
                        "hidden_underlying_emotion": "deep_quiet_pride_watching_both_women_refuse_to_blink_at_two_empires",
                    },
                    "needs": ["Coordinate tonight's cathedral safety watch and tomorrow's 9:40 AM EST Savannah defense"],
                    "intentions": "Stand ready for Katarina and Helena's Season 3 Act II opening decision.",
                    "internal_monologue": "Antwerp on Beatrice's doorstep, a living Bouchard cousin on the cathedral steps, and Henri Delacroix tipping his hat in the rain. Season Three just showed its real teeth.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sebastian_rochefort",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Crisp Flemish-Austrian triumph walking out of sunlit River Street Exchange toward River Street Hotel's Riverview Suite after laying down his Joint Tariff Stay.",
                    "whole_life_pressure": "Preparing his sworn Antwerp floor brief for tomorrow's 9:40 AM EST Dual-Chair Parity showdown.",
                    "sensory_perceptions": {
                        "sight": "Savannah's evening harbor lights reflecting past River Street Hotel's marble columns.",
                        "hearing": "Beatrice Moreau's quiet iron doors closing behind his two Antwerp notaries.",
                        "touch_and_kinesthetics": "Smooth gold cufflinks cold in Georgia river breeze.",
                        "smell": "Salt marsh and damp brick.",
                        "taste": "Dry Belgian gin waiting upstairs.",
                    },
                    "triggered_memories": ["Hearing Alois Gruber say Savannah's Eighth Peer cannot be in two cities at once."],
                    "emotions": {
                        "surface_emotion": "velvet_patrician_confidence",
                        "hidden_underlying_emotion": "keen_curiosity_whether_katarina_petrova_will_fly_straight_into_his_teeth_by_nine_forty_tomorrow",
                    },
                    "needs": ["Force default or win Dual-Chair leverage tomorrow at 9:40 AM EST in Savannah"],
                    "intentions": "Wait inside River Street Hotel's Riverview Suite for tomorrow morning's 9:40 AM EST panel.",
                    "internal_monologue": "Fourteen hours and forty-five minutes, Mademoiselle Bouchard. Stay in New Orleans chasing family ghosts, or fly north and leave your Louisiana cousin to Henri Delacroix. Either way, Antwerp collects tomorrow morning.",
                    "offscreen_activity": "Having served his Joint Antwerp-New Orleans Gulf Tariff Stay on Beatrice Moreau's bench, Sebastian Rochefort retires to River Street Hotel's Riverview Suite to await tomorrow's 9:40 AM EST Dual-Chair Parity panel.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_144_script},
        "player_handoff": {
            "active_dilemma": "Season 3 Act I Cliffhanger: Sebastian Rochefort's Joint Antwerp-New Orleans Tariff Stay demands Savannah representation in 14h 45m (Sat Dec 19 9:40 AM EST), while Adeline Bouchard's living Louisiana heir waits alone beneath St. Louis Cathedral's lantern right now for 30 minutes asking specifically to meet Helena WITHOUT Delacroix or Katarina.",
            "prompt": "Launching Season 3 Act II (Chunk 12, Beat 145): how do you, Helena, and Gabriel answer both rivers at once, deciding who meets Helena's newly discovered Louisiana cousin under St. Louis Cathedral's lantern tonight and who faces Sebastian Rochefort inside Savannah's River Street Exchange at 9:40 AM EST tomorrow?",
        },
    }

    return [
        (move_141, beat_141),
        (move_142, beat_142),
        (move_143, beat_143),
        (move_144, beat_144),
    ]


def build_chunk_11_beats() -> list[tuple[str, dict[str, Any]]]:
    """Assemble all 16 sequential Season 3 Act I beats (Beats 129-144)."""
    return (
        _build_beats_129_to_132()
        + _build_beats_133_to_136()
        + _build_beats_137_to_140()
        + _build_beats_141_to_144()
    )


def _append_custom_chunk11_qa(
    out_jsonl: Path, preserved_prior_curated: list[dict[str, Any]]
) -> int:
    """Preserve all prior curated Season 1-2 QA items and append rich Beat 1->144 cross-season
    multi-hop, trigger-collision, zero-mortal-compulsion, and Season 3 Act I QA items."""
    existing: list[dict[str, Any]] = []
    seen_questions: set[str] = set()
    if out_jsonl.exists():
        for ln in out_jsonl.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                row = json.loads(ln)
                existing.append(row)
                seen_questions.add(row.get("question", ""))

    next_id = len(existing) + 1
    custom_chunk11_items: list[dict[str, Any]] = [
        {
            "category": "season_3_buried_1919_truth_reveal",
            "target_entity": "pc_katarina",
            "evidence_beats": [7, 10, 73, 118, 119, 129, 131, 132, 140],
            "question": (
                "Trace the complete Beat 7 -> Beat 140 truth behind Katarina Petrova's October 1919 "
                "New Orleans Haus Bruckner credit slip, Gabriel's unburned 1919 'iron magnolias' letter, "
                "and Henri Delacroix's wet-ink Bourbon Street Silence Covenant."
            ),
            "ground_truth": {
                "october_1919_truth": "In Beat 131 under Helena's Bull Street raking lamp, Katarina revealed she did not borrow Haus Bruckner's coin in October 1919 to flee selfishly: when Henri Delacroix tipped off the Bourbon Street raid to burn Gabriel in daylight and seize Clarisse Bouchard's Gulf trust, Katarina secretly pledged Clarisse's Royal Street collateral behind a 100-year fideicommissum lock alongside her Haus Bruckner voucher to pay off Delacroix's bounty on Gabriel, signing Delacroix's wet-ink Silence Covenant to vanish before Tuesday and let Gabriel believe she preferred the fire escape.",
                "earned_friction_and_payoff": "Both Helena (reproaching Katarina for mortgaging Bouchard collateral without consent) and Gabriel (taking two hours by the river over 107 years of engineered hurt) refused cheap instant forgiveness in Beat 131 before reconciling in Beat 132. That candid confession completely disarmed Delacroix's private blackmail in Beat 134 and Beat 140.",
            },
        },
        {
            "category": "season_3_trigger_lifecycle_lemaire",
            "trigger_id": "trg_s3_lemaire_notarial_recusal_lock",
            "targets": ["npc_olivier_lemaire", "npc_henri_delacroix", "npc_helena"],
            "evidence_beats": [129, 134, 135, 139, 140, 141],
            "question": (
                "Audit the complete lifecycle of trg_s3_lemaire_notarial_recusal_lock across Beats 135-141, "
                "including why zero innocent mortals were touched, how it fired and collided with Exception 1, "
                "and how Helena dissolved it cleanly via Exception 2."
            ),
            "ground_truth": {
                "planting_beat_135": "Planted strictly on culpable 210-year-old Quarter Syndicate Senior Solicitor Olivier Lemaire outside the Royal Street Notarial Club (leaving uncompelled mortal Maître Simone Broussard and all Louisiana civilians 100% untouched), anchored in Lemaire's bruised 1848 Paris Civil Law pride after Delacroix treated him like a coffee clerk in Beat 134.",
                "firing_and_exception_1_beat_140": "When Delacroix ordered an ex parte five-minute Provisional Sequestration in Beat 139, Lemaire's rule fired in Beat 140, halting sequestration, reading Sebastian Rochefort's wet-ink 4% Gulf tariff assignment aloud, and wiring a certified copy straight to Beatrice Moreau. Delacroix countered by laying Katarina's authentic wet-ink October 1919 Silence Covenant in Lemaire's sightline, tripping Exception 1.",
                "clean_dissolution_beat_141": "Helena laid Clarisse Bouchard's 1790 brass seal beside Marcel's Beat 96 German-silver dividers on Maître Broussard's marble desk and spoke 'Acte Authentique, Royal Street, October 1919,' expiring trg_s3_lemaire_notarial_recusal_lock cleanly with zero residue while uncompelled Broussard denied sequestration on pure Louisiana Civil Code.",
            },
        },
        {
            "category": "season_3_multi_trigger_collision_audit",
            "trigger_id": "trg_s3_atlantic_commissioner_reciprocity_veto",
            "targets": ["npc_sebastian_rochefort", "npc_alois_gruber", "npc_mathilde_sternberg", "npc_helena", "pc_katarina"],
            "evidence_beats": [130, 136, 137, 140, 141, 142, 144],
            "question": (
                "Explain how trg_s3_atlantic_commissioner_reciprocity_veto collided live with "
                "trg_s3_nola_1919_bouchard_probate_dock, trg_s3_lemaire_notarial_recusal_lock, and "
                "trg_s3_atlantic_eighth_seat_governance_audit across Beats 137-144."
            ),
            "ground_truth": {
                "interlocked_pincer": "Planted in Beat 137 requiring Biennial Audit nominees to disclose Gulf equity before Dec 19, the veto carried Gruber's Exception 1 tying Savannah's standing to whether Orleans Parish granted Provisional Sequestration Friday morning. In Beats 140-141, Lemaire's rule leaked Rochefort's wet-ink 1919 Antwerp signature to Beatrice Moreau while uncompelled Maître Broussard denied sequestration, defeating Gruber's Exception 1.",
                "yes_but_reversal_beats_142_144": "In Beat 142 censured observer Celeste exercised Exception 2's parliamentary floor voice to disqualify Rochefort as sole commissioner, yet Grafin Mathilde von Sternberg refused unchecked Savannah subpoena power and invoked Emergency Dual-Chair Parity for Saturday 9:40 AM EST. Arriving physically in Savannah, Rochefort served a Joint Antwerp-New Orleans Gulf Tariff Stay in Beat 144 forcing Savannah representation within 14h 45m.",
            },
        },
        {
            "category": "zero_innocent_mortal_compulsion_season_3_act_1",
            "target_entity": "npc_simone_broussard",
            "evidence_beats": [129, 130, 133, 136, 139, 141, 143, 144],
            "question": (
                "Verify that zero innocent Savannah or New Orleans mortals were compelled across Beats 129-144 "
                "and trace how uncompelled Maître Simone Broussard, Lukas Steiner, Margot Beauchamp, Marcel, "
                "and Raymond Cleary drove decisive Season 3 Act I breakthroughs."
            ),
            "ground_truth": {
                "zero_mortal_compulsion_verified": "Across Beats 129-144 Katarina planted only one behavioral rule strictly on culpable 210-year-old Syndicate immortal Olivier Lemaire (and dissolved it cleanly in Beat 141). Uncompelled Lukas Steiner (using Ingrid's gray notebook) and Margot Beauchamp uncovered Rochefort Maritime's 4% R-M-19 Gulf tariff share (Beats 130, 136); uncompelled Raymond Cleary flagged Rochefort's River Street Hotel booking (Beat 136) and arrival (Beat 142); uncompelled Marcel (sling removed Dec 8) guarded Bay Street; and 100% uncompelled Orleans Parish notary Maître Simone Broussard denied Delacroix's Provisional Sequestration on pure Louisiana Civil Code (Beat 141).",
            },
        },
        {
            "category": "cross_season_prop_and_scar_continuity_1_to_144",
            "target_entity": "pc_katarina",
            "evidence_beats": [1, 6, 10, 59, 64, 96, 118, 119, 124, 129, 132, 138, 141, 144],
            "question": (
                "Verify every permanent Season 1-2 scar, cost, and physical callback preserved cleanly "
                "across Season 3 Act I (Beats 129-144)."
            ),
            "ground_truth": {
                "preserved_permanence": [
                    "Katarina Petrova bears both her Season 1 Beat 59 silver left-palm scar and her freshly knitted Season 2 Beat 119 silver-pin left-rib scar (Beats 129, 132, 138, 144) and stands strictly under her true legal name with zero aliases.",
                    "Gabriel retains his Beat 59 silver rib scar, his Beat 1 silver pocket watch, his Beat 7/10 unburned 1919 New Orleans letter (physically returned to New Orleans's iron magnolias in Beat 138), and his Beat 23 Austrian customs bar still logged until the First Biennial Audit clears (Beats 130, 142, 144).",
                    "Celeste de Montclair remains under her Beat 115/120 Two-Year Geneva Enforcement Censure, wielding parliamentary back-bench floor standing rather than unilateral warrants (Beats 130, 136, 137, 142).",
                    "Marcel's canvas shoulder sling came off Tuesday Dec 8 as stated in Beat 124 (Beat 129), while his Beat 96 German-silver dividers authenticated Clarisse's 1790 Volume Twelve match (Beat 133) and dissolved Lemaire's rule (Beat 141).",
                    "Beat 64's bolted brass sill forced Olivier Lemaire to knock openly at Forsyth Square (Beat 129), and Helena wears her Beat 1 sapphire brooch throughout New Orleans.",
                ]
            },
        },
        {
            "category": "season_3_act_1_adult_intimacy_pacing",
            "target_entity": "npc_gabriel",
            "evidence_beats": [10, 14, 62, 125, 127, 131, 132, 138],
            "question": (
                "Audit Chunk 11's two earned consensual adult sensual sequences (Beats 132 and 138) "
                "confirming 50% non-graphic soft-erotic prose, 50% crisp HBO fade-to-black, and thematic payoff."
            ),
            "ground_truth": {
                "intimacy_audit": "Beat 132 reconciles Beat 131's raw 1919 confession beside Forsyth gallery's hearth as Gabriel traces Katarina's newly knitted Beat 119 left-rib scar and she touches his Beat 59 silver rib line in unguarded parity, fading cleanly to Wednesday 7:15 AM departure. Beat 138 directly redeems Beat 10's 1919 letter ('meet me under the iron magnolias') on a rain-scented Royal Street French Quarter balcony in unhurried candlelit closeness, fading cleanly to Friday 7:40 AM morning reckoning as Maître Broussard's clerk warns of Delacroix's early bailiff arrival.",
            },
        },
        {
            "category": "season_3_act_1_cliffhanger_setup",
            "target_entity": "npc_helena",
            "evidence_beats": [142, 143, 144],
            "question": (
                "Summarize the twin-river cliffhanger closing Season 3 Act I in Beats 143-144 and the exact "
                "active trigger ledger entering Chunk 12 (Beats 145-160)."
            ),
            "ground_truth": {
                "cliffhanger": "In Beat 143 Maître Broussard unbolted the inner cedar deposit box of 1919-B revealing Clarisse Bouchard's silver-chased Gulf Sanctuary Key and a 1919 holographic codicil requiring joint sworn consent from Adeline Bouchard's living adult New Orleans heir as Third Co-Executor before Dec 26 (or Gulf quarantine rights escheat to joint Quarter Syndicate / Antwerp Maritime Receivership). In Beat 144 (Friday 5:55 PM CST / 6:55 PM EST), Sebastian Rochefort served a Joint Antwerp-New Orleans Gulf Tariff Stay on Beatrice Moreau's bench requiring Helena or a sworn Savannah proxy within 14h 45m (Sat Dec 19 9:40 AM EST), while Adeline Bouchard's living heir sent a crimson card summoning Helena alone to St. Louis Cathedral's steps for 30 minutes without Delacroix or Katarina.",
                "active_triggers_at_144": [
                    "trg_s3_nola_1919_bouchard_probate_dock (active - 8 days to Dec 26; 30-min cathedral window tonight)",
                    "trg_s3_atlantic_eighth_seat_governance_audit (active - 14h 45m to Sat Dec 19 9:40 AM EST Dual-Chair panel)",
                    "trg_s3_atlantic_commissioner_reciprocity_veto (active - 14h 45m to Sat Dec 19 9:40 AM EST; sole chair defeated, Dual-Chair Parity and Tariff Stay live)",
                ],
                "expired_in_chunk_11": [
                    "trg_s3_lemaire_notarial_recusal_lock (expired cleanly in Beat 141 via Exception 2)",
                ],
            },
        },
    ]

    for row in preserved_prior_curated + custom_chunk11_items:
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


def _write_chunk_12_handoff(engine: RPGStateEngine, out_path: Path) -> Path:
    """Emit chunk_12_handoff.md combining a crisp Season 3 Act I Complete Ledger & Act II
    Brief (Beats 145-160) with the deterministic Beat 144 folded world-state snapshot."""
    generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=12,
        beats_per_chunk=16,
        out_path=out_path,
    )
    base_md = out_path.read_text(encoding="utf-8")
    season3_act2_banner = """# Season 3 Act II Handoff Brief - *Magnolia Vault: The Velvet Alibi* (Chunk 12, Beats 145-160)

## Season 3 Act I Complete Ledger (Beats 129-144 Settled)
- **What Just Happened (Tuesday Dec 15 -> Friday Twilight Dec 18, 2026 - 5:55 PM CST / 6:55 PM EST):**
  - **The Twin Pincer & Unmasked October 1919 Truth (Beats 129-132):** Ten days after Beat 128, Quarter Syndicate Senior Solicitor **Olivier Lemaire** (210) knocked above Forsyth Square's Beat 64 bolted brass sill serving **Henri Delacroix's** accelerated Friday Dec 18 Louisiana inspection writ (Beat 129). On Beatrice Moreau's Geneva wire, censured parliamentary observer **Celeste** and **Grafin Mathilde von Sternberg** reported Director **Alois Gruber** nominated Antwerp maritime jurist **Sebastian Rochefort** (290) to chair Savannah's First Biennial Audit, while uncompelled **Lukas Steiner** (using Ingrid's gray notebook) and **Dr. Margot Beauchamp** traced cipher `R-M-19` tying Rochefort Maritime directly to 1919 Mississippi quarantine bonds (Beat 130). Under Helena's Bull Street raking lamp, Katarina spoke the buried **October 1919 New Orleans truth** aloud: she pledged Clarisse Bouchard's Royal Street vault behind a 100-year *fideicommissum* lock alongside her Haus Bruckner voucher to pay off Delacroix's daytime bounty on Gabriel, signing Delacroix's wet-ink **Bourbon Street Silence Covenant** to vanish before Tuesday (Beat 131). Absorbing Helena's sharp reproach and Gabriel's raw river walk without excuses, Gabriel and Katarina reconciled beside Forsyth's hearth before flying south (Beat 132).
  - **New Orleans Royal Street Archive & Two New Conditional Rules (Beats 133-138):** Earning 100% uncompelled Orleans Parish notary **Maître Simone Broussard's** respect strictly through Clarisse's 1790 brass seal and Marcel's Beat 96 German-silver dividers, Katarina and Helena froze unilateral partition jointly (Beat 133) and faced 380-year-old Creole magnate **Henri Delacroix** beneath Pirate's Alley's iron magnolias (Beat 134). Targeting strictly culpable immortal **Olivier Lemaire** (zero innocent Louisiana mortals touched!), Katarina planted **`trg_s3_lemaire_notarial_recusal_lock`** (Beat 135). After Margot, Lukas, Marcel, and Raymond verified Rochefort's 4% silent Gulf tariff share and flagged his River Street Hotel booking (Beat 136), Helena, Katarina, Beatrice, and Celeste entered **`trg_s3_atlantic_commissioner_reciprocity_veto`** onto Geneva's record while Gruber attached Exception 1 tying Savannah's veto to Friday's New Orleans vault (Beat 137). Beneath wet Royal Street iron magnolias, Katarina and Gabriel redeemed Beat 10's 1919 letter in unguarded candlelit closeness before waking to Broussard's warning that Delacroix arrived early with a parish bailiff (Beat 138).
  - **Live Multi-Trigger Collisions & Twin-River Cliffhanger (Beats 139-144):** When Delacroix pushed an *ex parte* Provisional Sequestration inside Broussard's vault (Beat 139), **`trg_s3_lemaire_notarial_recusal_lock` fired live**, wiring **Sebastian Rochefort's wet-ink 1919 signature** straight to Beatrice Moreau before Delacroix tripped Exception 1 with Katarina's 1919 Silence Covenant (Beat 140). Helena cleanly dissolved Lemaire's rule to **`expired`** via Exception 2 (*"Acte Authentique, Royal Street, October 1919"* beside Clarisse's seal and Marcel's dividers), and 100% uncompelled **Maître Broussard denied Provisional Sequestration** on strict Louisiana Civil Code (Beat 141). Celeste and Beatrice fired **`trg_s3_atlantic_commissioner_reciprocity_veto`** on Geneva's floor to strip Rochefort's sole chair, only for **Mathilde von Sternberg** to invoke **Emergency Dual-Chair Parity** for Saturday Dec 19 at 9:40 AM EST as Rochefort walked straight into Savannah's River Street Exchange (Beat 142). At 3:40 PM Broussard unbolted the **inner cedar deposit box of 1919-B**, revealing a **silver-chased Gulf Sanctuary Key** and a 1919 holographic codicil naming **Adeline Bouchard's living adult New Orleans heir** as mandatory **Third Co-Executor** by Dec 26 or Gulf quarantine rights escheat to joint Quarter Syndicate / Antwerp Receivership (Beat 143). At Friday 5:55 PM CST twilight, Rochefort served an authentic **Joint Antwerp-New Orleans Gulf Tariff Stay** demanding Helena or a sworn Savannah proxy within **14h 45m**, while Adeline Bouchard's living heir summoned Helena **alone** beneath **St. Louis Cathedral's lantern** for thirty minutes without Delacroix or Katarina (Beat 144)!

## Active Season 3 Triggers Entering Chunk 12 (Beat 145+)
1. **`trg_s3_atlantic_eighth_seat_governance_audit` (14h 45m left -> Saturday, Dec 19, 2026 - 9:40 AM EST / 14:40 UTC):** Dual-Chair Parity panel inside Savannah's River Street Exchange where Sebastian Rochefort's Joint Antwerp-New Orleans Gulf Tariff Stay tests Savannah's Eighth Seat and Gabriel's Austrian customs bar.
2. **`trg_s3_atlantic_commissioner_reciprocity_veto` (14h 45m left -> Saturday, Dec 19, 2026 - 9:40 AM EST / 14:40 UTC):** Rochefort's sole chair is dead; now colliding with Sternberg's Dual-Chair Parity and Rochefort's Tariff Stay demanding physical presence or sworn Savannah proxy by 9:40 AM EST.
3. **`trg_s3_nola_1919_bouchard_probate_dock` (8 days left -> Saturday, Dec 26, 2026; 30-min St. Louis Cathedral window TONIGHT):** Requires joint wet-ink consent from both Sovereign Eighth Peer Helena Bouchard AND living adult New Orleans collateral cousin (Adeline Bouchard's heir) to release the silver-chased Gulf Sanctuary Key and block Quarter Syndicate / Antwerp Receivership.
4. *(Retired cleanly in Chunk 11: `trg_s3_lemaire_notarial_recusal_lock` expired in Beat 141 via Exception 2; zero innocent mortals compelled!)*

## Permanent Costs & Hard Invariants Preserved Entering Chunk 12
- **Zero innocent Savannah or New Orleans mortals may be compelled** (Maître Simone Broussard, Margot Beauchamp, Marcel, Raymond Cleary, Lukas Steiner remain 100% uncompelled).
- **Katarina Petrova:** Permanent Beat 59 silver left-palm scar + newly knitted Beat 119 left-rib scar; zero aliases; standing openly under her true legal name.
- **Gabriel:** Beat 59 silver rib scar + Beat 23 Austrian customs bar remains logged until the First Biennial Audit clears.
- **Celeste de Montclair:** Serving her Two-Year Geneva Enforcement Censure (parliamentary observer floor voice only).
- **Viktor Novak permanently dead; Ludvik Kral permanently in double Austrian-Geneva iron.**

---

"""
    out_path.write_text(season3_act2_banner + base_md, encoding="utf-8")
    return out_path


def main() -> None:
    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    if engine.beat_count != 128:
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_10.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 128, (
        f"Expected Chunk 10 checkpoint at beat_count == 128, got beat_count == {engine.beat_count}."
    )

    # Preserve existing curated non-auto Season 1-2 QA items before export refreshes auto items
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

    beats = build_chunk_11_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 11 (Beats 129-144), got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_summaries: list[dict[str, Any]] = []

    for offset, (player_move, beat_json) in enumerate(beats, start=129):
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

    # Append crisp ~140-word Season 3 Act I chronicle summary for Chunk 11 (Beats 129-144)
    engine.arc_summaries.append({
        "chunk": 11,
        "beat_range": "129-144",
        "in_world_span": "2026-12-15T14:20:00Z -> 2026-12-18T23:55:00Z",
        "summary": (
            "Ten days after Vienna, Quarter Syndicate solicitor Olivier Lemaire knocked above "
            "Forsyth's bolted brass sill accelerating Orleans Parish 1919-B to Friday Dec 18, "
            "while Alois Gruber nominated Antwerp jurist Sebastian Rochefort to chair Savannah's "
            "First Biennial Audit and uncompelled Lukas Steiner and Margot Beauchamp tied Rochefort "
            "to 4% silent Gulf tariff equity. Unmasking October 1919 aloud (having pledged Clarisse "
            "Bouchard's Gulf vault to buy Gabriel's life off Henri Delacroix under a Silence "
            "Covenant), Katarina reconciled with Gabriel and flew south with Helena. Winning "
            "uncompelled notary Maître Simone Broussard on pure craft, Katarina planted "
            "trg_s3_lemaire_notarial_recusal_lock solely on culpable immortal Lemaire while Helena "
            "and censured Celeste locked trg_s3_atlantic_commissioner_reciprocity_veto onto Geneva's "
            "wire. Firing Lemaire's rule leaked Rochefort's wet-ink 1919 signature before Helena "
            "dissolved it cleanly and uncompelled Broussard denied sequestration; Celeste killed "
            "Rochefort's sole chair, yet Sternberg forced Dual-Chair Parity as Rochefort landed in "
            "Savannah with a Joint Tariff Stay and Clarisse's inner cedar box revealed a living "
            "Louisiana Third Co-Executor summoning Helena alone to St. Louis Cathedral at dusk."
        ),
    })

    # Save deterministic cumulative checkpoint (144 beats) and regenerate all exports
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
    total_qa_items = _append_custom_chunk11_qa(qa_path, preserved_curated)
    assert total_qa_items >= 430, f"Expected >= 430 benchmark QA items, got {total_qa_items}"

    handoff_path = _write_chunk_12_handoff(engine, OUT_DIR / "chunk_12_handoff.md")

    chunk_11_visible_words = sum(b["visible_words"] for b in beat_summaries)
    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")]
    expired_triggers = [tid for tid, tr in engine.triggers.items() if tr.status == "expired"]

    assert active_triggers == [
        "trg_s3_nola_1919_bouchard_probate_dock",
        "trg_s3_atlantic_eighth_seat_governance_audit",
        "trg_s3_atlantic_commissioner_reciprocity_veto",
    ], f"Unexpected active triggers at Beat 144: {active_triggers}"
    assert "trg_s3_lemaire_notarial_recusal_lock" in expired_triggers

    summary = {
        "status": "SUCCESS",
        "season_3_act_1_complete": True,
        "validation_errors": total_errors,
        "validation_warnings": total_warnings,
        "beat_count": engine.beat_count,
        "chunk_11_visible_words": chunk_11_visible_words,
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
            "chunk_12_handoff": str(handoff_path),
        },
        "per_beat": beat_summaries,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
