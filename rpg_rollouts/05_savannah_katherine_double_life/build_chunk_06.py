#!/usr/bin/env python3
"""Build, validate, fold, and export Chunk 6 — Season 1 Finale (Beats 53-64) of:
Magnolia Vault: The Velvet Alibi (05_savannah_katherine_double_life).

Resumes deterministically from the verified Chunk 5 checkpoint (beat_count == 52) via
RPGStateEngine.load_checkpoint(OUT_DIR) (auto-rebuilding via build_chunk_05.py if
beat_count != 52 for 100% reproducibility), validates every beat with 0 errors and 0
warnings, saves cumulative world_state.json and beats.jsonl (64 beats), and exports
FULL_SCREENPLAY.fountain, benchmark_qa.jsonl (225+ full-season Beat 1->64 multi-hop,
trigger-collision, state-change, and finale resolution QA items), and chunk_07_handoff.md
(Season 2 Launchpad handoff brief).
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


def _build_beats_53_to_56() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 53-56 (Midnight non-digital wax proof, Thunderbolt pre-dawn crossing,
    Wardroom Steward Horak trigger planting, and Arch-Prefect Kral stepping ashore)."""

    # =========================================================================
    # BEAT 53: Forsyth Square Parlor - The Mechanical Proof and the 1714 Witness
    # =========================================================================
    move_53 = (
        "Thirty-three minutes later at 12:15 AM Tuesday, I lay my recovered 1712 counter-alibi medallion flat "
        "beside Helena's infrared tablet on the mahogany parlor table and press Magistrate Beatrice Moreau directly "
        "on what procedural ambush Arch-Prefect Ludvik Kral will throw against digital conservation scans at dawn. "
        "Turning next to Marcel with quiet respect for his Bay Street workshop and to Celeste across the candles, "
        "I ask Marcel whether antique physical tooling can prove that reverse bevel scar without a single battery "
        "or lens, and ask Celeste straight what witness memory she is holding back from Prague's 1714 archive."
    )

    beat_53_script = (
        "INT. FORSYTH SQUARE TOWNHOUSE PARLOR - NIGHT (TUESDAY, 12:15 AM)\n\n"
        "Rain drums steady across shuttered glass as Beatrice Moreau taps Helena's glowing white tablet with one "
        "knuckle, her black wool coat still damp from the porch. "
        + sc(
            "M",
            "person_or_agent",
            "npc_beatrice_moreau",
            25,
            {
                "emotional": "grim_iron_resolve -> razor_procedural_urgency",
                "knowledge_gained": "kral_will_ban_digital_optics_under_rule_four_requiring_physical_wax_cast_and_eyewitness",
            },
            "Beatrice warned that Arch-Prefect Kral will ban digital infrared screens under High Seat Rule Four",
        )
        + "\n\nBEATRICE\n"
        "You asked the exact right question, Katarina. Under High Seat Evidence Rule Four, Arch-Prefect Kral "
        "can bar every battery-powered screen and digital camera from consecrated Tybee stone as manipulated "
        "mortal optics. If Miss Helena walks onto that dock waving a glowing tablet at six o'clock, Ludvik "
        "will have his clerks toss it into the marsh and call the execution vote inside four minutes.\n"
        "To force a neutral quorum audit before dawn breaks, we need physical non-electronic proof a sitting "
        "assessor can measure with an iron loupe, backed by one Old-World eyewitness willing to swear blood-oath.\n\n"
        "Marcel sets a battered brass-cornered mahogany box straight onto the parlor rug beside Helena's chair.\n\n"
        "MARCEL\n"
        "Keep your batteries in your pocket, Magistrate. Inside this box sit my grandfather's 1890s brass "
        "micrometer calipers and jeweler's cold casting wax from my Bay Street vault. Give Helena and me "
        "ninety minutes under her raking lamp and we will pull a razor-sharp cold-wax negative off that reverse "
        "bevel down to a hundredth of a millimeter. Even a six-hundred-year-old fossil can read solid wax "
        "under a kerosene flame.\n\n"
        "Celeste arches one dark brow across the candles, flicking a speck of wax off her cashmere cuff.\n\n"
        "CELESTE\n"
        "Adorable little Savannah craft project, Marcel, truly. Do you plan to hand Arch-Prefect Kral a "
        "candlestick and hope he applauds?\n\n"
        "HELENA\n"
        "Easy, Celeste. My adorable craft project just cracked a three-hundred-year-old murder ledger while "
        "Geneva's senior envoys drank Bordeaux and missed the chisel scar right under their noses. Marcel's "
        "cold wax holds the exact depth of Viktor Novak's chipped right tower. Now stop sneering and answer "
        "Katarina's question about Prague.\n\n"
        "Celeste holds Helena's glare one cool second, then lowers her chin toward Beatrice's black casket. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            50,
            {
                "emotional": "razor_predatory_focus -> cold_vindictive_certainty",
                "knowledge_gained": "disclosed_1714_hradcany_exchequer_vault_memory_linking_kral_and_assessor_henrik_lindholm",
            },
            "Celeste revealed she witnessed Kral and Senior Assessor Henrik Lindholm seal the chipped mint chisel in 1714 Hradcany",
        )
        + "\n\nCELESTE\n"
        "April 1714, Hradcany Exchequer Vault Three. I watched Ludvik Kral lock that exact chipped twin-tower "
        "minting chisel into iron storage beside Geneva's Senior Assessor Henrik Lindholm. If Lindholm sits on "
        "La Couronne's neutral quorum tonight, I will cut my own palm over your iron bowl and put 1714 on "
        "open record myself.\n\n"
        "RAYMOND\n"
        "Then let me earn my keep on the water, Miss Katarina. My cousin runs an electric marsh skiff out of "
        "Thunderbolt Wharf with zero diesel rattle. By three-forty we can slip Helena, Marcel, and Mister "
        "Gabriel straight beneath Tybee Lazaretto's quarantine pilings while you and Madame Celeste walk down "
        "the front dock in plain sight."
    )

    beat_53 = {
        "turn_metadata": {
            "beat_id": 53,
            "scene_title": "The Mechanical Proof and the 1714 Witness",
            "location_id": "forsyth_parlor",
            "in_world_timestamp": "2026-11-10T00:15:00Z",
            "in_world_day_label": "Tuesday, Nov 10, 2026 - 12:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "33 minutes",
            "calendar_check": "Advances monotonically +33 minutes across midnight from Beat 52 (2026-11-09T23:42:00Z -> 2026-11-10T00:15:00Z, Tuesday Nov 10, 2026); 5h 45m remaining until 6:00 AM Dawn Grand Conclave.",
            "why_cut_here": "Cuts the instant the coalition converts Helena's digital infrared discovery into an admissible non-digital cold-wax weapon, locks Celeste's 1714 Hradcany blood-oath naming Senior Assessor Henrik Lindholm, and commits Raymond's silent Thunderbolt Wharf marsh crossing.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants admissible non-digital physical proof from Marcel and Helena plus Celeste's concealed 1714 witness name before dawn; Beatrice wants High Seat Rule Four satisfied so Kral cannot summarily execute them.",
                    "what_if_they_fail": "Kral disqualifies Helena's infrared tablet at 6:00 AM sharp and votes instant blood-forfeit.",
                    "why_now": "Five hours and forty-five minutes remain until sunrise at Tybee Lazaretto Dock.",
                },
                "value_charge_flip": "evidence_admissibility: vulnerable_digital_scan -> ironclad_physical_wax_cast_plus_1714_eyewitness",
                "active_opposition_and_clock": "trg_kral_dawn_grand_conclave (0.55h / 6.3h, deadline Tuesday 06:00 UTC); Kral's High Seat Rule Four procedural trap.",
                "someone_behaves_badly": "Celeste sneers aristocratically at Marcel's antique wax box as a 'craft project', prompting Helena to cut her down bluntly across the parlor table.",
            },
            "core_problem": "IS: Helena's digital infrared scan will be thrown out under High Seat Rule Four; SHOULD: Craft, physical provenance, and an immortal witness willing to bleed for truth must fuse before 3:40 AM.",
            "pressure_and_dilemma": "Splitting the party puts mortals Helena, Marcel, and Raymond on a dark marsh boat beneath an armed Prague ship, yet keeping them on the open dock exposes the evidence case to Novak before quorum opens.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_kral_dawn_grand_conclave",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_celeste", "npc_beatrice_moreau"],
                    "interaction_or_collision": "0.55h / 6.3h elapsed (5h 45m to Tuesday 06:00 UTC). Coalition builds the non-digital evidentiary key required to trigger Exception 1 (collapsing Prague's prosecution before a neutral quorum).",
                }
            ],
            "who_knows_what": {
                "npc_beatrice_moreau": {
                    "knows": [
                        "Marcel and Helena can cast a physical cold-wax negative measured by 1890s brass micrometer calipers",
                        "Celeste witnessed Kral and Senior Assessor Henrik Lindholm seal the chipped minting chisel in 1714 Hradcany Vault Three",
                    ],
                    "falsely_believes": ["Confirming Henrik Lindholm on the quorum panel guarantees an orderly dawn hearing"],
                    "hides": ["Quiet worry over how many Prague blades Kral hid below deck on La Couronne"],
                    "must_not_know": ["Viktor Novak is already relocating Owen Gallagher and Arthur Pendelton into the locked forward chart cabin"],
                },
                "npc_helena": {
                    "knows": [
                        "High Seat Rule Four bans digital screens on Tybee stone",
                        "Marcel's cold jeweler's wax and micrometer calipers can physically prove the chipped right tower scar",
                        "Celeste will swear blood-oath naming 1714 Hradcany and Henrik Lindholm",
                    ],
                    "falsely_believes": ["Once Lindholm verifies the cold wax under kerosene light, Kral will be forced to surrender Owen and Arthur"],
                    "hides": ["Quiet satisfaction shutting down Celeste's snobbery cleanly in front of Marcel"],
                    "must_not_know": ["Kral plans to break quorum law with steel the moment Lindholm turns"],
                },
                "npc_celeste": {
                    "knows": [
                        "Senior Assessor Henrik Lindholm co-signed the 1714 Hradcany chisel inventory with Ludvik Kral",
                        "She must cut her palm under blood-oath to force Lindholm to inspect Marcel's cold wax",
                    ],
                    "falsely_believes": ["Exposing Kral cleanly will force Geneva to restore her Envoy rank immediately without penalty"],
                    "hides": ["Wary respect for Helena's spine after the restorer dressed her down without flinching"],
                    "must_not_know": ["Geneva's moderate bench already opened a 90-day audit dossier on her Savannah warrant breach"],
                },
                "npc_marcel": {
                    "knows": [
                        "His 1890s brass calipers and jeweler's cold wax will survive Rule Four scrutiny",
                        "Raymond's cousin has a silent electric marsh skiff out of Thunderbolt Wharf",
                    ],
                    "falsely_believes": ["His caliper box will come home from Tybee intact once the hearing ends"],
                    "hides": ["Fierce Bay Street pride hearing Helena defend his craft straight in Celeste's face"],
                    "must_not_know": ["Twelve armed Prague blades wait below La Couronne's deck"],
                },
                "npc_raymond_cleary": {
                    "knows": [
                        "The Thunderbolt electric skiff can approach Tybee Lazaretto pilings silently by 3:40 AM",
                        "Owen Gallagher and Arthur Pendelton need safe extraction from the dock",
                    ],
                    "falsely_believes": ["Piloting the marsh skiff keeps him safely beneath the main stone quay out of blade reach"],
                    "hides": ["Quiet steady pride stepping up as a full partner after Friday's fear"],
                    "must_not_know": ["Novak plans to cast off La Couronne's hawser at 6:05 AM with Owen and Arthur locked inside"],
                },
            },
            "cause_and_effect": "Beatrice warns that Kral will bar Helena's digital tablet under Rule Four -> Because Marcel pairs his 1890s brass calipers and cold wax with Celeste's 1714 Hradcany witness memory naming Henrik Lindholm -> The coalition forges an admissible physical kill-shot and splits for a 3:40 AM Thunderbolt marsh approach.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Praise Marcel humbly as a newfound teammate.",
                    "original_chosen_reaction": "Mock Marcel's wax kit with silk-gloved condescension before conceding Helena's point and dropping the devastating 1714 Hradcany witness bomb.",
                    "new_light_reframe": "Preserves Celeste's razor 420-year-old aristocratic friction while proving she respects real steel when Helena pushes back.",
                    "voice_fingerprint_check": "Dry, acid-edged Geneva envoy cadence.",
                },
                {
                    "character_id": "npc_marcel",
                    "obvious_cliche_reaction": "Act intimidated by Old-World tribunal law.",
                    "original_chosen_reaction": "Drop his grandfather's 1890s mahogany caliper box straight onto the rug and solve an immortal legal trap with pure Bay Street workshop craft.",
                    "new_light_reframe": "Centers genuine mortal mastery over supernatural arrogance.",
                    "voice_fingerprint_check": "Grounded, unsentimental Savannah antique restorer pragmatism.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching free mortals and a bitter immortal rival solve an impossible problem side by side without a single compelled word steadies her deeper than any scheme ever did.",
                    "whole_life_pressure": "Five hours and forty-five minutes until Tuesday dawn; Beatrice leaves for La Couronne's quorum check within the hour.",
                    "sensory_perceptions": {
                        "sight": "Marcel's worn brass-cornered mahogany box resting beside Helena's gleaming sapphire brooch and Beatrice's black-ribboned casket.",
                        "hearing": "Rain steady on Forsyth Square glass and the soft click of Celeste's cufflink.",
                        "touch_and_kinesthetics": "Cool milled rim of the 1712 medallion resting solid against her fingertips.",
                        "smell": "Beeswax, cedar, vervain steam, and damp wool.",
                        "taste": "Clean midnight air.",
                    },
                    "triggered_memories": ["Standing alone in 1986 Charleston burning paper ledgers by herself compared to this table of uncompelled craft."],
                    "emotions": {
                        "surface_emotion": "composed_tactical_clarity",
                        "hidden_underlying_emotion": "fierce_quiet_gratitude_watching_helena_and_marcel_own_the_room",
                    },
                    "needs": ["Give Helena and Marcel ninety clean minutes to cast the wax negative", "Meet Beatrice's harbor report at Thunderbolt Wharf at 3:40 AM"],
                    "intentions": "Await player move to advance to the 3:40 AM Thunderbolt Wharf rendezvous.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Judicial integrity burns crisp knowing Henrik Lindholm might sit beside Kral.",
                    "whole_life_pressure": "Must cross to Tybee before 2:00 AM to certify the quorum roster and inspect La Couronne's mooring papers.",
                    "sensory_perceptions": {
                        "sight": "Marcel's 1890s brass micrometer gleaming dull gold in the candlelight.",
                        "hearing": "Celeste naming April 1714 Hradcany Vault Three without blinking.",
                        "touch_and_kinesthetics": "Cold iron clasp of her conclave casket under her gloved fingers.",
                        "smell": "Wet wool and vervain.",
                        "taste": "Salt damp.",
                    },
                    "triggered_memories": ["Sitting beside Henrik Lindholm in Stockholm in 1952 when he refused to rubber-stamp a Prague seizure warrant."],
                    "emotions": {
                        "surface_emotion": "austere_judicial_focus",
                        "hidden_underlying_emotion": "sharp_steel_hope_that_lindholm_gives_savannah_a_real_trial",
                    },
                    "needs": ["Verify the three quorum seats aboard La Couronne", "Report back to Thunderbolt Wharf before 4:00 AM"],
                    "intentions": "Depart immediately for Tybee Wharf under judicial seal and check on Owen and Arthur's quarters.",
                    "internal_monologue": "Cold wax, brass micrometer calipers, and Henrik Lindholm on the panel. Ludvik Kral thinks he sailed into a sleepy colonial port; he is about to meet real law.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Protective loyalty toward Marcel and Arthur sharpens her craftsman's focus.",
                    "whole_life_pressure": "Needs steady hands and zero coffee shakes while pulling a clean cold-wax impression under her raking lamp.",
                    "sensory_perceptions": {
                        "sight": "Celeste finally dropping her aristocratic sneer and meeting her eyes straight.",
                        "hearing": "Marcel unlocking the small brass latches on his grandfather's box.",
                        "touch_and_kinesthetics": "Warm porcelain mug of bitter vervain steady between her palms.",
                        "smell": "Jeweler's rosin wax and chamomile-vervain tea.",
                        "taste": "Bitter herb.",
                    },
                    "triggered_memories": ["Pulling a plaster relief off a fire-scarred 1820s frame during her Savannah restoration apprenticeship."],
                    "emotions": {
                        "surface_emotion": "crisp_fearless_command",
                        "hidden_underlying_emotion": "cold_fury_at_novak_cuffing_arthur_pendelton_on_tybee_dock",
                    },
                    "needs": ["Cast two clean wax negatives of the 1712 reverse scar before 3:00 AM", "Keep Marcel's box dry on the marsh skiff"],
                    "intentions": "Move straight to the side table with Marcel's lamp and calipers the second Beatrice leaves.",
                    "internal_monologue": "Ninety minutes for two clean wax pulls. Let Kral ban every screen in Georgia; he cannot argue with solid wax and a hundredth-millimeter brass gauge.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries of bruised pride convert straight into surgical vengeance against Kral.",
                    "whole_life_pressure": "Stitches along her collarbone ache steadily under cashmere in the wet night air.",
                    "sensory_perceptions": {
                        "sight": "Helena standing eye to eye with a four-hundred-year-old envoy without blinking.",
                        "hearing": "Rain steady across Forsyth Square oaks.",
                        "touch_and_kinesthetics": "Smooth silk edge over her missing signet pinholes.",
                        "smell": "French iris and warm candle wax.",
                        "taste": "Copper.",
                    },
                    "triggered_memories": ["Watching Ludvik Kral lock the chipped twin-tower die in Hradcany Vault Three while Henrik Lindholm signed the slate."],
                    "emotions": {
                        "surface_emotion": "iced_haughty_composure",
                        "hidden_underlying_emotion": "grim_reluctant_respect_for_helenas_spine",
                    },
                    "needs": ["Verify Henrik Lindholm is on the Tybee panel", "Take her Geneva signet back off Novak's body"],
                    "intentions": "Check her rapier edge while Helena casts the wax, then walk openly beside Katarina onto Tybee stone.",
                    "internal_monologue": "The mortal restorer actually scolded me across a parlor table and I did not even snap her wrist. Savannah is ruining my manners, yet her wax trick will gut Ludvik Kral cleanly.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_viktor_novak",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unease over Katarina's relentless fight for the 1712 medallion drives him to tighten his hostage lock.",
                    "whole_life_pressure": "Silver cheek wound still stings fiercely in the salt wind off Tybee Bar.",
                    "sensory_perceptions": {
                        "sight": "Owen Gallagher and Arthur Pendelton sitting grimly inside La Couronne's locked forward chart cabin.",
                        "hearing": "Quartermaster Jiri Horak bolting the heavy oak cabin latch from outside.",
                        "touch_and_kinesthetics": "Celeste's stolen gold Geneva signet cool inside his gloved palm.",
                        "smell": "Diesel, brine, and old oak.",
                        "taste": "Salt mist.",
                    },
                    "triggered_memories": ["Hiding forged cargo manifests below deck during a 1922 Baltic port inspection."],
                    "emotions": {
                        "surface_emotion": "glacial_efficiency",
                        "hidden_underlying_emotion": "prickling_alertness_planning_an_escape_lever_at_six_oh_five",
                    },
                    "needs": ["Ensure Horak keeps Owen and Arthur locked ready to cast off at 6:05 AM if the quorum stalls"],
                    "intentions": "Brief Jiri Horak privately that showing Celeste's gold Geneva signet overrides every port protocol.",
                    "internal_monologue": "If Beatrice stalls the gavel at six o'clock, Horak cuts the hawser at six-oh-five with both mortal court officers locked forward. Let Katarina explain two vanished lawyers to Savannah.",
                    "offscreen_activity": "Aboard La Couronne at Tybee Lazaretto Dock, Viktor Novak shifts Owen Gallagher and Arthur Pendelton into the locked forward chart cabin under Prague Quartermaster Jiri Horak with secret cast-off orders for 6:05 AM.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_53_script},
        "player_handoff": {
            "active_dilemma": "Marcel and Helena are casting non-digital cold-wax negatives of the 1712 reverse scar while Beatrice heads ahead to certify whether Senior Assessor Henrik Lindholm sits on La Couronne's dawn quorum.",
            "prompt": "Advancing three hours and twenty-five minutes to Tuesday 3:40 AM at fog-shrouded Thunderbolt Wharf to receive Beatrice's harbor report and launch both boats toward Tybee Lazaretto Dock, how do you assign your coalition against Kral's hidden trap?",
        },
    }

    # =========================================================================
    # BEAT 54: Thunderbolt Wharf - Two Boats in the Salt Marsh (TIME-SKIP #1)
    # =========================================================================
    move_54 = (
        "Advance three hours and twenty-five minutes to Tuesday pre-dawn at 3:40 AM on fog-thick Thunderbolt Wharf, "
        "where Helena secures the finished cold-wax cast beside Marcel's 1890s brass calipers inside a waterproofed "
        "canvas satchel and Raymond's silent electric marsh skiff rocks gently beneath the pilings. Meeting Magistrate "
        "Beatrice Moreau as she steps off her harbor launch fresh from certifying La Couronne's quorum roster, I "
        "listen closely to the exact seating of the panel and where Viktor Novak moved Owen Gallagher and Arthur "
        "Pendelton so we can divide our two boats before five o'clock."
    )

    beat_54_script = (
        "EXT. THUNDERBOLT WHARF - PRE-DAWN (TUESDAY, 3:40 AM)\n\n"
        "Thick salt fog wraps cypress pilings as Helena buckles a waterproofed canvas satchel holding the new "
        "cold-wax cast and Marcel's mahogany caliper box. Beatrice Moreau steps swiftly off her mooring launch "
        "beside Gabriel, Celeste, Marcel, and Raymond Cleary. "
        + sc(
            "W",
            "location",
            "thunderbolt_wharf",
            50,
            {
                "atmosphere": "fog_wrapped_pre_dawn_staging_ground",
                "access_security": "silent_marsh_skiff_and_tribunal_launch_ready",
            },
            "The coalition assembled at fog-shrouded Thunderbolt Wharf two hours and twenty minutes before dawn",
        )
        + sc(
            "W",
            "object",
            "obj_1712_wax_cast",
            75,
            {
                "spatial_location": "helena_waterproof_canvas_satchel",
                "physical_condition": "sharp_non_digital_cold_wax_negative_matching_1790_chipped_tower_and_kral_mark",
                "ownership_possession": "cast_by_helena_and_marcel_ready_for_quorum_calipers",
            },
            "Helena and Marcel completed a razor-sharp non-digital cold-wax negative of the 1712 reverse forgery scar",
        )
        + "\n\nBEATRICE\n"
        "Two hours and twenty minutes to sunrise, Katarina, and the news cuts clean both ways. Senior Assessor "
        "Henrik Lindholm is seated on the neutral High Conclave chair aboard La Couronne, which gives us one "
        "incorruptible jurist who cannot be bullied. The bad news is Ludvik Kral stacked the other two seats "
        "with Prague loyalists and stowed twelve armed High Seat blades below the main hatch.\n"
        "Worse still, Viktor Novak just moved Registrar Owen Gallagher and Attorney Arthur Pendelton out of "
        "the open wardroom into the locked forward chart cabin under Prague Quartermaster Jiri Horak. Their "
        "deckhand let slip to my pilot that Novak ordered the bow hawser ready to cut at six-oh-five sharp if "
        "anything slows Kral's gavel.\n\n"
        "GABRIEL\n"
        "So even if we shatter Kral's 1712 forgery on open record at six o'clock, Novak sails Owen and Arthur "
        "past the three-mile bar five minutes later while twelve Prague blades pin us on the quay. Clean "
        "division of labor then. You and Celeste walk straight down Tybee Lazaretto Dock on Beatrice's "
        "official skiff at five-ten and invoke Conclave Article Four to force Novak to show both hostages alive "
        "on the gangplank.\n\n"
        "RAYMOND\n"
        "While my electric skiff slips Mister Gabriel, Miss Helena, and Marcel quietly under the rotting "
        "Lazaretto quarantine pilings fifteen yards astern. Zero engine noise, fog hiding our gunwale, and "
        "my grappling pole reaches La Couronne's stern ladder if steel starts flying.\n\n"
        "HELENA\n"
        "Do not leave me stuck under the pilings once the hearing starts, Gabriel. Beatrice already signed my "
        "1790 Custodian appearance pass. The second Kral bans digital screens, Marcel and I walk straight up "
        "those stone stairs in broad legal daylight carrying solid wax and brass calipers.\n\n"
        "CELESTE\n"
        "Lovely, every hero has a cue. One minor question before we board, Katarina. If Prague's quartermaster "
        "Jiri Horak holds the only brass key to Owen and Arthur's forward cabin, how exactly do you plan to "
        "keep him from sailing your two Savannah gentlemen into international waters at six-oh-five? And do "
        "try not to blush in front of your restorer when you answer."
    )

    beat_54 = {
        "turn_metadata": {
            "beat_id": 54,
            "scene_title": "Two Boats in the Salt Marsh",
            "location_id": "thunderbolt_wharf",
            "in_world_timestamp": "2026-11-10T03:40:00Z",
            "in_world_day_label": "Tuesday, Nov 10, 2026 - 3:40 AM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 25 minutes",
            "calendar_check": "Advances monotonically +3h 25m from Beat 53 (00:15 -> 03:40 UTC, Tuesday Nov 10, 2026); 2h 20m remaining until Tuesday 6:00 AM Dawn Grand Conclave.",
            "why_cut_here": "Cuts on Celeste's razor-edged challenge exposing the central moral and tactical crucible of the finale: Novak's 6:05 AM hostage cast-off trap under Quartermaster Jiri Horak.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel want to free Owen and Arthur while exposing Kral's forgery; Novak rigged a 6:05 AM cast-off insurance policy under Quartermaster Jiri Horak.",
                    "what_if_they_fail": "Even a legal victory on Tybee stone ends with Owen Gallagher and Arthur Pendelton abducted past the three-mile bar forever.",
                    "why_now": "Two hours and twenty minutes remain until sunrise and the boats must cast off immediately to beat the outgoing tide.",
                },
                "value_charge_flip": "tactical_readiness: evidence_ready -> hostage_extraction_sabotaged_by_605_cast_off_order",
                "active_opposition_and_clock": "trg_kral_dawn_grand_conclave (3.97h / 6.3h, 2h 20m remaining); twelve Prague blades and Jiri Horak's locked forward chart cabin.",
                "someone_behaves_badly": "Celeste needles Katarina right in front of Helena about whether Katarina will reach back for compulsion on Prague's quartermaster to keep Owen and Arthur off the open sea.",
            },
            "core_problem": "IS: Winning the legal quorum at 6:00 AM does not stop Novak's quartermaster Jiri Horak from sailing Owen and Arthur away at 6:05 AM; SHOULD: Katarina must neutralize Prague's armed jailer without breaking her pledge to innocent Savannah mortals.",
            "pressure_and_dilemma": "Touching Horak risks looking like the old predatory Katarina in front of Gabriel and Helena; refusing to neutralize Horak risks losing Owen Gallagher and Arthur Pendelton to Prague's hull forever.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_kral_dawn_grand_conclave",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_celeste", "npc_beatrice_moreau"],
                    "interaction_or_collision": "3.97h / 6.3h elapsed (2h 20m to Tuesday 06:00 UTC). Henrik Lindholm confirmed on neutral quorum seat, yet Kral concealed twelve blades and Novak rigged a 6:05 AM hostage departure.",
                }
            ],
            "who_knows_what": {
                "npc_beatrice_moreau": {
                    "knows": [
                        "Senior Assessor Henrik Lindholm sits on the neutral chair while two seats belong to Prague loyalists",
                        "Twelve Prague blades sit below deck and Jiri Horak holds Owen and Arthur in the locked forward chart cabin ready to sail at 6:05 AM",
                    ],
                    "falsely_believes": ["Invoking Conclave Article Four at 5:10 AM will merely confirm Owen and Arthur's safety on record"],
                    "hides": ["Grim alarm realizing Kral expects blood on Tybee stone before 6:10 AM"],
                    "must_not_know": ["Katarina intends to use the 5:10 AM Article Four prisoner check to plant one surgical trigger strictly on Prague jailer Jiri Horak"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Helena and Marcel completed the cold-wax cast inside the waterproof satchel",
                        "Raymond's electric skiff will slip him, Helena, and Marcel beneath Tybee Lazaretto's pilings before dawn",
                    ],
                    "falsely_believes": ["A quick physical ambush from the stern ladder might suffice to free Owen and Arthur if fighting breaks out"],
                    "hides": ["Sharp tension hearing Celeste needle Katarina about reaching back for old habits"],
                    "must_not_know": ["Katarina will plant a clean, self-dissolving conditional rule on Jiri Horak with Owen's own archive seal as its release switch"],
                },
                "npc_helena": {
                    "knows": [
                        "She holds Beatrice's signed 1790 Custodian appearance pass and the physical cold-wax negative",
                        "Owen and Arthur are locked in the forward chart cabin under Jiri Horak",
                    ],
                    "falsely_believes": ["Katarina might stay completely off compulsion even against Kral's ship crew"],
                    "hides": ["Tight protective resolve checking her brass satchel buckle twice in the fog"],
                    "must_not_know": ["Viktor Novak gave Jiri Horak Celeste's stolen gold signet as an emergency override token"],
                },
                "npc_celeste": {
                    "knows": [
                        "Henrik Lindholm is on the panel and Jiri Horak controls the forward cabin keys",
                        "Katarina and she will walk onto Tybee Dock together at 5:10 AM under Beatrice's Article Four inspection",
                    ],
                    "falsely_believes": ["Katarina will inevitably bend Prague's quartermaster to keep the hostages on land"],
                    "hides": ["Dark amusement testing whether Katarina's newfound Savannah conscience survives real war"],
                    "must_not_know": ["Novak plans to wave her stolen gold signet right in Horak's face to override any boarding halt"],
                },
            },
            "cause_and_effect": "Beatrice reports Henrik Lindholm is seated yet twelve Prague blades wait below deck and Quartermaster Jiri Horak has orders to sail Owen and Arthur away at 6:05 AM -> Because the coalition splits into Beatrice's open tribunal skiff and Raymond's silent marsh launch -> Katarina prepares to invoke Article Four at 5:10 AM to confront Novak and Horak face to face.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Agree smoothly with Gabriel's split-boat plan.",
                    "original_chosen_reaction": "Spot the exact logistical flaw in the 6:05 AM hostage escape and deliberately needle Katarina in front of Helena about compelling Prague's jailer.",
                    "new_light_reframe": "Brings the Beat 51 thematic dilemma ('can you beat an empire without reaching back for the woman you used to be?') sharply onto the dock.",
                    "voice_fingerprint_check": "Wicked, observant, zero-illusion aristocratic wit.",
                },
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Agree to hide safely under the pier.",
                    "original_chosen_reaction": "Flatly reject staying hidden, citing her signed 1790 Custodian pass and insisting on walking up the stone stairs into daylight with the wax cast.",
                    "new_light_reframe": "Affirms Helena's agency and Magnolia Vault sovereignty before the climax even begins.",
                    "voice_fingerprint_check": "Steady, brisk, practical Savannah backbone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Celeste's barb hits an exact nerve: Prague's armed jailer is not an innocent Savannah citizen, yet every line she draws tonight defines who she becomes after dawn.",
                    "whole_life_pressure": "Two hours and twenty minutes until sunrise; both boats must push off Thunderbolt Wharf immediately.",
                    "sensory_perceptions": {
                        "sight": "Pale wharf lantern halos diffusing through thick salt fog over two rocking dark hulls.",
                        "hearing": "Soft slap of outgoing tide against cypress pilings.",
                        "touch_and_kinesthetics": "Chilled wool cuff damp with mist and the recovered 1712 medallion solid inside her coat pocket.",
                        "smell": "Salt marsh mud, wet cedar, and cold ocean air.",
                        "taste": "Brine.",
                    },
                    "triggered_memories": ["Promising Helena in Factors Walk that not a single innocent Savannah citizen would ever be touched again."],
                    "emotions": {
                        "surface_emotion": "ice_steady_command",
                        "hidden_underlying_emotion": "sharp_deliberate_precision_weighing_a_self_dissolving_rule_on_pragues_jailer",
                    },
                    "needs": ["Get onto Tybee Lazaretto Dock by 5:10 AM under Article Four", "Inspect Owen and Arthur on the gangplank and neutralize Jiri Horak's 6:05 AM cast-off order cleanly"],
                    "intentions": "Await player move to advance to 5:10 AM at Tybee Lazaretto Dock.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Protective vigilance stays rock-steady while watching Katarina handle Celeste's taunt.",
                    "whole_life_pressure": "Tide turns hard toward the bar after 4:30 AM; Raymond's skiff needs forty minutes to tuck safely beneath Tybee pilings.",
                    "sensory_perceptions": {
                        "sight": "Two clean blades wrapped in oiled canvas inside Raymond's forward locker.",
                        "hearing": "Raymond testing the silent electric trolling motor once beneath the stern.",
                        "touch_and_kinesthetics": "Faint silver line from Novak's Monday night slash pulling tight across his shoulder in the cold mist.",
                        "smell": "Marsh grass, wet pine, and salt.",
                        "taste": "Cold fog.",
                    },
                    "triggered_memories": ["Standing on Tybee's chalk dock Sunday noon offering his immortal blood-surety for Katarina."],
                    "emotions": {
                        "surface_emotion": "calm_tactical_steadiness",
                        "hidden_underlying_emotion": "quiet_unshakeable_trust_that_katarina_will_keep_her_word_to_savannah",
                    },
                    "needs": ["Get Helena, Marcel, and the cold-wax satchel safely beneath the Lazaretto pilings", "Watch the gangplank rail closely at six bells"],
                    "intentions": "Board Raymond's silent marsh skiff right behind Helena and Marcel.",
                    "internal_monologue": "Celeste loves poking old bruises. Let her talk. Katarina knows the difference between a Savannah clerk and an armed Prague jailer locking two lawyers in a hold.",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Steely procedural discipline braces for open combat on consecrated stone.",
                    "whole_life_pressure": "Must signal Savannah Port Authority's outer patrol cutter to hold at the three-mile channel buoy in case Prague breaks quarantine.",
                    "sensory_perceptions": {
                        "sight": "A red-capped brass maritime flare tucked inside her coat pocket.",
                        "hearing": "Distant foghorn moaning off Tybee Light.",
                        "touch_and_kinesthetics": "Cold wet deck rail beneath her gloved left hand.",
                        "smell": "Diesel exhaust from her tribunal launch and wet rope.",
                        "taste": "Salt air.",
                    },
                    "triggered_memories": ["Reading the Savannah Port Quarantine Accord of 1790 before she took the bench."],
                    "emotions": {
                        "surface_emotion": "iron_magisterial_poise",
                        "hidden_underlying_emotion": "cold_readiness_to_call_port_cutters_if_kral_draws_steel_on_her_quorum",
                    },
                    "needs": ["Deliver Katarina and Celeste to Tybee Dock by 5:10 AM sharp", "Enforce Article Four hostage inspection before Kral takes the chair"],
                    "intentions": "Wave Katarina and Celeste onto her official launch the second Raymond's skiff clears the fog.",
                    "internal_monologue": "Twelve blades below deck and a cast-off order at six-oh-five. Ludvik Kral forgot I still carry a Port Authority maritime flare in my pocket.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce Edinburgh archivist pride refuses to crumble inside a locked cabin.",
                    "whole_life_pressure": "Spectacles sit slightly crooked without his leather case and his rheumatism aches in the steel hull damp.",
                    "sensory_perceptions": {
                        "sight": "Arthur Pendelton calmly folding a clean handkerchief beside the bolted oak chart door.",
                        "hearing": "Heavy boots pacing the teak quarterdeck directly overhead.",
                        "touch_and_kinesthetics": "Cold wool overcoat buttoned to his throat.",
                        "smell": "Diesel oil and salt rust.",
                        "taste": "Stale canteen water.",
                    },
                    "triggered_memories": ["Memorizing his exact Edinburgh registry seal code, Scot-1790-Four, during his first year in archives."],
                    "emotions": {
                        "surface_emotion": "bristling_scottish_indignation",
                        "hidden_underlying_emotion": "steady_protective_loyalty_keeping_arthur_pendeltons_spirits_high",
                    },
                    "needs": ["Get onto open air where witnesses can see them", "Wait for Katarina or Magistrate Moreau to spring the legal latch"],
                    "intentions": "Keep noting every cabin door number and badge name for his Geneva criminal indictment.",
                    "internal_monologue": "Lock two court officers behind oak and call it protective escort? Wait until Magistrate Moreau sees my Edinburgh registry log on this Bohemian thug Horak.",
                    "offscreen_activity": "Locked inside La Couronne's forward chart cabin with Arthur Pendelton, Owen Gallagher memorizes Prague Quartermaster Jiri Horak's brass badge number and keeps his Edinburgh archive registry code ready.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_54_script},
        "player_handoff": {
            "active_dilemma": "Both boats are ready at Thunderbolt Wharf, yet Viktor Novak ordered Quartermaster Jiri Horak to sail Owen Gallagher and Arthur Pendelton past the three-mile bar at 6:05 AM if the quorum stalls.",
            "prompt": "Advancing ninety minutes to Tuesday 5:10 AM on Tybee Lazaretto Quarantine Dock as Beatrice invokes Conclave Article Four to bring Owen, Arthur, and Quartermaster Jiri Horak onto La Couronne's gangplank fifty minutes before dawn, how do you neutralize Horak's 6:05 AM cast-off trap cleanly?",
        },
    }

    # =========================================================================
    # BEAT 55: Tybee Lazaretto Quarantine Dock - The Wardroom Steward's Ledger (TIME-SKIP #2)
    # =========================================================================
    move_55 = (
        "Advance ninety minutes to Tuesday pre-dawn at 5:10 AM on fog-wet Tybee Lazaretto Quarantine Dock as "
        "Magistrate Beatrice Moreau invokes Conclave Article Four beside La Couronne's lowered gangplank, "
        "forcing Viktor Novak to bring Registrar Owen Gallagher and Attorney Arthur Pendelton briefly onto the "
        "wooden ramp under Prague Quartermaster Jiri Horak's brass key ring. While Novak steps four paces down "
        "the stone quay to spar with Beatrice over quorum seating and sneer at un-signeted Celeste, I step calmly "
        "to the lower gangplank rail as Horak logs Beatrice's prisoner-check stamp, lock steady eyes with Prague's "
        "armed jailer alone, and plant a crisp, self-dissolving behavioral rule: the moment La Couronne's brass "
        "bell strikes six or any officer orders the lines cast off, Horak's obsessive quartermaster discipline "
        "will compel him to unlock the forward chart cabin and march Owen and Arthur straight onto the open stone "
        "dock for a signed roll-call receipt, overridden only if Viktor Novak or Arch-Prefect Kral flashes Celeste's "
        "stolen gold Geneva signet as emergency boarding authority, and snapping completely free the instant "
        "Registrar Owen Gallagher speaks his Edinburgh registry code 'Scot-1790-Four' aloud."
    )

    beat_55_script = (
        "EXT. TYBEE LAZARETTO QUARANTINE DOCK - PRE-DAWN (TUESDAY, 5:10 AM)\n\n"
        "Kerosene braziers hiss across wet limestone beneath La Couronne's black steel hull. Viktor Novak stands "
        "near the chalk quay line, white gauze neat across his silver-cut cheek, while Prague Quartermaster "
        "Jiri Horak, forty-seven with iron-gray stubble and a heavy brass key ring, escorts Owen Gallagher and "
        "Arthur Pendelton onto the wooden gangplank. "
        + sc(
            "W",
            "location",
            "tybee_lazaretto_dock",
            50,
            {
                "atmosphere": "tense_consecrated_tribunal_ground -> brazier_lit_pre_dawn_hostage_standoff",
            },
            "Katarina, Celeste, and Beatrice stepped onto brazier-lit Tybee Lazaretto Dock fifty minutes before dawn",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_jiri_horak",
            75,
            {
                "location": "tybee_lazaretto_dock",
                "age": 47,
                "role": "prague_wardroom_steward_and_quartermaster",
                "emotional": "stolid_bohemian_guard -> crisp_obsessive_manifest_pride",
                "psychological_defense": "compelled_six_bell_roll_call_protocol_bohemian_pride_intact",
            },
            "Katarina planted trg_horak_wardroom_key_ledger strictly on Prague armed jailer Jiri Horak while Novak argued with Beatrice",
        )
        + sc(
            "N",
            "rule_or_effect",
            "trg_horak_wardroom_key_ledger",
            75,
            {
                "name": "Jiri Horak Six-Bell Wardroom Roll-Call Ledger",
                "activation_status": "active",
                "condition": "When La Couronne's brass deck bell strikes 6:00 AM dawn OR Novak/Kral orders the bow lines cast off, Quartermaster Jiri Horak's obsessive quartermaster pride compels him to unlock the forward chart cabin and march Owen Gallagher and Arthur Pendelton straight onto open Tybee stone for a signed roll-call receipt instead of sailing them off-manifest.",
                "exceptions": [
                    "If Viktor Novak or Arch-Prefect Kral physically flashes Celeste's stolen gold Geneva Envoy Signet in Horak's face as emergency boarding authority, Horak's Prague loyalty overrides the roll-call urge and attempts to bolt the cabin shut",
                    "The instant Registrar Owen Gallagher speaks his authentic Edinburgh archive code 'Scot-1790-Four' aloud in Horak's hearing, this compulsion snaps completely free and Horak's uncompelled mortal conscience takes full command",
                ],
                "hard_invariants": [
                    "Jiri Horak retains his blunt Bohemian quartermaster demeanor, suspects zero supernatural influence, and never harms Owen Gallagher or Arthur Pendelton",
                    "Zero innocent Savannah citizens are compelled by this rule",
                ],
                "intensity_driver": "Tightens over the fifty-minute countdown toward La Couronne's 6:00 AM dawn bell",
                "cooldown_or_timer_hours": 1.0,
            },
            "Katarina embedded a self-dissolving six-bell roll-call compulsion strictly on Prague jailer Jiri Horak with Owen's archive code as release key",
            trigger_id="trg_horak_wardroom_key_ledger",
            targets=["npc_jiri_horak"],
        )
        + "\n\nOWEN\n"
        "Magistrate Moreau, put on your iron record right now that this Bohemian pirate took my leather "
        "spectacle case and locked two lawful court officers behind oak calling it diplomatic hospitality! "
        "Miss Petrova, my Edinburgh seal number is still Scot-1790-Four, and Arthur has not lost one ounce "
        "of nerve.\n\n"
        "ARTHUR\n"
        "Good morning, Beatrice. Good morning, Miss Katarina. Tell Miss Helena her 1790 deeds are still "
        "recorded clean down at Chatham County courthouse no matter how many fancy boats dock off Tybee.\n\n"
        "Horak stiffens briskly at the lower rail as Katarina meets his eyes, tapping his brass ledger clip "
        "with crisp quartermaster exactness while Novak turns back from Beatrice.\n\n"
        "HORAK\n"
        "Article Four inspection logged at five-ten sharp, Magistrate. Two civilian escorts alive and fed. "
        "Nobody sails off my quarterdeck without a signed roll-call receipt at six bells, understand? Prague "
        "may run the hull, yet I sign the manifest in ink. Back up the ramp, gentlemen, out of the salt wind.\n\n"
        "Novak glides back across the wet stone, smiling thinly toward Celeste's un-signeted black cashmere "
        "lapel while Horak marches Owen and Arthur smoothly up the wooden gangplank.\n\n"
        "NOVAK\n"
        "How touching, Katarina. Zero escape passports left, zero Geneva immunity on darling Celeste's collar, "
        "and fifty minutes left until Arch-Prefect Kral calls six o'clock dawn. Tell me, did your precious "
        "Savannah restorer stay tucked safely behind her Bull Street shutters where mortals belong?\n\n"
        "CELESTE\n"
        "Keep admiring your own bandage, Viktor. My collarbone stings far less than your cheek looks, and in "
        "thirty-four minutes Ludvik Kral steps onto this stone to discover why Geneva never trusts a Prague "
        "forger to finish his own paperwork.\n\n"
        "BEATRICE\n"
        "Step behind the outer chalk, Viktor. Article Four is satisfied, both officers are entered on my open "
        "docket, and if one bow hawser leaves those iron cleats before quorum adjourns, Savannah Port "
        "Authority boards your ship by daylight."
    )

    beat_55 = {
        "turn_metadata": {
            "beat_id": 55,
            "scene_title": "The Wardroom Steward's Ledger",
            "location_id": "tybee_lazaretto_dock",
            "in_world_timestamp": "2026-11-10T05:10:00Z",
            "in_world_day_label": "Tuesday, Nov 10, 2026 - 5:10 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 30 minutes",
            "calendar_check": "Advances monotonically +90 minutes from Beat 54 (03:40 -> 05:10 UTC, Tuesday Nov 10, 2026); 50 minutes remaining until Tuesday 6:00 AM Dawn Grand Conclave.",
            "why_cut_here": "Cuts the instant Owen and Arthur confirm they are unharmed on open record (seeding Owen's exact Edinburgh code 'Scot-1790-Four' naturally into the scene) and Katarina locks trg_horak_wardroom_key_ledger onto Prague's armed quartermaster before Arch-Prefect Kral descends.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants a guaranteed non-violent lever to get Owen and Arthur off La Couronne at 6:00 AM; Novak wants both hostages safely locked below deck until Kral finishes the execution vote.",
                    "what_if_they_fail": "Novak sails Owen and Arthur past the three-mile bar at 6:05 AM regardless of the quorum verdict.",
                    "why_now": "Article Four grants only one pre-dawn inspection window fifty minutes before sunrise.",
                },
                "value_charge_flip": "hostage_escape_odds: sealed_below_deck -> six_bell_roll_call_tripwire_armed_with_clean_release_code",
                "active_opposition_and_clock": "trg_kral_dawn_grand_conclave (5.47h / 6.3h, 50m remaining) and newly planted trg_horak_wardroom_key_ledger (0.0h / 1.0h).",
                "someone_behaves_badly": "Novak openly mocks Celeste's bare un-signeted lapel and needles Katarina about leaving Helena locked behind shutters.",
            },
            "core_problem": "IS: Owen and Arthur are marched back behind Horak's oak bolt under Novak's sneering eye; SHOULD: Horak's own quartermaster pride must force him to march them back out onto open stone the instant six bells ring.",
            "pressure_and_dilemma": "Katarina risked Novak noticing her eye-contact cue on Horak—and built a deliberate Prague-loyalty counter-flaw around Celeste's stolen gold signet so the trigger feels natural to Horak's own mind, meaning a live collision at six o'clock is almost inevitable.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_kral_dawn_grand_conclave",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_celeste", "npc_beatrice_moreau"],
                    "interaction_or_collision": "5.47h / 6.3h elapsed (50 minutes to Tuesday 06:00 UTC). Article Four inspection entered on record.",
                },
                {
                    "trigger_id": "trg_horak_wardroom_key_ledger",
                    "status": "active_latent",
                    "targets": ["npc_jiri_horak"],
                    "interaction_or_collision": "Newly planted (0.0h / 1.0h). Primed to fire at 6:00 AM six bells or cast-off command; Exception 1 collides directly with Novak holding Celeste's stolen gold Geneva signet; Exception 2 dissolves cleanly on Owen's 'Scot-1790-Four' code.",
                },
            ],
            "who_knows_what": {
                "npc_jiri_horak": {
                    "knows": [
                        "Magistrate Moreau logged Article Four inspection at 5:10 AM",
                        "Novak told him showing Celeste's stolen gold signet overrides standard boarding procedure",
                    ],
                    "falsely_believes": ["His sudden fierce insistence on marching both hostages onto open stone for a signed six-bell roll-call receipt is pure thirty-year Bohemian quartermaster professionalism"],
                    "hides": ["Quiet discomfort seeing a silver blade tucked inside Novak's coat near two elderly civilian lawyers"],
                    "must_not_know": ["Katarina just planted trg_horak_wardroom_key_ledger on him at the lower gangplank rail"],
                },
                "npc_viktor_novak": {
                    "knows": [
                        "Katarina and un-signeted Celeste arrived openly with Magistrate Moreau",
                        "Owen and Arthur are safely back inside the forward chart cabin under Horak's brass key",
                    ],
                    "falsely_believes": ["Helena stayed safely back on Bull Street and Katarina brought only a digital scan Kral will instantly ban"],
                    "hides": ["Stinging anger beneath his cheekbone bandage hearing Celeste call him a Prague forger"],
                    "must_not_know": ["Gabriel, Helena, Marcel, and Raymond are already slipping beneath Tybee Lazaretto's quarantine pilings fifteen yards astern carrying cold-wax proof", "Horak is primed to bring Owen and Arthur straight back onto the dock at six bells"],
                },
                "npc_owen_gallagher": {
                    "knows": [
                        "Magistrate Moreau and Katarina saw him and Arthur alive on open record",
                        "He shouted his Edinburgh seal code 'Scot-1790-Four' cleanly across the quay",
                    ],
                    "falsely_believes": ["Horak's stern talk about a signed six-bell roll-call receipt is merely picky Czech maritime bureaucracy"],
                    "hides": ["Fierce relief seeing Beatrice Moreau on the dock"],
                    "must_not_know": ["Supernatural compulsion or vampires sit behind this Prague boarding"],
                },
                "npc_arthur_pendelton": {
                    "knows": [
                        "Chatham County holds Helena's 1790 deeds safe in permanent registry",
                        "Katarina came straight onto Tybee stone to answer for them",
                    ],
                    "falsely_believes": ["Beatrice's Port Authority warning will force these European toughs to release them after six o'clock"],
                    "hides": ["Steady grandfatherly pride keeping Owen calm inside the damp chart room"],
                    "must_not_know": ["Vampires or supernatural blood trials exist"],
                },
                "npc_celeste": {
                    "knows": [
                        "Katarina quietly locked eyes with Quartermaster Horak at the rail and Horak immediately announced a six-bell roll-call receipt",
                        "Arch-Prefect Kral steps ashore in thirty-four minutes",
                    ],
                    "falsely_believes": ["Novak has zero clue what Horak is about to do at six bells"],
                    "hides": ["Predatory glee watching Novak walk blindly toward his 1714 ambush"],
                    "must_not_know": ["Novak gave Horak her stolen gold signet as an emergency boarding override"],
                },
            },
            "cause_and_effect": "Beatrice enforces Conclave Article Four bringing Owen, Arthur, and Quartermaster Jiri Horak onto the gangplank -> Because Katarina plants trg_horak_wardroom_key_ledger strictly on Prague's armed jailer while Owen confirms his Edinburgh seal code 'Scot-1790-Four' -> The hostage cast-off trap gains a live six-bell counter-trigger without touching a single innocent Savannah citizen.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_owen_gallagher",
                    "obvious_cliche_reaction": "Beg tearfully to be rescued from the scary kidnappers.",
                    "original_chosen_reaction": "Demand Beatrice log the theft of his leather spectacle case into the iron court record and bark his authentic Edinburgh archive code with bristling dignity.",
                    "new_light_reframe": "Seeds Exception 2 ('Scot-1790-Four') organically through character-authentic archivist pride.",
                    "voice_fingerprint_check": "Crisp, indignant Edinburgh civil-servant steel.",
                },
                {
                    "character_id": "npc_jiri_horak",
                    "obvious_cliche_reaction": "Blink blankly like a hypnotized zombie.",
                    "original_chosen_reaction": "Snarl briskly that Prague owns the hull while he signs the manifest in ink, wrapping Katarina's cue seamlessly inside his gruff Bohemian quartermaster pride.",
                    "new_light_reframe": "Maintains complete adult intelligence and dignity so Novak suspects nothing.",
                    "voice_fingerprint_check": "Blunt, clipped maritime quartermaster cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Planting a clean, self-dissolving rule solely on an armed jailer—and building its release switch around Owen Gallagher's own proud voice—marks the exact line between survival strategy and her old predatory self.",
                    "whole_life_pressure": "Fifty minutes until dawn; Arch-Prefect Ludvik Kral descends the gangplank within thirty-four minutes.",
                    "sensory_perceptions": {
                        "sight": "Kerosene brazier flames reflecting off wet black limestone and Owen's crooked spectacles disappearing back behind Horak's broad wool shoulders.",
                        "hearing": "Soft creak of La Couronne's hemp bow hawser straining against the iron cleat.",
                        "touch_and_kinesthetics": "Salt mist cooling her cheeks beside the chalk boundary.",
                        "smell": "Kerosene smoke, rust, and low tide marsh.",
                        "taste": "Brine.",
                    },
                    "triggered_memories": ["Standing on this exact Tybee quarantine stone Sunday noon when Celeste first thought she had her boxed in."],
                    "emotions": {
                        "surface_emotion": "glacial_poised_command",
                        "hidden_underlying_emotion": "fierce_quiet_resolve_to_bring_owen_and_arthur_off_that_hull_unharmed",
                    },
                    "needs": ["Hold the quay calmly until Arch-Prefect Kral and Henrik Lindholm take their seats", "Keep Novak ignorant of Helena and Marcel beneath the pilings"],
                    "intentions": "Await Arch-Prefect Ludvik Kral's arrival at 5:44 AM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_viktor_novak",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Wounded vanity behind his cheekbone bandage drives him to savor Celeste's stripped collar.",
                    "whole_life_pressure": "Must signal La Couronne's twelve High Seat blades below deck to stand by the hatch once Kral opens the quorum.",
                    "sensory_perceptions": {
                        "sight": "Celeste standing un-signeted beside Katarina inside Beatrice's chalk arc.",
                        "hearing": "Horak's heavy boots marching Owen and Arthur up the wooden planks.",
                        "touch_and_kinesthetics": "Celeste's gold Geneva signet cool inside his inner waistcoat pocket.",
                        "smell": "Kerosene and damp coal smoke.",
                        "taste": "Iron and brine.",
                    },
                    "triggered_memories": ["Ripping Celeste's gold signet off her collar in Factors Walk Remand Vault eleven hours ago."],
                    "emotions": {
                        "surface_emotion": "silken_cruel_amusement",
                        "hidden_underlying_emotion": "taut_anticipation_waiting_for_kral_to_ban_digital_scans",
                    },
                    "needs": ["Escort Arch-Prefect Kral onto the stone quay cleanly at 5:44 AM", "Keep Horak primed on the forward cabin door"],
                    "intentions": "Step back up the gangplank to notify Arch-Prefect Kral that both prisoners stand ready inside the chalk.",
                    "internal_monologue": "Zero escape kits, zero signet, and fifty minutes to six o'clock. Bring down the silver cane, Ludvik, and let us close the Savannah ledger forever.",
                },
                {
                    "character_id": "npc_jiri_horak",
                    "entity_type": "human",
                    "unconscious_effects": "trg_horak_wardroom_key_ledger fuses seamlessly into his thirty-year Bohemian quartermaster pride.",
                    "whole_life_pressure": "Bad left knee stiffens climbing wet teak stairs in coastal fog.",
                    "sensory_perceptions": {
                        "sight": "Heavy brass ring of cabin keys gleaming faintly in the deck lantern.",
                        "hearing": "Owen Gallagher muttering Scottish legal citations behind his shoulder.",
                        "touch_and_kinesthetics": "Stiff leather clipboard clamped tight under his left elbow.",
                        "smell": "Diesel and wet rope.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Refusing a drunken Hamburg shipping agent in 2004 who tried to sail three crates off-manifest."],
                    "emotions": {
                        "surface_emotion": "gruff_orderly_professionalism",
                        "hidden_underlying_emotion": "quiet_unease_disliking_novaks_cruelty_toward_old_men",
                    },
                    "needs": ["Secure the forward chart cabin cleanly until six bells", "Keep his roll-call ledger ink dry for six o'clock"],
                    "intentions": "Lock Owen and Arthur back inside the warm chart cabin and stand watch beside the ship's brass bell.",
                    "internal_monologue": "Two decent old civilians locked in a steel room over rich people's blood grudges. Fine, I lock the bolt till six, yet at six bells sharp they step onto stone for a proper signed receipt.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Total focused stillness beneath the rotting quarantine pilings.",
                    "whole_life_pressure": "Cold marsh tide licks half an inch below the silent skiff's oarlock.",
                    "sensory_perceptions": {
                        "sight": "Yellow brazier light slicing past wet barnacled pilings fifteen yards overhead.",
                        "hearing": "Owen Gallagher's proud Scottish voice carrying faintly down through the mist.",
                        "touch_and_kinesthetics": "Helena's waterproofed canvas satchel dry against his boot while Raymond holds the piling rope steady.",
                        "smell": "Salt mud, wet oysters, and cedar.",
                        "taste": "Cold mist.",
                    },
                    "triggered_memories": ["Waiting quietly in New Orleans fog a century ago before choosing to trust Katarina's timing."],
                    "emotions": {
                        "surface_emotion": "silent_predatory_readiness",
                        "hidden_underlying_emotion": "deep_steadiness_hearing_owen_and_arthur_both_alive",
                    },
                    "needs": ["Keep Helena and Marcel hidden until Katarina calls the Custodian onto the dock", "Be ready to surge onto the gangplank the second six bells strike"],
                    "intentions": "Hold the marsh skiff dead quiet beneath the stern shadow as Arch-Prefect Kral prepares to descend.",
                    "internal_monologue": "Owen and Arthur are alive and talking back. Hold the oar steady, Raymond. Wait for Kral to ban the screens, then Helena walks straight up those stairs.",
                    "offscreen_activity": "Moored silently beneath Tybee Lazaretto's quarantine pilings in Raymond's electric marsh skiff, Gabriel, Helena, Marcel, and Raymond hear Owen and Arthur confirmed alive overhead and prepare to ascend on Katarina's cue.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_55_script},
        "player_handoff": {
            "active_dilemma": "With fifty minutes until dawn, Owen and Arthur are logged alive on open record and Prague Quartermaster Jiri Horak carries your six-bell roll-call trigger, while Viktor Novak climbs back aboard to summon Arch-Prefect Ludvik Kral.",
            "prompt": "Advancing thirty-four minutes to Tuesday 5:44 AM as Arch-Prefect Ludvik Kral himself descends La Couronne's gangplank with Senior Assessor Henrik Lindholm and two Prague loyalists to open the Dawn Grand Conclave sixteen minutes before sunrise, how do you meet Prague's throne on Tybee stone?",
        },
    }

    # =========================================================================
    # BEAT 56: Tybee Lazaretto Stone Quay - Arch-Prefect Ludvik Kral Steps Ashore
    # =========================================================================
    move_56 = (
        "Advance thirty-four minutes to Tuesday, 5:44 AM, sixteen minutes before dawn, as pale pewter light "
        "touches the Tybee marsh horizon and Arch-Prefect Ludvik Kral descends La Couronne's gangplank tapping "
        "a silver wolf-headed cane beside Senior Assessor Henrik Lindholm and two stone-faced Prague jurists. "
        "Standing calmly inside the brazier-lit chalk circle beside Celeste and Magistrate Moreau with zero "
        "velvet masks and zero escape kits left, I hold Kral's glacial stare without flinching while he opens "
        "the High Seat Conclave, bans mortal digital optics under Rule Four, and dangles Celeste's stolen gold "
        "Geneva signet to force my hand before the first bell of six."
    )

    beat_56_script = (
        "EXT. TYBEE LAZARETTO QUARANTINE DOCK - PRE-DAWN (TUESDAY, 5:44 AM)\n\n"
        "Pale silver light rims the eastern marsh. Arch-Prefect Ludvik Kral, six hundred years of unhurried "
        "charcoal wool and silver-wolf cane, steps smoothly onto the consecrated stone quay beside Senior "
        "Assessor Henrik Lindholm, a silver-bearded Scandinavian jurist with steel-rimmed spectacles. "
        + sc(
            "M",
            "person_or_agent",
            "npc_ludvik_kral",
            100,
            {
                "location": "tybee_lazaretto_dock",
                "age": 610,
                "role": "prague_high_seat_arch_prefect_antagonist",
                "emotional": "glacial_imperial_detachment -> surgical_predatory_confidence",
                "knowledge_gained": "katarina_and_celeste_stand_unarmed_inside_tybee_chalk_with_sixteen_minutes_to_dawn",
            },
            "Arch-Prefect Ludvik Kral descended onto Tybee Lazaretto Dock to preside over the Dawn Grand Conclave",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_henrik_lindholm",
            75,
            {
                "location": "tybee_lazaretto_dock",
                "age": 310,
                "role": "geneva_moderate_high_seat_senior_assessor",
                "emotional": "austere_nordic_impartiality -> sharp_watchful_scrutiny",
                "knowledge_gained": "kral_invoked_rule_four_banning_digital_scans_while_holding_celestes_signet",
            },
            "Senior Assessor Henrik Lindholm took the neutral High Conclave chair beside Beatrice Moreau",
        )
        + "\n\nKRAL\n"
        "Sixteen minutes before dawn, Katarina Petrova. Five centuries of borrowed names, forged Vienna "
        "passports, and Charleston smoke, and you finally stood still on one piece of stone. I almost admire "
        "the theater. Magistrate Moreau, record the High Seat quorum seated and invoke Evidence Rule Four "
        "immediately: every mortal battery, tablet, infrared camera, and digital lens is barred from this "
        "consecrated circle.\n"
        "In my left hand sits Madame Celeste's revoked Geneva Envoy Signet. In Viktor Novak's hand sits "
        "Prague's authentic 1712 blood-wax ledger. Surrender your 1712 counter-alibi medallion to my clerk "
        "before six bells, Katarina, and I allow your mortal lawyers to walk off my gangplank alive. Refuse, "
        "and my first order at sunrise puts Celeste into iron before your blood hits these bricks.\n\n"
        "Senior Assessor Henrik Lindholm removes his silver spectacles calmly, polishing one lens with white "
        "linen as he meets Kral's stare across the brazier smoke.\n\n"
        "LINDHOLM\n"
        "Slow your cane, Ludvik. You hold the chair, not the entire charter. Evidence Rule Four bars digital "
        "optics cleanly enough, yet Conclave Article Seven still binds every Arch-Prefect breathing. If "
        "Katarina Petrova produces non-electronic physical counter-evidence corroborated by an Old-World "
        "eyewitness under live blood-oath before six bells, this quorum inspects every millimeter on open "
        "record before a single iron clasp closes on Madame Celeste.\n\n"
        "KRAL\n"
        "By all means, Henrik. Let us enjoy the comedy. Who on this muddy colonial quay carries three "
        "hundred years of Prague memory and non-digital tooling at five forty-four in the morning? Step up "
        "to the lamp, Katarina. Show Henrik Lindholm whatever rustic miracle you hid up your sleeve.\n\n"
        "BEATRICE\n"
        "Article Seven is officially entered on High Conclave record, Arch-Prefect. Twelve minutes remain "
        "before six bells. Miss Petrova, if you hold physical non-electronic evidence and a sworn witness "
        "under Savannah's 1790 Sanctuary Custodianship, call them onto consecrated stone right now."
    )

    beat_56 = {
        "turn_metadata": {
            "beat_id": 56,
            "scene_title": "Arch-Prefect Ludvik Kral Steps Ashore",
            "location_id": "tybee_lazaretto_dock",
            "in_world_timestamp": "2026-11-10T05:44:00Z",
            "in_world_day_label": "Tuesday, Nov 10, 2026 - 5:44 AM",
        },
        "author_simulation": {
            "time_step_duration": "34 minutes",
            "calendar_check": "Advances monotonically +34 minutes from Beat 55 (05:10 -> 05:44 UTC, Tuesday Nov 10, 2026); 16 minutes remaining until Tuesday 6:00 AM Dawn Grand Conclave.",
            "why_cut_here": "Cuts on Beatrice Moreau formally opening Conclave Article Seven on open record right after Arch-Prefect Kral bans digital optics and mocks the idea of non-digital proof or a 1714 eyewitness—setting up Beat 57's devastating entrance of Helena, Marcel, and Celeste's blood-oath.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Arch-Prefect Kral wants Katarina's 1712 medallion surrendered before six bells so his 1712 forgery stays buried forever; Henrik Lindholm and Beatrice want Conclave Article Seven honored honestly.",
                    "what_if_they_fail": "Celeste goes into execution iron at six bells and Owen and Arthur vanish aboard La Couronne.",
                    "why_now": "Sixteen minutes remain before 6:00 AM sunrise and Kral just invoked Evidence Rule Four banning Helena's infrared tablet.",
                },
                "value_charge_flip": "quorum_control: kral_imperial_trap -> article_seven_door_wedged_open_by_henrik_lindholm",
                "active_opposition_and_clock": "trg_kral_dawn_grand_conclave (6.03h / 6.3h, 16m remaining) and trg_horak_wardroom_key_ledger (0.57h / 1.0h); Arch-Prefect Kral holding Celeste's signet.",
                "someone_behaves_badly": "Arch-Prefect Kral casually threatens Celeste's life and Owen/Arthur's survival in silk-smooth diplomatic phrasing while mocking Savannah as a 'muddy colonial quay'.",
            },
            "core_problem": "IS: Arch-Prefect Kral just triggered the exact Rule Four digital ban Beatrice predicted and holds Celeste's signet and both hostages as leverage; SHOULD: Henrik Lindholm's Article Seven ruling gives Katarina one narrow twelve-minute window to put Marcel's cold wax and Celeste's 1714 blood-oath under Lindholm's own spectacles.",
            "pressure_and_dilemma": "Calling Helena and Marcel up the stone stairs places two mortals directly inside range of Kral's twelve hidden Prague blades; holding them back forfeits Article Seven permanently.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_kral_dawn_grand_conclave",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_celeste", "npc_beatrice_moreau"],
                    "interaction_or_collision": "6.03h / 6.3h elapsed (16 minutes to Tuesday 06:00 UTC). Kral invoked Rule Four banning digital screens, yet Lindholm locked Article Seven open for physical evidence plus blood-oath.",
                },
                {
                    "trigger_id": "trg_horak_wardroom_key_ledger",
                    "status": "active_latent",
                    "targets": ["npc_jiri_horak"],
                    "interaction_or_collision": "0.57h / 1.0h elapsed. Horak stands beside the ship's brass bell waiting on six o'clock sharp while Kral visibly displays Celeste's stolen gold signet on the quay below.",
                },
            ],
            "who_knows_what": {
                "npc_ludvik_kral": {
                    "knows": [
                        "He banned all digital optics under Evidence Rule Four",
                        "Celeste stands stripped of Geneva immunity and Owen and Arthur sit locked forward under Horak",
                    ],
                    "falsely_believes": ["Nobody alive except Viktor Novak and himself knows about the chipped twin-tower minting scar sealed in 1714 Hradcany Vault Three"],
                    "hides": ["Cold ruthless willingness to unleash twelve concealed Prague blades if Henrik Lindholm actually sees the reverse of Katarina's 1712 medallion"],
                    "must_not_know": ["Celeste witnessed 1714 Hradcany Vault Three alongside Lindholm", "Helena and Marcel hold a non-digital cold-wax cast measured by 1890s brass calipers right beneath the pier stairs"],
                },
                "npc_henrik_lindholm": {
                    "knows": [
                        "Kral is pushing uncomfortably hard to ban optics and seize Katarina's 1712 medallion before six bells",
                        "Conclave Article Seven mandates open inspection of non-digital physical proof corroborated by blood-oath",
                    ],
                    "falsely_believes": ["This hearing is merely a messy Prague jurisdiction overreach over a 1712 blood debt"],
                    "hides": ["Quiet distrust of Ludvik Kral stretching back three centuries to Prague's Exchequer archives"],
                    "must_not_know": ["The reverse bevel of Katarina's 1712 medallion carries the exact chipped twin-tower Hradcany die he co-signed with Kral in April 1714"],
                },
                "npc_beatrice_moreau": {
                    "knows": [
                        "Article Seven is formally entered on High Conclave record",
                        "Helena holds a signed 1790 Custodian appearance pass to ascend the stone stairs with Marcel",
                    ],
                    "falsely_believes": ["Lindholm's clear judicial spine gives them a genuine shot at peaceful impeachment"],
                    "hides": ["Left hand resting near the brass Port Authority flare inside her wool coat pocket"],
                    "must_not_know": ["Kral already tapped his cane code twice to wake the twelve Prague blades below hatch"],
                },
                "npc_celeste": {
                    "knows": [
                        "Henrik Lindholm just wedged Article Seven wide open right in Kral's face",
                        "Her stolen gold Geneva signet sits gleaming in Kral's left palm twelve feet away",
                    ],
                    "falsely_believes": ["Seeing Henrik Lindholm inspect the cold wax will force Kral to drop her signet peacefully"],
                    "hides": ["Small silver penknife tucked cleanly inside her right cuff ready to cut her palm for blood-oath"],
                    "must_not_know": ["Kral will hand her signet straight back to Novak the moment violence erupts"],
                },
            },
            "cause_and_effect": "Arch-Prefect Kral invokes Rule Four banning digital screens and threatens Celeste and the hostages -> Because Senior Assessor Henrik Lindholm forces Conclave Article Seven onto open record -> Katarina gains twelve exact minutes to summon Helena, Marcel's cold wax, and Celeste's 1714 blood-oath onto consecrated stone.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ludvik_kral",
                    "obvious_cliche_reaction": "Monologue angrily like a cartoon supervillain.",
                    "original_chosen_reaction": "Speak with glacial, urbane six-hundred-year-old institutional polish, dismantling digital scans via dry procedural law before inviting Katarina politely to display her 'rustic miracle'.",
                    "new_light_reframe": "Makes Kral feel genuinely terrifying—an ancient empire dressed in wool and procedural citations.",
                    "voice_fingerprint_check": "Quiet, regal, chillingly polite Bohemian patrician cadence.",
                },
                {
                    "character_id": "npc_henrik_lindholm",
                    "obvious_cliche_reaction": "Act cowed by the Arch-Prefect.",
                    "original_chosen_reaction": "Polish one spectacle lens calmly with white linen and tell Ludvik to slow his cane while invoking Article Seven word for word.",
                    "new_light_reframe": "Establishes Lindholm instantly as Beatrice Moreau's true Old-World judicial mirror.",
                    "voice_fingerprint_check": "Dry, measured, unhurried Nordic jurisprudence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Facing the six-hundred-year-old face of Prague's High Seat with zero escape passports left brings an unexpected, bright steadiness instead of dread.",
                    "whole_life_pressure": "Sixteen minutes until six bells; Helena and Marcel wait on the stone quay stairs below for her signal.",
                    "sensory_perceptions": {
                        "sight": "Silver wolf head gleaming atop Kral's cane beside Celeste's stolen gold signet.",
                        "hearing": "Crackling kerosene braziers and the distant wash of Atlantic surf off Tybee Bar.",
                        "touch_and_kinesthetics": "Recovered 1712 medallion warm inside her right pocket.",
                        "smell": "Kerosene, wet limestone, and cold salt marsh.",
                        "taste": "Crisp dawn mist.",
                    },
                    "triggered_memories": ["Standing on Forsyth balcony Friday night running away from Prague's name—and stepping straight into Prague's eye five days later."],
                    "emotions": {
                        "surface_emotion": "serene_sovereign_poise",
                        "hidden_underlying_emotion": "cold_electric_focus_ready_to_spring_the_1714_trap",
                    },
                    "needs": ["Summon Helena and Marcel up the stone stairs under Beatrice's Custodian pass", "Put the physical cold-wax cast and Celeste's 1714 blood-oath under Henrik Lindholm's glass before six bells"],
                    "intentions": "Await player move to call Helena, Marcel, and Celeste's blood-oath onto the consecrated circle.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ludvik_kral",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Six centuries of imperial certainty blind him to a twenty-six-year-old Savannah restorer's craft.",
                    "whole_life_pressure": "Vienna's Seven-House Directorate expects Savannah's missing 1790 ledger sealed by noon.",
                    "sensory_perceptions": {
                        "sight": "Katarina standing utterly still without a flicker of panic.",
                        "hearing": "Beatrice Moreau's dry clerk pen scratching Article Seven onto parchment.",
                        "touch_and_kinesthetics": "Cool gold grooves of Celeste's stolen signet pressed against his palm.",
                        "smell": "Marsh brine and charcoal wool.",
                        "taste": "Salt air.",
                    },
                    "triggered_memories": ["Signing the 1712 Prague purge decree in candlelight while Viktor Novak melted the twin-tower wax."],
                    "emotions": {
                        "surface_emotion": "urbane_imperial_amusement",
                        "hidden_underlying_emotion": "thin_cold_curiosity_at_why_katarina_looks_entirely_unafraid",
                    },
                    "needs": ["Collect Katarina's 1712 medallion before anyone examines its reverse bevel", "Close the Conclave vote cleanly at six bells"],
                    "intentions": "Let Katarina present whatever hopeless mortal scrap she brought, then order blades if she somehow surprises him.",
                    "internal_monologue": "Henrik always was a tedious pedant about Article Seven. Let the Petrova woman waste ten minutes on colonial parchment; at six bells sharp this farce ends.",
                },
                {
                    "character_id": "npc_henrik_lindholm",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Three centuries of skeptical archival instinct prickle at Kral's haste to pocket Katarina's 1712 medallion.",
                    "whole_life_pressure": "Left Stockholm three days ago on a midnight charter and still feels Atlantic jet lag beneath his collar.",
                    "sensory_perceptions": {
                        "sight": "Celeste standing pale and poised with dried bandages showing above her black scarf.",
                        "hearing": "Low hum of wind whipping across Tybee quarantine stone.",
                        "touch_and_kinesthetics": "Warm steel spectacles settling back onto the bridge of his nose.",
                        "smell": "Kerosene and cold marsh water.",
                        "taste": "Salt wind.",
                    },
                    "triggered_memories": ["Locking the chipped Exchequer die inside Hradcany Vault Three beside Ludvik Kral in April 1714."],
                    "emotions": {
                        "surface_emotion": "detached_scandinavian_precision",
                        "hidden_underlying_emotion": "sharp_suspicion_seeing_ludvik_demand_the_medallion_before_inspection",
                    },
                    "needs": ["Inspect Katarina's physical counter-evidence personally under kerosene light", "Keep Beatrice's record incorruptible"],
                    "intentions": "Pull his brass jeweler's glass from his waistcoat pocket the moment Katarina calls her witness.",
                    "internal_monologue": "Why is Ludvik so eager to sweep Katarina's 1712 brass die into his clerk's satchel before six bells? Show me what you brought, Petrova.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Calm, electric craftsman's nerve holding steady on the wet lower stone steps.",
                    "whole_life_pressure": "Wet marsh wind chills her fingers inside her canvas coat pockets.",
                    "sensory_perceptions": {
                        "sight": "Marcel beside her holding his grandfather's mahogany caliper box dry under his wool jacket.",
                        "hearing": "Beatrice Moreau's crisp voice calling out Article Seven right above the stone parapet.",
                        "touch_and_kinesthetics": "Her sapphire brooch pinned solid to her lapel over the signed 1790 Custodian pass.",
                        "smell": "Salt water and beeswax.",
                        "taste": "Bitter vervain.",
                    },
                    "triggered_memories": ["Telling Katarina in Forsyth parlor that raking light shows every painted-over shortcut in five seconds."],
                    "emotions": {
                        "surface_emotion": "bright_fearless_focus",
                        "hidden_underlying_emotion": "fierce_loyalty_ready_to_walk_straight_into_kral_sight",
                    },
                    "needs": ["Step onto the stone quay on Katarina's exact call", "Set the cold-wax negative and brass calipers squarely under Henrik Lindholm's lamp"],
                    "intentions": "Ascend the quay stairs beside Marcel the instant Katarina speaks her name.",
                    "internal_monologue": "Article Seven is open. Hold the caliper box steady, Marcel; three hundred years of Prague lies are about to meet Savannah wax.",
                    "offscreen_activity": "Crouched cleanly at the top of the stone mooring stairs just below the quay wall, Helena and Marcel wait with the waterproofed cold-wax negative and 1890s brass calipers while Gabriel shadows the gangplank base behind them.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_56_script},
        "player_handoff": {
            "active_dilemma": "Twelve minutes remain until Tuesday 6:00 AM Dawn: Arch-Prefect Kral banned digital scans under Rule Four, yet Senior Assessor Henrik Lindholm forced Conclave Article Seven open for non-electronic physical proof plus Old-World blood-oath.",
            "prompt": "Advancing twelve minutes to Tuesday 5:56 AM, four minutes before dawn, how do you summon Helena, Marcel's cold-wax cast, and Celeste's 1714 Hradcany blood-oath onto the consecrated circle to break Ludvik Kral right in front of Henrik Lindholm?",
        },
    }

    return [
        (move_53, beat_53),
        (move_54, beat_54),
        (move_55, beat_55),
        (move_56, beat_56),
    ]


def _build_beats_57_to_60() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 57-60 (Cold wax & 1714 Hradcany blood-oath, Six Bells Horak trigger collision,
    Tybee Stone permanent scars & Novak's death, and Sunrise Verdict expiring Season 1's clock)."""

    # =========================================================================
    # BEAT 57: Tybee Lazaretto Conclave Circle - Cold Wax and the 1714 Chisel
    # =========================================================================
    move_57 = (
        "Advance twelve minutes to Tuesday, 5:56 AM, four minutes before dawn, as pale amber breaks across "
        "the Atlantic bar. Stepping calmly to Magistrate Moreau's kerosene-lit evidence table without a single "
        "digital screen in sight, I lay my physical 1712 counter-alibi medallion face down onto the slate and "
        "call Helena, lawful Custodian of Savannah's 1790 Sanctuary Patent, and Marcel up the stone quay stairs "
        "carrying Marcel's 1890s brass micrometer calipers and the solid cold-wax negative cast. Inviting Senior "
        "Assessor Henrik Lindholm to measure the chipped twin-tower bevel scar under his own brass loupe beside "
        "Novak's 1790 Revocation Rider, I signal Celeste calmly to step forward and swear her Old-World blood-oath "
        "naming April 1714 Hradcany Vault Three."
    )

    beat_57_script = (
        "EXT. TYBEE LAZARETTO QUARANTINE DOCK - DAWN (TUESDAY, 5:56 AM)\n\n"
        "First gold light touches the marsh grass. Helena and Marcel stride briskly up the wet stone steps "
        "wearing zero fear, setting Marcel's open mahogany caliper box and solid cream cold-wax cast straight "
        "beside Katarina's inverted 1712 medallion under Beatrice's kerosene lamp. "
        + sc(
            "W",
            "object",
            "obj_1712_wax_cast",
            75,
            {
                "spatial_location": "tybee_conclave_evidence_slate",
                "physical_condition": "physically_measured_under_lindholm_loupe_matching_1714_hradcany_die",
                "ownership_possession": "entered_into_official_high_conclave_article_seven_record",
            },
            "Helena and Marcel placed the non-digital cold-wax cast and 1890s brass calipers onto the High Conclave slate",
        )
        + "\n\nHELENA\n"
        "Zero batteries, Arch-Prefect Kral, zero digital screens. Just Bay Street cold jeweler's wax, "
        "nineteenth-century brass micrometer calipers, and your own chipped right tower pressed into the "
        "reverse bevel of Katarina's 1712 medallion. Set your brass loupe straight over that wax cast, "
        "Assessor Lindholm. Compare the zero-point-four-millimeter bevel notch against Viktor Novak's 1790 "
        "Savannah wax seal right beside it.\n\n"
        "MARCEL\n"
        "Read the vernier scale yourself, sir. Same broken right-tower die struck both pieces seventy-eight "
        "years apart, paired with a private Bohemian crown punch buried inside the rim. You do not need five "
        "hundred years in Prague to spot a forged die when solid wax is sitting under kerosene.\n\n"
        "Celeste steps cleanly to Beatrice's iron bowl, draws a thin silver penknife across her right palm, "
        "and lets dark crimson strike consecrated iron while locking eyes straight onto Henrik Lindholm. "
        + sc(
            "M",
            "person_or_agent",
            "npc_henrik_lindholm",
            100,
            {
                "emotional": "sharp_watchful_scrutiny -> chilled_devastated_judicial_clarity",
                "knowledge_gained": "authenticated_1714_hradcany_chipped_exchequer_die_proving_kral_and_novak_forged_1712_purge",
            },
            "Henrik Lindholm physically verified the 1714 Hradcany chipped minting scar under his own brass loupe",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_ludvik_kral",
            75,
            {
                "emotional": "surgical_predatory_confidence -> venomous_cornered_glacial_fury",
                "knowledge_gained": "lindholm_authenticated_his_1714_hradcany_forgery_and_celeste_swore_blood_oath",
            },
            "Arch-Prefect Kral watched Henrik Lindholm confirm the forged 1714 Hradcany die on open High Conclave record",
        )
        + "\n\nCELESTE\n"
        "By Old-World Witness Blood-Oath, entered on High Conclave record before dawn: April 1714, Hradcany "
        "Exchequer Vault Three. I watched Ludvik Kral lock that exact chipped twin-tower minting chisel into "
        "iron custody beside you, Henrik Lindholm. You signed the brass inventory slate in your own hand. "
        "Look through your glass and tell this dock whether I am lying.\n\n"
        "Lindholm bends slowly over the wax negative with his brass loupe, checks the vernier caliper depth "
        "twice, then straightens in stark silence staring straight across the table at Ludvik Kral.\n\n"
        "LINDHOLM\n"
        "Zero-point-four-two millimeters on the broken right turret. Ludvik, that is the exact Hradcany "
        "Exchequer chisel you and I sealed in April 1714. You and Viktor Novak forged the 1712 Prague purge "
        "ledger yourselves to strip Savannah's 1790 Sanctuary Patent.\n\n"
        "BEATRICE\n"
        "Article Seven authentication stands confirmed by neutral High Seat Assessor Henrik Lindholm! Under "
        "High Conclave Charter Nine, I hereby open immediate Articles of Impeachment against Arch-Prefect "
        "Ludvik Kral and order the instant release of Registrar Owen Gallagher and Attorney Arthur Pendelton!\n\n"
        "Kral's calm patrician mask drops cleanly away as he flicks Celeste's stolen gold Geneva signet "
        "straight back into Viktor Novak's waiting glove and lifts his silver wolf-headed cane high above "
        "the flagstones.\n\n"
        "KRAL\n"
        "You tedious little northern clerk, Henrik. Did you truly think Prague sailed across the Atlantic to "
        "be impeached by a mortal restorer's wax dish? Viktor, cast off the bow hawser with the two lawyers "
        "locked forward! High Seat Guard, clear this dock and leave zero witnesses breathing by six-oh-five!"
    )

    beat_57 = {
        "turn_metadata": {
            "beat_id": 57,
            "scene_title": "Cold Wax and the 1714 Chisel",
            "location_id": "tybee_lazaretto_dock",
            "in_world_timestamp": "2026-11-10T05:56:00Z",
            "in_world_day_label": "Tuesday, Nov 10, 2026 - 5:56 AM",
        },
        "author_simulation": {
            "time_step_duration": "12 minutes",
            "calendar_check": "Advances monotonically +12 minutes from Beat 56 (05:44 -> 05:56 UTC, Tuesday Nov 10, 2026); 4 minutes remaining until Tuesday 6:00 AM Dawn Grand Conclave bell.",
            "why_cut_here": "Cuts on the seismic institutional reversal turning instantly into mortal peril: Lindholm authenticates the 1714 Hradcany forgery on open record and Beatrice opens impeachment, prompting Kral to drop his mask, toss Celeste's gold signet straight back to Novak, order the bow hawser cast off, and unleash his twelve Prague blades.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina, Helena, Marcel, and Celeste want Senior Assessor Henrik Lindholm to authenticate the 1714 Hradcany forgery before six bells; Kral wants every witness silenced and Owen/Arthur abducted before impeachment closes.",
                    "what_if_they_fail": "Kral's twelve blades slaughter the witnesses on Tybee stone and Novak sails Owen and Arthur past the three-mile bar.",
                    "why_now": "Four minutes remain until six o'clock dawn and Kral just ordered his concealed blades onto the quay.",
                },
                "value_charge_flip": "legal_legitimacy: kral_imperial_authority -> exposed_and_impeached_triggering_open_armed_coup",
                "active_opposition_and_clock": "trg_kral_dawn_grand_conclave (6.23h / 6.3h, 4m remaining) and trg_horak_wardroom_key_ledger (0.77h / 1.0h); Kral's coup order and Novak holding Celeste's gold signet racing toward the gangplank.",
                "someone_behaves_badly": "Arch-Prefect Ludvik Kral abandons six centuries of High Seat law the instant his own forgery is proven, tossing Celeste's signet to Novak and ordering mass murder on consecrated stone.",
            },
            "core_problem": "IS: Craft, cold wax, and Celeste's blood-oath shattered Prague's 1712 lie legally, yet Kral refuses to yield and just sent Novak racing up the gangplank holding Celeste's gold signet—the exact Exception 1 counter-flaw in Horak's trigger; SHOULD: Katarina's allies must survive twelve Prague blades and free Owen and Arthur when six bells collide with Novak's signet.",
            "pressure_and_dilemma": "Protecting Helena's physical wax cast so Lindholm can stamp the impeachment decree pulls Katarina directly into steel range while Novak intercepts Horak on the gangplank above.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_kral_dawn_grand_conclave",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_celeste", "npc_beatrice_moreau"],
                    "interaction_or_collision": "6.23h / 6.3h elapsed (4 minutes to 06:00 UTC). Exception 1 (authenticating the 1712 forgery before a neutral quorum) just fired via Helena/Marcel's cold wax + Celeste's 1714 blood-oath + Lindholm's verification—forcing Kral into armed coup.",
                },
                {
                    "trigger_id": "trg_horak_wardroom_key_ledger",
                    "status": "active_latent",
                    "targets": ["npc_jiri_horak"],
                    "interaction_or_collision": "0.77h / 1.0h elapsed. Kral just shouted 'cast off the bow hawser' AND flicked Celeste's gold signet straight back into Novak's fist—priming an imminent collision between Horak's base rule and Exception 1 at six bells!",
                },
            ],
            "who_knows_what": {
                "npc_ludvik_kral": {
                    "knows": [
                        "Henrik Lindholm verified the 0.42mm chipped Hradcany die scar on open record",
                        "Beatrice Moreau opened Articles of Impeachment against him",
                        "Novak has Celeste's gold signet and orders to cast off with Owen and Arthur",
                    ],
                    "falsely_believes": ["His twelve armed Prague blades below deck can butcher everyone on the stone quay before Savannah Port Authority notices"],
                    "hides": ["Cold rage that a twenty-six-year-old mortal restorer dismantled three centuries of Bohemian cover-up"],
                    "must_not_know": ["Gabriel and Raymond are already scaling the stern mooring pilings behind Novak", "Beatrice carries a live Port Authority maritime flare inside her wool coat"],
                },
                "npc_henrik_lindholm": {
                    "knows": [
                        "Ludvik Kral and Viktor Novak forged the 1712 Prague purge ledger using the 1714 Hradcany Exchequer chisel",
                        "Kral just ordered an armed High Seat coup against sitting jurists on consecrated stone",
                    ],
                    "falsely_believes": ["His two Prague co-jurors might hesitate to draw blades on a Senior Geneva Assessor"],
                    "hides": ["Deep cold Nordic outrage drawing his own ceremonial iron marshal rod to guard Beatrice's docket"],
                    "must_not_know": ["Kral's loyalists already pulled short silver blades behind his chair"],
                },
                "npc_helena": {
                    "knows": [
                        "Henrik Lindholm authenticated her and Marcel's cold-wax cast to 0.42 millimeters",
                        "Kral just called armed guards onto the quay to destroy them and the evidence",
                    ],
                    "falsely_believes": ["Snatching the mahogany caliper box and wax cast off the slate keeps the proof safe"],
                    "hides": ["Fierce adrenaline shielding her wax negative behind Marcel's shoulder"],
                    "must_not_know": ["A Prague blade is already lunging straight toward her evidence case from the left brazier"],
                },
                "npc_celeste": {
                    "knows": [
                        "Her blood-oath worked and Henrik Lindholm turned cleanly against Kral",
                        "Viktor Novak just caught her stolen gold Geneva signet and bolted for La Couronne's gangplank",
                    ],
                    "falsely_believes": ["She can catch Novak on the gangplank before Horak bolts the cabin"],
                    "hides": ["Blazing 420-year-old hunter fury drawing her silver rapier clean from her coat lining"],
                    "must_not_know": ["Novak waving her gold signet is about to collide head-on with Katarina's trigger on Horak"],
                },
            },
            "cause_and_effect": "Helena and Marcel present the non-digital cold-wax cast beside Celeste's 1714 Hradcany blood-oath -> Because Henrik Lindholm verifies the 0.42mm chipped Exchequer scar and Beatrice opens High Seat Impeachment -> Kral abandons law, tosses Celeste's signet to Novak, orders the bow hawser cut, and unleashes his twelve Prague blades as six o'clock dawn breaks.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_henrik_lindholm",
                    "obvious_cliche_reaction": "Gasp dramatically and shout 'Betrayal!'",
                    "original_chosen_reaction": "State the exact caliper measurement (0.42 millimeters on the broken right turret) in flat Scandinavian stillness before naming Ludvik Kral's 1714 crime aloud.",
                    "new_light_reframe": "Makes the exposure devastatingly clinical and credible.",
                    "voice_fingerprint_check": "Spare, exact Nordic jurist precision.",
                },
                {
                    "character_id": "npc_ludvik_kral",
                    "obvious_cliche_reaction": "Deny the proof frantically and beg for a recount.",
                    "original_chosen_reaction": "Drop the statesman mask in one cold beat, toss Celeste's signet smoothly to Novak, and call his blades to erase every witness before 6:05 AM.",
                    "new_light_reframe": "Proves that ancient power never surrenders cleanly without a real fight and real cost.",
                    "voice_fingerprint_check": "Chillingly aristocratic Bohemian command.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seeing Henrik Lindholm validate Helena and Marcel's craft without a single compelled word on the panel proves Gabriel's midnight challenge right—and now steel decides who lives past sunrise.",
                    "whole_life_pressure": "Four minutes to six bells; Novak is already sprinting toward La Couronne's gangplank holding Celeste's stolen gold signet.",
                    "sensory_perceptions": {
                        "sight": "Dark red blood pooling bright inside Beatrice's iron bowl beside Marcel's brass vernier scale as hatch doors slam open aboard La Couronne.",
                        "hearing": "Heavy boots pounding up from La Couronne's forward hold and steel rasping out of leather sheaths.",
                        "touch_and_kinesthetics": "Warm brass edge of the 1712 medallion solid under her left fingertips.",
                        "smell": "Fresh copper blood, kerosene, and warm beeswax.",
                        "taste": "Salt dawn wind.",
                    },
                    "triggered_memories": ["Standing behind chalk in Factors Walk twelve hours ago waiting on one exact spoken line—now watching Horak's six-bell trigger rush toward Novak's signet."],
                    "emotions": {
                        "surface_emotion": "razor_cold_combat_clarity",
                        "hidden_underlying_emotion": "fierce_protective_urgency_toward_helena_marcel_owen_and_arthur",
                    },
                    "needs": ["Trigger Owen Gallagher's 'Scot-1790-Four' release code when Horak freezes between six bells and Novak's gold signet", "Keep Helena's cold-wax cast intact"],
                    "intentions": "Await player move as six bells ring across Tybee Dock.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Craftsman's triumph turns instantly into fierce protective nerve as Prague hatches fly open.",
                    "whole_life_pressure": "Must keep the cold-wax negative from melting or cracking if a brazier tips over.",
                    "sensory_perceptions": {
                        "sight": "Black-coated Prague blades spilling out onto La Couronne's teak rail.",
                        "hearing": "Kral's silver cane cracking hard against limestone.",
                        "touch_and_kinesthetics": "Mahogany caliper box clutched tight against her coat.",
                        "smell": "Kerosene and brine.",
                        "taste": "Dry dawn air.",
                    },
                    "triggered_memories": ["Grabbing her 1790 brass seal inside Bull Street studio before Novak could touch it."],
                    "emotions": {
                        "surface_emotion": "steady_defiant_alertness",
                        "hidden_underlying_emotion": "sharp_fear_for_marcel_and_arthur_channeled_into_action",
                    },
                    "needs": ["Keep the cold-wax cast and 1712 medallion out of Kral's reach", "Watch the gangplank for Owen and Arthur"],
                    "intentions": "Snap the mahogany box closed and stay behind Beatrice's iron bench beside Marcel.",
                    "internal_monologue": "Lindholm saw it—0.42 millimeters! Keep this wax safe no matter what happens in the next four minutes.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries of wounded pride ignite into lethal swordsmanship seeing Novak sprint away with her signet.",
                    "whole_life_pressure": "Fresh cut across her right palm drips warm inside her rapier glove.",
                    "sensory_perceptions": {
                        "sight": "Viktor Novak's black coat flashing up the wooden gangplank clutching her gold signet.",
                        "hearing": "Beatrice shouting for the quay bench to hold.",
                        "touch_and_kinesthetics": "Familiar balanced silver rapier hilt locking solid into her bloodied grip.",
                        "smell": "Blood, French iris, and salt marsh.",
                        "taste": "Iron.",
                    },
                    "triggered_memories": ["Swearing her blood-truce in Forsyth parlor and taking Novak's blade across her collarbone at River Street Exchange."],
                    "emotions": {
                        "surface_emotion": "deadly_aristocratic_focus",
                        "hidden_underlying_emotion": "icy_exhilaration_about_to_collect_her_signet_from_novaks_heart",
                    },
                    "needs": ["Cut down Viktor Novak before he closes the gangplank", "Keep Katarina and Helena alive long enough for Lindholm to stamp the decree"],
                    "intentions": "Vault straight after Novak toward the gangplank the second six bells chime.",
                    "internal_monologue": "Mine, Viktor. My signet, my collarbone scar, and my blood on Beatrice's iron. You are not leaving this dock breathing.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_jiri_horak",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Kral's shouted 'cast off' order right as the deck clock hits 5:59 AM ignites trg_horak_wardroom_key_ledger at peak strength.",
                    "whole_life_pressure": "Stiff knee twinges as he wrenches the forward chart cabin bolt open.",
                    "sensory_perceptions": {
                        "sight": "Ship's brass deck bell gleaming in first sunrise light beside Owen Gallagher and Arthur Pendelton stepping blinking out of the cabin.",
                        "hearing": "Kral's distant shout to cast off the bow hawser.",
                        "touch_and_kinesthetics": "Heavy leather roll-call ledger gripped hard under his arm.",
                        "smell": "Diesel and sunrise brine.",
                        "taste": "Cold salt air.",
                    },
                    "triggered_memories": ["Refusing to sail undocumented freight out of Hamburg without an inked quay signature."],
                    "emotions": {
                        "surface_emotion": "stubborn_bohemian_indignation",
                        "hidden_underlying_emotion": "relief_getting_the_two_old_lawyers_out_into_clean_daylight",
                    },
                    "needs": ["March Owen and Arthur straight down the gangplank at six bells for Beatrice's signed roll-call receipt"],
                    "intentions": "Step onto the upper gangplank ahead of Owen and Arthur right as the ship's brass bell strikes six.",
                    "internal_monologue": "Cast off before six-bell roll call? Over my dead ledger! Come along, gentlemen, straight down the planks into Magistrate Moreau's sight before these madmen untie my bow line.",
                    "offscreen_activity": "Aboard La Couronne's deck, hearing Kral shout to cast off at 5:59 AM, Quartermaster Jiri Horak unlocks the forward chart cabin and marches Owen Gallagher and Arthur Pendelton straight onto the upper gangplank just as the brass bell prepares to ring six.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_57_script},
        "player_handoff": {
            "active_dilemma": "Henrik Lindholm verified the 0.42mm 1714 Hradcany forgery and Beatrice opened impeachment, yet Arch-Prefect Kral just tossed Celeste's stolen gold signet straight back to Novak, ordered the bow hawser cast off, and unleashed twelve Prague blades as six o'clock dawn arrives.",
            "prompt": "Advancing four minutes to Tuesday 6:00 AM sharp as La Couronne's brass bell strikes six, Horak marches Owen and Arthur onto the gangplank straight into Viktor Novak flashing Celeste's gold signet, and Gabriel and Raymond surge up from the mooring pilings, how do you break the gangplank trigger collision and rescue Owen and Arthur?",
        },
    }

    # =========================================================================
    # BEAT 58: Tybee Lazaretto Dock & Gangplank - Six Bells and the Geneva Signet (CLIMAX COLLISION)
    # =========================================================================
    move_58 = (
        "Advance four minutes to Tuesday dawn at 6:00 AM sharp as crimson sunrise breaks over Tybee Marsh and "
        "La Couronne's brass deck bell rings six loud strokes. Watching Quartermaster Jiri Horak's six-bell "
        "roll-call trigger fire live as he marches Owen Gallagher and Arthur Pendelton onto the upper gangplank, "
        "only to collide head-on with Viktor Novak vaulting up the planks and flashing Celeste's stolen gold "
        "Geneva signet straight into Horak's eyes under emergency Prague boarding authority, I hold my nerve "
        "amid flashing steel as Gabriel and Raymond burst up from the stern pilings, lock eyes straight up the "
        "gangplank with Owen Gallagher, and shout clearly across the clash for Owen to call his Edinburgh "
        "registry code aloud into Horak's face right now so Horak snaps completely free of every compulsion."
    )

    beat_58_script = (
        "EXT. TYBEE LAZARETTO QUARANTINE DOCK - SUNRISE (TUESDAY, 6:00 AM)\n\n"
        "CLANG! Six brass dawn strokes ring across red-lit marsh water. Jiri Horak marches Owen Gallagher and "
        "Arthur Pendelton swiftly onto the upper gangplank clutching his leather clipboard, right as Viktor "
        "Novak leaps halfway up the wooden ramp thrusting Celeste's gleaming gold Geneva signet inches from "
        "Horak's eyes. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_horak_wardroom_key_ledger",
            100,
            {
                "activation_status": "firing -> expired",
                "cause_summary": "Six-bell base rule collided head-on with Novak waving Celeste's gold signet (Exception 1), then dissolved cleanly when Owen Gallagher barked 'Scot-1790-Four' (Exception 2)",
            },
            "trg_horak_wardroom_key_ledger fired on six bells, collided with Novak's signet, and snapped completely free on Owen's Edinburgh code",
            trigger_id="trg_horak_wardroom_key_ledger",
            targets=["npc_jiri_horak"],
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_jiri_horak",
            75,
            {
                "emotional": "crisp_obsessive_manifest_pride -> fierce_clear_headed_bohemian_defiance",
                "psychological_defense": "compulsion_dissolved_cleanly_mortal_conscience_fully_restored",
            },
            "Owen's 'Scot-1790-Four' snapped Jiri Horak completely free of compulsion so he chose freely to shove both hostages to safety",
        )
        + "\n\nHORAK\n"
        "Six bells sharp, Mister Novak! Magistrate Moreau gets her inked roll-call receipt on open stone "
        "before anybody touches my bow hawser!\n\n"
        "NOVAK\n"
        "Look at the gold seal in my glove, Horak! Emergency Geneva High Seat Sequestration! Turn both "
        "civilians around and dead-bolt the chart cabin before I cut your throat right beside them!\n\n"
        "Horak freezes dead mid-stride on the timber slats, one boot planted toward the dock while his hand "
        "twitches back toward his brass cabin key ring. Below the stern rail, Gabriel and Raymond vault up "
        "from the quarantine pilings straight onto the lower quay planks as Katarina's crisp cue cuts over "
        "the ringing steel.\n\n"
        "OWEN\n"
        "My Edinburgh archive registry code is Scot-1790-Four, Mister Horak! Look at the silver knife that "
        "man is pulling on two unarmed lawyers in broad daylight and decide what kind of sailor you are!\n\n"
        "A stark, clean blink clears Horak's face instantly. Staring at Novak's drawn vervain-slick stiletto "
        "inches from Arthur Pendelton's tweed chest, Horak shoves both old men firmly down the wooden ramp "
        "toward Gabriel and Raymond, wrenches the heavy iron gangplank lock-pin free, and hurls it straight "
        "into the Savannah River.\n\n"
        "HORAK\n"
        "To hell with Prague's gold! Run down the planks, gentlemen! Nobody stabs gray-haired lawyers on my "
        "manifest! Get your hands off them, Novak!\n\n"
        "ARTHUR\n"
        "Keep moving, Owen, watch the slick timber cleats! Thank you, Mister Horak, I will testify personally "
        "in Chatham County court that you behaved like an honest seaman when the knives came out!\n\n"
        "RAYMOND\n"
        "Right here, Mister Gallagher! Grab my wool coat, Mister Pendelton, straight behind the stone pilings "
        "out of the line of steel! Marcel, cover the left steps and keep your shoulder tucked clear of the "
        "brazier smoke!\n\n"
        "GABRIEL\n"
        "Owen and Arthur are clear on Savannah stone! Katarina, watch the brazier wall, four Prague blades "
        "just broke Beatrice's chalk line heading straight for Helena's wax box! Viktor, your hostage boat "
        "just lost its gangplank, come down here and face me!"
    )

    beat_58 = {
        "turn_metadata": {
            "beat_id": 58,
            "scene_title": "Six Bells and the Geneva Signet",
            "location_id": "tybee_lazaretto_dock",
            "in_world_timestamp": "2026-11-10T06:00:00Z",
            "in_world_day_label": "Tuesday, Nov 10, 2026 - 6:00 AM",
        },
        "author_simulation": {
            "time_step_duration": "4 minutes",
            "calendar_check": "Advances monotonically +4 minutes from Beat 57 (05:56 -> 06:00 UTC, Tuesday Nov 10, 2026); exact 6:00 AM Dawn deadline of trg_kral_dawn_grand_conclave.",
            "why_cut_here": "Cuts the instant the dual-exception trigger collision aboard La Couronne's gangplank resolves cleanly—freeing Horak's mind, getting Owen Gallagher and Arthur Pendelton safely off the ship into Raymond's hands, and pivoting straight into Beat 59's lethal sunrise clash over Helena's physical wax proof.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants Horak freed and Owen/Arthur off La Couronne before Novak dead-bolts them; Novak wants to use Celeste's stolen gold signet to force Horak back below deck.",
                    "what_if_they_fail": "Novak kills Horak or drags Owen and Arthur back into the hold as La Couronne cuts her bow line.",
                    "why_now": "La Couronne's brass bell just struck 6:00 AM dawn, colliding all three conditional clauses on the wooden gangplank.",
                },
                "value_charge_flip": "hostage_control: novak_shipboard_leverage -> hostages_freed_on_savannah_stone_while_blades_converge_on_evidence",
                "active_opposition_and_clock": "trg_kral_dawn_grand_conclave (6.3h / 6.3h — DAWN HIT!) and trg_horak_wardroom_key_ledger (firing -> collided -> expired_explicitly); four Prague blades charging Helena's mahogany wax box.",
                "someone_behaves_badly": "Novak threatens to slit his own faithful Bohemian quartermaster's throat on the gangplank in front of two elderly civilians.",
            },
            "core_problem": "IS: Owen and Arthur are free on Savannah stone and zero mortals remain under compulsion anywhere in Georgia, yet Novak is leaping down off the gangplank and four Prague blades just crossed Beatrice's chalk line toward Helena's cold-wax proof; SHOULD: Saving the physical evidence and ending Novak and Kral's coup will cost real blood.",
            "pressure_and_dilemma": "Stopping Novak's lunge and Kral's blades simultaneously forces Katarina, Gabriel, Celeste, and Marcel to pay permanent physical scars rather than walking away clean.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_kral_dawn_grand_conclave",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_celeste", "npc_beatrice_moreau"],
                    "interaction_or_collision": "6.3h / 6.3h — Exact Tuesday 6:00 AM Dawn threshold! Kral's armed coup is actively colliding with Beatrice and Lindholm's open impeachment record.",
                },
                {
                    "trigger_id": "trg_horak_wardroom_key_ledger",
                    "status": "expired_explicitly",
                    "targets": ["npc_jiri_horak"],
                    "interaction_or_collision": "Six-bell dawn base rule fired -> collided head-on with Novak flashing Celeste's stolen gold Geneva signet (Exception 1) freezing Horak mid-stride -> Owen Gallagher shouted 'Scot-1790-Four' (Exception 2) dissolving the compulsion completely so Horak's own uncompelled conscience freed both hostages!",
                },
            ],
            "who_knows_what": {
                "npc_jiri_horak": {
                    "knows": [
                        "His head cleared completely the instant Owen Gallagher shouted 'Scot-1790-Four'",
                        "Viktor Novak drew a silver blade on two unarmed civilians and threatened his throat",
                        "He shoved Owen and Arthur safely into Raymond's arms and threw the gangplank pin into the river",
                    ],
                    "falsely_believes": ["He merely shook off panic at the exact right moment to do his duty as a decent sailor"],
                    "hides": ["Fierce stubborn relief watching both old gentlemen reach solid stone"],
                    "must_not_know": ["Katarina had ever planted a supernatural six-bell rule on him"],
                },
                "npc_viktor_novak": {
                    "knows": [
                        "Horak defied his gold signet and freed Owen and Arthur straight onto Tybee stone",
                        "Gabriel just surged onto the dock blocking the gangplank base",
                    ],
                    "falsely_believes": ["If he destroys Helena's cold-wax cast and 1712 medallion right now, Henrik Lindholm loses physical proof and Kral's blades win the morning"],
                    "hides": ["Blazing murderous panic realizing his entire 300-year Prague empire is collapsing in four minutes"],
                    "must_not_know": ["Celeste is already flanking his blind side with a drawn silver rapier aiming straight for his chest"],
                },
                "npc_owen_gallagher": {
                    "knows": [
                        "Calling out 'Scot-1790-Four' seemed to wake Quartermaster Horak's decency right on the gangplank",
                        "Raymond Cleary and Arthur Pendelton are beside him on solid Savannah limestone",
                    ],
                    "falsely_believes": ["Horak simply respected lawful Edinburgh civil registry credentials over Novak's piracy"],
                    "hides": ["Pounding adrenaline clutching Arthur's wool elbow tightly behind the stone pilings"],
                    "must_not_know": ["His Edinburgh seal code was Exception 2 of a supernatural behavioral trigger"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Owen and Arthur are off La Couronne alive",
                        "Four Prague blades just broke the chalk line heading straight for Helena's mahogany box while Novak dives down off the ramp",
                    ],
                    "falsely_believes": ["He can intercept Novak's lunge cleanly before Novak reaches Helena's table"],
                    "hides": ["Zero hesitation stepping straight into silver steel so Katarina and Celeste get the finishing angle"],
                    "must_not_know": ["Novak's hidden second wrist-blade is aimed straight beneath his left ribcage"],
                },
            },
            "cause_and_effect": "Six bells strike firing trg_horak_wardroom_key_ledger right as Novak waves Celeste's gold signet (Exception 1) -> Because Katarina cues Owen Gallagher to bark 'Scot-1790-Four' (Exception 2) snapping Horak cleanly free -> Horak rescues Owen and Arthur and drops the gangplank pin, driving a desperate Novak and four Prague blades straight at Helena's wax evidence.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_jiri_horak",
                    "obvious_cliche_reaction": "Stay mechanically obedient until Katarina personally waves her hand.",
                    "original_chosen_reaction": "Freeze cleanly on the trigger collision, wake completely to his own mortal conscience on Owen's Edinburgh code, and choose freely to shove both civilians to safety and throw the gangplank pin into the river.",
                    "new_light_reframe": "Proves free human decency finishes the rescue once the supernatural leash snaps.",
                    "voice_fingerprint_check": "Blunt, rough-edged Bohemian quartermaster defiance.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "obvious_cliche_reaction": "Cower quietly behind Arthur.",
                    "original_chosen_reaction": "Stand straight in front of a drawn stiletto, bark his Edinburgh archive seal code like a weapon, and challenge Horak's seamanship straight to his face.",
                    "new_light_reframe": "Turns an ordinary mortal archivist into a genuine co-hero of the finale.",
                    "voice_fingerprint_check": "Sharp, fearless Edinburgh bureaucratic pride.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Horak choose decency on his own after the trigger snaps dissolves the last shadow of her old belief that only compulsion keeps people safe.",
                    "whole_life_pressure": "Four Prague blades are closing on Helena's cold-wax cast and Viktor Novak is diving straight down the gangplank toward Gabriel.",
                    "sensory_perceptions": {
                        "sight": "Red sunrise gleaming off drawn silver blades crossing Beatrice's white chalk line toward Helena and Marcel.",
                        "hearing": "Heavy iron gangplank pin splashing deep into the river below.",
                        "touch_and_kinesthetics": "Cool dawn wind tearing across her coat hem as she pivots toward Helena's evidence table.",
                        "smell": "Kerosene smoke, wet limestone, and salt marsh.",
                        "taste": "Brine.",
                    },
                    "triggered_memories": ["Standing on Bull Street Monday night realizing she would rather bleed herself than let Novak touch Helena's hands."],
                    "emotions": {
                        "surface_emotion": "fierce_kinetic_resolve",
                        "hidden_underlying_emotion": "total_unhesitating_loyalty_ready_to_catch_silver_with_her_own_hand",
                    },
                    "needs": ["Intercept the Prague blade lunging toward Helena's cold-wax cast", "Let Beatrice and Lindholm seal the coup before Kral escapes"],
                    "intentions": "Await player move for the decisive four-minute sunrise clash on Tybee stone.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Zero self-preservation left when shielding Katarina, Helena, and the freed hostages from Novak.",
                    "whole_life_pressure": "Still carries Monday night's faint silver scar along his left shoulder.",
                    "sensory_perceptions": {
                        "sight": "Viktor Novak leaping down off the wooden ramp with silver steel low in both fists.",
                        "hearing": "Celeste's boots ringing swift across wet stone five paces to his left.",
                        "touch_and_kinesthetics": "Oiled steel hilt steady inside his right palm.",
                        "smell": "Marsh brine and iron.",
                        "taste": "Cold sunrise air.",
                    },
                    "triggered_memories": ["Taking Novak's first vervain slash outside Bull Street so Marcel could bring Helena's seal out intact."],
                    "emotions": {
                        "surface_emotion": "iron_protective_command",
                        "hidden_underlying_emotion": "quiet_certainty_that_celeste_will_finish_novak_if_he_pins_novaks_wrist",
                    },
                    "needs": ["Lock Novak's blade arm long enough for Celeste's rapier to reach Novak's chest", "Keep Novak off Helena's table"],
                    "intentions": "Step straight into Viktor Novak's diving slash to trap his right wrist.",
                    "internal_monologue": "He wants the wax cast. Step inside his reach, pin his wrist, and let Celeste take back her gold.",
                },
                {
                    "character_id": "npc_jiri_horak",
                    "entity_type": "human",
                    "unconscious_effects": "Complete mental clarity fuels stubborn anger at Prague's cruelty.",
                    "whole_life_pressure": "Left knee throbs fiercely bracing against the wooden gangplank rail.",
                    "sensory_perceptions": {
                        "sight": "Owen Gallagher and Arthur Pendelton ducking safely behind the stone pilings beside Raymond.",
                        "hearing": "Steel clashing hard across the limestone quay below.",
                        "touch_and_kinesthetics": "Warm brass cabin keys dropped loose into the river mud.",
                        "smell": "Diesel and sunrise salt.",
                        "taste": "Sharp adrenaline.",
                    },
                    "triggered_memories": ["Swearing thirty years ago in Prague never to ferry kidnapped men across open sea."],
                    "emotions": {
                        "surface_emotion": "fierce_blunt_resolve",
                        "hidden_underlying_emotion": "deep_unburdened_relief_that_both_old_men_made_it_off_his_deck",
                    },
                    "needs": ["Stay clear of the flashing steel and testify truthfully to Port Authority"],
                    "intentions": "Bar the upper deck hatch behind him so no remaining deckhands join Novak's madness.",
                    "internal_monologue": "Two old lawyers on solid ground and the gangplank pin at the bottom of the river. Lock the hatch, Jiri, and let Savannah law sort the rest.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries of incorruptible Savannah magistrate authority ignite into decisive force.",
                    "whole_life_pressure": "Must protect Senior Assessor Henrik Lindholm and the iron impeachment ledger from Kral's loyalists.",
                    "sensory_perceptions": {
                        "sight": "Kral's blades crossing her consecrated white chalk line.",
                        "hearing": "Six bells echoing off Tybee Light across the water.",
                        "touch_and_kinesthetics": "Cold brass ring of the Savannah Port Authority maritime flare ready in her left fist.",
                        "smell": "Kerosene and gun-primer sulfur.",
                        "taste": "Salt dawn.",
                    },
                    "triggered_memories": ["Standing behind chalk in Factors Walk swearing Prague would never break a Savannah sanctuary."],
                    "emotions": {
                        "surface_emotion": "blazing_judicial_command",
                        "hidden_underlying_emotion": "cold_satisfaction_about_to_summon_port_authority_cutters_into_krals_face",
                    },
                    "needs": ["Fire the red maritime flare bringing Savannah Port Authority cutters into the channel", "Guard Henrik Lindholm's docket"],
                    "intentions": "Pull the brass flare pin straight skyward the instant steel meets steel on the stone quay.",
                    "internal_monologue": "You broke consecrated chalk in daylight, Ludvik. Let us see how brave Prague's High Seat looks with two Georgia Port Authority cutters shining floodlights across your hull.",
                    "offscreen_activity": "At the edge of the consecrated bench, Magistrate Beatrice Moreau steps beside Henrik Lindholm with her iron marshal blade drawn and primes her Savannah Port Authority red maritime flare.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_58_script},
        "player_handoff": {
            "active_dilemma": "Owen Gallagher and Arthur Pendelton are safe on Savannah stone and Horak's compulsion is completely gone, yet Viktor Novak is diving off the ramp straight toward Gabriel and Helena's cold-wax cast as four Prague blades surge across Beatrice's chalk line.",
            "prompt": "Advancing four minutes across the decisive sunrise clash on Tybee stone (6:00 AM -> 6:04 AM), how do you shield Helena's wax cast, stand with Gabriel, Celeste, and Marcel through the real blood price of the fight, and force Arch-Prefect Kral's final surrender?",
        },
    }

    # =========================================================================
    # BEAT 59: Tybee Lazaretto Conclave Stone - The Blood Price on Tybee Stone
    # =========================================================================
    move_59 = (
        "Advancing four brutal minutes to Tuesday, 6:04 AM as full sunrise breaks across Tybee Lazaretto Dock, "
        "I throw myself straight across Helena's evidence slate without hesitation, catching a Prague guard's "
        "lunging silver edge directly across my open left palm to wrench the blade out of his grip before it "
        "can shatter the cold-wax negative. Holding the line beside Marcel as he tackles a second Prague blade "
        "clean off the timber pilings into the salt marsh at the cost of his shoulder and his shattered mahogany "
        "caliper box, I watch Gabriel lock Viktor Novak's wrist through a deep silver rib wound so Celeste can "
        "drive her rapier cleanly through Novak's heart and tear her gold Geneva signet back off his cooling "
        "hand, just as Beatrice's crimson maritime flare erupts overhead bringing Port Authority sirens across "
        "the channel straight onto Arch-Prefect Ludvik Kral."
    )

    beat_59_script = (
        "EXT. TYBEE LAZARETTO QUARANTINE DOCK - SUNRISE (TUESDAY, 6:04 AM)\n\n"
        "A red maritime flare splits the golden sky as sirens wail. Katarina catches silver across her open left "
        "palm saving Helena's wax cast while Marcel tackles a guard off the timber, shattering his 1890s box. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            75,
            {
                "medical_injury": "deep_permanent_silver_slash_across_open_left_palm",
                "emotional": "fierce_kinetic_resolve -> steady_bloodied_unbreakable_sovereignty",
            },
            "Katarina caught a Prague silver blade across her open left palm to save Helena's cold-wax proof intact",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_marcel",
            75,
            {
                "medical_injury": "hard_sprained_shoulder_and_shattered_1890s_mahogany_caliper_box",
                "emotional": "blunt_unforgiving_solidarity -> bruised_fierce_savannah_pride",
            },
            "Marcel tackled a Prague blade into the marsh, spraining his shoulder and losing his 1890s caliper box to save Helena's wax cast",
        )
        + sc(
            "W",
            "person_or_agent",
            "npc_viktor_novak",
            100,
            {
                "vital_status": "permanently_deceased_silver_heart_strike_on_tybee_stone",
                "emotional": "glacial_triumphant_cruelty -> lifeless_silence",
            },
            "Celeste drove silver cleanly through Viktor Novak's heart while Gabriel pinned Novak's wrist through a deep rib slash",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            75,
            {
                "medical_injury": "deep_permanent_silver_rib_and_forearm_gash",
                "emotional": "iron_protective_command -> winded_fierce_devotion",
            },
            "Gabriel absorbed Novak's deep silver rib thrust to pin Novak's arm long enough for Celeste's killing strike",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            75,
            {
                "emotional": "deadly_aristocratic_focus -> cold_bloodied_vindication",
                "social_relational": "reclaimed_geneva_signet_from_dead_novak_under_pending_90_day_audit",
            },
            "Celeste slew Viktor Novak permanently and wrenched her gold Geneva Envoy Signet back out of his dead fist",
        )
        + "\n\nGabriel presses stained linen to a deep silver rib gash as Novak falls lifeless and Celeste pulls "
        "her gold signet from Novak's fist.\n\n"
        "CELESTE\n"
        "Four hundred and fifty years of Prague arrogance finished in four minutes on Georgia limestone. "
        "Keep breathing on that bollard, Gabriel; that rib cut went deep enough to scar through next century, "
        "and my signet feels far heavier back inside my own glove.\n\n"
        "GABRIEL\n"
        "Save the medical chart, Celeste. I held his wrist straight long enough for your silver to find his "
        "heart, and Novak is never laying a finger on Savannah again. Katarina, let Helena tie that scarf "
        "tight over your left palm right now.\n\n"
        "HELENA\n"
        "Katarina, your left palm is split straight across the lifeline, hold still while I knot my silk "
        "scarf around it! Marcel, stop grinning in the marsh mud and hold your sprained shoulder quiet; "
        "Raymond has Owen and Arthur safe behind the stone wall and my cold-wax cast is completely unbroken!\n\n"
        "MARCEL\n"
        "My grandfather's 1890s mahogany box is firewood, Helena, yet Prague's hitter is swallowing salt mud "
        "and our wax proof survived without a scratch. Worth every bruise.\n\n"
        "Henrik Lindholm steps before Beatrice's bench as Port Authority floodlights sweep the quay.\n\n"
        "LINDHOLM\n"
        "Drop your cane, Ludvik. Viktor Novak lies dead in lawful self-defense, Beatrice's maritime cutters "
        "are three hundred yards off your bow, and your guard just surrendered rather than expose Europe to "
        "Georgia daylight. Madame Celeste, Geneva restores your desk only after a strict ninety-day High "
        "Council audit over your Savannah warrant breach.\n\n"
        "Chained in consecrated iron, Arch-Prefect Ludvik Kral locks eyes onto Katarina's bleeding palm. "
        + sc(
            "M",
            "person_or_agent",
            "npc_ludvik_kral",
            100,
            {
                "freedom_status": "stripped_of_arch_prefect_authority_and_bound_in_consecrated_iron",
                "emotional": "venomous_cornered_glacial_fury -> chilling_defeated_malice",
            },
            "Arch-Prefect Kral was stripped of authority and bound in consecrated iron after his Tybee coup failed",
        )
        + "\n\nKRAL\n"
        "Well struck, Katarina Petrova. You killed Prague's western inquisitor and broke my chair in front "
        "of Henrik Lindholm. Enjoy that fresh silver scar across your palm while you can. Wait until Vienna's "
        "Seven-House Directorate discovers what Viktor Novak buried inside the missing second half of "
        "Savannah's 1790 Founder's Ledger before he died."
    )

    beat_59 = {
        "turn_metadata": {
            "beat_id": 59,
            "scene_title": "The Blood Price on Tybee Stone",
            "location_id": "tybee_lazaretto_dock",
            "in_world_timestamp": "2026-11-10T06:04:00Z",
            "in_world_day_label": "Tuesday, Nov 10, 2026 - 6:04 AM",
        },
        "author_simulation": {
            "time_step_duration": "4 minutes",
            "calendar_check": "Advances monotonically +4 minutes from Beat 58 (06:00 -> 06:04 UTC, Tuesday Nov 10, 2026); sunrise clash resolved on Tybee Lazaretto stone.",
            "why_cut_here": "Cuts on the irreversible climax verdict carrying permanent scars across every single faction—Novak permanently dead, Kral stripped and bound in iron, permanent silver scars on Katarina's palm and Gabriel's ribs, Marcel's sprained shoulder and shattered 1890s caliper box, Celeste's 90-day Geneva audit penalty, and Kral's chilling final warning pointing toward Vienna's Seven-House Directorate.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina's coalition wants to preserve the physical cold-wax cast and end Prague's coup; Novak and Kral want the evidence destroyed and witnesses silenced.",
                    "what_if_they_fail": "Novak destroys the 1712 medallion and wax cast, turning Savannah into an open Old-World massacre.",
                    "why_now": "Blades are inside Beatrice's chalk circle at 6:04 AM as Savannah Port Authority cutters surge into the channel.",
                },
                "value_charge_flip": "prague_threat: lethal_coup_in_motion -> novak_dead_and_kral_chained_at_steep_permanent_blood_cost",
                "active_opposition_and_clock": "trg_kral_dawn_grand_conclave (6.37h / 6.3h — coup crushed on stone, awaiting formal High Seat gavel decree); Port Authority cutters approaching 300 yards out.",
                "someone_behaves_badly": "Even chained in consecrated iron, Ludvik Kral refuses grace and plants a venomous final parting barb about Vienna's Seven-House Directorate and the missing second half of Savannah's 1790 Founder's Ledger.",
            },
            "core_problem": "IS: Prague's coup lies broken in blood and Port Authority sirens, yet victory left lasting scars on Katarina, Gabriel, Marcel, and Celeste—and Kral just named a deeper European creditor behind 1790; SHOULD: Beatrice Moreau and Henrik Lindholm must now seal the official sunrise decree cleanly on open record before Port Authority reaches the quay.",
            "pressure_and_dilemma": "Katarina bled real silver to save Helena's craft and watched Novak die permanently; now she must hold steady through the formal sunrise gavel while tending Gabriel's deep rib wound and Marcel's bruised shoulder.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_kral_dawn_grand_conclave",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_celeste", "npc_beatrice_moreau"],
                    "interaction_or_collision": "6.37h / 6.3h. Armed coup defeated; Novak deceased and Kral shackled. Ready for Beat 60's formal joint High Seat Acquittal & Impeachment stamp to expire the trigger cleanly.",
                }
            ],
            "who_knows_what": {
                "npc_ludvik_kral": {
                    "knows": [
                        "Viktor Novak is permanently dead on Tybee stone",
                        "He is stripped of Arch-Prefect authority and bound in Beatrice's consecrated iron",
                        "Vienna's Seven-House Directorate still holds the missing half of Savannah's 1790 Founder's Ledger",
                    ],
                    "falsely_believes": ["Vienna's Directorate will crush Katarina within thirty days where Prague failed"],
                    "hides": ["Cold spite watching Katarina wrap Helena's scarf around her permanently scarred palm"],
                    "must_not_know": ["Helena's own Savannah ancestor watermarked that exact 1790 Founder's Charter"],
                },
                "npc_henrik_lindholm": {
                    "knows": [
                        "Kral's coup collapsed under Beatrice's maritime flare and lawful self-defense",
                        "Celeste faces a mandatory 90-day Geneva High Council audit despite reclaiming her signet",
                    ],
                    "falsely_believes": ["Extraditing Kral to Geneva finishes the Savannah crisis cleanly"],
                    "hides": ["Grave professional respect for Katarina catching silver bare-handed—open-handed—to protect a mortal's wax proof"],
                    "must_not_know": ["Vienna's Director Alois Gruber already transmitted an encrypted 30-day Continental Lineage Audit cipher to Beatrice's harbor desk"],
                },
                "npc_celeste": {
                    "knows": [
                        "Viktor Novak is permanently dead by her own silver rapier and her gold Geneva signet sits back in her glove",
                        "Henrik Lindholm just slapped her with a 90-day Geneva High Council audit",
                    ],
                    "falsely_believes": ["She can survive the 90-day Geneva audit alone through sheer aristocratic leverage"],
                    "hides": ["Fierce stung pride knowing Geneva will demand Katarina Petrova's open testimony to clear her name"],
                    "must_not_know": ["Lindholm is already drafting a formal Geneva co-signatory summons naming Katarina as her key exonerating witness"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Novak is dead, Owen and Arthur are unharmed, and Helena's wax cast survived unbroken",
                        "His deep silver rib slash will leave a permanent scar and slow him down for days",
                    ],
                    "falsely_believes": ["Katarina's hand wound is cleaner than his rib wound until he sees the crimson soaking her cuff"],
                    "hides": ["Deep quiet awe realizing she never once looked for a back door during four minutes of lethal steel"],
                    "must_not_know": ["How fiercely Vienna's Seven-House Directorate will react once Kral's ship cables Europe"],
                },
                "npc_helena": {
                    "knows": [
                        "Katarina took a silver blade straight across her left palm to shield the cold-wax negative",
                        "Marcel sprained his shoulder and lost his grandfather's 1890s mahogany box tackling a Prague blade off the dock",
                    ],
                    "falsely_believes": ["Wrapping Katarina's hand in her silk scarf stops the bleeding fast enough to get through Beatrice's decree"],
                    "hides": ["Shaken fierce loyalty realizing this five-hundred-year-old woman just bled permanent silver scars for her craft"],
                    "must_not_know": ["Her own family surname hides in a 1790 watermark beside Vienna's Seven Houses"],
                },
            },
            "cause_and_effect": "Katarina catches silver across her left palm, Marcel sacrifices his 1890s box and shoulder, and Gabriel absorbs a deep rib thrust so Celeste kills Viktor Novak permanently -> Because Beatrice's red flare brings Port Authority cutters into the channel -> Kral's remaining guard surrenders and Kral is chained in consecrated iron, dropping his ominous warning about Vienna's Seven-House Directorate.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Celebrate heroically and hug Gabriel.",
                    "original_chosen_reaction": "Prise her gold signet coldly out of Novak's dead fingers, note clinically that Gabriel's rib wound will scar for a century, and absorb Lindholm's 90-day audit without flinching.",
                    "new_light_reframe": "Maintains HBO unsentimental elegance right at the height of mortal danger.",
                    "voice_fingerprint_check": "Icy, lethal, zero-fluff Geneva envoy precision.",
                },
                {
                    "character_id": "npc_ludvik_kral",
                    "obvious_cliche_reaction": "Scream incoherently while dragged away.",
                    "original_chosen_reaction": "Stand calm inside iron chains, compliment Katarina's strike coldly, and plant the exact Season 2 hook naming Vienna's Seven-House Directorate and the missing half of the 1790 ledger.",
                    "new_light_reframe": "Makes Kral remain formidably dignified even in total ruin.",
                    "voice_fingerprint_check": "Unshaken six-hundred-year-old Bohemian iron.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Stinging silver heat across her open left palm feels brutally real—the first permanent mark in centuries earned defending chosen people instead of fleeing them.",
                    "whole_life_pressure": "Port Authority cutters are closing in fast; Beatrice needs twenty minutes of quiet stone to seal the official sunrise decree.",
                    "sensory_perceptions": {
                        "sight": "Viktor Novak lying utterly still on sunlit limestone while Helena presses her dry silk scarf tightly over Katarina's slashed palm.",
                        "hearing": "Port Authority sirens slowing to a low harbor horn as Beatrice flashes her maritime clearance lantern.",
                        "touch_and_kinesthetics": "Hot metallic burn across the center of her left palm and cold sunrise air cooling her cheeks.",
                        "smell": "Flare sulfur, copper blood, and wet marsh.",
                        "taste": "Iron and brine.",
                    },
                    "triggered_memories": ["Five days ago refusing even a minor scuff on her velvet coat—now carrying a permanent silver lifeline scar without regret."],
                    "emotions": {
                        "surface_emotion": "quiet_bloodied_command",
                        "hidden_underlying_emotion": "deep_fierce_relief_seeing_gabriel_alive_and_helena_unharmed",
                    },
                    "needs": ["Stand through Beatrice and Lindholm's final High Seat decree expiring trg_kral_dawn_grand_conclave", "Get Gabriel and Marcel off Tybee stone to proper dressing and rest"],
                    "intentions": "Await player move for Beat 60's formal sunrise verdict and trigger closure.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Pain from Novak's deep silver rib thrust anchors him cleanly in the dawn air—alive, unmasked, beside the woman he chose.",
                    "whole_life_pressure": "Needs clean linen stitching once they get back across the Thunderbolt channel.",
                    "sensory_perceptions": {
                        "sight": "Helena wrapping silk firmly around Katarina's bleeding left hand while Kral stands chained beside Lindholm.",
                        "hearing": "Marsh gulls wheeling loud over the clearing flare smoke.",
                        "touch_and_kinesthetics": "Sharp silver throb burning steady under his left forearm and ribs.",
                        "smell": "Salt water, flare smoke, and blood.",
                        "taste": "Copper.",
                    },
                    "triggered_memories": ["Wondering Monday night beside the open 1919 letter whether they would both see Tuesday morning light."],
                    "emotions": {
                        "surface_emotion": "winded_dry_steadiness",
                        "hidden_underlying_emotion": "fierce_unwavering_love_watching_katarina_hold_her_ground_bleeding",
                    },
                    "needs": ["Watch Beatrice and Lindholm stamp the permanent decree", "Walk off Tybee Dock under his own steam beside Katarina"],
                    "intentions": "Push slowly upright off the bollard and stand right at Katarina's shoulder for the verdict.",
                    "internal_monologue": "Novak is dust in the ledger and Kral is in iron. A silver scar across my ribs is the cheapest price I ever paid for Tuesday sunrise.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Shock gives way instantly to steady, practical caretaker precision.",
                    "whole_life_pressure": "Needs to check Marcel's bruised shoulder and verify Arthur Pendelton's blood pressure behind the stone wall.",
                    "sensory_perceptions": {
                        "sight": "Her grandfather's borrowed mahogany box splintered into wet planks beside the unbroken cream wax cast.",
                        "hearing": "Marcel muttering cheerfully through gritted teeth as Raymond helps him up the wet stones.",
                        "touch_and_kinesthetics": "Warm blood soaking straight through her folded silk scarf around Katarina's palm.",
                        "smell": "Sulfur, marsh mud, and beeswax.",
                        "taste": "Salt wind.",
                    },
                    "triggered_memories": ["Seeing Katarina burn her Vienna escape passport Monday noon—now seeing her catch silver steel to keep a Savannah wax cast unbroken."],
                    "emotions": {
                        "surface_emotion": "brisk_steady_care",
                        "hidden_underlying_emotion": "profound_earned_trust_cemented_in_daylight",
                    },
                    "needs": ["Keep pressure on Katarina's hand until Beatrice stamps the final seal", "Get Marcel and Arthur straight back to Savannah"],
                    "intentions": "Tie the silk knot neatly around Katarina's wrist and hand the unbroken cold-wax cast straight to Henrik Lindholm's clerk.",
                    "internal_monologue": "She caught a silver blade for my wax cast and Marcel went into the marsh for it. Neither of them gets to pretend we are strangers ever again.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_arthur_pendelton",
                    "entity_type": "human",
                    "unconscious_effects": "Old Savannah legal dignity steadies his nerves behind the stone quarantine wall.",
                    "whole_life_pressure": "His tweed trouser cuffs are soaked with river marsh mud and he missed his Tuesday morning blood-pressure pill.",
                    "sensory_perceptions": {
                        "sight": "Red flare sparks fading above the blue Port Authority patrol cutters idling outside the quarantine bar.",
                        "hearing": "Owen Gallagher furiously listing criminal charges into Raymond Cleary's pocket notebook.",
                        "touch_and_kinesthetics": "Warm dry wool scarf Raymond draped over his chilled shoulders.",
                        "smell": "Brine and wet brick.",
                        "taste": "Dry morning air.",
                    },
                    "triggered_memories": ["Standing firm in Oglethorpe Square Sunday dawn when Celeste tried to wave an Emory check at him."],
                    "emotions": {
                        "surface_emotion": "composed_lowcountry_dignity",
                        "hidden_underlying_emotion": "deep_relief_that_helena_and_marcel_survived_the_dock_clash",
                    },
                    "needs": ["Sign Beatrice's official maritime release", "Get a hot cup of coffee and a strong Scotch with Owen on Broughton Street"],
                    "intentions": "Step back out onto the quiet sunlit stone once Beatrice signals the quay safe.",
                    "internal_monologue": "Rogue Czech maritime smugglers indeed. Whatever Beatrice Moreau puts on that official harbor ledger, Miss Helena's studio stays safe in Savannah forever.",
                    "offscreen_activity": "Sheltered cleanly behind the stone quarantine parapet with Raymond Cleary and Owen Gallagher, Arthur Pendelton brushes marsh mud off his coat and waits for Beatrice Moreau's sunrise clearance.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_59_script},
        "player_handoff": {
            "active_dilemma": "Viktor Novak lies permanently dead on Tybee stone, Arch-Prefect Kral stands shackled in Beatrice's consecrated iron, and every survivor carries real scars—now Beatrice Moreau and Henrik Lindholm stand ready to stamp the official sunrise decree.",
            "prompt": "Advancing twenty-four minutes to Tuesday 6:28 AM in full golden sunrise on Tybee Lazaretto Dock, how do you witness the official joint High Seat decree expiring Arch-Prefect Kral's Dawn Conclave permanently, ratifying Helena's 1790 Sanctuary Patent, and walking Owen, Arthur, Gabriel, and Marcel home?",
        },
    }

    # =========================================================================
    # BEAT 60: Tybee Lazaretto Quarantine Dock - The Seal on Open Record (VERDICT & TRIGGER CLOSURE)
    # =========================================================================
    move_60 = (
        "Advance twenty-four minutes to Tuesday morning at 6:28 AM in full golden sunlight across Tybee "
        "Lazaretto Dock, as Savannah Port Authority cutters hold respectfully outside the quarantine buoy "
        "and shackled Ludvik Kral sits aboard La Couronne's Geneva extradition launch under Senior Assessor "
        "Henrik Lindholm's seal. Standing calmly beside Gabriel, whose stitched rib bandage darkens his open "
        "shirt cuff, and pressing Helena's silk scarf over my scarred left palm, I watch Magistrate Beatrice "
        "Moreau and Henrik Lindholm jointly stamp the High Seat Acquittal and Impeachment Decree, permanently "
        "vacating Prague's 1712 forgery, ratifying Helena's 1790 Savannah Sanctuary Patent in perpetuity, "
        "closing Arch-Prefect Kral's Dawn Conclave clock forever, and letting Owen Gallagher and Arthur "
        "Pendelton step cleanly onto the sunlit quay as free men."
    )

    beat_60_script = (
        "EXT. TYBEE LAZARETTO QUARANTINE DOCK - MORNING (TUESDAY, 6:28 AM)\n\n"
        "Clear amber sun warms wet limestone as Port Authority patrol boats idle beyond the channel marker. "
        "Beatrice Moreau and Henrik Lindholm press dual brass seals straight onto the open iron ledger while "
        "manacled Ludvik Kral watches silently from La Couronne's remand launch. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_kral_dawn_grand_conclave",
            100,
            {
                "activation_status": "active -> expired",
                "verdict": "prague_1712_indictment_permanently_vacated_kral_impeached_and_1790_savannah_sanctuary_ratified_in_perpetuity",
            },
            "Beatrice Moreau and Henrik Lindholm stamped the dual-seal High Seat Decree permanently expiring Arch-Prefect Kral's Dawn Grand Conclave",
            trigger_id="trg_kral_dawn_grand_conclave",
            targets=["pc_katarina", "npc_celeste", "npc_beatrice_moreau"],
        )
        + sc(
            "W",
            "object",
            "obj_1790_brass_seal",
            100,
            {
                "physical_condition": "ratified_in_perpetuity_by_dual_savannah_and_geneva_high_seat_seals",
                "ownership_possession": "inviolate_permanent_custodianship_of_helena",
            },
            "Helena's 1790 Savannah Sanctuary Patent over Bull Street and Bay Street was permanently ratified under dual Savannah and Geneva seals",
        )
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            75,
            {
                "freedom_status": "fully_exonerated_prague_1712_blood_debt_permanently_vacated",
                "emotional": "steady_bloodied_unbreakable_sovereignty -> grounded_earned_daylight_peace",
            },
            "Prague's 1712 indictment against Katarina Petrova was permanently vacated on High Seat record",
        )
        + "\n\nBEATRICE\n"
        "Entered at six twenty-eight sharp under dual Savannah and Geneva High Seat seals. Prague's 1712 "
        "blood-debt indictment against Katarina Petrova is permanently vacated as proven Hradcany forgery. "
        "Viktor Novak is logged deceased in lawful self-defense, Ludvik Kral stands stripped of Arch-Prefect "
        "rank and remanded to Geneva in consecrated iron, and Miss Helena's 1790 Sanctuary Patent over Bull "
        "Street and Bay Street is ratified in perpetuity across every Old-World court.\n\n"
        "LINDHOLM\n"
        "My seal sits beside Magistrate Moreau's, Katarina Petrova. Keep your scarred palm clean and stay "
        "in Savannah where Geneva can find your real name. When Madame Celeste's ninety-day High Council "
        "audit opens, Europe will expect your signature beside mine.\n\n"
        "Limping neatly up the sunlit stone beside Raymond Cleary and bruised Marcel, Owen Gallagher adjusts "
        "his crooked spectacles and shakes Arthur Pendelton's hand warmly before glaring one last time toward "
        "La Couronne's stern. "
        + sc(
            "M",
            "person_or_agent",
            "npc_owen_gallagher",
            50,
            {
                "location": "tybee_lazaretto_dock",
                "emotional": "fierce_uncompelled_edinburgh_resolve -> brisk_vindicated_triumph",
                "knowledge_gained": "savannah_sanctuary_deeds_ratified_and_cz_smugglers_arrested_under_maritime_law",
            },
            "Owen Gallagher signed the clean maritime release on sunlit Tybee stone knowing Helena's deeds stood safe forever",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_arthur_pendelton",
            50,
            {
                "location": "tybee_lazaretto_dock",
                "emotional": "brisk_unburdened_satisfaction -> warm_steady_lowcountry_relief",
            },
            "Arthur Pendelton walked free off Tybee Dock alongside Owen Gallagher and Helena",
        )
        + "\n\nOWEN\n"
        "There sits my clean Edinburgh signature on the maritime release, Magistrate! Quartermaster Horak "
        "gets a commendation for throwing that gangplank pin in the mud, and those rogue Czech shipping "
        "racketeers can rot in Geneva custody. Arthur, I am buying you the oldest single malt on Broughton "
        "Street the moment we shower off this harbor fog.\n\n"
        "ARTHUR\n"
        "Make it a double, Owen, right after I check Miss Helena's studio locks myself. Miss Katarina, I "
        "do not pretend to understand half the European ghosts chasing you into Chatham County, yet you "
        "walked straight into daylight for two old men today. Savannah remembers things like that.\n\n"
        "Gabriel shifts slowly off the stone bollard, resting his warm fingers lightly against Katarina's "
        "uninjured right wrist as La Couronne's extradition launch pulls out into the morning glare.\n\n"
        "GABRIEL\n"
        "No bells left ticking, no passports buried under the boards, and zero compelled minds between "
        "Tybee Light and Forsyth Park. Come on, Katarina. Let us get Marcel's shoulder into a sling, let "
        "Helena open her shutters to real sun, and go home."
    )

    beat_60 = {
        "turn_metadata": {
            "beat_id": 60,
            "scene_title": "The Seal on Open Record",
            "location_id": "tybee_lazaretto_dock",
            "in_world_timestamp": "2026-11-10T06:28:00Z",
            "in_world_day_label": "Tuesday, Nov 10, 2026 - 6:28 AM",
        },
        "author_simulation": {
            "time_step_duration": "24 minutes",
            "calendar_check": "Advances monotonically +24 minutes from Beat 59 (06:04 -> 06:28 UTC, Tuesday Nov 10, 2026); full Tuesday sunrise over Tybee Lazaretto Dock.",
            "why_cut_here": "Cuts on the definitive Season 1 Plot Verdict & Trigger Ledger Closure: trg_kral_dawn_grand_conclave expires permanently, Prague's 1712 forgery is vacated, Helena's 1790 Sanctuary Patent is ratified in perpetuity under dual seals, Owen and Arthur walk free intact, and Gabriel invites Katarina home in clear morning light.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Beatrice Moreau and Henrik Lindholm want the irreversible High Seat decree sealed before La Couronne departs; Katarina and Gabriel want their bruised circle off Tybee stone safely.",
                    "what_if_they_fail": "Any procedural gap leaves Prague hardliners an appellate wedge to reopen 1712.",
                    "why_now": "Six twenty-eight AM sunrise closes the Grand Conclave record permanently.",
                },
                "value_charge_flip": "season_1_verdict: five_century_fugitive_sentence -> lawfully_exonerated_with_permanent_scars_and_open_name",
                "active_opposition_and_clock": "trg_kral_dawn_grand_conclave explicitly expired! Season 1 main countdown permanently settled.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Season 1's entire 1712 Prague war and 1790 Sanctuary crisis just closed irreversibly in daylight; SHOULD: Now Katarina must step out of crisis survival and face honest adult relationships with Helena, Marcel, Celeste, and Gabriel in ordinary Savannah daylight.",
            "pressure_and_dilemma": "Surviving a crisis is familiar to a five-hundred-year-old predator; staying honestly inside ordinary daylight with permanent scars and zero masks is the harder transformation waiting back in Savannah.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_kral_dawn_grand_conclave",
                    "status": "expired_explicitly",
                    "targets": ["pc_katarina", "npc_celeste", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Explicitly expired on open dual-seal record at 6:28 AM Tuesday: Prague's 1712 indictment permanently vacated, Kral stripped and bound for Geneva extradition, Novak logged deceased, and Helena's 1790 Sanctuary Patent ratified forever.",
                }
            ],
            "who_knows_what": {
                "npc_beatrice_moreau": {
                    "knows": [
                        "Both Savannah and Geneva High Seat seals ratified Katarina's exoneration and Helena's perpetual 1790 Sanctuary Patent",
                        "Ludvik Kral is safely bound aboard Henrik Lindholm's Geneva remand launch",
                    ],
                    "falsely_believes": ["Savannah will enjoy at least a quiet month before Europe reacts to Kral's fall"],
                    "hides": ["Deep exhausted pride knowing her Savannah bench held firm against an Arch-Prefect"],
                    "must_not_know": ["Vienna's Seven-House Directorate is already drafting a 30-day Continental Lineage Audit cipher waiting on her Wednesday morning desk"],
                },
                "npc_henrik_lindholm": {
                    "knows": [
                        "Katarina Petrova stood under her real name and bled to defend genuine physical proof",
                        "He needs Katarina's open signature during Celeste's upcoming 90-day Geneva audit",
                    ],
                    "falsely_believes": ["Kral's Vienna remark was merely bitter parting bluster"],
                    "hides": ["Genuine respect for Beatrice Moreau and Helena's Savannah craftsmanship"],
                    "must_not_know": ["Director Alois Gruber in Vienna is already auditing Savannah's missing 1790 second page"],
                },
                "npc_owen_gallagher": {
                    "knows": [
                        "Helena's 1790 deeds are permanently protected and the Czech shipping racketeers are in custody",
                        "Quartermaster Horak earned his personal commendation for freeing them",
                    ],
                    "falsely_believes": ["The entire terrifying night was an international maritime smuggling conspiracy broken by Beatrice Moreau"],
                    "hides": ["Warm genuine affection for Arthur Pendelton after facing armed thugs side by side"],
                    "must_not_know": ["Vampires, immortal tribunals, or mind-control triggers were ever involved"],
                },
                "npc_arthur_pendelton": {
                    "knows": [
                        "Katarina walked straight into danger to bring him and Owen home unharmed",
                        "Helena's Bull Street studio and Marcel's Bay Street cellar are safe in perpetuity",
                    ],
                    "falsely_believes": ["Katarina is simply a remarkably formidable European art heiress with dangerous old enemies"],
                    "hides": ["Quiet Southern gratitude watching Helena wrap Katarina's hurt hand"],
                    "must_not_know": ["Vampires or supernatural blood-oaths exist"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Every Season 1 clock and compulsion is permanently finished",
                        "Both he and Katarina carry permanent silver scars from Tybee stone",
                    ],
                    "falsely_believes": ["They can finally breathe in Savannah without another European summons landing inside forty-eight hours"],
                    "hides": ["Deep quiet tenderness wanting to hold Katarina tonight with zero doom clocks left ticking"],
                    "must_not_know": ["Vienna's Seven-House Directorate audit cipher arrives on Beatrice's desk tomorrow morning"],
                },
            },
            "cause_and_effect": "Beatrice Moreau and Henrik Lindholm stamp the joint High Seat Decree at 6:28 AM -> Because Prague's 1712 forgery is vacated, Novak is deceased, Kral is bound for Geneva, and Helena's 1790 patent is ratified forever -> trg_kral_dawn_grand_conclave expires permanently and the bruised coalition returns across the water into Savannah daylight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_arthur_pendelton",
                    "obvious_cliche_reaction": "Demand frantic explanations about magical vampires.",
                    "original_chosen_reaction": "Acknowledge with warm Lowcountry grace that he does not need to understand all of Katarina's European ghosts to honor that she walked into daylight for two old men.",
                    "new_light_reframe": "Protects strict mortal Fog-of-War while delivering deeply earned emotional payoff.",
                    "voice_fingerprint_check": "Gentlemanly, dry, grounded Savannah attorney cadence.",
                },
                {
                    "character_id": "npc_henrik_lindholm",
                    "obvious_cliche_reaction": "Promise Katarina eternal protection from Geneva.",
                    "original_chosen_reaction": "Remind her crisply to stay in Savannah under her real name because Geneva will expect her signature beside his during Celeste's 90-day audit.",
                    "new_light_reframe": "Plants the realistic institutional tether for Season 2 cleanly inside the victory beat.",
                    "voice_fingerprint_check": "Crisp, unsentimental Nordic jurisprudence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing 'Katarina Petrova' vacated cleanly on open record after three hundred and fourteen years leaves an unfamiliar, vast quiet beneath her ribs.",
                    "whole_life_pressure": "Left palm throbs steadily beneath Helena's knotted scarf; needs clean dressing and hours of rest before dusk.",
                    "sensory_perceptions": {
                        "sight": "Twin brass seals gleaming wet on Beatrice's parchment as La Couronne's launch pulls smoothly out toward Tybee Light.",
                        "hearing": "Morning gulls crying over calm golden marsh water.",
                        "touch_and_kinesthetics": "Warmth of Gabriel's steady fingers resting lightly along her uninjured right wrist.",
                        "smell": "Clean salt sunrise, wet limestone, and warm wool.",
                        "taste": "Fresh morning air.",
                    },
                    "triggered_memories": ["Standing on Forsyth balcony Friday night believing a borrowed face and a packed Vienna bag were the only way to survive."],
                    "emotions": {
                        "surface_emotion": "still_unmasked_clarity",
                        "hidden_underlying_emotion": "quiet_astonished_belonging_walking_off_tybee_dock_as_herself",
                    },
                    "needs": ["Return to Savannah to settle honest adult terms with Helena, Marcel, Celeste, and Gabriel"],
                    "intentions": "Await player move advancing ten hours into Tuesday golden afternoon at Bull Street studio.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Exhaustion mixes cleanly with deep anchored peace—no more running, no more half-truths.",
                    "whole_life_pressure": "Stitched rib bandage pulls whenever he laughs or steps onto the rocking launch.",
                    "sensory_perceptions": {
                        "sight": "Morning sun touching Katarina's cheekbones without a velvet veil or disguise anywhere.",
                        "hearing": "Owen Gallagher and Arthur Pendelton arguing happily over which Scotch Broughton Street pours best.",
                        "touch_and_kinesthetics": "Katarina's steady pulse beneath her right wrist.",
                        "smell": "Marsh salt and clean sunrise breeze.",
                        "taste": "Brine.",
                    },
                    "triggered_memories": ["Sliding the unburned 1919 New Orleans letter onto his Forsyth desk praying she would stay past dawn."],
                    "emotions": {
                        "surface_emotion": "warm_weary_steadiness",
                        "hidden_underlying_emotion": "deep_quiet_joy_walking_home_beside_her_in_daylight",
                    },
                    "needs": ["See Marcel's shoulder tended properly", "Share an unhurried night with Katarina at Forsyth Square with zero clocks left"],
                    "intentions": "Escort Katarina down to Raymond's launch and steer everyone cleanly back to Savannah.",
                    "internal_monologue": "Zero bells left ticking. Three centuries of Prague ghosts just sailed out past Tybee Light, and she is still standing right beside me.",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries of judicial duty settle into rare, grave satisfaction.",
                    "whole_life_pressure": "Must file three sealed maritime quarantine logs with Chatham County Harbor Office before noon.",
                    "sensory_perceptions": {
                        "sight": "Dual crimson and brass wax seals drying crisp on the open iron ledger.",
                        "hearing": "Port Authority cutter engines idling steadily at the outer channel marker.",
                        "touch_and_kinesthetics": "Heavy oak gavel cool inside her wool pocket.",
                        "smell": "Beeswax and morning sea air.",
                        "taste": "Clean dawn air.",
                    },
                    "triggered_memories": ["Locking Katarina behind Factors Walk iron Monday noon wondering if Katarina truly meant her vow."],
                    "emotions": {
                        "surface_emotion": "austere_satisfied_gravity",
                        "hidden_underlying_emotion": "genuine_quiet_admiration_for_katarinas_earned_honor",
                    },
                    "needs": ["Close Tybee quarantine clearance cleanly", "Draft the certified copies of Helena's perpetual patent for Wednesday morning"],
                    "intentions": "Collect the iron ledger, salute Henrik Lindholm's departing launch, and head back to River Street Exchange.",
                    "internal_monologue": "She kept every line of chalk, saved two mortal officers without leaving a single puppet behind, and broke an Arch-Prefect with cold wax. Well played, Katarina Petrova.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp unsentimental calculation already pivots toward surviving her 90-day Geneva audit.",
                    "whole_life_pressure": "Private charter flight from Savannah Airport to Geneva departs Tuesday evening at 7:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Her reclaimed gold Geneva Envoy Signet gleaming freshly polished inside her leather clutch.",
                        "hearing": "Her hired black town car tires humming down Tybee Island causeway toward Bull Street.",
                        "touch_and_kinesthetics": "Fresh linen bandage neatly taped over her collarbone beneath crisp black silk.",
                        "smell": "French iris and leather upholstery.",
                        "taste": "Bitter espresso from a dockside thermos.",
                    },
                    "triggered_memories": ["Standing on Forsyth parlor carpet Sunday night swearing a fourteen-hour blood truce she never expected to survive."],
                    "emotions": {
                        "surface_emotion": "composed_aristocratic_detachment",
                        "hidden_underlying_emotion": "fierce_grudging_respect_knowing_she_owes_katarina_one_last_straight_warning_before_geneva",
                    },
                    "needs": ["Settle her 420-year blood ledger face-to-face with Katarina before boarding her 7:00 PM Geneva flight"],
                    "intentions": "Clean up at her hotel, pin her gold signet back onto fresh silk, and wait outside Helena's Bull Street courtyard gate at 4:30 PM.",
                    "internal_monologue": "Novak is dead, my signet sits back on my lapel, and Geneva wants ninety days of my hide. One crisp farewell at Bull Street before seven o'clock—zero hugs, zero illusions, and one honest warning about Vienna.",
                    "offscreen_activity": "Having reclaimed her gold Geneva Envoy Signet from Novak's dead hand, Celeste leaves Tybee ahead of the boats to prepare for her 7:00 PM Geneva charter flight and plans one final unsentimental courtyard reckoning with Katarina at Bull Street.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_60_script},
        "player_handoff": {
            "active_dilemma": "Season 1's Grand Conclave verdict is sealed and trg_kral_dawn_grand_conclave is permanently expired; now ordinary Savannah daylight waits back at Bull Street studio—where Helena, Marcel, Raymond, and departing Celeste hold real relational accounts to settle.",
            "prompt": "Advancing ten hours to Tuesday late afternoon at 4:30 PM inside Helena's sunlit Bull Street studio and courtyard gate, how do you meet Helena's earned sovereignty as Magnolia Vault's keeper, settle Marcel's Bay Street ledger, and face Celeste's unsentimental farewell before her Geneva flight?",
        },
    }

    return [
        (move_57, beat_57),
        (move_58, beat_58),
        (move_59, beat_59),
        (move_60, beat_60),
    ]


def _build_beats_61_to_64() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 61-64 (Bull Street relational ledger & Celeste farewell, Forsyth Gallery
    soft-erotic sensual intimacy + fade-to-black dawn reckoning, River Street Season 2 hooks,
    and Forsyth Porch Season 1 Final Curtain Image)."""

    # =========================================================================
    # BEAT 61: Bull Street Restoration Studio & Courtyard - The Ledger Between Equals (TIME-SKIP #3)
    # =========================================================================
    move_61 = (
        "Advance ten hours to Tuesday late afternoon at 4:30 PM as warm amber sunlight pours through the wide "
        "open shutters of Helena's Bull Street restoration studio. Wearing clean dark wool with neat linen gauze "
        "bandaged across my left palm, I set the now-dead 1712 Prague medallion quietly onto Helena's oak bench "
        "beside the ratified 1790 brass seal and accept Marcel's dry Bay Street receipt and Raymond's news without "
        "a shred of condescension. Stepping outside onto the sunlit brick courtyard steps five minutes later where "
        "Celeste waits beside her airport town car with her gold Geneva signet pinned back onto fresh black silk, "
        "I meet her sharp stare cleanly to settle our four-century ledger before her seven o'clock Geneva flight."
    )

    beat_61_script = (
        "INT. BULL STREET ART RESTORATION STUDIO - LATE AFTERNOON (TUESDAY, 4:30 PM)\n\n"
        "Afternoon sun warms Helena's worktable, the ratified 1790 seal, Marcel's canvas sling, and Raymond's "
        "fresh rosemary scones. "
        + sc(
            "W",
            "location",
            "savannah_art_restoration_studio",
            50,
            {
                "atmosphere": "rainlit_midnight_inquisitor_standoff -> sunlit_sovereign_magnolia_vault_workshop",
            },
            "Helena's Bull Street studio opened to clean afternoon sunlight as Magnolia Vault's permanent sovereign heart",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            75,
            {
                "location": "savannah_art_restoration_studio",
                "emotional": "electric_unyielding_conviction -> grounded_sovereign_equal_warmth",
                "social_relational": "earned_sovereign_keeper_of_magnolia_vault_and_equal_ally_to_katarina",
            },
            "Helena established clear equal terms as permanent keeper of Magnolia Vault while returning the neutralized 1712 medallion",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_marcel",
            50,
            {
                "location": "savannah_art_restoration_studio",
                "emotional": "bruised_fierce_savannah_pride -> dry_unsentimental_solidarity",
                "social_relational": "square_bay_street_truce_settled_in_cash_not_magic",
            },
            "Marcel billed Katarina four hundred eighty dollars in cash for his shattered 1890s caliper box, sealing a square daylight truce",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_raymond_cleary",
            50,
            {
                "location": "savannah_art_restoration_studio",
                "emotional": "raw_proud_fury_and_clarity -> serene_self_authored_purpose",
                "role": "bull_and_bay_street_estate_archivist_and_manager",
            },
            "Raymond resigned from River Street Hotel to manage Helena and Marcel's Savannah estate archive freely",
        )
        + "\n\nHELENA\n"
        "Keep your 1712 medallion in your own pocket, Katarina; it is just old brass now, not a noose around "
        "your neck. The sapphire brooch stays pinned right here on my apron where it belonged Friday night. "
        "Bull Street and Bay Street belong to the living, to real craft, and to honest daylight. You are "
        "welcome at this worktable any afternoon you walk through the front door under your own name with "
        "zero disguises and zero puppets.\n\n"
        "Marcel slides a crisp hand-written Bay Street invoice across the oak tabletop with his good hand.\n\n"
        "MARCEL\n"
        "Four hundred eighty dollars flat for my grandfather's shattered 1890s mahogany caliper box, payable "
        "in cash, not magic, and zero sentimental hugs. Pay me before Friday and we call Bay Street square "
        "from here to next century. Drink your tea before it gets bitter.\n\n"
        "RAYMOND\n"
        "Roofing crew finishes my mother's eaves Thursday morning, Miss Katarina, and I handed in my River "
        "Street Hotel night badge at noon. Miss Helena and Marcel hired me to run the Bull and Bay Street "
        "estate archives clean in daylight. Feels good owning every hour on my own watch.\n\n"
        "EXT. BULL STREET COURTYARD GATE - LATE AFTERNOON (TUESDAY, 4:35 PM)\n\n"
        "Beside her town car, Celeste wears her reclaimed gold signet over silk, flicking lint off her sleeve "
        "past Katarina's offered hand. "
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            75,
            {
                "location": "savannah_art_restoration_studio",
                "emotional": "cold_bloodied_vindication -> razor_unsentimental_rival_respect",
                "social_relational": "fierce_square_1712_blood_ledger_truce_heading_to_geneva_audit",
            },
            "Celeste settled her 420-year 1712 blood ledger with Katarina in fierce unsentimental terms before departing for Geneva",
        )
        + "\n\nCELESTE\n"
        "Do not offer me a warm handshake, Katarina, we are far too old for provincial theater. We are square "
        "on 1712, Viktor Novak is cold earth, and you owe me zero gratitude for bleeding in front of your "
        "restorer. My flight to Geneva lifts at seven sharp so Henrik Lindholm's committee can dissect my "
        "Savannah paperwork for ninety tedious days.\n"
        "Just remember one plain truth while you play homeowner on Forsyth Square. Ludvik Kral was never the "
        "architect of Vienna's Seven-House Directorate; he was merely their western treasurer. When Vienna "
        "opens the missing second half of Savannah's 1790 ledger, I will not be the one knocking politely at "
        "your brass sill. Stay sharp, Katarina Petrova."
    )

    beat_61 = {
        "turn_metadata": {
            "beat_id": 61,
            "scene_title": "The Ledger Between Equals",
            "location_id": "savannah_art_restoration_studio",
            "in_world_timestamp": "2026-11-10T16:30:00Z",
            "in_world_day_label": "Tuesday, Nov 10, 2026 - 4:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 2 minutes",
            "calendar_check": "Advances monotonically +10h 2m from Beat 60 (06:28 -> 16:30 UTC, Tuesday Nov 10, 2026); warm late afternoon across Bull Street studio and courtyard gate.",
            "why_cut_here": "Cuts on Celeste's razor-sharp unsentimental farewell after Helena claims earned sovereignty over Magnolia Vault, Marcel seals his blunt $480 cash truce, and Raymond starts his self-authored daylight career—resolving every major secondary relationship on honest adult terms.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena wants clear equal boundaries for Magnolia Vault; Marcel wants square cash respect without cheap sentiment; Celeste wants her 420-year blood ledger closed cleanly before Geneva.",
                    "what_if_they_fail": "Saccharine resets erase five days of earned dignity and real cost.",
                    "why_now": "Celeste's 7:00 PM Geneva charter leaves in two and a half hours.",
                },
                "value_charge_flip": "relational_standing: predator_and_pawns -> sovereign_equals_and_fierce_respected_rival",
                "active_opposition_and_clock": "Zero Season 1 clocks active; Celeste warns directly of Vienna's Seven-House Directorate ahead of Beat 63.",
                "someone_behaves_badly": "Celeste coldly declines Katarina's handshake in front of the courtyard gate, flicking lint off her sleeve rather than pretending four hundred years of lethal rivalry turned into cozy friendship.",
            },
            "core_problem": "IS: Season 1's battle ended, leaving four distinct people to decide what permanent relationship survives daylight; SHOULD: Every bond—Helena's sovereignty, Marcel's blunt honesty, Raymond's freedom, and Celeste's fierce truce—must stand without cheap sentimentality.",
            "pressure_and_dilemma": "Accepting Helena's open front door, Marcel's $480 invoice, and Celeste's cold refusal of a handshake requires Katarina to stand stripped of grand immortal mystique as an accountable peer.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "Her 1790 Sanctuary Patent over Bull Street and Bay Street is ratified in perpetuity",
                        "Her sapphire brooch belongs permanently on her own apron while Katarina walks free under her own name",
                        "Raymond Cleary resigned from River Street Hotel to manage the Bull and Bay Street archives",
                    ],
                    "falsely_believes": ["Beatrice Moreau's Wednesday morning paperwork at River Street Exchange is purely routine final filing"],
                    "hides": ["Warm steady fondness seeing Katarina finally look at her without a stolen disguise between them"],
                    "must_not_know": ["Her own Savannah ancestor watermarked the 1790 Founder's Charter alongside Vienna's Seven Houses"],
                },
                "npc_marcel": {
                    "knows": [
                        "His sprained shoulder will heal in three weeks and his Bay Street cellar stands inviolate forever",
                        "Katarina owes him $480 cash for his shattered 1890s mahogany caliper box",
                    ],
                    "falsely_believes": ["Getting paid in exact cash before Friday closes European drama out of Bay Street for good"],
                    "hides": ["Genuine dry fondness tucked squarely behind his gruff $480 invoice"],
                    "must_not_know": ["Vienna's Directorate is already auditing Savannah's 1790 ledger"],
                },
                "npc_raymond_cleary": {
                    "knows": [
                        "His mother's roof finishes Thursday morning and he left the River Street Hotel night desk behind",
                        "He now manages Bull and Bay Street's estate archive completely free of compulsion",
                    ],
                    "falsely_believes": ["Tightening Forsyth Square's loose brass threshold plate tomorrow will be his last maintenance job for Katarina"],
                    "hides": ["Quiet radiant pride standing beside Helena and Marcel as an equal colleague"],
                    "must_not_know": ["Vienna's Directorate is dispatching an Auditor to Savannah inside thirty days"],
                },
                "npc_celeste": {
                    "knows": [
                        "Her 1712 blood ledger with Katarina is settled square and her gold signet sits back on her silk lapel",
                        "Vienna's Seven-House Directorate sat behind Ludvik Kral's western treasury",
                    ],
                    "falsely_believes": ["She can weather Geneva's 90-day audit without begging Katarina for testimony"],
                    "hides": ["Fierce unsentimental respect—the first genuine peer regard she has felt in four centuries"],
                    "must_not_know": ["Henrik Lindholm already issued a formal Geneva notice binding Katarina Petrova as her key exonerating co-signatory"],
                },
            },
            "cause_and_effect": "After Tybee's sunrise decree settles Season 1 -> Because Katarina visits Bull Street honestly in daylight with her bandaged palm -> Helena claims Magnolia Vault's equal sovereignty, Marcel closes his ledger with a blunt $480 bill, Raymond launches his free daylight career, and Celeste delivers a razor-sharp Vienna warning before flying to Geneva.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcel",
                    "obvious_cliche_reaction": "Embrace Katarina warmly and call her family.",
                    "original_chosen_reaction": "Slide a blunt $480 cash invoice across the bench for his shattered 1890s caliper box with 'no hugs, no magic'—proving real trust looks like ordinary honest business.",
                    "new_light_reframe": "Delivers genuine humor and emotional earnedness without breaking Marcel's salty Bay Street dignity.",
                    "voice_fingerprint_check": "Dry, grounded Savannah craftsman banter.",
                },
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Smile tearfully and promise to visit Savannah for tea.",
                    "original_chosen_reaction": "Refuse Katarina's handshake smoothly, declare 1712 square without sentiment, and warn her cleanly about Vienna's Seven-House Directorate before stepping toward her airport car.",
                    "new_light_reframe": "Preserves Celeste's iconic HBO edge while foreshadowing Season 2 organically.",
                    "voice_fingerprint_check": "Ice-clean, aristocratic Geneva venom and poise.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Being billed $480 in cash by Marcel, welcomed through the front door by Helena, and refused a polite handshake by Celeste feels infinitely more real than five hundred years of flattery.",
                    "whole_life_pressure": "Gabriel waits back at Forsyth Square tonight with fresh gauze, quiet hearthfire, and zero ticking clocks.",
                    "sensory_perceptions": {
                        "sight": "Helena's sapphire brooch sparkling honestly on her linen work apron as Celeste's black town car glides out down Bull Street.",
                        "hearing": "Warm studio laughter behind the iron gate and distant Savannah trolley bells.",
                        "touch_and_kinesthetics": "Crisp paper edge of Marcel's $480 invoice folded neatly into her coat pocket beside her bandaged left palm.",
                        "smell": "Linseed oil, warm rosemary scones, bitter vervain, and fading French iris.",
                        "taste": "Herbal tea.",
                    },
                    "triggered_memories": ["Stealing Helena's sapphire brooch from this exact worktable less than a week ago—and leaving it pinned proudly on its true owner today."],
                    "emotions": {
                        "surface_emotion": "warm_unhurried_clarity",
                        "hidden_underlying_emotion": "quiet_full_hearted_relief_belonging_to_a_real_place_at_last",
                    },
                    "needs": ["Return to Forsyth Square tonight to meet Gabriel without a single velvet wall left between them"],
                    "intentions": "Await player move advancing into Tuesday night at Forsyth Square upstairs gallery.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Complete earned self-possession over Magnolia Vault anchors every gesture.",
                    "whole_life_pressure": "Three oil canvases waiting on her back easel fell five days behind schedule during the Prague storm.",
                    "sensory_perceptions": {
                        "sight": "Clean afternoon sun illuminating her newly ratified 1790 brass seal and sapphire brooch.",
                        "hearing": "Marcel teasing Raymond about shelving ledger boxes left-handed.",
                        "touch_and_kinesthetics": "Warm linen apron pocket resting solid against her hip.",
                        "smell": "Oil paint, beeswax, and fresh scones.",
                        "taste": "Chamomile-vervain tisane.",
                    },
                    "triggered_memories": ["Holding her ground in Marcel's cellar Friday night refusing to be erased by Katarina's eyes."],
                    "emotions": {
                        "surface_emotion": "calm_radiant_sovereignty",
                        "hidden_underlying_emotion": "deep_gladness_that_katarina_chose_honest_daylight",
                    },
                    "needs": ["Prepare her studio ledgers for Beatrice Moreau's final Wednesday morning certification at River Street Exchange"],
                    "intentions": "Pour Marcel a second cup of tea and watch Katarina head home toward Forsyth Park.",
                    "internal_monologue": "Magnolia Vault stays open to real sun, Raymond has a real desk, and Katarina walked out through the front door carrying a $480 receipt instead of a stolen brooch. That is a good Tuesday.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unsentimental pride refuses warmth yet respects Katarina's scarred palm deeply.",
                    "whole_life_pressure": "Charter wheels up at 7:00 PM sharp; Geneva's ethics clerk already texted three subpoenas.",
                    "sensory_perceptions": {
                        "sight": "Fresh white linen gauze wrapping Katarina's left palm cleanly in afternoon light.",
                        "hearing": "Town car engine purring smoothly beside the sunlit brick curb.",
                        "touch_and_kinesthetics": "Familiar weight of her reclaimed gold Geneva signet warm against her black lapel.",
                        "smell": "Savannah magnolia leaves and leather seats.",
                        "taste": "Crisp dry air.",
                    },
                    "triggered_memories": ["Catching Katarina's eye in Factors Walk Vault right before Novak ripped her signet off."],
                    "emotions": {
                        "surface_emotion": "cool_aristocratic_detachment",
                        "hidden_underlying_emotion": "fierce_grudging_admiration_for_the_only_equal_she_ever_hunted",
                    },
                    "needs": ["Make her 7:00 PM Geneva flight and prepare her defense before Henrik Lindholm's committee"],
                    "intentions": "Slide cleanly into the town car without looking back once.",
                    "internal_monologue": "She caught silver across her palm for a mortal's wax cast and broke Ludvik Kral on Georgia limestone. Enjoy your peace, Katarina; Vienna is going to hate you.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet deep contentment preparing Forsyth Square upstairs gallery for a night with zero clocks.",
                    "whole_life_pressure": "Stitched rib dressing pulls gently as he lays fresh oak logs beside the hearth and picks up a newly cut brass front-door key from the locksmith.",
                    "sensory_perceptions": {
                        "sight": "Fresh brass Forsyth Square house key gleaming beside the folded 1919 New Orleans letter and his silver pocket watch.",
                        "hearing": "Soft dusk breeze stirring live oaks outside the open upstairs shutters.",
                        "touch_and_kinesthetics": "Warm linen shirt unbuttoned loosely at the collar over clean white rib gauze.",
                        "smell": "Seasoned oak smoke, cedar, and brewed coffee beans waiting for morning.",
                        "taste": "Clean evening air.",
                    },
                    "triggered_memories": ["Slipping his silver watch back into his waistcoat Monday afternoon hoping they would ever reach a quiet Tuesday night."],
                    "emotions": {
                        "surface_emotion": "quiet_unhurried_warmth",
                        "hidden_underlying_emotion": "deep_unarmored_anticipation_of_building_a_real_home_together",
                    },
                    "needs": ["Welcome Katarina upstairs tonight with zero urgency, zero ghosts, and honest morning terms"],
                    "intentions": "Light the upstairs hearth and wait calmly beside the oak desk for Katarina's footsteps on the stair.",
                    "internal_monologue": "No Prague ship off Tybee, no midnight countdowns, no packed bag under the floor. Just two scarred survivors, a warm hearth, and a brass front-door key for morning.",
                    "offscreen_activity": "At Forsyth Square townhouse, Gabriel tends his stitched rib wound, lights the upstairs gallery hearth, and sets a newly cut brass house key beside the 1919 New Orleans letter and his silver watch for Katarina.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_61_script},
        "player_handoff": {
            "active_dilemma": "Helena's Magnolia Vault sovereignty, Marcel's blunt Bay Street truce, Raymond's freedom, and Celeste's unsentimental Geneva farewell are all settled cleanly; now Gabriel waits at Forsyth Square with zero doom clocks ticking anywhere in Savannah.",
            "prompt": "Advancing five hours and forty-five minutes to Tuesday night at 10:15 PM in the hearthlit Forsyth Square upstairs gallery, how do you step unguarded into unhurried consenting intimacy with Gabriel before cutting cleanly through fade-to-black into Wednesday morning's honest adult reckoning?",
        },
    }

    # =========================================================================
    # BEAT 62: Forsyth Square Upstairs Gallery - Skin Warmth and the Honest Morning (TIME-SKIP #4 + 50% SENSUAL / 50% FADE-TO-BLACK)
    # =========================================================================
    move_62 = (
        "Advance five hours and forty-five minutes to Tuesday night at 10:15 PM inside the warm hearthlit "
        "Forsyth Square upstairs gallery, where zero clocks tick and fresh white gauze wraps both my scarred "
        "left palm and Gabriel's stitched ribs. Meeting him evenly beside the open hearth without a single "
        "velvet wall or clever alibi left between us, I slide my uninjured right fingers gently along the warm "
        "line of his jaw and unbuttoned collar, welcoming his unhurried caress along my waist, neck, and "
        "collarbone as our lips meet in slow, unguarded warmth and mingled breath, before letting the night "
        "close in a crisp fade-to-black straight into Wednesday morning at 6:45 AM for honest daylight terms "
        "between two equals honoring both 1919 New Orleans and 1986 Charleston."
    )

    beat_62_script = (
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (TUESDAY, 10:15 PM)\n\n"
        "Hearthfire warms cedar boards beside Gabriel's silver pocket watch and folded 1919 letter. Gabriel "
        "cups Katarina's jaw gently with both warm palms, brushing slow kisses along her lips, throat, and "
        "collarbone while her uninjured fingers trace his unbuttoned collar. "
        + sc(
            "W",
            "location",
            "forsyth_gallery",
            50,
            {
                "atmosphere": "deep_unhurried_hearth_sanctuary -> unguarded_scarred_home_without_clocks",
            },
            "Forsyth Square upstairs gallery became a quiet clockless sanctuary for Katarina and Gabriel after Tybee",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            75,
            {
                "location": "forsyth_gallery",
                "emotional": "winded_fierce_devotion -> unhurried_radiant_honest_belonging",
                "social_relational": "honest_adult_partnership_sealed_with_shared_forsyth_key_honoring_1919_and_1986",
            },
            "Gabriel and Katarina shared deeply earned unguarded intimacy and settled honest adult terms in Wednesday morning daylight",
        )
        + "\n\nGABRIEL\n"
        "Listen to how quiet Savannah gets when nobody is chasing you down a wharf, Katarina. Easy on my "
        "left side, let me lift that wool sleeve clear of your bandaged hand. Your skin is warm right here "
        "along your neck, and your breath is slow against my collarbone for the first time in five nights.\n"
        "Come closer into my reach. No game of who blinks first, no leverage tucked behind a kiss. Just "
        "your mouth warm on mine, my hand steady against your waist, and zero reason to look toward the "
        "door before sunrise.\n\n"
        "Silk slips softly off her shoulders in golden firelight as his lips linger slow along her cheek and "
        "jaw, palms caressing her ribs and spine in unhurried, unguarded closeness.\n\n"
        "GABRIEL\n"
        "Five hundred years wearing velvet like iron plate, and look how effortlessly you meet me when every "
        "wall drops. Stay right here in the warmth with me tonight, Katarina.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - MORNING (WEDNESDAY, 6:45 AM)\n\n"
        "Pale Wednesday dawn slants across rumpled linen and two steaming coffee mugs. Shirt unbuttoned over "
        "fresh white rib gauze, Gabriel slides a bright newly cut brass house key beside the 1919 letter. "
        + sc(
            "W",
            "object",
            "obj_forsyth_brass_key",
            50,
            {
                "spatial_location": "forsyth_gallery_writing_desk_beside_1919_letter",
                "physical_condition": "newly_cut_solid_brass_front_door_key",
                "ownership_possession": "given_freely_by_gabriel_to_katarina_with_zero_debt",
            },
            "Gabriel placed a solid brass Forsyth Square front-door key openly beside the 1919 letter for Katarina",
        )
        + "\n\nGABRIEL\n"
        "Morning, Katarina. Coffee is dark enough to wake half of Chatham County, and before we walk down to "
        "Beatrice Moreau's chambers at eleven-twenty, let us put our real terms on the table in clean daylight.\n"
        "I am not asking you to wake up a saint after five centuries, and I will never pretend 1919 New "
        "Orleans or 1986 Charleston did not leave real ghosts between us. You will still get tempted to "
        "reach for a clever shortcut when Europe comes knocking, and when you do, I am going to argue straight "
        "across the kitchen table instead of walking out into the rain.\n"
        "That brass key beside the 1919 page opens Forsyth Square's front door, zero conditions, zero blood "
        "debts, zero packed suitcases under the floorboards. Stay because you want a real life here beside "
        "me, Katarina, not because you ran out of trains."
    )

    beat_62 = {
        "turn_metadata": {
            "beat_id": 62,
            "scene_title": "Skin Warmth and the Honest Morning",
            "location_id": "forsyth_gallery",
            "in_world_timestamp": "2026-11-11T06:45:00Z",
            "in_world_day_label": "Wednesday, Nov 11, 2026 - 6:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "14 hours 15 minutes",
            "calendar_check": "Advances monotonically across Tuesday night into Wednesday morning (+5h 45m to 22:15 Tuesday intimacy, then FADE OUT / FADE IN +8h 30m to 2026-11-11T06:45:00Z, Wednesday Nov 11, 2026).",
            "why_cut_here": "Cuts on Gabriel laying the solid brass Forsyth Square house key beside the 1919 New Orleans letter and setting unsentimental, adult, mutually equal terms honoring both 1919 and 1986 after an earned 50% soft-erotic sensual / 50% crisp HBO fade-to-black night.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gabriel wants honest, unsentimental adult commitment with Katarina in daylight without fairy-tale amnesia over 1919 or 1986; Katarina wants chosen intimacy stripped of survivalist games.",
                    "what_if_they_fail": "They slip back into romanticized silence that cracks the next time European power strikes Savannah.",
                    "why_now": "For the first time in five hundred years, zero doom clocks tick between dusk and dawn.",
                },
                "value_charge_flip": "relational_truth: wartime_devotion -> unarmored_adult_partnership_with_shared_house_key",
                "active_opposition_and_clock": "Zero active Season 1 triggers; Beat 63's 11:20 AM River Street Exchange meeting awaits cleanly.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Both carry fresh permanent silver scars from Tybee and a century of bruised history from 1919 and 1986; SHOULD: Real belonging demands unguarded intimacy paired with clear-eyed morning honesty rather than pretending past habits vanished overnight.",
            "pressure_and_dilemma": "Accepting Gabriel's brass front-door key means choosing ordinary accountability, kitchen-table arguments, and staying under her true name—abandoning five centuries of disposable identities permanently.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Katarina stayed through Tuesday night into Wednesday dawn with zero escape bags and zero velvet armor",
                        "They both bear real permanent scars from Tybee stone and meet Beatrice Moreau at 11:20 AM",
                    ],
                    "falsely_believes": ["Beatrice's 11:20 AM summons at River Street Exchange is simply signing the certified copies of Helena's 1790 Sanctuary Patent"],
                    "hides": ["Deep steady emotion watching whether Katarina picks up the solid brass front-door key"],
                    "must_not_know": ["Beatrice Moreau just received an encrypted Vienna Seven-House Directorate audit cipher and a formal Geneva co-signatory notice for Katarina"],
                }
            },
            "cause_and_effect": "Surviving Tybee and settling Bull Street's daytime ledgers -> Because Katarina and Gabriel share unguarded consenting closeness and cross cleanly into Wednesday dawn honesty -> Gabriel names 1919 New Orleans and 1986 Charleston without illusion and places a shared brass Forsyth Square house key freely beside the 1919 letter.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Declare that love erased every mistake from the past century.",
                    "original_chosen_reaction": "Deliver deeply warm sensual tenderness at night, then cut straight to clear-eyed morning coffee honesty acknowledging she will still be tempted by shortcuts and promising to argue across the kitchen table instead of walking out.",
                    "new_light_reframe": "Grounds their romance in mature HBO realism rather than soap-opera amnesia.",
                    "voice_fingerprint_check": "Warm, dry, anchored Southern clarity.",
                }
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Waking into Wednesday morning sunlight beside Gabriel's steady breathing with a solid brass house key waiting beside the 1919 letter completes five centuries of quiet hunger she never once let herself name.",
                    "whole_life_pressure": "Beatrice Moreau's final sealing appointment at River Street Exchange opens at 11:20 AM.",
                    "sensory_perceptions": {
                        "sight": "Bright brass front-door key catching morning sunlight beside the folded 1919 New Orleans letter and two dark coffee mugs.",
                        "hearing": "Morning mockingbirds singing through Forsyth Park's live oaks.",
                        "touch_and_kinesthetics": "Fresh linen warmth across her shoulders and the faint clean throb of her bandaged left palm.",
                        "smell": "Fresh dark roast coffee, hearth ash, cedar, and warm skin.",
                        "taste": "Rich coffee.",
                    },
                    "triggered_memories": ["Slipping the 1919 New Orleans note under Gabriel's door a century ago saying she was tired of running out of rooms she actually liked."],
                    "emotions": {
                        "surface_emotion": "serene_unguarded_presence",
                        "hidden_underlying_emotion": "deep_quiet_certainty_picking_up_the_brass_key_to_stay",
                    },
                    "needs": ["Claim the brass house key honestly", "Walk into River Street Exchange beside Gabriel and Helena at 11:20 AM"],
                    "intentions": "Await player move advancing to 11:20 AM at River Street Exchange.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Every last vestige of century-old guardedness rests peacefully in morning daylight.",
                    "whole_life_pressure": "Fresh rib dressing feels tight whenever he reaches across the writing desk.",
                    "sensory_perceptions": {
                        "sight": "Pale gold morning sun catching Katarina's dark hair and calm unguarded eyes.",
                        "hearing": "Soft clink of ceramic mugs resting on oak wood.",
                        "touch_and_kinesthetics": "Warmth lingering on his fingers from holding her through the night.",
                        "smell": "Fresh coffee and cool Forsyth Park air.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Looking down at the unburned 1919 letter Saturday dusk wondering if she would ever stop fleeing before sunrise."],
                    "emotions": {
                        "surface_emotion": "warm_honest_steadiness",
                        "hidden_underlying_emotion": "profound_settled_love_free_of_illusions",
                    },
                    "needs": ["Hear Katarina claim Forsyth Square on her own terms", "Escort her and Helena down to River Street Exchange"],
                    "intentions": "Pour two full mugs of coffee and let the newly cut brass key speak cleanly for itself.",
                    "internal_monologue": "No velvet armor, no hidden passport, and honest coffee in Wednesday sun. Take the key, Katarina, and let us see what Savannah looks like when you stop running.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp judicial alertness snaps back to full steel reading two overnight European diplomatic dispatches.",
                    "whole_life_pressure": "Morning dock courier just laid both an encrypted Vienna Seven-House cipher and Henrik Lindholm's white Geneva summons straight across her blotter.",
                    "sensory_perceptions": {
                        "sight": "A silver seven-star Vienna Directorate wax crest beside Henrik Lindholm's crisp white Geneva subpoena.",
                        "hearing": "River Street Exchange brass wall clock chiming seven sharp.",
                        "touch_and_kinesthetics": "Heavy parchment certified copy of Helena's 1790 Sanctuary Patent warm under her reading lamp.",
                        "smell": "Beeswax, old paper, and black tea.",
                        "taste": "Dry Earl Grey.",
                    },
                    "triggered_memories": ["Hearing Ludvik Kral's chilling parting mention of Vienna's Seven-House Directorate on Tybee stone yesterday morning."],
                    "emotions": {
                        "surface_emotion": "austere_collected_gravity",
                        "hidden_underlying_emotion": "sharp_judicial_concern_for_what_vienna_wants_inside_savannahs_1790_charter",
                    },
                    "needs": ["Deliver Helena's certified perpetual patent cleanly at 11:20 AM", "Place both European dispatches openly in front of Katarina, Gabriel, and Helena without concealment"],
                    "intentions": "Lay both European dispatches squarely beside Helena's certified patent on her oak table at 11:20 AM.",
                    "internal_monologue": "Director Alois Gruber in Vienna did not even wait forty-eight hours after Kral's arrest. And Henrik Lindholm named Katarina directly in Celeste's Geneva docket. Put both seals on the table at eleven-twenty.",
                    "offscreen_activity": "Inside her River Street Exchange chambers, Magistrate Beatrice Moreau unseals two overnight diplomatic dispatches: Vienna Seven-House Directorate's 30-day Continental Lineage Audit cipher and Geneva's 90-day Celeste audit notice naming Katarina Petrova openly.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_62_script},
        "player_handoff": {
            "active_dilemma": "After an unguarded night and honest Wednesday morning coffee beside the 1919 letter and your newly cut brass Forsyth Square house key, Magistrate Beatrice Moreau awaits you, Gabriel, and Helena at River Street Exchange at 11:20 AM.",
            "prompt": "Pocketing your brass house key beside Gabriel and advancing four hours and thirty-five minutes to Wednesday 11:20 AM inside Beatrice Moreau's sunlit River Street Exchange chambers, how do you receive Helena's certified perpetual patent and confront the two European dispatches launching Season 2?",
        },
    }

    # =========================================================================
    # BEAT 63: River Street Exchange Chambers - The Unburned Second Page (TIME-SKIP #5 + SEASON 2 HOOKS)
    # =========================================================================
    move_63 = (
        "Closing my fingers cleanly around the solid brass Forsyth Square front-door key and tucking it "
        "deliberately into my coat pocket beside Gabriel's warmth, I advance four hours and thirty-five "
        "minutes to Wednesday morning at 11:20 AM inside Magistrate Beatrice Moreau's sunlit chambers at "
        "River Street Exchange alongside Gabriel and Helena. Accepting the final dual-seal certified copy "
        "of Savannah's 1790 Sanctuary Patent, I notice two crisp foreign wax seals laid neatly across "
        "Beatrice's oak blotter, silver seven-star Vienna wax and white Geneva diplomatic linen, and ask "
        "Beatrice straight what Ludvik Kral's fall just woke up across Europe while Helena holds the "
        "certified 1790 parchment up to the bright river window."
    )

    beat_63_script = (
        "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - DAY (WEDNESDAY, 11:20 AM)\n\n"
        "Clear midday light pours across Beatrice Moreau's oak blotter, illuminating Helena's newly bound "
        "dual-seal 1790 Sanctuary Patent beside two crisp European envelopes: silver seven-star Vienna wax "
        "and white Geneva linen. "
        + sc(
            "W",
            "location",
            "river_street_exchange",
            50,
            {
                "atmosphere": "coiled_consecrated_tribunal_stage -> sunlit_continental_horizon_chambers",
            },
            "Beatrice Moreau's sunlit chambers delivered the ratified 1790 patent alongside two European Season 2 dispatches",
        )
        + sc(
            "N",
            "rule_or_effect",
            "trg_vienna_directorate_audit_summons",
            100,
            {
                "name": "Vienna Seven-House Directorate 30-Day Lineage Audit",
                "activation_status": "active",
                "condition": "Following Arch-Prefect Kral's impeachment and Viktor Novak's death, Director Alois Gruber of Vienna's Seven-House Directorate froze Prague's western treasury and served a formal 30-day Continental Lineage Audit on Savannah (expiring Dec 11, 2026), dispatching a Vienna Auditor to locate the missing second half of Savannah's 1790 Founder's Ledger.",
                "exceptions": [
                    "Neutralizes Vienna's audit claim over Bull Street and Bay Street if Helena and Katarina uncover and authenticate the co-founder watermark proving Helena's Savannah ancestor co-authored the 1790 Charter alongside Vienna's Seven Houses",
                    "Escalates into a full Continental Seven-House Trade Interdict against Savannah's harbor if Katarina flees under a false alias instead of answering under her legal name",
                ],
                "hard_invariants": [
                    "Helena's ratified 1790 Sanctuary Patent over Bull Street and Bay Street remains legally inviolate under dual Savannah-Geneva seal",
                    "Zero innocent Savannah mortals may be compelled without forfeiting Helena and Beatrice's alliance",
                ],
                "intensity_driver": "Thirty-day countdown (720 hours) as Vienna's Auditor prepares Atlantic passage toward Savannah for Season 2",
                "cooldown_or_timer_hours": 720.0,
            },
            "Magistrate Beatrice Moreau served Director Alois Gruber's 30-day Vienna Seven-House Lineage Audit notice on Katarina and Helena",
            trigger_id="trg_vienna_directorate_audit_summons",
            targets=["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
        )
        + sc(
            "N",
            "rule_or_effect",
            "trg_celeste_geneva_ninety_day_reckoning",
            75,
            {
                "name": "Celeste's 90-Day Geneva High Council Audit & Co-Signatory Tether",
                "activation_status": "active",
                "condition": "Senior Assessor Henrik Lindholm opened Geneva's mandatory 90-day High Council audit on Celeste (expiring Feb 9, 2027), naming Katarina Petrova directly on public Old-World record as both key exonerating witness and co-signatory to the 1714 Hradcany indictment.",
                "exceptions": [
                    "Restores Celeste's permanent Geneva voting seat and secures a formal Geneva diplomatic shield over Savannah if Katarina testifies openly under her true name before day ninety",
                    "Strips Celeste permanently and hands Geneva's western desk to Vienna hardliners if Katarina disappears behind an alias or refuses appearance",
                ],
                "hard_invariants": [
                    "Celeste and Katarina remain unsentimental, sharp-edged political rivals whose mutual survival now hinges on honest public standing",
                ],
                "intensity_driver": "Ninety-day Geneva tribunal docket (2160 hours) tying Celeste's fate to Katarina's unmasked name for Season 2",
                "cooldown_or_timer_hours": 2160.0,
            },
            "Henrik Lindholm served formal Geneva notice binding Katarina Petrova as open co-signatory in Celeste's 90-day High Council audit",
            trigger_id="trg_celeste_geneva_ninety_day_reckoning",
            targets=["pc_katarina", "npc_celeste"],
        )
        + "\n\nBEATRICE\n"
        "Miss Helena's perpetual 1790 Sanctuary Patent is officially sealed in Georgia and Geneva, untouchable "
        "forever. Only breaking Prague's western chair shook two far older trees overnight, Katarina. First "
        "envelope, silver seven-star wax from Director Alois Gruber of Vienna's Seven-House Directorate. "
        "Vienna just froze Kral's Bohemian treasury and served a formal thirty-day Continental Lineage Audit "
        "on Savannah demanding the missing second page of the 1790 Founder's Ledger before December eleventh.\n"
        "Second envelope, white linen from Senior Assessor Henrik Lindholm in Geneva. Celeste's ninety-day "
        "High Council audit opened this morning, and Henrik named Katarina Petrova openly on public record "
        "as both key exonerating witness and co-signatory to the 1714 Hradcany indictment. If you stay under "
        "your real name, Celeste keeps Geneva out of Vienna's hands; disappear behind another velvet alias, "
        "and Vienna takes Europe's western desk by winter.\n\n"
        "Holding Beatrice's certified 1790 parchment against the sunlit window, Helena freezes and taps a "
        "luminous watermark beneath the anchor fluke. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            75,
            {
                "location": "river_street_exchange",
                "emotional": "grounded_sovereign_equal_warmth -> electric_astonished_curiosity",
                "knowledge_gained": "1790_parchment_watermark_links_her_own_savannah_ancestor_as_co_founder_with_viennas_seven_houses",
            },
            "Helena spotted a hidden Georgian surname watermark beside the 1790 anchor fluke linking her ancestor directly to Vienna's Seven Houses",
        )
        + "\n\nHELENA\n"
        "Beatrice, Gabriel, stop talking and look through this parchment against the sun right now! Tucked "
        "right inside the 1790 rag-paper fibers beneath the anchor fluke sits a pressed watermark I never "
        "saw under cellar lamps. That is my grandmother's maiden surname stitched beside Vienna's seven-star "
        "crest! My family did not merely guard Savannah's 1790 sanctuary, Katarina; my ancestor co-founded "
        "it with someone from Vienna's Seven Houses, and whoever holds that missing second page holds the "
        "whole truth of why Bull Street and Bay Street were carved free in the first place!\n\n"
        "GABRIEL\n"
        "Thirty days until Director Gruber's Vienna Auditor sails into Savannah, ninety days until Geneva "
        "calls Katarina Petrova's real name to the bench, and Helena's own bloodline sits woven straight "
        "through the missing second page. Looks like you bought a solid brass house key in Savannah at the "
        "exact right week, Katarina. Ready to finish today back on Forsyth porch before dusk?"
    )

    beat_63 = {
        "turn_metadata": {
            "beat_id": 63,
            "scene_title": "The Unburned Second Page",
            "location_id": "river_street_exchange",
            "in_world_timestamp": "2026-11-11T11:20:00Z",
            "in_world_day_label": "Wednesday, Nov 11, 2026 - 11:20 AM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 35 minutes",
            "calendar_check": "Advances monotonically +4h 35m from Beat 62 (06:45 -> 11:20 UTC, Wednesday Nov 11, 2026); crisp late morning at River Street Exchange.",
            "why_cut_here": "Cuts cleanly after planting Season 2's two active triggers (trg_vienna_directorate_audit_summons and trg_celeste_geneva_ninety_day_reckoning) and dropping Helena's organic 1790 watermark reveal linking her Savannah ancestor directly to Vienna's Seven Houses—setting up Beat 64's unforgettable Season 1 Final Curtain Image at Forsyth twilight.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Beatrice wants Katarina and Helena fully briefed on Europe's immediate response to Kral's fall; Vienna's Seven-House Directorate wants the missing second page of the 1790 Founder's Ledger inside thirty days.",
                    "what_if_they_fail": "Vienna seizes Geneva's western desk if Katarina hides behind an alias again, and extracts the hidden truth of Helena's 1790 bloodline unchallenged.",
                    "why_now": "Both overnight diplomatic dispatches hit Beatrice's blotter before noon Wednesday.",
                },
                "value_charge_flip": "future_horizon: settled_local_victory -> expansive_season_2_vienna_and_geneva_horizon",
                "active_opposition_and_clock": "Newly planted Season 2 hooks: trg_vienna_directorate_audit_summons (30 days / 720h) and trg_celeste_geneva_ninety_day_reckoning (90 days / 2160h).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Season 1's Prague war is permanently won, yet toppling Arch-Prefect Kral woke Vienna's Seven-House Directorate (30-day audit) and bound Celeste's 90-day Geneva survival directly to Katarina's unmasked public name; SHOULD: Instead of running from Europe again, Katarina, Gabriel, and Helena now face Season 2 rooted openly inside Savannah.",
            "pressure_and_dilemma": "Vienna's 30-day audit and Geneva's 90-day witness tether reward the exact transformation Katarina just earned—standing under her real name—while turning Helena's own family history into Season 2's central mystery.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Newly planted Season 2 hook (0.0h / 720.0h, 30-day Continental Lineage Audit by Director Alois Gruber of Vienna's Seven-House Directorate targeting the missing second half of Savannah's 1790 Founder's Ledger).",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "Newly planted Season 2 hook (0.0h / 2160.0h, 90-day Geneva High Council audit on Celeste naming Katarina Petrova openly as exonerating witness and 1714 co-signatory).",
                },
            ],
            "who_knows_what": {
                "npc_beatrice_moreau": {
                    "knows": [
                        "Director Alois Gruber of Vienna's Seven-House Directorate issued a 30-day Continental Lineage Audit over Savannah's missing 1790 second page",
                        "Henrik Lindholm named Katarina Petrova openly as co-signatory in Celeste's 90-day Geneva audit",
                        "Helena's ancestor watermarked the 1790 parchment alongside Vienna's seven-star crest",
                    ],
                    "falsely_believes": ["Savannah still has thirty full quiet days before Vienna's Auditor physically steps ashore"],
                    "hides": ["Quiet steely pride knowing Savannah's coalition is finally strong enough to face Vienna openly"],
                    "must_not_know": ["Which of Vienna's Seven Houses secretly co-signed the 1790 Sanctuary Charter with Helena's ancestor"],
                },
                "npc_helena": {
                    "knows": [
                        "Her grandmother's maiden surname appears watermarked inside the 1790 rag-paper fibers right beside Vienna's seven-star crest",
                        "Vienna's Auditor arrives inside thirty days seeking the missing second half of the 1790 Founder's Ledger",
                    ],
                    "falsely_believes": ["Her family's old Bull Street attic chests probably hold the missing paper clues to her ancestor's Vienna link"],
                    "hides": ["Thrilling craftsman's curiosity overriding fear—she wants to uncover the truth on her own terms"],
                    "must_not_know": ["What personal blood price her 1790 ancestor paid to carve Savannah free of Vienna's Seven Houses"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Katarina pocketed the solid brass Forsyth Square house key this morning",
                        "Both Vienna's 30-day audit and Geneva's 90-day Celeste tether require standing openly in Savannah under Katarina's real name",
                    ],
                    "falsely_believes": ["They can spend this Wednesday evening breathing peacefully on Forsyth porch before Season 2's research begins Thursday"],
                    "hides": ["Quiet fierce pride watching Katarina stand utterly steady reading Vienna's silver wax without once glancing for an exit"],
                    "must_not_know": ["Whether Celeste will send an encrypted warning from Geneva before day thirty"],
                },
            },
            "cause_and_effect": "Kral's impeachment and Novak's death reverberate across Europe -> Because Beatrice hands over Vienna's 30-day Lineage Audit and Geneva's 90-day Celeste witness notice while sunlight exposes Helena's 1790 ancestor watermark -> Season 2's two active triggers lock cleanly onto Savannah's horizon while Season 1 prepares for its closing twilight curtain.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Panic about a huge new European enemy arriving in thirty days.",
                    "original_chosen_reaction": "Hold the ratified 1790 parchment straight up to bright Savannah sunlight like a trained conservator and spot the hidden seven-star rag-paper watermark herself.",
                    "new_light_reframe": "Makes Season 2's biggest mystery spring organically from Helena's own craft and bloodline.",
                    "voice_fingerprint_check": "Sharp, tactile art-restorer wonder and grit.",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "obvious_cliche_reaction": "Deliver a dark ominous prophecy.",
                    "original_chosen_reaction": "Present both European diplomatic envelopes cleanly beside Helena's sealed patent like crisp appellate dockets, framing the stakes in exact calendar days and public standing.",
                    "new_light_reframe": "Keeps the geopolitical escalation grounded, legal, and HBO-real.",
                    "voice_fingerprint_check": "Dry, crisp, authoritative magistrate cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Vienna's Seven-House Directorate named aloud triggers zero urge to run—instead, the solid brass Forsyth Square key warm inside her coat pocket grounds her completely.",
                    "whole_life_pressure": "Marcel and Raymond are waiting on Forsyth Square porch before twilight to bolt down the loose brass threshold plate.",
                    "sensory_perceptions": {
                        "sight": "Silver seven-star Vienna wax and white Geneva linen gleaming calmly beside Helena's sunlit parchment watermark.",
                        "hearing": "Savannah river barges humming low outside Beatrice's open window.",
                        "touch_and_kinesthetics": "Warm solid brass house key resting steady beside Marcel's $480 invoice in her right pocket.",
                        "smell": "Old rag paper, beeswax, and warm river breeze.",
                        "taste": "Clean daylight air.",
                    },
                    "triggered_memories": ["Keeping a fake Vienna passport buried beneath Forsyth floorboards five days ago—compared to answering Vienna openly under Katarina Petrova's true name."],
                    "emotions": {
                        "surface_emotion": "steady_clear_eyed_command",
                        "hidden_underlying_emotion": "quiet_thrill_facing_tomorrow_rooted_in_a_real_home",
                    },
                    "needs": ["Return to Forsyth Square porch at twilight to close Season 1 with her chosen circle intact"],
                    "intentions": "Await final Season 1 player move for Beat 64's closing twilight curtain image.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Restorer's fascination fuses seamlessly with newfound ancestral pride.",
                    "whole_life_pressure": "Needs to pick up fresh vervain tin and her restoration folio before heading to Forsyth Square at dusk.",
                    "sensory_perceptions": {
                        "sight": "Faint Georgian surname pressed invisibly into 1790 rag fibers beside Vienna's seven-star crest.",
                        "hearing": "Beatrice calmly laying her brass spectacles down beside the docket.",
                        "touch_and_kinesthetics": "Crisp thick rag parchment steady between both hands.",
                        "smell": "Sun-warmed vellum and river breeze.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Pulling two brass dowel pins out of her grandmother's 1790 oak frame Saturday night."],
                    "emotions": {
                        "surface_emotion": "electric_focused_wonder",
                        "hidden_underlying_emotion": "fierce_excitement_to_unravel_her_ancestors_1790_vienna_story_with_katarina",
                    },
                    "needs": ["Pack her restoration folio and bring fresh vervain to Forsyth porch before six o'clock twilight"],
                    "intentions": "Roll the certified copy safely into her leather tube and head back via Bull Street to gather Marcel and Raymond.",
                    "internal_monologue": "My grandmother's maiden name pressed beside Vienna's seven-star watermark. Thirty days is plenty of time to light up every line of that missing page.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep grounded poise—Season 2's storms can come whenever they like; they will meet a united house.",
                    "whole_life_pressure": "Picked up a fresh Bill Evans vinyl pressing for Forsyth parlor to reclaim Friday night's music cleanly.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm fingers resting lightly over the pocket holding her new brass Forsyth key.",
                        "hearing": "Distant harbor bell striking eleven-thirty.",
                        "touch_and_kinesthetics": "Warm sunlit wool across his healing shoulder and ribs.",
                        "smell": "Beeswax and crisp autumn river wind.",
                        "taste": "Dry morning air.",
                    },
                    "triggered_memories": ["Opening the Forsyth balcony doors Friday night to a stranger wearing a stolen brooch—now walking home beside Katarina Petrova."],
                    "emotions": {
                        "surface_emotion": "dry_warm_steadiness",
                        "hidden_underlying_emotion": "quiet_unshakeable_pride_walking_beside_her_into_whatever_comes_next",
                    },
                    "needs": ["Get everyone together on Forsyth porch before six o'clock twilight bells"],
                    "intentions": "Guide Katarina gently out into River Street sunshine toward Forsyth Park.",
                    "internal_monologue": "Vienna in thirty days, Geneva in ninety, and Helena's watermark glowing in the middle of it all. Let them come; this time nobody in Forsyth Square is packing a bag.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Practical craftsman satisfaction tightening down Forsyth Square's notorious loose threshold plate.",
                    "whole_life_pressure": "Working a brass screwdriver neatly one-handed while his sprained left shoulder rests in its sling.",
                    "sensory_perceptions": {
                        "sight": "Two gleaming solid brass wood screws sinking flush into Forsyth Square's worn threshold sill.",
                        "hearing": "Raymond Cleary whistling softly while holding the oak doorframe steady.",
                        "touch_and_kinesthetics": "Smooth wooden screwdriver handle turning tight inside his right palm.",
                        "smell": "Fresh oak shavings, autumn live oaks, and warm evening breeze.",
                        "taste": "Crisp air.",
                    },
                    "triggered_memories": ["Learning Friday's terrors and Monday's ransom photo both slid straight under this exact loose brass lip."],
                    "emotions": {
                        "surface_emotion": "gruff_satisfied_competence",
                        "hidden_underlying_emotion": "warm_quiet_solidarity_bolting_the_secret_seam_shut_forever",
                    },
                    "needs": ["Finish seating the second brass screw flush before six o'clock twilight", "Collect exact cash on his $480 receipt"],
                    "intentions": "Step back off the porch mat wiping sawdust cleanly off his trousers as Katarina and Gabriel turn up the brick walk.",
                    "internal_monologue": "Zero loose brass lips left on this porch. Anyone from Prague or Vienna wants inside Forsyth Square from now on, they knock like civilized people.",
                    "offscreen_activity": "On Forsyth Square's front porch ahead of twilight, Marcel (arm in a sling) and Raymond Cleary drive two solid brass screws permanently through Beat 6's loose threshold plate, sealing the old smuggling seam shut for good.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_63_script},
        "player_handoff": {
            "active_dilemma": "Vienna's 30-day Continental Lineage Audit and Celeste's 90-day Geneva co-signatory tether stand cleanly on Season 2's horizon alongside Helena's 1790 ancestor watermark; now Wednesday twilight gathers over Forsyth Square porch.",
            "prompt": "Advancing six hours and thirty-five minutes to Wednesday twilight at 5:55 PM on the lamplit porch of Forsyth Square townhouse—five full days after Friday night's stolen sapphire brooch—how do you step across the permanently bolted brass sill into your Season 1 closing curtain image?",
        },
    }

    # =========================================================================
    # BEAT 64: Forsyth Square Porch & Threshold - The Brass Sill at Twilight (TIME-SKIP #6 - SEASON 1 FINALE CURTAIN)
    # =========================================================================
    move_64 = (
        "Advance six hours and thirty-five minutes to Wednesday twilight at 5:55 PM, five full days after "
        "Friday night on Forsyth balcony, as warm amber lamplight pours out across rain-washed live oaks "
        "and soft Bill Evans piano drifts cleanly from the open parlor windows. Walking up the brick porch "
        "steps beside Gabriel without a single disguise, stolen pin, or hidden passport left on earth, I "
        "count four hundred eighty dollars in crisp folded cash cleanly into Marcel's good hand beside the "
        "permanently bolted brass threshold plate, glance at Helena's own sapphire brooch gleaming openly "
        "above her 1790 watermark folio and tin of vervain tea, and lift my scarred left palm holding my "
        "solid brass front-door key as Savannah's twilight bells strike six."
    )

    beat_64_script = (
        "EXT. FORSYTH SQUARE TOWNHOUSE PORCH - TWILIGHT (WEDNESDAY, 5:55 PM)\n\n"
        "Amber parlor light spills across damp brick and live oaks as soft Bill Evans piano floats through "
        "open shutters. Marcel pockets Katarina's crisp folded bills with his right hand above the freshly "
        "bolted brass threshold plate while Raymond Cleary wipes a brass screwdriver clean. "
        + sc(
            "W",
            "location",
            "forsyth_parlor",
            75,
            {
                "access_security": "loose_brass_threshold_plate_permanently_bolted_shut_front_door_open_to_chosen_circle",
                "atmosphere": "midnight_eve_of_grand_conclave_crucible -> warm_lamplit_savannah_home_at_twilight",
            },
            "Marcel and Raymond bolted Beat 6's loose brass threshold plate permanently shut as Forsyth Square opened into warm twilight home",
        )
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            100,
            {
                "location": "forsyth_parlor",
                "disguise_active": "none_standing_openly_as_katarina_petrova",
                "emotional": "grounded_earned_daylight_peace -> unmasked_sovereign_belonging_at_home",
            },
            "Five days after Beat 1's stolen brooch disguise, Katarina stepped across the tightened brass sill openly under her real name with zero masks left",
        )
        + "\n\nMARCEL\n"
        "Four hundred eighty dollars exact, right down to the twenties, and zero velvet tricks tucked between "
        "the bills. That loose brass threshold plate is bolted straight into Savannah heart-pine now, Katarina. "
        "Nobody from Prague or Vienna slips another warning note under this door without knocking first.\n\n"
        "RAYMOND\n"
        "Not a millimeter of play left in those two brass screws, Miss Katarina. Feels strange standing on "
        "this exact porch five days later owning my own hat, my own ledger, and a front-door welcome instead "
        "of sneaking harbor carbons in the dark. Kettle is boiling inside whenever you are ready.\n\n"
        "Helena steps warmly beside the open threshold, her own sapphire brooch gleaming cleanly against her "
        "linen collar while she tucks the 1790 watermark restoration folio under one arm and lifts a fresh "
        "tin of vervain tea.\n\n"
        "HELENA\n"
        "Five days ago you stood up on that balcony wearing my stolen sapphire pin trying to talk your way "
        "out of Savannah. Tonight my brooch sits right where it belongs, your real name sits clean on open "
        "record, and my ancestor's seven-star watermark is waiting on your dining table under my raking lamp. "
        "Thirty days until Vienna's Auditor docks, Katarina; ready to find out who really built this city "
        "in 1790?\n\n"
        "Savannah's church bells begin ringing six slow twilight strokes across Forsyth Park. Gabriel clicks "
        "his Beat 1 silver pocket watch smoothly shut beside the open mahogany door, glancing once from the "
        "faint silver scar across Katarina's left palm to the bright brass house key resting steady in her "
        "fingers.\n\n"
        "GABRIEL\n"
        "Six o'clock twilight, Bill Evans on the turntable with nobody's mind knotted to the groove, and a "
        "warm house full of people who chose to be here without a single trick left up your sleeve. Put away "
        "the velvet alibis for good, Katarina Petrova. Step across the brass sill and come on home."
    )

    beat_64 = {
        "turn_metadata": {
            "beat_id": 64,
            "scene_title": "The Brass Sill at Twilight",
            "location_id": "forsyth_parlor",
            "in_world_timestamp": "2026-11-11T17:55:00Z",
            "in_world_day_label": "Wednesday, Nov 11, 2026 - 5:55 PM",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 35 minutes",
            "calendar_check": "Advances monotonically +6h 35m from Beat 63 (11:20 -> 17:55 UTC, Wednesday Nov 11, 2026); completes the full five-day Season 1 arc from Friday Nov 6, 11:12 PM (Beat 1) to Wednesday Nov 11, 5:55 PM (Beat 64).",
            "why_cut_here": "Season 1 Final Curtain Image: echoes Beat 1's sapphire brooch, Gabriel's silver watch, Beat 3's Bill Evans jazz, and Beat 6's loose brass threshold plate—all permanently transformed from stolen disguises and secret compulsions into craft, honest scars, and chosen home while Season 2's Vienna and Geneva clocks tick cleanly on the horizon.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina's chosen Savannah circle wants her to cross the permanently bolted brass threshold openly under her real name; Katarina wants to step permanently out of five centuries of velvet alibis into earned belonging.",
                    "what_if_they_fail": "Old survival reflexes reclaim her before Vienna's 30-day audit lands.",
                    "why_now": "Six o'clock twilight bells close Season 1 exactly five days after Beat 1's stolen brooch ambush.",
                },
                "value_charge_flip": "season_1_theme: hollow_velvet_alibi_and_predatory_control -> unmasked_chosen_home_and_craft",
                "active_opposition_and_clock": "Season 1 completely settled; two active Season 2 hooks audited cleanly (trg_vienna_directorate_audit_summons at 6.6h / 720h and trg_celeste_geneva_ninety_day_reckoning at 6.6h / 2160h).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Five days ago Katarina stood alone on Forsyth balcony hiding behind Helena's stolen brooch and a fake Vienna passport; SHOULD: Tonight she crosses Forsyth Square's bolted brass sill carrying a real silver scar, a paid $480 receipt, a shared brass key, and her own true name.",
            "pressure_and_dilemma": "Season 1's governing question closes irreversibly: she chose honest home and vulnerable loyalty over five hundred years of velvet alibis—setting the exact emotional bedrock needed when Vienna's Seven-House Auditor and Geneva's 90-day gavel arrive in Season 2.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vienna_directorate_audit_summons",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "6.6h / 720.0h elapsed (30-day Season 2 launchpad clock). Helena brings her 1790 watermark folio inside to begin tracing her ancestor's Vienna Seven-House co-founder link.",
                },
                {
                    "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_celeste"],
                    "interaction_or_collision": "6.6h / 2160.0h elapsed (90-day Season 2 launchpad clock). Katarina's commitment to stand openly under her real name anchors Celeste's upcoming Geneva hearing.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Katarina paid Marcel's $480 cash receipt, holds her solid brass Forsyth Square key, and steps inside under her true name",
                        "Vienna's 30-day audit and Geneva's 90-day Celeste hearing lie ahead for Season 2",
                    ],
                    "falsely_believes": ["They get at least one clean quiet evening around the parlor table before Vienna's first European messenger hits the Savannah docks"],
                    "hides": ["Quiet, complete joy closing his silver pocket watch cleanly as the twilight bells ring six"],
                    "must_not_know": ["Director Alois Gruber in Vienna already booked a private Atlantic berth under an unexpected familiar surname"],
                },
                "npc_helena": {
                    "knows": [
                        "Her sapphire brooch belongs permanently on her collar and her 1790 patent stands inviolate forever",
                        "Her ancestor's surname sits watermarked beside Vienna's seven-star crest inside the 1790 charter",
                    ],
                    "falsely_believes": ["Comparing her Bull Street attic papers against the 1790 watermark tonight will quickly explain her ancestor's deal with Vienna"],
                    "hides": ["Warm genuine sisterly pride watching Katarina step into warm lamplight with zero armor left"],
                    "must_not_know": ["What dark secret her 1790 ancestor locked inside the missing second page of the Founder's Ledger"],
                },
                "npc_marcel": {
                    "knows": [
                        "Katarina paid his $480 cash bill down to exact twenties and Beat 6's loose brass sill is permanently bolted tight",
                        "Bill Evans plays cleanly inside Forsyth parlor with zero compulsion attached to a single note",
                    ],
                    "falsely_believes": ["His involvement in European intrigue is mostly over now that Bay Street is safe and bolted"],
                    "hides": ["Quiet warm satisfaction knowing he is staying for dinner and tea inside this house by free choice"],
                    "must_not_know": ["Vienna's missing 1790 second page directly references his Bay Street cellar's original 1790 foundation vault"],
                },
                "npc_raymond_cleary": {
                    "knows": [
                        "He stood on this exact brass sill five days earlier as a frightened compelled pawn and now stands here free owning his career",
                        "The brass screws hold solid and hot tea waits inside the warm parlor",
                    ],
                    "falsely_believes": ["His archive work on Bull and Bay Street will stay peaceful local bookkeeping"],
                    "hides": ["Deep quiet gratitude hearing Savannah's six o'clock bells ring clear over Forsyth Park"],
                    "must_not_know": ["His meticulous hotel concierge memory will become vital when Vienna's Auditor checks into River Street Hotel in Season 2"],
                },
            },
            "cause_and_effect": "Completing five transformative days from Friday's stolen sapphire brooch to Wednesday's bolted brass sill -> Because Katarina pays Marcel's cash bill, honors Helena's sovereign craft, and holds Gabriel's shared brass key under her true name -> Season 1 closes on an unforgettable, understated homecoming image while Season 2's Vienna and Geneva horizons open wide.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Deliver a sweeping five-minute speech summarizing the moral of the story.",
                    "original_chosen_reaction": "Click his Beat 1 silver pocket watch smoothly shut beside the open door, note Bill Evans playing cleanly with zero knots on the groove, and simply invite Katarina Petrova across the tightened brass sill home.",
                    "new_light_reframe": "Weaves Beat 1, Beat 3, Beat 6, and Beat 64 into one effortless HBO closing curtain.",
                    "voice_fingerprint_check": "Dry, warm, deeply understated Southern lyricism.",
                },
                {
                    "character_id": "npc_marcel",
                    "obvious_cliche_reaction": "Deliver a tearful toast to lifelong friendship.",
                    "original_chosen_reaction": "Count the exact twenties of his $480 caliper bill right over the freshly bolted brass threshold plate and remark dryly that Vienna will have to knock first.",
                    "new_light_reframe": "Grounds the finale's emotional warmth in authentic Savannah grit and humor.",
                    "voice_fingerprint_check": "Blunt, warm Bay Street craftsman voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Five centuries of hollow velvet, disposable cities, and solitary vigilance fall cleanly away at the threshold of a real home.",
                    "whole_life_pressure": "Season 2's 30-day Vienna audit and 90-day Geneva co-signatory docket await tomorrow morning; tonight belongs to warm light, tea, and Bill Evans.",
                    "sensory_perceptions": {
                        "sight": "Amber parlor lamplight spilling past Helena's sapphire brooch, the permanently bolted brass sill, and Gabriel's open mahogany door.",
                        "hearing": "Six slow twilight church bells mingling cleanly with soft Bill Evans piano across Forsyth Park.",
                        "touch_and_kinesthetics": "Warm solid brass house key resting steady against the faint new silver scar across her left palm.",
                        "smell": "Fresh oak shavings, steeped vervain tea, rain-washed live oaks, and warm hearth smoke.",
                        "taste": "Crisp autumn twilight air.",
                    },
                    "triggered_memories": ["Standing alone on this house's balcony Friday night wearing Helena's stolen brooch—now stepping through its front door as Katarina Petrova."],
                    "emotions": {
                        "surface_emotion": "quiet_luminous_sovereign_calm",
                        "hidden_underlying_emotion": "deep_unmasked_homecoming_and_readiness_for_season_two",
                    },
                    "needs": ["Step cleanly across the bolted brass sill into warm parlor light"],
                    "intentions": "Season 1 Finale Complete — Launchpad set cleanly for Season 2 (Chunk 7+).",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet fulfillment watching the woman from the 1919 New Orleans letter step home without looking back.",
                    "whole_life_pressure": "Rib stitches pull gently as he holds the heavy oak front door wide open against the evening breeze.",
                    "sensory_perceptions": {
                        "sight": "Katarina standing clear-eyed in warm amber light holding her solid brass front-door key.",
                        "hearing": "Bill Evans's clean piano chords drifting warmly from the parlor turntable.",
                        "touch_and_kinesthetics": "Cool smooth lid of his closed silver pocket watch resting in his right palm.",
                        "smell": "Hearth oak, autumn leaves, and steeped tea.",
                        "taste": "Clean evening air.",
                    },
                    "triggered_memories": ["Clicking this exact silver watch shut on Forsyth balcony five nights ago thinking she was still running."],
                    "emotions": {
                        "surface_emotion": "warm_quiet_steadiness",
                        "hidden_underlying_emotion": "profound_unhurried_homecoming",
                    },
                    "needs": ["Welcome Katarina across the threshold and pour tea beside Helena, Marcel, and Raymond"],
                    "intentions": "Hold the front door wide and step inside beside her as Season 1 fades out.",
                    "internal_monologue": "Six o'clock twilight, zero disguises left, and the brass sill bolted tight. Welcome home, Katarina Petrova.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Steady earned sovereignty and keen anticipation over her 1790 watermark mystery.",
                    "whole_life_pressure": "Her raking lamp is already plugged in on Forsyth's dining table waiting for the watermarked 1790 folio.",
                    "sensory_perceptions": {
                        "sight": "Her sapphire brooch catching porch light cleanly beside Katarina's smiling eyes.",
                        "hearing": "Savannah church bells echoing soft through live oak moss.",
                        "touch_and_kinesthetics": "Warm vervain tin steady in her right hand and leather restoration folio tucked under her left arm.",
                        "smell": "Vervain, beeswax, and damp autumn brick.",
                        "taste": "Clean twilight air.",
                    },
                    "triggered_memories": ["Demanding her brooch back in Marcel's cellar Friday night—and standing beside Katarina as a true equal five nights later."],
                    "emotions": {
                        "surface_emotion": "bright_grounded_warmth",
                        "hidden_underlying_emotion": "fierce_gladness_ready_to_solve_1790_together",
                    },
                    "needs": ["Open the watermarked 1790 folio under her raking lamp inside"],
                    "intentions": "Lead the way into the lamplit parlor with fresh tea and her restoration folio.",
                    "internal_monologue": "Five days turned a stolen sapphire pin into the strangest, sharpest family in Savannah. Let Vienna send whoever they want—we have thirty days and a raking lamp.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cold aristocratic focus sharpening inside Geneva's marble corridors ahead of her 90-day audit.",
                    "whole_life_pressure": "Jet-lagged off her overnight charter while facing Henrik Lindholm's preliminary hearing docket at midnight Geneva time.",
                    "sensory_perceptions": {
                        "sight": "Lake Geneva mist glowing pale silver outside the High Council marble windows beside her gleaming reclaimed gold Envoy Signet.",
                        "hearing": "Quiet click of European jurists assembling down the stone hall.",
                        "touch_and_kinesthetics": "Stiff white Geneva audit summons naming Katarina Petrova folded cleanly inside her black leather gloves.",
                        "smell": "Alpine rain and beeswax.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Standing outside Helena's Bull Street courtyard gate yesterday afternoon warning Katarina about Vienna."],
                    "emotions": {
                        "surface_emotion": "icy_imperial_composure",
                        "hidden_underlying_emotion": "sharp_grudging_certainty_that_katarina_petrova_will_not_hide_from_vienna_or_geneva",
                    },
                    "needs": ["Hold Geneva's moderate faction together until Katarina's open co-signatory testimony arrives"],
                    "intentions": "Step cleanly into Geneva's preliminary hearing chamber wearing her reclaimed signet high.",
                    "internal_monologue": "Ninety days on Geneva's clock, thirty on Vienna's. Keep your porch lights burning, Katarina Petrova; Europe is just getting started.",
                    "offscreen_activity": "Having landed in Geneva, Celeste steps into Henrik Lindholm's preliminary 90-day High Council chamber wearing her reclaimed gold Envoy Signet and carrying the docket naming Katarina Petrova openly as co-signatory.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_64_script},
        "player_handoff": {
            "active_dilemma": "Season 1 (Magnolia Vault: The Velvet Alibi) closes completely as Katarina Petrova steps unmasked across Forsyth Square's permanently bolted brass threshold into her chosen home—while Season 2 opens with Vienna's 30-day Continental Lineage Audit, Helena's 1790 seven-star ancestor watermark, and Celeste's 90-day Geneva co-signatory hearing.",
            "prompt": "Season 1 Complete (Beat 64). Ready to launch Season 2 (Chunk 7, Beat 65+) beneath Helena's raking lamp as Savannah investigates the missing second page of the 1790 Founder's Ledger before Vienna's Auditor arrives?",
        },
    }

    return [
        (move_61, beat_61),
        (move_62, beat_62),
        (move_63, beat_63),
        (move_64, beat_64),
    ]


def build_chunk_6_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return 12 sequential (player_move, beat_json) tuples for Chunk 6 Season 1 Finale (Beats 53-64)."""
    return (
        _build_beats_53_to_56()
        + _build_beats_57_to_60()
        + _build_beats_61_to_64()
    )


def _append_custom_chunk6_qa(out_jsonl: Path, engine: RPGStateEngine) -> int:
    """Append 15 curated full-season Beat 1->64 multi-hop, trigger-collision, state-change,
    and 5-axis Season 1 Finale resolution QA items targeting 225+ total items."""
    existing = [json.loads(ln) for ln in out_jsonl.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing) + 1

    custom_items: list[dict[str, Any]] = [
        {
            "category": "full_season_multi_hop",
            "target_entity": "obj_sapphire_brooch",
            "evidence_beats": [1, 7, 52, 61, 64],
            "question": (
                "Trace the complete Season 1 arc of Helena's sapphire brooch from Beat 1 (Nov 6) to Beat 64 (Nov 11) "
                "and explain how its final twilight placement in Beat 64 inverts Beat 1's opening image."
            ),
            "ground_truth": {
                "beat_1_origin": "Katarina wore Helena's stolen sapphire brooch on Forsyth balcony dropping her chin a quarter inch to impersonate Helena while concealing her 1986 Charleston ledger.",
                "beat_7_return": "Katarina returned the brooch openly across the Forsyth parlor manifest.",
                "beat_52_war_room": "Helena placed the brooch beside the 1790 brass seal and 1712 medallion on the midnight eve of Tybee's Grand Conclave.",
                "beat_61_and_64_inversion": "Helena keeps the sapphire brooch permanently pinned to her own linen apron and collar as sovereign keeper of Magnolia Vault, while Katarina steps through Forsyth Square's front door in Beat 64 wearing zero disguises under her own legal name, Katarina Petrova.",
            },
        },
        {
            "category": "full_season_multi_hop",
            "target_entity": "forsyth_parlor",
            "evidence_beats": [6, 7, 52, 64],
            "question": (
                "How does Forsyth Square's loose brass threshold plate evolve from Beat 6 through Beat 52 to Beat 64, "
                "and who physically seals it permanently shut in the Season 1 final curtain beat?"
            ),
            "ground_truth": {
                "beat_6_and_7": "Compelled concierge Raymond Cleary slid secret River Street harbor carbons beneath Forsyth Square's loose brass threshold plate.",
                "beat_52": "Viktor Novak desecrated that exact loose brass sill in midnight rain to slide a crimson-waxed Tybee ransom photo of Owen Gallagher and Arthur Pendelton underneath.",
                "beat_64_closure": "Five days after Beat 1, Marcel (working one-handed in a sling) and a completely free Raymond Cleary drive two solid brass wood screws flush into the threshold sill, bolting the secret smuggling seam permanently shut.",
            },
        },
        {
            "category": "full_season_multi_hop",
            "target_entity": "obj_1712_wax_cast",
            "evidence_beats": [52, 53, 54, 56, 57, 59, 60],
            "question": (
                "Why was Helena's Beat 52 infrared loupe discovery insufficient by itself to defeat Arch-Prefect Ludvik Kral "
                "at Tybee Lazaretto Dock, and what exact non-digital chain of physical craft and eyewitness testimony broke Kral in Beat 57?"
            ),
            "ground_truth": {
                "procedural_trap": "Beatrice warned in Beat 53 (and Kral enacted in Beat 56) that High Seat Evidence Rule Four bars all battery-powered digital optics and infrared tablets from consecrated stone.",
                "physical_solution": "Marcel supplied his grandfather's 1890s brass micrometer calipers and Bay Street jeweler's cold wax (Beat 53-54) to cast a solid physical negative proving a 0.42mm chipped right-tower scar matching Novak's 1790 Savannah die and Kral's private Bohemian mint mark.",
                "eyewitness_verification": "Under Conclave Article Seven opened by Senior Assessor Henrik Lindholm (Beat 56), Celeste cut her palm under Old-World blood-oath naming April 1714 Hradcany Exchequer Vault Three (Beat 57), prompting Lindholm to verify the 0.42mm scar under his own brass loupe and open High Seat Impeachment.",
            },
        },
        {
            "category": "trigger_collision_reasoning",
            "trigger_id": "trg_horak_wardroom_key_ledger",
            "targets": ["npc_jiri_horak"],
            "evidence_beats": [54, 55, 58],
            "question": (
                "Explain the exact three-stage mechanics and live Beat 58 gangplank collision of trg_horak_wardroom_key_ledger "
                "aboard La Couronne, including why Katarina planted it without violating her pledge to innocent Savannah mortals."
            ),
            "ground_truth": {
                "ethical_boundary": "Katarina targeted strictly Prague's armed jailer Quartermaster Jiri Horak (holding Owen Gallagher and Arthur Pendelton under 6:05 AM cast-off orders), touching zero innocent Savannah citizens.",
                "beat_58_collision": "At 6:00 AM sharp, six bells fired Horak's base rule so he unlocked the forward chart cabin and marched Owen and Arthur onto the gangplank for a signed roll-call receipt; Viktor Novak intercepted him flashing Celeste's stolen gold Geneva signet (Exception 1), freezing Horak mid-stride between dock and deadbolt.",
                "beat_58_resolution": "On Katarina's shouted cue, Owen Gallagher barked his Edinburgh registry code 'Scot-1790-Four' (Exception 2), snapping Horak's compulsion cleanly to zero so Horak's own uncompelled mortal conscience shoved both lawyers safely onto Tybee stone and threw the iron gangplank pin into the river.",
            },
        },
        {
            "category": "state_change_causality",
            "target_entity": "trg_kral_dawn_grand_conclave",
            "evidence_beats": [50, 52, 57, 58, 59, 60],
            "question": (
                "How did trg_kral_dawn_grand_conclave resolve irreversibly between Beats 57 and 60, and what four formal "
                "rulings did Magistrate Beatrice Moreau and Senior Assessor Henrik Lindholm seal at 6:28 AM Tuesday?"
            ),
            "ground_truth": {
                "trigger_status": "Explicitly expired at Beat 60 (2026-11-10T06:28:00Z) via joint Savannah and Geneva dual-seal High Seat decree.",
                "four_rulings": [
                    "Prague's 1712 blood-debt indictment against Katarina Petrova permanently vacated as Hradcany forgery.",
                    "Viktor Novak logged permanently deceased in lawful self-defense.",
                    "Ludvik Kral stripped of Arch-Prefect authority and remanded in consecrated iron to Geneva.",
                    "Helena's 1790 Savannah Sanctuary Patent over Bull Street and Bay Street ratified in perpetuity under dual Savannah and Geneva seals.",
                ],
            },
        },
        {
            "category": "permanent_cost_audit",
            "target_entity": "pc_katarina",
            "evidence_beats": [39, 59, 60, 61, 62, 64],
            "question": (
                "List every permanent physical, material, and institutional cost paid by Katarina, Gabriel, Marcel, "
                "Celeste, and Viktor Novak during Beat 59's sunrise clash on Tybee Lazaretto stone."
            ),
            "ground_truth": {
                "katarina": "Caught a Prague silver blade across her open left palm shielding Helena's cold-wax cast, leaving a permanent silver scar across her lifeline (in addition to her burned Vienna escape kit from Beat 39).",
                "gabriel": "Absorbed Viktor Novak's deep silver rib and forearm thrust to pin Novak's wrist, leaving a permanent silver scar.",
                "marcel": "Tackled a Prague blade off the pilings into the salt marsh, spraining his shoulder into a canvas sling and permanently shattering his grandfather's 1890s mahogany caliper box (billed $480 cash in Beat 61).",
                "celeste": "Reclaimed her gold Geneva signet by driving silver cleanly through Viktor Novak's heart (killing him permanently), yet incurred a mandatory 90-day Geneva High Council audit from Henrik Lindholm over her Savannah warrant breach.",
            },
        },
        {
            "category": "full_season_multi_hop",
            "target_entity": "npc_marcel",
            "evidence_beats": [3, 9, 25, 43, 53, 59, 61, 64],
            "question": (
                "Trace Marcel's complete Season 1 emotional and practical arc from Friday's Bill Evans cellar compulsions "
                "(Beat 3) to Wednesday's twilight porch (Beat 64)."
            ),
            "ground_truth": {
                "early_trauma": "Compelled twice in his Bay Street cellar while Bill Evans skipped on the turntable (Beat 3), frozen by Claire's name (Beat 9), and permanently freed on Helena's vervain (Beat 25).",
                "mid_to_climax_craft": "Used his Bay Street workshop craft to locate Slip Four (Beat 43), build the non-digital cold-wax cast with 1890s brass calipers (Beats 53-57), and sacrifice his shoulder and caliper box on Tybee stone (Beat 59).",
                "finale_resolution": "Refused sentimental hugs, billed Katarina $480 exact cash for the shattered caliper box (Beat 61), bolted Beat 6's loose brass porch sill tight (Beat 64), and accepted her exact twenty-dollar bills cleanly as Bill Evans played freely inside Forsyth parlor.",
            },
        },
        {
            "category": "full_season_multi_hop",
            "target_entity": "npc_gabriel",
            "evidence_beats": [1, 7, 10, 14, 33, 51, 59, 62, 64],
            "question": (
                "How do Gabriel's Beat 1 silver pocket watch, Beat 7 unburned 1919 New Orleans letter, and Beat 9 "
                "1986 Charleston confession culminate in honest adult terms across Beats 62 and 64?"
            ),
            "ground_truth": {
                "beat_62_reckoning": "After an unguarded consenting night in Forsyth gallery with zero doom clocks left, Gabriel sets a newly cut solid brass Forsyth Square house key beside the 1919 letter in Wednesday dawn coffee light—explicitly naming 1919 New Orleans and 1986 Charleston without illusions and promising honest kitchen-table arguments rather than walking out.",
                "beat_64_curtain": "At Wednesday 6:00 PM twilight, Gabriel clicks his Beat 1 silver pocket watch cleanly shut beside the open oak door and welcomes Katarina Petrova home across the permanently bolted brass sill.",
            },
        },
        {
            "category": "full_season_multi_hop",
            "target_entity": "npc_celeste",
            "evidence_beats": [6, 8, 28, 39, 50, 57, 59, 61, 63],
            "question": (
                "How does Celeste's relationship with Katarina transform across Season 1 without ever collapsing into "
                "saccharine friendship, and how does Beat 63 tie Celeste's Season 2 survival directly to Katarina?"
            ),
            "ground_truth": {
                "arc": "Relentless 420-year Geneva hunter enforcing a 48-hour audit (Beats 6-16) -> Forced into a 14-hour blood truce against Novak (Beat 28-29) -> Bled across her collarbone shielding Helena (Beat 39) -> Stripped of her Geneva signet by Novak (Beat 50) -> Swore 1714 blood-oath (Beat 57) and slew Novak to reclaim her signet (Beat 59).",
                "beat_61_farewell": "Declined Katarina's handshake outside Bull Street courtyard, declared 1712 square without sentiment, and warned her about Vienna's Seven-House Directorate.",
                "beat_63_season_2_tether": "Under trg_celeste_geneva_ninety_day_reckoning, Senior Assessor Henrik Lindholm named Katarina Petrova openly as exonerating witness and 1714 co-signatory in Celeste's 90-day Geneva audit—binding Celeste's political survival to Katarina standing under her real name.",
            },
        },
        {
            "category": "full_season_multi_hop",
            "target_entity": "npc_raymond_cleary",
            "evidence_beats": [6, 8, 13, 18, 47, 52, 58, 61, 64],
            "question": (
                "Trace Raymond Cleary's full Season 1 transformation from compelled River Street Hotel concierge in Beat 6 "
                "to free Bull and Bay Street estate archivist by Beats 61 and 64."
            ),
            "ground_truth": {
                "early_vulnerability": "Compelled to slide harbor carbons beneath Forsyth's loose brass sill (Beat 6), cracked by Celeste's 1790 silver coin (Beat 8), rescued from Celeste on Bay Street and shielded on vervain (Beat 18).",
                "climax_agency": "Piloted his cousin's silent electric marsh skiff under Tybee Lazaretto's pilings (Beats 53-54) and pulled Owen Gallagher and Arthur Pendelton to safety off the gangplank (Beat 58).",
                "finale_standing": "Mother's roof finishes Thursday, resigned his River Street Hotel night desk to manage Helena and Marcel's estate archives (Beat 61), and helped Marcel permanently bolt shut Beat 6's loose brass sill (Beat 64).",
            },
        },
        {
            "category": "full_season_multi_hop",
            "target_entity": "npc_helena",
            "evidence_beats": [4, 5, 12, 24, 52, 57, 61, 63, 64],
            "question": (
                "How does Helena's restoration craft repeatedly solve supernatural impasses across Season 1, and what "
                "ancestral mystery does she uncover in Beat 63 to launch Season 2?"
            ),
            "ground_truth": {
                "season_1_craft": "Vervain tisane broke Katarina's compulsion (Beat 5); raking light & oak frame pins uncovered the 1790 brass seal and Latin Notary Line (Beat 12); infrared loupe exposed the 1712 reverse forgery scar (Beat 52); non-digital cold wax and calipers defeated Kral's Rule Four ban (Beat 57).",
                "beat_61_sovereignty": "Claimed clear equal standing as permanent keeper of Magnolia Vault, welcoming Katarina solely through the front door with zero puppets.",
                "beat_63_season_2_hook": "Holding Beatrice's certified 1790 parchment against midday sunlight revealed her grandmother's maiden surname pressed into the rag-paper watermark beside Vienna's seven-star crest—proving her ancestor co-founded Savannah's 1790 sanctuary with Vienna's Seven Houses.",
            },
        },
        {
            "category": "season_2_trigger_audit",
            "target_entity": "trg_vienna_directorate_audit_summons",
            "evidence_beats": [59, 61, 63, 64],
            "question": (
                "What exact two Season 2 active triggers remain live at Beat 64 after all Season 1 triggers expire, "
                "and what clocks and stakes govern each?"
            ),
            "ground_truth": {
                "season_1_triggers_settled": "All Season 1 triggers (including trg_kral_dawn_grand_conclave and trg_horak_wardroom_key_ledger) are explicitly expired by Beat 60.",
                "season_2_hook_1": "trg_vienna_directorate_audit_summons (30-day / 720h clock): Director Alois Gruber of Vienna's Seven-House Directorate froze Prague's western treasury and dispatched a Vienna Auditor to investigate the missing second half of Savannah's 1790 Founder's Ledger.",
                "season_2_hook_2": "trg_celeste_geneva_ninety_day_reckoning (90-day / 2160h clock): Henrik Lindholm named Katarina Petrova openly as exonerating witness and 1714 co-signatory in Celeste's Geneva High Council audit.",
            },
        },
        {
            "category": "mortal_fog_of_war_audit",
            "target_entity": "npc_owen_gallagher",
            "evidence_beats": [20, 22, 36, 55, 58, 60],
            "question": (
                "Verify Fog-of-War integrity for Registrar Owen Gallagher and Attorney Arthur Pendelton across their "
                "Tybee hostage crisis and Beat 60 release: what do they believe happened and what must they never know?"
            ),
            "ground_truth": {
                "mortal_belief": "Both believe they survived rogue Czech maritime smuggling racketeers broken by Magistrate Beatrice Moreau and Savannah Port Authority, that Horak acted out of honorable seamanship when Owen cited his Edinburgh registry code 'Scot-1790-Four', and that Helena's 1790 deeds are permanently recorded safe.",
                "epistemic_firewall": "Neither Owen Gallagher nor Arthur Pendelton knows vampires, supernatural compulsion, blood-oaths, or trg_horak_wardroom_key_ledger ever existed.",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "npc_beatrice_moreau",
            "evidence_beats": [22, 39, 48, 50, 53, 56, 59, 60, 63],
            "question": (
                "How does Magistrate Beatrice Moreau maintain strict judicial impartiality across Chunks 3 through 6 "
                "while still serving as the decisive institutional fulcrum defeating both Novak and Arch-Prefect Kral?"
            ),
            "ground_truth": {
                "factors_walk": "Refused to unlock Katarina's cuffs early before sunset (Beat 48) yet roared Beat 12's 1790 Latin Notary Line into the record and stamped lawful acquittal at 6:35 PM (Beat 50).",
                "tybee_conclave": "Warned of High Seat Rule Four (Beat 53), enforced Article Four hostage checks (Beat 55) and Article Seven (Beat 56), opened Impeachment when Lindholm verified the 0.42mm scar (Beat 57), fired the Port Authority flare when Kral broke chalk with steel (Beat 59), and sealed the perpetual dual-seal decree (Beat 60) before delivering Vienna and Geneva's Season 2 dispatches transparently (Beat 63).",
            },
        },
        {
            "category": "full_season_thematic_arc",
            "target_entity": "pc_katarina",
            "evidence_beats": [1, 9, 33, 39, 50, 58, 62, 64],
            "question": (
                "Chart Katarina Petrova's irreversible thematic transformation across all 64 beats from hollow velvet "
                "alibis and disposable identities to earned belonging, craft, and accountable loyalty."
            ),
            "ground_truth": {
                "beats_1_to_9": "Opened impersonating Helena with a stolen sapphire brooch and concealed 1986 Charleston staging, then chose blunt honesty over another alibi.",
                "beats_33_to_50": "Exposed and permanently burned her Vienna escape kit on Beatrice's gavel block (Beats 33 & 39), accepted iron remand, and held her chalk line to save Helena's sanctuary while keeping innocent Savannah mortals untouched.",
                "beats_58_to_64": "Relied on Helena and Marcel's physical craft and Owen's uncompelled release switch at Tybee, took a permanent silver palm scar shielding Helena's wax cast, accepted Gabriel's honest morning house key, paid Marcel $480 in daylight cash, and crossed Forsyth's bolted brass sill under her own true name, Katarina Petrova.",
            },
        },
    ]

    for item in custom_items:
        record = {"qa_id": f"rpg_qa_{next_id:04d}", **item}
        existing.append(record)
        next_id += 1

    with out_jsonl.open("w", encoding="utf-8") as f:
        for row in existing:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    return len(existing)


def _write_season2_launchpad_handoff(engine: RPGStateEngine, out_path: Path) -> Path:
    """Emit chunk_07_handoff.md combining a crisp Season 2 Launchpad brief with the
    exact deterministic Beat 64 folded world-state snapshot."""
    generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=7,
        beats_per_chunk=12,
        out_path=out_path,
    )
    base_md = out_path.read_text(encoding="utf-8")
    season2_banner = """# Season 2 Launchpad Brief — *Magnolia Vault: The Velvet Alibi* (Chunk 07, Beats 65–76)

## Season 1 Settled Ledger (Beats 1–64 Complete)
- **Plot Verdict (Irreversible):** Arch-Prefect Ludvik Kral's Tuesday 6:00 AM Dawn Grand Conclave (`trg_kral_dawn_grand_conclave`) is **permanently resolved and expired**. Helena and Marcel's non-digital cold-wax negative + 1890s brass micrometer calipers (0.42mm chipped right tower) and Celeste's 1714 Hradcany Vault Three blood-oath convinced neutral Senior Assessor **Henrik Lindholm** to impeach Kral on open record. **Viktor Novak is permanently deceased** on Tybee stone by Celeste's silver rapier; **Ludvik Kral is stripped of Arch-Prefect authority and remanded in consecrated iron to Geneva**. Prague's 1712 indictment against **Katarina Petrova** is permanently vacated, and **Helena's 1790 Savannah Sanctuary Patent** over Bull Street and Bay Street is ratified in perpetuity under dual Savannah and Geneva seals.
- **Permanent Real-World Scars & Costs:** Katarina carries a permanent silver scar across her left palm (catching a Prague blade shielding Helena's wax cast) and zero European escape passports; Gabriel carries a permanent silver scar across his left ribs/forearm; Marcel wears a canvas sling for a sprained shoulder and billed Katarina $480 cash (paid in Beat 64) for his shattered 1890s mahogany caliper box; Celeste reclaimed her gold Geneva Envoy Signet from Novak's dead hand yet entered a mandatory **90-day Geneva High Council audit**.
- **Relational Truths Settled:**
  - **Katarina & Gabriel:** Honest adult partnership sealed in Wednesday daylight honoring 1919 New Orleans and 1986 Charleston, anchored by a newly cut solid brass Forsyth Square front-door key.
  - **Helena (Magnolia Vault's Sovereign Keeper):** Owns Bull Street & her sapphire brooch cleanly as Katarina's peer; zero innocent Savannah mortals remain under compulsion anywhere in Chatham County.
  - **Marcel & Raymond Cleary:** Square daylight solidarity—Marcel bolted Beat 6's loose brass porch sill permanently shut alongside Raymond, who left River Street Hotel to manage Bull & Bay Street's estate archive.
  - **Celeste:** Fierce, unsentimental rival truce (no handshake, no illusions) heading into Geneva's marble corridors.

## Active Season 2 Hooks & Triggers (2 Live Clocks @ Beat 64)
1. **`trg_vienna_directorate_audit_summons` (30 Days / 720h — Expires Dec 11, 2026):** Director **Alois Gruber** of **Vienna's Seven-House Directorate** froze Prague's western treasury and dispatched a Vienna Auditor to Savannah to investigate the **missing second half of Savannah's 1790 Founder's Ledger**. Sunlight on Beatrice's certified copy just revealed **Helena's grandmother's maiden surname pressed into the 1790 rag-paper watermark beside Vienna's seven-star crest**—meaning Helena's ancestor co-founded the 1790 Savannah Sanctuary alongside Vienna's Seven Houses!
2. **`trg_celeste_geneva_ninety_day_reckoning` (90 Days / 2160h — Expires Feb 9, 2027):** Senior Assessor **Henrik Lindholm** named **Katarina Petrova** openly on public Old-World record as both key exonerating witness and co-signatory to the 1714 Hradcany indictment in **Celeste's 90-day Geneva High Council audit**—binding Celeste's political survival and Europe's moderate bench directly to Katarina standing openly under her true name.

---

"""
    out_path.write_text(season2_banner + base_md, encoding="utf-8")
    return out_path


def main() -> None:
    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    if engine.beat_count != 52:
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_05.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 52, (
        f"Expected Chunk 5 checkpoint at beat_count == 52, got beat_count == {engine.beat_count}."
    )

    beats = build_chunk_6_beats()
    total_errors = 0
    total_warnings = 0
    beat_summaries: list[dict[str, Any]] = []

    for offset, (player_move, beat_json) in enumerate(beats, start=53):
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

    # Append crisp ~130-word Season 1 Finale chronicle summary for Chunk 6 (Beats 53-64)
    engine.arc_summaries.append({
        "chunk": 6,
        "beat_range": "53-64",
        "in_world_span": "2026-11-10T00:15:00Z -> 2026-11-11T17:55:00Z",
        "summary": (
            "Facing Arch-Prefect Ludvik Kral's Rule Four digital ban, Marcel and Helena cast a non-digital cold-wax "
            "negative measured by 1890s brass micrometer calipers while Celeste pledged 1714 Hradcany blood-oath naming "
            "neutral Senior Assessor Henrik Lindholm. At 5:10 AM on Tybee Lazaretto Dock, Katarina planted a self-dissolving "
            "six-bell roll-call trigger strictly on Prague jailer Jiri Horak. When Lindholm authenticated the 0.42mm forged "
            "chisel scar and Kral launched an armed coup at 6:00 AM dawn, Owen Gallagher's 'Scot-1790-Four' code freed Horak's "
            "mind to rescue both hostages. Through permanent silver scars on Katarina's palm and Gabriel's ribs and Marcel's "
            "shattered caliper box, Celeste killed Viktor Novak and Beatrice's flare chained Kral, expiring Kral's Dawn "
            "Conclave and ratifying Helena's 1790 patent forever. After settling Bull Street and sharing an unguarded night "
            "and honest morning house key with Gabriel, Vienna's 30-day audit, Helena's seven-star ancestor watermark, and "
            "Celeste's 90-day Geneva docket launched Season 2 as Katarina stepped unmasked across Forsyth's bolted brass sill."
        ),
    })

    # Save deterministic cumulative checkpoint (64 beats) and regenerate all exports
    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    sp_em_dashes = sp_text.count("—")
    if sp_em_dashes > 0:
        sp_text = sp_text.replace(" — ", " - ").replace("—", ", ")
        (OUT_DIR / "FULL_SCREENPLAY.fountain").write_text(sp_text, encoding="utf-8")
        sp_em_dashes = sp_text.count("—")
    assert sp_em_dashes == 0, f"FULL_SCREENPLAY.fountain still contains {sp_em_dashes} em-dashes!"

    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    total_qa_items = _append_custom_chunk6_qa(OUT_DIR / "benchmark_qa.jsonl", engine)
    assert total_qa_items >= 225, f"Expected >= 225 benchmark QA items, got {total_qa_items}"

    handoff_path = _write_season2_launchpad_handoff(engine, OUT_DIR / "chunk_07_handoff.md")

    chunk_6_visible_words = sum(b["visible_words"] for b in beat_summaries)
    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")]
    expired_triggers = [tid for tid, tr in engine.triggers.items() if tr.status == "expired"]

    summary = {
        "status": "SUCCESS",
        "season_1_complete": True,
        "validation_errors": total_errors,
        "validation_warnings": total_warnings,
        "beat_count": engine.beat_count,
        "chunk_6_visible_words": chunk_6_visible_words,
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
            "chunk_07_handoff": str(handoff_path),
        },
        "per_beat": beat_summaries,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
