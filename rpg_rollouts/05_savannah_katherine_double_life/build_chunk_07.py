#!/usr/bin/env python3
"""Build, validate, fold, and export Chunk 7 - Season 2 Act I (Beats 65-80) of:
Magnolia Vault: The Velvet Alibi (05_savannah_katherine_double_life).

Season 2 Act I: The Vienna Auditor & The Seven-Star Watermark.
Resumes deterministically from the verified Chunk 6 Season 1 Finale checkpoint
(beat_count == 64) via RPGStateEngine.load_checkpoint(OUT_DIR) (auto-rebuilding via
build_chunk_06.py if beat_count != 64 for 100% reproducibility), advances 16 sequential
HBO-grade beats (Beats 65-80) with monotonic ISO timestamps, validates every beat with
0 errors and 0 warnings, saves cumulative world_state.json and beats.jsonl (80 beats),
and exports FULL_SCREENPLAY.fountain (zero em-dashes), benchmark_qa.jsonl (with rich
Season 1->2 distant-callback, trigger-collision, and Act I multi-hop QA items), and
chunk_08_handoff.md (Season 2 Act II handoff brief for Beats 81-96).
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


def _build_beats_65_to_68() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 65-68 (Twelve days after Season 1: Bouchard seven-star rag paper,
    Whitaker Maritime Archive & Dr. Margot Beauchamp, Geneva's 72-hour deposition notice,
    and Dr. Dietrich Hofmann + Lukas Steiner arriving eighteen days early)."""

    # =========================================================================
    # BEAT 65: Bull Street Studio - The Seven-Star Rag Paper (12-Day Season 2 Jump)
    # =========================================================================
    move_65 = (
        "Advancing twelve days after our twilight homecoming to Monday afternoon, November 23 at 2:15 PM, "
        "I step openly through the front courtyard gate of Helena's sunlit Bull Street restoration studio "
        "beside Gabriel, my permanent silver palm scar pale against the brass Forsyth house key in my hand. "
        "Joining Helena beside her raking lamp as Marcel steadies a tray of hot vervain tea in his canvas "
        "sling and Raymond Cleary spreads twelve days of estate archive ledgers across the oak bench, I ask "
        "Helena what her rag-paper fiber analysis traced behind the Bouchard seven-star watermark and check "
        "why Raymond keeps glancing down at his ringing telephone."
    )

    beat_65_script = (
        "INT. HELENA'S BULL STREET ART RESTORATION STUDIO - DAY (MONDAY, 2:15 PM)\n\n"
        "November sun slants across gold-leaf dust as Helena angles her raking lamp across the certified "
        "1790 Sanctuary Patent, her sapphire brooch gleaming crisp on her linen lapel. Marcel sets down a "
        "vervain tray one-handed, canvas sling strapped snug over his sprained left shoulder. "
        + sc(
            "W",
            "location",
            "savannah_art_restoration_studio",
            25,
            {
                "atmosphere": "sunlit_sovereign_magnolia_vault_workshop -> focused_season_two_archival_war_room",
            },
            "Twelve days after Tybee, Bull Street studio operates as Helena's sovereign archival workshop",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            50,
            {
                "location": "savannah_art_restoration_studio",
                "emotional": "electric_astonished_curiosity -> sharp_archival_breakthrough",
                "knowledge_gained": "1790_bouchard_seven_star_paper_was_milled_by_haus_bruckner_vienna_and_matches_whitaker_folio_1790_vii",
            },
            "Helena traced the seven-star Bouchard watermark to Haus Bruckner of Vienna and Savannah Folio 1790-VII",
        )
        + "\n\nHELENA\n"
        "Twelve quiet days finally paid off under the microscope, Katarina. That rag-paper watermark beside "
        "Vienna's seven-star crest reads Clarisse Bouchard, my grandmother's maiden line, pressed wet into "
        "the pulp itself before a single word of ink dried. Nobody forged an add-on after 1790.\n"
        "Even better, the linen-wire chain lines match one specific Viennese paper house: Haus Bruckner, "
        "Vienna. And Raymond just cross-indexed the Georgia shipping rolls from autumn 1790. A companion "
        "customhouse survey, Savannah Folio 1790-VII, sits three blocks over inside the Whitaker Maritime "
        "Archive under Chief Curator Margot Beauchamp.\n\n"
        "MARCEL\n"
        "Before everybody breaks out champagne, remind me why Vienna's banker-lawyers care about a rag "
        "watermark from George Washington's first term. My shoulder still aches when it rains, my caliper "
        "box is still sawdust, and I prefer knowing whether my Bay Street cellar owes rent to Austria.\n\n"
        "GABRIEL\n"
        "Not rent, Marcel. Precedence. If Clarisse Bouchard co-milled that 1790 charter on equal footing "
        "with Haus Bruckner, then Bull Street and Bay Street were never a colonial concession Vienna can "
        "audit back. They were chartered as a peer seat.\n\n"
        "Raymond Cleary stares down at a photograph lighting up his phone screen, then lays the handset "
        "cleanly beside his estate ledger. "
        + sc(
            "M",
            "person_or_agent",
            "npc_raymond_cleary",
            50,
            {
                "location": "savannah_art_restoration_studio",
                "emotional": "serene_self_authored_purpose -> razor_concierge_alertness",
                "knowledge_gained": "vienna_auditor_checked_into_river_street_hotel_early_under_surname_bruckner",
            },
            "Raymond's River Street Hotel bell-desk contact sent a photo showing Vienna's Auditor checked in eighteen days early under the surname Bruckner",
        )
        + "\n\nRAYMOND\n"
        "Bad news for our eighteen-day calendar cushion, Miss Katarina. My old bell captain down at River "
        "Street Hotel just texted me a snap of this morning's Riverview Suite register. Two Austrian "
        "gentlemen stepped off a private Charleston charter launch at eleven o'clock carrying diplomatic "
        "harbor credentials and brass notary tubes.\n"
        "They did not wait for December eleventh, and look at the suite name signed in fountain pen: "
        "Bruckner. Worse still, the younger attaché asked the concierge for directions to Whitaker Street "
        "twenty minutes ago.\n\n"
        "HELENA\n"
        "Margot Beauchamp closes the maritime reading room at four-thirty on Mondays. Grab your coat, "
        "Katarina; if Vienna's Auditor already sent his clerk after Savannah Folio 1790-VII, we are walking "
        "into Whitaker Archive right now under our own real names."
    )

    beat_65 = {
        "turn_metadata": {
            "beat_id": 65,
            "scene_title": "The Seven-Star Rag Paper",
            "location_id": "savannah_art_restoration_studio",
            "in_world_timestamp": "2026-11-23T14:15:00Z",
            "in_world_day_label": "Monday, Nov 23, 2026 - 2:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "11 days 20 hours 20 minutes",
            "calendar_check": "Advances monotonically +11d 20h 20m from Beat 64 (2026-11-11T17:55:00Z -> 2026-11-23T14:15:00Z, Monday Nov 23, 2026); 18 days remain until Vienna's Dec 11 audit deadline (290.92h / 720h elapsed).",
            "why_cut_here": "Cuts on Raymond's concierge photo proving Vienna's Auditor bypassed the 18-day cushion, booked River Street Hotel under the exact 1790 paper-mill surname Bruckner, and already dispatched his attaché toward Whitaker Maritime Archive.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena and Katarina want to examine Savannah Folio 1790-VII at Whitaker Maritime Archive before Vienna's Auditor locks it behind diplomatic privilege; Vienna wants the missing second half of the 1790 Founder's Ledger.",
                    "what_if_they_fail": "Vienna's Auditor seals Savannah's only local archival proof of Clarisse Bouchard's peer co-founder status.",
                    "why_now": "Vienna's junior attaché asked the River Street Hotel concierge for Whitaker Street twenty minutes ago.",
                },
                "value_charge_flip": "preparation_cushion: 18_days_calm_research -> immediate_race_to_whitaker_archive",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (290.92h / 720h) and trg_celeste_geneva_ninety_day_reckoning (290.92h / 2160h); Vienna's Auditor already ashore in Savannah.",
                "someone_behaves_badly": "Marcel grumbles dryly over his aching shoulder and ruined caliper box rather than pretending twelve quiet days erased Tybee's real physical costs.",
            },
            "core_problem": "IS: Savannah expected eighteen more quiet days before Director Alois Gruber's Auditor arrived; SHOULD: Helena and Katarina must beat Vienna's attaché to Whitaker Maritime Archive cleanly without compelling a single Savannah citizen.",
            "pressure_and_dilemma": "Moving fast openly risks exposing Helena's Bouchard watermark lead directly to Vienna's Auditor, yet hesitating lets Vienna seal Folio 1790-VII under diplomatic harbor customs.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "290.92h / 720.0h elapsed (18 days to Dec 11). Vienna's Auditor arrived early under the Haus Bruckner booking surname, compressing Savannah's archival timeline.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "290.92h / 2160.0h elapsed (78 days remaining). Celeste's Geneva preliminary deposition docket is currently in courier transit toward Beatrice Moreau's bench.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "The 1790 seven-star watermark names her ancestor Clarisse Bouchard on paper milled by Haus Bruckner of Vienna",
                        "Companion customhouse survey Savannah Folio 1790-VII sits at Whitaker Maritime Archive under Dr. Margot Beauchamp",
                        "Vienna's Auditor checked into River Street Hotel early under 'Bruckner'",
                    ],
                    "falsely_believes": ["Dr. Margot Beauchamp will warmly hand over Folio 1790-VII the moment Helena introduces Katarina"],
                    "hides": ["Quiet adrenaline knowing her grandmother's maiden name sits at the center of an international banking charter"],
                    "must_not_know": ["Savannah Folio 1790-VII points directly beneath Marcel's Bay Street cellar floor"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Katarina has stood openly under her real name for twelve peaceful days wearing zero masks",
                        "Vienna's Auditor registered under 'Bruckner' and already moved toward Whitaker Archive",
                    ],
                    "falsely_believes": ["The name Bruckner is merely a 1790 paper-mill reference rather than a direct link to Katarina's 1919 New Orleans credit slip"],
                    "hides": ["Alert protectiveness noting Katarina's steady palm beside her brass Forsyth key"],
                    "must_not_know": ["Dr. Dietrich Hofmann carries Katarina's original 1919 Haus Bruckner credit signature in his leather folio"],
                },
                "npc_marcel": {
                    "knows": [
                        "His sprained left shoulder still needs the sling and his 1890s caliper box is gone for good",
                        "Vienna's Auditor just landed eighteen days early at River Street Hotel",
                    ],
                    "falsely_believes": ["Bay Street cellar is completely untouched by the 1790 paper mystery"],
                    "hides": ["Quiet dry loyalty staying ready to guard Bull Street while Helena runs to Whitaker"],
                    "must_not_know": ["Folio 1790-VII places a joint Bouchard-Bruckner 1790 ballast vault directly beneath his Bay Street shelves"],
                },
                "npc_raymond_cleary": {
                    "knows": [
                        "His former River Street Hotel bell captain photographed two Austrians registering under 'Bruckner'",
                        "The younger Austrian attaché asked directions to Whitaker Street twenty minutes ago",
                    ],
                    "falsely_believes": ["Keeping a low profile in the Bull Street archive keeps him out of direct European crossfire"],
                    "hides": ["Sharp professional pride that his concierge network caught Vienna's landing inside three hours"],
                    "must_not_know": ["His memory of River Street Hotel ledger codes will soon face Lukas Steiner directly"],
                },
            },
            "cause_and_effect": "Twelve days of quiet restoration research link Helena's seven-star Bouchard watermark to Haus Bruckner and Whitaker's Folio 1790-VII -> Because Raymond's River Street Hotel contact reveals Vienna's Auditor arrived eighteen days early under 'Bruckner' and sent his attaché toward Whitaker Street -> Katarina, Helena, and Gabriel race immediately for Whitaker Maritime Archive.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcel",
                    "obvious_cliche_reaction": "Enthusiastically volunteer for another midnight adventure.",
                    "original_chosen_reaction": "Set down the vervain tray one-handed in his canvas sling and ask bluntly whether his cellar owes rent to Austria while reminding everyone his shoulder still aches.",
                    "new_light_reframe": "Honors Season 1's permanent physical costs and keeps Marcel grounded in blue-collar Savannah craft.",
                    "voice_fingerprint_check": "Dry, blunt, practical Bay Street antique dealer voice.",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "obvious_cliche_reaction": "Panic at hearing Europeans checked into his old hotel.",
                    "original_chosen_reaction": "Lay the bell captain's suite-register photograph cleanly on his new estate ledger with calm, crisp hospitality intelligence.",
                    "new_light_reframe": "Shows Raymond thriving as a free, self-authored estate archivist turning his past career into clean leverage.",
                    "voice_fingerprint_check": "Courteous, observant, poised Savannah archivist cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing the Viennese banking name Haus Bruckner strikes a crisp century-old memory of 1919 New Orleans shipping drafts, yet zero flight impulse follows.",
                    "whole_life_pressure": "Whitaker Maritime Archive closes at 4:30 PM; Vienna's attaché already has a twenty-minute head start.",
                    "sensory_perceptions": {
                        "sight": "Helena's sapphire brooch gleaming against pale linen beside the translucent seven-star watermark under raking light.",
                        "hearing": "Soft clink of ceramic teacups and distant trolley bells along Bull Street.",
                        "touch_and_kinesthetics": "Faint ridged silver scar across her left palm resting warm against the solid brass Forsyth house key.",
                        "smell": "Vervain tea, beeswax polish, and cedar folio dust.",
                        "taste": "Bitter herb steam.",
                    },
                    "triggered_memories": ["Signing a Haus Bruckner bill of exchange in 1919 New Orleans weeks before slipping her letter under Gabriel's door."],
                    "emotions": {
                        "surface_emotion": "composed_velvet_precision",
                        "hidden_underlying_emotion": "quiet_steel_satisfaction_standing_with_chosen_peers_instead_of_packing_passports",
                    },
                    "needs": ["Reach Dr. Margot Beauchamp at Whitaker Maritime Archive before Vienna's attaché seals Folio 1790-VII"],
                    "intentions": "Await player move advancing to Whitaker Maritime Archive.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Sovereign pride over Bull Street fuses with genuine detective heat tracing Clarisse Bouchard.",
                    "whole_life_pressure": "Still has two museum watercolor frames due back to the Telfair curator by Friday morning.",
                    "sensory_perceptions": {
                        "sight": "Crisp laid-paper chain lines glowing amber under her conservation lamp.",
                        "hearing": "Raymond tapping his phone cleanly onto oak.",
                        "touch_and_kinesthetics": "Smooth cotton gloves peeling off cleanly before she grabs her wool coat.",
                        "smell": "Old linen rag paper and fresh vervain.",
                        "taste": "Clean afternoon air.",
                    },
                    "triggered_memories": ["Pulling those two brass dowel pins out of her grandmother's oak frame twelve nights ago."],
                    "emotions": {
                        "surface_emotion": "brisk_focused_determination",
                        "hidden_underlying_emotion": "fierce_excitement_to_beat_vienna_through_real_savannah_craft",
                    },
                    "needs": ["Get inside Whitaker Archive before 4:30 PM", "Earn Margot Beauchamp's full cooperation honestly"],
                    "intentions": "Lock the certified 1790 patent safely inside her vault drawer and lead Katarina and Gabriel straight to Whitaker Street.",
                    "internal_monologue": "Bruckner checked in eighteen days early. Fine. Margot Beauchamp hates pushy diplomats more than humidity, so let Vienna try bullying her while we walk in through the front door.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Twelve peaceful days with Katarina settled his pulse deeper than a century of guarding secrets ever did, leaving him razor-sharp now.",
                    "whole_life_pressure": "Permanent silver rib scar still pulls slightly when he shrugs on his dark wool overcoat.",
                    "sensory_perceptions": {
                        "sight": "Katarina standing clear-eyed under afternoon sun with zero velvet mask left on.",
                        "hearing": "Marcel's dry chuckle as he adjusts his canvas sling.",
                        "touch_and_kinesthetics": "Cool smooth silver pocket watch resting steady inside his vest pocket.",
                        "smell": "Tea steam, oak rosin, and crisp November air.",
                        "taste": "Dark coffee lingering from noon.",
                    },
                    "triggered_memories": ["Clicking his silver watch shut on Forsyth porch twelve days ago welcoming her home."],
                    "emotions": {
                        "surface_emotion": "calm_watchful_steadiness",
                        "hidden_underlying_emotion": "quiet_pride_facing_vienna_as_equal_partners_in_daylight",
                    },
                    "needs": ["Keep watch on Whitaker Street for Austrian harbor attachés", "Protect Helena and Margot without breaking Savannah's peace"],
                    "intentions": "Walk out beside Katarina and Helena toward Whitaker Maritime Archive.",
                    "internal_monologue": "Eighteen days shaved to zero. Let us see what kind of gentleman Director Gruber sent from Vienna.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_dietrich_hofmann",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Immaculate Viennese archival patience masks keen curiosity about the woman who survived Prague's impeachment.",
                    "whole_life_pressure": "Jet-lagged only in his tailored wool cuffs; waiting for Magistrate Beatrice Moreau's 4:20 PM chambers slot.",
                    "sensory_perceptions": {
                        "sight": "Savannah River barges sliding slow past his River Street Hotel Riverview balcony.",
                        "hearing": "Soft porcelain clink as he pours black Austrian plum tea.",
                        "touch_and_kinesthetics": "Cool heavy brass Vienna notary ring resting smoothly on his right signet finger.",
                        "smell": "Plum leaf steam, cedar leather, and salt wind.",
                        "taste": "Dry dark tea.",
                    },
                    "triggered_memories": ["Filing Katarina Petrova's 1919 New Orleans Haus Bruckner credit voucher into Vienna's western vault."],
                    "emotions": {
                        "surface_emotion": "serene_scholarly_courtesy",
                        "hidden_underlying_emotion": "quiet_chessmaster_amusement_testing_savannahs_new_alliance",
                    },
                    "needs": ["Have Lukas Steiner verify whether Whitaker Archive still holds Folio 1790-VII", "Serve his formal audit inspection writ cleanly before Magistrate Moreau at 4:20 PM"],
                    "intentions": "Wait calmly on his balcony for Lukas Steiner's Whitaker report before walking down to River Street Exchange.",
                    "internal_monologue": "Prague brought knives and forged chisels to a port city built on deeds. How tedious. Let us inspect Savannah's maritime paper properly before sunset.",
                    "offscreen_activity": "From the Riverview Suite of River Street Hotel, Vienna Senior Legal Archivist Dr. Dietrich Hofmann drinks plum tea while reviewing Katarina's 1919 Haus Bruckner credit slip and preparing his 4:20 PM diplomatic inspection notice for Magistrate Beatrice Moreau.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_65_script},
        "player_handoff": {
            "active_dilemma": "Vienna's Auditor checked into River Street Hotel eighteen days early under the 1790 paper-mill surname Bruckner, and his attaché already headed toward Whitaker Maritime Archive where Savannah Folio 1790-VII sits.",
            "prompt": "Advancing fifty minutes to Monday 3:05 PM inside the cedar-lined Whitaker Maritime Archive alongside Helena and Gabriel, how do you win over prickly Chief Curator Dr. Margot Beauchamp cleanly without a single trace of compulsion?",
        },
    }

    # =========================================================================
    # BEAT 66: Whitaker Maritime Archive - The Curator of Whitaker Street
    # =========================================================================
    move_66 = (
        "Advancing fifty minutes to Monday afternoon at 3:05 PM inside the cedar-scented Whitaker Maritime "
        "Archive alongside Helena and Gabriel, I step forward openly under my true name, Katarina Petrova, "
        "keeping my hands calmly visible on the brass reading-room rail with zero eye-contact tricks. "
        "Greeting sharp-eyed Chief Curator Dr. Margot Beauchamp directly, I acknowledge that Chatham County "
        "rumors about last week's harbor racket probably left her wary of European visitors, ask straight "
        "what Vienna's junior customs attaché demanded from her twenty minutes ago, and let Helena place "
        "her verified Bouchard rag-paper fiber notes beside the desk on pure archival merit."
    )

    beat_66_script = (
        "INT. WHITAKER MARITIME PRESERVATION ARCHIVE - DAY (MONDAY, 3:05 PM)\n\n"
        "Tall mahogany map cabinets line the hushed reading room. Dr. Margot Beauchamp, fifty-four, drops "
        "her tortoiseshell reading glasses onto their silk cord and eyes Katarina coolly over a locked "
        "brass vitrine. "
        + sc(
            "W",
            "location",
            "whitaker_maritime_archive",
            50,
            {
                "atmosphere": "hushed_cedar_maritime_archive_on_defensive_alert",
                "access_security": "folio_1790_vii_held_under_curator_margot_beauchamp_lock",
            },
            "Katarina, Helena, and Gabriel arrived at Whitaker Maritime Archive minutes after Vienna attaché Lukas Steiner",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_margot_beauchamp",
            50,
            {
                "location": "whitaker_maritime_archive",
                "age": 54,
                "role": "mortal_chief_curator_whitaker_maritime_archive",
                "emotional": "prickly_territorial_skepticism -> guarded_craftsman_respect",
                "knowledge_gained": "helena_holds_authentic_1790_bouchard_rag_paper_analysis_while_vienna_attache_steiner_tried_to_seal_folio_1790_vii",
            },
            "Dr. Margot Beauchamp bristled at Katarina's rumor-dogged reputation before honoring Helena's genuine archival credentials",
        )
        + "\n\nMARGOT\n"
        "Save the polite gallery charm, Miss Petrova. Savannah is a small port, and everybody on Factors "
        "Walk heard how Czech shipping racketeers tore up Tybee dock twelve days ago looking for your name. "
        "Twenty minutes ago a stiff Austrian lawyer named Lukas Steiner marched past my front desk waving "
        "a Viennese harbor customs letter demanding exclusive diplomatic custody of Savannah Folio 1790-VII.\n"
        "I told Mister Steiner to come back with a Georgia Superior Court seal or buy a postcard in the "
        "gift shop. Now tell me plainly why I should unlock that cedar drawer for your party instead of "
        "showing all three of you the sidewalk.\n\n"
        "HELENA\n"
        "Because you trained me on 1790 rag-fiber chain lines four years ago, Margot, and you know I would "
        "never walk an outsider into your reading room over gossip. Look at my microscope rubbing from my "
        "grandmother's certified Bull Street deed. Clarisse Bouchard's surname is water-pressed inside "
        "Haus Bruckner linen right beside seven stars. Whoever sent Lukas Steiner wants to bury Savannah's "
        "own founder record before anybody here reads it.\n\n"
        "Margot studies Helena's crisp pencil rubbing under her desk lamp for five quiet seconds, then "
        "clicks her brass cabinet key cleanly and lays open a heavy calfskin ledger dated 1790. "
        + sc(
            "W",
            "object",
            "obj_savannah_folio_1790_vii",
            75,
            {
                "spatial_location": "whitaker_maritime_archive_reading_table",
                "physical_condition": "authentic_1790_customhouse_survey_mapping_bouchard_bruckner_bay_street_foundation_vault",
                "ownership_possession": "held_in_public_custody_by_dr_margot_beauchamp",
            },
            "Dr. Margot Beauchamp opened Savannah Folio 1790-VII revealing the 1790 Bouchard-Bruckner cornerstone vault beneath Bay Street Lot Four",
        )
        + "\n\nMARGOT\n"
        "Good Lord, Helena, those chain-line intervals are dead identical to page fourteen of Folio 1790-VII. "
        "Look at the colonial surveyor's margin note in iron-gall ink: 'Joint Ballast Cornerstone, laid "
        "November 1790 by Clarisse Bouchard and Haus Bruckner, Vienna, beneath Bay Street Warehouse Lot "
        "Four.' That is Marcel's antique cellar down by Factors Walk.\n\n"
        "GABRIEL\n"
        "Not just a cornerstone, Doctor Beauchamp. Read the surveyor's receipt line underneath it: 'Duplicate "
        "co-founder copper rubbing sealed inside dry cistern wall; second parchment half retained in Vienna.' "
        "That is why Austria's Auditor landed eighteen days early.\n\n"
        "MARGOT\n"
        "Well, Magistrate Beatrice Moreau's clerk just called my front desk two minutes before you walked "
        "in, Miss Petrova. She says a white wax courier pouch from Geneva landed on the Magistrate's bench "
        "requiring your personal signature at four-twenty sharp. And Mister Steiner left here heading "
        "straight for River Street Exchange with his boss."
    )

    beat_66 = {
        "turn_metadata": {
            "beat_id": 66,
            "scene_title": "The Curator of Whitaker Street",
            "location_id": "whitaker_maritime_archive",
            "in_world_timestamp": "2026-11-23T15:05:00Z",
            "in_world_day_label": "Monday, Nov 23, 2026 - 3:05 PM",
        },
        "author_simulation": {
            "time_step_duration": "50 minutes",
            "calendar_check": "Advances monotonically +50 minutes from Beat 65 (14:15 -> 15:05 UTC, Monday Nov 23, 2026); crisp mid-afternoon inside Whitaker Maritime Archive.",
            "why_cut_here": "Cuts the instant Folio 1790-VII maps the hidden 1790 Bouchard-Bruckner co-founder copper plate beneath Marcel's Bay Street cellar—while Beatrice's clerk summons Katarina to River Street Exchange at 4:20 PM for Geneva's formal deposition writ as Vienna's Auditor walks into the exact same building.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Helena want Dr. Margot Beauchamp to open Savannah Folio 1790-VII voluntarily on pure craft merit; Margot wants to protect her archive from foreign legal meddlers.",
                    "what_if_they_fail": "They lose the location of the 1790 Bouchard co-founder proof before Vienna's Auditor serves his inspection order at 4:20 PM.",
                    "why_now": "Lukas Steiner already left Whitaker Archive twenty minutes earlier heading straight for Beatrice Moreau's chambers.",
                },
                "value_charge_flip": "archival_access: blocked_by_skepticism -> bay_street_vault_coordinates_unlocked_as_vienna_and_geneva_collide",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (291.75h / 720h) and trg_celeste_geneva_ninety_day_reckoning (291.75h / 2160h); 4:20 PM River Street Exchange convergence.",
                "someone_behaves_badly": "Dr. Margot Beauchamp openly confronts Katarina with blunt Savannah skepticism over her Tybee reputation before agreeing to unlock the ledger strictly for Helena's craft.",
            },
            "core_problem": "IS: Margot Beauchamp distrusts European outsiders and Lukas Steiner already tried to impound Folio 1790-VII; SHOULD: Katarina wins real local allies through honest standing and Helena's earned craft rather than mental compulsion.",
            "pressure_and_dilemma": "Both Geneva's formal deposition notice and Vienna's Auditor converge at River Street Exchange at 4:20 PM, leaving zero time to open Marcel's Bay Street cistern before facing Dr. Dietrich Hofmann face to face.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "291.75h / 720.0h elapsed. Hard invariant honored cleanly (zero compulsion on Margot Beauchamp). Folio 1790-VII reveals the 1790 co-founder copper plate lies beneath Marcel's Bay Street cellar.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "291.75h / 2160.0h elapsed. Geneva's formal white-wax deposition notice just arrived on Beatrice Moreau's bench requiring Katarina Petrova at 4:20 PM sharp.",
                },
            ],
            "who_knows_what": {
                "npc_margot_beauchamp": {
                    "knows": [
                        "Lukas Steiner demanded exclusive Viennese diplomatic custody of Savannah Folio 1790-VII twenty minutes earlier",
                        "Helena's Bouchard watermark chain lines match Folio 1790-VII page fourteen mapping a 1790 cornerstone vault beneath Marcel's Bay Street Lot Four",
                        "Beatrice Moreau's clerk requested Katarina at River Street Exchange for a Geneva courier pouch at 4:20 PM",
                    ],
                    "falsely_believes": ["The entire dispute is a high-stakes international estate and historic-property probate war between Austrian merchant banks and Savannah families"],
                    "hides": ["Sharp delight watching a twenty-six-year-old former apprentice spot chain-line proof that baffled older scholars"],
                    "must_not_know": ["Vampires, immortal Seven Houses, or supernatural compulsion exist"],
                },
                "npc_helena": {
                    "knows": [
                        "Clarisse Bouchard and Haus Bruckner jointly laid a 1790 cornerstone cistern holding a duplicate copper rubbing plate directly beneath Marcel's Bay Street cellar",
                        "Lukas Steiner already left Whitaker Archive to join Vienna's Auditor at River Street Exchange",
                    ],
                    "falsely_believes": ["Finding the copper plate tonight beneath Bay Street will settle Clarisse Bouchard's peer status quickly"],
                    "hides": ["Fierce satisfaction earning Margot's trust completely without a drop of Katarina's old magic"],
                    "must_not_know": ["The bottom corner of the Bay Street copper plate is sheared off and matches a hidden Customhouse Annex cedar crate"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Bay Street Lot Four holds the duplicate 1790 co-founder copper plate",
                        "Both Geneva's deposition writ and Vienna's Auditor wait at Beatrice Moreau's chambers at 4:20 PM",
                    ],
                    "falsely_believes": ["Beatrice's chambers will give them a straightforward formal briefing before Vienna pushes hard"],
                    "hides": ["Wary calculation noting how smoothly Vienna's Auditor timed his arrival right beside Geneva's courier"],
                    "must_not_know": ["Dr. Dietrich Hofmann intends to leverage Katarina's Geneva open testimony to attach her 1919 Haus Bruckner surety"],
                },
            },
            "cause_and_effect": "Helena earns Margot Beauchamp's uncompelled archival trust on pure conservation craft -> Because Margot unlocks Folio 1790-VII exposing the 1790 Bouchard-Bruckner copper plate hidden beneath Marcel's Bay Street cellar just as Beatrice's clerk calls about Geneva's white-wax courier -> Katarina, Gabriel, and Helena head straight to River Street Exchange for a 4:20 PM three-way collision.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_margot_beauchamp",
                    "obvious_cliche_reaction": "Immediately fawn over Katarina and hand over every locked archive.",
                    "original_chosen_reaction": "Call out Katarina's Tybee rumor trail bluntly, boast crisply about sending Lukas Steiner to the gift shop, and unlock Folio 1790-VII solely because Helena's laid-paper craft holds up under a desk lamp.",
                    "new_light_reframe": "Establishes authentic Savannah preservationist grit and shows why Katarina's new alliance wins doors her old velvet masks could only pick.",
                    "voice_fingerprint_check": "Tart, erudite, fiercely local Georgia historical curator cadence.",
                },
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Apologize nervously for bringing Katarina inside.",
                    "original_chosen_reaction": "Anchor the room squarely on her own four-year conservation pedigree with Margot and lay the Bouchard fiber rubbing straight under the lamp.",
                    "new_light_reframe": "Cements Helena as an equal partner driving Season 2's investigation rather than a sidekick.",
                    "voice_fingerprint_check": "Clear, craftsman-focused, unintimidated Savannah poise.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Taking Margot Beauchamp's blunt Savannah scolding without reaching for a single glamour or sharp word feels surprisingly clean, like standing on dry stone.",
                    "whole_life_pressure": "One hour and fifteen minutes before Beatrice Moreau's 4:20 PM chambers appointment; Marcel needs warning about his Bay Street cellar.",
                    "sensory_perceptions": {
                        "sight": "Brown iron-gall 1790 survey ink curving cleanly across thick rag vellum under Margot's brass desk lamp.",
                        "hearing": "Soft ticking of the archive wall regulator and distant footfalls along Whitaker Street.",
                        "touch_and_kinesthetics": "Cool brass reading-room rail steady beneath her scarred left palm.",
                        "smell": "Aged calfskin bindings, cedar drawers, and dry paper dust.",
                        "taste": "Clean dry archive air.",
                    },
                    "triggered_memories": ["Standing in Marcel's cellar twelve nights ago using compulsion to bend a room instead of watching Helena's honest craft open a locked cabinet."],
                    "emotions": {
                        "surface_emotion": "cool_receptive_poise",
                        "hidden_underlying_emotion": "sharp_quiet_appreciation_for_margot_beauchamps_backbone",
                    },
                    "needs": ["Alert Marcel and Raymond to keep Bay Street locked tight until nightfall", "Face Geneva's deposition writ and Vienna's Auditor at 4:20 PM"],
                    "intentions": "Await player move advancing to 4:20 PM at River Street Exchange.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_margot_beauchamp",
                    "entity_type": "human",
                    "unconscious_effects": "Protective fierceness over Chatham County's colonial archives outweighs polite Southern pleasantries.",
                    "whole_life_pressure": "Humidity gauge on the north map case is reading two points high and needs silica trays swapped before 4:30 PM closing.",
                    "sensory_perceptions": {
                        "sight": "Helena's sharp pencil chain-line tracing lining up dead even with Folio 1790-VII.",
                        "hearing": "Katarina standing calmly without interrupting once.",
                        "touch_and_kinesthetics": "Warm brass cabinet key swinging on her index finger.",
                        "smell": "Cedar oil and old rag paper.",
                        "taste": "Mint lozenge.",
                    },
                    "triggered_memories": ["Telling a pushy New York auction scout to leave her reading room in 2018 over an 1812 cotton manifest."],
                    "emotions": {
                        "surface_emotion": "brisk_crusty_authority",
                        "hidden_underlying_emotion": "grudging_curiosity_about_what_vienna_really_wants_under_bay_street",
                    },
                    "needs": ["Keep Folio 1790-VII locked safely inside Georgia public custody", "See if Helena actually finds that 1790 copper rubbing plate"],
                    "intentions": "Copy the exact Lot Four ballast coordinates neatly onto a plain index card for Helena before locking the cabinet back up.",
                    "internal_monologue": "That Austrian boy Steiner had nerve waving foreign customs stationery in my library. Whatever Helena's family built under Bay Street in 1790 belongs in Savannah daylight, not Vienna's cellar.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Craftsman's focus lights up completely realizing Marcel's own cellar holds Clarisse Bouchard's 1790 copper plate.",
                    "whole_life_pressure": "Needs to text Marcel and Raymond right outside on Whitaker steps so nobody opens Bay Street's cellar door to strangers.",
                    "sensory_perceptions": {
                        "sight": "Clarisse Bouchard's name written in crisp 1790 colonial surveyor's script right beside Haus Bruckner.",
                        "hearing": "Margot clicking the heavy brass cabinet latch cleanly.",
                        "touch_and_kinesthetics": "Cool crisp edge of Margot's handwritten coordinate card slipping into her coat pocket.",
                        "smell": "Old vellum and cedar.",
                        "taste": "Clean dry air.",
                    },
                    "triggered_memories": ["Standing in Marcel's cellar checking the 1790 oak frame pins twelve days ago never dreaming a second vault sat right beneath her boots."],
                    "emotions": {
                        "surface_emotion": "sharp_quiet_resolve",
                        "hidden_underlying_emotion": "thrilling_clarity_that_savannahs_history_is_bigger_than_anyone_knew",
                    },
                    "needs": ["Get to River Street Exchange by 4:20 PM", "Inspect Marcel's cellar wall tonight with Raymond and Marcel"],
                    "intentions": "Thank Margot warmly and stride down Whitaker toward River Street Exchange beside Katarina and Gabriel.",
                    "internal_monologue": "Under Marcel's Bay Street cellar this whole time. Wait until Marcel hears Austria thinks it owns his flagstones.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_lukas_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "Stung Austrian legal pride after Margot Beauchamp brushed off his customs letter drives him to draft an aggressive harbor hold.",
                    "whole_life_pressure": "Blister rubbing his right heel from brand-new Viennese calfskin oxfords on Savannah cobblestones.",
                    "sensory_perceptions": {
                        "sight": "Beatrice Moreau's heavy oak clerk door at River Street Exchange looming ahead.",
                        "hearing": "Dr. Dietrich Hofmann's silver-headed cane tapping a calm, unhurried rhythm beside him.",
                        "touch_and_kinesthetics": "Stiff red-ribboned customs port hold tucked neatly inside his slim leather briefcase.",
                        "smell": "River silt and damp brick.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Graduating top of his appellate seminar in Graz only to be treated like a courier by Vienna's senior archivists."],
                    "emotions": {
                        "surface_emotion": "stiff_bureaucratic_composure",
                        "hidden_underlying_emotion": "prickly_determination_to_prove_his_customs_hold_can_corner_savannah",
                    },
                    "needs": ["Prove himself indispensable to Dr. Hofmann inside Magistrate Moreau's chambers"],
                    "intentions": "Escort Dr. Dietrich Hofmann cleanly up the River Street Exchange stairs for their 4:20 PM formal entry.",
                    "internal_monologue": "That provincial librarian thought telling me to buy a postcard was witty. Let us see how witty she feels once Port Customs freezes every unindexed crate on Whitaker and Bay Street.",
                    "offscreen_activity": "After Margot Beauchamp turns him away from Whitaker Maritime Archive, Vienna attaché Lukas Steiner drafts an aggressive Customs Port Hold and escorts Dr. Dietrich Hofmann up the stairs of River Street Exchange for 4:20 PM.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_66_script},
        "player_handoff": {
            "active_dilemma": "Folio 1790-VII just mapped Clarisse Bouchard's duplicate 1790 co-founder copper plate beneath Marcel's Bay Street cellar, yet Geneva's formal deposition notice and Vienna's Auditor both await you at River Street Exchange at 4:20 PM.",
            "prompt": "Advancing one hour and fifteen minutes to Monday 4:20 PM inside Magistrate Beatrice Moreau's River Street Exchange chambers, how do you receive Henrik Lindholm's formal Geneva deposition writ as Vienna's Auditor knocks on the oak door?",
        },
    }

    # =========================================================================
    # BEAT 67: River Street Exchange - The Geneva Deposition & The Silver-Headed Cane
    # =========================================================================
    move_67 = (
        "After texting Marcel and Raymond to keep Bay Street cellar bolted tight until tonight, I advance "
        "one hour and fifteen minutes to Monday afternoon at 4:20 PM inside Magistrate Beatrice Moreau's "
        "chambers at River Street Exchange beside Gabriel and Helena. Reading Senior Assessor Henrik "
        "Lindholm's white-waxed Geneva deposition notice requiring Katarina Petrova to file sworn open "
        "testimony within seventy-two hours for Celeste's High Council seat, I keep my scarred left hand "
        "steady on the oak table as three crisp cane knocks strike the corridor door and Vienna's Auditor "
        "steps formally into Savannah."
    )

    beat_67_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - DAY (MONDAY, 4:20 PM)\n\n"
        "Late afternoon harbor light stripes Beatrice Moreau's oak blotter beside Henrik Lindholm's crisp "
        "white Geneva deposition writ. Beatrice taps the blue seventy-two-hour attestation seal with one "
        "pen tip. "
        + sc(
            "M",
            "person_or_agent",
            "npc_beatrice_moreau",
            50,
            {
                "location": "river_street_exchange",
                "emotional": "razor_procedural_urgency -> austere_diplomatic_vigilance",
                "knowledge_gained": "geneva_issued_72h_sworn_deposition_notice_for_katarina_petrova_as_vienna_auditor_dietrich_hofmann_arrives_early",
            },
            "Beatrice delivered Geneva's 72-hour sworn deposition notice just as Vienna Auditor Dr. Dietrich Hofmann arrived at chambers",
        )
        + "\n\nBEATRICE\n"
        "Read line four carefully, Katarina. Senior Assessor Henrik Lindholm set a formal seventy-two-hour "
        "deposition window expiring Thursday at four-twenty. To lock Geneva's moderate bench behind Celeste "
        "before Vienna hardliners call a strip-vote, you must sign sworn testimony under your own legal "
        "name, Katarina Petrova, attesting to the 1714 Hradcany forgery without diplomatic pseudonym.\n\n"
        "Three measured knocks strike the tall oak door with brass-and-silver cadence. Beatrice raises one "
        "hand and the clerk opens the leaf.\n\n"
        "Dr. Dietrich Hofmann, forty-eight in crisp charcoal Viennese wool, steps smoothly across the sill "
        "leaning lightly on a silver-headed walking cane, followed by junior attaché Lukas Steiner carrying "
        "two red-ribboned leather folios. "
        + sc(
            "M",
            "person_or_agent",
            "npc_dietrich_hofmann",
            75,
            {
                "location": "river_street_exchange",
                "age": 245,
                "role": "vienna_seven_house_senior_legal_archivist_auditor",
                "emotional": "serene_scholarly_courtesy -> razor_polite_diplomatic_command",
                "knowledge_gained": "katarina_stands_openly_with_gabriel_and_helena_beside_genevas_72h_deposition_writ",
            },
            "Vienna Senior Legal Archivist Dr. Dietrich Hofmann formally entered Savannah under Director Alois Gruber's diplomatic harbor authority",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_lukas_steiner",
            50,
            {
                "location": "river_street_exchange",
                "age": 37,
                "role": "mortal_vienna_directorate_junior_attache_customs_liaison",
                "emotional": "stiff_bureaucratic_composure -> smug_procedural_poise",
            },
            "Vienna Junior Attaché Lukas Steiner entered chambers bearing the Directorate's inspection order and port hold",
        )
        + "\n\nHOFMANN\n"
        "Magistrate Moreau. Thank you for honoring diplomatic harbor precedence on short notice. I am "
        "Doctor Dietrich Hofmann, Senior Legal Archivist for Vienna's Seven-House Directorate, traveling "
        "under Director Alois Gruber's seal and Haus Bruckner's historical fiduciary charter.\n"
        "And Frau Katarina Petrova, standing at last in clean daylight without a single forged passport or "
        "Charleston alias. Forgive my quiet admiration. Haus Bruckner still keeps your crisp 1919 New "
        "Orleans bill of exchange neatly filed in Vienna, right beside the ledger showing how gracefully "
        "you always preferred exits over courtrooms.\n\n"
        "GABRIEL\n"
        "Eighteen days early off a private Charleston boat, Doctor Hofmann. Vienna must be awfully nervous "
        "about what an unburned 1790 watermark looks like in Georgia sunlight.\n\n"
        "HOFMANN\n"
        "Not nervous, Mister Gabriel. Thorough. Prague sent loud zealots with silver knives and broke "
        "itself against Savannah stone. Vienna does not carry swords into port cities; Vienna audits deeds. "
        "And I see Henrik Lindholm's white Geneva deposition seal already sitting right beside Miss "
        "Helena's elbow. How wonderfully convenient for all seven of our Houses.\n\n"
        "HELENA\n"
        "Convenient how, Doctor Hofmann? Because my 1790 Sanctuary Patent is already ratified in perpetuity "
        "under both Savannah and Geneva seals, and your attaché just got turned away from Whitaker Archive "
        "twenty minutes ago.\n\n"
        "HOFMANN\n"
        "Precisely why I brought my formal Seven-House Inspection Order directly to the Magistrate's bench, "
        "Fraulein Helena. Tomorrow morning Vienna inspects the 1790 foundation masonry beneath Bay Street "
        "Lot Four, and we compare your grandmother's watermark against our Directorate register. Unless, "
        "of course, Frau Petrova cares to explain how she plans to sign Geneva's oath without handing "
        "Haus Bruckner jurisdiction over her oldest unpaid maritime surety."
    )

    beat_67 = {
        "turn_metadata": {
            "beat_id": 67,
            "scene_title": "The Geneva Deposition and the Silver-Headed Cane",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-11-23T16:20:00Z",
            "in_world_day_label": "Monday, Nov 23, 2026 - 4:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 15 minutes",
            "calendar_check": "Advances monotonically +1h 15m from Beat 66 (15:05 -> 16:20 UTC, Monday Nov 23, 2026); Geneva's 72-hour deposition clock opens expiring Thursday Nov 26 at 16:20 UTC.",
            "why_cut_here": "Cuts on Dr. Dietrich Hofmann's lethal velvet-glove opening gambit: naming Katarina's 1919 Haus Bruckner New Orleans bill of exchange, demanding Tuesday morning inspection of Bay Street Lot Four, and tying Geneva's 72-hour deposition directly into Vienna's audit trap.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Dr. Dietrich Hofmann wants lawful inspection of Bay Street Lot Four and jurisdictional leverage over Katarina's unmasked signature; Katarina wants to keep Helena's sanctuary sovereign while filing honest Geneva testimony for Celeste.",
                    "what_if_they_fail": "Signing Geneva's deposition hands Haus Bruckner commercial standing inside Vienna's audit; refusing to sign strips Celeste's Geneva seat and hands Europe's western desk to Vienna.",
                    "why_now": "Both Geneva's 72-hour attestation writ and Vienna's Auditor just landed on Beatrice Moreau's blotter simultaneously.",
                },
                "value_charge_flip": "diplomatic_standing: unmasked_safety -> twin_legal_pincer_between_vienna_and_geneva",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (293.0h / 720h) and trg_celeste_geneva_ninety_day_reckoning (293.0h / 2160h; 72-hour preliminary deposition deadline Thursday 16:20 UTC).",
                "someone_behaves_badly": "Dr. Dietrich Hofmann mocks Prague's dead zealots with chilling scholarly politeness while deliberately flashing Katarina's 1919 New Orleans Haus Bruckner debt right in front of Gabriel and Helena.",
            },
            "core_problem": "IS: Standing openly under her real name solved Prague's blood debt yet exposed Katarina's historic 1919 Haus Bruckner commercial surety right when Geneva demands her unmasked signature; SHOULD: Katarina must defeat a cultured Viennese legal archivist without slipping back into disposable aliases.",
            "pressure_and_dilemma": "Vienna's Auditor does not bring swords you can parry; he brings real maritime probate law, 1919 banking paper, and diplomatic harbor authority that weaponize Katarina's own new honesty against her.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "293.0h / 720.0h elapsed. Dr. Dietrich Hofmann physically arrives in Savannah eighteen days ahead of Dec 11 serving Vienna's formal Seven-House Inspection Order over Bay Street Lot Four.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "293.0h / 2160.0h elapsed. Collides directly with Vienna's audit: Henrik Lindholm's 72-hour deposition writ demands Katarina Petrova's sworn open name by Thursday 4:20 PM, which Hofmann moves immediately to attach under Haus Bruckner commercial law.",
                },
            ],
            "who_knows_what": {
                "npc_dietrich_hofmann": {
                    "knows": [
                        "Katarina Petrova stands openly in Savannah without aliases and carries an old 1919 New Orleans Haus Bruckner commercial surety",
                        "Henrik Lindholm served a 72-hour Geneva deposition writ on Beatrice's desk",
                        "Bay Street Lot Four holds 1790 foundation masonry tied to Clarisse Bouchard and Haus Bruckner",
                    ],
                    "falsely_believes": ["Katarina will quietly negotiate a private velvet settlement once she sees how cleanly Vienna's law traps both Geneva and Savannah"],
                    "hides": ["The exact text of the missing second half of Vienna's 1790 Founder's Ledger locked in his diplomatic strongbox"],
                    "must_not_know": ["Helena and Gabriel already obtained Margot Beauchamp's exact surveyor coordinates for the hidden copper rubbing plate beneath Marcel's Bay Street floor"],
                    "nested_tom": ["Hofmann believes Katarina thinks he only knows about the 1790 parchment watermark and does not realize he knows Celeste co-witnessed 1790"],
                },
                "npc_beatrice_moreau": {
                    "knows": [
                        "Geneva's 72-hour deposition notice expires Thursday at 4:20 PM",
                        "Dr. Dietrich Hofmann carries valid diplomatic harbor credentials from Vienna's Seven-House Directorate",
                    ],
                    "falsely_believes": ["Hofmann's inspection request is strictly an archival lineage inquiry rather than a bid to force Helena into Vienna's Winter Conclave"],
                    "hides": ["Sharp judicial irritation at Vienna arriving eighteen days early to ambush her chambers"],
                    "must_not_know": ["Lukas Steiner is carrying a pre-drafted Customs Port Hold targeting Bay Street and Whitaker Archive"],
                },
                "npc_helena": {
                    "knows": [
                        "Dr. Dietrich Hofmann knows about Bay Street Lot Four's 1790 foundation masonry",
                        "Geneva's 72-hour deposition clock just opened for Katarina",
                    ],
                    "falsely_believes": ["Hofmann's only target is challenging her 1790 Sanctuary Patent"],
                    "hides": ["Cold bristling resentment at Hofmann calling her 'Fraulein Helena' like a museum curiosity"],
                    "must_not_know": ["Vienna's missing second page carries a peerage summons clause aimed straight at Clarisse Bouchard's living heir"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Hofmann explicitly cited Katarina's 1919 New Orleans Haus Bruckner bill of exchange right across the table",
                        "Hofmann is far more dangerous than Novak because he fights strictly through enforceable Old-World banking law",
                    ],
                    "falsely_believes": ["Katarina's 1919 Haus Bruckner slip was settled cleanly before she left New Orleans"],
                    "hides": ["Quiet steely vigilance clocking Lukas Steiner's stiff grip on his slim leather briefcase"],
                    "must_not_know": ["Hofmann plans to knock directly on Forsyth Square's bolted front door tomorrow morning bearing that original 1919 slip"],
                },
            },
            "cause_and_effect": "Geneva's 72-hour deposition writ lands on Beatrice's blotter at 4:20 PM -> Because Dr. Dietrich Hofmann steps straight into chambers under diplomatic harbor authority linking Katarina's unmasked Geneva signature to her 1919 Haus Bruckner surety and demanding Tuesday access to Bay Street Lot Four -> Both Season 2 triggers collide live in a single room.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_dietrich_hofmann",
                    "obvious_cliche_reaction": "Snarl threats of bloodshed or boast about ancient vampire power.",
                    "original_chosen_reaction": "Dismiss Prague's silver knives as tedious, praise Katarina's honesty with cultured Viennese irony, and calmly weaponize a real 1919 New Orleans Haus Bruckner commercial bill of exchange.",
                    "new_light_reframe": "Instantly differentiates Season 2's grounded, ice-calm legal antagonist from Season 1's violent inquisitors.",
                    "voice_fingerprint_check": "Unflappable, cultured, legalistic Viennese archival precision.",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "obvious_cliche_reaction": "Order Hofmann out of Savannah angrily.",
                    "original_chosen_reaction": "Maintain strict magistrate impartiality while framing Geneva's exact 72-hour deadline in clear procedural terms.",
                    "new_light_reframe": "Keeps institutional rules real and binding so every legal victory must be genuinely earned.",
                    "voice_fingerprint_check": "Crisp, measured Savannah appellate authority.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Recognizing a true continental chessmaster—one who fights with banking ledgers rather than blades—awakens her sharpest analytical focus.",
                    "whole_life_pressure": "Seventy-two hours to file sworn Geneva testimony; Hofmann wants inside Marcel's Bay Street cellar tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Dietrich Hofmann's immaculate charcoal wool coat, silver-headed walking cane, and gleaming brass Vienna notary ring.",
                        "hearing": "Measured Austrian vowels floating calm over the muted roar of River Street harbor traffic.",
                        "touch_and_kinesthetics": "Crisp heavy edge of Henrik Lindholm's white Geneva deposition paper under her fingers.",
                        "smell": "Beeswax, dry Viennese cologne, and river damp.",
                        "taste": "Clean tense air.",
                    },
                    "triggered_memories": ["Watching Viktor Novak wave silver steel on Tybee dock—and realizing Hofmann's quiet fountain pen cuts ten times deeper."],
                    "emotions": {
                        "surface_emotion": "ice_calm_analytical_poise",
                        "hidden_underlying_emotion": "exhilarated_wary_respect_facing_a_genuine_diplomatic_equal",
                    },
                    "needs": ["Test the exact legal reach of Hofmann's harbor inspection order before Beatrice", "Prevent Vienna from sealing Bay Street or Whitaker Archive before tonight"],
                    "intentions": "Await player move pressing Hofmann and Beatrice on jurisdictional boundaries in Beat 68.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_dietrich_hofmann",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Scholarly relish studying Katarina Petrova in person after reading three centuries of European files about her.",
                    "whole_life_pressure": "Must cable Director Alois Gruber in Vienna by 9:00 PM local time confirming Savannah's initial posture.",
                    "sensory_perceptions": {
                        "sight": "The pale permanent silver scar across Katarina's left palm resting openly beside Helena's sapphire brooch.",
                        "hearing": "Gabriel's dry low-country drawl cutting straight to the watermark.",
                        "touch_and_kinesthetics": "Smooth silver cane knob cool inside his gloved palm.",
                        "smell": "Old oak blotter leather and harbor air.",
                        "taste": "Faint plum tea.",
                    },
                    "triggered_memories": ["Auditing an obstinate Venice merchant house in 1894 without raising his voice once."],
                    "emotions": {
                        "surface_emotion": "polished_academic_courtesy",
                        "hidden_underlying_emotion": "keen_fascination_seeing_that_katarina_actually_bled_for_a_mortal_restorer",
                    },
                    "needs": ["Establish diplomatic dominance cleanly in front of Beatrice Moreau", "Force Savannah to realize Vienna's paper reaches deeper than Prague's iron"],
                    "intentions": "Let Lukas Steiner present the Customs Port Hold next while gauging how tightly Beatrice guards Helena's patent.",
                    "internal_monologue": "A real silver palm scar, zero escape passports, and Henrik Lindholm's deposition writ sitting right in front of her. Director Gruber underestimated how interesting this woman became in Savannah.",
                },
                {
                    "character_id": "npc_lukas_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "Wounded pride from Whitaker Archive pushes him to eager, sharp display of his customs briefcase.",
                    "whole_life_pressure": "Stiff new leather shoe pinching his right heel as he stands at attention beside Hofmann.",
                    "sensory_perceptions": {
                        "sight": "Katarina and Helena sizing up his slim red-ribboned leather folio.",
                        "hearing": "Hofmann speaking effortlessly without glancing back at him once.",
                        "touch_and_kinesthetics": "Cool brass clasp of his briefcase ready under his thumb.",
                        "smell": "Beeswax and floor polish.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Margot Beauchamp telling him to buy a postcard in the Whitaker gift shop."],
                    "emotions": {
                        "surface_emotion": "clipped_austrian_formality",
                        "hidden_underlying_emotion": "eager_spite_waiting_to_lay_his_customs_port_hold_on_the_magistrates_desk",
                    },
                    "needs": ["Slide his Customs Port Hold onto Beatrice's blotter to show Hofmann he commands Savannah port procedures"],
                    "intentions": "Wait for Hofmann's slight nod to table the Customs Port Hold against Bay Street and Whitaker Archive.",
                    "internal_monologue": "Let that Whitaker librarian keep her gift shop joke. One customs hold stamp and every crate on Bay Street freezes until Vienna says thaw.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Ice-cold strategic alarm learning through Geneva clerks that Dietrich Hofmann boarded an early Atlantic flight.",
                    "whole_life_pressure": "Late night in Geneva (10:20 PM CET) outside Henrik Lindholm's locked appellate office.",
                    "sensory_perceptions": {
                        "sight": "Her reclaimed gold Envoy Signet catching cold alpine hallway bulbs.",
                        "hearing": "Quiet clack of a Swiss courier teleprinter logging Hofmann's Charleston customs landing.",
                        "touch_and_kinesthetics": "Folded dispatch cable trembling nowhere inside her steady gloved hand.",
                        "smell": "Marble dust and cold rain.",
                        "taste": "Dry white burgundy.",
                    },
                    "triggered_memories": ["Watching Dietrich Hofmann dismantle an entire Antwerp seat in 1968 using nothing louder than a notarized mortgage."],
                    "emotions": {
                        "surface_emotion": "glacial_controlled_poise",
                        "hidden_underlying_emotion": "sharp_dread_that_hofmann_already_knows_her_concealed_1790_savannah_signature",
                    },
                    "needs": ["Reach Katarina on an encrypted diplomatic wire tonight before Katarina makes a blind move"],
                    "intentions": "Book an encrypted overnight Geneva-to-Savannah voice line through Beatrice Moreau's clerk channel.",
                    "internal_monologue": "Dietrich Hofmann landed in Savannah eighteen days early. If he opens that second 1790 page before Katarina signs Henrik's deposition, my seat in Geneva burns before Friday.",
                    "offscreen_activity": "In Geneva (10:20 PM CET), Celeste learns Dr. Dietrich Hofmann landed eighteen days early in Savannah and arranges an encrypted midnight voice line through Beatrice Moreau's diplomatic channel to reach Katarina.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_67_script},
        "player_handoff": {
            "active_dilemma": "Dr. Dietrich Hofmann just linked your 1919 New Orleans Haus Bruckner surety directly to Geneva's 72-hour deposition writ while demanding Tuesday morning access to Bay Street Lot Four.",
            "prompt": "Eighteen minutes deeper into the tense four-way confrontation at 4:38 PM inside Beatrice Moreau's chambers, how do you push back on Vienna's jurisdictional reach as Lukas Steiner slides a hostile Customs Port Hold across the blotter?",
        },
    }

    # =========================================================================
    # BEAT 68: River Street Exchange - The Twin Traps of Vienna and Geneva
    # =========================================================================
    move_68 = (
        "Holding Dietrich Hofmann's calm gaze across Beatrice Moreau's oak blotter at 4:38 PM without "
        "blinking or reaching for a single theatrical bluff, I challenge Vienna's jurisdictional stretch "
        "straight on the legal record: reminding Hofmann that Helena's ratified 1790 Sanctuary Patent "
        "bars foreign seizure of Bull Street and Bay Street under dual Savannah-Geneva seals, questioning "
        "why Vienna is suddenly so eager to inspect a Savannah cellar before producing its own missing "
        "second page of the 1790 Founder's Ledger, and watching closely as junior attaché Lukas Steiner "
        "reaches impatiently for his red-ribboned leather briefcase."
    )

    beat_68_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - DAY (MONDAY, 4:38 PM)\n\n"
        "Lukas Steiner clicks his leather briefcase open with brisk irritation and slides a crisp, "
        "red-stamped Customs Port Hold straight across Beatrice Moreau's oak blotter toward Helena. "
        + sc(
            "M",
            "person_or_agent",
            "npc_lukas_steiner",
            25,
            {
                "emotional": "smug_procedural_poise -> prickly_austrian_impatience",
                "knowledge_gained": "beatrice_moreau_bars_unilateral_customs_holds_on_sanctuary_parcels_until_tuesday_noon",
            },
            "Lukas Steiner arrogantly tabled a pre-drafted Customs Port Hold targeting Bay Street and Whitaker Archive",
        )
        + "\n\nSTEINER\n"
        "Spare us colonial sentiment, Frau Petrova. Under Continental Maritime Reciprocity, Vienna's "
        "Directorate does not need your permission to freeze commercial harbor clearances. Unless Fraulein "
        "Helena submits her 1790 parchment for Viennese laboratory authentication by nine o'clock tomorrow "
        "morning, this Customs Port Hold suspends every bonded antique import into Bay Street Cellar and "
        "impounds unindexed foreign-origin manuscripts at Whitaker Archive for ninety days.\n\n"
        "HELENA\n"
        "Try impounding one sheet of Margot Beauchamp's colonial rag paper without a Georgia warrant, "
        "Mister Steiner, and half the Savannah Bar Association will eat your diplomatic credentials for "
        "breakfast. My patent was signed in perpetual dual seal twelve days ago.\n\n"
        "Hofmann raises two gloved fingers, quietly silencing his attaché without even turning his head.\n\n"
        "HOFMANN\n"
        "Enough zeal, Lukas. We are guests of Magistrate Moreau's port, not customs bullies. Yet my "
        "attaché's paperwork underscores a crisp legal reality, Frau Petrova. You ask why Vienna inspects "
        "first before producing our missing second page of the 1790 Founder's Ledger. Simple banking law.\n"
        "The moment you sign Henrik Lindholm's seventy-two-hour Geneva deposition under your true legal "
        "name, Katarina Petrova, your surviving 1919 Haus Bruckner surety re-attaches automatically across "
        "every European harbor charter where you hold standing. Which grants Vienna lawful audit priority "
        "to determine whether Savannah's 1790 Sanctuary was ever sovereign, or merely a Bruckner colonial "
        "leasehold masquerading as independence.\n\n"
        "Beatrice Moreau lays her heavy brass paperweight squarely on top of Steiner's red-stamped port "
        "hold, her voice crisp as snapped slate. "
        + sc(
            "W",
            "location",
            "river_street_exchange",
            50,
            {
                "atmosphere": "sunlit_continental_horizon_chambers -> taut_diplomatic_cold_war_bench",
            },
            "Beatrice Moreau stayed Vienna's Customs Port Hold until Tuesday noon, locking Savannah and Vienna into a formal legal duel",
        )
        + "\n\nBEATRICE\n"
        "Your harbor credentials grant you standing to petition this bench, Doctor Hofmann, not unilateral "
        "seizure over Savannah citizens or ratified sanctuary property. Mister Steiner's port hold is "
        "stayed on my docket until Tuesday high noon, when both sides will answer formally in open record.\n"
        "You have nineteen hours, Katarina and Helena, to show cause why Vienna's commercial attachment "
        "does not reach Bay Street. And Doctor Hofmann, keep your attaché off Whitaker Street until my "
        "gavel drops at twelve."
    )

    beat_68 = {
        "turn_metadata": {
            "beat_id": 68,
            "scene_title": "The Twin Traps of Vienna and Geneva",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-11-23T16:38:00Z",
            "in_world_day_label": "Monday, Nov 23, 2026 - 4:38 PM",
        },
        "author_simulation": {
            "time_step_duration": "18 minutes",
            "calendar_check": "Advances monotonically +18 minutes from Beat 67 (16:20 -> 16:38 UTC, Monday Nov 23, 2026); Beatrice Moreau sets Tuesday 12:00 PM open-record hearing (19h 22m remaining).",
            "why_cut_here": "Cuts on Beatrice pinning Steiner's aggressive Customs Port Hold under her brass paperweight until Tuesday noon, leaving Savannah exactly nineteen hours to unearth the Bay Street 1790 foundation vault while exposing the exact friction between Hofmann and his ambitious attaché Lukas Steiner.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hofmann and Steiner want immediate commercial leverage over Bay Street and Whitaker Archive before Savannah proves Clarisse Bouchard's peer status; Beatrice wants strict dual-seal legal process respected.",
                    "what_if_they_fail": "At Tuesday noon, Vienna attaches Bay Street Lot Four under commercial leasehold law and freezes Marcel's livelihood and Margot's archive.",
                    "why_now": "Beatrice granted a nineteen-hour stay ending Tuesday at 12:00 PM sharp.",
                },
                "value_charge_flip": "immediate_threat: unannounced_customs_seizure -> 19_hour_legal_stay_exposing_steiner_faultline",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (293.3h / 720h; Tuesday noon hearing in 19h 22m) and trg_celeste_geneva_ninety_day_reckoning (293.3h / 2160h; Thursday 4:20 PM deposition deadline).",
                "someone_behaves_badly": "Lukas Steiner arrogantly slams a retaliatory Customs Port Hold against Marcel and Margot onto the Magistrate's desk, prompting Hofmann to silence him publicly with two gloved fingers.",
            },
            "core_problem": "IS: Signing Geneva's deposition activates Vienna's 1919 Bruckner commercial hook, while failing to prove Clarisse Bouchard's peer co-founder status lets Vienna argue Savannah was a colonial leasehold; SHOULD: Katarina must uncover the Bay Street 1790 copper plate tonight and exploit the visible crack between Hofmann and his resentful attaché.",
            "pressure_and_dilemma": "Katarina has nineteen hours before Tuesday noon to verify the Bay Street cistern proof AND decide how to counter Lukas Steiner's off-book harbor hold without ever breaking her vow against compelling innocent Savannah mortals.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "293.3h / 720.0h elapsed. Beatrice stays Steiner's Customs Port Hold until Tuesday 12:00 PM open-record hearing; Vienna's leasehold theory directly challenges Savannah's 1790 sovereignty.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "293.3h / 2160.0h elapsed. Hofmann confirmed that Katarina signing Geneva's 72-hour deposition under her real name triggers his Haus Bruckner commercial attachment claim.",
                },
            ],
            "who_knows_what": {
                "npc_dietrich_hofmann": {
                    "knows": [
                        "Beatrice stayed Steiner's port hold until Tuesday noon",
                        "Lukas Steiner's impatience exposed his customs hold strategy slightly earlier than Hofmann preferred",
                    ],
                    "falsely_believes": ["Lukas Steiner will obey his public rebuke and stick strictly to Tuesday's scheduled noon docket"],
                    "hides": ["Mild annoyance at Steiner's heavy hand combined with quiet confidence in his own Tuesday morning Forsyth Square visit"],
                    "must_not_know": ["Steiner intends to slip a duplicate off-docket customs hold into Savannah Port Registry at 11:30 AM Tuesday anyway"],
                },
                "npc_lukas_steiner": {
                    "knows": [
                        "Hofmann publicly silenced him with two gloved fingers in front of Katarina and Helena",
                        "Beatrice Moreau pinned his Customs Port Hold under her paperweight until Tuesday noon",
                    ],
                    "falsely_believes": ["Filing a quiet commercial port freeze directly through Savannah Port Registry at 11:30 AM tomorrow will bypass Beatrice's morning stay and impress Director Gruber"],
                    "hides": ["Stinging Austrian appellate pride bruised by Hofmann's casual condescension"],
                    "must_not_know": ["Katarina just clocked the exact pride fault-line between him and Hofmann"],
                },
                "npc_beatrice_moreau": {
                    "knows": [
                        "Both sides return to open record at Tuesday 12:00 PM sharp",
                        "An encrypted Geneva courier wire request from Celeste just blinked onto her clerk's private desk outside",
                    ],
                    "falsely_believes": ["Hofmann will keep Steiner fully leashed until noon tomorrow"],
                    "hides": ["Quiet steely respect watching Katarina refuse to flinch at Hofmann's 1919 banking threat"],
                    "must_not_know": ["What secret Celeste is about to reveal from Geneva tonight"],
                },
                "npc_helena": {
                    "knows": [
                        "Vienna claims Clarisse Bouchard's 1790 Savannah sanctuary might be a mere Haus Bruckner leasehold",
                        "She has nineteen hours to unearth the 1790 copper rubbing plate inside Marcel's Bay Street cellar",
                    ],
                    "falsely_believes": ["Finding the Bay Street copper plate tonight will give Beatrice immediate proof by Tuesday noon"],
                    "hides": ["Fierce outrage at Steiner threatening Margot Beauchamp's colonial manuscripts"],
                    "must_not_know": ["Someone already scraped fresh mortar outside Bay Street's alley masonry earlier today"],
                },
            },
            "cause_and_effect": "Steiner slams a Customs Port Hold onto Beatrice's desk and Hofmann publicly silences him while explaining the 1919 Bruckner commercial hook -> Because Beatrice pins the hold until Tuesday high noon -> Savannah gains nineteen hours to excavate Marcel's Bay Street cistern tonight while Katarina spots the exact crack in Steiner's bruised Austrian pride.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_dietrich_hofmann",
                    "obvious_cliche_reaction": "Back Steiner's bullying angrily.",
                    "original_chosen_reaction": "Silence his own junior attaché smoothly with two gloved fingers, apologize gracefully to the Magistrate, and deliver a vastly deadlier commercial-law argument in a soft conversational voice.",
                    "new_light_reframe": "Makes Hofmann genuinely terrifying through composure while exposing Lukas Steiner's resentment as a natural psychological wedge.",
                    "voice_fingerprint_check": "Silk-smooth, scholarly, devastating Viennese banker-jurist tone.",
                },
                {
                    "character_id": "npc_lukas_steiner",
                    "obvious_cliche_reaction": "Act as a loyal, faceless henchman.",
                    "original_chosen_reaction": "Overreach out of bruised pride from Whitaker Archive and immediately bristle silently under Hofmann's casual public correction.",
                    "new_light_reframe": "Establishes Steiner as a prideful, intelligent adult mortal operative whose own ambition creates his vulnerability.",
                    "voice_fingerprint_check": "Clipped, defensive, credential-conscious Austrian civil lawyer cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Hofmann silence Steiner with two casual fingers instantly maps the hidden power asymmetry between Vienna's immortal archivist and his ambitious mortal attaché.",
                    "whole_life_pressure": "Nineteen hours until Tuesday noon; tonight belongs to Marcel's Bay Street foundation wall.",
                    "sensory_perceptions": {
                        "sight": "Red ink of Steiner's Customs Port Hold pinned neatly beneath Beatrice's heavy brass paperweight.",
                        "hearing": "Soft snap of Steiner's briefcase latch and the faint flush of wounded Austrian dignity behind his clipped silence.",
                        "touch_and_kinesthetics": "Solid brass Forsyth key resting steady inside her coat pocket.",
                        "smell": "Beeswax, damp wool, and harbor air.",
                        "taste": "Clean afternoon air.",
                    },
                    "triggered_memories": ["Reading Prague Quartermaster Jiri Horak's proud seamanship on Tybee dock—and noting how Steiner is strictly a foreign Directorate weapon targeting Savannah's harbor."],
                    "emotions": {
                        "surface_emotion": "cool_focused_precision",
                        "hidden_underlying_emotion": "sharp_tactical_anticipation_measuring_both_bay_street_and_steiner",
                    },
                    "needs": ["Get down to Marcel's Bay Street cellar after dark with Helena, Gabriel, and Raymond", "Keep innocent Savannah mortals completely untouched"],
                    "intentions": "Await player move advancing to Monday night at 9:10 PM inside Marcel's Bay Street cellar.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Protective loyalty toward Margot Beauchamp and Marcel hardens her determination.",
                    "whole_life_pressure": "Needs to pick up her masonry chisel, soft restoration brushes, and raking lamp from Bull Street before meeting Marcel at 9:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Beatrice's steady brass paperweight anchoring the desk against Vienna's red stamp.",
                        "hearing": "Hofmann's quiet, unhurried footsteps receding politely down the oak corridor.",
                        "touch_and_kinesthetics": "Warmth of her sapphire brooch pinned securely at her throat.",
                        "smell": "Ink, oak, and river mist.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing in Oglethorpe Square at Sunday dawn watching Celeste's liens collapse under genuine 1790 paper."],
                    "emotions": {
                        "surface_emotion": "crisp_fearless_focus",
                        "hidden_underlying_emotion": "fierce_determination_to_prove_clarisse_bouchard_was_no_ones_tenant",
                    },
                    "needs": ["Uncover the 1790 Bay Street foundation vault tonight without damaging Marcel's antique masonry"],
                    "intentions": "Walk straight to Bull Street for her tools, then meet Marcel and Raymond inside Bay Street cellar after dark.",
                    "internal_monologue": "Colonial leasehold? Clarisse Bouchard did not water-press her name into Viennese linen to rent a shed from Austria. Tonight we open that ballast stone.",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Judicial steel sharpens watching a far subtler European adversary test Savannah's charter.",
                    "whole_life_pressure": "Must clear two local Chatham port disputes before noon Tuesday so her bench stays spotless.",
                    "sensory_perceptions": {
                        "sight": "Steiner's neat red-stamped Customs Port Hold waiting in her stay folder.",
                        "hearing": "Her outer clerk knocking softly to deliver an encrypted Geneva voice-line code from Celeste.",
                        "touch_and_kinesthetics": "Cool smooth brass paperweight warm from her palm.",
                        "smell": "Old vellum and black tea.",
                        "taste": "Dry Earl Grey.",
                    },
                    "triggered_memories": ["Ruling cleanly against Ludvik Kral under Article Seven twelve days ago."],
                    "emotions": {
                        "surface_emotion": "austere_measured_composure",
                        "hidden_underlying_emotion": "quiet_certainty_that_katarina_and_helena_have_a_real_fight_ahead",
                    },
                    "needs": ["Relay Celeste's encrypted Geneva voice-line code discreetly to Katarina before midnight"],
                    "intentions": "Slide Celeste's encrypted Geneva call card cleanly across to Katarina as they step out of chambers.",
                    "internal_monologue": "Hofmann fights by the book—until his attaché forgets the book. And Celeste is already wiring from Geneva. Tonight will be long.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Irritated disbelief after reading Helena's text claiming Austria built a 1790 cornerstone vault underneath his wine and antique shelves.",
                    "whole_life_pressure": "His left shoulder throbs mildly inside the canvas sling as he hauls two empty packing crates out of the back bay with his right arm.",
                    "sensory_perceptions": {
                        "sight": "Old 1790 Savannah tabby-and-ballast flagstones tucked behind his heaviest mahogany bookcase.",
                        "hearing": "Raymond Cleary knocking twice on the locked alley door with a flashlight and steel pry bar.",
                        "touch_and_kinesthetics": "Cool damp river brick along his fingertips.",
                        "smell": "Cedar dust, wet limestone, and old shellac.",
                        "taste": "Salt damp.",
                    },
                    "triggered_memories": ["Realizing his cellar's storm grate linked straight to Factors Walk twelve nights ago."],
                    "emotions": {
                        "surface_emotion": "gruff_skeptical_grit",
                        "hidden_underlying_emotion": "sharp_curiosity_spotting_fresh_wax_scrapings_near_the_outer_alley_brick",
                    },
                    "needs": ["Keep the cellar doors bolted tight until Katarina, Helena, and Gabriel arrive at 9:10 PM"],
                    "intentions": "Clear the back shelf beside Raymond while waiting for Helena's masonry tools.",
                    "internal_monologue": "First Prague uses my cellar for a drop, now Vienna thinks my basement is an Austrian trust fund. Wait till Helena sees these fresh wax scrapings near the alley wall.",
                    "offscreen_activity": "Inside his bolted Bay Street antique cellar, Marcel (arm in his sling) and Raymond Cleary clear the heavy mahogany shelving over Lot Four's 1790 flagstones and notice fresh wax scrapings near the outer alley masonry.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_68_script},
        "player_handoff": {
            "active_dilemma": "Beatrice stayed Lukas Steiner's Customs Port Hold until Tuesday noon, giving you nineteen hours to unearth Clarisse Bouchard's 1790 copper rubbing plate inside Marcel's Bay Street cellar before facing Dietrich Hofmann on open record.",
            "prompt": "Advancing four hours and thirty-two minutes to Monday night at 9:10 PM inside Marcel's lamplit Bay Street cellar alongside Helena, Gabriel, Marcel, and Raymond, what do you uncover beneath the 1790 ballast stone?",
        },
    }

    return [
        (move_65, beat_65),
        (move_66, beat_66),
        (move_67, beat_67),
        (move_68, beat_68),
    ]


def _build_beats_69_to_72() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 69-72 (Bay Street 1790 ballast vault & sheared copper plate,
    Celeste's Geneva wire + Consensual Intimacy #1 / Dawn Reckoning, River Street Hotel
    concierge return, and planting New Trigger #1 trg_steiner_harbor_manifest_escrow)."""

    # =========================================================================
    # BEAT 69: Bay Street Cellar - The Ballast Stone Beneath Bay Street
    # =========================================================================
    move_69 = (
        "Advancing four hours and thirty-two minutes to Monday night at 9:10 PM inside Marcel's lamplit "
        "Bay Street cellar beside Helena, Gabriel, Marcel, and Raymond Cleary, I watch quietly with zero "
        "turntable music playing as Raymond levers back the heavy 1790 ballast flagstone marked by Margot "
        "Beauchamp's Folio 1790-VII coordinates. Stepping closer as Helena lifts a lead-sealed 1790 copper "
        "rubbing plate out of the dry brick cistern wall, I ask Helena to read the newly exposed second "
        "half of the 1790 Latin Notary Line aloud while Marcel examines the sheared lower corner and fresh "
        "wax scrapings along his outer alley brick."
    )

    beat_69_script = (
        "INT. MARCEL'S BAY STREET ANTIQUE CELLAR - NIGHT (MONDAY, 9:10 PM)\n\n"
        "Work lamps throw crisp amber shadows across damp tabby masonry as Raymond Cleary eases a thick "
        "1790 ballast stone clear of the wall niche. Marcel steadies his right hand on the shelf edge, "
        "canvas sling strapped high over his left shoulder, while Helena lifts out a heavy engraved "
        "copper plate wrapped in oiled cloth. "
        + sc(
            "W",
            "location",
            "jazz_cellar",
            50,
            {
                "atmosphere": "imminent_collision -> lamplit_1790_ballast_vault_excavation",
            },
            "Marcel's Bay Street cellar revealed Clarisse Bouchard's hidden 1790 dry brick cistern niche",
        )
        + sc(
            "W",
            "object",
            "obj_1790_co_founder_copper_plate",
            75,
            {
                "spatial_location": "marcel_bay_street_cellar_workbench",
                "physical_condition": "authentic_1790_engraved_copper_plate_with_sheared_lower_right_witness_corner",
                "ownership_possession": "recovered_by_helena_marcel_and_raymond_from_lot_four_cistern",
            },
            "Helena recovered the 1790 Bouchard-Bruckner co-founder copper rubbing plate with a sheared witness corner",
        )
        + "\n\nHELENA\n"
        "Look at the seven stars braided straight through my grandmother's anchor crest, Katarina. And "
        "listen to the Latin inscription cut right below Beat twelve's notary line: 'Sub tutela portus "
        "Savannae, Bull et Bay in perpetuum, pari iure cum Septem Domibus Vindobonae.'\n"
        "Equal sovereign right alongside the Seven Houses of Vienna. Clarisse Bouchard was never Haus "
        "Bruckner's colonial tenant, Gabriel. She built Savannah as an independent Eighth Peer, and Vienna "
        "has spent two hundred thirty-six years pretending the second half of that sentence never existed.\n\n"
        "MARCEL\n"
        "Great news for Savannah history, lousy news for my masonry. Hold your lamp over the lower-right "
        "bevel, Helena. Somebody took tin snips to the bottom corner back in 1790 right where the third "
        "co-witness seal sat. Worse yet, Raymond and I scraped fresh gray Viennese survey wax off my "
        "outer alley mortar an hour ago. Hofmann's clerks already sounded this cellar wall from the street.\n\n"
        "RAYMOND\n"
        "Which explains why Mister Lukas Steiner seemed so confident about freezing Bay Street tomorrow "
        "morning. Without that missing witness corner matched to a Savannah paper counterfoil, Doctor "
        "Hofmann will argue tomorrow at noon that our copper plate is an unsigned colonial draft. "
        "And notice how carefully Vienna's surveyor measured the alley brick without ever knocking on "
        "Marcel's front latch; Hofmann prefers owning a vault on paper before anyone inside hears a hinge.\n\n"
        "GABRIEL\n"
        "Then Helena locks that copper plate inside Bull Street vault tonight and takes it back to Margot "
        "Beauchamp's reading room tomorrow afternoon to hunt the matching bevel. Meanwhile, Katarina, "
        "Beatrice's encrypted clerk card says Celeste booked a midnight Geneva voice line for eleven-thirty-five.\n"
        "Whatever Vienna's Auditor knows about that missing corner, Celeste has been sitting in Geneva's "
        "marble archives for four centuries. Let us get back to Forsyth Square and hear why our favorite "
        "French rival suddenly wants to talk before sunrise."
    )

    beat_69 = {
        "turn_metadata": {
            "beat_id": 69,
            "scene_title": "The Ballast Stone Beneath Bay Street",
            "location_id": "jazz_cellar",
            "in_world_timestamp": "2026-11-23T21:10:00Z",
            "in_world_day_label": "Monday, Nov 23, 2026 - 9:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 32 minutes",
            "calendar_check": "Advances monotonically +4h 32m from Beat 68 (16:38 -> 21:10 UTC, Monday Nov 23, 2026); 14h 50m remain until Beatrice Moreau's Tuesday noon sitting.",
            "why_cut_here": "Cuts right after Helena uncovers the full 1790 peer-sovereignty Latin clause ('pari iure cum Septem Domibus Vindobonae'), Marcel exposes the sheared third-witness bevel and fresh alley survey wax, and Gabriel cues Celeste's 11:35 PM encrypted Geneva voice line at Forsyth Square.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena, Marcel, and Katarina want physical proof defeating Hofmann's leasehold claim; Vienna already sounded Bay Street's alley masonry looking for the exact same cistern.",
                    "what_if_they_fail": "Without matching the sheared witness corner to a Savannah paper counterfoil, Hofmann dismisses the copper plate at Tuesday noon as an unsigned draft.",
                    "why_now": "Tuesday's noon bench sitting sits fourteen hours and fifty minutes away, and Celeste calls from Geneva at 11:35 PM.",
                },
                "value_charge_flip": "sovereignty_proof: rumored_watermark -> authentic_eighth_peer_copper_plate_with_missing_witness_corner",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (297.83h / 720h; Tuesday noon sitting in 14h 50m) and trg_celeste_geneva_ninety_day_reckoning (297.83h / 2160h; Thursday 4:20 PM deposition deadline).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: The newly excavated 1790 copper plate proves Clarisse Bouchard claimed Eighth-Peer sovereignty alongside Vienna's Seven Houses, yet its sheared lower-right witness corner leaves an opening for Hofmann to challenge authenticity; SHOULD: They must secure the plate, hear Celeste's Geneva warning, and stop Steiner's off-book harbor hold before Tuesday noon.",
            "pressure_and_dilemma": "Even with real physical proof in hand, an incomplete bevel means Savannah cannot rely on passive defense—they must force Vienna to open its own missing 1790 page.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "297.83h / 720.0h elapsed. Bay Street Lot Four's 1790 copper plate directly refutes Hofmann's colonial leasehold claim via 'pari iure cum Septem Domibus Vindobonae', yet the sheared third-witness corner requires matching local provenance.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "297.83h / 2160.0h elapsed. Celeste requested an encrypted 11:35 PM voice call via Beatrice's diplomatic channel ahead of Thursday's 72-hour deposition deadline.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "The 1790 Bay Street copper plate adds 'pari iure cum Septem Domibus Vindobonae' proving Clarisse Bouchard stood as equal Eighth Peer",
                        "Its lower-right witness corner was sheared off in 1790 and someone scraped fresh survey wax along Marcel's alley brick",
                    ],
                    "falsely_believes": ["The missing third witness on the sheared corner was probably an obscure 1790 Savannah port merchant"],
                    "hides": ["Quiet chill realizing Vienna's agents stood right outside Marcel's cellar wall tonight"],
                    "must_not_know": ["The missing third witness on the sheared corner is Celeste herself"],
                },
                "npc_marcel": {
                    "knows": [
                        "His Bay Street cellar held Clarisse Bouchard's 1790 copper plate behind a ballast flagstone",
                        "Fresh gray survey wax was scraped off his outer alley brick earlier tonight",
                    ],
                    "falsely_believes": ["Bolting the cellar shutter and storing the copper plate at Bull Street keeps Bay Street safe until noon"],
                    "hides": ["Stubborn pride working cleanly beside Raymond and Helena despite his sling"],
                    "must_not_know": ["Lukas Steiner plans to file an off-docket port freeze against Bay Street at 11:30 AM Tuesday"],
                },
                "npc_raymond_cleary": {
                    "knows": [
                        "The copper plate's sheared corner creates a legal vulnerability unless matched to a local 1790 paper counterfoil",
                        "His old River Street Hotel contacts can watch Lukas Steiner's morning movements cleanly",
                    ],
                    "falsely_believes": ["Steiner will wait until Beatrice's noon sitting to push his Customs Port Hold"],
                    "hides": ["Steady professional focus volunteering to accompany Katarina back into River Street Hotel tomorrow morning"],
                    "must_not_know": ["Katarina intends to target Steiner's bruised Graz appellate pride with a surgical self-dissolving trigger tomorrow morning"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Clarisse Bouchard carved Savannah free as an Eighth Peer alongside Vienna's Seven Houses",
                        "Celeste booked an encrypted Geneva voice call for 11:35 PM tonight",
                    ],
                    "falsely_believes": ["Celeste is calling purely to bully Katarina into signing Henrik Lindholm's 72-hour deposition immediately"],
                    "hides": ["Quiet eagerness to lock Forsyth Square's front door tonight and hold Katarina once the phone clicks off"],
                    "must_not_know": ["Celeste hid her own 1790 Savannah co-witness signature from Geneva's High Council"],
                },
            },
            "cause_and_effect": "Following Margot Beauchamp's Folio 1790-VII coordinates beneath Marcel's Bay Street cellar -> Because Helena, Marcel, and Raymond unearth the 1790 copper plate declaring equal sovereign right alongside Vienna's Seven Houses yet missing its sheared witness corner -> Katarina and Gabriel return to Forsyth Square for Celeste's 11:35 PM encrypted Geneva wire.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcel",
                    "obvious_cliche_reaction": "Gasp dramatically at ancient mystical treasure.",
                    "original_chosen_reaction": "Grumble dryly about his masonry, spot the 1790 tin-snip shear line like a trained metal restorer, and point out the fresh Viennese survey wax on his alley mortar.",
                    "new_light_reframe": "Keeps the supernatural plot anchored in real tactile antique-workshop observation.",
                    "voice_fingerprint_check": "Dry, grounded Bay Street tradesman pragmatism.",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "obvious_cliche_reaction": "Stand silently in the background holding a flashlight.",
                    "original_chosen_reaction": "Immediately pinpoint the exact evidentiary gap—that an unsigned sheared bevel gives Hofmann room to call the plate a colonial draft.",
                    "new_light_reframe": "Highlights Raymond's sharp new confidence as Bull & Bay Street's estate archivist.",
                    "voice_fingerprint_check": "Crisp, methodical, clear-sighted archival voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing 'pari iure cum Septem Domibus Vindobonae' confirms why Director Alois Gruber panicked—and why Hofmann's calm smile hides real vulnerability.",
                    "whole_life_pressure": "Celeste's encrypted Geneva call opens at 11:35 PM; fourteen hours left until Tuesday noon.",
                    "sensory_perceptions": {
                        "sight": "Deep verdigris-patina copper glinting under Helena's work lamp with one crisp diagonal snip missing at the lower right.",
                        "hearing": "Soft scrape of ballast stone settling back flush against damp Savannah mortar.",
                        "touch_and_kinesthetics": "Cool damp brick air brushing her wool coat and the solid brass Forsyth key in her pocket.",
                        "smell": "Limestone damp, oiled cloth, copper patina, and old mahogany.",
                        "taste": "Faint harbor salt.",
                    },
                    "triggered_memories": ["Hearing Beatrice roar Beat 12's Latin Notary Line inside Factors Walk—now discovering the second half Vienna buried for two centuries."],
                    "emotions": {
                        "surface_emotion": "razor_analytical_composure",
                        "hidden_underlying_emotion": "fierce_quiet_admiration_for_how_tightly_savannah_works_together_uncompelled",
                    },
                    "needs": ["Hear Celeste's 11:35 PM Geneva call at Forsyth Square", "Plan tomorrow morning's clean counter-move against Lukas Steiner"],
                    "intentions": "Await player move advancing to Monday 11:35 PM in Forsyth Square upstairs gallery.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Ancestral wonder steadies into sharp conservator discipline—she now knows Clarisse Bouchard stood toe to toe with Vienna.",
                    "whole_life_pressure": "Needs to seal the copper plate inside Bull Street's climate box before humidity oxidizes the fresh rubbing edge.",
                    "sensory_perceptions": {
                        "sight": "Clarisse Bouchard's braided anchor-and-seven-star engraving crisp beneath her lamp.",
                        "hearing": "Marcel muttering softly while brushing mortar grit off his right cuff.",
                        "touch_and_kinesthetics": "Heavy cool weight of 1790 hand-hammered copper resting through cotton gloves.",
                        "smell": "Oilcloth, dry dust, and limestone.",
                        "taste": "Cool cellar air.",
                    },
                    "triggered_memories": ["Holding her certified 1790 parchment against Beatrice's sunlit window twelve days ago."],
                    "emotions": {
                        "surface_emotion": "bright_steely_vindication",
                        "hidden_underlying_emotion": "sharp_urgency_to_find_which_witness_was_snipped_off_in_1790",
                    },
                    "needs": ["Store the copper plate safely in Bull Street vault", "Take it to Margot Beauchamp tomorrow afternoon"],
                    "intentions": "Wrap the plate in acid-free linen and walk up the alley beside Raymond toward Bull Street.",
                    "internal_monologue": "Equal sovereign right alongside the Seven Houses of Vienna. Wait until Margot Beauchamp sees that sheared corner tomorrow.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries of guarded survival instinct collide with genuine alarm at Dietrich Hofmann arriving early.",
                    "whole_life_pressure": "3:10 AM Geneva time; pacing her cold granite hotel parlor waiting for Beatrice Moreau's encrypted bridge to connect at 5:35 AM CET (11:35 PM Savannah).",
                    "sensory_perceptions": {
                        "sight": "Dark reflection of Lake Geneva beyond double-glazed mullioned windows.",
                        "hearing": "Soft hum of an encrypted diplomatic landline cradle resting beside her crystal brandy glass.",
                        "touch_and_kinesthetics": "Cool milled rim of her reclaimed gold Geneva Envoy Signet pressed between thumb and forefinger.",
                        "smell": "French iris and damp alpine cold.",
                        "taste": "Dry cognac.",
                    },
                    "triggered_memories": ["Signing her 1790 crescent-and-anchor witness wax beside Clarisse Bouchard on a humid Savannah wharf before Geneva ever offered her a seat."],
                    "emotions": {
                        "surface_emotion": "iced_aristocratic_tension",
                        "hidden_underlying_emotion": "bitter_reluctance_knowing_she_must_warn_katarina_without_yet_exposing_her_1790_secret",
                    },
                    "needs": ["Warn Katarina that Hofmann dismantles opponents through paper, not steel", "Hold Katarina strictly to Thursday's 72-hour Geneva deposition deadline"],
                    "intentions": "Place the encrypted call to Forsyth Square at 11:35 PM Savannah time sharp.",
                    "internal_monologue": "Warn her about Hofmann's Antwerp scalpel without giving away 1790 yet. If she beats his inspection tomorrow, Geneva stays out of Gruber's hands.",
                    "offscreen_activity": "In pre-dawn Geneva, Celeste prepares her encrypted diplomatic bridge to Forsyth Square, holding back her own 1790 co-witness secret while drafting sharp warnings on Dr. Dietrich Hofmann's archival methods.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_69_script},
        "player_handoff": {
            "active_dilemma": "Clarisse Bouchard's 1790 copper plate proves equal Eighth-Peer sovereignty alongside Vienna's Seven Houses, yet its sheared third-witness corner leaves an opening before Tuesday noon—and Celeste's encrypted Geneva call opens at 11:35 PM.",
            "prompt": "Advancing two hours and twenty-five minutes to Monday 11:35 PM inside the lamplit Forsyth Square upstairs gallery beside Gabriel, how do you take Celeste's encrypted Geneva call, share unhurried consenting closeness with Gabriel, and step through fade-to-black into Tuesday 6:50 AM's morning reckoning?",
        },
    }

    # =========================================================================
    # BEAT 70: Forsyth Upstairs Gallery - The Scarred Palm and the Morning Ledger
    # (CONSENSUAL INTIMACY #1: 50% Soft-Erotic Literary Prose / 50% Crisp HBO Fade-to-Black)
    # =========================================================================
    move_70 = (
        "Advancing two hours and twenty-five minutes to Monday night at 11:35 PM inside our warm lamplit "
        "Forsyth Square upstairs gallery, I listen evenly beside Gabriel as Celeste's sharp encrypted voice "
        "comes over the diplomatic speakerphone from Geneva, declining any theatrical panic over Dietrich "
        "Hofmann and holding steady on our 72-hour deposition pledge. Once the line clicks dark and rain "
        "brushes the shutters above our bolted brass sill, I turn unhurriedly into Gabriel's warmth, laying "
        "my silver-scarred left palm over the permanent silver scar along his ribs and meeting his slow "
        "kisses along my lips, throat, and collarbone with equal, unguarded breath and caressing closeness, "
        "before letting the night fade cleanly to black straight into Tuesday morning at 6:50 AM beside "
        "steaming coffee and the 1919 New Orleans letter to debate our morning move at River Street Hotel."
    )

    beat_70_script = (
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (MONDAY, 11:35 PM)\n\n"
        "Rain taps steadily against shuttered glass beside Gabriel's silver pocket watch and folded 1919 "
        "letter. Celeste's cool, razor-crisp voice hums through the black diplomatic speakerphone. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            50,
            {
                "emotional": "razor_unsentimental_rival_respect -> taut_alert_diplomatic_urgency",
                "knowledge_gained": "hofmann_already_linked_katarinas_1919_haus_bruckner_surety_to_genevas_72h_deposition",
            },
            "Celeste warned Katarina over an encrypted Geneva line that Dietrich Hofmann audits Houses into dust using banking law",
        )
        + "\n\nCELESTE (V.O.)\n"
        "Stop smiling through the static, Katarina; I can hear you thinking from Lake Geneva. Dietrich "
        "Hofmann is not Viktor Novak waving theatrical silver on a foggy dock. In 1968 he dismantled "
        "Antwerp's oldest seat using one notarized warehouse mortgage and a fountain pen.\n"
        "If you flinch on Henrik Lindholm's seventy-two-hour deposition Thursday afternoon, Alois Gruber "
        "takes my Geneva desk by Friday and Savannah stands alone against seven Austrian banks. Beat "
        "Hofmann's paper cleanly tomorrow at noon, and do not insult me by disappearing behind a veil.\n\n"
        "The speaker clicks silent. Gabriel sets the receiver down, stepping close into warm lamplight to "
        "cup Katarina's face gently, thumb brushing her warm cheek and lower lip as her scarred left palm "
        "rests steady over the healing silver rib scar beneath his unbuttoned shirt. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "location": "forsyth_gallery",
                "emotional": "unhurried_radiant_honest_belonging -> deeply_anchored_sensual_clarity",
            },
            "Gabriel and Katarina shared unhurried consenting closeness before confronting Tuesday's River Street Hotel dilemma in daylight",
        )
        + "\n\nGABRIEL\n"
        "Four centuries old and Celeste still hangs up without saying goodnight. Come here, Katarina. "
        "Easy, let that wool jacket slide off your shoulders onto the chair. Your pulse beats warm right "
        "here beneath my lips along your throat and collarbone, and your scarred palm feels steady as "
        "iron over my ribs.\n"
        "No velvet distance tonight, no keeping score between us. Feel how warm your breath is against "
        "my mouth when neither of us holds back a single inch.\n\n"
        "Slow kisses linger along jaw, neck, and parted lips as his warm palms caress her waist and spine "
        "in unhurried, equal closeness beside the golden hearth glow.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - MORNING (TUESDAY, 6:50 AM)\n\n"
        "Crisp Tuesday dawn brightens the writing desk beside two dark coffee mugs, the 1919 New Orleans "
        "letter, and Gabriel's closed silver pocket watch. Shirt open at the collar, Gabriel pours coffee "
        "and meets Katarina's eyes cleanly.\n\n"
        "GABRIEL\n"
        "Good morning, darling. Before we walk down to River Street Hotel at nine-fifteen with Raymond, "
        "put it on the kitchen table like we promised last week. You spotted that crack between Dietrich "
        "Hofmann and his proud young attaché Lukas Steiner yesterday afternoon.\n"
        "Steiner is Vienna's foreign customs weapon trying to freeze Bay Street and Margot's library, not "
        "an innocent Savannah neighbor. Still, if you plant a conditional rule on Steiner over lobby coffee "
        "this morning, make sure it builds its own clean off-switch and leaves every Savannah citizen "
        "untouched. Agreed?"
    )

    beat_70 = {
        "turn_metadata": {
            "beat_id": 70,
            "scene_title": "The Scarred Palm and the Morning Ledger",
            "location_id": "forsyth_gallery",
            "in_world_timestamp": "2026-11-24T06:50:00Z",
            "in_world_day_label": "Tuesday, Nov 24, 2026 - 6:50 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 40 minutes",
            "calendar_check": "Advances monotonically across Monday night into Tuesday morning (+2h 25m to 23:35 Monday call & intimacy, then FADE OUT / FADE IN +7h 15m to 2026-11-24T06:50:00Z, Tuesday Nov 24, 2026); 5h 10m remain until Beatrice Moreau's Tuesday noon sitting.",
            "why_cut_here": "Pairs Celeste's crisp Geneva warning with an unhurried 50% soft-erotic sensual / 50% HBO fade-to-black night, cutting straight into Tuesday morning coffee accountability where Gabriel honors his Beat 62 promise to argue honestly across the table before Katarina targets Vienna attaché Lukas Steiner.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Celeste wants Katarina to crush Hofmann's paper trap without flinching on Geneva's Thursday oath; Gabriel wants Katarina to keep her Savannah ethical boundary airtight if she moves against Austrian attaché Lukas Steiner.",
                    "what_if_they_fail": "Touching any innocent Savannah mortal breaks Helena and Beatrice's alliance instantly, while leaving Steiner unchecked lets Vienna freeze Bay Street before noon.",
                    "why_now": "Five hours and ten minutes remain until Tuesday's noon hearing at River Street Exchange.",
                },
                "value_charge_flip": "relational_clarity: quiet_sensual_sanctuary -> honest_daylight_ethical_accountability",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (307.5h / 720h; Tuesday noon hearing in 5h 10m) and trg_celeste_geneva_ninety_day_reckoning (307.5h / 2160h; Thursday 4:20 PM deposition deadline).",
                "someone_behaves_badly": "Celeste snaps acidly over the Geneva wire and hangs up without a single courteous goodbye, preserving their fierce unsentimental rivalry.",
            },
            "core_problem": "IS: Dietrich Hofmann fights with surgical banking law and Lukas Steiner is poised to weaponize Port Customs before noon; SHOULD: Katarina and Gabriel balance genuine unguarded partnership with razor-sharp ethical discipline when deploying psychological leverage strictly on a hostile foreign operative.",
            "pressure_and_dilemma": "Using a self-dissolving conditional trigger on foreign Directorate attaché Lukas Steiner walks the razor edge between Katarina's old manipulative reflexes and accountable strategic defense of Savannah.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "307.5h / 720.0h elapsed. Hard invariant reinforced cleanly by Gabriel over dawn coffee: zero innocent Savannah mortals touched, and any move on foreign attaché Lukas Steiner must include a clean self-dissolving release switch.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "307.5h / 2160.0h elapsed. Celeste reinforced over encrypted Geneva wire that failing Thursday's 72-hour deposition hands Geneva's western desk straight to Alois Gruber.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Celeste warned that Hofmann dismantled Antwerp in 1968 using pure notarized banking law",
                        "Katarina noticed the bruised-pride fault line between Hofmann and Lukas Steiner and meets Raymond at River Street Hotel at 9:15 AM",
                    ],
                    "falsely_believes": ["Dietrich Hofmann will remain at River Street Hotel all morning preparing his noon brief rather than walking up to Forsyth Square porch himself"],
                    "hides": ["Quiet deep warmth waking beside Katarina with zero secrets hidden under the floorboards"],
                    "must_not_know": ["Dietrich Hofmann already scheduled an unannounced 11:35 AM personal call on Forsyth Square's bolted front porch carrying Katarina's original 1919 Haus Bruckner credit slip"],
                },
                "npc_celeste": {
                    "knows": [
                        "Katarina took the Geneva call openly beside Gabriel and did not flinch at Thursday's 72-hour deadline",
                        "Hofmann already invoked Katarina's 1919 Haus Bruckner commercial surety",
                    ],
                    "falsely_believes": ["Her own concealed 1790 Savannah witness signature remains safely buried inside Vienna's sealed vault"],
                    "hides": ["Cold private fear over what happens if Hofmann unseals Vienna's missing second page before Friday"],
                    "must_not_know": ["Helena already excavated the sheared 1790 copper rubbing plate beneath Marcel's Bay Street cellar pointing toward her own 1790 wax seal"],
                },
            },
            "cause_and_effect": "Celeste warns over midnight Geneva wire that Hofmann ruins Houses through pure legal paper -> Because Katarina and Gabriel share unguarded consenting closeness and face Tuesday dawn coffee honestly -> Gabriel holds Katarina strictly to her Savannah ethical line before she meets Raymond Cleary at River Street Hotel to intercept Lukas Steiner.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Either silently enable any mind-control scheme or preach angrily against Katarina's nature.",
                    "original_chosen_reaction": "Move naturally from deeply warm, unhurried sensual closeness at midnight straight into calm, equal morning coffee accountability—distinguishing hostile foreign operative Steiner from innocent Savannah neighbors while insisting on a clean off-switch.",
                    "new_light_reframe": "Fulfills his Beat 62 vow ('argue across the kitchen table instead of walking out') with mature HBO adult grace.",
                    "voice_fingerprint_check": "Warm, dry, anchored Southern lyricism and moral clarity.",
                },
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Offer heartfelt gratitude for Katarina helping her Geneva audit.",
                    "original_chosen_reaction": "Deliver a razor-sharp 1968 Antwerp historical warning, mock Katarina through the static, and hang up coldly without saying goodnight.",
                    "new_light_reframe": "Keeps Celeste deliciously sharp, proud, and realistic across four centuries of rivalry.",
                    "voice_fingerprint_check": "Acid-crisp, unsentimental Geneva envoy cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Waking warm beside Gabriel and hearing him hold her to her own cleanest standard without mistrust or lecturing feels sturdier than any velvet alibi she ever built.",
                    "whole_life_pressure": "Meets Raymond Cleary inside River Street Hotel lobby at 9:15 AM; Beatrice's noon bench sits five hours away.",
                    "sensory_perceptions": {
                        "sight": "Pale Tuesday morning sun catching Gabriel's unbuttoned collar, the folded 1919 New Orleans letter, and two dark coffee mugs.",
                        "hearing": "Savannah garbage truck rumbling faintly down Drayton Street and quiet porcelain clinking on oak.",
                        "touch_and_kinesthetics": "Lingering warmth along her throat and collarbone paired with crisp morning linen.",
                        "smell": "Dark roast coffee, cool cedar, and warm skin.",
                        "taste": "Rich black coffee.",
                    },
                    "triggered_memories": ["Morning coffee beside this exact desk twelve days ago when Gabriel first set the solid brass Forsyth key next to the 1919 letter."],
                    "emotions": {
                        "surface_emotion": "serene_focused_warmth",
                        "hidden_underlying_emotion": "sharp_deliberate_clarity_designing_a_clean_self_dissolving_trap_for_lukas_steiner",
                    },
                    "needs": ["Meet Raymond Cleary cleanly at River Street Hotel at 9:15 AM", "Expose Steiner's off-docket customs freeze without touching a single Savannah citizen"],
                    "intentions": "Await player move advancing to 9:15 AM at River Street Hotel.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep earned ease after holding Katarina unguarded through the night sharpens his protective discernment.",
                    "whole_life_pressure": "Permanent silver rib scar aches faintly in damp November morning air as he leans over the coffee pot.",
                    "sensory_perceptions": {
                        "sight": "Katarina's silver left-palm scar resting calmly around her stoneware coffee mug.",
                        "hearing": "Soft morning wind rustling Forsyth Park live oaks outside the window.",
                        "touch_and_kinesthetics": "Warmth of dark linen resting lightly across his shoulders.",
                        "smell": "Fresh coffee and autumn rain fading off brick.",
                        "taste": "Bitter dark roast.",
                    },
                    "triggered_memories": ["Holding her hand after Beat 59's sunrise blood price on Tybee stone."],
                    "emotions": {
                        "surface_emotion": "warm_candid_steadiness",
                        "hidden_underlying_emotion": "quiet_pride_seeing_katarina_weigh_ethical_bounds_willingly",
                    },
                    "needs": ["Accompany Katarina and Raymond to River Street Hotel at 9:15 AM", "Watch the veranda entrances while she speaks with Lukas Steiner"],
                    "intentions": "Finish morning coffee, check his silver watch, and walk downstairs beside Katarina.",
                    "internal_monologue": "She heard me without bristle or deflection. Let Vienna bring its Antwerp scalpel; Savannah is sharper in daylight than Gruber knows.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet relish returning to River Street Hotel lobby as a free Savannah estate archivist rather than a compelled night clerk.",
                    "whole_life_pressure": "Checked on his mother's newly finished shingle roof before breakfast and brought a fresh thermos of vervain in his briefcase.",
                    "sensory_perceptions": {
                        "sight": "Polished Savannah marble floors and the familiar brass concierge bell at River Street Hotel.",
                        "hearing": "Former bell captain Marcus quietly whispering the 11:30 AM Port Registry courier pickup logged by Suite 402.",
                        "touch_and_kinesthetics": "Crisp collar of his own tailored gray suit resting clean against his neck.",
                        "smell": "Lemon wood polish and hotel espresso.",
                        "taste": "Bitter vervain.",
                    },
                    "triggered_memories": ["Standing terrified behind that exact concierge desk in Beat 6 while Celeste flashed a 1790 silver coin."],
                    "emotions": {
                        "surface_emotion": "poised_southern_courtesy",
                        "hidden_underlying_emotion": "quiet_triumph_reclaiming_this_lobby_completely_free",
                    },
                    "needs": ["Confirm Lukas Steiner's 11:30 AM Port Registry courier dispatch before Katarina arrives at 9:15 AM"],
                    "intentions": "Take a quiet corner table overlooking the marble veranda coffee bar and wait for Katarina and Gabriel.",
                    "internal_monologue": "Suite 402 ordered a private bonded courier for eleven-thirty straight to Port Registry. Mister Steiner thinks nobody reads bell-desk logs anymore.",
                    "offscreen_activity": "Arriving early at River Street Hotel as a free guest, Raymond Cleary chats warmly with his former bell captain and confirms Lukas Steiner booked an off-docket 11:30 AM courier run straight to Savannah Port Registry.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_70_script},
        "player_handoff": {
            "active_dilemma": "After Celeste's stark Geneva warning and an unhurried night leading into honest Tuesday dawn terms with Gabriel, Raymond Cleary awaits you inside River Street Hotel lobby with intelligence on Lukas Steiner's morning move.",
            "prompt": "Advancing two hours and twenty-five minutes to Tuesday 9:15 AM inside River Street Hotel's sunlit marble lobby, how do you receive Raymond's concierge intelligence and engage arrogant Austrian attaché Lukas Steiner?",
        },
    }

    # =========================================================================
    # BEAT 71: River Street Hotel Lobby - The Concierge's Memory and the Austrian Attaché
    # =========================================================================
    move_71 = (
        "Advancing two hours and twenty-five minutes to Tuesday morning at 9:15 AM, I step calmly across "
        "the sunlit marble lobby of River Street Hotel beside Gabriel, passing the exact marble columns "
        "where I once planted a fear-loop on Raymond twelve days ago. Greeting Raymond warmly as an equal "
        "over veranda coffee while he shares what his former bell captain logged for Suite 402, I clock "
        "Lukas Steiner striding across the lobby clutching a red-waxed Austrian customs pouch and meet "
        "his patronizing Viennese glare with dry, unhurried poise."
    )

    beat_71_script = (
        "INT. RIVER STREET HOTEL - MARBLE LOBBY & VERANDA BAR - DAY (TUESDAY, 9:15 AM)\n\n"
        "Morning river light gleams across pale Savannah marble. Raymond Cleary sits poised in a crisp "
        "gray suit beside the veranda rail, pouring steaming vervain from his thermos while nodding subtly "
        "toward the brass elevator banks. "
        + sc(
            "W",
            "location",
            "river_street_hotel",
            25,
            {
                "atmosphere": "formal_old_world_gauntlet -> sunlit_free_concierge_intelligence_ground",
            },
            "Raymond Cleary returned freely to River Street Hotel lobby as Bull & Bay Street's archivist",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_raymond_cleary",
            25,
            {
                "location": "river_street_hotel",
                "emotional": "razor_concierge_alertness -> dry_poised_mastery",
                "knowledge_gained": "steiner_booked_1130am_off_docket_port_registry_courier_bypassing_beatrices_noon_stay",
            },
            "Raymond learned from his former bell captain that Lukas Steiner booked an 11:30 AM off-docket customs freeze",
        )
        + "\n\nRAYMOND\n"
        "Feels mighty good sitting on the guest side of this marble rail owning my own morning, Miss "
        "Katarina. My old bell captain just checked Suite 402's dispatch slip. Doctor Hofmann left the "
        "hotel twenty minutes ago alone carrying a porcelain tea box and a leather folder, heading south "
        "toward Forsyth Park.\n"
        "Meanwhile, Mister Lukas Steiner booked a private bonded courier for eleven-thirty sharp straight "
        "to Savannah Port Registry carrying an emergency commercial freeze on Bay Street and Whitaker "
        "Archive. He means to slip that hold onto the county harbor rolls thirty minutes before Magistrate "
        "Moreau even raises her noon gavel.\n\n"
        "GABRIEL\n"
        "Hofmann heading south toward Forsyth Park alone while his attaché breaks Beatrice's stay behind "
        "his back. That explains why Steiner looks like a man rehearsing a promotion speech. Speak of "
        "the Austrian devil, Katarina; here he comes toward the espresso counter.\n\n"
        "Lukas Steiner marches cleanly toward the veranda coffee bar gripping a heavy crimson-waxed Vienna "
        "customs pouch. Spotting Katarina beside Raymond, he pauses with stiff, patronizing Viennese "
        "politeness. "
        + sc(
            "M",
            "person_or_agent",
            "npc_lukas_steiner",
            25,
            {
                "location": "river_street_hotel",
                "emotional": "prickly_austrian_impatience -> brittle_condescending_smugness",
                "knowledge_gained": "katarina_and_raymond_are_watching_his_morning_movements_at_river_street_hotel",
            },
            "Lukas Steiner spotted Katarina in River Street Hotel lobby and sneered at Savannah's provincial legal resistance",
        )
        + "\n\nSTEINER\n"
        "Frau Petrova. Waiting for a morning coffee beside the former hotel clerk? How charmingly "
        "democratic Savannah stays even twelve hours before a continental audit strips its favorite "
        "cellar bare. Tell Fraulein Helena she might save herself a muddy trip to Whitaker Street today.\n"
        "In Vienna we learn in our first semester at Graz Appellate School that provincial magistrates "
        "love dramatic noon speeches, yet commercial harbor registries run on nine-to-five customs stamps. "
        "Doctor Hofmann enjoys polite parlor philosophy and silver walking canes; some of us actually "
        "finish commercial enforcement paperwork on schedule so Director Gruber sees real results before "
        "lunch. Excuse me while I order a proper melange.\n\n"
        "RAYMOND\n"
        "Did you hear that tiny fracture in his voice when he said Doctor Hofmann's name, Miss Katarina? "
        "That young man hates carrying his senior's leather satchel more than he dislikes Savannah port law. "
        "Give him three minutes beside the espresso rail and watch how fast his Graz diploma starts talking "
        "over his own discretion."
    )

    beat_71 = {
        "turn_metadata": {
            "beat_id": 71,
            "scene_title": "The Concierge's Memory and the Austrian Attaché",
            "location_id": "river_street_hotel",
            "in_world_timestamp": "2026-11-24T09:15:00Z",
            "in_world_day_label": "Tuesday, Nov 24, 2026 - 9:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 25 minutes",
            "calendar_check": "Advances monotonically +2h 25m from Beat 70 (06:50 -> 09:15 UTC, Tuesday Nov 24, 2026); 2h 15m remain before Steiner's 11:30 AM off-docket customs courier and 2h 45m before Beatrice's noon sitting.",
            "why_cut_here": "Cuts on two interlocking reveals: Hofmann heading alone toward Forsyth Square carrying a porcelain box, and Lukas Steiner practically announcing his bruised Graz appellate ego and secret 11:30 AM Port Registry bypass right beside the veranda espresso counter.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Raymond want to stop Steiner's illegal 11:30 AM Port Registry freeze before it cripples Bay Street and Whitaker Archive; Steiner wants to prove he outmaneuvers both Savannah and his condescending boss Dietrich Hofmann.",
                    "what_if_they_fail": "Bay Street antique clearances and Margot Beauchamp's archive get locked in Port Registry bureaucracy thirty minutes before Beatrice Moreau opens noon record.",
                    "why_now": "Steiner is standing three feet away at the veranda espresso counter with the crimson customs pouch under his arm, 2h 15m before his courier arrives.",
                },
                "value_charge_flip": "tactical_opening: hidden_bypass_threat -> steiner_ego_exposed_while_hofmann_approaches_forsyth_square",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (309.92h / 720h; Steiner 11:30 AM bypass in 2h 15m) and trg_celeste_geneva_ninety_day_reckoning (309.92h / 2160h).",
                "someone_behaves_badly": "Lukas Steiner sneers openly at Raymond as 'the former hotel clerk' and boasts smugly about Graz Appellate School eclipsing both Savannah's magistrate and Hofmann's 'parlor philosophy'.",
            },
            "core_problem": "IS: Steiner intends to break Beatrice's stay with an 11:30 AM off-book Port Registry freeze while Hofmann heads toward Forsyth Square; SHOULD: Katarina turns Steiner's own Graz appellate pride into a self-correcting legal trap without touching any Savannah mortal.",
            "pressure_and_dilemma": "Planting a surgical conditional trigger on foreign Directorate operative Steiner must preserve his critical intelligence so he walks straight into Beatrice's noon chambers carrying his own secret freeze order, while leaving Raymond and Gabriel ready to intercept Hofmann at Forsyth Square by 11:35 AM.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "309.92h / 720.0h elapsed. Steiner prepares an unauthorized 11:30 AM Port Registry bypass targeting Bay Street and Whitaker Archive while Hofmann moves independently toward Forsyth Square.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "309.92h / 2160.0h elapsed. Thursday 4:20 PM sworn Geneva deposition window ticks steadily.",
                },
            ],
            "who_knows_what": {
                "npc_raymond_cleary": {
                    "knows": [
                        "Dietrich Hofmann left River Street Hotel heading south toward Forsyth Park carrying a porcelain tea box and leather folio",
                        "Lukas Steiner booked a bonded 11:30 AM courier to Savannah Port Registry to file an off-docket freeze",
                    ],
                    "falsely_believes": ["Steiner's smugness means he has Hofmann's secret blessing for the 11:30 AM bypass"],
                    "hides": ["Quiet steely dignity shrugging off Steiner's 'former hotel clerk' jab"],
                    "must_not_know": ["How exactly Katarina will wire the `Savannah Folio 1790-VII` release phrase into Steiner's mind in the next nine minutes"],
                },
                "npc_lukas_steiner": {
                    "knows": [
                        "Katarina and Raymond are sitting inside River Street Hotel lobby",
                        "His 11:30 AM bonded courier is booked to file his commercial harbor freeze before Beatrice's noon sitting",
                    ],
                    "falsely_believes": ["Katarina Petrova is powerless in broad hotel daylight and merely hoping for a hallway concession"],
                    "hides": ["Fierce hunger to outshine Dietrich Hofmann's cultured detachment and earn Director Alois Gruber's direct commendation"],
                    "must_not_know": ["Katarina is about to turn his own Graz appellate vanity into a precision conditional trigger"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Hofmann is headed south toward Forsyth Park with a porcelain box and folio",
                        "Steiner just handed Katarina his exact psychological lever: Graz Appellate School vanity",
                    ],
                    "falsely_believes": ["Hofmann might just be scouting Forsyth Square's neighborhood before noon"],
                    "hides": ["Cool protective focus texting Helena right now to meet them back at Forsyth Square by 11:30 AM"],
                    "must_not_know": ["Hofmann carries Katarina's original 1919 New Orleans Haus Bruckner credit slip inside that leather folder"],
                },
            },
            "cause_and_effect": "Raymond's free River Street Hotel contacts reveal Hofmann walking toward Forsyth Park and Steiner scheduling an illegal 11:30 AM Port Registry freeze -> Because Steiner gloats openly about Graz Appellate School outmaneuvering both Beatrice and Hofmann -> Katarina gets a clean nine-minute window beside the veranda espresso bar to plant a surgical trigger strictly on Vienna's hostile attaché.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lukas_steiner",
                    "obvious_cliche_reaction": "Flee silently upon seeing Katarina.",
                    "original_chosen_reaction": "Pause deliberately to condescend to Raymond as 'the former hotel clerk' and brag thinly about Graz Appellate School beating Hofmann's 'parlor philosophy' on commercial paperwork.",
                    "new_light_reframe": "Reveals authentic human pettiness and career resentment that makes Katarina's upcoming psychological trigger feel completely inevitable.",
                    "voice_fingerprint_check": "Stiff, credential-flaunting Austrian civil-service superiority.",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "obvious_cliche_reaction": "Snap back angrily at Steiner's insult.",
                    "original_chosen_reaction": "Ignore the slight with effortless Savannah composure, sipping his own vervain thermos on the guest side of the marble rail he once feared.",
                    "new_light_reframe": "Contrasts Beat 6's terrified pawn against Beat 71's completely sovereign adult man.",
                    "voice_fingerprint_check": "Quiet, dignified, sharp Savannah hospitality precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Steiner dismiss Hofmann's 'parlor philosophy' while clutching his Graz Appellate vanity clicks every gear into place cleanly.",
                    "whole_life_pressure": "Must handle Steiner cleanly in under ten minutes, then get back to Forsyth Square before Hofmann arrives.",
                    "sensory_perceptions": {
                        "sight": "Bright crimson Vienna wax seal protruding slightly from Lukas Steiner's slim leather pouch.",
                        "hearing": "Hiss of the veranda espresso wand and Steiner's stiff clipped Austrian vowels.",
                        "touch_and_kinesthetics": "Warm ceramic cup steady against her fingers beside the faint silver palm scar.",
                        "smell": "Fresh roasted espresso, vervain steam, and marble floor polish.",
                        "taste": "Rich coffee.",
                    },
                    "triggered_memories": ["Standing by this exact marble column twelve days ago planting a dread loop on innocent Raymond—and choosing a vastly cleaner, self-dissolving rule strictly on Vienna's hostile attaché today."],
                    "emotions": {
                        "surface_emotion": "silk_smooth_analytical_poise",
                        "hidden_underlying_emotion": "surgical_focus_honoring_gabriels_clean_off_switch_rule",
                    },
                    "needs": ["Step beside Steiner at the espresso counter and plant trg_steiner_harbor_manifest_escrow with a clean release switch"],
                    "intentions": "Await player move planting Trigger #1 on Lukas Steiner in Beat 72.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "Steiner's condescending sneer only sharpens Raymond's quiet resolve to see Bay Street and Bull Street protected.",
                    "whole_life_pressure": "Needs to pick up acid-free storage sleeves for Helena's 1790 copper plate on his walk back to Bull Street.",
                    "sensory_perceptions": {
                        "sight": "Steiner straightening his silk tie proudly as he waits for his melange.",
                        "hearing": "Gabriel quietly tapping a short text to Helena across the table.",
                        "touch_and_kinesthetics": "Warm stainless steel vervain thermos steady beneath his palm.",
                        "smell": "Espresso and river breeze through the open veranda doors.",
                        "taste": "Clean bitter vervain.",
                    },
                    "triggered_memories": ["Bolting Forsyth Square's brass porch sill shut beside Marcel twelve days ago."],
                    "emotions": {
                        "surface_emotion": "unflappable_southern_poise",
                        "hidden_underlying_emotion": "quiet_amusement_knowing_katarina_just_measured_steiner_down_to_the_millimeter",
                    },
                    "needs": ["Get back to Bull Street to brief Helena and prepare for Beatrice's noon sitting"],
                    "intentions": "Watch the veranda rail discreetly while Katarina speaks with Lukas Steiner.",
                    "internal_monologue": "Former hotel clerk, indeed. Let us see how smart Graz Appellate School looks at twelve-ten when Magistrate Moreau opens her ledger.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Calm tactical discipline keeps both eyes on the lobby exits while giving Katarina full room to work.",
                    "whole_life_pressure": "Wants to be standing on Forsyth Square's porch before Dietrich Hofmann lifts his silver-headed cane to knock.",
                    "sensory_perceptions": {
                        "sight": "Katarina rising smoothly toward the sunlit espresso bar with zero theatrical swagger.",
                        "hearing": "Quiet clink of hotel spoons and distant River Street cargo horns.",
                        "touch_and_kinesthetics": "Silver pocket watch warm inside his waistcoat.",
                        "smell": "Coffee beans and damp river air.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Morning coffee two hours ago when Katarina met his honesty evenly without flinching."],
                    "emotions": {
                        "surface_emotion": "relaxed_alert_steadiness",
                        "hidden_underlying_emotion": "sharp_curiosity_about_what_hofmann_carried_toward_forsyth_square",
                    },
                    "needs": ["Keep watch on Steiner's perimeter", "Return to Forsyth Square right after Beat 72 to meet Helena and face Hofmann"],
                    "intentions": "Cover the veranda rail beside Raymond and watch Steiner's posture closely.",
                    "internal_monologue": "Two minutes with Graz Appellate pride, then straight back to Forsyth Square. Let us find out what Dietrich Hofmann brought inside that porcelain box.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_dietrich_hofmann",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unhurried Viennese pleasure strolling down quiet oak-lined Bull Street toward Forsyth Square like a civilized guest.",
                    "whole_life_pressure": "Wants to test Katarina privately before noon's public record locks both sides into open institutional war.",
                    "sensory_perceptions": {
                        "sight": "Spanish moss swaying slow above Forsyth Park's pale iron fountain.",
                        "hearing": "Crisp tap of his silver-headed walking cane across historic Savannah brick.",
                        "touch_and_kinesthetics": "Warm porcelain box of Viennese plum tea resting neatly under his left arm beside the 1919 Haus Bruckner folio.",
                        "smell": "Autumn live oaks and warm damp earth.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": ["Reading Katarina's crisp cursive signature on Haus Bruckner's 1919 New Orleans credit draft a century ago."],
                    "emotions": {
                        "surface_emotion": "cultured_philosophical_calm",
                        "hidden_underlying_emotion": "genuine_curiosity_whether_katarina_will_reject_a_flawless_velvet_buyout",
                    },
                    "needs": ["Offer Katarina one clean, painless velvet settlement at Forsyth Square before Tuesday noon's public clash"],
                    "intentions": "Stop for a quiet stroll around Forsyth Park fountain and arrive at Forsyth Square townhouse porch at 11:35 AM sharp.",
                    "internal_monologue": "Give an old survivor one immaculate velvet exit before noon. If she takes it, Vienna wins by lunch. If she refuses, we learn exactly what Savannah made of her.",
                    "offscreen_activity": "Carrying a sealed box of Viennese plum tea and Katarina's original 1919 Haus Bruckner credit slip, Dr. Dietrich Hofmann strolls south through Forsyth Park toward Katarina and Gabriel's townhouse for an unannounced 11:35 AM call.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_71_script},
        "player_handoff": {
            "active_dilemma": "Lukas Steiner intends to break Beatrice's stay with an off-docket 11:30 AM Port Registry customs freeze on Bay Street and Whitaker Archive—and he is standing three feet away at the veranda espresso counter nursing bruised Graz appellate pride.",
            "prompt": "Nine minutes later at Tuesday 9:24 AM beside River Street Hotel's sunlit veranda espresso counter, how do you engage foreign Vienna attaché Lukas Steiner's appellate pride and plant your first intricate, self-dissolving conditional trigger of Season 2 without touching a single Savannah mortal?",
        },
    }

    # =========================================================================
    # BEAT 72: River Street Hotel Veranda - The Escrow Pride Trap (NEW TRIGGER #1 PLANTED)
    # =========================================================================
    move_72 = (
        "Stepping calmly beside Lukas Steiner at River Street Hotel's sunlit veranda espresso counter at "
        "9:24 AM, strictly targeting Vienna's foreign customs operative while leaving every Savannah clerk "
        "and barista completely untouched, I compliment his Graz Appellate School credentials with quiet "
        "respect that Dietrich Hofmann never gives him, catching his sharp eyes over the rim of his "
        "porcelain cup. Planting trg_steiner_harbor_manifest_escrow cleanly onto his own fierce Austrian "
        "procedural pride, I bind him so that whenever he attempts to file any closed-door Seven-House "
        "harbor freeze or seizure order against Bull Street, Bay Street, or Whitaker Archive without a "
        "Savannah public docket stamp, he feels an irresistible pride-driven certainty to deliver a "
        "duplicate carbon directly to Magistrate Beatrice Moreau's open bench and delay filing ninety "
        "minutes to verify stamp alignment, with Exception 1 freezing him mid-stride if Hofmann invokes "
        "Paragraph Sieben in German holding the brass Vienna notary ring, and Exception 2 dissolving the "
        "rule cleanly to zero with full clear-headed awareness the instant Helena or Raymond speaks "
        "Savannah Folio 1790-VII aloud."
    )

    beat_72_script = (
        "INT. RIVER STREET HOTEL - VERANDA COFFEE BAR - DAY (TUESDAY, 9:24 AM)\n\n"
        "Sunlight strikes across the brass espresso rail as Lukas Steiner lifts his porcelain melange cup, "
        "meeting Katarina's calm, unhurried gaze squarely. Not a single Savannah server glances their way "
        "as Katarina's soft Austrian-inflected cadence settles straight into Steiner's bruised pride. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_steiner_harbor_manifest_escrow",
            100,
            {
                "name": "Lukas Steiner Graz Appellate Escrow Pride Trap",
                "activation_status": "active",
                "condition": "Whenever Vienna Directorate Attaché Lukas Steiner attempts to file any closed-door Seven-House harbor interdict, customs freeze, or archive seizure order against Bull Street, Bay Street, or Whitaker Archive without a Savannah public docket stamp, his fierce Graz appellate pride compels him to deliver a duplicate carbon straight to Magistrate Beatrice Moreau's open bench and hold filing ninety minutes to verify stamp ink alignment.",
                "exceptions": [
                    "Collision Override: If Dr. Dietrich Hofmann invokes Vienna's 'Paragraph Sieben' in German while displaying his brass Vienna notary ring, Steiner locks frozen mid-motion torn between Graz appellate rigor and Directorate hierarchy",
                    "Clean Self-Dissolving Release Switch: If Helena or Raymond Cleary states the exact archive citation 'Savannah Folio 1790-VII' aloud to Steiner, the compulsion dissolves cleanly to zero, restoring his uncompelled conscience with full clarity about what Hofmann attempted to conceal",
                ],
                "hard_invariants": [
                    "Strictly targets foreign Vienna Directorate operative Lukas Steiner; zero innocent Savannah mortals touched",
                    "Preserves Steiner's sharp legal intelligence, Austrian dignity, and physical safety completely intact",
                    "Auto-expires cleanly upon Exception 2 release or Dec 11 Vienna audit closure",
                ],
                "intensity_driver": "Sharpens to peak appellate conviction as Steiner's 11:30 AM Port Registry courier window approaches",
                "cooldown_or_timer_hours": 3.0,
            },
            "Katarina planted trg_steiner_harbor_manifest_escrow on foreign Vienna attaché Lukas Steiner honoring zero-mortal-innocent and clean-release invariants",
            trigger_id="trg_steiner_harbor_manifest_escrow",
            targets=["npc_lukas_steiner"],
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_lukas_steiner",
            75,
            {
                "emotional": "brittle_condescending_smugness -> crisp_self_righteous_appellate_certainty",
                "psychological_defense": "compelled_graz_escrow_pride_intact_intelligence_preserved",
                "knowledge_gained": "convinced_delivering_a_duplicate_carbon_to_beatrice_moreau_makes_his_customs_filing_bulletproof",
            },
            "Lukas Steiner absorbed trg_steiner_harbor_manifest_escrow as his own brilliant Graz appellate rigor",
        )
        + "\n\nSTEINER\n"
        "Wait a second. You actually know Professor Lindner's appellate chair at Graz? Dietrich Hofmann "
        "barely remembers which faculty awarded my doctorate; he treats every modern customs jurist like "
        "a glorified luggage porter. Yes, precisely, Frau Petrova! Sloppy back-channel filings are how "
        "amateurs lose appeals in Geneva, and nobody from Graz ever lets a procedural defect hand an "
        "opposing magistrate an easy reversal.\n"
        "In fact, now that I check my eleven-thirty Port Registry folder, filing a closed-door customs "
        "freeze without dropping a duplicate notarized carbon straight onto Magistrate Moreau's open desk "
        "first would be beneath Graz standards! Ninety extra minutes to verify ink alignment on public "
        "record makes my port hold completely appeal-proof. Let me call my bonded courier to move pickup "
        "to one o'clock sharp. Hofmann will have to admit nobody out-lawyers Lukas Steiner.\n\n"
        "Steiner adjusts his silk tie crisply, sets a twenty-dollar bill beside his saucer, and strides "
        "briskly back toward the elevator bank clutching his crimson pouch with gleaming professional zeal.\n\n"
        "GABRIEL\n"
        "Clean work, Katarina. Not a single Savannah clerk touched, his own sharp brain still ticking at "
        "full speed, and a built-in off-switch waiting right inside Raymond's archive citation. At twelve-ten "
        "sharp he walks straight into Beatrice Moreau's open courtroom carrying Hofmann's secret freeze "
        "order like a trophy, and if Hofmann tries pulling Vienna rank, Raymond snaps Steiner awake in "
        "front of the whole bench.\n\n"
        "RAYMOND\n"
        "I already have Margot Beauchamp's certified citation folded neat inside my breast pocket: Savannah "
        "Folio 1790-VII. And just in case Doctor Hofmann tries spinning tales about hotel registers before "
        "noon, my old bell captain already sent me copies of the Charleston charter launch manifest too. "
        "Which leaves us two clean hours to get back to Forsyth Square before Doctor Hofmann knocks on "
        "your front door with that porcelain tea box. Miss Helena just texted back: she is already sitting "
        "inside your parlor brewing fresh vervain so Vienna's Auditor does not catch anybody alone."
    )

    beat_72 = {
        "turn_metadata": {
            "beat_id": 72,
            "scene_title": "The Escrow Pride Trap",
            "location_id": "river_street_hotel",
            "in_world_timestamp": "2026-11-24T09:24:00Z",
            "in_world_day_label": "Tuesday, Nov 24, 2026 - 9:24 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 minutes",
            "calendar_check": "Advances monotonically +9 minutes from Beat 71 (09:15 -> 09:24 UTC, Tuesday Nov 24, 2026); 2h 11m until Hofmann's 11:35 AM Forsyth porch call and 2h 36m until Beatrice's noon bench.",
            "why_cut_here": "Cuts right after Katarina plants Season 2's first intricate conditional trigger (`trg_steiner_harbor_manifest_escrow`) cleanly onto foreign Vienna attaché Lukas Steiner while Raymond confirms Helena is already waiting inside Forsyth Square parlor ahead of Hofmann's unannounced visit.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants Steiner's secret 11:30 AM off-docket customs freeze exposed directly on Beatrice Moreau's open noon record; Steiner wants his Graz appellate rigor respected above Hofmann's aristocratic dismissal.",
                    "what_if_they_fail": "Steiner freezes Bay Street and Whitaker Archive quietly at 11:30 AM before Beatrice's gavel even rises.",
                    "why_now": "Steiner is two hours away from handing his crimson pouch to a bonded Port Registry courier.",
                },
                "value_charge_flip": "customs_ambush: secret_1130_bypass -> armed_noon_boomerang_aimed_at_hofmann",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (310.07h / 720h), trg_celeste_geneva_ninety_day_reckoning (310.07h / 2160h), and newly planted trg_steiner_harbor_manifest_escrow (0.0h / 3.0h).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Vienna's attaché plans an illegal 11:30 AM back-channel customs strike; SHOULD: Katarina uses precision psychological leverage strictly on a hostile foreign operative—leaving his intelligence intact and wiring a clean release switch—so Steiner's own pride exposes Hofmann at noon.",
            "pressure_and_dilemma": "Even with Steiner's off-docket freeze turned into a noon trap, Dr. Dietrich Hofmann himself is already walking toward Forsyth Square carrying a far subtler personal weapon.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "310.07h / 720.0h elapsed. Hard invariant preserved cleanly: zero innocent Savannah mortals touched.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "310.07h / 2160.0h elapsed. Thursday 4:20 PM sworn Geneva deposition window holds steady.",
                },
                {
                    "trigger_id": "trg_steiner_harbor_manifest_escrow",
                    "status": "active_latent",
                    "targets": ["npc_lukas_steiner"],
                    "interaction_or_collision": "Newly planted (0.0h / 3.0h) strictly on foreign Vienna Directorate operative Lukas Steiner. Routes any closed-door harbor freeze straight to Beatrice's open noon desk unless Hofmann collides via Paragraph Sieben or Raymond/Helena dissolve it cleanly via Savannah Folio 1790-VII.",
                },
            ],
            "who_knows_what": {
                "npc_lukas_steiner": {
                    "knows": [
                        "He just decided to delay his 11:30 AM Port Registry filing by ninety minutes and hand a duplicate carbon straight to Magistrate Beatrice Moreau at noon",
                        "Katarina Petrova actually knew Professor Lindner's Graz appellate chair",
                    ],
                    "falsely_believes": ["Walking a duplicate carbon onto Beatrice's open noon bench is 100% his own brilliant Graz legal masterstroke to prove superiority over Dietrich Hofmann"],
                    "hides": ["Glowing private satisfaction imagining Hofmann's surprise when his filing turns out completely appeal-proof"],
                    "must_not_know": ["Katarina just planted trg_steiner_harbor_manifest_escrow on him beside the veranda espresso bar"],
                    "nested_tom": ["Steiner believes Hofmann thinks he is merely an errand boy who does not understand appellate perfection"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Katarina honored every line of their morning kitchen-table pact: zero Savannah innocents touched, Steiner's intelligence preserved, and a clean Folio 1790-VII release switch wired in",
                        "Helena is already waiting inside Forsyth Square parlor ahead of Hofmann's visit",
                    ],
                    "falsely_believes": ["Hofmann is simply coming to Forsyth Square to issue a polite verbal warning before noon"],
                    "hides": ["Quiet admiring grin watching Katarina execute surgical restraint instead of old predatory habits"],
                    "must_not_know": ["Hofmann is bringing Katarina's original 1919 Haus Bruckner credit slip and offering a painless velvet buyout"],
                },
                "npc_raymond_cleary": {
                    "knows": [
                        "Steiner just reversed his 11:30 AM secret bypass and intends to walk his duplicate carbon straight into Beatrice's noon chambers",
                        "Helena has fresh vervain brewing inside Forsyth Square parlor",
                    ],
                    "falsely_believes": ["Knowing the phrase 'Savannah Folio 1790-VII' is merely a useful courtroom citation for noon"],
                    "hides": ["Steely quiet readiness memorizing the exact archive folio number word for word"],
                    "must_not_know": ["Speaking 'Savannah Folio 1790-VII' aloud at noon will literally snap Steiner's mind completely free from Hofmann's Paragraph Sieben collision"],
                },
            },
            "cause_and_effect": "Katarina engages foreign attaché Lukas Steiner's Graz appellate vanity beside the sunlit espresso bar -> Because trg_steiner_harbor_manifest_escrow binds Steiner to deliver a duplicate carbon of his secret freeze straight to Beatrice Moreau's open noon bench with a clean Folio 1790-VII off-switch -> Katarina, Gabriel, and Raymond hurry back to Forsyth Square to meet Helena ahead of Dietrich Hofmann's arrival.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lukas_steiner",
                    "obvious_cliche_reaction": "Turn glassy-eyed and monotone like a zombie puppet.",
                    "original_chosen_reaction": "Light up with sharp, boastful Graz academic pride over Professor Lindner's chair, rationalize his ninety-minute delay as making his own filing appeal-proof, and stride off beaming to out-lawyer his boss.",
                    "new_light_reframe": "Exemplifies intellectual psychological control that preserves an adult target's wit, voice, and dignity intact.",
                    "voice_fingerprint_check": "Brisk, proud, credential-obsessed Austrian legal perfectionist.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Scold Katarina anyway for using compulsion.",
                    "original_chosen_reaction": "Acknowledge plainly that she honored every line of their morning pact—zero innocent Savannah citizens touched and a clean off-switch built right in.",
                    "new_light_reframe": "Shows genuine mutual trust earned through consistent restraint.",
                    "voice_fingerprint_check": "Warm, dry, grounded Savannah partner voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Executing a razor-sharp conditional rule with an explicit release switch and zero collateral damage to Savannah feels completely different from five centuries of reckless domination.",
                    "whole_life_pressure": "Two hours until Dietrich Hofmann knocks on Forsyth Square's bolted front porch.",
                    "sensory_perceptions": {
                        "sight": "Lukas Steiner's crisp wool shoulders disappearing swiftly into the brass elevator doors.",
                        "hearing": "Soft clatter of porcelain cups as the hotel veranda hums on untouched.",
                        "touch_and_kinesthetics": "Warm brass Forsyth key solid inside her pocket.",
                        "smell": "Fresh espresso and river air.",
                        "taste": "Clean dark roast.",
                    },
                    "triggered_memories": ["Wiring Owen Gallagher's 'Scot-1790-Four' release switch into Quartermaster Jiri Horak's mind on Tybee dock twelve days ago."],
                    "emotions": {
                        "surface_emotion": "composed_velvet_precision",
                        "hidden_underlying_emotion": "steady_alert_curiosity_about_what_hofmann_plans_on_forsyth_porch",
                    },
                    "needs": ["Return to Forsyth Square before 11:35 AM and meet Dietrich Hofmann on her own home ground beside Gabriel and Helena"],
                    "intentions": "Await player move advancing to Tuesday 11:35 AM at Forsyth Square parlor.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_lukas_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "trg_steiner_harbor_manifest_escrow hums seamlessly beneath his genuine Graz academic vanity, making open-bench verification feel like pure self-authored brilliance.",
                    "whole_life_pressure": "Must phone his 11:30 AM bonded courier to shift pickup to 1:00 PM so he can drop the duplicate carbon onto Beatrice Moreau's desk at 12:10 PM sharp.",
                    "sensory_perceptions": {
                        "sight": "Red Vienna wax ribbon gleaming neat across his customs folder inside the mirrored elevator.",
                        "hearing": "Soft chime of floor four arriving.",
                        "touch_and_kinesthetics": "Stiff new leather heel still pinching slightly yet forgotten beneath professional triumph.",
                        "smell": "Polish and fresh coffee.",
                        "taste": "Sweet melange foam.",
                    },
                    "triggered_memories": ["Professor Lindner praising his flawless appellate service-of-notice brief in Graz."],
                    "emotions": {
                        "surface_emotion": "crisp_triumphant_professionalism",
                        "hidden_underlying_emotion": "eager_vanity_ready_to_impress_magistrate_moreau_and_humble_hofmann",
                    },
                    "needs": ["Prepare a clean duplicate carbon of the Bay Street/Whitaker freeze order for 12:10 PM public delivery"],
                    "intentions": "Reschedule the bonded courier for 1:00 PM and walk straight to River Street Exchange before noon.",
                    "internal_monologue": "Ninety minutes to verify stamp ink alignment on open court record. Dietrich Hofmann thinks Graz only teaches clerks; wait until he sees an appeal-proof filing at twelve-ten.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Calm home-ground readiness boiling fresh vervain inside Forsyth Square parlor ahead of Vienna's Auditor.",
                    "whole_life_pressure": "Locked the 1790 copper rubbing plate securely inside Bull Street's steel vault before walking over to Forsyth Square.",
                    "sensory_perceptions": {
                        "sight": "Morning sun glinting off the two solid brass wood screws Marcel drove flush into Forsyth Square's threshold plate twelve days ago.",
                        "hearing": "Copper kettle whistling softly in the parlor kitchenette.",
                        "touch_and_kinesthetics": "Warm ceramic mug of bitter vervain steady in her palms and sapphire brooch pinned crisp on her collar.",
                        "smell": "Steeped vervain and old oak floors.",
                        "taste": "Bitter herb tea.",
                    },
                    "triggered_memories": ["Marcel joking twelve days ago that anyone from Vienna would have to knock like civilized people now."],
                    "emotions": {
                        "surface_emotion": "grounded_watchful_poise",
                        "hidden_underlying_emotion": "sharp_curiosity_to_see_dietrich_hofmann_knock_on_a_sealed_door",
                    },
                    "needs": ["Keep vervain ready in Forsyth parlor and stand beside Katarina and Gabriel as equal peers when Hofmann knocks"],
                    "intentions": "Pour three hot cups of vervain and wait calmly beside the open parlor hearth.",
                    "internal_monologue": "Zero loose brass lips left on this porch. Let Vienna's senior archivist knock properly and state his price.",
                    "offscreen_activity": "Having locked the 1790 copper plate safely inside Bull Street's steel vault, Helena brews fresh vervain tea inside Forsyth Square parlor so she, Katarina, and Gabriel greet Dr. Dietrich Hofmann together on sovereign ground.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_72_script},
        "player_handoff": {
            "active_dilemma": "Lukas Steiner is now unknowingly wired to expose Vienna's secret freeze order at Beatrice's noon bench—yet Dr. Dietrich Hofmann himself is strolling up Forsyth Square's brick walk carrying a porcelain box of Viennese plum tea and a private folder.",
            "prompt": "Advancing two hours and eleven minutes to Tuesday 11:35 AM inside Forsyth Square parlor beside Gabriel and Helena, how do you answer three crisp cane knocks at the permanently bolted brass sill and face Dietrich Hofmann's velvet buyout offer?",
        },
    }

    return [
        (move_69, beat_69),
        (move_70, beat_70),
        (move_71, beat_71),
        (move_72, beat_72),
    ]


def _build_beats_73_to_76() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 73-76 (Hofmann knocks on the permanently bolted Forsyth brass sill
    offering a 1919 velvet buyout, Trigger #1 fires/collides/dissolves at Beatrice's noon
    bench, New Trigger #2 trg_seven_house_discovery_paradox planted, and Margot Beauchamp
    traces the sheared copper plate corner to Celeste's 1790 crescent-and-anchor seal)."""

    # =========================================================================
    # BEAT 73: Forsyth Square Parlor - The Knock on the Bolted Brass Sill
    # =========================================================================
    move_73 = (
        "Advancing two hours and eleven minutes to Tuesday morning at 11:35 AM inside Forsyth Square "
        "parlor beside Gabriel and Helena, I hear three calm, measured cane knocks strike our front oak "
        "door directly above Marcel's permanently bolted brass threshold plate. Inviting Dr. Dietrich "
        "Hofmann across the threshold unarmed with zero velvet games, I accept his sealed Viennese plum "
        "tea box politely onto the mahogany table, look squarely down at my own 1919 New Orleans Haus "
        "Bruckner credit signature laid beside Gabriel's silver pocket watch, and let Hofmann name his "
        "velvet buyout price in full daylight before Helena and Gabriel."
    )

    beat_73_script = (
        "INT. FORSYTH SQUARE TOWNHOUSE PARLOR - DAY (TUESDAY, 11:35 AM)\n\n"
        "Dr. Dietrich Hofmann pauses politely at the front oak door, glancing down once with dry approval "
        "at the two solid brass screws holding the threshold plate flush, before laying a porcelain tea "
        "box and a yellowed 1919 New Orleans Haus Bruckner credit slip onto the parlor table. "
        + sc(
            "W",
            "object",
            "obj_1919_haus_bruckner_slip",
            50,
            {
                "spatial_location": "forsyth_parlor_table_beside_silver_watch",
                "physical_condition": "authentic_1919_new_orleans_credit_voucher_bearing_katarina_signature",
                "ownership_possession": "presented_by_dietrich_hofmann_as_diplomatic_leverage",
            },
            "Dr. Dietrich Hofmann laid Katarina's original 1919 Haus Bruckner credit slip onto Forsyth parlor table",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_dietrich_hofmann",
            50,
            {
                "location": "forsyth_parlor",
                "emotional": "razor_polite_diplomatic_command -> silk_persuasive_chessmaster_calm",
                "knowledge_gained": "forsyth_porch_sill_is_bolted_shut_and_katarina_refuses_private_backroom_deals",
            },
            "Hofmann offered Katarina a velvet buyout wiping her 1919 surety and saving Celeste in exchange for dropping Helena's peer claim",
        )
        + "\n\nHOFMANN\n"
        "A bolted brass sill and fresh vervain steam at eleven-thirty-five. How refreshing after Prague's "
        "melodrama. Please accept the Viennese plum tea with zero obligation, Frau Petrova, and spare one "
        "civilized minute for an old banking sheet.\n"
        "New Orleans, October 1919. Your own crisp handwriting on Haus Bruckner stationery, signed two "
        "weeks before you slipped out of Louisiana. We are both adults who survived three European empires "
        "by knowing when a war costs more than the room is worth. Sign a quiet Vienna probate trusteeship "
        "over Bay Street's 1790 cellar vault before noon, drop Fraulein Helena's peerage claim, and look "
        "what I give you by sunset.\n"
        "Haus Bruckner burns this 1919 surety in your hearth right now, Vienna instructs our Geneva bench "
        "to confirm Celeste's voting seat without a single hearing, and Helena keeps her Bull Street studio "
        "untouched. Zero blood, zero hearings, zero risk to your lovely new home. Every version of "
        "Katarina Petrova from 1712 to 1986 takes that ink in ten seconds flat.\n\n"
        "Helena steps smoothly into the lamplight holding her warm vervain mug, her sapphire brooch bright "
        "at her collar, her expression calm and iron-steady.\n\n"
        "HELENA\n"
        "Notice how politely he leaves out the small print, Katarina. If I sign away Clarisse Bouchard's "
        "peerage today, Vienna owns every brick under Marcel's cellar tomorrow and turns Savannah's "
        "sanctuary into an Austrian branch office forever. No pressure, though; it is your 1919 signature "
        "sitting next to Gabriel's watch.\n\n"
        "GABRIEL\n"
        "Funny thing about that 1919 credit slip, Doctor Hofmann. The woman who signed it in New Orleans "
        "also left an unburned letter sitting upstairs on our desk saying she was tired of running out of "
        "rooms she actually liked. We have twenty-five minutes until Magistrate Moreau's noon gavel.\n\n"
        "HOFMANN\n"
        "A pity. Truly. A quiet afternoon of plum tea would have spared Savannah a great deal of Austrian "
        "paperwork. Keep the porcelain box anyway, Frau Petrova; we shall see what your new honesty looks "
        "like on Beatrice Moreau's open docket at twelve o'clock sharp."
    )

    beat_73 = {
        "turn_metadata": {
            "beat_id": 73,
            "scene_title": "The Knock on the Bolted Brass Sill",
            "location_id": "forsyth_parlor",
            "in_world_timestamp": "2026-11-24T11:35:00Z",
            "in_world_day_label": "Tuesday, Nov 24, 2026 - 11:35 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 11 minutes",
            "calendar_check": "Advances monotonically +2h 11m from Beat 72 (09:24 -> 11:35 UTC, Tuesday Nov 24, 2026); 25 minutes remain until Beatrice Moreau's noon sitting and 35 minutes until Steiner's 12:10 PM carbon delivery.",
            "why_cut_here": "Cuts the instant Katarina, Helena, and Gabriel reject Dietrich Hofmann's most seductive velvet exit—honoring Beat 6's bolted brass sill and Beat 7's 1919 New Orleans letter—sending both sides straight into Beatrice Moreau's noon courtroom.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hofmann wants Katarina to revert to her five-century survivalist pragmatism and accept a velvet buyout trading Helena's Eighth-Peer status for instant peace; Katarina wants unmasked loyalty and full Savannah sovereignty.",
                    "what_if_they_fail": "Accepting the buyout hands Bay Street's 1790 foundation to Vienna forever; refusing guarantees open continental legal war at noon.",
                    "why_now": "Twenty-five minutes remain before Magistrate Moreau's noon sitting locks both sides onto public record.",
                },
                "value_charge_flip": "temptation_test: painless_velvet_buyout_offered -> unmasked_coalition_refuses_and_walks_to_noon_court",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (312.25h / 720h), trg_celeste_geneva_ninety_day_reckoning (312.25h / 2160h), and trg_steiner_harbor_manifest_escrow (2.18h / 3.0h, primed to fire at 12:10 PM).",
                "someone_behaves_badly": "Hofmann casually invokes Katarina's 1919 New Orleans flight right in front of Gabriel and Helena, framing betrayal of Helena's lineage as sensible adult housekeeping.",
            },
            "core_problem": "IS: Hofmann offers a genuine, tempting escape hatch that saves Celeste and erases Katarina's 1919 debt at the price of quietly selling out Helena's ancestral peerage; SHOULD: Five centuries of hollow velvet exits stay dead on the parlor table as the coalition answers Vienna openly at noon.",
            "pressure_and_dilemma": "Saying no to Hofmann's clean buyout proves Katarina's Season 1 transformation is irreversible, yet forces her to spring Steiner's trap cleanly at noon without misfiring.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "312.25h / 720.0h elapsed. Hofmann attempted an off-bench private settlement twenty-five minutes before Tuesday's noon hearing and was refused openly.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "312.25h / 2160.0h elapsed. Hofmann offered to protect Celeste's Geneva seat if Savannah conceded Bay Street; Katarina refused to trade Helena's birthright for a backroom deal.",
                },
                {
                    "trigger_id": "trg_steiner_harbor_manifest_escrow",
                    "status": "active_latent",
                    "targets": ["npc_lukas_steiner"],
                    "interaction_or_collision": "2.18h / 3.0h elapsed. Steiner has delayed his Port Registry courier by ninety minutes and is en route to Beatrice's noon sitting carrying the duplicate carbon of his unauthorized customs freeze.",
                },
            ],
            "who_knows_what": {
                "npc_dietrich_hofmann": {
                    "knows": [
                        "Forsyth Square's brass sill is permanently bolted shut and Helena stands beside Katarina as a calm sovereign equal",
                        "Katarina refused a velvet buyout that would have cleared 1919 and saved Celeste cleanly",
                    ],
                    "falsely_believes": ["Lukas Steiner obeyed his Monday rebuke and kept the Customs Port Hold locked safely inside his briefcase until noon"],
                    "hides": ["Genuine, sharp admiration mixed with cold readiness to tighten Vienna's legal vise at twelve o'clock"],
                    "must_not_know": ["Steiner is about to march onto Beatrice's public bench at 12:10 PM exposing Vienna's off-docket freeze order"],
                },
                "npc_helena": {
                    "knows": [
                        "Hofmann tried to buy Katarina off with her 1919 Haus Bruckner slip and Celeste's Geneva seat",
                        "Katarina did not even blink before rejecting a backroom sale of Clarisse Bouchard's peerage",
                    ],
                    "falsely_believes": ["Exposing Steiner's illegal freeze at noon will leave Hofmann completely empty-handed"],
                    "hides": ["Warm, unspoken certainty knowing Katarina truly meant every word of her Season 1 homecoming"],
                    "must_not_know": ["Hofmann still holds a devastating Reciprocity counter-clause tied to Geneva's deposition clock"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Hofmann brought the exact 1919 New Orleans credit slip signed right before Katarina left Louisiana",
                        "Katarina stood completely grounded beside him with zero urge to take the painless exit",
                    ],
                    "falsely_believes": ["Steiner's noon blunder will force Hofmann back onto pure defense for the rest of the week"],
                    "hides": ["Quiet pride linking Hofmann's 1919 slip straight back to the unburned letter upstairs"],
                    "must_not_know": ["Hofmann is ready to turn Continental Reciprocity Article Nine straight back on Katarina's 72-hour Geneva clock"],
                },
            },
            "cause_and_effect": "Hofmann knocks formally above Forsyth Square's bolted brass sill offering to burn Katarina's 1919 Haus Bruckner credit slip and protect Celeste if Savannah surrenders Helena's Eighth-Peer claim -> Because Katarina, Helena, and Gabriel refuse the velvet buyout cleanly -> Both sides converge on Beatrice Moreau's noon bench where Lukas Steiner's primed trap awaits.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_dietrich_hofmann",
                    "obvious_cliche_reaction": "Grow angry when his bribe is rejected.",
                    "original_chosen_reaction": "Leave the porcelain box of Viennese plum tea politely on the parlor table anyway, express genuine scholarly regret, and depart with immaculate courtesy for the noon hearing.",
                    "new_light_reframe": "Makes Hofmann chillingly civilized and far more unsettling than an enraged tyrant.",
                    "voice_fingerprint_check": "Dry, silky, utterly composed Viennese archival aristocrat.",
                },
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Shout at Hofmann to get out of the house.",
                    "original_chosen_reaction": "Dryly decode his fine print over her steaming vervain mug and toss the choice right back to Katarina without panic, trusting her completely.",
                    "new_light_reframe": "Shows earned mutual sovereignty and zero fragile insecurity.",
                    "voice_fingerprint_check": "Grounded, brisk, incisive Savannah restorer voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seeing her own 1919 handwriting offered back as a painless exit—and feeling zero desire to take it—confirms deeper than any speech that her velvet-alibi centuries are truly behind her.",
                    "whole_life_pressure": "Twenty-five minutes until Beatrice Moreau opens Tuesday noon record; Raymond is already stationed at River Street Exchange with Margot's folio citation.",
                    "sensory_perceptions": {
                        "sight": "Yellowed 1919 Haus Bruckner ink beside a glazed Austrian porcelain tea box and Gabriel's polished silver watch.",
                        "hearing": "Hofmann's unhurried cane tapping cleanly back down the front brick steps.",
                        "touch_and_kinesthetics": "Warm oak table edge beneath her silver-scarred left palm.",
                        "smell": "Vervain steam, damp autumn leaves, and faint plum leaf.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": ["Standing on Forsyth porch twelve days ago counting exact cash into Marcel's hand over those newly bolted brass screws."],
                    "emotions": {
                        "surface_emotion": "ice_clear_sovereign_calm",
                        "hidden_underlying_emotion": "quiet_fierce_readiness_to_spring_steiners_noon_boomerang",
                    },
                    "needs": ["Walk into River Street Exchange by 12:10 PM sharp", "Trigger Raymond's clean Folio 1790-VII off-switch the moment Hofmann collides with Steiner"],
                    "intentions": "Await player move advancing to 12:10 PM inside River Street Exchange chambers.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Steady sisterly pride watching Katarina turn down a painless European buyout without even blinking.",
                    "whole_life_pressure": "Needs to bring her certified 1790 patent tube straight to Beatrice's noon bench.",
                    "sensory_perceptions": {
                        "sight": "Porcelain plum-tea box sitting untouched beside Katarina's steady scarred hand.",
                        "hearing": "Front oak door clicking smoothly shut behind Hofmann.",
                        "touch_and_kinesthetics": "Warm vervain mug resting easy between her fingers.",
                        "smell": "Vervain and old mahogany.",
                        "taste": "Bitter herb.",
                    },
                    "triggered_memories": ["Standing face to face with Katarina in Marcel's cellar twelve nights ago wondering if she could ever trust a single word out of her mouth."],
                    "emotions": {
                        "surface_emotion": "dry_amused_poise",
                        "hidden_underlying_emotion": "deep_solidarity_walking_into_beatrices_courtroom_together",
                    },
                    "needs": ["Walk straight to River Street Exchange for noon record"],
                    "intentions": "Grab her wool coat and leather patent tube beside Gabriel and Katarina.",
                    "internal_monologue": "He really thought a box of plum tea and a 1919 receipt would split this room. Wait until noon when his own attaché walks in carrying that customs hold.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp, focused pride holding Margot Beauchamp's certified archive slip inside River Street Exchange's waiting room.",
                    "whole_life_pressure": "Double-checking his pocket watch so he enters Beatrice's chambers cleanly right before 12:10 PM.",
                    "sensory_perceptions": {
                        "sight": "Lukas Steiner pacing briskly across the marble corridor clutching a crisp duplicate carbon inside his crimson pouch.",
                        "hearing": "River Street Exchange's brass corridor clock ticking toward noon.",
                        "touch_and_kinesthetics": "Crisp edge of Margot Beauchamp's certified 'Savannah Folio 1790-VII' slip resting inside his breast pocket.",
                        "smell": "Beeswax, old paper, and river breeze.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing powerless in Beat 6—now stepping calmly into a continental hearing as a free man."],
                    "emotions": {
                        "surface_emotion": "poised_attentive_calm",
                        "hidden_underlying_emotion": "sharp_quiet_anticipation_watching_steiner_check_his_folder",
                    },
                    "needs": ["Stay alert for Katarina's nod at 12:10 PM and cite Savannah Folio 1790-VII cleanly on record"],
                    "intentions": "Take his seat beside the public clerk bench as Beatrice opens her noon chambers.",
                    "internal_monologue": "Mister Steiner looks awfully proud of that duplicate carbon. Let us see how tall he stands when Doctor Hofmann sees what he brought into court.",
                    "offscreen_activity": "Inside River Street Exchange's corridor, Raymond Cleary waits calmly with Margot Beauchamp's certified 'Savannah Folio 1790-VII' manifest while watching Lukas Steiner prepare to march his duplicate customs freeze straight into Beatrice Moreau's noon sitting.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_73_script},
        "player_handoff": {
            "active_dilemma": "You turned down Dietrich Hofmann's spotless 1919 velvet buyout cleanly in daylight; now Beatrice Moreau's Tuesday noon sitting opens at River Street Exchange with Lukas Steiner striding in carrying Vienna's unauthorized freeze order.",
            "prompt": "Advancing thirty-five minutes to Tuesday 12:10 PM inside Magistrate Beatrice Moreau's packed River Street Exchange chambers, how do you orchestrate the live firing, Paragraph Sieben collision, and clean Folio 1790-VII release of trg_steiner_harbor_manifest_escrow?",
        },
    }

    # =========================================================================
    # BEAT 74: River Street Exchange - Paragraph Sieben and Folio 1790-VII
    # (TRIGGER #1 FIRES -> COLLIDES WITH HOFMANN -> DISSOLVES CLEANLY TO ZERO!)
    # =========================================================================
    move_74 = (
        "Advancing thirty-five minutes to Tuesday midday at 12:10 PM inside Magistrate Beatrice Moreau's "
        "packed River Street Exchange chambers beside Gabriel, Helena, and Raymond Cleary, I watch quietly "
        "as Lukas Steiner strides past Dietrich Hofmann's chair to lay a duplicate carbon of his illegal "
        "commercial customs freeze onto Beatrice's open blotter in pure Graz appellate triumph. The exact "
        "second Hofmann turns his brass Vienna notary ring and utters Paragraph Sieben in glacial German, "
        "freezing Steiner mid-air above the oak desk, I give Raymond Cleary one calm nod to step forward "
        "and cite Savannah Folio 1790-VII cleanly aloud, snapping Steiner's mind completely free so his "
        "own uncompelled conscience chooses where that secret Vienna freeze belongs."
    )

    beat_74_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - DAY (TUESDAY, 12:10 PM)\n\n"
        "Midday bells finish twelve as Lukas Steiner marches crisply past Dietrich Hofmann's chair, laying "
        "a crisp crimson-stamped duplicate carbon straight toward Beatrice Moreau's open docket ledger. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_steiner_harbor_manifest_escrow",
            100,
            {
                "activation_status": "active -> expired",
                "intensity_level": "fired_collided_paragraph_sieben_then_dissolved_cleanly_by_folio_1790_vii",
            },
            "trg_steiner_harbor_manifest_escrow fired on public docket, collided with Hofmann's Paragraph Sieben ring cue, and dissolved cleanly to zero via Raymond's Savannah Folio 1790-VII release switch",
            trigger_id="trg_steiner_harbor_manifest_escrow",
            targets=["npc_lukas_steiner"],
        )
        + "\n\nSTEINER\n"
        "Magistrate Moreau, per Graz Appellate Service Protocol, I hereby place into open court escrow my "
        "duplicate carbon of Vienna Directorate Emergency Port Freeze 44-B targeting Bay Street Cellar and "
        "Whitaker Maritime Archive, delayed ninety minutes strictly to certify ink alignment before my one "
        "o'clock Port Registry courier files!\n\n"
        "For the first time in Savannah, Dietrich Hofmann's scholarly poise turns arctic. Rotating the "
        "heavy brass Vienna notary ring on his right finger, he speaks two clipped German words across the "
        "table.\n\n"
        "HOFMANN\n"
        "Paragraph Sieben, Lukas. Withdraw that folder from the Magistrate's blotter immediately under "
        "Directorate Fiscal Seal.\n\n"
        "Steiner freezes rigid mid-stride, his outstretched wrist hovering one inch above Beatrice's oak "
        "blotter, torn taut between Graz appellate dignity and Hofmann's metallic ring command. On "
        "Katarina's quiet nod, Raymond Cleary steps forward holding Margot Beauchamp's certified slip.\n\n"
        "RAYMOND\n"
        "Excuse me, Mister Steiner. Before you pull back a single page, Magistrate Moreau's clerk logged "
        "your exact Whitaker Archive target under public Georgia charter: Savannah Folio 1790-VII.\n\n"
        "Steiner blinks twice as the tight rigidity drops cleanly off his shoulders. Clear-headed and "
        "utterly uncompelled, he stares down at the secret freeze targeting a historic public library, "
        "then glances once at Hofmann's arctic glare. "
        + sc(
            "M",
            "person_or_agent",
            "npc_lukas_steiner",
            75,
            {
                "emotional": "crisp_triumphant_professionalism -> sober_stung_uncompelled_integrity",
                "psychological_defense": "compulsion_dissolved_cleanly_mortal_conscience_fully_restored",
                "knowledge_gained": "hofmann_ordered_him_under_paragraph_sieben_to_hide_a_secret_freeze_targeting_public_savannah_archives",
            },
            "Raymond speaking Savannah Folio 1790-VII dissolved Steiner's trigger cleanly, and Steiner laid the carbon onto Beatrice's docket of his own free will",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_dietrich_hofmann",
            50,
            {
                "emotional": "silk_persuasive_chessmaster_calm -> glacial_cornered_procedural_recalculation",
                "knowledge_gained": "unauthorized_customs_freeze_44b_is_now_entered_permanently_on_beatrice_moreaus_public_record",
            },
            "Steiner's uncompelled filing exposed Vienna's unauthorized freeze order permanently on Beatrice Moreau's open docket",
        )
        + "\n\nSTEINER\n"
        "Hold on. What was I thinking preparing an off-docket freeze behind a sitting magistrate's stay, "
        "Doctor Hofmann? You told me yesterday Vienna obeys port law. I did not study eight years in Graz "
        "to smuggle secret seizures against a public preservation library or hide behind Paragraph Sieben "
        "when a real archivist reads the charter aloud. Stamp it onto open record, Magistrate Moreau; "
        "let Vienna answer for Freeze 44-B in broad daylight.\n\n"
        "BEATRICE\n"
        "Entered and sealed at twelve-ten sharp. Emergency Port Freeze 44-B is permanently quashed as a "
        "breach of my Monday stay, Doctor Hofmann, and Vienna's unilateral harbor privilege stands in "
        "formal procedural default across Chatham County. Your own attaché just saved your Directorate "
        "from committing maritime contempt. Now, Frau Petrova, you have the floor of this bench."
    )

    beat_74 = {
        "turn_metadata": {
            "beat_id": 74,
            "scene_title": "Paragraph Sieben and Folio 1790-VII",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-11-24T12:10:00Z",
            "in_world_day_label": "Tuesday, Nov 24, 2026 - 12:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "35 minutes",
            "calendar_check": "Advances monotonically +35 minutes from Beat 73 (11:35 -> 12:10 UTC, Tuesday Nov 24, 2026); trg_steiner_harbor_manifest_escrow fires at 2.77h / 3.0h and expires explicitly cleanly.",
            "why_cut_here": "Cuts on the exact peak of the three-stage trigger payoff—firing, Paragraph Sieben ring collision, and clean Folio 1790-VII release leaving Steiner genuinely free to choose public honor—handing Katarina formal procedural leverage over Dietrich Hofmann.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants Steiner's secret off-book freeze entered permanently onto Beatrice's open docket to break Vienna's harbor leverage; Hofmann wants to invoke Paragraph Sieben to bury Freeze 44-B before Beatrice stamps it.",
                    "what_if_they_fail": "Hofmann suppresses Freeze 44-B and proceeds unimpeded with unilateral Vienna inspection over Bay Street.",
                    "why_now": "Steiner is standing one inch above Beatrice's oak blotter at 12:10 PM sharp.",
                },
                "value_charge_flip": "courtroom_leverage: vienna_harbor_dominance -> vienna_in_formal_procedural_default_and_steiner_awake",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (312.83h / 720h) and trg_celeste_geneva_ninety_day_reckoning (312.83h / 2160h); trg_steiner_harbor_manifest_escrow explicitly resolved & expired.",
                "someone_behaves_badly": "Dietrich Hofmann drops his polished academic veneer for one arctic second invoking Paragraph Sieben to bully his junior attaché into concealing an illegal port freeze in front of a sitting magistrate.",
            },
            "core_problem": "IS: Hofmann uses Directorate hierarchy ('Paragraph Sieben') to bury his attaché's breach of Beatrice's stay; SHOULD: Katarina's clean off-switch ('Savannah Folio 1790-VII') restores Steiner's real mortal conscience so integrity itself defeats Vienna's bluff.",
            "pressure_and_dilemma": "Hofmann is now in formal procedural default before Beatrice Moreau—giving Katarina one razor-thin opening in the next eighteen minutes to force Vienna's missing 1790 second page into the light via Old-World Reciprocity law.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "312.83h / 720.0h elapsed. Exposure of Emergency Port Freeze 44-B puts Vienna's unilateral harbor privilege in formal procedural default before Beatrice Moreau.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "312.83h / 2160.0h elapsed. Katarina now holds the bench floor to pair Geneva's open deposition standing with Old-World Reciprocal Discovery.",
                },
                {
                    "trigger_id": "trg_steiner_harbor_manifest_escrow",
                    "status": "expired_explicitly",
                    "targets": ["npc_lukas_steiner"],
                    "interaction_or_collision": "Fired at 12:10 PM -> Collided live with Exception 1 (Hofmann's 'Paragraph Sieben' + brass ring) -> Dissolved cleanly to zero via Exception 2 (Raymond Cleary speaking 'Savannah Folio 1790-VII' aloud). Steiner laid the carbon on open record strictly by free mortal conscience.",
                },
            ],
            "who_knows_what": {
                "npc_lukas_steiner": {
                    "knows": [
                        "His head snapped completely clear when Raymond Cleary cited Savannah Folio 1790-VII",
                        "Dietrich Hofmann tried to use Paragraph Sieben to bury an illegal freeze order targeting a public Savannah library",
                        "He freely chose to enter Freeze 44-B on Beatrice Moreau's open docket",
                    ],
                    "falsely_believes": ["His morning impulse to bring the duplicate carbon to court was simply a lucky flash of Graz conscience overcoming bad judgment"],
                    "hides": ["Cold shock realizing Hofmann views him as a disposable cover-up clerk rather than a fellow jurist"],
                    "must_not_know": ["Katarina had ever planted trg_steiner_harbor_manifest_escrow on him at River Street Hotel"],
                },
                "npc_dietrich_hofmann": {
                    "knows": [
                        "Emergency Port Freeze 44-B is permanently stamped onto Beatrice Moreau's open record, placing Vienna in formal procedural default",
                        "Lukas Steiner just defied Paragraph Sieben in public and can no longer be trusted with sensitive Vienna briefs",
                    ],
                    "falsely_believes": ["Katarina simply out-talked Steiner in the hotel lobby rather than predicting Paragraph Sieben"],
                    "hides": ["Icy respect for Katarina's surgical timing—and instant readiness to counter-trap her under Article Nine Reciprocity"],
                    "must_not_know": ["Steiner will soon choose to warn Helena and Katarina privately once Hofmann pulls an early diplomatic seal tomorrow morning"],
                },
                "npc_beatrice_moreau": {
                    "knows": [
                        "Freeze 44-B breached her Monday stay and is permanently quashed",
                        "Katarina Petrova now holds the open floor to invoke formal Old-World remedies against Vienna's audit",
                    ],
                    "falsely_believes": ["Putting Vienna in procedural default will slow Hofmann down for several days"],
                    "hides": ["Quiet, razor-crisp judicial pleasure stamping Freeze 44-B quashed right beneath Hofmann's nose"],
                    "must_not_know": ["Hofmann already holds an emergency Geneva suspension card ready to play against Celeste the moment Vienna's second page hits the blotter"],
                },
                "npc_raymond_cleary": {
                    "knows": [
                        "Speaking Savannah Folio 1790-VII aloud snapped Steiner cleanly out of Hofmann's freeze",
                        "Bay Street and Margot Beauchamp's archive are safe from Freeze 44-B",
                    ],
                    "falsely_believes": ["Steiner merely lost his nerve under public scrutiny until hearing the real Georgia archive citation"],
                    "hides": ["Warm quiet pride having answered Steiner's morning 'former hotel clerk' sneer with clean Georgia law"],
                    "must_not_know": ["The exact supernatural mechanics of Katarina's off-switch"],
                },
            },
            "cause_and_effect": "Steiner marches his duplicate freeze carbon straight into Beatrice's noon chambers -> Because Hofmann collides via Paragraph Sieben and Raymond triggers the clean Savannah Folio 1790-VII off-switch restoring Steiner's mortal integrity -> Freeze 44-B is permanently quashed, Vienna enters formal procedural default, and Katarina takes the floor.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lukas_steiner",
                    "obvious_cliche_reaction": "Crumble weeping or immediately switch sides loudly.",
                    "original_chosen_reaction": "Blink clearly out of the dissolved trigger, feel genuine professional revulsion at hiding an illegal seizure against a public library, and hand the carbon straight to Beatrice with stiff, bruised Graz dignity.",
                    "new_light_reframe": "Makes his later Beat 79 voluntary warning completely earned and psychologically realistic.",
                    "voice_fingerprint_check": "Stung, proud, principled Austrian appellate lawyer cadence.",
                },
                {
                    "character_id": "npc_dietrich_hofmann",
                    "obvious_cliche_reaction": "Yell at Steiner across the courtroom.",
                    "original_chosen_reaction": "Drop into lethal two-word German ('Paragraph Sieben, Lukas') turning his brass ring—and when defeated on record, stay completely silent while recalculating his lethal counter-stroke.",
                    "new_light_reframe": "Preserves Hofmann's formidable ice-calm menace even when taking a direct tactical hit.",
                    "voice_fingerprint_check": "Arctic, minimalist, surgically controlled Viennese authority.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Steiner choose integrity freely *after* the release switch dissolved the rule completely validates every hard boundary Gabriel and Helena stood for.",
                    "whole_life_pressure": "Beatrice just handed her the open floor—she has one crisp shot to lock Hofmann into Old-World Article Nine Reciprocal Discovery before he recovers.",
                    "sensory_perceptions": {
                        "sight": "Beatrice's crisp blue QUASHED stamp drying over red Vienna wax while Hofmann's dark eyes stay fixed dead-level on hers.",
                        "hearing": "Steiner exhaling sharply as he steps back from Hofmann's chair.",
                        "touch_and_kinesthetics": "Cool smooth fountain pen ready beside Henrik Lindholm's Geneva attestation stub.",
                        "smell": "Ink, oak wood, and crisp midday air.",
                        "taste": "Clean focused breath.",
                    },
                    "triggered_memories": ["Owen Gallagher barking 'Scot-1790-Four' on Tybee gangplank twelve days ago to restore Jiri Horak's conscience cleanly."],
                    "emotions": {
                        "surface_emotion": "cool_velvet_command",
                        "hidden_underlying_emotion": "razor_alertness_knowing_hofmann_will_counter_strike_within_minutes",
                    },
                    "needs": ["Sign the Geneva preliminary attestation stub under her legal name and bind Hofmann under Continental Reciprocity Article Nine right now"],
                    "intentions": "Await player move planting Trigger #2 (`trg_seven_house_discovery_paradox`) in Beat 75.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_dietrich_hofmann",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "First real jolt of surprise in forty years instantly converts into razor-sharp counter-gambit discipline.",
                    "whole_life_pressure": "Must sever Lukas Steiner from all confidential diplomatic pouches immediately after this sitting.",
                    "sensory_perceptions": {
                        "sight": "Beatrice's blue quash seal sitting squarely over Freeze 44-B.",
                        "hearing": "Katarina uncapping her fountain pen quietly beside Henrik Lindholm's white Geneva sheet.",
                        "touch_and_kinesthetics": "Heavy brass Vienna notary ring cool against his knuckle.",
                        "smell": "Oak polish and sealing wax.",
                        "taste": "Dry bitter air.",
                    },
                    "triggered_memories": ["Losing one opening motion in 1894 Venice—and winning the entire bank forty-eight hours later via reciprocal discovery."],
                    "emotions": {
                        "surface_emotion": "unruffled_icy_courtesy",
                        "hidden_underlying_emotion": "keen_predatory_appreciation_preparing_his_article_nine_counter_clause",
                    },
                    "needs": ["Turn Katarina's upcoming Article Nine motion straight back against Geneva's 72-hour deadline and Helena's missing counterfoil"],
                    "intentions": "Wait smoothly for Katarina to invoke Reciprocity Article Nine, then snap the Geneva Precedence Counter-Clause onto the record.",
                    "internal_monologue": "Magnificent timing, Katarina Petrova. You even woke my attaché's conscience right in front of the bench. Now let us see if you are brave enough to invoke Article Nine.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_margot_beauchamp",
                    "entity_type": "human",
                    "unconscious_effects": "Bristling annoyance reading a Georgia Port Authority alert email showing someone named Lukas Steiner briefly attempted to flag Whitaker Archive before a magistrate quashed it.",
                    "whole_life_pressure": "Has an afternoon preservation board call at 3:00 PM before Helena brings over the newly excavated 1790 copper rubbing plate at 4:45 PM.",
                    "sensory_perceptions": {
                        "sight": "Official Port Authority notice flashing red across her Whitaker desk monitor.",
                        "hearing": "Rain beginning to drizzle softly against the high archive windows.",
                        "touch_and_kinesthetics": "Tortoiseshell glasses tapping briskly against her stacked survey folders.",
                        "smell": "Cedar drawers and fresh black tea.",
                        "taste": "Sharp orange pekoe.",
                    },
                    "triggered_memories": ["Vowing never to let out-of-state lawyers drag her museum's collection into courthouse headlines."],
                    "emotions": {
                        "surface_emotion": "prickly_indignant_vigilance",
                        "hidden_underlying_emotion": "fierce_curiosity_about_what_helena_actually_pulled_out_from_under_bay_street",
                    },
                    "needs": ["Confront Katarina directly when Helena brings the Bay Street copper plate over at 4:45 PM"],
                    "intentions": "Pull every 1790 Cockspur Channel and Savannah Customhouse shelf index ahead of Helena's afternoon visit.",
                    "internal_monologue": "That Austrian boy actually tried to freeze my reading room. Helena better have a mighty good copper plate in that canvas bag this afternoon, and Miss Petrova owes me straight answers.",
                    "offscreen_activity": "At Whitaker Maritime Archive, Dr. Margot Beauchamp receives the automated Port Authority notice confirming Freeze 44-B was filed and quashed, pulling her 1790 Cockspur Channel customhouse indices in brisk indignation ahead of Helena's 4:45 PM visit.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_74_script},
        "player_handoff": {
            "active_dilemma": "Steiner's trigger fired, collided with Paragraph Sieben, and dissolved cleanly—leaving Freeze 44-B quashed and Dietrich Hofmann in formal procedural default on Beatrice Moreau's open floor.",
            "prompt": "Eighteen minutes later at Tuesday 12:28 PM while you hold Beatrice Moreau's open floor, how do you sign Geneva's preliminary attestation stub under your true name and plant your second intricate conditional rule—Old-World Reciprocal Discovery Article Nine—against Dr. Dietrich Hofmann?",
        },
    }

    # =========================================================================
    # BEAT 75: River Street Exchange - Article Nine Reciprocal Discovery
    # (NEW TRIGGER #2 PLANTED: trg_seven_house_discovery_paradox)
    # =========================================================================
    move_75 = (
        "Holding Magistrate Beatrice Moreau's open floor at Tuesday 12:28 PM while Vienna sits in "
        "procedural default, I sign Henrik Lindholm's Geneva preliminary deposition attestation stub in "
        "crisp wet ink under my true legal name, Katarina Petrova, without a single alias. Presenting "
        "Helena's sworn affidavit of the Bay Street 1790 copper rubbing plate, I invoke Continental "
        "Seven-House Reciprocity Article Nine directly against Dr. Dietrich Hofmann, binding Vienna under "
        "trg_seven_house_discovery_paradox so that inspecting Savannah's 1790 cellar vault forces Hofmann "
        "to produce the missing second half of Haus Bruckner's 1790 Founder's Ledger on open record "
        "within forty-eight hours, while bracing cleanly as Hofmann smiles and snaps his own Geneva "
        "Precedence counter-clause onto the compact."
    )

    beat_75_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - DAY (TUESDAY, 12:28 PM)\n\n"
        "Katarina's fountain pen glides cleanly across Henrik Lindholm's white Geneva attestation stub, "
        "signing 'Katarina Petrova' in crisp black ink beside Helena's sworn Bay Street affidavit. Beatrice "
        "Moreau stamps the blue dual seal squarely across Continental Reciprocity Article Nine. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_seven_house_discovery_paradox",
            100,
            {
                "name": "Continental Seven-House Article Nine 48-Hour Reciprocal Discovery Compact",
                "activation_status": "active",
                "condition": "Co-signed in wet ink under Katarina Petrova's true legal name and sealed by Magistrate Beatrice Moreau, Article Nine binds Dr. Dietrich Hofmann to produce Vienna's missing second half of the 1790 Haus Bruckner Founder's Ledger onto open record within 48 hours (by Thursday Nov 26, 12:28 PM) as the strict price of auditing Savannah's 1790 Bay Street foundation vault.",
                "exceptions": [
                    "Geneva Precedence Counter-Clause: If Katarina Petrova defaults on Henrik Lindholm's full Geneva deposition certification or signs under any alias, Article Nine flips immediately and awards Vienna unilateral probate trusteeship over Bay Street Lot Four",
                    "Co-Founder Counterfoil Override: If Helena authenticates a matching 1790 Bouchard seven-star Savannah rag-paper counterfoil fitting her sheared Bay Street copper plate before the 48-hour clock expires, Clarisse Bouchard's heir gains lawful Eighth-Peer standing equal to Vienna's Seven Houses, voiding unilateral audit seizure",
                ],
                "hard_invariants": [
                    "Neither Vienna nor Savannah may compel any Savannah mortal witness inside the 48-hour discovery window",
                    "Helena's ratified 1790 Sanctuary Patent over Bull Street and Bay Street remains inviolate",
                    "Magistrate Beatrice Moreau retains impartial dual-seal custody of every produced 1790 folio",
                ],
                "intensity_driver": "48-hour mutual discovery crucible colliding directly with both Vienna's 30-day audit and Geneva's 90-day Celeste docket",
                "cooldown_or_timer_hours": 48.0,
            },
            "Katarina, Helena, and Beatrice locked Dr. Dietrich Hofmann into Continental Reciprocity Article Nine (48-hour mutual discovery clock)",
            trigger_id="trg_seven_house_discovery_paradox",
            targets=["pc_katarina", "npc_dietrich_hofmann", "npc_helena", "npc_beatrice_moreau"],
        )
        + "\n\nBEATRICE\n"
        "Article Nine Reciprocal Discovery is entered and sealed at twelve-twenty-eight sharp, Doctor "
        "Hofmann. Forty-eight hours on the docket expiring Thursday at twelve-twenty-eight. If Vienna "
        "wishes to audit Miss Helena's 1790 Bay Street vault, you must lay Haus Bruckner's missing second "
        "half of the 1790 Founder's Ledger right here on my oak blotter in broad daylight.\n\n"
        "Dietrich Hofmann inclines his head with chilling, razor-polished courtesy, signing his own neat "
        "Austrian flourish beneath Article Nine's counter-clause without a tremor of hesitation. "
        + sc(
            "M",
            "person_or_agent",
            "npc_dietrich_hofmann",
            50,
            {
                "emotional": "glacial_cornered_procedural_recalculation -> serene_lethal_counter_gambit",
                "knowledge_gained": "katarina_signed_geneva_preliminary_stub_and_accepted_48h_article_nine_counter_clause",
            },
            "Hofmann countersigned Article Nine invoking the Geneva Precedence Counter-Clause and challenging Helena to match her sheared copper plate within 48 hours",
        )
        + "\n\nHOFMANN\n"
        "Bravo, Frau Petrova. Truly exquisite legal theater, and signed in your own real name beside "
        "Henrik Lindholm's Geneva seal. I accept Article Nine gladly, together with its mandatory Geneva "
        "Precedence Counter-Clause.\n"
        "Read paragraph three before celebrating, Fraulein Helena. Forty-eight hours cuts cleanly both "
        "ways. Vienna will happily produce our missing second page of the 1790 Founder's Ledger on "
        "Magistrate Moreau's oak blotter. In return, if your sheared Bay Street copper plate fails to "
        "match an authentic Savannah 1790 rag-paper counterfoil before Thursday noon, or if Frau Petrova's "
        "full Geneva deposition falters under Henrik Lindholm's bench, Article Nine flips instantly and "
        "awards Vienna unilateral trusteeship over Bay Street.\n\n"
        "HELENA\n"
        "You just dared a Savannah art restorer to match one sheared corner of 1790 copper inside forty-eight "
        "hours, Doctor Hofmann. Keep your silver cane polished and your Vienna strongbox unlocked; Margot "
        "Beauchamp, Marcel, and I are heading straight back to Whitaker Archive this afternoon with brass "
        "dividers and raking light.\n\n"
        "BEATRICE\n"
        "Both signatures stand sealed under dual jurisdiction, zero compulsion permitted on any Savannah "
        "witness inside this forty-eight-hour window. Adjourned until Thursday twelve-twenty-eight unless "
        "either side enters verified production earlier.\n\n"
        "GABRIEL\n"
        "Look how calm he stayed signing away Vienna's own hidden second page, Katarina. Hofmann is not "
        "stalling for forty-eight hours. Whatever sits written across that Vienna half of 1790 is a weapon "
        "he wants to lay down right in front of Geneva, and we need Margot's matching bevel before he "
        "springs it."
    )

    beat_75 = {
        "turn_metadata": {
            "beat_id": 75,
            "scene_title": "Article Nine Reciprocal Discovery",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-11-24T12:28:00Z",
            "in_world_day_label": "Tuesday, Nov 24, 2026 - 12:28 PM",
        },
        "author_simulation": {
            "time_step_duration": "18 minutes",
            "calendar_check": "Advances monotonically +18 minutes from Beat 74 (12:10 -> 12:28 UTC, Tuesday Nov 24, 2026); 48-hour Article Nine Reciprocal Discovery clock opens expiring Thursday Nov 26 at 12:28 UTC.",
            "why_cut_here": "Cuts on Gabriel's chilling insight right after both sides lock into `trg_seven_house_discovery_paradox`: Hofmann signed Article Nine far too willingly because Vienna's missing second 1790 page contains a trap aimed straight at Geneva and Celeste.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Beatrice want to force Vienna's concealed 1790 second page into public daylight; Hofmann wants to flip Article Nine's Geneva Precedence Counter-Clause to seize Bay Street and shatter Celeste's seat simultaneously.",
                    "what_if_they_fail": "Failing to find the 1790 Savannah rag-paper counterfoil or losing Geneva certification awards Bay Street Lot Four to Vienna by Thursday noon.",
                    "why_now": "The 48-hour reciprocal discovery clock just locked on Beatrice Moreau's dual seal.",
                },
                "value_charge_flip": "discovery_victory: vienna_forced_to_produce_1790_page -> mutual_48_hour_sword_pointed_at_savannah_and_geneva",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (313.13h / 720h), trg_celeste_geneva_ninety_day_reckoning (313.13h / 2160h), and newly planted trg_seven_house_discovery_paradox (0.0h / 48.0h).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Katarina forced Hofmann into 48-hour reciprocal discovery, yet Hofmann calmly countersigned because Vienna's missing second page holds a hidden bomb tied to Geneva; SHOULD: Helena must authenticate the matching 1790 Savannah rag-paper counterfoil before Hofmann springs Vienna's second page early.",
            "pressure_and_dilemma": "Every active clock in Season 2 now locks into one 48-hour vise: Bay Street's sheared copper plate, Vienna's missing second page, and Celeste's Geneva survival.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "313.13h / 720.0h elapsed. Now bound directly to Article Nine's 48-hour reciprocal production rule.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "313.13h / 2160.0h elapsed. Katarina signed the Geneva preliminary attestation stub openly under her real legal name, directly locking into Article Nine Exception 1.",
                },
                {
                    "trigger_id": "trg_seven_house_discovery_paradox",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_dietrich_hofmann", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Newly planted (0.0h / 48.0h) colliding directly with both Vienna's 30-day audit and Celeste's 90-day Geneva docket. Forces mutual production of Vienna's 1790 second page vs. Savannah's matching 1790 counterfoil.",
                },
            ],
            "who_knows_what": {
                "npc_dietrich_hofmann": {
                    "knows": [
                        "Article Nine gives him lawful diplomatic standing to lay Vienna's missing 1790 second page onto Beatrice's public blotter whenever he chooses inside 48 hours",
                        "Vienna's second page bears Celeste de Montclair's concealed 1790 co-witness signature plus Director Alois Gruber's Eighth-House peerage summons clause targeting Clarisse Bouchard's living heir",
                    ],
                    "falsely_believes": ["Lukas Steiner will remain quietly sidelined at the hotel while Hofmann summons an emergency Geneva High Council observer to Savannah tomorrow morning"],
                    "hides": ["Immediate intent to produce Vienna's second page twenty-four hours early tomorrow at 11:15 AM alongside a surprise Geneva observer"],
                    "must_not_know": ["Dr. Margot Beauchamp is about to uncover the exact Customhouse Annex cedar crate holding Savannah's matching 1790 Bouchard counterfoil this afternoon"],
                },
                "npc_helena": {
                    "knows": [
                        "She has 48 hours to match her sheared Bay Street 1790 copper plate to an authentic Savannah 1790 rag-paper counterfoil",
                        "Winning that match elevates Clarisse Bouchard's heir to peer standing equal to Vienna's Seven Houses",
                    ],
                    "falsely_believes": ["Hofmann has no way to produce Vienna's second page before Thursday morning"],
                    "hides": ["Fierce restorer's adrenaline ready to scour every 1790 ledger at Whitaker Archive"],
                    "must_not_know": ["Claiming Eighth-Peer standing under the joined 1790 seam carries a Vienna Winter Conclave summons clause targeting her personally"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Hofmann signed Article Nine way too smoothly",
                        "Whatever sits written on Vienna's hidden 1790 second page is aimed squarely at Geneva",
                    ],
                    "falsely_believes": ["The bomb on Vienna's second page probably concerns Katarina's 1919 banking ties rather than Celeste's 1790 past"],
                    "hides": ["Tight protective focus sensing an early strike coming before Thursday"],
                    "must_not_know": ["Celeste co-witnessed Clarisse Bouchard's 1790 Savannah charter before joining Geneva's High Council"],
                },
                "npc_beatrice_moreau": {
                    "knows": [
                        "Article Nine Reciprocal Discovery is legally binding on both Vienna and Savannah until Thursday 12:28 PM",
                        "Katarina Petrova signed Henrik Lindholm's preliminary Geneva stub cleanly under her true legal name",
                    ],
                    "falsely_believes": ["Both sides will spend Wednesday preparing briefs ahead of a Thursday noon production hearing"],
                    "hides": ["Quiet steely pride seeing Katarina wield Old-World maritime law cleanly without a single forged seal"],
                    "must_not_know": ["Hofmann is already wiring Geneva to fly an emergency High Council observer into Savannah tomorrow morning"],
                },
            },
            "cause_and_effect": "Katarina signs Geneva's preliminary stub under her real name and invokes Continental Reciprocity Article Nine -> Because Hofmann smoothly countersigns adding the Geneva Precedence Counter-Clause -> A 48-hour mutual discovery race opens forcing Helena, Marcel, and Raymond straight back to Margot Beauchamp's Whitaker Archive.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_dietrich_hofmann",
                    "obvious_cliche_reaction": "Protest loudly against producing Vienna's secret ledger page.",
                    "original_chosen_reaction": "Applaud Katarina's legal theater warmly, sign Article Nine on the spot without hesitation, and spring the mandatory Geneva Precedence Counter-Clause with quiet lethal relish.",
                    "new_light_reframe": "Turns Katarina's apparent courtroom victory into a razor-sharp mutual trap where every hour counts.",
                    "voice_fingerprint_check": "Polished, serene, chessmaster Viennese legal tone.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Celebrate winning the noon motion.",
                    "original_chosen_reaction": "Read Hofmann's smooth posture instantly and warn Katarina that Hofmann *wants* Vienna's second page on the blotter in front of Geneva.",
                    "new_light_reframe": "Demonstrates Gabriel's 140-year street-and-courtroom instincts sharpening Katarina's read.",
                    "voice_fingerprint_check": "Quiet, perceptive, zero-illusion Savannah realism.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Gabriel's instant read of Hofmann's calm smile rings like struck brass—Vienna's second page holds something dangerous aimed at Geneva, and they need Margot Beauchamp's matching 1790 paper before Hofmann strikes.",
                    "whole_life_pressure": "48 hours on Article Nine; Helena meets Marcel, Raymond, and Margot Beauchamp at Whitaker Maritime Archive at 4:45 PM.",
                    "sensory_perceptions": {
                        "sight": "Fresh black ink of 'Katarina Petrova' drying crisp beside Beatrice's blue dual-seal wax.",
                        "hearing": "Hofmann's quiet fountain pen clicking shut with unnerving satisfaction.",
                        "touch_and_kinesthetics": "Cool smooth shaft of her pen balanced against her scarred left palm.",
                        "smell": "Sealing wax, oak varnish, and damp harbor air.",
                        "taste": "Clean tense air.",
                    },
                    "triggered_memories": ["Realizing in Season 1 Beat 25 that Celeste's 1790 wax seal matched Helena's bull-street charter—yet never asking *why* Celeste's crescent-and-anchor die sat on a 1790 Savannah deed."],
                    "emotions": {
                        "surface_emotion": "razor_analytical_poise",
                        "hidden_underlying_emotion": "cold_electric_suspicion_racing_to_match_the_sheared_copper_bevel_first",
                    },
                    "needs": ["Bring the Bay Street 1790 copper plate to Margot Beauchamp at Whitaker Archive by 4:45 PM and identify the missing third witness"],
                    "intentions": "Await player move advancing to 4:45 PM at Whitaker Maritime Archive.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Restorer's competitive fire blazes crisp at Hofmann daring her to authenticate one sheared 1790 corner in 48 hours.",
                    "whole_life_pressure": "Needs to pick up Marcel (in his sling) with his brass dividers and bring the copper plate safely out of Bull Street vault to Whitaker Street by 4:45 PM.",
                    "sensory_perceptions": {
                        "sight": "Hofmann's immaculate neat Austrian signature inked calmly across Article Nine.",
                        "hearing": "Beatrice folding the dual-sealed compact into her brass docket box.",
                        "touch_and_kinesthetics": "Crisp leather strap of her satchel pressing steady against her shoulder.",
                        "smell": "Ink and rain mist outside the tall chambers glass.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Casting Marcel's cold-wax negative in ninety minutes before Tybee dawn twelve days ago."],
                    "emotions": {
                        "surface_emotion": "fierce_craftsman_resolve",
                        "hidden_underlying_emotion": "sharp_curiosity_about_what_vienna_is_so_eager_to_show_geneva",
                    },
                    "needs": ["Get Marcel, Raymond, and the 1790 copper plate onto Margot Beauchamp's reading table by 4:45 PM"],
                    "intentions": "Collect the copper plate from Bull Street vault and meet Katarina and Gabriel at Whitaker Archive.",
                    "internal_monologue": "Forty-eight hours to match a sheared corner of 1790 copper? Give Margot Beauchamp and Marcel two hours with brass dividers and watch what falls out of Chatham County's stacks.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_lukas_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "Raw, clear-headed shock lingering after his uncompelled conscience defied Paragraph Sieben in front of Beatrice Moreau.",
                    "whole_life_pressure": "Just walked back to River Street Hotel alone while Hofmann stayed behind to send an encrypted consular cable straight to Geneva.",
                    "sensory_perceptions": {
                        "sight": "His own Graz appellate diploma folder sitting open beside his laptop inside Suite 402's foyer.",
                        "hearing": "Quiet chime of a diplomatic courier dispatch confirming a surprise Geneva High Council observer landing at Savannah/Hilton Head Airport tomorrow morning at 9:30 AM.",
                        "touch_and_kinesthetics": "Cold tremble nowhere in his steady fingers as he reads the unredacted consular routing slip Hofmann forgot to lock.",
                        "smell": "Plum tea lingering faintly from Hofmann's teapot.",
                        "taste": "Bitter tap water.",
                    },
                    "triggered_memories": ["Dietrich Hofmann turning that brass notary ring and snapping 'Paragraph Sieben, Lukas' to conceal an illegal harbor seizure."],
                    "emotions": {
                        "surface_emotion": "stiff_troubled_rectitude",
                        "hidden_underlying_emotion": "growing_moral_unease_watching_hofmann_rig_an_early_geneva_ambush",
                    },
                    "needs": ["Verify whether Hofmann truly intends to spring Vienna's second page twenty-four hours early tomorrow morning"],
                    "intentions": "Watch Hofmann's consular dispatches quietly tonight without alerting his boss.",
                    "internal_monologue": "He booked an emergency Geneva High Council observer on a dawn flight to Savannah. Why is Doctor Hofmann rushing Article Nine twenty-four hours early if our Viennese ledger is completely spotless?",
                    "offscreen_activity": "Back at River Street Hotel after Beatrice's noon sitting, a newly clear-headed Lukas Steiner notices an incoming consular routing alert revealing Dr. Dietrich Hofmann quietly summoned an emergency Geneva High Council observer to Savannah for Wednesday morning.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_75_script},
        "player_handoff": {
            "active_dilemma": "Article Nine Reciprocal Discovery locked both Vienna and Savannah into a 48-hour race—and Hofmann signed so smoothly that Gabriel suspects Vienna's hidden 1790 second page holds a trap aimed straight at Geneva.",
            "prompt": "Advancing four hours and seventeen minutes to Tuesday 4:45 PM inside Whitaker Maritime Archive alongside Helena, Marcel, Raymond, and an indignant Dr. Margot Beauchamp, what bombshell do brass dividers and Folio 1790-VII reveal about the sheared copper corner?",
        },
    }

    # =========================================================================
    # BEAT 76: Whitaker Maritime Archive - The Sheared Corner and the Crescent Wax
    # =========================================================================
    move_76 = (
        "Advancing four hours and seventeen minutes to Tuesday late afternoon at 4:45 PM inside the "
        "rainlit Whitaker Maritime Archive alongside Helena, Gabriel, Marcel (resting his sprained arm in "
        "its canvas sling while steadying brass dividers one-handed), and Raymond Cleary, I face Dr. "
        "Margot Beauchamp's blunt Savannah anger over Lukas Steiner's attempted freeze without flinching "
        "or reaching for a single supernatural shortcut. Letting Helena vouch plainly for our daylight "
        "work while laying the excavated Bay Street 1790 copper plate beside Folio 1790-VII, I ask Margot "
        "what colonial customhouse record matches that diagonal tin-snip shear and who signed the missing "
        "third witness line beside Clarisse Bouchard and Haus Bruckner."
    )

    beat_76_script = (
        "INT. WHITAKER MARITIME PRESERVATION ARCHIVE - LATE AFTERNOON (TUESDAY, 4:45 PM)\n\n"
        "Rain streaks high archive glass while Dr. Margot Beauchamp taps a printed Port Authority alert "
        "briskly with her tortoiseshell glasses. Beside her, Marcel braces his canvas sling against the "
        "oak rail and aligns brass dividers carefully across Helena's 1790 copper plate. "
        + sc(
            "M",
            "person_or_agent",
            "npc_margot_beauchamp",
            50,
            {
                "emotional": "guarded_craftsman_respect -> indignant_fierce_curatorial_alliance",
                "knowledge_gained": "sheared_1790_copper_corner_matches_bay_street_customhouse_annex_cedar_crate_and_names_crescent_anchor_third_witness",
            },
            "Margot confronted Katarina bluntly over Freeze 44-B, then matched the sheared 1790 copper bevel to the Bay Street Customhouse Annex crate",
        )
        + "\n\nMARGOT\n"
        "Before I lift one magnifying glass, Miss Petrova, look at this Port Authority notice. Twelve hours "
        "after you stepped into my reading room, an Austrian attaché tried to freeze my colonial stacks "
        "under an illegal commercial hold. Do not smile politely at me; explain why your name keeps "
        "pulling European thunderclouds straight over Savannah roofs.\n\n"
        "HELENA\n"
        "Because Vienna wants to bury my family's 1790 charter, Margot, and Katarina stood in open court "
        "today under her real legal name to get Freeze 44-B permanently quashed so nobody touches your "
        "shelves. Look at the copper plate Marcel and Raymond pulled from under Bay Street last night. "
        "This is Savannah's story, not some foreign gossip column.\n\n"
        "Margot holds Katarina's calm, steady eyes two crisp seconds, exhales sharply, and lowers her "
        "brass loupe squarely over the sheared lower-right bevel beside page sixteen of Folio 1790-VII.\n\n"
        "MARCEL\n"
        "Check my right-hand divider span, Doctor Beauchamp. Thirty-four millimeters diagonal snip, clean "
        "hand-sheared bevel matching a colonial counterfoil tally cut so two keepers had to match edges "
        "before unlocking the full deed. Where did Chatham County file 1790 Cockspur Channel counterfoils?\n\n"
        "MARGOT\n"
        "Uncatalogued cedar crate number nine inside the municipal Bay Street Customhouse Annex vault. "
        "My curator pass opens that annex legally at ten-thirty tomorrow morning. Wait a second, Helena, "
        "stop breathing and read page sixteen's witness margin right beneath Clarisse Bouchard and Haus "
        "Bruckner!\n\n"
        "Helena leans fast beneath the brass lamp, her sapphire brooch catching amber glass as her voice "
        "drops razor-quiet. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            75,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "fierce_craftsman_resolve -> stunned_revelatory_clarity",
                "knowledge_gained": "celeste_de_montclair_was_the_secret_third_1790_witness_using_her_crescent_and_anchor_wax_seal",
            },
            "Helena and Margot uncovered page sixteen proving Celeste's crescent-and-anchor seal co-witnessed Clarisse Bouchard's 1790 Savannah charter",
        )
        + "\n\nHELENA\n"
        "Third witness, November 1790, sealed in crimson wax bearing a crescent-and-anchor die: 'C. de "
        "Montclair, Independent Maritime Surety.' Katarina, that is Celeste's own crescent-and-anchor "
        "wax seal from Beat twelve! Celeste did not come to Savannah twelve days ago merely to hunt you; "
        "she co-witnessed my ancestor's Eighth-Peer break from Vienna in 1790, hid it from Geneva's High "
        "Council, and if Dietrich Hofmann lays Vienna's second page on Beatrice's desk, he destroys "
        "Celeste's Geneva seat in thirty seconds flat!"
    )

    beat_76 = {
        "turn_metadata": {
            "beat_id": 76,
            "scene_title": "The Sheared Corner and the Crescent Wax",
            "location_id": "whitaker_maritime_archive",
            "in_world_timestamp": "2026-11-24T16:45:00Z",
            "in_world_day_label": "Tuesday, Nov 24, 2026 - 4:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 17 minutes",
            "calendar_check": "Advances monotonically +4h 17m from Beat 75 (12:28 -> 16:45 UTC, Tuesday Nov 24, 2026); 43h 43m remain on Article Nine's 48-hour clock and Margot's legal municipal Customhouse Annex access opens Wednesday at 10:30 AM.",
            "why_cut_here": "Cuts on the seismic Season 1->2 distant callback reveal: Celeste's Beat 12 crescent-and-anchor wax seal ('C. de Montclair') was the concealed third co-witness to Clarisse Bouchard's 1790 break from Vienna—explaining both why Celeste hunted the 1790 seal in Season 1 and why Dietrich Hofmann smiled signing Article Nine!",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena, Marcel, and Katarina want Margot Beauchamp to locate the 1790 Savannah rag-paper counterfoil matching the sheared copper plate; Margot wants honest respect for her endangered archive.",
                    "what_if_they_fail": "Hofmann lays Vienna's second page onto Beatrice's desk first, exposing Celeste's hidden 1790 double-allegiance to Geneva and stripping Savannah of its European shield.",
                    "why_now": "Margot's municipal pass opens Bay Street Customhouse Annex Crate Nine at 10:30 AM tomorrow, and every hour ticks toward Hofmann's strike.",
                },
                "value_charge_flip": "season_1_to_2_mystery: why_hofmann_welcomed_article_nine -> celestes_hidden_1790_signature_is_viennas_kill_shot",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (317.42h / 720h), trg_celeste_geneva_ninety_day_reckoning (317.42h / 2160h), and trg_seven_house_discovery_paradox (4.28h / 48.0h).",
                "someone_behaves_badly": "Dr. Margot Beauchamp sharply grills Katarina over attracting European thunderclouds onto Savannah roofs before accepting Helena's defense and throwing her full archival craft into the fight.",
            },
            "core_problem": "IS: Celeste secretly co-witnessed Clarisse Bouchard's 1790 break from Vienna using her crescent-and-anchor seal before swearing loyalty to Geneva; SHOULD: Katarina must confront Celeste tonight over the truth and recover Crate Nine's 1790 counterfoil tomorrow morning before Hofmann springs Vienna's second page.",
            "pressure_and_dilemma": "Saving Savannah's Eighth-Peer status by forcing Vienna's second page into open court simultaneously hands Hofmann the exact document that destroys Celeste in Geneva—turning Katarina's own Article Nine victory into a mortal paradox.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "317.42h / 720.0h elapsed. Margot Beauchamp remains completely uncompelled (hard invariant intact) and commits legal municipal access to Bay Street Customhouse Annex Crate Nine at 10:30 AM Wednesday.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "317.42h / 2160.0h elapsed. Massive escalation: Folio 1790-VII page sixteen reveals Celeste's concealed 1790 'C. de Montclair' crescent-and-anchor witness signature, explaining why Hofmann welcomed Article Nine.",
                },
                {
                    "trigger_id": "trg_seven_house_discovery_paradox",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_dietrich_hofmann", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "4.28h / 48.0h elapsed. Producing Vienna's second page now collides directly with Celeste's survival in Geneva—forcing Katarina to authenticate Crate Nine's 1790 Bouchard counterfoil before Hofmann strikes.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "Bay Street Customhouse Annex cedar crate nine holds Savannah's 1790 Cockspur Channel counterfoils and opens legally with Margot at 10:30 AM Wednesday",
                        "Celeste ('C. de Montclair') sealed Clarisse Bouchard's 1790 charter with her Beat 12 crescent-and-anchor die and hid it from Geneva",
                    ],
                    "falsely_believes": ["Warning Celeste tonight will let Celeste prepare a defense in Geneva before Thursday noon"],
                    "hides": ["Stunned awe connecting Beat 12's midnight wax seal straight across 236 years of Savannah history"],
                    "must_not_know": ["Dietrich Hofmann already summoned a Geneva High Council emergency observer landing in Savannah tomorrow morning at 9:30 AM"],
                },
                "npc_margot_beauchamp": {
                    "knows": [
                        "Bay Street Customhouse Annex cedar crate nine should hold the matching 34mm sheared 1790 counterfoil tally",
                        "A historical 1790 French-Swiss maritime surety named C. de Montclair co-witnessed Clarisse Bouchard's charter alongside Haus Bruckner",
                    ],
                    "falsely_believes": ["C. de Montclair was simply an 18th-century ancestor of the modern Swiss-French banking envoy Celeste"],
                    "hides": ["Thrilled scholar's joy realizing she is about to unlock the most significant colonial Savannah charter discovery of her career"],
                    "must_not_know": ["Celeste is the exact same 420-year-old immortal woman who signed in 1790"],
                },
                "npc_marcel": {
                    "knows": [
                        "His right-hand brass dividers confirmed the 34mm counterfoil shear angle matches Customhouse Annex Crate Nine",
                        "Celeste's crescent-and-anchor seal sits right beside Clarisse Bouchard on page sixteen",
                    ],
                    "falsely_believes": ["Once Helena pulls that counterfoil at 10:30 AM tomorrow, Vienna has zero leverage left over Bay Street"],
                    "hides": ["Dry satisfaction watching Margot Beauchamp respect his workshop measurement immediately"],
                    "must_not_know": ["Hofmann plans to spring Vienna's second page onto Beatrice's blotter at 11:15 AM tomorrow"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Hofmann smiled signing Article Nine because producing Vienna's second page exposes Celeste's 1790 secret straight to Geneva",
                        "They must confront Celeste on the encrypted wire before tomorrow morning's Customhouse Annex opening",
                    ],
                    "falsely_believes": ["They still have until Thursday noon before Hofmann formally lays Vienna's second page on Beatrice's desk"],
                    "hides": ["Deep admiration watching Katarina absorb Margot's scolding cleanly without a trace of old pride"],
                    "must_not_know": ["Celeste is already bypassing Geneva's clerk queue to wire Katarina directly before dawn"],
                },
            },
            "cause_and_effect": "Margot Beauchamp confronts Katarina bluntly over Freeze 44-B yet honors Helena's sovereign craft -> Because Marcel's brass dividers and Margot's Folio 1790-VII trace the 34mm sheared corner to Bay Street Customhouse Annex Crate Nine AND expose Celeste's Beat 12 crescent-and-anchor seal as the hidden third 1790 witness -> Katarina and Gabriel realize Hofmann turned Article Nine into a lethal trap for Celeste.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_margot_beauchamp",
                    "obvious_cliche_reaction": "Forget about the freeze notice and fawn over the mystery.",
                    "original_chosen_reaction": "Slap the Port Authority alert down in front of Katarina demanding blunt accountability first, then pivot cleanly into razor-sharp curatorial mastery once Helena vouches for Katarina's daylight record.",
                    "new_light_reframe": "Maintains authentic mortal Fog of War (assuming 'C. de Montclair' was an ancestor) while giving Savannah's preservation community real spine.",
                    "voice_fingerprint_check": "Tart, no-nonsense, authoritative Georgia archivist cadence.",
                },
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Gasps without connecting the historical dots.",
                    "original_chosen_reaction": "Immediately link 'C. de Montclair' and the crescent-and-anchor die straight back to Beat 12's wax seal and deduce Hofmann's exact Geneva kill-shot on the spot.",
                    "new_light_reframe": "Rewards attentive long-horizon continuity from Beat 12 all the way to Beat 76.",
                    "voice_fingerprint_check": "Sharp, lucid, craftsman-detective Savannah voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Every loose thread from Beat 12's crimson crescent-and-anchor card snaps cleanly into one breathtaking two-century mosaic: Celeste lied to Geneva about 1790, and Hofmann knows it.",
                    "whole_life_pressure": "Bay Street Customhouse Annex opens legally with Margot at 10:30 AM tomorrow; tonight belongs to sorting the 1919 Bruckner slip beside Gabriel and bracing for Celeste's reckoning.",
                    "sensory_perceptions": {
                        "sight": "Crisp iron-gall ink spelling 'C. de Montclair' beside Marcel's gleaming brass dividers on the 34mm sheared copper corner.",
                        "hearing": "November rain pattering briskly across Whitaker Archive's tall leaded glass.",
                        "touch_and_kinesthetics": "Cool oak table steady under her scarred left palm.",
                        "smell": "Aged calfskin, wet wool, and cedar shelves.",
                        "taste": "Clean dry archive air.",
                    },
                    "triggered_memories": ["Looking at Celeste's crescent-and-anchor crimson card slid through Helena's Bull Street mail slot twelve nights ago in Beat 12."],
                    "emotions": {
                        "surface_emotion": "composed_electrified_clarity",
                        "hidden_underlying_emotion": "fierce_strategic_resolve_to_outmaneuver_hofmann_without_sacrificing_either_helena_or_celeste",
                    },
                    "needs": ["Return to Forsyth Square tonight to regroup with Gabriel and await Celeste's encrypted reply", "Reach Customhouse Annex Crate Nine at 10:30 AM sharp tomorrow"],
                    "intentions": "Await player move advancing to Tuesday night 10:40 PM in Forsyth Square parlor.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_margot_beauchamp",
                    "entity_type": "human",
                    "unconscious_effects": "Scholarly thrill overrides residual irritation—she holds the municipal key to Crate Nine and refuses to let Austrian lawyers touch it.",
                    "whole_life_pressure": "Must log her official Customhouse Annex access form with the city clerk before 5:15 PM closing.",
                    "sensory_perceptions": {
                        "sight": "Marcel's 34mm brass divider alignment sitting razor-flush along the copper shear edge.",
                        "hearing": "Helena's sharp breath as she reads the C. de Montclair line.",
                        "touch_and_kinesthetics": "Tortoiseshell glasses swinging gently against her wool cardigan.",
                        "smell": "Cedar drawers and rain on brick outside.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Uncovering a misplaced 1804 cotton-factor treaty in the old Savannah basement in 2011."],
                    "emotions": {
                        "surface_emotion": "crisp_curatorial_command",
                        "hidden_underlying_emotion": "genuine_respect_for_katarina_taking_her_scolding_without_flinching",
                    },
                    "needs": ["File the 10:30 AM municipal annex pass before 5:15 PM", "Meet Helena, Katarina, and Raymond at Bay Street Customhouse Annex tomorrow morning"],
                    "intentions": "Step straight to her front desk to submit tomorrow's 10:30 AM Annex entry pass.",
                    "internal_monologue": "An 18th-century French-Swiss maritime surety named C. de Montclair co-signed Clarisse Bouchard's break from Vienna. Wait until we crack Crate Nine tomorrow at ten-thirty.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cold, unsentimental fury realizing through her own Zurich clerk that Dietrich Hofmann just dispatched a surprise Geneva High Council observer aboard a dawn charter to Savannah.",
                    "whole_life_pressure": "10:45 PM Geneva time; pacing behind locked alpine doors drafting an urgent encrypted packet to reach Beatrice Moreau's Savannah wire before dawn.",
                    "sensory_perceptions": {
                        "sight": "Silver rain slashing across Geneva courtyard lanterns.",
                        "hearing": "Encrypted cipher printer clicking out confirmation of the dawn Savannah flight manifest.",
                        "touch_and_kinesthetics": "Reclaimed gold Envoy Signet pressed hard against her velvet sleeve.",
                        "smell": "Cold stone and dry iris.",
                        "taste": "Black espresso.",
                    },
                    "triggered_memories": ["Standing on a humid Savannah brick dock in November 1790 pressing her crescent-and-anchor ring into Clarisse Bouchard's crimson wax."],
                    "emotions": {
                        "surface_emotion": "iced_imperial_urgency",
                        "hidden_underlying_emotion": "stark_grudging_admission_that_she_must_finally_tell_katarina_the_truth_about_1790",
                    },
                    "needs": ["Get an urgent dawn encrypted dispatch to Katarina through Beatrice Moreau so Katarina hears 1790 from her before Hofmann springs it"],
                    "intentions": "Transmit her sealed cipher packet overnight and book an 8:45 AM Savannah encrypted voice bridge straight into Helena's Bull Street studio.",
                    "internal_monologue": "Hofmann put a Geneva observer on a dawn jet to Savannah. Silence is dead; I have to tell Katarina Petrova what I signed in 1790 before Hofmann lays it across Beatrice's desk.",
                    "offscreen_activity": "Learning Dietrich Hofmann placed an emergency Geneva High Council observer on a dawn flight to Savannah, Celeste bypasses Geneva's clerk queue and transmits an urgent sealed overnight dispatch to Beatrice Moreau booking an 8:45 AM live confession call with Katarina.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_76_script},
        "player_handoff": {
            "active_dilemma": "Margot Beauchamp's Folio 1790-VII just mapped the sheared 1790 copper corner to Bay Street Customhouse Annex Crate Nine (opening legally at 10:30 AM Wednesday) AND exposed Celeste's concealed 1790 crescent-and-anchor witness signature—explaining why Dietrich Hofmann welcomed Article Nine.",
            "prompt": "Advancing five hours and fifty-five minutes to Tuesday night at 10:40 PM inside lamplit Forsyth Square parlor beside Gabriel, how do you lay Hofmann's 1919 Haus Bruckner slip beside the unburned 1919 New Orleans letter, share unhurried consenting closeness without velvet walls, and fade cleanly to black into Wednesday morning's urgent dispatch from Celeste?",
        },
    }

    return [
        (move_73, beat_73),
        (move_74, beat_74),
        (move_75, beat_75),
        (move_76, beat_76),
    ]


def _build_beats_77_to_80() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 77-80 (Consensual Intimacy #2 + Wednesday dawn alert from Celeste,
    Celeste's live encrypted 1790 confession, Bay Street Customhouse Annex Crate Nine
    counterfoil + uncompelled Lukas Steiner's warning, and Beat 80 Season 2 Act I Cliffhanger
    as both torn halves of the 1790 Founder's Ledger join on Beatrice's oak blotter)."""

    # =========================================================================
    # BEAT 77: Forsyth Square Parlor - No Velvet Left Between Us
    # (CONSENSUAL INTIMACY #2: 50% Soft-Erotic Literary Prose / 50% Crisp HBO Fade-to-Black)
    # =========================================================================
    move_77 = (
        "Advancing five hours and fifty-five minutes to Tuesday night at 10:40 PM inside our quiet lamplit "
        "Forsyth Square parlor beside the low oak hearth glow, I place Dietrich Hofmann's yellowed 1919 "
        "Haus Bruckner credit slip side by side with Gabriel's unburned 1919 New Orleans letter on the "
        "mantel and let the silence between us stay completely unvarnished. Turning gently into Gabriel's "
        "arms without a single century-old shield left between us, I guide his warm palms along my waist "
        "and unbuttoned silk collar, meeting his unhurried kisses along jaw, throat, collarbone, and lips "
        "with equal warmth, caressing closeness, and shared breath, before fading cleanly to black straight "
        "into Wednesday morning at 7:10 AM as coffee steams and Beatrice Moreau's sealed dawn dispatch "
        "from Celeste chimes across the parlor table."
    )

    beat_77_script = (
        "INT. FORSYTH SQUARE TOWNHOUSE PARLOR - NIGHT (TUESDAY, 10:40 PM)\n\n"
        "Low oak hearth light warms the mahogany mantel where Hofmann's 1919 Haus Bruckner credit slip "
        "rests beside Gabriel's unburned 1919 New Orleans letter. Gabriel draws Katarina smoothly into "
        "warm firelight, fingers brushing slow along her throat and unbuttoned silk collar. "
        + sc(
            "W",
            "location",
            "forsyth_parlor",
            25,
            {
                "atmosphere": "warm_lamplit_savannah_home_at_twilight -> unguarded_hearthlit_vigil_before_storm",
            },
            "Forsyth Square parlor held both 1919 pages openly beside the hearth as Katarina and Gabriel faced Wednesday's reckoning together",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "location": "forsyth_parlor",
                "emotional": "deeply_anchored_sensual_clarity -> unhurried_equal_devotion_and_resolve",
            },
            "Gabriel and Katarina shared unhurried consenting closeness before waking to Celeste's urgent Wednesday dawn cipher",
        )
        + "\n\nGABRIEL\n"
        "Look at those two 1919 sheets sitting side by side on our mantel, Katarina. One says you bought "
        "an Austrian exit out of Louisiana; the other says you were tired of leaving rooms you liked. "
        "And today you turned down Dietrich Hofmann's cleanest velvet buyout without even checking the "
        "silver watch or blinking once in front of Helena.\n"
        "Come closer against me. Let my mouth stay slow along your neck and collarbone while your hand "
        "slides warm inside my linen shirt over my ribs. No games of leverage tonight, no armor between "
        "two people who finally know every ghost in the room. Just your lips parting soft against mine, "
        "your fingers tangled warm at my nape, and your breath steady over my pulse.\n\n"
        "Warm fingers caress along waist, ribs, and shoulder in amber hearth light as slow, unhurried "
        "kisses deepen in equal, unguarded closeness.\n\n"
        "GABRIEL\n"
        "Stay right here in the firelight with me, Katarina. Whatever Dietrich Hofmann tries to lay onto "
        "Beatrice's oak desk tomorrow, tonight belongs solely to us.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. FORSYTH SQUARE TOWNHOUSE PARLOR - MORNING (WEDNESDAY, 7:10 AM)\n\n"
        "Wednesday mist gathers outside beside two steaming coffee mugs. Gabriel buttons his cuffs over "
        "his faint silver rib scar, breaking Beatrice Moreau's dawn clerk seal.\n\n"
        "GABRIEL\n"
        "Morning, love. Coffee is hot, and Beatrice's runner just knocked right above those two bolted "
        "brass screws five minutes ago. Celeste bypassed Geneva's entire clerk queue at two in the morning "
        "local time, which means somebody in Vienna rattled Lake Geneva hard overnight.\n"
        "Listen to Beatrice's cipher note: Celeste demands an eight-forty-five live encrypted bridge inside "
        "Helena's Bull Street studio before we open Margot's Customhouse Annex crate at ten-thirty. Sounds "
        "like four centuries of aristocratic silence just ran out of road, Katarina. Grab your raincoat "
        "and let us hear why Celeste really signed Savannah's 1790 charter."
    )

    beat_77 = {
        "turn_metadata": {
            "beat_id": 77,
            "scene_title": "No Velvet Left Between Us",
            "location_id": "forsyth_parlor",
            "in_world_timestamp": "2026-11-25T07:10:00Z",
            "in_world_day_label": "Wednesday, Nov 25, 2026 - 7:10 AM",
        },
        "author_simulation": {
            "time_step_duration": "14 hours 25 minutes",
            "calendar_check": "Advances monotonically across Tuesday night into Wednesday morning (+5h 55m to 22:40 Tuesday intimacy, then FADE OUT / FADE IN +8h 30m to 2026-11-25T07:10:00Z, Wednesday Nov 25, 2026); 29h 18m remain on Article Nine's official clock.",
            "why_cut_here": "Pairs an earned 50% soft-erotic sensual / 50% crisp HBO fade-to-black night honoring both 1919 pages on the mantel with Wednesday morning's urgent dispatch: Celeste broke four centuries of silence overnight and wants an 8:45 AM live encrypted call at Bull Street studio.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel want one unhurried unguarded night rooted in real chosen belonging before Act I's climax; Celeste urgently needs to brief Katarina before Hofmann springs his early Geneva ambush.",
                    "what_if_they_fail": "Walking blindly into 10:30 AM Customhouse Annex without hearing Celeste's full 1790 truth leaves them vulnerable to Hofmann's surprise morning strike.",
                    "why_now": "Celeste's live encrypted bridge opens at 8:45 AM sharp, one hour and forty-five minutes before Margot unlocks Crate Nine.",
                },
                "value_charge_flip": "morning_calm: hearthlit_intimate_parity -> urgent_845_geneva_confession_countdown",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (331.83h / 720h), trg_celeste_geneva_ninety_day_reckoning (331.83h / 2160h), and trg_seven_house_discovery_paradox (18.7h / 48.0h).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Hofmann's 1919 slip and Gabriel's 1919 letter proved Katarina truly chose home over velvet exits, yet Celeste's overnight panic signals Europe is moving faster than Thursday's official deadline; SHOULD: They step cleanly into Wednesday morning ready to hear Celeste's full 1790 confession before opening Crate Nine.",
            "pressure_and_dilemma": "Even with complete emotional parity inside Forsyth Square, outside forces are accelerating toward a collision between Helena's Savannah heritage and Celeste's Geneva survival.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "331.83h / 720.0h elapsed. Dr. Dietrich Hofmann prepares an unannounced early production of Vienna's 1790 second page while Savannah prepares for 10:30 AM Customhouse Annex access.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "331.83h / 2160.0h elapsed. Celeste bypassed Geneva's clerk queue overnight demanding an 8:45 AM live confession bridge inside Helena's Bull Street studio.",
                },
                {
                    "trigger_id": "trg_seven_house_discovery_paradox",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_dietrich_hofmann", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "18.7h / 48.0h elapsed. Both sides move toward physical verification of the 1790 Founder's Ledger seam today.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Katarina left both 1919 pages openly beside the hearth with zero regret over refusing Hofmann's buyout",
                        "Beatrice's dawn courier card schedules Celeste's live encrypted call at Bull Street studio at 8:45 AM sharp",
                    ],
                    "falsely_believes": ["Celeste simply realized Helena found her 'C. de Montclair' signature in Folio 1790-VII"],
                    "hides": ["Quiet, unshakeable joy waking beside Katarina after another completely unmasked night"],
                    "must_not_know": ["An emergency Geneva High Council observer is already airborne toward Savannah/Hilton Head Airport"],
                },
                "npc_celeste": {
                    "knows": [
                        "Dietrich Hofmann put an emergency Geneva High Council observer aboard a dawn jet landing in Savannah at 9:30 AM",
                        "She must confess her 1790 co-witness secret openly to Katarina, Helena, and Beatrice at 8:45 AM",
                    ],
                    "falsely_believes": ["Katarina does not yet know about her 1790 crescent-and-anchor wax line in Whitaker's Folio 1790-VII"],
                    "hides": ["Fierce aristocratic mortification at being forced to explain a 236-year-old lie in front of a twenty-six-year-old Savannah restorer"],
                    "must_not_know": ["Helena and Margot already read 'C. de Montclair' on page sixteen yesterday afternoon"],
                },
            },
            "cause_and_effect": "Katarina and Gabriel close Tuesday night in unguarded sensual parity beside both 1919 pages -> Because Beatrice's dawn runner delivers Celeste's urgent overnight cipher requesting an 8:45 AM live bridge -> Katarina and Gabriel drink hot coffee and head straight to Helena's Bull Street studio before Customhouse Annex opens.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Deliver vague poetic clichés about love conquering all.",
                    "original_chosen_reaction": "Contrast the two real 1919 sheets resting side by side on their mantel—Austrian buyout vs. unburned letter—flow warmly into unhurried adult intimacy, and cut crisp into morning coffee pragmatism over Beatrice's cipher card.",
                    "new_light_reframe": "Anchors consensual HBO intimacy straight inside the central Season 1->2 thematic tension without ever preaching.",
                    "voice_fingerprint_check": "Dry, intimate, deeply anchored Savannah partner cadence.",
                }
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Stepping out of warm unhurried closeness straight into a cold Wednesday diplomatic crisis with zero inner fracture confirms how deeply Savannah has grounded her.",
                    "whole_life_pressure": "8:45 AM live encrypted call with Celeste at Bull Street studio; 10:30 AM legal access to Bay Street Customhouse Annex Crate Nine.",
                    "sensory_perceptions": {
                        "sight": "Blue clerk wax broken neatly beside two steaming stoneware mugs and cold November fog past Forsyth Park glass.",
                        "hearing": "Distant harbor tugboat groaning low down by Factors Walk.",
                        "touch_and_kinesthetics": "Warmth lingering softly along her collarbone beneath fresh wool and her brass house key steady in her coat pocket.",
                        "smell": "Fresh dark roast coffee, hearth oak ash, and mist.",
                        "taste": "Crisp hot coffee.",
                    },
                    "triggered_memories": ["Standing across from Celeste outside Bull Street courtyard gate twelve days ago refusing a handshake—now about to hear Celeste's oldest secret over Beatrice's encrypted wire."],
                    "emotions": {
                        "surface_emotion": "composed_clear_eyed_readiness",
                        "hidden_underlying_emotion": "quiet_anchored_warmth_paired_with_razor_diplomatic_focus",
                    },
                    "needs": ["Hear Celeste's full 1790 confession at Bull Street studio at 8:45 AM", "Reach Customhouse Annex Crate Nine cleanly at 10:30 AM"],
                    "intentions": "Await player move advancing to 8:45 AM inside Helena's Bull Street studio.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Warm unguarded ease blends seamlessly into watchful readiness as Wednesday accelerates.",
                    "whole_life_pressure": "Must grab raincoats for both of them before walking over to Bull Street; mist is turning into drizzle.",
                    "sensory_perceptions": {
                        "sight": "Beatrice's crisp handwriting on the dawn cipher card beside Katarina's scarred left hand.",
                        "hearing": "Morning mockingbirds quiet beneath the gray November mist.",
                        "touch_and_kinesthetics": "Freshly buttoned cuff resting smoothly over his faint silver forearm scar.",
                        "smell": "Dark coffee and rain-soaked brick outside.",
                        "taste": "Rich roast.",
                    },
                    "triggered_memories": ["Watching Celeste cut her own palm under 1714 Hradcany blood-oath on Tybee stone twelve days ago."],
                    "emotions": {
                        "surface_emotion": "steady_warm_alertness",
                        "hidden_underlying_emotion": "sharp_curiosity_to_hear_celeste_finally_drop_her_1790_mask",
                    },
                    "needs": ["Walk straight to Bull Street studio with Katarina before 8:45 AM"],
                    "intentions": "Collect both wool coats and head out through Forsyth Square's bolted front door beside Katarina.",
                    "internal_monologue": "Celeste calling at eight-forty-five sharp means Vienna just moved a rook nobody saw coming. Let us hear it straight from Geneva.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Focused adrenaline setting up Beatrice's black diplomatic speaker box right beside her 1790 Bay Street copper plate on Bull Street's workbench.",
                    "whole_life_pressure": "Brewed a fresh double pot of bitter vervain tea and checked Marcel's text confirming he and Raymond will meet Margot outside Customhouse Annex at 10:25 AM.",
                    "sensory_perceptions": {
                        "sight": "The heavy engraved 1790 copper plate gleaming beside Beatrice's encrypted Geneva speaker box.",
                        "hearing": "Magistrate Beatrice Moreau knocking cleanly on Bull Street's front courtyard gate early at 8:30 AM.",
                        "touch_and_kinesthetics": "Sapphire brooch secure on her collar and warm vervain steam lifting against her fingertips.",
                        "smell": "Vervain, linseed oil, and morning rain.",
                        "taste": "Bitter herb.",
                    },
                    "triggered_memories": ["Seeing Celeste's crimson crescent-and-anchor wax card slide through her mail slot twelve nights ago."],
                    "emotions": {
                        "surface_emotion": "crisp_fearless_focus",
                        "hidden_underlying_emotion": "sharp_satisfaction_about_to_confront_celeste_as_clarisse_bouchards_peer",
                    },
                    "needs": ["Connect Celeste's 8:45 AM encrypted Geneva wire cleanly with Katarina, Gabriel, and Beatrice present"],
                    "intentions": "Let Beatrice inside Bull Street courtyard and wait for Katarina and Gabriel before pressing the encrypted bridge switch.",
                    "internal_monologue": "Four hundred twenty years old and she tried to seize my studio seal so Vienna would never find out she co-signed Clarisse Bouchard's break in 1790. Let us hear her explain that at eight-forty-five.",
                    "offscreen_activity": "At Bull Street studio, Helena sets the 1790 Bay Street copper plate beside Beatrice Moreau's encrypted speaker box and admits Magistrate Moreau ahead of Celeste's 8:45 AM Geneva bridge.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_77_script},
        "player_handoff": {
            "active_dilemma": "Beatrice's dawn courier card confirms Celeste bypassed Geneva's clerk queue overnight demanding an 8:45 AM live encrypted call at Helena's Bull Street studio before Customhouse Annex Crate Nine opens at 10:30 AM.",
            "prompt": "Advancing one hour and thirty-five minutes to Wednesday 8:45 AM inside Helena's Bull Street studio beside Gabriel, Helena, and Beatrice Moreau, how do you press Celeste on her concealed 1790 crescent-and-anchor signature and learn what Dietrich Hofmann just put in motion?",
        },
    }

    # =========================================================================
    # BEAT 78: Bull Street Studio - Celeste's 1790 Confession on the Wire
    # =========================================================================
    move_78 = (
        "Advancing one hour and thirty-five minutes to Wednesday morning at 8:45 AM inside Helena's "
        "Bull Street restoration studio beside Gabriel, Helena, and Magistrate Beatrice Moreau, I wait "
        "until Beatrice clicks the encrypted Geneva bridge live beside the excavated 1790 copper plate. "
        "Cutting cleanly through Celeste's aristocratic frost before she finishes clearing her throat, "
        "I tell her plainly that Helena and Margot Beauchamp already read 'C. de Montclair' beside the "
        "crescent-and-anchor wax line in Folio 1790-VII, ask straight why she concealed her 1790 break "
        "with Clarisse Bouchard from Geneva's High Council, and demand to know what move Dietrich "
        "Hofmann just pulled overnight in Europe."
    )

    beat_78_script = (
        "INT. HELENA'S BULL STREET ART RESTORATION STUDIO - MORNING (WEDNESDAY, 8:45 AM)\n\n"
        "Vervain steam curls beside the 1790 Bay Street copper plate as Beatrice Moreau clicks the black "
        "encrypted speaker switch. A two-second alpine silence crackles over the line before Celeste's "
        "voice slices through, arctic and entirely unrepentant. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            75,
            {
                "emotional": "taut_alert_diplomatic_urgency -> stripped_fierce_aristocratic_candor",
                "knowledge_gained": "katarina_and_helena_already_found_her_1790_c_de_montclair_witness_record_and_hofmann_sent_a_geneva_observer",
            },
            "Celeste confessed over Beatrice's encrypted wire that she co-witnessed Clarisse Bouchard's 1790 Eighth-Peer break from Vienna and concealed it from Geneva",
        )
        + "\n\nCELESTE (V.O.)\n"
        "Naturally your bright little Savannah restorer found page sixteen before breakfast. Spare me the "
        "moral lecture, Katarina; I did not dial across an ocean to confess like a guilty novice.\n"
        "Yes! November 1790, standing on Savannah cobbles in the rain, I pressed my crescent-and-anchor "
        "ring beside Clarisse Bouchard and a rogue partner of Haus Bruckner to carve Bull Street and Bay "
        "Street free as an independent Eighth Sovereign Seat outside Vienna's Seven Houses. Thirty years "
        "later, when Geneva offered me the western High Council chair, I swore exclusive allegiance to "
        "Geneva and let Vienna believe that 1790 second page lay buried forever.\n\n"
        "HELENA\n"
        "So twelve nights ago, when you slid that crimson card under my Bull Street door trying to void "
        "my studio lease by noon, it was never just about Katarina's 1712 blood debt. You were trying to "
        "erase my 1790 seal before Vienna ever found your signature on it!\n\n"
        "CELESTE (V.O.)\n"
        "Give the girl a scholarship, Beatrice. Now stop clutching pearls and listen, because Dietrich "
        "Hofmann just outplayed all four of you while you slept. One hour ago an emergency Geneva High "
        "Council observer boarded a private charter landing at Savannah Airport at nine-thirty carrying "
        "a conditional suspension warrant against my seat.\n"
        "Hofmann is not waiting until Thursday noon under your clever Article Nine compact, Katarina! The "
        "instant he lays Vienna's missing second page on Beatrice's desk in front of Geneva's observer, "
        "my hidden 1790 signature hits High Council record and my suspension triggers unless your sworn "
        "deposition lands before sunset.\n\n"
        "BEATRICE\n"
        "Then we do not have until Thursday noon. If Hofmann invokes early diplomatic production this "
        "morning, Helena must walk into my chambers carrying Savannah's matching 1790 rag-paper counterfoil "
        "from Customhouse Annex Crate Nine before Hofmann unseals his pouch.\n\n"
        "CELESTE (V.O.)\n"
        "I am not begging either of you for mercy. Beat Hofmann to that cedar crate at ten-thirty, "
        "Katarina Petrova, or watch Alois Gruber own Geneva and Savannah by dinner."
    )

    beat_78 = {
        "turn_metadata": {
            "beat_id": 78,
            "scene_title": "Celeste's 1790 Confession on the Wire",
            "location_id": "savannah_art_restoration_studio",
            "in_world_timestamp": "2026-11-25T08:45:00Z",
            "in_world_day_label": "Wednesday, Nov 25, 2026 - 8:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 35 minutes",
            "calendar_check": "Advances monotonically +1h 35m from Beat 77 (07:10 -> 08:45 UTC, Wednesday Nov 25, 2026); Geneva High Council observer lands at Savannah Airport at 9:30 AM (45m) and Customhouse Annex Crate Nine opens legally at 10:30 AM (1h 45m).",
            "why_cut_here": "Cuts on Celeste's razor-sharp confession unifying Season 1 Beat 12 with Season 2's Vienna-Geneva war—and dropping the bombshell that Hofmann flew an emergency Geneva High Council observer straight to Savannah Airport at 9:30 AM to spring Vienna's second page twenty-four hours early!",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Helena want the unvarnished truth of 1790 from Celeste; Celeste wants Katarina to beat Hofmann to Customhouse Annex Crate Nine without ever humbling herself to beg.",
                    "what_if_they_fail": "Hofmann produces Vienna's second page early in front of Geneva's newly landed observer, suspending Celeste immediately and leaving Savannah exposed without matching counterfoil proof.",
                    "why_now": "Geneva's emergency observer lands in Savannah in forty-five minutes (9:30 AM) while Margot's Annex pass opens at 10:30 AM.",
                },
                "value_charge_flip": "timeline_control: 29_hours_left_until_thursday_noon -> emergency_morning_race_against_930_geneva_flight",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (333.42h / 720h), trg_celeste_geneva_ninety_day_reckoning (333.42h / 2160h; Geneva observer lands 9:30 AM), and trg_seven_house_discovery_paradox (20.28h / 48.0h).",
                "someone_behaves_badly": "Celeste sneers 'Give the girl a scholarship, Beatrice' and refuses to apologize a single syllable for trying to erase Helena's studio lease twelve nights ago, staying gloriously prickly and unsentimental.",
            },
            "core_problem": "IS: Celeste's 1790 double-allegiance gave Dietrich Hofmann the exact lever to fly a Geneva High Council observer straight into Savannah at 9:30 AM and spring Article Nine a full day early; SHOULD: Helena, Katarina, Margot, Marcel, and Raymond must recover Crate Nine's 1790 Bouchard counterfoil at 10:30 AM sharp before Hofmann closes the trap at River Street Exchange.",
            "pressure_and_dilemma": "Even knowing Celeste tried to erase Helena's 1790 seal twelve nights ago to hide her own track, letting Hofmann destroy Celeste in Geneva hands Europe's western desk directly to Director Alois Gruber.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "333.42h / 720.0h elapsed. Hofmann accelerated his timeline by flying a Geneva High Council observer to Savannah at 9:30 AM to ambush Beatrice's bench early.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "333.42h / 2160.0h elapsed. Celeste confessed her concealed 1790 co-witness signature ('C. de Montclair'); Geneva's emergency observer carries a conditional suspension warrant triggered the instant Vienna's second page enters public record.",
                },
                {
                    "trigger_id": "trg_seven_house_discovery_paradox",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_dietrich_hofmann", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "20.28h / 48.0h elapsed. Hofmann intends to invoke early unilateral production under Article Nine this morning, forcing Savannah to authenticate Crate Nine's 1790 counterfoil at 10:30 AM sharp.",
                },
            ],
            "who_knows_what": {
                "npc_celeste": {
                    "knows": [
                        "Katarina, Helena, and Beatrice now know the full truth of her 1790 crescent-and-anchor co-witness seal",
                        "An emergency Geneva High Council observer lands at Savannah Airport at 9:30 AM with a conditional suspension warrant",
                    ],
                    "falsely_believes": ["Matching Crate Nine's counterfoil and filing Katarina's deposition will neatly neutralize Hofmann's second page"],
                    "hides": ["Cold grim respect hearing Helena piece together her Beat 12 motive in ten seconds flat"],
                    "must_not_know": ["Vienna's second page ALSO contains Director Alois Gruber's Eighth-Peer Winter Conclave summons clause targeting Helena personally"],
                },
                "npc_helena": {
                    "knows": [
                        "Celeste tried to destroy her 1790 Bull Street seal in Season 1 partly to bury Celeste's own 1790 co-witness signature",
                        "An emergency Geneva observer lands at 9:30 AM and they must crack Customhouse Annex Crate Nine at 10:30 AM sharp",
                    ],
                    "falsely_believes": ["Authenticating Crate Nine's 1790 counterfoil automatically secures Savannah's Eighth-Peer independence cleanly"],
                    "hides": ["Steely irritation at Celeste's 'Give the girl a scholarship' jab paired with total determination to beat Hofmann"],
                    "must_not_know": ["Claiming the Eighth Peerage under the joined 1790 seam binds Clarisse Bouchard's living heir to appear before Vienna's Winter Conclave before Dec 11"],
                },
                "npc_beatrice_moreau": {
                    "knows": [
                        "Celeste co-witnessed Clarisse Bouchard's 1790 Savannah charter alongside Haus Bruckner",
                        "Geneva's emergency observer lands at 9:30 AM and Hofmann will likely demand an immediate 11:15 AM early Article Nine sitting",
                    ],
                    "falsely_believes": ["Her impartial dual-seal bench can hold Hofmann at bay long enough for Helena to reach Exchange chambers from Bay Street Annex"],
                    "hides": ["Austere judicial dismay at learning Celeste lied on her 1820 Geneva oath yet unwavering adherence to Savannah charter law"],
                    "must_not_know": ["Lukas Steiner is about to break ranks voluntarily out of mortal conscience to warn Katarina and Helena inside the Customhouse Annex"],
                },
            },
            "cause_and_effect": "Katarina confronts Celeste immediately with Margot's 'C. de Montclair' discovery -> Because Celeste confesses her concealed 1790 co-witness seal and warns that Hofmann flew an emergency Geneva High Council observer into Savannah at 9:30 AM to spring Article Nine early -> Beatrice rushes back to River Street Exchange to hold the gavel while Katarina, Gabriel, and Helena race to Bay Street Customhouse Annex for Margot's 10:30 AM opening.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Apologize tearfully to Helena for Season 1 and beg Katarina to rescue her.",
                    "original_chosen_reaction": "Admit her 1790 motive without a speck of apology, needle Helena with 'Give the girl a scholarship, Beatrice', refuse to beg, and toss the stark geopolitical survival calculus straight onto Katarina's lap.",
                    "new_light_reframe": "Elevates Season 1's Beat 12 plotline retroactively with breathtaking prestige-TV continuity while keeping Celeste 100% true to her 420-year voice.",
                    "voice_fingerprint_check": "Razor-sharp, imperious, utterly unsentimental French-Geneva aristocrat.",
                },
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Refuse to help Celeste out of anger.",
                    "original_chosen_reaction": "Nail Celeste's Beat 12 cover-up instantly with crisp clarity, then stay laser-focused on cracking Crate Nine at 10:30 AM because Savannah's future matters more than Celeste's manners.",
                    "new_light_reframe": "Proves Helena's grown strategic sovereignty as Magnolia Vault's keeper.",
                    "voice_fingerprint_check": "Clear-eyed, blunt, pragmatic Savannah craftswoman.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing every puzzle piece from Beat 12 through Beat 78 snap together—even Celeste's ruthless self-preservation—sharpens her mind to pure diamond calm.",
                    "whole_life_pressure": "One hour and forty-five minutes until Margot unlocks Bay Street Customhouse Annex Crate Nine at 10:30 AM; Geneva's observer lands in forty-five minutes.",
                    "sensory_perceptions": {
                        "sight": "Helena's sapphire brooch bright beside the sheared 1790 copper rubbing plate as Beatrice's speaker light clicks dead.",
                        "hearing": "Rain drumming hard against Bull Street's courtyard skylights.",
                        "touch_and_kinesthetics": "Cool smooth silver scar along her left palm resting steady beside her brass Forsyth key.",
                        "smell": "Vervain steam, damp plaster, and aged copper.",
                        "taste": "Crisp morning air.",
                    },
                    "triggered_memories": ["Standing on Tybee dock twelve days ago watching Celeste kill Viktor Novak to reclaim her gold Geneva signet—never guessing Celeste was hiding a 1790 Savannah witness mark beneath it."],
                    "emotions": {
                        "surface_emotion": "ice_clear_tactical_focus",
                        "hidden_underlying_emotion": "fierce_determination_to_beat_hofmann_to_crate_nine_cleanly",
                    },
                    "needs": ["Meet Margot Beauchamp, Marcel, and Raymond at Bay Street Customhouse Annex at 10:30 AM sharp and authenticate the 1790 Bouchard counterfoil"],
                    "intentions": "Await player move advancing to 10:30 AM inside Bay Street Customhouse Annex.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Iron judicial impartiality steadies her even as Europe's oldest houses collide in her jurisdiction.",
                    "whole_life_pressure": "Must return immediately to River Street Exchange to receive Geneva's emergency observer officially and enforce strict Article Nine protocol.",
                    "sensory_perceptions": {
                        "sight": "Katarina and Helena already reaching for their raincoats and the waterproof tube holding the 1790 copper plate.",
                        "hearing": "Encrypted Geneva bridge switching off with one crisp metallic click.",
                        "touch_and_kinesthetics": "Heavy judicial seal case warm inside her gloved right hand.",
                        "smell": "Vervain and wet black wool.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing behind Henrik Lindholm at Tybee dawn enforcing Article Seven against Prague's coup."],
                    "emotions": {
                        "surface_emotion": "austere_unshakeable_command",
                        "hidden_underlying_emotion": "steely_resolve_to_keep_her_bench_open_until_helena_reaches_exchange_chambers",
                    },
                    "needs": ["Receive Geneva's observer formally at River Street Exchange", "Hold Hofmann's early motion strictly to verified physical inspection until Helena arrives from Bay Street"],
                    "intentions": "Depart Bull Street courtyard straight for River Street Exchange chambers.",
                    "internal_monologue": "Geneva's observer lands at nine-thirty; Hofmann will demand my bench before eleven-fifteen. Find that counterfoil in Crate Nine, Helena, and run.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_lukas_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-headed Graz legal conscience finally tips past career fear after watching Hofmann cut him out of the morning's early Geneva ambush.",
                    "whole_life_pressure": "Stands in the drizzle outside River Street Hotel watching Hofmann's black town car pull away toward Savannah Airport to meet Geneva's emergency observer at 9:30 AM.",
                    "sensory_perceptions": {
                        "sight": "Tail lights of Hofmann's town car vanishing into River Street mist alongside a diplomatic strongbox holding Vienna's 1790 second page.",
                        "hearing": "Rain steady against his black umbrella.",
                        "touch_and_kinesthetics": "Cold wet coat collar and the crisp unfiled copy of Hofmann's 11:15 AM Early Consular Production Notice folded inside his pocket.",
                        "smell": "Diesel exhaust, river silt, and rain.",
                        "taste": "Dry cold air.",
                    },
                    "triggered_memories": ["Raymond Cleary calmly citing 'Savannah Folio 1790-VII' yesterday at noon—and his own sudden revulsion at hiding Freeze 44-B behind a magistrate's back."],
                    "emotions": {
                        "surface_emotion": "stiff_resolved_austrian_dignity",
                        "hidden_underlying_emotion": "quiet_courage_deciding_to_walk_down_to_bay_street_customhouse_annex_and_warn_them_fairly",
                    },
                    "needs": ["Find Helena and Katarina at Bay Street Customhouse Annex by 10:30 AM and warn them Hofmann moved Article Nine up to 11:15 AM with Geneva's observer"],
                    "intentions": "Walk swiftly down Factors Walk in the drizzle toward Bay Street Customhouse Annex.",
                    "internal_monologue": "He invoked an early Consular Seal for eleven-fifteen with Geneva's observer without serving twenty-four-hour notice to Savannah's custodian. Graz taught me law, not ambush. I am walking to Bay Street.",
                    "offscreen_activity": "After seeing Dietrich Hofmann leave River Street Hotel with Vienna's 1790 strongbox to meet Geneva's emergency observer at Savannah Airport for an unannounced 11:15 AM early Article Nine sitting, a completely uncompelled Lukas Steiner walks through the rain toward Bay Street Customhouse Annex to warn Katarina and Helena.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_78_script},
        "player_handoff": {
            "active_dilemma": "Celeste just confirmed she co-witnessed Clarisse Bouchard's 1790 break from Vienna and warned that Hofmann flew an emergency Geneva High Council observer into Savannah at 9:30 AM to spring Vienna's second page a full day early.",
            "prompt": "Advancing one hour and forty-five minutes to Wednesday 10:30 AM inside the vaulted brick Bay Street Customhouse Annex alongside Helena, Gabriel, Margot Beauchamp, Marcel, and Raymond, what do you recover from Crate Nine as an unexpected uncompelled visitor hurries down the vault stairs?",
        },
    }

    # =========================================================================
    # BEAT 79: Bay Street Customhouse Annex - The Cedar Crate and the Uncompelled Attaché
    # =========================================================================
    move_79 = (
        "Advancing one hour and forty-five minutes to Wednesday mid-morning at 10:30 AM inside the "
        "brick-vaulted Bay Street Customhouse Annex under Dr. Margot Beauchamp's legal municipal curator "
        "pass, I stand calmly beside Gabriel, Marcel (watching the stairs with his arm in his sling), and "
        "Raymond Cleary as Helena gently pries open uncatalogued cedar crate nine. Watching Helena lift "
        "out an intact 1790 oilskin packet and align Savannah's seven-star Bouchard rag-paper counterfoil "
        "dead flush against the 34mm diagonal shear of our Bay Street copper plate, I turn calmly toward "
        "the brick stairwell as soaked Austrian attaché Lukas Steiner hurries down the steps completely "
        "uncompelled and ask what Dietrich Hofmann just triggered at River Street Exchange."
    )

    beat_79_script = (
        "INT. BAY STREET CUSTOMHOUSE ANNEX - BRICK VAULT - DAY (WEDNESDAY, 10:30 AM)\n\n"
        "Overhead cages cast warm tungsten light over stacked 1790 cedar crates. Dr. Margot Beauchamp "
        "signs the municipal logbook cleanly while Helena lifts an oiled linen packet from Crate Nine "
        "and lays a torn, crisp 1790 rag-paper counterfoil flush against the Bay Street copper plate. "
        + sc(
            "W",
            "location",
            "bay_street_customhouse_annex",
            50,
            {
                "atmosphere": "vaulted_brick_municipal_archive_breakthrough",
                "access_security": "legal_municipal_curator_entry_logged_by_dr_margot_beauchamp",
            },
            "Margot Beauchamp legally opened Bay Street Customhouse Annex Crate Nine revealing Savannah's 1790 counterfoil",
        )
        + sc(
            "W",
            "object",
            "obj_1790_bouchard_counterfoil",
            100,
            {
                "spatial_location": "helena_cotton_gloved_hands",
                "physical_condition": "authentic_1790_seven_star_bouchard_rag_paper_counterfoil_matching_34mm_copper_shear",
                "ownership_possession": "authenticated_by_helena_and_dr_margot_beauchamp_under_municipal_witness",
            },
            "Helena recovered Savannah's authentic 1790 Bouchard seven-star rag-paper counterfoil fitting the sheared copper plate to the millimeter",
        )
        + "\n\nHELENA\n"
        "Dead flush down to a quarter of a millimeter, Margot! Look through my pocket magnifier: the "
        "seven-star Haus Bruckner watermark crosses the exact diagonal shear line right into Clarisse "
        "Bouchard's wet-ink Savannah signature and the crescent-and-anchor tally stamp. That is legal "
        "proof positive of Eighth-Peer co-founder standing.\n\n"
        "MARGOT\n"
        "Two hundred thirty-six years waiting in cedar oilskin, and my city seal is already stamped across "
        "the chain-of-custody sheet. Not one Austrian banker on earth can call this a colonial draft now.\n\n"
        "Brisk wet footsteps clatter down the brick annex stairs. Marcel shifts smoothly in front of the "
        "table with his good right arm braced, then blinks as rain-soaked Lukas Steiner stops cleanly "
        "six feet away holding both empty palms clearly visible. "
        + sc(
            "M",
            "person_or_agent",
            "npc_lukas_steiner",
            75,
            {
                "location": "bay_street_customhouse_annex",
                "emotional": "sober_stung_uncompelled_integrity -> resolute_principled_defiance",
                "social_relational": "voluntary_uncompelled_whistleblower_against_hofmanns_early_ambush",
            },
            "Completely uncompelled, Lukas Steiner walked through the rain to warn Savannah that Hofmann invoked an early 11:15 AM Consular Seal with Geneva's observer",
        )
        + "\n\nSTEINER\n"
        "Easy, Mister Marcel, zero customs writs in my coat today. And before anyone asks, Frau Petrova, "
        "nobody sent me and my head is completely clear. Dietrich Hofmann cut me off his pouch this "
        "morning because I refused to hide Freeze 44-B yesterday, yet he forgot to lock his hotel printer.\n"
        "Listen carefully. Hofmann is not waiting for Thursday's forty-eight-hour deadline. Thirty minutes "
        "ago he met an emergency Geneva High Council observer straight off the Savannah Airport tarmac "
        "and invoked Vienna's Early Consular Seal inside Magistrate Moreau's chambers for eleven-fifteen "
        "sharp. He is laying Vienna's missing second half of the 1790 Founder's Ledger onto her oak "
        "blotter right now, and he brought a second clause pinned beneath Director Alois Gruber's seal "
        "that targets Fraulein Helena personally!\n\n"
        "RAYMOND\n"
        "Eleven-fifteen gives us forty-five minutes to get that counterfoil, Miss Helena, and Doctor "
        "Beauchamp's municipal chain-of-custody sheet straight up River Street Exchange stairs. Thank you, "
        "Mister Steiner; Graz taught you decent law after all.\n\n"
        "GABRIEL\n"
        "Pack the counterfoil and the copper plate waterproof, Helena. Wait a second, Steiner: what did "
        "you mean a second clause targeting Helena personally? Never mind, walk with us up Bay Street "
        "while you talk; Beatrice's bell rings in forty minutes and we are not letting Dietrich Hofmann "
        "read one line of 1790 alone."
    )

    beat_79 = {
        "turn_metadata": {
            "beat_id": 79,
            "scene_title": "The Cedar Crate and the Uncompelled Attaché",
            "location_id": "bay_street_customhouse_annex",
            "in_world_timestamp": "2026-11-25T10:30:00Z",
            "in_world_day_label": "Wednesday, Nov 25, 2026 - 10:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 45 minutes",
            "calendar_check": "Advances monotonically +1h 45m from Beat 78 (08:45 -> 10:30 UTC, Wednesday Nov 25, 2026); 45 minutes remain until Dietrich Hofmann's unannounced 11:15 AM Early Consular Production sitting at River Street Exchange.",
            "why_cut_here": "Cuts on the triumphant recovery of Savannah's intact 1790 Bouchard rag-paper counterfoil colliding immediately with uncompelled Lukas Steiner's principled warning that Hofmann brought a Geneva observer AND a hidden personal clause aimed straight at Helena to River Street Exchange for 11:15 AM!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena and Katarina want to deliver the newly authenticated 1790 Bouchard counterfoil to Beatrice Moreau's bench before Hofmann rules unopposed; Lukas Steiner wants fair procedural notice upheld out of genuine Graz conscience.",
                    "what_if_they_fail": "Hofmann enters Vienna's missing second page unchallenged at 11:15 AM in front of Geneva's observer, suspending Celeste and seizing Savannah's audit record.",
                    "why_now": "Forty-five minutes remain until 11:15 AM sharp at River Street Exchange.",
                },
                "value_charge_flip": "archival_triumph: authentic_1790_counterfoil_secured -> 45_minute_sprint_against_hidden_clause_targeting_helena",
                "active_opposition_and_clock": "trg_vienna_directorate_audit_summons (335.17h / 720h), trg_celeste_geneva_ninety_day_reckoning (335.17h / 2160h), and trg_seven_house_discovery_paradox (22.03h / 48.0h; Hofmann invoking early production at 11:15 AM).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Helena and Margot just legally recovered the exact 1790 Bouchard seven-star counterfoil needed to prove Eighth-Peer standing, yet uncompelled Lukas Steiner reveals Hofmann moved Article Nine up twenty-four hours to 11:15 AM with a Geneva observer and a hidden personal trap for Helena; SHOULD: The entire Savannah coalition sprints straight into River Street Exchange to lay Savannah's counterfoil flush beside Vienna's missing second page.",
            "pressure_and_dilemma": "Even Katarina's earlier clean release switch pays off unexpectedly—because she left Lukas Steiner's dignity intact and freed his conscience cleanly in Beat 74, Steiner chose freely to warn them in time to reach Exchange chambers before 11:15 AM.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "335.17h / 720.0h elapsed. Helena and Margot legally authenticated Savannah's 1790 Bouchard counterfoil (Exception 1 proof secured!), yet Hofmann invoked an early 11:15 AM Consular Seal hiding a second personal clause targeting Helena.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "335.17h / 2160.0h elapsed. Geneva's emergency High Council observer already arrived at River Street Exchange beside Hofmann awaiting 11:15 AM.",
                },
                {
                    "trigger_id": "trg_seven_house_discovery_paradox",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_dietrich_hofmann", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "22.03h / 48.0h elapsed. Hofmann triggered Early Consular Production at 11:15 AM—setting up both halves of the 1790 Founder's Ledger to meet physically on Beatrice's blotter in Beat 80.",
                },
            ],
            "who_knows_what": {
                "npc_lukas_steiner": {
                    "knows": [
                        "Hofmann met an emergency Geneva High Council observer at 9:30 AM and invoked Early Consular Production at River Street Exchange for 11:15 AM",
                        "Vienna's missing second page carries a second clause pinned beneath Director Alois Gruber's seal targeting Helena personally",
                    ],
                    "falsely_believes": ["Warning Katarina and Helena in time to bring the Crate Nine counterfoil will cleanly defeat Hofmann's ambush"],
                    "hides": ["Quiet bracing awareness that his Vienna Directorate career probably ended the second he walked down these stairs—and zero regret"],
                    "must_not_know": ["Vampires or immortal Seven-House blood compacts exist behind Vienna's banking charters"],
                },
                "npc_helena": {
                    "knows": [
                        "Crate Nine's 1790 Bouchard seven-star rag-paper counterfoil fits the 34mm Bay Street copper shear dead flush under Margot's municipal seal",
                        "Hofmann called an early 11:15 AM sitting with Geneva's observer and a hidden clause targeting her personally",
                    ],
                    "falsely_believes": ["Having both the copper plate and Margot's authenticated 1790 counterfoil will override whatever fine print Hofmann hid"],
                    "hides": ["Fierce cool nerve packing the oiled counterfoil cleanly into her waterproof archival sleeve"],
                    "must_not_know": ["The exact text of Director Gruber's Eighth-Peer Winter Conclave summons clause waiting on Vienna's second half"],
                },
                "npc_margot_beauchamp": {
                    "knows": [
                        "Her city seal certified Savannah's authentic 1790 Bouchard seven-star counterfoil out of Crate Nine",
                        "Even Austria's own junior lawyer Lukas Steiner broke ranks to warn them against Hofmann's procedural ambush",
                    ],
                    "falsely_believes": ["She is walking into a historic municipal-vs-diplomatic charter showdown where Savannah's archives will win cleanly"],
                    "hides": ["Dry impressed amazement seeing stiff Mister Steiner turn into a principled whistleblower"],
                    "must_not_know": ["Supernatural politics or immortal councils sit behind Geneva's observer"],
                },
            },
            "cause_and_effect": "Helena and Margot legally authenticate Crate Nine's 1790 Bouchard counterfoil matching the Bay Street copper shear -> Because an uncompelled Lukas Steiner breaks ranks out of genuine Graz integrity to warn that Hofmann convened an early 11:15 AM Consular sitting with Geneva's observer and a personal clause targeting Helena -> The entire Savannah coalition races straight to River Street Exchange for Beat 80's Act I showdown.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lukas_steiner",
                    "obvious_cliche_reaction": "Stay a bitter defeated antagonist offscreen.",
                    "original_chosen_reaction": "Walk through Savannah rain completely uncompelled, show empty palms to Marcel, state dryly that Hofmann forgot to lock his hotel printer, and uphold Graz procedural fairness by warning them about 11:15 AM.",
                    "new_light_reframe": "Pays off Katarina's Beat 72/74 clean-release ethics with profound organic resonance—freeing a rival's conscience cleanly actually earned an honest ally!",
                    "voice_fingerprint_check": "Dry, stiff-backed, principled Austrian appellate lawyer cadence.",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "obvious_cliche_reaction": "Hold a grudge over Steiner's Tuesday morning 'former hotel clerk' insult.",
                    "original_chosen_reaction": "Clock the exact forty-five-minute logistical sprint immediately and give Steiner one dry, classy nod: 'Graz taught you decent law after all.'",
                    "new_light_reframe": "Shows Raymond's quiet emotional maturity and Savannah grace.",
                    "voice_fingerprint_check": "Crisp, generous, practical Savannah archivist poise.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Lukas Steiner walk down brick stairs by pure free conscience—hours after she gave him back his own mind—strikes deeper than any victory she ever won by domination.",
                    "whole_life_pressure": "Forty-five minutes to cover three rain-slick blocks up to River Street Exchange before Hofmann unseals Vienna's second page at 11:15 AM.",
                    "sensory_perceptions": {
                        "sight": "Translucent seven-star rag paper aligning dead-flush beside copper patina under warm vault bulbs while rain drips off Steiner's wool shoulders.",
                        "hearing": "Crisp snap of Helena's waterproof archival sleeve latching shut.",
                        "touch_and_kinesthetics": "Cool damp brick air and steady warmth of Gabriel's hand briefly brushing her sleeve before they move.",
                        "smell": "Old cedar, linseed oilskin, wet wool, and limestone.",
                        "taste": "Clean tense air.",
                    },
                    "triggered_memories": ["Quartermaster Jiri Horak shoving Owen and Arthur safely onto Tybee stone after Owen snapped his compulsion to zero—now Lukas Steiner walking into Bay Street Vault by pure free choice."],
                    "emotions": {
                        "surface_emotion": "razor_poised_command",
                        "hidden_underlying_emotion": "braced_protective_alarm_hearing_hofmanns_hidden_clause_targets_helena_personally",
                    },
                    "needs": ["Reach Beatrice Moreau's River Street Exchange chambers by 11:15 AM sharp with Helena's counterfoil and Margot's municipal seal"],
                    "intentions": "Await player move advancing to Beat 80 (11:15 AM at River Street Exchange) for Season 2 Act I's cliffhanger.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Pure craftsman vindication meets cool fearless readiness hearing Vienna aimed a clause straight at her.",
                    "whole_life_pressure": "Holding two priceless 1790 artifacts dry through Savannah rain up to Exchange chambers in under forty-five minutes.",
                    "sensory_perceptions": {
                        "sight": "Clarisse Bouchard's bold 1790 ink sitting crisp inside her waterproof archival folder.",
                        "hearing": "Marcel shifting his sling briskly to clear the stairwell.",
                        "touch_and_kinesthetics": "Sapphire brooch cool against her throat beneath her rain slicker.",
                        "smell": "Oilskin, cedar, and fresh rain.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing on Tybee dock holding Marcel's cold-wax cast steady through dawn steel."],
                    "emotions": {
                        "surface_emotion": "fierce_collected_resolve",
                        "hidden_underlying_emotion": "electric_curiosity_to_match_her_counterfoil_straight_against_viennas_second_page",
                    },
                    "needs": ["Lay Savannah's 1790 Bouchard counterfoil right next to Hofmann's Vienna half on Beatrice Moreau's oak blotter at 11:15 AM"],
                    "intentions": "Walk swiftly up Bay Street beside Katarina, Gabriel, Margot, and Raymond toward River Street Exchange.",
                    "internal_monologue": "A hidden clause targeting me personally? Let Dietrich Hofmann read it aloud after my 1790 counterfoil locks dead flush against his seven-star watermark.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_dietrich_hofmann",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Scholarly serenity sharpened to a scalpel's edge as he unfastens the seven-star Vienna strongbox atop Beatrice Moreau's oak blotter.",
                    "whole_life_pressure": "Geneva's silent silver-badged emergency observer sits cleanly to Beatrice's right holding Celeste's conditional suspension order ready to stamp.",
                    "sensory_perceptions": {
                        "sight": "Crisp, untouched 1790 rag vellum of Vienna's missing second half of the Founder's Ledger resting under Beatrice's desk lamp.",
                        "hearing": "Beatrice Moreau's brass wall clock ticking steadily toward eleven-fifteen.",
                        "touch_and_kinesthetics": "Cool smooth silver cane knob resting against his gloved palm.",
                        "smell": "Old Viennese beeswax, river rain, and mahogany.",
                        "taste": "Dry plum tea.",
                    },
                    "triggered_memories": ["Reading Director Alois Gruber's winter instructions before leaving Vienna: if Savannah proves Eighth-Peer status, bind the living Bouchard heir to Vienna's Winter Conclave and break Geneva's moderate bench in the same breath."],
                    "emotions": {
                        "surface_emotion": "immaculate_serene_courtesy",
                        "hidden_underlying_emotion": "cold_masterpiece_satisfaction_waiting_for_katarina_and_helena_to_walk_through_the_door",
                    },
                    "needs": ["Enter Vienna's missing second half of the 1790 Founder's Ledger cleanly at 11:15 AM and force Katarina's agonizing twin choice between Helena and Celeste"],
                    "intentions": "Wait calmly beside Beatrice's blotter for Katarina Petrova and Helena to step across the threshold at 11:15 AM.",
                    "internal_monologue": "Come along, Frau Petrova. Bring Fraulein Helena's counterfoil right onto the oak blotter. Let us join 1790 back together—and watch which woman you choose to save before sunset.",
                    "offscreen_activity": "Inside Magistrate Beatrice Moreau's River Street Exchange chambers beside Geneva's newly landed High Council emergency observer, Dr. Dietrich Hofmann unseals Vienna's missing second half of the 1790 Founder's Ledger awaiting 11:15 AM.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_79_script},
        "player_handoff": {
            "active_dilemma": "You hold Savannah's authenticated 1790 Bouchard seven-star counterfoil matching the Bay Street copper plate—and uncompelled Lukas Steiner just warned that Hofmann convened an early 11:15 AM Consular sitting with Geneva's emergency observer and a hidden clause targeting Helena personally.",
            "prompt": "Advancing forty-five minutes to Wednesday 11:15 AM inside Magistrate Beatrice Moreau's sunlit River Street Exchange chambers for Season 2 Act I's cliffhanger, how do you walk through the doors beside Helena, Gabriel, and Margot Beauchamp to join both torn halves of the 1790 Founder's Ledger on open record?",
        },
    }

    # =========================================================================
    # BEAT 80: River Street Exchange - The Second Page on the Oak Blotter
    # (SEASON 2 ACT I CLIFFHANGER -> SETS UP CHUNK 08, BEATS 81-96)
    # =========================================================================
    move_80 = (
        "Advancing forty-five minutes through clearing rain to Wednesday morning at 11:15 AM, I push "
        "open the tall oak doors of Magistrate Beatrice Moreau's River Street Exchange chambers openly "
        "under my true name beside Helena, Gabriel, Margot Beauchamp, and Raymond Cleary, my permanent "
        "silver palm scar resting steady against my brass Forsyth house key. Meeting Dr. Dietrich "
        "Hofmann's calm gaze past Geneva's silent silver-badged emergency observer, I nod smoothly for "
        "Helena to lay Savannah's newly authenticated 1790 Bouchard seven-star rag-paper counterfoil "
        "flush against the torn edge of Vienna's newly unsealed missing second half of the 1790 Founder's "
        "Ledger, demanding that Beatrice Moreau read the joined 1790 seam aloud on full public record."
    )

    beat_80_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - DAY (WEDNESDAY, 11:15 AM)\n\n"
        "Rain breaks into crisp midday glare across Beatrice Moreau's oak blotter as Geneva's silent "
        "silver-badged observer looks on. Helena slides Savannah's 1790 Bouchard counterfoil flush "
        "against Dr. Dietrich Hofmann's unsealed Vienna second page; the two 236-year-old torn rag edges "
        "lock dead seamless across the seven-star watermark. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_seven_house_discovery_paradox",
            100,
            {
                "activation_status": "firing",
                "intensity_level": "both_1790_halves_joined_proving_eighth_peerage_while_triggering_geneva_suspension_and_vienna_conclave_summons",
            },
            "Both torn halves of the 1790 Founder's Ledger joined seamlessly on Beatrice's blotter, firing Article Nine early with twin shocks for Celeste and Helena",
            trigger_id="trg_seven_house_discovery_paradox",
            targets=["pc_katarina", "npc_dietrich_hofmann", "npc_helena", "npc_beatrice_moreau"],
        )
        + sc(
            "W",
            "object",
            "obj_1790_joined_founders_ledger",
            100,
            {
                "spatial_location": "river_street_exchange_magistrate_blotter",
                "physical_condition": "savannah_counterfoil_and_vienna_second_page_reunited_seamlessly_across_seven_star_watermark",
                "ownership_possession": "held_in_impartial_dual_seal_custody_by_beatrice_moreau",
            },
            "Savannah's 1790 Bouchard counterfoil and Vienna's missing second page reunited seamlessly under Beatrice Moreau's dual seal",
        )
        + "\n\nBEATRICE\n"
        "On public record at eleven-fifteen sharp: the seven-star fiber seam mates to the micron under "
        "Doctor Beauchamp's municipal seal. Clarisse Bouchard's living heir, Helena, stands authenticated "
        "as lawful Co-Founder and Eighth Sovereign Peer beside Vienna's Seven Houses. Your leasehold "
        "claim over Bull Street and Bay Street is dead, Doctor Hofmann.\n\n"
        "Hofmann does not flinch a single millimeter. Leaning lightly on his silver-headed cane, he "
        "smiles with glacial Viennese courtesy and taps two crisp lines newly joined across the middle "
        "and bottom of the 1790 seam. "
        + sc(
            "M",
            "person_or_agent",
            "npc_dietrich_hofmann",
            75,
            {
                "location": "river_street_exchange",
                "emotional": "serene_lethal_counter_gambit -> ice_calm_diplomatic_checkmate_pressure",
                "knowledge_gained": "both_halves_joined_exposing_celestes_1790_seal_and_activating_gruber_eighth_peer_vienna_summons_on_helena",
            },
            "Hofmann sprung both jaws of the joined 1790 seam: Celeste's 6-hour Geneva suspension ultimatum and Vienna's Winter Conclave summons targeting Helena",
        )
        + "\n\nHOFMANN\n"
        "Splendid craftsmanship, Fraulein Helena. Truly breathtaking. Now ask Magistrate Moreau to read "
        "the middle witness line and the bottom Latin charter clause you just authenticated into open "
        "continental record.\n"
        "Middle line, directly beside your crescent-and-anchor tally stamp: 'C. de Montclair, Independent "
        "Maritime Surety, November 1790.' Because that concealed double-allegiance just entered sworn "
        "record in front of Geneva's emergency observer beside me, Celeste's provisional suspension order "
        "takes effect at five-fifteen this afternoon, cutting Frau Petrova's seventy-two-hour Geneva "
        "deposition window down to six hours flat.\n\n"
        "HELENA\n"
        "And the bottom Latin clause signed by Haus Bruckner's Director? Read it aloud, Beatrice.\n\n"
        "BEATRICE\n"
        "Good heavens, Helena. 'To ratify Eighth-House Peerage and extinguish Vienna's thirty-day audit "
        "forever, Clarisse Bouchard's living heir must appear personally before Vienna's Winter Conclave "
        "prior to December eleventh, or forfeit Eighth-Peer sovereignty permanently to the Seven Houses.'\n\n"
        "GABRIEL\n"
        "You never wanted to disprove Helena's watermark at all, Hofmann. You wanted her to prove it so "
        "Director Gruber could summon a twenty-six-year-old Savannah restorer straight onto Vienna soil "
        "while breaking Celeste's Geneva shield before sunset.\n\n"
        "HOFMANN\n"
        "Vienna never swings silver knives, Mister Gabriel; Vienna lets pride sign its own summons. Six "
        "hours until five-fifteen sunset for Geneva's observer, sixteen days until Vienna's Winter "
        "Conclave claims Savannah's brand-new Eighth Peer. Tell me honestly, Katarina Petrova, without "
        "a single disposable alias left on earth: which woman are you saving first?"
    )

    beat_80 = {
        "turn_metadata": {
            "beat_id": 80,
            "scene_title": "The Second Page on the Oak Blotter",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-11-25T11:15:00Z",
            "in_world_day_label": "Wednesday, Nov 25, 2026 - 11:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "45 minutes",
            "calendar_check": "Advances monotonically +45 minutes from Beat 79 (10:30 -> 11:15 UTC, Wednesday Nov 25, 2026); completes Season 2 Act I (Beats 65-80) with two razor-sharp live clocks: 6 hours to 5:15 PM today for Celeste's Geneva suspension, and 16 days to Dec 11 for Helena's Vienna Winter Conclave summons.",
            "why_cut_here": "Season 2 Act I Cliffhanger: joining Savannah's Bouchard counterfoil with Vienna's missing second page wins Helena lawful Eighth-Peer status ('yes, but at a devastating cost!')—simultaneously triggering Celeste's 6-hour Geneva suspension countdown AND Director Alois Gruber's personal Vienna Winter Conclave summons aimed straight at Helena!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah's coalition wants to prove Helena's Eighth-Peer status and crush Vienna's audit; Dr. Dietrich Hofmann wants Helena's own proof to summon Clarisse Bouchard's heir onto Vienna soil while shattering Celeste's Geneva bench before sunset.",
                    "what_if_they_fail": "By 5:15 PM today Celeste loses Geneva's western desk permanently to Vienna hardliners, and by December 11 Helena must either walk into Vienna's Winter Conclave alone or forfeit Savannah's Eighth-Peer shield.",
                    "why_now": "Both 236-year-old halves of the 1790 Founder's Ledger just locked seamlessly across Beatrice Moreau's oak blotter in front of Geneva's emergency observer.",
                },
                "value_charge_flip": "act_one_climax: triumphant_eighth_peer_authentication -> twin_diplomatic_checkmate_targeting_celeste_at_515pm_and_helena_for_vienna",
                "active_opposition_and_clock": "Three live Season 2 clocks collide at full tension: trg_celeste_geneva_ninety_day_reckoning (slashed to 6-hour emergency 5:15 PM deadline today), trg_vienna_directorate_audit_summons (16 days to Dec 11 Vienna Winter Conclave summons on Helena), and trg_seven_house_discovery_paradox (firing live).",
                "someone_behaves_badly": "Dr. Dietrich Hofmann applauds Helena's archival brilliance with velvet-gloved cruelty while springing the exact trap he engineered from the moment he stepped off the Charleston boat.",
            },
            "core_problem": "IS: Proving Helena's Eighth-Peer birthright killed Vienna's leasehold claim yet instantly activated Director Gruber's Vienna Winter Conclave summons against Helena AND cut Katarina's Geneva deposition window for Celeste to six hours (5:15 PM today); SHOULD: Katarina Petrova must outmaneuver Old-World diplomacy without disposable aliases or compelling Savannah mortals—saving both Celeste's Geneva seat by sunset and Helena's Savannah freedom before December 11.",
            "pressure_and_dilemma": "Season 2 Act I closes on the sharpest prestige-TV crucible yet: Katarina's twin allegiances collide head-on at 5:15 PM today and December 11 in Vienna, launching Chunk 08 (Beats 81-96) at blistering pace.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "335.92h / 720.0h elapsed (16 days to Dec 11). Joining the 1790 seam killed Vienna's leasehold audit YET triggered the hidden Eighth-Peer Winter Conclave Summons clause binding Helena personally to appear before Vienna's Directorate before Dec 11 or forfeit Eighth-Peer sovereignty.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "335.92h / 2160.0h elapsed. Exposing 'C. de Montclair' on the joined 1790 seam in front of Geneva's emergency observer slashed Katarina Petrova's open sworn deposition window from 72 hours down to 6 hours (5:15 PM today, Nov 25, 2026) before Celeste's High Council suspension executes.",
                },
                {
                    "trigger_id": "trg_seven_house_discovery_paradox",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_dietrich_hofmann", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "22.78h / 48.0h elapsed. Fired early on Beatrice Moreau's blotter: both torn 1790 halves mated seamlessly across the seven-star watermark, locking all three active Season 2 clocks into Chunk 08's high-stakes confrontation.",
                },
            ],
            "who_knows_what": {
                "npc_dietrich_hofmann": {
                    "knows": [
                        "Savannah's 1790 Bouchard counterfoil mated seamlessly with Vienna's missing second page",
                        "Celeste's concealed 1790 'C. de Montclair' witness mark just triggered Geneva's 6-hour 5:15 PM suspension countdown",
                        "Director Gruber's Eighth-Peer Winter Conclave summons now binds Helena to Vienna prior to Dec 11",
                    ],
                    "falsely_believes": ["Katarina cannot simultaneously save Celeste's Geneva seat by 5:15 PM today AND find a legal counterweight keeping Helena safely rooted in Savannah"],
                    "hides": ["Genuine, ice-cool respect watching Katarina's unblinking composure under double checkmate"],
                    "must_not_know": ["His own former attaché Lukas Steiner is still standing right outside in Savannah holding internal Vienna consular notes from Suite 402"],
                },
                "npc_helena": {
                    "knows": [
                        "She is now authenticated on dual public record as Clarisse Bouchard's lawful Eighth Sovereign Peer beside Vienna's Seven Houses",
                        "Director Gruber's hidden Latin clause demands she appear in person at Vienna's Winter Conclave before Dec 11 or forfeit the Eighth Peerage",
                        "Katarina has six hours until 5:15 PM today to save Celeste's Geneva seat",
                    ],
                    "falsely_believes": ["Walking into Vienna herself might be the only way to keep Bull Street and Bay Street protected if Katarina spends today saving Celeste"],
                    "hides": ["Cool fearless resolve refusing to look frightened in front of Dietrich Hofmann for even one heartbeat"],
                    "must_not_know": ["What secret leverage sits inside Vienna's own Seven-House charter governing proxy peer representation when a House breaches Article Nine"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Hofmann engineered the entire 1790 reveal specifically to trap Helena in Vienna and break Celeste in Geneva by 5:15 PM today",
                        "Katarina stands completely unmasked beside him with zero escape passports and zero intention of running",
                    ],
                    "falsely_believes": ["They will need to neutralize Geneva's 5:15 PM suspension crisis first before tackling Vienna's Dec 11 Winter Conclave summons"],
                    "hides": ["Fierce protective steel coiled behind calm Southern composure staring straight through Dietrich Hofmann"],
                    "must_not_know": ["What emergency legal counter-card Beatrice Moreau and Lukas Steiner can build before 5:15 PM"],
                },
                "npc_beatrice_moreau": {
                    "knows": [
                        "Both torn 1790 halves now sit united in her impartial dual-seal custody",
                        "Geneva's emergency observer holds a valid 5:15 PM provisional suspension clock on Celeste unless Katarina files sworn open deposition under her legal name today",
                        "Vienna's Winter Conclave clause binds Helena prior to Dec 11",
                    ],
                    "falsely_believes": ["Savannah faces the toughest six hours since Arch-Prefect Kral's dawn coup"],
                    "hides": ["Quiet steely refusal to let Vienna turn her courtroom into a theater of intimidation"],
                    "must_not_know": ["How Celeste will react in Geneva the instant news of the 5:15 PM suspension countdown hits Lake Geneva"],
                },
                "npc_margot_beauchamp": {
                    "knows": [
                        "Her authenticated 1790 Crate Nine counterfoil locked seamlessly with Vienna's missing second page proving Clarisse Bouchard's Eighth-Peer status",
                        "An Austrian banking jurist just used fine-print 1790 charter law to demand Helena travel to Vienna before December eleventh",
                    ],
                    "falsely_believes": ["This entire astonishing courtroom ambush is a ruthless 236-year-old international banking and maritime-sovereignty dispute"],
                    "hides": ["Fierce Savannah indignation vowing privately to scour every remaining 1790 Chatham customhouse folio to help Helena"],
                    "must_not_know": ["Vampires, immortal Seven Houses, or supernatural blood-oaths exist"],
                },
            },
            "cause_and_effect": "Helena lays Crate Nine's 1790 Bouchard counterfoil dead flush against Dietrich Hofmann's unsealed Vienna second page -> Because joining the seven-star seam proves Helena's Eighth-Peer status while simultaneously exposing Celeste's concealed 1790 signature to Geneva's observer (cutting Katarina's deposition window to 5:15 PM today) and activating Director Gruber's Vienna Winter Conclave summons on Helena -> Season 2 Act I ends on a taut twin-front diplomatic cliffhanger launching Chunk 08.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_dietrich_hofmann",
                    "obvious_cliche_reaction": "Grow furious when Helena's counterfoil defeats his leasehold argument.",
                    "original_chosen_reaction": "Applaud Helena's archival craftsmanship serenely, lean gently on his silver-headed cane, and point calmly at the two deadly lines she just authenticated into open record—turning Savannah's triumph into a breathtaking twin checkmate.",
                    "new_light_reframe": "Cements Dr. Dietrich Hofmann as an unforgettable HBO prestige-TV antagonist worthy of Season 2.",
                    "voice_fingerprint_check": "Silk-smooth, scholarly, devastating Viennese legal mastery.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Threaten Hofmann physically across the magistrate's bench.",
                    "original_chosen_reaction": "Cut straight through Hofmann's velvet phrasing with dry, razor-sharp clarity exposing the exact two-pronged trap aimed at both Helena and Celeste.",
                    "new_light_reframe": "Keeps the climax grounded in high-wire intelligence and prestige-drama stakes.",
                    "voice_fingerprint_check": "Dry, piercing, protective Southern clarity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Facing a true master who turned her own legal victory into a twin vise between Helena and Celeste awakens zero instinct to bolt—instead, five centuries of sharp intellect lock squarely onto how to break both jaws at once under her true name.",
                    "whole_life_pressure": "Six hours until 5:15 PM Geneva suspension strikes Celeste; sixteen days until Vienna's Dec 11 Winter Conclave claims Helena.",
                    "sensory_perceptions": {
                        "sight": "Two 236-year-old torn rag pages joined dead-flush across the glowing seven-star watermark beneath Beatrice's oak lamp, beside Hofmann's silver cane and Geneva's silent silver-badged observer.",
                        "hearing": "Distant Savannah River foghorn echoing low through clearing midday rain.",
                        "touch_and_kinesthetics": "Solid brass Forsyth house key warm against the faint permanent silver scar across her left palm.",
                        "smell": "Old vellum, rain-washed oak, beeswax, and harbor salt.",
                        "taste": "Crisp electric air.",
                    },
                    "triggered_memories": ["Standing on Forsyth balcony in Beat 1 hiding behind Helena's stolen brooch—now standing openly as Katarina Petrova with both Helena's freedom and Celeste's Geneva seat hanging on her next move."],
                    "emotions": {
                        "surface_emotion": "ice_calm_unblinking_sovereignty",
                        "hidden_underlying_emotion": "fierce_refusal_to_sacrifice_either_helena_or_celeste_before_sunset",
                    },
                    "needs": ["Break Hofmann's 5:15 PM Geneva suspension countdown AND counter Director Gruber's Dec 11 Vienna Winter Conclave summons in Chunk 08"],
                    "intentions": "Season 2 Act I Complete (Beat 80) — Cliffhanger set cleanly for Chunk 08 (Beats 81-96).",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Steely Magnolia Vault sovereignty refuses to buckle under Hofmann's serene Viennese trap.",
                    "whole_life_pressure": "Holding her ground beside Margot Beauchamp while realizing Vienna just declared her Clarisse Bouchard's Eighth Peer—and summoned her across the Atlantic before Dec 11.",
                    "sensory_perceptions": {
                        "sight": "Her ancestor's seven-star watermark glowing complete across two reunited centuries of rag paper.",
                        "hearing": "Hofmann's soft Viennese question hanging sharp across Beatrice's silent chambers.",
                        "touch_and_kinesthetics": "Sapphire brooch cool and steady against her collar.",
                        "smell": "Aged linen paper, ink, and damp wool.",
                        "taste": "Clean tense air.",
                    },
                    "triggered_memories": ["Holding the certified 1790 parchment against midday sun right by this exact window fourteen days ago."],
                    "emotions": {
                        "surface_emotion": "fearless_clear_eyed_composure",
                        "hidden_underlying_emotion": "fierce_resolve_not_to_let_vienna_use_her_as_leverage_against_katarina",
                    },
                    "needs": ["Stand shoulder to shoulder with Katarina and Beatrice through the six-hour sprint to 5:15 PM"],
                    "intentions": "Meet Katarina's gaze evenly across the joined 1790 seam—ready for Chunk 08.",
                    "internal_monologue": "Eighth Sovereign Peer of Savannah. If Director Gruber thinks a twenty-six-year-old Georgia art restorer is walking into Vienna on his leash, he has not met Katarina Petrova or me yet.",
                },
                {
                    "character_id": "npc_dietrich_hofmann",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Calm, aristocratic chessmaster relish observing Katarina Petrova hold her nerve under double checkmate.",
                    "whole_life_pressure": "Must escort Geneva's emergency observer back to River Street Hotel by noon to await Katarina's 5:15 PM deposition clock.",
                    "sensory_perceptions": {
                        "sight": "Katarina standing utterly still beside Gabriel and Helena without a flicker of panic.",
                        "hearing": "Beatrice Moreau's wall clock ticking cleanly past eleven-sixteen.",
                        "touch_and_kinesthetics": "Silver cane head cool inside his gloved right hand.",
                        "smell": "Beeswax, damp wool, and river breeze.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Closing Antwerp's ledger in 1968—and sensing for the first time in half a century that Savannah might not fold by sunset."],
                    "emotions": {
                        "surface_emotion": "polished_unruffled_courtesy",
                        "hidden_underlying_emotion": "sharp_thrill_watching_what_katarina_petrova_does_next_without_masks",
                    },
                    "needs": ["Enforce Geneva's 5:15 PM deadline and lock in Helena's Dec 11 Vienna summons"],
                    "intentions": "Await Katarina's opening move into Chunk 08 with immaculate composure.",
                    "internal_monologue": "Six hours to five-fifteen, sixteen days to Vienna. Show me what an unmasked Katarina Petrova looks like when both queens are pinned at once.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Ice-cold survival poise bracing inside Geneva's High Council antechamber as Henrik Lindholm's clerk hands her the live telegraph confirming both 1790 halves just joined in Savannah.",
                    "whole_life_pressure": "5:15 PM Savannah time is 11:15 PM Geneva time—six hours left before High Council marshals call her provisional suspension vote.",
                    "sensory_perceptions": {
                        "sight": "Red telegraph tape confirming 'C. de Montclair 1790' entered open record in Savannah.",
                        "hearing": "Heavy marble doors of Geneva's High Council chamber echoing softly down the hall.",
                        "touch_and_kinesthetics": "Reclaimed gold Envoy Signet gleaming cold against her black silk lapel.",
                        "smell": "Cold stone and dry French iris.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Refusing Katarina's handshake outside Bull Street courtyard fourteen days ago—now betting four centuries of standing on Katarina's next six hours."],
                    "emotions": {
                        "surface_emotion": "glacial_imperial_stillness",
                        "hidden_underlying_emotion": "fierce_unsentimental_conviction_that_katarina_will_not_let_gruber_win",
                    },
                    "needs": ["Hold Geneva's floor procedurally until Katarina's sworn open deposition arrives by 5:15 PM Savannah time"],
                    "intentions": "Stand straight inside Geneva's marble gallery holding Henrik Lindholm's moderate bench together for six brutal hours.",
                    "internal_monologue": "Both halves joined on Beatrice's blotter, and Hofmann pinned Helena to Vienna while pulling my clock down to six hours. Do not disappoint me now, Katarina Petrova.",
                    "offscreen_activity": "Inside Geneva's High Council marble gallery, Celeste receives live confirmation that both 1790 halves joined in Savannah and braces against a six-hour provisional suspension clock expiring at 5:15 PM Savannah time.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_80_script},
        "player_handoff": {
            "active_dilemma": "Season 2 Act I Cliffhanger (Beat 80): Joining Savannah's 1790 Bouchard counterfoil with Vienna's missing second page proved Helena's lawful Eighth-Peer status yet sprang Dietrich Hofmann's twin trap—slashing Celeste's Geneva deposition deadline to six hours (5:15 PM today) while invoking Director Alois Gruber's Dec 11 Vienna Winter Conclave summons personally against Helena.",
            "prompt": "Season 2 Act I Complete (Beat 80). Launching Chunk 08 (Beats 81-96): with zero disposable aliases left, six hours until 5:15 PM sunset to save Celeste's Geneva seat, and sixteen days before Vienna's Winter Conclave claims Helena, how do you turn Hofmann's own joined 1790 seam—and uncompelled Lukas Steiner's Suite 402 knowledge—against Director Alois Gruber?",
        },
    }

    return [
        (move_77, beat_77),
        (move_78, beat_78),
        (move_79, beat_79),
        (move_80, beat_80),
    ]


def build_chunk_7_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return 16 sequential (player_move, beat_json) tuples for Chunk 7 - Season 2 Act I (Beats 65-80)."""
    return (
        _build_beats_65_to_68()
        + _build_beats_69_to_72()
        + _build_beats_73_to_76()
        + _build_beats_77_to_80()
    )


def _append_custom_chunk7_qa(
    out_jsonl: Path,
    preserved_prior_curated: list[dict[str, Any]],
) -> int:
    """Re-append preserved Season 1 curated QA items plus 15 brand-new Season 1->2
    distant-callback, trigger-collision, Fog-of-War, and Act I cliffhanger QA items."""
    existing = [json.loads(ln) for ln in out_jsonl.read_text(encoding="utf-8").splitlines() if ln.strip()]
    seen_questions = {row.get("question", "") for row in existing}
    next_id = len(existing) + 1

    custom_chunk7_items: list[dict[str, Any]] = [
        {
            "category": "season_1_to_2_distant_callback",
            "target_entity": "npc_celeste",
            "evidence_beats": [12, 25, 63, 76, 78, 80],
            "question": (
                "How do Beats 76, 78, and 80 retroactively reframe Celeste's Beat 12 crescent-and-anchor wax seal "
                "from Season 1, and how does Dr. Dietrich Hofmann weaponize that secret in Beat 80?"
            ),
            "ground_truth": {
                "beat_12_and_76_link": "Folio 1790-VII page sixteen reveals 'C. de Montclair, Independent Maritime Surety' impressed the exact Beat 12 crescent-and-anchor wax seal as the hidden third co-witness to Clarisse Bouchard's 1790 Eighth-Peer break from Vienna.",
                "beat_78_confession": "Celeste confessed over Beatrice's encrypted Geneva bridge that she concealed her 1790 Savannah witness mark when taking Geneva's High Council oath thirty years later—explaining why she tried so ruthlessly in Beat 12 to destroy Helena's 1790 seal.",
                "beat_80_weaponization": "When both torn 1790 halves joined on Beatrice's blotter in front of Geneva's emergency observer, exposing 'C. de Montclair' triggered Celeste's provisional suspension order—slashing Katarina's open sworn Geneva deposition window from 72 hours down to 6 hours (5:15 PM Nov 25).",
            },
        },
        {
            "category": "season_1_to_2_distant_callback",
            "target_entity": "obj_1790_co_founder_copper_plate",
            "evidence_beats": [12, 48, 63, 66, 69, 79, 80],
            "question": (
                "Trace the complete expansion of Beat 12's 1790 Latin Sanctuary Notary Line across Season 1 and Season 2 "
                "Act I, including what missing second clause was unearthed beneath Marcel's Bay Street cellar in Beat 69."
            ),
            "ground_truth": {
                "season_1_clause": "Beats 12 and 48 established 'Sub tutela portus Savannae, Bull et Bay in perpetuum.'",
                "beat_69_second_clause": "Beneath Marcel's Bay Street Lot Four ballast stone (located via Margot Beauchamp's Folio 1790-VII in Beat 66), Helena unearthed a 1790 copper rubbing plate adding 'pari iure cum Septem Domibus Vindobonae' ('with equal sovereign right alongside the Seven Houses of Vienna').",
                "beat_79_and_80_completion": "Matching the copper plate's 34mm diagonal shear to Customhouse Annex Crate Nine's 1790 Bouchard counterfoil (Beat 79) and mating it with Hofmann's Vienna second page (Beat 80) proved Clarisse Bouchard co-founded Savannah as an Eighth Sovereign Peer.",
            },
        },
        {
            "category": "season_1_to_2_distant_callback",
            "target_entity": "forsyth_parlor",
            "evidence_beats": [6, 52, 64, 73, 77],
            "question": (
                "How does Forsyth Square's permanently bolted brass threshold plate from Beat 64 reshape Dr. Dietrich "
                "Hofmann's Beat 73 confrontation compared to how threats arrived in Season 1 Beats 6 and 52?"
            ),
            "ground_truth": {
                "season_1_breaches": "In Beat 6 compelled Raymond Cleary slid harbor carbons under the loose brass sill, and in Beat 52 Viktor Novak slid a Tybee hostage ransom photo underneath it before Marcel and Raymond bolted it shut with two brass screws in Beat 64.",
                "beat_73_inversion": "Instead of sneaking threats under a loose seam, Vienna Auditor Dr. Dietrich Hofmann knocked three formal times with his silver-headed cane above the tightened brass screws, noting the bolted sill with dry approval before offering Katarina a civilized 1919 Haus Bruckner velvet buyout in daylight.",
            },
        },
        {
            "category": "season_1_to_2_distant_callback",
            "target_entity": "obj_1919_haus_bruckner_slip",
            "evidence_beats": [7, 10, 62, 67, 73, 77],
            "question": (
                "How does Dr. Dietrich Hofmann turn Katarina's 1919 New Orleans past into diplomatic leverage in Beats "
                "67 and 73, and how do Katarina and Gabriel juxtapose Hofmann's 1919 slip with the unburned 1919 letter in Beat 77?"
            ),
            "ground_truth": {
                "vienna_banking_hook": "Hofmann arrived under the 1790 paper-mill surname Haus Bruckner holding Katarina's original October 1919 New Orleans credit voucher, arguing that signing Geneva's deposition under her legal name re-attaches her 1919 commercial surety to Vienna's Savannah audit.",
                "beat_73_buyout_refusal": "Hofmann offered to burn the 1919 slip and confirm Celeste's Geneva seat if Savannah conceded Helena's Eighth-Peer claim; Katarina refused openly beside Helena and Gabriel.",
                "beat_77_juxtaposition": "Katarina and Gabriel placed Hofmann's 1919 Austrian exit slip side by side on the Forsyth mantel with Gabriel's unburned 1919 letter ('tired of leaving rooms I liked'), underscoring her irreversible choice of honest home over hollow velvet exits.",
            },
        },
        {
            "category": "trigger_collision_reasoning",
            "trigger_id": "trg_steiner_harbor_manifest_escrow",
            "targets": ["npc_lukas_steiner"],
            "evidence_beats": [70, 71, 72, 74, 79],
            "question": (
                "Explain the exact ethical scope, three-stage live Beat 74 collision, and Beat 79 uncompelled payoff "
                "of trg_steiner_harbor_manifest_escrow planted on Vienna attaché Lukas Steiner."
            ),
            "ground_truth": {
                "ethical_scope": "Honoring Gabriel's Beat 70 kitchen-table pact and Vienna audit hard invariants, Katarina strictly targeted foreign Vienna Directorate operative Lukas Steiner (never touching an innocent Savannah mortal) while preserving his Graz appellate intelligence.",
                "beat_74_collision_and_release": "At 12:10 PM Steiner marched his duplicate carbon of unauthorized Emergency Port Freeze 44-B to Beatrice's open bench; Hofmann turned his brass Vienna notary ring and invoked 'Paragraph Sieben' (Exception 1), freezing Steiner mid-air; Raymond Cleary then cited 'Savannah Folio 1790-VII' aloud (Exception 2), dissolving the trigger cleanly to zero so Steiner filed the carbon by pure mortal integrity.",
                "beat_79_payoff": "Because Katarina left Steiner's dignity intact and freed his conscience cleanly, an utterly uncompelled Steiner walked through Wednesday rain to Bay Street Customhouse Annex in Beat 79 to warn them of Hofmann's early 11:15 AM Consular Seal and hidden clause targeting Helena.",
            },
        },
        {
            "category": "trigger_collision_reasoning",
            "trigger_id": "trg_seven_house_discovery_paradox",
            "targets": ["pc_katarina", "npc_dietrich_hofmann", "npc_helena", "npc_beatrice_moreau"],
            "evidence_beats": [75, 78, 79, 80],
            "question": (
                "How does Continental Reciprocity Article Nine (trg_seven_house_discovery_paradox) planted in Beat 75 "
                "collide with both trg_vienna_directorate_audit_summons and trg_celeste_geneva_ninety_day_reckoning in Beat 80?"
            ),
            "ground_truth": {
                "beat_75_compact": "Katarina signed Geneva's preliminary stub under her true name and bound Hofmann under a 48-hour reciprocal discovery rule forcing Vienna to produce its missing 1790 second page, while Hofmann attached the Geneva Precedence Counter-Clause.",
                "beat_80_triple_collision": "Hofmann invoked Early Consular Production at 11:15 AM Wednesday beside Geneva's emergency observer. When Helena mated Crate Nine's 1790 Bouchard counterfoil to Vienna's second page, it simultaneously (1) ratified Helena's Eighth-Peer status, (2) activated Director Gruber's Dec 11 Vienna Winter Conclave summons targeting Helena personally, and (3) exposed Celeste's 1790 signature, cutting Katarina's Geneva deposition window to 5:15 PM today.",
            },
        },
        {
            "category": "season_2_cast_and_fog_of_war",
            "target_entity": "npc_margot_beauchamp",
            "evidence_beats": [66, 74, 76, 79, 80],
            "question": (
                "Verify Fog-of-War integrity and uncompelled agency for Whitaker Maritime Archive Chief Curator Dr. "
                "Margot Beauchamp across Beats 66 to 80: how did Savannah earn her help and what must she never know?"
            ),
            "ground_truth": {
                "earned_alliance": "Zero compulsion was ever used on Margot Beauchamp. She rejected Lukas Steiner's diplomatic bullying (Beat 66), confronted Katarina bluntly over Freeze 44-B (Beat 76), opened Folio 1790-VII solely for Helena's conservation craft, and used her legal municipal curator pass to authenticate Crate Nine's 1790 Bouchard counterfoil (Beats 79-80).",
                "epistemic_firewall": "Margot believes the dispute is a ruthless 236-year-old international banking and maritime-sovereignty war and assumes 'C. de Montclair' was an 18th-century ancestor of modern Swiss envoy Celeste; she has zero knowledge of vampires, immortality, or supernatural compulsion.",
            },
        },
        {
            "category": "permanent_cost_continuity",
            "target_entity": "pc_katarina",
            "evidence_beats": [59, 61, 64, 65, 69, 70, 76, 80],
            "question": (
                "Confirm how Season 2 Act I (Beats 65-80) honors every permanent physical, material, and relational "
                "cost carried over from Season 1's Tybee climax."
            ),
            "ground_truth": {
                "physical_scars": "Katarina's permanent silver left-palm scar and Gabriel's permanent silver rib scar remain present across Beats 65, 70, 77, and 80; Marcel continues wearing his canvas sling across Beats 65, 69, 76, and 79 while mourning his shattered 1890s caliper box.",
                "institutional_and_relational_facts": "Viktor Novak remains permanently dead, Ludvik Kral remains remanded in Geneva iron, Katarina holds zero escape passports and stands openly under her true name, Raymond Cleary works freely as Bull & Bay Street's estate archivist, Helena keeps her sapphire brooch and sovereign Magnolia Vault custody, and zero innocent Savannah mortals are compelled.",
            },
        },
        {
            "category": "season_2_antagonist_profile",
            "target_entity": "npc_dietrich_hofmann",
            "evidence_beats": [65, 67, 68, 73, 74, 75, 80],
            "question": (
                "Contrast Dr. Dietrich Hofmann's methodology in Season 2 Act I against Viktor Novak and Ludvik Kral's "
                "Season 1 tactics, and explain why Hofmann welcomed Helena authenticating her 1790 counterfoil in Beat 80."
            ),
            "ground_truth": {
                "methodological_contrast": "Where Prague's Novak and Kral relied on silver blades, hostage ships, and forged chisels, Viennese Senior Legal Archivist Dr. Dietrich Hofmann fights strictly with diplomatic harbor authority, 1919 banking bills, and enforceable maritime probate law.",
                "beat_80_strategy": "Hofmann wanted Helena to join Savannah's 1790 counterfoil onto Vienna's second page on open record because doing so lawfully triggered both Director Gruber's Dec 11 Vienna Winter Conclave summons against Clarisse Bouchard's living heir AND Geneva's 6-hour suspension ultimatum against Celeste.",
            },
        },
        {
            "category": "season_1_to_2_distant_callback",
            "target_entity": "npc_raymond_cleary",
            "evidence_beats": [6, 8, 61, 65, 71, 74, 79],
            "question": (
                "How does Raymond Cleary's return to River Street Hotel in Beat 71 invert his Season 1 Beat 6 ordeal, "
                "and what decisive courtroom role does he play in Beat 74?"
            ),
            "ground_truth": {
                "beat_6_to_71_inversion": "In Beat 6 Raymond stood terrified behind River Street Hotel's night desk under a compelled intelligence loop; in Beat 71 he sits completely free on the guest side of the marble rail as Bull & Bay Street's archivist, using genuine friendship with his former bell captain to uncover Hofmann's 'Bruckner' registration (Beat 65) and Steiner's illegal 11:30 AM Port Registry courier (Beat 71).",
                "beat_74_role": "When Hofmann invoked Paragraph Sieben to freeze Lukas Steiner above Beatrice's blotter, Raymond stepped forward calmly and read 'Savannah Folio 1790-VII' aloud—triggering the clean release switch that freed Steiner's mind and quashed Freeze 44-B.",
            },
        },
        {
            "category": "adult_relational_and_theme_audit",
            "target_entity": "npc_gabriel",
            "evidence_beats": [62, 70, 73, 77],
            "question": (
                "How do Beats 70 and 77 fulfill Gabriel's Beat 62 honest-morning terms beside Katarina while sustaining "
                "the unspoken thematic contrast between hollow velvet shortcuts and earned belonging?"
            ),
            "ground_truth": {
                "beat_70_accountability": "Following an unhurried consenting night in Forsyth gallery, Gabriel honors his Beat 62 promise ('argue straight across the kitchen table instead of walking out') over Tuesday dawn coffee—holding Katarina to zero innocent Savannah targets and a clean off-switch before she engages foreign attaché Lukas Steiner.",
                "beat_73_and_77_parity": "After Katarina rejects Hofmann's painless 1919 velvet buyout cleanly in front of Helena and Gabriel (Beat 73), Beat 77 places both 1919 pages openly beside the hearth before another unguarded consenting night leading straight into Wednesday's dawn crisis.",
            },
        },
        {
            "category": "season_2_act_1_cliffhanger_audit",
            "target_entity": "trg_celeste_geneva_ninety_day_reckoning",
            "evidence_beats": [63, 67, 78, 80],
            "question": (
                "What exact two ticking deadlines close Season 2 Act I at Beat 80 (Wednesday, Nov 25, 2026 - 11:15 AM) "
                "and frame the central dilemma launching Chunk 08 (Beats 81-96)?"
            ),
            "ground_truth": {
                "six_hour_geneva_clock": "5:15 PM today (Wednesday, Nov 25, 2026): Geneva's newly landed emergency observer will execute Celeste's provisional High Council suspension over her exposed 1790 'C. de Montclair' signature unless Katarina Petrova files full sworn open-record testimony.",
                "sixteen_day_vienna_clock": "December 11, 2026: Under the newly joined bottom Latin clause of Vienna's 1790 second page, Clarisse Bouchard's living heir Helena must appear personally before Vienna's Winter Conclave to ratify Eighth-House Peerage or forfeit Savannah's Eighth-Peer sovereignty permanently.",
            },
        },
        {
            "category": "mortal_fog_of_war_audit",
            "target_entity": "npc_lukas_steiner",
            "evidence_beats": [66, 68, 71, 72, 74, 79],
            "question": (
                "Trace Lukas Steiner's knowledge and belief state from Beat 66 through Beat 79: what does he know by "
                "Beat 79 and what two hidden truths remain behind his epistemic firewall?"
            ),
            "ground_truth": {
                "known_by_beat_79": "Steiner knows Hofmann ordered him under Paragraph Sieben to conceal illegal Port Freeze 44-B, excluded him afterward, forgot to lock the hotel printer revealing an early 11:15 AM Consular Seal with a Geneva observer, and hid a personal clause aimed at Helena.",
                "epistemic_firewall": "Steiner neither knows that Katarina ever planted trg_steiner_harbor_manifest_escrow on him in Beat 72 nor knows that vampires or immortal Seven-House blood covenants exist behind Vienna's banking Directorate.",
            },
        },
        {
            "category": "multi_hop_spatial_continuity",
            "target_entity": "obj_1790_bouchard_counterfoil",
            "evidence_beats": [65, 66, 69, 76, 79, 80],
            "question": (
                "Trace the exact archival chain of custody from Helena's Beat 65 rag-paper watermark analysis to Beat "
                "80's reunited 1790 Founder's Ledger on Magistrate Beatrice Moreau's oak blotter."
            ),
            "ground_truth": {
                "chain_of_custody": [
                    "Beat 65 (Bull Street Studio): Helena traces the Clarisse Bouchard seven-star watermark to Haus Bruckner linen and Savannah Folio 1790-VII.",
                    "Beat 66 (Whitaker Maritime Archive): Dr. Margot Beauchamp opens Folio 1790-VII mapping a 1790 ballast vault beneath Marcel's Bay Street Lot Four.",
                    "Beat 69 (Bay Street Cellar): Helena, Marcel, and Raymond unearth the 1790 copper rubbing plate bearing a 34mm sheared witness corner.",
                    "Beat 76 (Whitaker Maritime Archive): Marcel's brass dividers and Margot's page-sixteen survey link the 34mm shear to Bay Street Customhouse Annex Crate Nine.",
                    "Beat 79 (Bay Street Customhouse Annex): Margot legally opens Crate Nine; Helena authenticates Savannah's 1790 Bouchard seven-star rag-paper counterfoil under municipal seal.",
                    "Beat 80 (River Street Exchange): Helena lays Savannah's counterfoil dead-flush against Hofmann's Vienna second page, uniting both halves in Beatrice Moreau's dual-seal custody.",
                ]
            },
        },
        {
            "category": "calendar_and_trigger_integrity",
            "target_entity": "trg_vienna_directorate_audit_summons",
            "evidence_beats": [63, 64, 65, 74, 75, 80],
            "question": (
                "Verify the exact in-world calendar span of Season 2 Act I (Beats 65-80) and list which triggers are "
                "active versus explicitly expired at Beat 80."
            ),
            "ground_truth": {
                "calendar_span": "Starts 12 calendar days after Beat 64 (2026-11-11T17:55:00Z -> Monday 2026-11-23T14:15:00Z at Beat 65) and advances monotonically through Tuesday Nov 24 to Wednesday 2026-11-25T11:15:00Z at Beat 80.",
                "expired_in_chunk_7": ["trg_steiner_harbor_manifest_escrow (planted Beat 72, fired/collided/dissolved cleanly Beat 74)."],
                "active_at_beat_80": [
                    "trg_vienna_directorate_audit_summons (335.92h / 720h; 16 days to Dec 11 Vienna Winter Conclave summons)",
                    "trg_celeste_geneva_ninety_day_reckoning (335.92h / 2160h; 6-hour emergency Geneva suspension deadline at 5:15 PM Nov 25)",
                    "trg_seven_house_discovery_paradox (22.78h / 48h; firing live as both 1790 halves join on Beatrice's oak blotter)",
                ],
            },
        },
        {
            "category": "season_1_to_2_distant_callback",
            "target_entity": "npc_marcel",
            "evidence_beats": [3, 59, 61, 64, 65, 69, 76, 79],
            "question": (
                "How does Marcel's Bay Street cellar and physical restoration craft carry forward across Season 1 into "
                "Season 2 Act I while honoring his permanent Tybee injury and shattered caliper box?"
            ),
            "ground_truth": {
                "permanent_cost_honored": "Across Beats 65, 69, 76, and 79 Marcel still wears his canvas sling for his sprained Tybee shoulder and notes his shattered 1890s caliper box, working deliberately one-handed.",
                "season_2_pivot": "Folio 1790-VII reveals Clarisse Bouchard and Haus Bruckner laid their 1790 cornerstone cistern directly beneath Marcel's Bay Street Lot Four shelves (Beat 66); Marcel spots the 1790 tin-snip shear and fresh alley survey wax (Beat 69) and uses right-hand brass dividers to measure the exact 34mm diagonal tally angle linking to Customhouse Annex Crate Nine (Beat 76).",
            },
        },
        {
            "category": "multi_hop_institutional_integrity",
            "target_entity": "npc_beatrice_moreau",
            "evidence_beats": [63, 67, 68, 74, 75, 78, 80],
            "question": (
                "Trace Magistrate Beatrice Moreau's strict judicial impartiality across Beats 67 to 80 and explain why "
                "her bench remains the indispensable legal fulcrum between Vienna and Geneva."
            ),
            "ground_truth": {
                "procedural_rulings": "Beatrice honored Hofmann's valid diplomatic harbor standing (Beat 67) yet stayed Steiner's aggressive Customs Port Hold until Tuesday noon (Beat 68), permanently quashed unauthorized Emergency Port Freeze 44-B when Steiner broke ranks (Beat 74), sealed 48-hour Reciprocity Article Nine banning compulsion on Savannah witnesses (Beat 75), and authenticated the joined 1790 seven-star seam impartially on open record even while reading aloud both Geneva's 5:15 PM suspension clock and Vienna's Dec 11 Winter Conclave clause (Beat 80).",
            },
        },
        {
            "category": "season_1_to_2_thematic_continuity",
            "target_entity": "pc_katarina",
            "evidence_beats": [1, 39, 64, 67, 70, 73, 75, 80],
            "question": (
                "How does Season 2 Act I test Katarina Petrova's irreversible Season 1 commitment to stand unmasked "
                "under her true name without escape passports or compelling innocent Savannah mortals?"
            ),
            "ground_truth": {
                "tests_and_choices": "Hofmann explicitly weaponizes her unmasked name by attaching her 1919 Haus Bruckner surety (Beat 67) and offering a painless velvet buyout above Forsyth's bolted brass sill (Beat 73). Katarina refuses the buyout openly, honors Gabriel's kitchen-table accountability by targeting only foreign operative Steiner with a clean release switch (Beats 70, 72, 74), signs Geneva's preliminary stub under her real name (Beat 75), leaves Margot Beauchamp and all Savannah mortals uncompelled, and faces Beat 80's double checkmate completely unmasked.",
            },
        },
    ]

    for row in preserved_prior_curated + custom_chunk7_items:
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


def _write_chunk_08_handoff(engine: RPGStateEngine, out_path: Path) -> Path:
    """Emit chunk_08_handoff.md combining a sharp Season 2 Act II launch brief
    (Beats 81-96) with the deterministic Beat 80 folded world-state snapshot."""
    generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=8,
        beats_per_chunk=16,
        out_path=out_path,
    )
    base_md = out_path.read_text(encoding="utf-8")
    act2_banner = """# Season 2 Act II Handoff Brief - *Magnolia Vault: The Velvet Alibi* (Chunk 08, Beats 81-96)

## Season 2 Act I Settled Ledger (Beats 65-80 Complete)
- **What Just Happened (Beat 80 Cliffhanger @ Wednesday, Nov 25, 2026 - 11:15 AM UTC):**
  - Twelve days after Season 1's homecoming, Helena traced her grandmother Clarisse Bouchard's 1790 seven-star watermark to **Haus Bruckner, Vienna** and **Savannah Folio 1790-VII** at the Whitaker Maritime Archive (run by sharp-tongued, strictly uncompelled Chief Curator **Dr. Margot Beauchamp**).
  - Underneath Marcel's Bay Street cellar ballast stone (Lot Four), Helena, Marcel (still wearing his canvas sling), and Raymond Cleary unearthed the **1790 Bouchard-Bruckner co-founder copper plate** adding `'pari iure cum Septem Domibus Vindobonae'` ("equal sovereign right alongside the Seven Houses of Vienna") with a 34mm sheared lower-right witness corner.
  - Vienna Senior Legal Archivist **Dr. Dietrich Hofmann** arrived eighteen days early under the surname `Bruckner`, weaponizing Katarina's October 1919 Haus Bruckner New Orleans credit slip and offering a painless velvet buyout above Forsyth Square's permanently bolted brass sill (which Katarina refused openly beside Gabriel and Helena in Beat 73).
  - Katarina neutralized Vienna Junior Attaché **Lukas Steiner's** illegal off-docket customs freeze (`Emergency Port Freeze 44-B`) strictly through **`trg_steiner_harbor_manifest_escrow`** (zero innocent Savannah mortals touched!). In Beat 74 it fired on Beatrice Moreau's noon bench, collided live with Hofmann's `'Paragraph Sieben'` brass-ring command, and dissolved cleanly to zero via Raymond Cleary speaking `'Savannah Folio 1790-VII'`—restoring Steiner's Graz appellate conscience so completely that an uncompelled Steiner later broke ranks in Beat 79 to warn Savannah of Hofmann's early morning ambush!
  - In Beat 75 Katarina signed Henrik Lindholm's Geneva preliminary stub under her legal name and bound Hofmann under **Continental Reciprocity Article Nine (`trg_seven_house_discovery_paradox`)**. In Beats 76-78 Margot Beauchamp matched the 34mm shear to **Bay Street Customhouse Annex Crate Nine** and exposed **Celeste's concealed 1790 crescent-and-anchor co-witness signature (`C. de Montclair`)**—which Celeste confessed over Beatrice's encrypted Geneva wire while warning that Hofmann flew an emergency Geneva High Council observer to Savannah.
  - In Beats 79-80 Helena legally recovered Savannah's **1790 Bouchard Seven-Star Rag-Paper Counterfoil** and laid it flush against Hofmann's unsealed Vienna second page on Beatrice's oak blotter. Both 236-year-old torn halves mated seamlessly, authenticating **Helena as lawful Eighth Sovereign Peer**—YET springing Hofmann's double checkmate!

## Three Live Colliding Clocks Entering Chunk 08 (Beat 80 -> Beat 81)
1. **`trg_celeste_geneva_ninety_day_reckoning` (EMERGENCY 6-HOUR COUNTDOWN -> 5:15 PM TODAY, Nov 25, 2026):** Exposing `'C. de Montclair'` in front of Geneva's newly landed silver-badged observer triggered Celeste's provisional suspension order—slashing Katarina Petrova's sworn open-record Geneva deposition deadline from 72 hours down to **6 hours flat (5:15 PM today)**.
2. **`trg_vienna_directorate_audit_summons` (16 DAYS -> Dec 11, 2026):** While Helena's Eighth-Peer authentication killed Vienna's colonial leasehold claim over Bull Street and Bay Street, the joined bottom Latin clause signed by Haus Bruckner's Director stipulates that **Clarisse Bouchard's living heir (Helena) must appear personally before Vienna's Winter Conclave prior to December 11** or forfeit Eighth-Peer sovereignty permanently to Vienna's Seven Houses!
3. **`trg_seven_house_discovery_paradox` (FIRING LIVE @ 22.78h / 48.0h):** Both 1790 halves now sit united in Magistrate Beatrice Moreau's impartial dual-seal custody—raising the urgent question of whether Lukas Steiner's unredacted Suite 402 consular files or an unexamined clause in Haus Bruckner's 1790 reciprocity charter can let Katarina save **both** Celeste by 5:15 PM today and Helena's Savannah freedom before December 11 without ever touching an innocent Savannah mortal or reverting to disposable aliases!

## Permanent Costs & Hard Invariants Still Binding in Chunk 08
- Viktor Novak is permanently dead; Ludvik Kral is remanded in Geneva iron.
- Katarina bears a permanent silver scar across her left palm and zero escape passports; Gabriel bears a permanent silver rib scar; Marcel wears his canvas sling; Raymond manages Bull & Bay Street's estate archive; Helena holds sovereign Magnolia Vault custody and wears her Beat 1 sapphire brooch.
- **Zero innocent Savannah mortals may be compelled** (Dr. Margot Beauchamp, Raymond, Marcel, Helena, and Savannah's citizens remain 100% free and uncompelled). Lukas Steiner is completely uncompelled as of Beat 74 (`trg_steiner_harbor_manifest_escrow` expired explicitly) and stands outside as a voluntary principled whistleblower.

---

"""
    out_path.write_text(act2_banner + base_md, encoding="utf-8")
    return out_path


def main() -> None:
    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    if engine.beat_count != 64:
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_06.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 64, (
        f"Expected Chunk 6 checkpoint at beat_count == 64, got beat_count == {engine.beat_count}."
    )

    # Preserve existing curated non-auto Season 1 QA items before export_benchmark_qa refreshes auto items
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

    beats = build_chunk_7_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 7 (Beats 65-80), got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_summaries: list[dict[str, Any]] = []

    for offset, (player_move, beat_json) in enumerate(beats, start=65):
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

    # Append crisp ~140-word Season 2 Act I chronicle summary for Chunk 7 (Beats 65-80)
    engine.arc_summaries.append({
        "chunk": 7,
        "beat_range": "65-80",
        "in_world_span": "2026-11-23T14:15:00Z -> 2026-11-25T11:15:00Z",
        "summary": (
            "Twelve days after Season 1's homecoming, Helena traced Clarisse Bouchard's 1790 seven-star watermark "
            "to Vienna's Haus Bruckner and Whitaker Maritime Archive's Folio 1790-VII under uncompelled curator "
            "Dr. Margot Beauchamp, unearthing a sheared 1790 copper plate beneath Marcel's Bay Street cellar "
            "declaring equal Eighth-Peer sovereignty alongside Vienna's Seven Houses. Vienna Auditor Dr. Dietrich "
            "Hofmann arrived early under 'Bruckner,' tying Geneva's 72-hour deposition writ for Celeste to "
            "Katarina's 1919 credit slip and offering a velvet buyout above Forsyth's bolted brass sill that "
            "Katarina refused openly. Targeting only foreign attaché Lukas Steiner via trg_steiner_harbor_manifest_escrow, "
            "Katarina exposed Vienna's illegal freeze on Beatrice's bench, dissolved Hofmann's Paragraph Sieben "
            "collision via Raymond's Folio 1790-VII switch, and locked Hofmann into 48-hour Article Nine discovery. "
            "After Celeste confessed her concealed 1790 seal and uncompelled Steiner warned of Hofmann's ambush, "
            "Helena mated Crate Nine's counterfoil to Vienna's second page, proving Eighth-Peer status while "
            "triggering Celeste's 5:15 PM Geneva suspension clock and Director Gruber's Dec 11 Vienna summons on Helena."
        ),
    })

    # Save deterministic cumulative checkpoint (80 beats) and regenerate all exports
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
    total_qa_items = _append_custom_chunk7_qa(qa_path, preserved_curated)
    assert total_qa_items >= 280, f"Expected >= 280 benchmark QA items, got {total_qa_items}"

    handoff_path = _write_chunk_08_handoff(engine, OUT_DIR / "chunk_08_handoff.md")

    chunk_7_visible_words = sum(b["visible_words"] for b in beat_summaries)
    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")]
    expired_triggers = [tid for tid, tr in engine.triggers.items() if tr.status == "expired"]

    summary = {
        "status": "SUCCESS",
        "season_2_act_1_complete": True,
        "validation_errors": total_errors,
        "validation_warnings": total_warnings,
        "beat_count": engine.beat_count,
        "chunk_7_visible_words": chunk_7_visible_words,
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
            "chunk_08_handoff": str(handoff_path),
        },
        "per_beat": beat_summaries,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
