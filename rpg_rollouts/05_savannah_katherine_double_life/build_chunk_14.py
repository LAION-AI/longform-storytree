#!/usr/bin/env python3
"""Build, validate, fold, and export Chunk 14 - Season 3 Finale (Beats 177-192) of:
Magnolia Vault: The Velvet Alibi (05_savannah_katherine_double_life).

Season 3 Finale: Christmas Low Tide & The Noon Convergence.
Resumes deterministically from the verified Chunk 13 Season 3 Act III checkpoint
(beat_count == 176) via RPGStateEngine.load_checkpoint(OUT_DIR) (auto-rebuilding via
build_chunk_13.py if beat_count != 176 for 100% reproducibility), advances 16 sequential
HBO-grade beats (Beats 177-192) with monotonic ISO timestamps across New Orleans, Savannah,
and Lake Geneva, validates every beat with 0 errors and 0 warnings, resolves and retires all
four active Season 3 triggers cleanly on Saturday Dec 26 at 12:00 PM CST (with zero innocent
Savannah or New Orleans mortals compelled), plants 2 crisp Season 4 hooks/triggers, saves
cumulative world_state.json and beats.jsonl (192 beats), and exports FULL_SCREENPLAY.fountain
(all 192 beats, zero em-dashes), benchmark_qa.jsonl (appending rich Beat 1->192 cross-season
multi-hop & trigger-closure QA items), and chunk_15_handoff.md (Season 4 Launchpad handoff).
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


def _build_beats_177_to_180() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 177-180: Christmas Eve sluice blueprint and Gabriel/Camille clash inside
    Camille's consecrated 1842 studio; Christmas Eve Bi-River intelligence wire exposing
    Clarisse's 1790 public preservation endowment and Vasseur's autonomous warning; earned
    consensual Christmas Eve night fading cleanly into Christmas morning's early low-tide
    alert; and wading through unconsecrated Bayou St. John marshland to force open Camille's
    grandfather's 1842 east overflow sluice."""

    # =========================================================================
    # BEAT 177: Camille's 1842 Studio - The Ironwork Sluice Blueprint
    # =========================================================================
    move_177 = (
        "Advancing two hours and fifteen minutes to Thursday Christmas Eve at 4:30 PM CST "
        "(5:30 PM EST / 11:30 PM CET) inside Dr. Camille Bouchard-Dupre's consecrated 1842 "
        "Garden District ironwork studio while Gulf rain hammers the high leaded panes, I set "
        "the fused silver Gulf Sanctuary Key cleanly beside Camille's 1951 grandfather's Bayou "
        "St. John Customhouse Cistern sluice drawings under her raking lamp. Leaving uncompelled "
        "Maître Simone Broussard wholly untouched on the speaker as she relays Orleans Parish "
        "Levee Board's Christmas low-tide window, I ask Camille straight how we reach that "
        "submerged vault without walking straight into Henri Delacroix's front quay ambush."
    )

    beat_177_script = (
        "INT. DR. CAMILLE BOUCHARD-DUPRE'S 1842 GARDEN DISTRICT IRONWORK STUDIO - LATE AFTERNOON (THURSDAY, DEC 24, 2026 - 4:30 PM CST)\n\n"
        "Rain sheets down tall glass panes above scarred oak drafting tables. Uncompelled Camille "
        "weights her grandfather's yellowed 1951 Bayou St. John sluice blueprint with iron tongs "
        "as Maître Simone Broussard's dry voice cracks over the speaker. "
        + sc(
            "W",
            "object",
            "obj_bayou_cistern_sluice_blueprint",
            25,
            {
                "spatial_location": "nola_camille_workshop_drafting_table",
                "physical_condition": "1951_grandfather_repair_drawing_marking_hidden_1842_east_overflow_sluice",
                "ownership_possession": "held_by_uncompelled_camille_bouchard",
            },
            "Camille spread her grandfather's 1951 ironwork blueprint showing an auxiliary east overflow sluice gate into the Old Bayou St. John Customhouse Cistern",
        )
        + "\n\nBROUSSARD (V.O.)\n"
        "Orleans Parish Levee Board just posted their Christmas storm bulletin, Camille. Pumps "
        "drop Bayou St. John to brief low water tomorrow afternoon between two-ten and three-forty "
        "Central before floodgates slam shut at seven sharp. And my wharf clerk saw six of Henri "
        "Delacroix's men already stringing work lamps across the old customhouse front quay. "
        "Walk down that main brick ramp tomorrow, and you walk straight into their teeth.\n\n"
        "CAMILLE\n"
        "Good thing Henri Delacroix never crawled under a mud culvert in his life, Simone. Look "
        "ninety yards east of the main quay on my grandfather's 1951 sheet: an auxiliary 1842 "
        "cypress-and-iron overflow sluice hidden behind cypress knees. My grandfather rebuilt its "
        "bronze ratchet gear after the 1947 hurricane. Nobody opens those rusted tumblers without "
        "my forged torque wrench and my hands on the pin.\n\n"
        "Gabriel sets his steel thermos down hard against pine, his gaze turning flint-sharp "
        "straight across the drafting table at Camille without softening an inch. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "emotional": "granite_unshakeable_command -> sharp_protective_friction",
                "social_relational": "trying_to_keep_mortal_camille_out_of_unconsecrated_marsh_combat",
            },
            "Gabriel objected bluntly to bringing mortal Camille onto unconsecrated Bayou St. John marshland against Delacroix and Rochefort",
        )
        + "\n\nGABRIEL\n"
        "Stop right there, Doctor. You are a mortal architectural historian, not an immortal "
        "brawler, and Sternberg's Exception One dies the second your boots leave this courtyard! "
        "Hand Katarina your forged wrench, show her the ratchet bevel tonight, and stay behind "
        "your consecrated iron gate tomorrow while Katarina and I pull the cylinder out!\n\n"
        "CAMILLE\n"
        "Excuse me, Monsieur Gabriel? Try turning a salt-seized 1842 bronze ratchet with raw "
        "vampire muscle in black water, and you will snap the spindle clean off, sealing Clarisse's "
        "vault past Tuesday! This is my great-grandmother's deed, my grandfather's ironwork, and "
        "my studio escrow sitting in parish registry. Do not talk over my head like I am fragile "
        "porcelain!\n\n"
        "HELENA\n"
        "She is right, Gabriel, and I am walking straight beside her with vervain in my pocket "
        "and my sapphire key in oilskin. We won Vienna because ordinary hands did what five "
        "centuries of muscle could not. Katarina, settle the division of labor right now before "
        "Savannah and Geneva come onto the evening wire."
    )

    beat_177 = {
        "turn_metadata": {
            "beat_id": 177,
            "scene_title": "The Ironwork Sluice Blueprint",
            "location_id": "nola_camille_workshop",
            "in_world_timestamp": "2026-12-24T22:30:00Z",
            "in_world_day_label": "Thursday, Dec 24, 2026 - 4:30 PM CST / 5:30 PM EST / 11:30 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 15 minutes",
            "calendar_check": "Advances monotonically +2h 15m from Beat 176 (2026-12-24T20:15:00Z -> 2026-12-24T22:30:00Z, Thu Dec 24 4:30 PM CST). 43h 30m remain to Sat Dec 26 noon convergence; 26h 30m remain to Friday 7:00 PM floodgate closure.",
            "why_cut_here": "Establishes the concrete physical entry path into the flooded cistern (the 1842 east overflow sluice), exposes Delacroix's front quay ambush, and ignites honest, earned friction between Gabriel's protective instinct and Camille's fiercely autonomous craft sovereignty.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Camille want a viable bypass around Delacroix's front quay ambush while Gabriel tries to keep mortal Camille behind consecrated iron.",
                    "what_if_they_fail": "Forcing the front quay walks straight into Delacroix and Rochefort on unconsecrated ground; snapping the rusted sluice spindle seals the 1919 Release past Dec 26 noon.",
                    "why_now": "Orleans Parish pumps open only one narrow Christmas afternoon low-tide window (2:10-3:40 PM CST) before storm floodgates seal solid at 7:00 PM.",
                },
                "value_charge_flip": "team_unity: shared_resolve -> sharp_protective_friction_over_mortal_risk",
                "active_opposition_and_clock": "All 4 Season 3 compacts ticking (43h 30m to Sat Dec 26 noon); Delacroix's men already ringing the Bayou St. John front quay; Alois Gruber airborne toward New Orleans.",
                "someone_behaves_badly": "Gabriel bluntly orders Camille to hand over her wrench and stay behind her consecrated gate like a bystander, sparking Camille's sharp Creole rebuke backed by Helena.",
            },
            "core_problem": "IS: The front quay is ringed by Delacroix's immortals on unconsecrated marshland where Exception 1 gives zero shield, and the sole hidden entry requires Camille's mortal ironwork skill; SHOULD: Protecting mortal loved ones cannot mean stripping their autonomy when their own living craft is the key to victory.",
            "pressure_and_dilemma": "Bringing mortal Camille and Helena onto unconsecrated marsh risks real blood against Delacroix and Rochefort; leaving Camille behind risks snapping the salt-seized 1842 sluice spindle and forfeiting both rivers.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "43h 30m remain to Sat Dec 26 noon; Bayou St. John's single Christmas low-tide window narrows the extraction of Clarisse's Original 1919 Mutual Wharf Release.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Alois Gruber is airborne to preside personally over Saturday's final Atlantic verdict.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Exception 1 explicitly stops at Camille's consecrated courtyard; Bayou St. John municipal marshland is physically unprotected, while Exception 2 still strictly bars compelling any mortal.",
                },
                {
                    "trigger_id": "trg_s3_geneva_paris_1919_fiduciary_counterlock",
                    "status": "active_latent",
                    "targets": ["npc_celeste", "npc_alois_gruber", "npc_henrik_lindholm", "npc_mathilde_sternberg", "npc_helena", "npc_camille_bouchard", "pc_katarina"],
                    "interaction_or_collision": "Neutral Dual-Key Escrow holds Celeste's 1919 Paris bank cleanly pending Saturday noon delivery of the 1919 Mutual Wharf Release.",
                },
            ],
            "who_knows_what": {
                "npc_camille_bouchard": {
                    "knows": [
                        "Bayou St. John hits low water Friday between 2:10 PM and 3:40 PM CST before floodgates close at 7:00 PM",
                        "Her grandfather's 1842 east overflow sluice bypasses Delacroix's front quay guard",
                    ],
                    "falsely_believes": ["Low tide will stay steady at 2:10 PM rather than shifting earlier with Lake Pontchartrain winds"],
                    "hides": ["Genuine chill at confronting immortals in waist-deep dark marsh, masked behind fierce craft pride"],
                    "must_not_know": ["That Rochefort hired two Antwerp salvage divers with thermal lances for 2:00 PM Christmas Day"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Delacroix's men already hold the front brick quay with zero Exception 1 protection on municipal marshland",
                        "His Beat 23 Austrian bar locks forever if Dec 26 fails",
                    ],
                    "falsely_believes": ["Raw immortal strength alone could force the rusted 1842 sluice gate without Camille"],
                    "hides": ["Haunting memory of nearly watching Helena bleed in Vienna and Tybee, driving his sharp protective reflex"],
                    "must_not_know": ["That Etienne Vasseur is quietly walking toward Camille's gate to slip an autonomous warning"],
                },
                "npc_helena": {
                    "knows": [
                        "Both Bouchard cousins hold the fused 34mm silver Gulf Sanctuary Key",
                        "Camille's grandfather's ironwork knowledge is irreplaceable inside the submerged cistern",
                    ],
                    "falsely_believes": ["Only Delacroix's retainers are watching the front quay"],
                    "hides": ["Quiet awe seeing Camille stand straight up to Gabriel's protective grit"],
                    "must_not_know": ["What Clarisse's original 1790 indenture actually earmarked the 18,000 oz bullion for"],
                },
            },
            "cause_and_effect": "Beat 176 revealed the Original 1919 Mutual Wharf Release sits inside the unconsecrated, storm-flooded Bayou St. John Cistern -> Because Broussard confirms Delacroix ringed the front quay and Camille unveils her grandfather's 1842 east overflow sluice -> Gabriel clashes sharply with Camille over mortal risk before Helena backs Camille's sovereignty and turns to Savannah and Geneva's evening wire.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Agree smoothly with every plan without questioning the danger to mortal allies.",
                    "original_chosen_reaction": "Cut sharply across Camille demanding she hand over her wrench and stay behind consecrated iron, prioritizing mortal survival over diplomacy.",
                    "new_light_reframe": "Grounds Gabriel's protective flaws realistically while letting Camille assert equal adult agency.",
                    "voice_fingerprint_check": "Blunt, protective century-old realist thinking in concrete boundaries, steel, and blood cost.",
                },
                {
                    "character_id": "npc_camille_bouchard",
                    "obvious_cliche_reaction": "Agree meekly to wait at home while immortals handle the dangerous run.",
                    "original_chosen_reaction": "Refuse to be sidelined, pointing out that brute immortal strength would snap the 1842 bronze ratchet spindle and lose everything.",
                    "new_light_reframe": "Makes living craft physically indispensable to the Season 3 climax.",
                    "voice_fingerprint_check": "Technical Creole architectural ironworker grounded in ratchets, bronze spindles, and hurricane history.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Recognizing her own old solo-martyrdom reflex inside Gabriel's protective order makes her respect Camille's stubborn stand twice as much.",
                    "whole_life_pressure": "43h 30m to Saturday noon; must protect mortal allies on unconsecrated ground without stripping their agency.",
                    "sensory_perceptions": {
                        "sight": "Yellowed 1951 blueprint ink weighted by forged iron tongs beside the gleaming sapphire-bronze silver key.",
                        "hearing": "Gulf squall rain hammering leaded glass and Gabriel's thermos hitting pine.",
                        "touch_and_kinesthetics": "Warm brass lamp light across her Beat 59 scarred left palm; Beat 119 left-rib scar steady under wool.",
                        "smell": "Forge oil, crushed lemon vervain, and wet cypress rain.",
                        "taste": "Bitter chicory.",
                    },
                    "triggered_memories": ["Helena forcing her to burn the solo Vienna petition back in Beat 90."],
                    "emotions": {
                        "surface_emotion": "measured_tactical_clarity",
                        "hidden_underlying_emotion": "quiet_amusement_watching_camille_outstubborn_gabriel",
                    },
                    "needs": ["Unite Gabriel, Helena, and Camille around a clean Christmas Day extraction plan", "Hear Savannah and Geneva's Christmas Eve intelligence wire"],
                    "intentions": "Await player move bridging Savannah and Geneva's evening briefing.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_camille_bouchard",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain keeps her mind razor-sharp; four generations of Creole craft pride flare instantly whenever anyone suggests she stay on the porch.",
                    "whole_life_pressure": "Her $168,200 parish registry escrow and Tulane preservation standing hang on pulling the 1919 Release before Friday 7:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Red floodgate marks penciled across her grandfather's 1951 drafting linen.",
                        "hearing": "Gabriel's flat refusal clashing against steady Christmas Eve rain.",
                        "touch_and_kinesthetics": "Heavy knurled steel of her grandfather's forged torque wrench under her fingers.",
                        "smell": "Linseed oil, hot vervain, and damp plaster.",
                        "taste": "Sharp herbal tea.",
                    },
                    "triggered_memories": ["Watching her grandfather re-bushing bronze flood pins by lantern light when she was fifteen."],
                    "emotions": {
                        "surface_emotion": "fierce_craft_defiance",
                        "hidden_underlying_emotion": "cold_nerves_braced_by_stubborn_family_honor",
                    },
                    "needs": ["Hold equal standing on tomorrow's Bayou St. John run", "Keep her grandfather's 1842 ratchet intact"],
                    "intentions": "Insist on unlocking the east overflow sluice herself while letting Katarina and Gabriel guard the stone causeway.",
                    "internal_monologue": "Snap that bronze spindle with vampire speed and we lose everything before five o'clock. I am wading into that bayou with my own wrench whether Gabriel likes it or not.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Remembering how close Viktor Novak and Ludvik Kral came to spilling mortal blood drives him to draw hard protective lines.",
                    "whole_life_pressure": "43h 30m until his Beat 23 Austrian customs bar either lifts forever or bolts shut for life.",
                    "sensory_perceptions": {
                        "sight": "Camille's steady unblinking stare across the raking lamp and Helena standing shoulder to shoulder beside her.",
                        "hearing": "Broussard's crisp warning about six Delacroix men ringing the front quay.",
                        "touch_and_kinesthetics": "Cool silver pocket watch inside his wool coat; permanent Beat 59 rib scar steady.",
                        "smell": "Wet brick, iron dust, and lemon vervain.",
                        "taste": "Dark coffee.",
                    },
                    "triggered_memories": ["Catching Novak's silver lunge in Beat 31 outside Bull Street studio."],
                    "emotions": {
                        "surface_emotion": "sharp_protective_friction",
                        "hidden_underlying_emotion": "grudging_respect_recognizing_he_cannot_sideline_bouchard_women",
                    },
                    "needs": ["Ensure nobody gets cornered inside a flooded brick vault", "Learn what Savannah and Geneva traced before midnight"],
                    "intentions": "Accept Camille's craft role only if Katarina and he lock down every stone choke point inside the cistern.",
                    "internal_monologue": "Two Bouchard cousins, both stubborn as river oak. Fine. If she brings her wrench into that marsh, Katarina and I make sure nobody gets within ten feet of either of them.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_etienne_vasseur",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Completely uncompelled since Beat 171, nursing bruised Creole pride after Rochefort blamed him for losing Perdido Street.",
                    "whole_life_pressure": "Watches Rochefort's Belgian salvage divers unload thermal lances onto his Bayou St. John wharf without asking his leave.",
                    "sensory_perceptions": {
                        "sight": "Two Belgian divers bolting oxygen tanks beside his 1841 cypress hoist.",
                        "hearing": "Rochefort barking Flemish orders across wet Louisiana timber.",
                        "touch_and_kinesthetics": "Folded cotton-rag wharf note dry inside his waistcoat pocket.",
                        "smell": "Diesel exhaust fouling bayou rain.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Camille speaking 'Bayou St. John, June 1842, Square and Paid' to free his mind cleanly on Tuesday."],
                    "emotions": {
                        "surface_emotion": "icy_creole_dignity",
                        "hidden_underlying_emotion": "spiteful_satisfaction_tipping_rocheforts_hand_autonomously",
                    },
                    "needs": ["Remind Antwerp that nobody brings Belgian blowtorches onto Bayou St. John without Creole leave"],
                    "intentions": "Walk calmly through Christmas Eve rain and slip an unsigned wharf note through Camille's forged iron gate.",
                    "internal_monologue": "Rochefort brings Antwerp divers with thermal lances onto my bayou and treats me like a clerk. Doctor Bouchard-Dupre freed my head cleanly on Perdido Street; let us see how Brussels likes an even field tomorrow.",
                    "offscreen_activity": "Completely uncompelled, Etienne Vasseur walks through Garden District rain toward Camille's 1842 iron gate carrying a folded wharf note exposing Rochefort's 2:00 PM thermal-lance salvage divers.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_177_script},
        "player_handoff": {
            "active_dilemma": "Delacroix's men already ring the Bayou St. John front quay, Camille's 1842 east overflow sluice is the sole hidden way in, and Gabriel just clashed sharply with Camille over bringing mortal hands onto unconsecrated marshland.",
            "prompt": "How do you settle the team's Christmas Day roles with zero condescension and open the live Christmas Eve Savannah-Geneva intelligence wire?",
        },
    }

    # =========================================================================
    # BEAT 178: Camille's 1842 Studio - Christmas Eve on Both Rivers
    # =========================================================================
    move_178 = (
        "Advancing one hour and forty-five minutes to Thursday Christmas Eve at 6:15 PM CST "
        "(7:15 PM EST / Friday 1:15 AM CET) after backing Camille's equal standing on tomorrow's "
        "east sluice run while Gabriel and I claim every stone choke point inside the cistern, "
        "I switch Beatrice Moreau's encrypted Savannah speaker and Celeste's Lake Geneva line "
        "live together. As Camille steps back inside from her rain-washed iron gate holding a "
        "folded cotton-rag note slipped cleanly through the mail slot, I ask uncompelled Lukas "
        "Steiner, Dr. Margot Beauchamp, and Celeste what Savannah's 1790 archives and Geneva's "
        "flight logs just uncovered."
    )

    beat_178_script = (
        "INT. DR. CAMILLE BOUCHARD-DUPRE'S 1842 GARDEN DISTRICT IRONWORK STUDIO - EVENING (THURSDAY, DEC 24, 2026 - 6:15 PM CST / 7:15 PM EST / FRI 1:15 AM CET)\n\n"
        "Warm yellow lamp glow answers Christmas Eve rain on the glass. Uncompelled Camille lays "
        "an unsigned cotton-rag Bayou St. John wharf slip straight onto the drafting table as "
        "Lukas Steiner's excited Viennese cadence rings clear from Savannah. "
        + sc(
            "M",
            "person_or_agent",
            "npc_lukas_steiner",
            25,
            {
                "emotional": "chilled_urgent_clarity -> triumphant_archival_precision",
                "knowledge_gained": "clarisses_1790_bullion_is_chartered_public_bi_river_preservation_endowment",
            },
            "Uncompelled Lukas Steiner and Margot Beauchamp verified Clarisse Bouchard's 1790 bullion deposit was legally chartered as a public Bi-River Maritime and Historic Craft Preservation Endowment",
        )
        + "\n\nLUKAS STEINER (V.O.)\n"
        "Merry Christmas Eve from Whitaker Archive, Miss Katarina and Doctor Bouchard-Dupre! "
        "Doctor Beauchamp and I just cross-referenced Clarisse Bouchard's 1790 quarantine bullion "
        "indenture against Savannah Folio 1790-VII! Listen closely before Vienna claims those "
        "eighteen thousand ounces are private contraband: Clarisse chartered every single bar in "
        "1790 as an irrevocable Bi-River Public Maritime and Historic Craft Preservation Endowment "
        "split cleanly between Savannah's Whitaker Archive and New Orleans's Creole Preservation Guild!\n\n"
        "MARGOT (V.O.)\n"
        "Not one ounce of private pirate gold, Helena! Deliver that 1919 Mutual Wharf Release "
        "Saturday noon, and neither Haus Bruckner nor Antwerp can touch a gram of it; it funds "
        "both cities' workshops and public ledgers for the next century!\n\n"
        "MARCEL (V.O.)\n"
        "Hear that, Camille? Tell Gabriel not to drop my Bay Street deposit money in any bayou "
        "mud tomorrow! We are holding the Savannah porch warm until you four fly home!\n\n"
        "CELESTE (V.O.)\n"
        "Lovely holiday cheer from Georgia, now listen to Geneva's midnight radar before you "
        "toast cider, Katarina. Director Alois Gruber's Vienna charter filed its Lakefront New "
        "Orleans landing slot for tomorrow night, Christmas evening, at eight-forty Central. Henrik "
        "Lindholm and Mathilde von Sternberg are already seated on Lake Geneva waiting for "
        "Saturday noon. Now tell me what Camille just pulled out of her rain slot.\n\n"
        "Camille flattens the damp cotton-rag wharf note under the raking lamp, her dark eyes "
        "bright with wry Creole astonishment. "
        + sc(
            "W",
            "object",
            "obj_vasseur_autonomous_wharf_note",
            50,
            {
                "spatial_location": "nola_camille_workshop_drafting_table",
                "physical_condition": "unsigned_1841_cotton_rag_note_warning_of_rocheforts_2pm_thermal_lance_divers",
                "ownership_possession": "delivered_voluntarily_by_uncompelled_etienne_vasseur",
            },
            "Uncompelled Etienne Vasseur voluntarily slipped an anonymous cotton-rag note through Camille's gate warning that Rochefort hired two Antwerp divers with thermal lances for 2:00 PM Christmas Day",
        )
        + "\n\nCAMILLE\n"
        "I know this exact watermarked cotton paper from my grandfather's wharf receipts: Etienne "
        "Vasseur! Completely uncompelled since Tuesday, zero strings on his head, and read his "
        "single sentence: 'Antwerp brought two salvage divers with thermal lances onto my quay "
        "for two o'clock tomorrow; Belgian blowtorches do not belong on Creole stone.'\n\n"
        "GABRIEL\n"
        "Thermal lances at two o'clock sharp. Rochefort is not waiting for Clarisse's silver key; "
        "he plans to burn straight through the front brick seal while low tide opens. Which means "
        "we drop into that east overflow sluice before two, pull the 1919 Release clean, and get "
        "out before the bayou rises."
    )

    beat_178 = {
        "turn_metadata": {
            "beat_id": 178,
            "scene_title": "Christmas Eve on Both Rivers",
            "location_id": "nola_camille_workshop",
            "in_world_timestamp": "2026-12-25T00:15:00Z",
            "in_world_day_label": "Thursday, Dec 24, 2026 - 6:15 PM CST / 7:15 PM EST / Fri 1:15 AM CET",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 45 minutes",
            "calendar_check": "Advances monotonically +1h 45m from Beat 177 (2026-12-24T22:30:00Z -> 2026-12-25T00:15:00Z, Thu Dec 24 6:15 PM CST / Fri 1:15 AM CET). 41h 45m remain to Sat Dec 26 noon.",
            "why_cut_here": "Pays off two major long-horizon threads organically: Clarisse's 18,000 oz bullion is proven a Public Bi-River Preservation Endowment (no cheap personal jackpot!) and freeing Etienne Vasseur cleanly in Beat 171 earns an uncompelled Creole warning about Rochefort's 2:00 PM thermal-lance divers.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Helena want full legal clarity on the 1790 bullion and Gruber's exact flight slot before Christmas morning.",
                    "what_if_they_fail": "Rochefort's Belgian salvage divers burn through the front cistern wall at 2:00 PM sharp and destroy the Original 1919 Mutual Wharf Release before Saturday noon.",
                    "why_now": "Thermal lances bypass the need for Clarisse's silver key entirely, compressing tomorrow's window down to minutes.",
                },
                "value_charge_flip": "tactical_advantage: key_monopoly_safe -> key_monopoly_bypassed_by_thermal_lances",
                "active_opposition_and_clock": "41h 45m to Sat Dec 26 noon; Rochefort's 2:00 PM thermal-lance salvage strike; Alois Gruber landing Lakefront at 8:40 PM Christmas night.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Having the only 34mm silver key no longer stops Rochefort from cutting through brick with Belgian thermal lances at 2:00 PM; SHOULD: Honest solidarity across both rivers and uncompelled Creole pride give them the exact warning needed to beat Antwerp into the vault.",
            "pressure_and_dilemma": "They cannot delay past early Christmas afternoon without losing the 1919 Release to thermal lances, yet entering early puts mortal Camille and Helena directly inside a flooded vault minutes ahead of Rochefort's breach.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "41h 45m left; Vasseur's autonomous tip reveals Rochefort will breach the front cistern at 2:00 PM Christmas Day using thermal lances.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Lukas Steiner and Margot Beauchamp verify the 18,000 oz 1790 bullion is a public Bi-River Preservation Endowment, fortifying Savannah's statutory case ahead of Gruber's 8:40 PM Christmas landing.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Zero innocent mortals compelled; Vasseur's tip came strictly from uncompelled Creole honor after Beat 171's clean release.",
                },
                {
                    "trigger_id": "trg_s3_geneva_paris_1919_fiduciary_counterlock",
                    "status": "active_latent",
                    "targets": ["npc_celeste", "npc_alois_gruber", "npc_henrik_lindholm", "npc_mathilde_sternberg", "npc_helena", "npc_camille_bouchard", "pc_katarina"],
                    "interaction_or_collision": "Celeste tracks Gruber's Vienna flight manifest while Henrik Lindholm and Mathilde von Sternberg guard Neutral Dual-Key Escrow in Geneva.",
                },
            ],
            "who_knows_what": {
                "npc_lukas_steiner": {
                    "knows": [
                        "Clarisse Bouchard's 1790 bullion deposit is legally chartered as a public Bi-River Maritime and Historic Craft Preservation Endowment",
                        "Savannah Folio 1790-VII matches Clarisse's New Orleans indenture",
                    ],
                    "falsely_believes": ["Tomorrow's retrieval is simply a stormy holiday probate inspection"],
                    "hides": ["Warm Christmas Eve homesickness softened by hearing his mother flies to Savannah in January"],
                    "must_not_know": ["Anything supernatural about vampires, thermal-lance ambushes, or immortal enmities"],
                },
                "npc_camille_bouchard": {
                    "knows": [
                        "Etienne Vasseur voluntarily warned them about Rochefort's 2:00 PM thermal-lance divers",
                        "The 18,000 oz bullion is a public Bi-River preservation trust benefiting Tulane and Creole ironworkers as well as Savannah",
                    ],
                    "falsely_believes": ["Low tide still peaks at 2:10 PM rather than shifting earlier"],
                    "hides": ["Deep satisfaction seeing uncompelled respect pay off in real Louisiana ink"],
                    "must_not_know": ["What personal buyout Alois Gruber plans to offer at her gate Christmas night"],
                },
                "npc_celeste": {
                    "knows": [
                        "Alois Gruber's Vienna charter lands at New Orleans Lakefront tomorrow at 8:40 PM CST",
                        "Rochefort brought thermal lances onto Bayou St. John",
                    ],
                    "falsely_believes": ["Gruber will stay strictly inside his hotel suite until Saturday noon"],
                    "hides": ["Dry, unsentimental pride watching Katarina's clean Beat 171 release of Vasseur bear fruit"],
                    "must_not_know": ["That Gruber intends to walk straight to Camille's iron gate Christmas evening"],
                },
            },
            "cause_and_effect": "Resolving the team's roles opens the evening Savannah-Geneva briefing -> Because Lukas Steiner proves Clarisse's 1790 bullion is a public preservation endowment and uncompelled Etienne Vasseur tips Rochefort's 2:00 PM thermal-lance breach -> The team locks onto an early Christmas afternoon east-sluice run ahead of Antwerp's blowtorches and Gruber's 8:40 PM landing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_etienne_vasseur",
                    "obvious_cliche_reaction": "Switch sides dramatically and burst into Camille's studio swearing loyalty.",
                    "original_chosen_reaction": "Remain dignified and distant, slipping one terse, unsigned cotton-rag wharf note through the rain slot strictly out of wounded Creole craft pride against Belgian blowtorches.",
                    "new_light_reframe": "Rewards Katarina's clean Beat 171 dissolution of Vasseur's trigger with realistic, grounded self-interest rather than cheap conversion.",
                    "voice_fingerprint_check": "Laconic 1841 Creole cotton factor communicating through watermarked rag paper and territorial contempt for Brussels.",
                },
                {
                    "character_id": "npc_lukas_steiner",
                    "obvious_cliche_reaction": "Announce they just became billionaires from 18,000 oz of treasure.",
                    "original_chosen_reaction": "Verify from Savannah Folio 1790-VII that Clarisse chartered the bullion as a public Bi-River Preservation Endowment, turning treasure into institutional permanence.",
                    "new_light_reframe": "Eliminates any cheap jackpot reset and deepens the daylight-craft theme.",
                    "voice_fingerprint_check": "Precise Viennese-trained appellate archive fellow citing 1790 indenture clauses.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seeing Etienne Vasseur return an uncompelled favor purely because Camille honored her word on Perdido Street lands deeper than five centuries of velvet leverage ever did.",
                    "whole_life_pressure": "Must get some rest beside Gabriel tonight before an early Christmas afternoon wade into flooded Bayou St. John.",
                    "sensory_perceptions": {
                        "sight": "Damp cotton-rag note resting beneath the magnifying lamp beside the gleaming silver key.",
                        "hearing": "Marcel's warm Bay Street rasp and Celeste's alpine clarity across two speakers.",
                        "touch_and_kinesthetics": "Dry wool warmth against her knitted Beat 119 left ribs.",
                        "smell": "Vervain steam, wet rain, and heated pine.",
                        "taste": "Clean humid air.",
                    },
                    "triggered_memories": ["Handing Camille the written Exception 2 off-switch card in Beat 166."],
                    "emotions": {
                        "surface_emotion": "steady_clear_eyed_command",
                        "hidden_underlying_emotion": "quiet_vindication_watching_honesty_pay_off_in_real_time",
                    },
                    "needs": ["Retire to Royal Street for one honest Christmas Eve night beside Gabriel before tomorrow's storm run"],
                    "intentions": "Await player move closing Christmas Eve and stepping into Royal Street parlor with Gabriel.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_camille_bouchard",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Clarisse chartered 18,000 ounces for living Savannah and New Orleans workshops lights up every preservation bone in her body.",
                    "whole_life_pressure": "Needs to pack oilskins, waterproof lanterns, and her grandfather's torque wrench before sleeping behind consecrated iron.",
                    "sensory_perceptions": {
                        "sight": "Vasseur's watermarked 1841 cotton-rag script glistening damp under the lamp.",
                        "hearing": "Margot Beauchamp's delighted laugh ringing from Savannah.",
                        "touch_and_kinesthetics": "Warm steel of her grandfather's wrench belt laid out on the workbench.",
                        "smell": "Linseed oil and rainwater.",
                        "taste": "Warm lemon vervain.",
                    },
                    "triggered_memories": ["Her father complaining that New Orleans historic trades never had permanent endowment funding."],
                    "emotions": {
                        "surface_emotion": "bright_wry_determination",
                        "hidden_underlying_emotion": "deep_gratitude_knowing_her_ancestors_built_for_craft_not_greed",
                    },
                    "needs": ["Prepare dry waterproof gear with Helena tonight", "Beat Rochefort's 2:00 PM divers tomorrow"],
                    "intentions": "Lock her consecrated iron gate after Katarina and Gabriel head back to Royal Street and check tide charts before dawn.",
                    "internal_monologue": "A public Bi-River preservation endowment. Clarisse and Adeline really did build for the next hundred years. Wait until Dean Fontenot hears that on Saturday.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Thermal lances strip away the last illusion of a polite legal wait; tomorrow is physical stone, water, and steel.",
                    "whole_life_pressure": "Tomorrow evening Gruber lands; Saturday noon settles his Beat 23 Austrian customs bar permanently.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm, unmasked profile lit gold by the drafting lamp.",
                        "hearing": "Celeste logging Gruber's 8:40 PM Lakefront slot.",
                        "touch_and_kinesthetics": "Steady weight of his silver pocket watch against his wool coat.",
                        "smell": "Wet magnolia leaves and coffee.",
                        "taste": "Crisp night damp.",
                    },
                    "triggered_memories": ["Standing on wet Bourbon Street in October 1919 believing he stood alone."],
                    "emotions": {
                        "surface_emotion": "taut_focused_readiness",
                        "hidden_underlying_emotion": "deep_unhurried_devotion_wanting_christmas_eve_with_katarina",
                    },
                    "needs": ["Take Katarina back to Royal Street for Christmas Eve before tomorrow's storm run"],
                    "intentions": "Walk Katarina back to Royal Street parlor once Helena and Camille bolt the Garden District gate.",
                    "internal_monologue": "Vasseur tipped Rochefort's blowtorches on his own free will. Tonight we lock out the rain, hold one honest Christmas Eve, and tomorrow we beat Antwerp into that cistern.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sebastian_rochefort",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Stung by losing Perdido Street's auction to Article 2652 and eager to present Alois Gruber with the 1919 Release the instant his jet touches Lakefront.",
                    "whole_life_pressure": "Must crack the front stone cistern door cleanly at 2:00 PM Christmas Day before Bayou St. John floodgates lock at 7:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Waterproof halogen lamps stacked beside Belgian thermal lances in Delacroix's carriage house.",
                        "hearing": "Henri Delacroix pacing wet flagstones impatiently.",
                        "touch_and_kinesthetics": "Cold brass casing of a Belgian oxygen regulator.",
                        "smell": "Wet mortar and diesel.",
                        "taste": "Dry cognac.",
                    },
                    "triggered_memories": ["Pieter De Vries laying Gruber's eight-million-franc indemnity ribbon flat in Savannah."],
                    "emotions": {
                        "surface_emotion": "silky_flemish_confidence",
                        "hidden_underlying_emotion": "cold_desperation_to_erase_savannahs_humiliation_before_gruber_lands",
                    },
                    "needs": ["Crack the front cistern wall at 2:00 PM tomorrow and seize the 1919 Mutual Wharf Release"],
                    "intentions": "Deploy two immortal salvage cutters onto Bayou St. John's front quay at first low water.",
                    "internal_monologue": "Let Savannah celebrate their little key. A three-thousand-degree Belgian lance does not care about thirty-four millimeters of sapphire, and by eight-forty tomorrow night I lay that release straight into Alois Gruber's palm.",
                    "offscreen_activity": "Inside Henri Delacroix's carriage house, Sebastian Rochefort inspects his two immortal Antwerp salvage cutters and thermal lances ahead of tomorrow's Bayou St. John strike.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_178_script},
        "player_handoff": {
            "active_dilemma": "Uncompelled Vasseur warned that Rochefort's thermal-lance cutters hit the front cistern wall at 2:00 PM Christmas Day, while Alois Gruber lands at 8:40 PM Christmas night.",
            "prompt": "With Helena and Camille bolted safe behind consecrated iron for the night, how do you spend Christmas Eve with Gabriel inside your Royal Street parlor before tomorrow's low-tide strike?",
        },
    }

    # =========================================================================
    # BEAT 179: Royal Street Parlor - Christmas Eve Without Alibis (Intimacy #1)
    # =========================================================================
    move_179 = (
        "Advancing four hours and fifty-five minutes to Christmas Eve night at 11:10 PM CST "
        "inside our candlelit Royal Street hotel parlor after walking back through steady French "
        "Quarter rain while Helena and Camille sleep safe behind consecrated 1842 iron, I lay my "
        "damp wool coat across the rosewood chair beside Gabriel's closed Beat 1 silver pocket "
        "watch. Stepping cleanly into Gabriel's warm embrace with zero ghosts left from October "
        "1919 and zero velvet masks between us, I let his warm palms slide unhurried beneath my "
        "silk collar as our lips meet slow along jaw, neck, collarbone, and parted mouth, resting "
        "my Beat 59 scarred palm warm across his silver-scarred ribs in mingled breath and equal "
        "adult parity before fading cleanly to black straight into Christmas morning at 7:15 AM "
        "CST as Helena and Camille rap briskly on our oak door carrying oilskins and an urgent "
        "early tide bulletin."
    )

    beat_179_script = (
        "INT. ROYAL STREET HOTEL PARLOR - NEW ORLEANS - CHRISTMAS EVE NIGHT (THURSDAY, DEC 24, 2026 - 11:10 PM CST)\n\n"
        "Candlelight warms French Quarter plaster and Gabriel's closed silver watch. Gabriel slips "
        "dark silk off Katarina's shoulders, cupping her cheek gently. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "emotional": "taut_focused_readiness -> deeply_anchored_christmas_eve_devotion",
                "social_relational": "october_1919_fully_redeemed_in_unguarded_french_quarter_parity",
            },
            "Gabriel and Katarina shared unhurried, deeply consenting adult intimacy on Christmas Eve inside French Quarter candlelight before tomorrow's Bayou St. John strike",
        )
        + "\n\nGABRIEL\n"
        "Fifty minutes to Christmas Day inside the exact French Quarter where 1919 split us "
        "apart for a century, Katarina, and tonight neither Henri Delacroix nor Alois Gruber owns "
        "a single breath in this room. Stop counting tides for a few hours and stay right here "
        "inside my reach.\n"
        "Let my lips move slow along your jaw and down the warm curve of your neck, kissing the "
        "soft hollow above your collarbone while my palms trace easy down your spine, waist, and "
        "hips. Easy over that knitted Beat One-Nineteen rib scar, love; feel how warm and steady "
        "your skin stays against mine with every last mask gone, just parted lips, slow breath, "
        "and both of us carrying the exact same weight until morning.\n\n"
        "Katarina rests her scarred palm over his silver rib line, tilting softly into his kisses. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "nola_french_quarter_parlor",
                "emotional": "steady_clear_eyed_command -> unmasked_christmas_parity_ready_for_bayou_dawn",
            },
            "Katarina met Gabriel in full unguarded consenting closeness on Christmas Eve before cutting cleanly into Christmas morning's early low-tide alert",
        )
        + "\n\nGABRIEL\n"
        "One hundred and seven years redeemed in honest candlelight, Katarina Petrova. No fire "
        "escapes left anywhere in Louisiana; just warm skin, quiet breath, and your mouth against mine.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. ROYAL STREET HOTEL PARLOR - CHRISTMAS MORNING (FRIDAY, DEC 25, 2026 - 7:15 AM CST)\n\n"
        "Gray morning light hits steaming chicory mugs as Helena and Camille step inside holding "
        "yellow oilskins and a printed levee bulletin.\n\n"
        "CAMILLE\n"
        "Merry Christmas, you two, now pull your boots on fast! Lake Pontchartrain wind swung "
        "north at four this morning and pushed Bayou St. John's drainage schedule forty minutes "
        "ahead! Low tide peaks at one-thirty sharp instead of two-ten, and the floodgate crews "
        "are already prepping early storm boards!\n\n"
        "HELENA\n"
        "Which means Rochefort's divers will probably push their thermal lances forward too. "
        "Oilskins, boots, vervain flasks, and Clarisse's fused sapphire key are packed in the "
        "trunk downstairs. Drink your coffee hot; we roll onto Bayou St. John ahead of noon.\n\n"
        "GABRIEL\n"
        "Give us five minutes to pull on wool and boots, Helena. We hit that east cypress marsh "
        "before Rochefort's lances finish warming up."
    )

    beat_179 = {
        "turn_metadata": {
            "beat_id": 179,
            "scene_title": "Christmas Eve Without Alibis",
            "location_id": "nola_french_quarter_parlor",
            "in_world_timestamp": "2026-12-25T13:15:00Z",
            "in_world_day_label": "Friday, Dec 25, 2026 - 7:15 AM CST (from Christmas Eve 11:10 PM CST)",
        },
        "author_simulation": {
            "time_step_duration": "13 hours",
            "calendar_check": "Advances monotonically +4h 55m to Christmas Eve 11:10 PM CST, then fades cleanly +8h 05m into Christmas morning Fri Dec 25 7:15 AM CST (2026-12-25T13:15:00Z). 28h 45m remain to Sat Dec 26 noon.",
            "why_cut_here": "Delivers the Finale's first earned consensual adult sensual sequence (50% warm non-graphic literary prose / 50% crisp HBO fade-to-black) redeeming October 1919 in French Quarter candlelight, then cuts directly into Christmas morning's wind-shifted early low-tide shock.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel claim one unguarded Christmas Eve before tomorrow's storm run, then Helena and Camille push them straight into accelerated low-tide departure.",
                    "what_if_they_fail": "Missing the shifted 1:30 PM low tide puts them behind Rochefort's thermal lances inside rising floodwater.",
                    "why_now": "North winds off Lake Pontchartrain just pulled Bayou St. John's single extraction window forward by forty minutes.",
                },
                "value_charge_flip": "tempo: unhurried_candlelit_devotion -> sudden_christmas_morning_tide_compression",
                "active_opposition_and_clock": "28h 45m to Sat Dec 26 noon; shifted 1:30 PM Christmas low tide; floodgates closing at 7:00 PM; Alois Gruber landing 8:40 PM.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Even nature refuses to hold still for Christmas morning, shifting Bayou St. John's tide forty minutes early right into Rochefort's cutters; SHOULD: Grounded mutual devotion without masks fuels calm, unified execution under tightening pressure.",
            "pressure_and_dilemma": "They have barely six hours to stage on unconsecrated marsh, bypass Delacroix's guards, and open Camille's rusted east sluice ahead of both rising water and Belgian blowtorches.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "28h 45m to Sat Dec 26 noon; Lake Pontchartrain wind shift compresses Bayou St. John low tide to 1:30 PM CST.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Alois Gruber crosses the Atlantic toward his 8:40 PM Christmas landing.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Unconsecrated marshland remains outside Exception 1; zero innocent mortals compelled under Exception 2.",
                },
                {
                    "trigger_id": "trg_s3_geneva_paris_1919_fiduciary_counterlock",
                    "status": "active_latent",
                    "targets": ["npc_celeste", "npc_alois_gruber", "npc_henrik_lindholm", "npc_mathilde_sternberg", "npc_helena", "npc_camille_bouchard", "pc_katarina"],
                    "interaction_or_collision": "Neutral Dual-Key Escrow holds firm on Lake Geneva waiting on today's retrieval.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Bayou St. John low tide moved forward 40 minutes to 1:30 PM CST",
                        "October 1919's wound between him and Katarina is fully healed in equal daylight parity",
                    ],
                    "falsely_believes": ["They can slip through the east sluice cleanly before Rochefort notices"],
                    "hides": ["Quiet resolve to step between Delacroix's cane and Katarina's stitched ribs if steel comes out"],
                    "must_not_know": ["That Rochefort already adjusted his salvage divers to match the exact same 1:30 PM tide shift"],
                },
                "npc_camille_bouchard": {
                    "knows": [
                        "North winds shifted Bayou St. John low water to 1:30 PM CST",
                        "Levee crews are already staging early storm boards ahead of 7:00 PM closure",
                    ],
                    "falsely_believes": ["Her grandfather's east sluice ratchet will turn cleanly once oiled"],
                    "hides": ["Brisk Christmas morning adrenaline tempered by steady Creole focus"],
                    "must_not_know": ["How close Rochefort's thermal lance already is to breaching the front stone bulkhead"],
                },
            },
            "cause_and_effect": "Completing Christmas Eve intelligence gives Katarina and Gabriel one earned unguarded night -> Because Lake Pontchartrain north winds pull Bayou St. John's low tide forward by forty minutes on Christmas morning -> All four mobilize immediately in oilskins and headlamps for the 1:25 PM east overflow sluice insertion.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Deliver melodramatic vows or brood over his customs bar all night.",
                    "original_chosen_reaction": "Anchor Christmas Eve in warm, unhurried physical presence honoring 1919 honestly, then snap straight into crisp boots-on morning focus the second Camille knocks.",
                    "new_light_reframe": "Balances genuine HBO sensual warmth with unsentimental dramatic urgency.",
                    "voice_fingerprint_check": "Steady, grounded cadence pairing quiet tenderness with exact historical memory.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Waking unmasked beside Gabriel inside the exact French Quarter that broke them in 1919 leaves zero lingering hunger for flight.",
                    "whole_life_pressure": "Shifted 1:30 PM low tide gives them one narrow window before thermal lances and storm floodgates close.",
                    "sensory_perceptions": {
                        "sight": "Steaming chicory mugs, yellow waterproof oilskins, and Camille's printed levee bulletin.",
                        "hearing": "Rain drumming steady on French Quarter slate and Helena's brisk morning footsteps.",
                        "touch_and_kinesthetics": "Warm linen against her knitted left ribs and Beat 59 scarred palm.",
                        "smell": "Dark chicory, beeswax candle smoke, and wet cypress air.",
                        "taste": "Rich black coffee.",
                    },
                    "triggered_memories": ["Leaving a folded note on Bourbon Street in October 1919 versus walking out together today."],
                    "emotions": {
                        "surface_emotion": "serene_focused_readiness",
                        "hidden_underlying_emotion": "deep_anchored_love_making_today_worth_every_scar",
                    },
                    "needs": ["Reach Bayou St. John's east cypress marsh ahead of 1:30 PM low tide", "Keep Helena and Camille safe on unconsecrated ground"],
                    "intentions": "Await player move advancing to Bayou St. John's flooded east overflow sluice.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "One hundred and seven years of 1919 distance have dissolved into unshakeable partnership.",
                    "whole_life_pressure": "28h 45m until his Beat 23 Austrian customs bar either lifts forever or locks for life.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm gaze across morning steam as Camille spreads the wind-shifted levee notice.",
                        "hearing": "Christmas morning church bells muted by Gulf squall wind.",
                        "touch_and_kinesthetics": "Warm porcelain mug and permanent Beat 59 silver rib line beneath dark cotton.",
                        "smell": "Chicory, damp oilskin, and rain.",
                        "taste": "Hot dark roast.",
                    },
                    "triggered_memories": ["Sitting beside her in Forsyth gallery the morning before Vienna."],
                    "emotions": {
                        "surface_emotion": "calm_focused_command",
                        "hidden_underlying_emotion": "deep_fulfilled_devotion_braced_for_bayou_water",
                    },
                    "needs": ["Lead the approach into the east overflow sluice silently before 1:30 PM"],
                    "intentions": "Grab his dark wool coat, waterproof torch, and flank Katarina into Camille's truck.",
                    "internal_monologue": "Forty minutes earlier means Rochefort will not sit idle either. Good. We hit the east marsh before one-thirty and pull that cylinder out clean.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain keeps her nerves ice-clear; holding Clarisse's fused sapphire key feels like closing a circle that began in Beat 1.",
                    "whole_life_pressure": "Must safeguard the 34mm silver Gulf Sanctuary Key dry inside oilskin until they reach the inner plinth.",
                    "sensory_perceptions": {
                        "sight": "Gabriel and Katarina's quiet, unguarded morning poise before Camille's urgent knock.",
                        "hearing": "Camille rattling heavy brass carabiner clips against rubber boots.",
                        "touch_and_kinesthetics": "Fused sapphire-bronze silver key weighty inside her oiled leather pouch.",
                        "smell": "Lemon vervain, rubber boots, and strong chicory.",
                        "taste": "Sharp herbal warmth.",
                    },
                    "triggered_memories": ["First lifting Clarisse's copper plate out of Bay Street's cellar vault with Marcel."],
                    "emotions": {
                        "surface_emotion": "crisp_sovereign_urgency",
                        "hidden_underlying_emotion": "warm_relief_seeing_katarina_and_gabriel_finally_whole",
                    },
                    "needs": ["Get all four onto Bayou St. John ahead of the shifted low tide"],
                    "intentions": "Keep the fused key dry and stay glued to Camille's shoulder once the east grate opens.",
                    "internal_monologue": "Look at them: zero masks, zero runaway bags. Let us pull Clarisse's release out of that bayou and bring both cities home.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henri_delacroix",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four hundred years of French Quarter territorial pride bristling at Rochefort's Belgian salvage gear on Bayou St. John.",
                    "whole_life_pressure": "Must secure the Original 1919 Mutual Wharf Release before Alois Gruber lands at 8:40 PM tonight.",
                    "sensory_perceptions": {
                        "sight": "Wind-whipped gray bayou water dropping rapidly against green-moss customhouse pilings.",
                        "hearing": "Diesel generator idling behind canvas tarps on the front brick quay.",
                        "touch_and_kinesthetics": "Cold silver cane handle gripped tight inside black kid leather.",
                        "smell": "Brackish marsh mud and diesel.",
                        "taste": "Cold storm air.",
                    },
                    "triggered_memories": ["Standing on Bourbon Street in October 1919 dictating his Silence Covenant to Katarina."],
                    "emotions": {
                        "surface_emotion": "impeccable_creole_menace",
                        "hidden_underlying_emotion": "sharp_suspicion_that_katarina_will_not_walk_down_the_front_ramp",
                    },
                    "needs": ["Intercept Katarina and the Bouchard heirs on unconsecrated municipal ground"],
                    "intentions": "Order Rochefort's salvage cutters to start burning the front customhouse bulkhead at 1:15 PM to match the wind-shifted low tide.",
                    "internal_monologue": "North wind dropped the bayou forty minutes early. Start the thermal lances at one-fifteen, Sebastian; if Katarina Petrova wants 1919, she can bleed for it off consecrated stone.",
                    "offscreen_activity": "On Bayou St. John's front customhouse quay, Henri Delacroix notes the wind-shifted early low water and signals Sebastian Rochefort to start his thermal-lance breach forty minutes ahead of schedule.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_179_script},
        "player_handoff": {
            "active_dilemma": "North winds pulled Bayou St. John's low tide forward to 1:30 PM CST, compressing the window right against Rochefort's Belgian thermal-lance cutters.",
            "prompt": "Advancing into Christmas afternoon's storm marsh, how do you lead Gabriel, Helena, and Camille through Bayou St. John's hidden 1842 east overflow sluice?",
        },
    }

    # =========================================================================
    # BEAT 180: Bayou St. John East Marsh - The Overflow Sluice
    # =========================================================================
    move_180 = (
        "Advancing six hours and ten minutes to Christmas afternoon at 1:25 PM CST along the "
        "unconsecrated cypress marsh ninety yards east of the Old Bayou St. John Customhouse "
        "quay where Grafin von Sternberg's Exception One offers zero shield, I wade quietly "
        "into waist-deep brackish low water beside Gabriel, Sovereign Eighth Peer Helena, and "
        "Dr. Camille Bouchard-Dupre beneath low gray storm clouds. Hearing the unmistakable "
        "hiss of Belgian thermal lances echoing early across the main brick quay, I take the "
        "high cypress flank beside Gabriel to watch Delacroix's upper parapet sentries while "
        "Camille works her grandfather's forged iron torque wrench onto the rusted 1842 east "
        "overflow sluice tumblers."
    )

    beat_180_script = (
        "EXT. OLD BAYOU ST. JOHN CUSTOMHOUSE - EAST CYPRESS OVERFLOW SLUICE - DAY (FRIDAY, DEC 25, 2026 - 1:25 PM CST)\n\n"
        "Cold gray storm rain dimples brackish waist-deep marsh water around mossy cypress knees. "
        "Ninety yards west, blue-white sparks and diesel rumble carry sharp off the front customhouse "
        "quay as uncompelled Camille braces her boots against submerged limestone and locks her "
        "grandfather's forged torque wrench straight onto the rusted 1842 bronze sluice hub. "
        + sc(
            "W",
            "location",
            "nola_bayou_st_john_cistern",
            50,
            {
                "atmosphere": "storm_whipped_unconsecrated_marsh_under_active_thermal_breach",
                "access_security": "front_quay_under_rochefort_thermal_cutters_east_1842_sluice_engaged_by_camille",
            },
            "Katarina, Gabriel, Helena, and Camille reached the unconsecrated Bayou St. John Customhouse Cistern's hidden east sluice just as Rochefort's cutters started breaching the front wall early",
        )
        + "\n\nGABRIEL\n"
        "Hear that hiss from the front quay, Katarina? Rochefort caught the same Pontchartrain "
        "wind shift we did; his thermal lances are already chewing through the outer brick bulkhead! "
        "Two armed Syndicate enforcers walking the upper stone parapet fifty yards west, zero "
        "mortal city workers anywhere on this marsh. How long on that bronze hub, Camille?\n\n"
        "CAMILLE\n"
        "Give me thirty honest seconds and keep your hands off my wrench handle, Gabriel! Feel "
        "those two inner brass detents my grandfather re-cut in 1951? Quarter turn counter-clockwise "
        "to break the salt crust, oil the sleeve, THEN pull straight! Brute force snaps the pin; "
        "steady wrist torque walks it right open!\n\n"
        "Helena steadies Camille's oilskin shoulder with one hand while pressing her waterproof "
        "leather key pouch tight against her ribs, glancing up toward the wet stone parapet.\n\n"
        "HELENA\n"
        "One of Delacroix's parapet watchers just paused beside the north cypress oak! Stay dead "
        "still beneath the moss overhang, everybody. Wait: he is looking straight down at "
        "Rochefort's sparks instead of east. Come on, Camille, one clean turn!\n\n"
        "CLACK-GRIND. Salt-crusted bronze yields smoothly under Camille's steady leverage; the "
        "forged 1842 iron grate swings inward eighteen inches above dark bayou water, spilling "
        "cold lime-scented air straight out of the vaulted stone cistern. "
        + sc(
            "M",
            "person_or_agent",
            "npc_camille_bouchard",
            25,
            {
                "location": "nola_bayou_st_john_cistern",
                "emotional": "bright_wry_determination -> fierce_craft_vindication",
            },
            "Camille's uncompelled ironwork skill broke the salt-seized 1842 sluice detents cleanly without snapping the spindle",
        )
        + "\n\nCAMILLE\n"
        "There is my grandfather's 1951 bronze pin, unbroken to the millimeter! Duck low under "
        "the stone lintel before the wash pulls back in!\n\n"
        "GABRIEL\n"
        "Fair play, Doctor Bouchard-Dupre; I owe you an apology and a dry coat after noon "
        "tomorrow! Katarina, take point inside that stone tunnel; I bring up the rear behind "
        "Helena and Camille and latch this grate half-closed behind us so those front lights do "
        "not spot our wake! Move!"
    )

    beat_180 = {
        "turn_metadata": {
            "beat_id": 180,
            "scene_title": "The Overflow Sluice",
            "location_id": "nola_bayou_st_john_cistern",
            "in_world_timestamp": "2026-12-25T19:25:00Z",
            "in_world_day_label": "Friday, Dec 25, 2026 - 1:25 PM CST",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 10 minutes",
            "calendar_check": "Advances monotonically +6h 10m from Beat 179 (2026-12-25T13:15:00Z -> 2026-12-25T19:25:00Z, Fri Dec 25 1:25 PM CST). 22h 35m remain to Sat Dec 26 noon; 5h 35m to floodgate closure.",
            "why_cut_here": "Drops the ensemble straight onto unconsecrated storm marshland where Exception 1 gives zero protection, vindicates Camille's living craft over brute immortal strength, and escalates tension as Rochefort's thermal lances are already cutting through the front bulkhead minutes away.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Camille must break the salt-seized 1842 bronze sluice hub silently while Katarina and Gabriel shield the flank from Delacroix's upper parapet watchers.",
                    "what_if_they_fail": "Snapping the spindle traps them outside while Rochefort's thermal lances cut straight into the vault and destroy the 1919 Mutual Wharf Release.",
                    "why_now": "Rochefort caught the wind-shifted low tide too and is already burning through the outer brick wall ninety yards west.",
                },
                "value_charge_flip": "entry_access: sealed_outer_marsh -> breached_inner_vault_race_against_thermal_lances",
                "active_opposition_and_clock": "22h 35m to Sat Dec 26 noon; Rochefort's thermal lances already burning the front cistern bulkhead; armed immortal Syndicate enforcers patrolling the upper parapet.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Both factions are racing into the exact same flooded 1790 brick cistern from opposite ends on unconsecrated ground; SHOULD: Precision craft and silent coordination beat noisy brute force to the central plinth.",
            "pressure_and_dilemma": "Entering the cramped flooded stone tunnel seals them inside the same chamber Rochefort's blowtorches are about to crack open, leaving zero clean retreat if they take too long.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Physical race inside the Bayou St. John Cistern for Clarisse's Original 1919 Mutual Wharf Release.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Tomorrow's Atlantic verdict depends entirely on retrieving the wet-ink 1919 Release intact today.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Unconsecrated municipal marshland lies strictly outside Exception 1; zero mortal city workers are present so Exception 2 remains spotless.",
                },
                {
                    "trigger_id": "trg_s3_geneva_paris_1919_fiduciary_counterlock",
                    "status": "active_latent",
                    "targets": ["npc_celeste", "npc_alois_gruber", "npc_henrik_lindholm", "npc_mathilde_sternberg", "npc_helena", "npc_camille_bouchard", "pc_katarina"],
                    "interaction_or_collision": "Celeste's Neutral Dual-Key Escrow awaits tomorrow noon's live Orleans Parish presentation.",
                },
            ],
            "who_knows_what": {
                "npc_camille_bouchard": {
                    "knows": [
                        "Her grandfather's 1951 bronze detents turned cleanly without snapping",
                        "Rochefort's thermal lances are already cutting the front cistern bulkhead",
                    ],
                    "falsely_believes": ["The front bulkhead brick is thick enough to hold Rochefort back for twenty minutes"],
                    "hides": ["Sharp thrill hearing Gabriel freely apologize and respect her ironwork craft"],
                    "must_not_know": ["That Rochefort's cutters are already through the outer mortar layer and will breach within twenty minutes"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Two armed immortal Syndicate enforcers patrol the upper stone parapet with zero mortal bystanders nearby",
                        "Camille's craft opened the hidden east sluice cleanly",
                    ],
                    "falsely_believes": ["Latching the east grate half-shut will hide their wake long enough to slip back out unseen"],
                    "hides": ["Genuine respect for Camille's steady nerve in waist-deep storm water"],
                    "must_not_know": ["That Delacroix himself is already stepping onto the front causeway beside Rochefort"],
                },
            },
            "cause_and_effect": "Wind-shifted low tide launches an early insertion -> Because Camille's uncompelled ironwork skill frees her grandfather's rusted 1842 east overflow sluice while Rochefort's lances burn the front quay -> All four slip inside the dark vaulted 1790 cistern minutes ahead of Antwerp's breach.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Stay stiffly stubborn after Camille proves him wrong.",
                    "original_chosen_reaction": "Own his mistake cleanly in one dry line ('I owe you an apology and a dry coat after noon tomorrow') and pivot straight into rear-guard discipline.",
                    "new_light_reframe": "Shows earned adult maturity and deepens trust across the quartet before combat hits.",
                    "voice_fingerprint_check": "Crisp, practical, zero-ego tactical voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Brackish bayou water stinging cold around her wool coat sharpens five centuries of ambush awareness without clouding her focus on keeping Helena and Camille whole.",
                    "whole_life_pressure": "Must reach the central limestone plinth, unlock Clarisse's chest, and secure the 1919 Release before Rochefort's lances punch through the west wall.",
                    "sensory_perceptions": {
                        "sight": "Wet cypress knees, rusted 1842 grate swinging open over black tunnel water, and distant blue sparks reflected off mist.",
                        "hearing": "High thermal hiss west across the quay and the clack-grind of Camille's bronze hub.",
                        "touch_and_kinesthetics": "Frigid brackish water waist-deep; Beat 59 palm gripping slick mossy stone.",
                        "smell": "Marsh silt, ozone from thermal lances, and lime mortar.",
                        "taste": "Cold rain spray.",
                    },
                    "triggered_memories": ["Sliding across Tybee Lazaretto's wet stone dock in Beat 59."],
                    "emotions": {
                        "surface_emotion": "razor_predatory_poise",
                        "hidden_underlying_emotion": "fierce_determination_to_keep_both_cousins_safe",
                    },
                    "needs": ["Take point through the flooded east tunnel straight to the central 1790 plinth"],
                    "intentions": "Await player move advancing into the central vaulted 1790 cistern.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_camille_bouchard",
                    "entity_type": "human",
                    "unconscious_effects": "Feeling her grandfather's exact 1951 brass detents click cleanly under her fingers turns nervous adrenaline into pure craft certainty.",
                    "whole_life_pressure": "Cold water numbs her fingers fast; she must keep her dry wrench strapped for the inner flood drain pin if needed.",
                    "sensory_perceptions": {
                        "sight": "Dark vaulted 1790 Spanish brick opening directly beyond the swung iron grate.",
                        "hearing": "Water lapping hollow inside stone arches.",
                        "touch_and_kinesthetics": "Cold wet brass hub yielding cleanly beneath her gloved palms.",
                        "smell": "Aged lime mortar, wet iron, and cypress.",
                        "taste": "Salt mist.",
                    },
                    "triggered_memories": ["Her grandfather tapping her wrist saying 'never force old bronze, listen to it.'"],
                    "emotions": {
                        "surface_emotion": "fierce_craft_vindication",
                        "hidden_underlying_emotion": "braced_alertness_entering_the_dark_vault",
                    },
                    "needs": ["Reach the central limestone plinth beside Helena and guide her through the 1790 chamber layout"],
                    "intentions": "Duck beneath the stone lintel right behind Katarina and lead Helena straight to the quarantine chest.",
                    "internal_monologue": "Unbroken to the millimeter. Now let us get Clarisse's release off that plinth before those Belgian lances punch through the brick.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing thermal lances already chewing stone on the west wall snaps him into silent rear-guard discipline.",
                    "whole_life_pressure": "Must make sure zero Syndicate sentries follow them through the east sluice.",
                    "sensory_perceptions": {
                        "sight": "Upper stone parapet shadows and Helena ducking smoothly beneath the low limestone arch.",
                        "hearing": "Distant diesel generator thrum and heavy water lapping inside the vault.",
                        "touch_and_kinesthetics": "Cold marsh water sloshing around his wool coat hem.",
                        "smell": "Diesel wind, cypress mud, and damp stone.",
                        "taste": "Rain.",
                    },
                    "triggered_memories": ["Guarding the narrow stone stairs behind Katarina at Bayou St. John Monday dusk."],
                    "emotions": {
                        "surface_emotion": "iron_tactical_discipline",
                        "hidden_underlying_emotion": "warm_grudging_respect_for_camilles_grit",
                    },
                    "needs": ["Secure the east grate half-shut and stay directly at Katarina's shoulder inside the vault"],
                    "intentions": "Slide through the open grate last and sweep his waterproof beam across the west stone causeway.",
                    "internal_monologue": "Twenty minutes tops before Rochefort breaks that front wall. Stay tight, pull the paper, leave the heavy gold locked to the marsh if we have to.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Flying personally across the Atlantic in winter turbulence confirms how badly Vienna underestimated Savannah and New Orleans.",
                    "whole_life_pressure": "Landing at New Orleans Lakefront at 8:40 PM CST with one final private Old-World settlement drafted in his leather folio.",
                    "sensory_perceptions": {
                        "sight": "Atlantic cloud banks glowing pale gold beneath his chartered jet wing.",
                        "hearing": "Steady cabin hum and the crisp rustle of his 1790-1919 Haus Bruckner ledger index.",
                        "touch_and_kinesthetics": "Heavy gold Vienna signet ring cool against his gloved knuckle.",
                        "smell": "Polished leather and black Viennese coffee.",
                        "taste": "Dry dark roast.",
                    },
                    "triggered_memories": ["Watching five Vienna houses vote against Haus Bruckner on Beat 120's green marble."],
                    "emotions": {
                        "surface_emotion": "glacial_austrian_calculation",
                        "hidden_underlying_emotion": "guarded_respect_for_katarinas_open_daylight_discipline",
                    },
                    "needs": ["Prevent Haus Bruckner's 1790-1919 Atlantic books from opening publicly on Saturday noon"],
                    "intentions": "Prepare a private Christmas night offer for Katarina Petrova at Camille's iron gate the instant he lands, bypassing Delacroix and Rochefort if they fail on the bayou.",
                    "internal_monologue": "If Henri and Sebastian fail to burn that vault open today, I will walk to the ironworker's gate myself tonight and test whether Katarina Petrova truly refuses Gabriel's Austrian passport on a silver platter.",
                    "offscreen_activity": "High over the Atlantic aboard his Vienna diplomatic charter, Director Alois Gruber drafts a clean private settlement lifting Gabriel's Austrian customs bar in exchange for sealing Haus Bruckner's 1790-1919 books.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_180_script},
        "player_handoff": {
            "active_dilemma": "You are inside the dark flooded 1790 Customhouse Cistern minutes ahead of Rochefort's thermal-lance breach on the west bulkhead.",
            "prompt": "How do you move across the flooded stone chamber to unlock Clarisse's Quarantine Chest before the front wall blows open?",
        },
    }

    return [
        (move_177, beat_177),
        (move_178, beat_178),
        (move_179, beat_179),
        (move_180, beat_180),
    ]


def _build_beats_181_to_184() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 181-184: Unlocking the 1790 Spanish-Louisiana Quarantine Chest (18,000 oz
    bullion + Original 1919 Mutual Wharf Release) just as Rochefort's thermal lances blow the
    west archway and Delacroix steps onto unconsecrated stone; kinetic flooded cistern showdown
    where Camille trips her grandfather's flood-drain pin and Katarina takes a real right-forearm
    iron gash securing the watertight 1919 Release; Christmas night at Camille's consecrated gate
    where Director Alois Gruber arrives alone from Vienna offering a tempting private velvet
    buyout (lifting Gabriel's Austrian bar tonight to seal 1790-1919 books); and refusing the
    velvet bargain cleanly as Gruber drops an ominous Atlantic warning."""

    # =========================================================================
    # BEAT 181: Flooded 1790 Customhouse Cistern - Eighteen Thousand Ounces in the Dark
    # =========================================================================
    move_181 = (
        "Advancing twenty-three minutes to Christmas afternoon at 1:48 PM CST inside the vaulted "
        "1790 Spanish brick cistern as thigh-deep bayou water laps around limestone pillars, I "
        "sweep my waterproof lamp across the central dry stone plinth while Gabriel watches the "
        "steaming west archway. Stepping clear so Sovereign Eighth Peer Helena and Dr. Camille "
        "Bouchard-Dupre can lock the fused silver Gulf Sanctuary Key, mated with Beat One's "
        "sapphire brooch and Adeline's bronze counter-seal, cleanly into the brass-bound 1790 "
        "Quarantine Chest bevel, I brace hard on the slick stone causeway the instant blinding "
        "halogen floodlights shatter the dark west wall."
    )

    beat_181_script = (
        "INT. OLD BAYOU ST. JOHN CUSTOMHOUSE CISTERN - CENTRAL VAULT - DAY (FRIDAY, DEC 25, 2026 - 1:48 PM CST)\n\n"
        "Lantern beams pick out 1790 Spanish brick arches above black water. On the raised dry "
        "plinth, Helena and Camille drive the fused sapphire-bronze silver key straight into the "
        "heavy brass quarantine bezel. CLICK. Twin saltwater bolts slide back, revealing stacked "
        "dull-gold 1790 bullion bars beneath a sealed lead-and-waxed-linen document cylinder. "
        + sc(
            "W",
            "object",
            "obj_1919_original_mutual_wharf_release",
            75,
            {
                "spatial_location": "helena_hands_inside_bayou_st_john_cistern",
                "physical_condition": "dry_watertight_lead_cylinder_holding_wet_ink_1919_release_and_18000_oz_bullion_chest_opened",
                "ownership_possession": "recovered_by_helena_and_camille_via_beat_1_sapphire_key",
            },
            "Helena and Camille unlocked the 1790 Quarantine Chest using the fused Beat 1 sapphire brooch and Adeline bronze key, uncovering 18,000 oz of 1790 bullion and the watertight Original 1919 Mutual Wharf Release",
        )
        + "\n\nHELENA\n"
        "There it is, Camille! Eighteen thousand ounces stamped with Clarisse's seven-star crest "
        "AND Haus Bruckner's 1790 co-mint mark right below the lid! And look at this dry lead "
        "cylinder strapped inside oiled canvas: the Original 1919 Mutual Wharf Release, signed in "
        "wet ink by Clarisse, Adeline, Celeste, AND Henri Delacroix's own 1919 notary ancestor!\n\n"
        "CAMILLE\n"
        "Leave the bullion bolted to this limestone plinth where parish water keeps it safe until "
        "municipal custody tomorrow! Seal that lead tube inside your oilskin coat right now, "
        "Helena! Wait: look at the west brick archway!\n\n"
        "BOOM-CRACK. Red-hot limestone drops into black water as blinding halogen lamps flood "
        "the vault. Henri Delacroix and Sebastian Rochefort stride straight onto the narrow west "
        "stone causeway flanked by two armed immortal Antwerp cutters, zero mortals in sight. "
        + sc(
            "M",
            "person_or_agent",
            "npc_henri_delacroix",
            50,
            {
                "location": "nola_bayou_st_john_cistern",
                "emotional": "impeccable_creole_menace -> lethal_territorial_command",
            },
            "Henri Delacroix and Sebastian Rochefort breached the unconsecrated Bayou St. John Cistern west wall directly behind Katarina, Gabriel, Helena, and Camille",
        )
        + "\n\nDELACROIX\n"
        "Merry Christmas, Katarina Petrova, and thank you for saving our Belgian divers twenty "
        "minutes of torch work on that brass lock! Notice the wet mud beneath your boots, "
        "Mademoiselle Bouchard: unconsecrated Orleans Parish marshland. Grafin von Sternberg's "
        "precious Exception One stopped five miles back at Camille's garden gate!\n\n"
        "ROCHEFORT\n"
        "Put that lead cylinder cleanly back on the limestone plinth, Helena, and walk out the "
        "east drain alive with your cousin. Director Alois Gruber lands at Lakefront in seven "
        "hours, and he does not care for soggy Christmas miracles. Refuse, and Henri's silver "
        "cane settles both rivers right here before the floodgates close!\n\n"
        "Delacroix twists his silver cane handle; a gleaming three-foot silver blade clears dark "
        "ebony with a cold chime as Gabriel steps flush beside Katarina across the narrow stone "
        "causeway.\n\n"
        "GABRIEL\n"
        "Two Belgian thugs, one Flemish banker, and a four-hundred-year-old French Quarter "
        "ghost hiding behind thermal lances. Camille, get Helena three paces back toward your "
        "grandfather's flood-drain pin! Katarina, take Rochefort's flank; Henri's silver cane "
        "belongs to me!"
    )

    beat_181 = {
        "turn_metadata": {
            "beat_id": 181,
            "scene_title": "Eighteen Thousand Ounces in the Dark",
            "location_id": "nola_bayou_st_john_cistern",
            "in_world_timestamp": "2026-12-25T19:48:00Z",
            "in_world_day_label": "Friday, Dec 25, 2026 - 1:48 PM CST",
        },
        "author_simulation": {
            "time_step_duration": "23 minutes",
            "calendar_check": "Advances monotonically +23m from Beat 180 (2026-12-25T19:25:00Z -> 2026-12-25T19:48:00Z, Fri Dec 25 1:48 PM CST). 22h 12m remain to Sat Dec 26 noon.",
            "why_cut_here": "Delivers the physical discovery of both the 18,000 oz 1790 bullion and the watertight Original 1919 Mutual Wharf Release, then triggers an immediate explosive reversal as Delacroix and Rochefort blow the west wall on unconsecrated ground where Exception 1 cannot save them.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Delacroix and Rochefort demand the Original 1919 Mutual Wharf Release at silver-blade point on unconsecrated marshland; Katarina and Gabriel must hold the narrow causeway so Helena and Camille escape with the cylinder.",
                    "what_if_they_fail": "Losing the 1919 Release destroys Saturday noon's convergence, locks Savannah's Atlantic voice for two years, and bolts Gabriel's Austrian bar for life.",
                    "why_now": "Thermal lances just blew the west archway open while rising storm tide traps both sides inside a single flooded brick chamber.",
                },
                "value_charge_flip": "possession: triumphant_vault_opening -> cornered_by_silver_steel_on_unconsecrated_stone",
                "active_opposition_and_clock": "22h 12m to Sat Dec 26 noon; Delacroix's silver cane blade, Rochefort, and two immortal Antwerp cutters blocking the west causeway inside a flooding cistern.",
                "someone_behaves_badly": "Delacroix draws silver steel directly against unarmed mortal cousins inside unconsecrated municipal marshland, gloating that Sternberg's Exception 1 ended five miles back.",
            },
            "core_problem": "IS: Opening the 1790 chest succeeded seconds before Rochefort's breach, trapping mortal Helena and Camille on unconsecrated stone facing four immortals with silver steel; SHOULD: Leave the heavy bullion safely anchored under parish water, protect mortal lives, and break out with the watertight 1919 Release.",
            "pressure_and_dilemma": "Fighting for 18,000 oz of bullion gets mortal allies killed; surrendering the lead cylinder forfeits both rivers and Gabriel's freedom forever.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Helena physically holds the Original 1919 Mutual Wharf Release while Delacroix and Rochefort demand it at blade point.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Bullion bars bear Haus Bruckner's 1790 co-mint mark beside Clarisse's seven-star crest, proving co-founder status physically.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Exception 1 does NOT shield unconsecrated Bayou St. John marsh; Delacroix and Rochefort brought strictly immortal cutters (zero mortals), keeping Exception 2 untouched on both sides.",
                },
                {
                    "trigger_id": "trg_s3_geneva_paris_1919_fiduciary_counterlock",
                    "status": "active_latent",
                    "targets": ["npc_celeste", "npc_alois_gruber", "npc_henrik_lindholm", "npc_mathilde_sternberg", "npc_helena", "npc_camille_bouchard", "pc_katarina"],
                    "interaction_or_collision": "The wet-ink 1919 Release bears Celeste's counter-signature alongside Clarisse, Adeline, and Delacroix's ancestor.",
                },
            ],
            "who_knows_what": {
                "npc_henri_delacroix": {
                    "knows": [
                        "Helena holds the watertight lead cylinder containing the 1919 Mutual Wharf Release",
                        "Exception 1 gives zero sanctuary protection on unconsecrated municipal marshland",
                    ],
                    "falsely_believes": ["His four immortals have Katarina and Gabriel trapped with no exit except the narrow east grate"],
                    "hides": ["Cold rage hearing his own 1919 notary ancestor co-signed the Mutual Wharf Release"],
                    "must_not_know": ["That Camille's grandfather machined a quick-release interior flood-drain pin right behind the east sluice pillar"],
                },
                "npc_sebastian_rochefort": {
                    "knows": [
                        "The 1790 chest holds 18,000 oz of bullion and the 1919 Mutual Wharf Release",
                        "Alois Gruber lands at Lakefront in seven hours",
                    ],
                    "falsely_believes": ["Threatening Helena and Camille will make Katarina drop the lead tube cleanly"],
                    "hides": ["Fierce impatience to grab the tube personally before water rises over the plinth"],
                    "must_not_know": ["That Orleans Parish Levee Board pumps are already preparing an early storm surge release"],
                },
                "npc_camille_bouchard": {
                    "knows": [
                        "The heavy 18,000 oz bullion chest stays safest submerged under municipal storm water until parish custody Saturday",
                        "Her grandfather's interior bronze flood-drain pin sits six feet behind her shoulder",
                    ],
                    "falsely_believes": ["Pulling the flood-drain pin will only slow Delacroix by thirty seconds rather than flooding the whole west causeway"],
                    "hides": ["Cold shock staring straight down Delacroix's three-foot silver blade"],
                    "must_not_know": ["That Katarina will take a deep right-forearm gash blocking Rochefort's lunge"],
                },
            },
            "cause_and_effect": "Opening the 1790 Quarantine Chest reveals 18,000 oz of bullion and the wet-ink 1919 Mutual Wharf Release -> Because Rochefort's thermal lances blow the west brick wall seconds later on unconsecrated marsh -> Katarina and Gabriel lock the narrow causeway against Delacroix's silver cane and Rochefort's cutters to buy Helena and Camille a clean breakout.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_camille_bouchard",
                    "obvious_cliche_reaction": "Try to stuff gold bars into her coat or freeze helplessly at the sight of steel.",
                    "original_chosen_reaction": "Immediately recognize that the heavy 18,000 oz bullion is safest bolted under storm water and prioritize the paper cylinder and her grandfather's flood-drain pin.",
                    "new_light_reframe": "Shows sharp structural pragmatism under mortal peril.",
                    "voice_fingerprint_check": "Decisive Louisiana conservator thinking in structural locks, water depth, and parchment preservation.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Blinding halogen glare and Delacroix's drawn silver blade wake five centuries of lethal street instinct, immediately disciplined by her vow never to kill needlessly or let Helena or Camille bleed.",
                    "whole_life_pressure": "Must hold off Rochefort and his two immortal cutters on slick flooded stone long enough for Camille to drop the flood pin and Helena to clear the east sluice.",
                    "sensory_perceptions": {
                        "sight": "Glaring white halogen beams bouncing off churning black water and Delacroix's gleaming silver cane blade.",
                        "hearing": "Falling limestone splashing loud and Rochefort's cold ultimatum echoing across wet brick.",
                        "touch_and_kinesthetics": "Slick algae-covered limestone under her boots; Beat 59 left palm steady.",
                        "smell": "Scorched mortar, ozone, and cold marsh mud.",
                        "taste": "Bitter brick dust.",
                    },
                    "triggered_memories": ["Standing across Beat 59's Tybee stone dock protecting Helena's cold-wax proof from Viktor Novak."],
                    "emotions": {
                        "surface_emotion": "ice_clear_combat_focus",
                        "hidden_underlying_emotion": "fierce_unflinching_will_to_buy_helena_and_camille_ten_clean_seconds",
                    },
                    "needs": ["Intercept Rochefort's flank", "Keep the watertight 1919 Release moving east through the overflow sluice"],
                    "intentions": "Await player move executing the flooded cistern breakout.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seeing Delacroix pull silver steel inside Louisiana water turns a century of 1919 resentment into razor-calm tactical control.",
                    "whole_life_pressure": "Cannot let Delacroix kill him or slip past to Helena, yet must leave Delacroix alive and humiliated for Saturday noon's public reckoning.",
                    "sensory_perceptions": {
                        "sight": "Delacroix's three-foot silver blade leveling straight at his old Beat 59 rib line.",
                        "hearing": "Katarina's steady breathing beside his left shoulder and Camille splashing toward the east pillar.",
                        "touch_and_kinesthetics": "Cold water sloshing over his knees; muscles coiled along slick limestone.",
                        "smell": "Ozone, brackish bayou water, and wet wool.",
                        "taste": "Metallic storm damp.",
                    },
                    "triggered_memories": ["Pinning Viktor Novak's blade arm in Beat 59."],
                    "emotions": {
                        "surface_emotion": "granite_lethal_poise",
                        "hidden_underlying_emotion": "quiet_resolve_to_settle_1919_cleanly_without_losing_anyone",
                    },
                    "needs": ["Pin Delacroix's cane hand cleanly and cover Camille's flood-drain release"],
                    "intentions": "Engage Delacroix dead center on the narrow causeway so he cannot step east toward Helena and Camille.",
                    "internal_monologue": "Four hundred years of Bourbon Street arrogance, Henri. Not one more step toward those two women.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain keeps panic from touching her; clutching Clarisse's watertight 1919 Release feels like holding both cities' future in her arms.",
                    "whole_life_pressure": "Must keep the lead cylinder dry and survive the surge out through the east sluice.",
                    "sensory_perceptions": {
                        "sight": "Halogen glare cutting across Katarina and Gabriel's unyielding silhouettes.",
                        "hearing": "Rochefort barking orders to his two Belgian cutters.",
                        "touch_and_kinesthetics": "Heavy cool lead tube zipped tight inside oiled yellow canvas against her chest.",
                        "smell": "Thermal smoke and wet limestone.",
                        "taste": "Sharp vervain.",
                    },
                    "triggered_memories": ["Clutching the 1712 cold-wax cast behind Katarina on Tybee dock."],
                    "emotions": {
                        "surface_emotion": "unflinching_sovereign_grit",
                        "hidden_underlying_emotion": "fierce_fear_for_katarina_and_gabriel_on_slick_stone",
                    },
                    "needs": ["Stay directly behind Camille as she pulls the interior flood pin and escape east intact"],
                    "intentions": "Guard the lead tube and reach the east overflow sluice before Delacroix breaks the causeway.",
                    "internal_monologue": "Leave the gold to the bayou, keep the wet-ink release dry, and get everyone back out that east grate alive.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone_broussard",
                    "entity_type": "human",
                    "unconscious_effects": "Uncompelled Creole notary precision keeping her Royal Street safe open and her live municipal emergency feed tuned to Bayou St. John.",
                    "whole_life_pressure": "Monitoring Orleans Parish Levee Board's emergency floodgate sirens ahead of schedule.",
                    "sensory_perceptions": {
                        "sight": "Storm radar glowing red over Lake Pontchartrain on her mahogany desk monitor.",
                        "hearing": "Early municipal floodgate warning sirens spooling up across Orleans Parish.",
                        "touch_and_kinesthetics": "Heavy brass key to her double-locked Royal Street archive safe cool in her hand.",
                        "smell": "Wet cedar and hot dark roast coffee.",
                        "taste": "Chicory.",
                    },
                    "triggered_memories": ["Waiting through the 2005 levee sirens praying parish records stayed dry."],
                    "emotions": {
                        "surface_emotion": "crisp_watchful_discipline",
                        "hidden_underlying_emotion": "sharp_maternal_worry_for_camille_out_on_the_bayou",
                    },
                    "needs": ["Log the Original 1919 Mutual Wharf Release into notarial custody the second they reach Royal Street"],
                    "intentions": "Keep her Royal Street side door unbolted and her Savannah-Geneva scanner warmed up.",
                    "internal_monologue": "Levee Board is dropping the warning sirens early because of that lake surge. Hurry back off that bayou, Camille.",
                    "offscreen_activity": "Inside her Royal Street vault, uncompelled Maître Simone Broussard notes Orleans Parish's early floodgate warning sirens and prepares certified digital mirrors for Savannah and Lake Geneva.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_181_script},
        "player_handoff": {
            "active_dilemma": "Delacroix's silver cane blade and Rochefort's immortal cutters just blew the west archway open on unconsecrated marshland while Helena clutches the watertight Original 1919 Mutual Wharf Release.",
            "prompt": "How do you and Gabriel hold the slick stone causeway, trigger Camille's grandfather's flood-drain pin, and get the 1919 Release out through the east sluice?",
        },
    }

    # =========================================================================
    # BEAT 182: Flooded 1790 Cistern - Unconsecrated Stone and Rising Water
    # =========================================================================
    move_182 = (
        "Driving straight forward across slick limestone sixteen minutes later at Friday 2:04 PM "
        "CST as early Orleans Parish floodgate sirens begin wailing distant through the storm "
        "vents, I intercept Sebastian Rochefort's lunging immortal cutters without pulling a "
        "blade of my own while Gabriel locks onto Henri Delacroix's silver cane dead center. "
        "Absorbing a jagged iron-stanchion gash straight across my right forearm to slap "
        "Rochefort's reaching wrist two inches off the watertight lead cylinder and hurl it "
        "cleanly into Helena's outstretched hands, I call out loud for Camille to yank her "
        "grandfather's 1951 bronze flood-drain pin and shout straight at Delacroix's four-century "
        "pride that his own 1919 ancestor co-signed the Mutual Wharf Release."
    )

    beat_182_script = (
        "INT. OLD BAYOU ST. JOHN CUSTOMHOUSE CISTERN - CENTRAL VAULT - DAY (FRIDAY, DEC 25, 2026 - 2:04 PM CST)\n\n"
        "Distant parish floodgate sirens moan through high stone vents. Katarina drives an "
        "Antwerp cutter sideways into black water, taking a jagged rusted-iron tear deep across "
        "her right forearm as she knocks Rochefort's reaching hand two inches shy of the lead "
        "cylinder and whips it clean into Helena's waiting palm. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "nola_bayou_st_john_cistern",
                "medical_injury": "beat_59_silver_left_palm_scar_plus_beat_119_left_rib_scar_plus_fresh_bayou_iron_gash_right_forearm",
                "emotional": "ice_clear_combat_focus -> fierce_bloodied_triumph_protecting_both_cousins",
            },
            "Katarina took a deep rusted-iron gash across her right forearm blocking Rochefort's lunge to hurl the Original 1919 Mutual Wharf Release cleanly to Helena",
        )
        + "\n\nROCHEFORT\n"
        "Catch that lead tube before it clears the arches! Block the east overflow drain right "
        "now, both of you! Do not let two women walk out of Bayou St. John carrying our entire "
        "1919 Antwerp settlement!\n\n"
        "Dead center on the narrow causeway, Gabriel catches Delacroix's silver cane wrist clean "
        "against wet limestone, taking a thin crimson graze along his left forearm while twisting "
        "the cane sideways without spilling mortal blood. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            25,
            {
                "location": "nola_bayou_st_john_cistern",
                "medical_injury": "beat_59_permanent_silver_rib_scar_plus_fresh_delacroix_silver_cane_graze_left_forearm",
                "emotional": "granite_lethal_poise -> fierce_unyielding_control",
            },
            "Gabriel took a grazing silver cane slice on his left forearm to pin Delacroix cleanly on the causeway without killing him",
        )
        + "\n\nGABRIEL\n"
        "Four hundred years in New Orleans, Henri, and you still swing silver at women in the "
        "dark! Listen to what Katarina just told you: your own 1919 ancestor countersigned "
        "Clarisse's Mutual Wharf Release! We are leaving you alive so you can sit on Perdido "
        "Street tomorrow noon and read his signature yourself! Pull that bronze pin, Camille!\n\n"
        "DELACROIX\n"
        "Auguste Delacroix NEVER signed away Bayou St. John! Drop that forged wrench right now, "
        "Doctor Bouchard-Dupre, before I cut this causeway in half!\n\n"
        "Uncompelled Camille jams her forged iron wrench into the 1951 bronze drain pin and "
        "heaves down. CLANG. A waist-high surge of brown storm runoff roars through the lower "
        "intake, sweeping Rochefort and his cutters back onto the high front quay while burying "
        "the 18,000-ounce bullion chest under six feet of municipal water. "
        + sc(
            "W",
            "location",
            "nola_bayou_st_john_cistern",
            75,
            {
                "atmosphere": "roaring_storm_flooded_vault_sealing_18000_oz_bullion_under_municipal_water",
                "access_security": "1919_release_extracted_east_bullion_chest_submerged_untouchable_until_parish_custody",
            },
            "Camille pulled her grandfather's 1951 bronze flood-drain pin, flooding the cistern causeway to repel Delacroix and Rochefort while sealing the 18,000 oz bullion chest under storm water",
        )
        + "\n\nCAMILLE\n"
        "There goes eighteen thousand ounces under six feet of Orleans Parish floodwater until "
        "Judge Moreau and Maître Broussard pump it out cleanly under municipal guard next week! "
        "Grab my oilskin belt, Helena! Katarina, Gabriel, move straight through the east sluice "
        "before the storm backwash locks our grate!\n\n"
        "HELENA\n"
        "Tube is completely dry and strapped tight against my ribs! Hold Katarina's bleeding "
        "right arm, Gabriel! Push straight through the cypress knees to the truck; Maître "
        "Broussard's double-locked Royal Street safe is ten minutes away, and we mirror every "
        "page to Geneva before Alois Gruber's jet even touches Lakefront!"
    )

    beat_182 = {
        "turn_metadata": {
            "beat_id": 182,
            "scene_title": "Unconsecrated Stone and Rising Water",
            "location_id": "nola_bayou_st_john_cistern",
            "in_world_timestamp": "2026-12-25T20:04:00Z",
            "in_world_day_label": "Friday, Dec 25, 2026 - 2:04 PM CST",
        },
        "author_simulation": {
            "time_step_duration": "16 minutes",
            "calendar_check": "Advances monotonically +16m from Beat 181 (2026-12-25T19:48:00Z -> 2026-12-25T20:04:00Z, Fri Dec 25 2:04 PM CST). 21h 56m remain to Sat Dec 26 noon.",
            "why_cut_here": "Pays off the flooded cistern crisis with genuine physical scars (Katarina's right-forearm iron gash, Gabriel's silver-cane graze), leaves Delacroix alive and shaken by his 1919 ancestor's signature, uses Camille's uncompelled craft to flood out Antwerp and preserve the 18,000 oz bullion safely under parish water, and sends the watertight 1919 Release straight to Maître Broussard's safe.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina, Gabriel, Helena, and Camille fight to break out east with the watertight 1919 Release while Delacroix and Rochefort lunge to seize it.",
                    "what_if_they_fail": "Rochefort takes the tube or Delacroix spills mortal blood on unconsecrated marshland.",
                    "why_now": "Early parish floodgate sirens are already wailing; seconds decide who escapes before the cistern fills solid.",
                },
                "value_charge_flip": "survival_and_proof: trapped_under_steel -> bloodied_breakout_with_dry_1919_release",
                "active_opposition_and_clock": "21h 56m to Sat Dec 26 noon; roaring Bayou St. John storm surge; armed Delacroix and Rochefort driven back empty-handed onto the high quay.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Winning on unconsecrated ground costs fresh blood and forces abandoning the heavy bullion under floodwater; SHOULD: Sacrificing short-term bullion access and taking real physical scars secures the lawful 1919 Mutual Wharf Release and keeps every mortal whole.",
            "pressure_and_dilemma": "Even with the watertight tube in Helena's oilskin, Katarina and Gabriel are bleeding and Director Alois Gruber lands in New Orleans in six and a half hours.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Watertight Original 1919 Mutual Wharf Release extracted safely ahead of Bayou St. John storm floodgate closure, heading directly to Broussard's Royal Street safe.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Delacroix and Rochefort are forced back empty-handed with Alois Gruber landing tonight at 8:40 PM CST.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Unconsecrated marsh combat ended with real blood scars yet zero innocent mortals compelled or harmed, preserving Exception 2 cleanly.",
                },
                {
                    "trigger_id": "trg_s3_geneva_paris_1919_fiduciary_counterlock",
                    "status": "active_latent",
                    "targets": ["npc_celeste", "npc_alois_gruber", "npc_henrik_lindholm", "npc_mathilde_sternberg", "npc_helena", "npc_camille_bouchard", "pc_katarina"],
                    "interaction_or_collision": "With the wet-ink 1919 Release dry in hand, Celeste's Neutral Dual-Key Escrow stands poised for tomorrow noon's clean release.",
                },
            ],
            "who_knows_what": {
                "npc_henri_delacroix": {
                    "knows": [
                        "Helena and Camille escaped east with the dry 1919 Mutual Wharf Release",
                        "The 18,000 oz bullion chest is submerged six feet beneath municipal storm water",
                        "Katarina claimed his own 1919 notary ancestor signed the Mutual Wharf Release",
                    ],
                    "falsely_believes": ["Katarina might be bluffing about his ancestor's 1919 signature"],
                    "hides": ["Chilled dread facing Alois Gruber tonight empty-handed"],
                    "must_not_know": ["That Gruber already plans to bypass him and walk alone to Camille's gate at 9:15 PM"],
                },
                "npc_helena": {
                    "knows": [
                        "The Original 1919 Mutual Wharf Release is dry and intact inside her oilskin coat",
                        "Katarina took a deep right-forearm iron gash and Gabriel took a grazing silver slice",
                    ],
                    "falsely_believes": ["Getting the tube into Broussard's safe finishes the danger until Saturday noon"],
                    "hides": ["Sharp worry seeing crimson soak Katarina's dark wool right sleeve"],
                    "must_not_know": ["That Alois Gruber himself will knock on Camille's iron gate at 9:15 PM tonight"],
                },
            },
            "cause_and_effect": "Delacroix and Rochefort corner them inside the flooded cistern -> Because Katarina takes a right-forearm gash knocking Rochefort off the cylinder, Gabriel pins Delacroix's cane, and Camille pulls her grandfather's 1951 flood-drain pin -> All four escape east with the dry 1919 Release while floodwater seals the bullion chest and drives Antwerp back empty-handed.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_camille_bouchard",
                    "obvious_cliche_reaction": "Wait for the vampires to defeat every enemy in hand-to-hand combat.",
                    "original_chosen_reaction": "Use structural engineering—pulling her grandfather's 1951 bronze flood-drain pin—to turn the storm tide itself into an impassable wall saving both her friends and the bullion.",
                    "new_light_reframe": "Makes mortal architectural craft the decisive victor of the physical climax.",
                    "voice_fingerprint_check": "Crisp, grounded Louisiana engineer thinking in water volume, drains, and municipal custody.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Stinging salt water burning her fresh right-forearm gash feels clean and honest beside five centuries of bloodless velvet deals.",
                    "whole_life_pressure": "Must clean and stitch the iron gash, get the 1919 Release locked in Broussard's safe, and brace for Alois Gruber's 8:40 PM landing.",
                    "sensory_perceptions": {
                        "sight": "Brown bayou storm surge foaming across the west causeway and Rochefort stumbling backward onto high stone.",
                        "hearing": "Roaring water, distant parish sirens, and Helena shouting through spray.",
                        "touch_and_kinesthetics": "Hot stinging iron cut down her right forearm; cold brackish spray soaking wool.",
                        "smell": "Iron rust, bayou silt, and ozone.",
                        "taste": "Salt rain.",
                    },
                    "triggered_memories": ["Catching Viktor Novak's blade on her left palm in Beat 59 so Helena's proof stayed whole."],
                    "emotions": {
                        "surface_emotion": "fierce_bloodied_triumph",
                        "hidden_underlying_emotion": "profound_relief_seeing_helena_and_camille_unharmed",
                    },
                    "needs": ["Reach Maître Broussard's Royal Street safe immediately and dress her right forearm at Camille's studio"],
                    "intentions": "Await player move advancing to Christmas evening inside Camille's consecrated studio.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Pinning Delacroix cleanly without taking his life proves he has outgrown 1919's private vendetta.",
                    "whole_life_pressure": "Needs to clean his grazed left forearm and watch Katarina's deeper iron cut get stitched.",
                    "sensory_perceptions": {
                        "sight": "Delacroix forced back onto high brick glaring through storm spray.",
                        "hearing": "Camille's wrench clanging and water roaring through the intake.",
                        "touch_and_kinesthetics": "Sharp silver burn along his left forearm; firm grip guiding Katarina through waist-high water.",
                        "smell": "Mud, rain, and wet iron.",
                        "taste": "Cold bayou spray.",
                    },
                    "triggered_memories": ["Bandaging Katarina's left ribs after Vienna."],
                    "emotions": {
                        "surface_emotion": "fierce_unyielding_control",
                        "hidden_underlying_emotion": "sharp_protective_ache_seeing_katarinas_sleeve_red_again",
                    },
                    "needs": ["Get all four to Maître Broussard's Royal Street safe and behind Camille's consecrated iron gate"],
                    "intentions": "Pull Katarina cleanly out through the east grate behind Helena and Camille.",
                    "internal_monologue": "Dry tube in Helena's coat, bullion locked safely underwater, and Henri left gaping on the quay. Now get Katarina's arm stitched before Gruber's plane hits the runway.",
                },
                {
                    "character_id": "npc_camille_bouchard",
                    "entity_type": "human",
                    "unconscious_effects": "Pure roaring adrenaline mixed with generational pride watching her grandfather's 1951 flood pin defeat four centuries of Syndicate arrogance.",
                    "whole_life_pressure": "Her legs are freezing and her first-aid suture kit sits back at her Garden District drafting table.",
                    "sensory_perceptions": {
                        "sight": "The locked 1790 bullion chest vanishing safely beneath six feet of brown bayou water.",
                        "hearing": "Roaring storm runoff filling the stone arches behind them.",
                        "touch_and_kinesthetics": "Heavy wet wrench hooked onto her oilskin belt; icy mud sucking at her rubber boots.",
                        "smell": "Wet cypress and brackish surge.",
                        "taste": "Rain.",
                    },
                    "triggered_memories": ["Her father bragging that Bouchard ironwork outlasted every banker on Royal Street."],
                    "emotions": {
                        "surface_emotion": "exhilarated_practical_command",
                        "hidden_underlying_emotion": "fierce_gratitude_seeing_katarina_bleed_to_save_her_release",
                    },
                    "needs": ["Drive straight to Maître Broussard's safe, then stitch Katarina's right forearm behind consecrated iron"],
                    "intentions": "Lead Helena through the east cypress knees to the parked truck.",
                    "internal_monologue": "Six feet of municipal bayou water over eighteen thousand ounces, and the wet-ink paper is dry in Helena's coat. Let Antwerp explain that to Vienna tonight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Receives Sebastian Rochefort's terse encrypted satellite message mid-descent over the Gulf confirming the cistern flood and lost cylinder.",
                    "whole_life_pressure": "Touching down at New Orleans Lakefront at 8:40 PM CST with zero patience left for Rochefort or Delacroix.",
                    "sensory_perceptions": {
                        "sight": "Lightning flickering across dark Gulf clouds below his descending jet.",
                        "hearing": "Encrypted cabin handset buzzing once with Rochefort's dismal Bayou St. John report.",
                        "touch_and_kinesthetics": "Smooth calfskin leather of his private settlement folio resting on his knee.",
                        "smell": "Crisp cabin air and Viennese cologne.",
                        "taste": "Dry mineral water.",
                    },
                    "triggered_memories": ["Katarina burning her own forged Vienna passport rather than bending in Season 1."],
                    "emotions": {
                        "surface_emotion": "icy_imperial_composure",
                        "hidden_underlying_emotion": "cold_contempt_for_rocheforts_failure_and_final_determination_to_test_katarina_directly",
                    },
                    "needs": ["Drive straight from Lakefront to Camille's Garden District iron gate alone before ten o'clock"],
                    "intentions": "Offer Katarina Petrova a clean private back-room settlement—freeing Gabriel's Austrian bar tonight—in exchange for sealing Haus Bruckner's 1790-1919 Atlantic books.",
                    "internal_monologue": "Thermal lances defeated by a 1951 drain pin. Amateurs. Tell my driver to skip the hotel and head straight to the Garden District; if anyone settles this tonight, it will be two adults across iron bars.",
                    "offscreen_activity": "Landing at New Orleans Lakefront Airport on Christmas evening, Director Alois Gruber receives word of Rochefort's Bayou St. John failure and orders his car straight to Camille Bouchard-Dupre's Garden District gate alone.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_182_script},
        "player_handoff": {
            "active_dilemma": "You escaped Bayou St. John with the dry 1919 Mutual Wharf Release at the cost of a fresh right-forearm gash, locked the release inside Broussard's Royal Street safe, and retreated behind Camille's consecrated 1842 gate—just as Alois Gruber's Vienna jet lands.",
            "prompt": "Advancing to Christmas evening at 9:15 PM CST inside Camille's consecrated studio after stitching your arm, how do you answer three crisp knocks at the wet wrought-iron gate?",
        },
    }

    # =========================================================================
    # BEAT 183: Camille's 1842 Garden Gate - The Viennese Gentleman at the Gate
    # =========================================================================
    move_183 = (
        "Advancing seven hours and eleven minutes to Christmas night at 9:15 PM CST (Saturday "
        "4:15 AM CET) after uncompelled Maître Simone Broussard logged and double-vaulted the "
        "Original 1919 Mutual Wharf Release on Royal Street with certified digital mirrors wired "
        "straight to Beatrice Moreau and Henrik Lindholm, and after Camille dressed my stitched "
        "right forearm beside Helena's steaming vervain pot, I step out under the rain-wet eaves "
        "inside Camille's deadbolted iron garden gate beside Gabriel, Helena, and Camille. Seeing "
        "Director Alois Gruber standing completely alone six exact inches outside the consecrated "
        "sill in black Viennese cashmere straight from Lakefront Airport, I rest my Beat 59 "
        "scarred left palm calmly on the wet iron rail and ask him straight what Haus Bruckner "
        "came across an ocean on Christmas night to buy."
    )

    beat_183_script = (
        "EXT. DR. CAMILLE BOUCHARD-DUPRE'S 1842 GARDEN DISTRICT IRON GATE - CHRISTMAS NIGHT (FRIDAY, DEC 25, 2026 - 9:15 PM CST)\n\n"
        "Rain beads across black wrought-iron magnolias under amber courtyard lanterns. Standing "
        "strictly six inches outside Camille's consecrated brick sill in immaculate black cashmere, "
        "Director Alois Gruber rests gloved hands atop a slim Viennese folio, zero Delacroix or "
        "Rochefort in sight. "
        + sc(
            "M",
            "person_or_agent",
            "npc_alois_gruber",
            50,
            {
                "location": "nola_camille_workshop_outer_sidewalk",
                "emotional": "icy_imperial_composure -> razor_pragmatic_temptation",
                "knowledge_gained": "broussard_already_vaulted_original_1919_release_and_mirrored_scans_to_savannah_and_geneva",
            },
            "Director Alois Gruber arrived alone at Camille's consecrated Garden District gate on Christmas night to offer Katarina a final private velvet settlement",
        )
        + "\n\nGRUBER\n"
        "Good evening, Katarina Petrova, Sovereign Eighth Peer Bouchard, Doctor Bouchard-Dupre, "
        "and Monsieur Gabriel. Observe my heels six clean inches on public Orleans Parish slate; "
        "unlike Henri Delacroix and Sebastian Rochefort, I do not waste Christmas mud chasing "
        "flooded drain pins. Your notary already mirrored scans of the 1919 Mutual Wharf Release "
        "to Bern and Savannah before my wheels touched Lakefront.\n"
        "Which brings two pragmatic European survivors to an adult Christmas conversation, "
        "Katarina. You won tomorrow's courthouse theater. Now listen carefully to what Haus "
        "Bruckner signs onto your gate sill tonight, fourteen hours before noon.\n\n"
        "Gruber flips open his leather folio in the lantern light, displaying two wet-ink Vienna "
        "decrees stamped in bright gold wax.\n\n"
        "GRUBER\n"
        "First: Haus Bruckner withdraws Sebastian Rochefort's civil penalty appeal tonight, "
        "releasing every dollar of Camille's one hundred sixty-eight thousand registry escrow at "
        "nine tomorrow morning. Second: I execute this Austrian customs waiver tonight, lifting "
        "Monsieur Gabriel's Beat Twenty-Three Austrian customs bar permanently across Europe "
        "before sunrise! Third: Vienna quietly settles Clarisse's eighteen thousand ounces of "
        "bullion fifty-fifty straight into private Savannah and New Orleans accounts.\n"
        "One single modest condition in return, Katarina: sign a quiet bilateral settlement "
        "sealing Haus Bruckner's 1790-to-1919 Atlantic cargo and reinsurance books out of "
        "Saturday's Geneva docket. Nobody bleeds tomorrow, Gabriel flies to Europe free before "
        "New Year's, and nobody digs up old Atlantic ghosts that might bite you back.\n\n"
        "Silence drops cold beneath the dripping eaves. Helena watches Katarina's bandaged right "
        "forearm closely without speaking, while Camille grips her forged latch tight.\n\n"
        "GABRIEL\n"
        "Look straight at what he just laid on the wet iron, Katarina. Everything you ever "
        "fought five centuries to grab in velvet: my passport cleared tonight, Camille's cash "
        "back at dawn, half a vault of gold, all for keeping one Austrian banker's books dark. "
        "Only before you open your mouth, Alois, you forgot to ask the man whose customs bar "
        "you are dangling."
    )

    beat_183 = {
        "turn_metadata": {
            "beat_id": 183,
            "scene_title": "The Viennese Gentleman at the Gate",
            "location_id": "nola_camille_workshop",
            "in_world_timestamp": "2026-12-26T03:15:00Z",
            "in_world_day_label": "Friday, Dec 25, 2026 - 9:15 PM CST / Sat 4:15 AM CET",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 11 minutes",
            "calendar_check": "Advances monotonically +7h 11m from Beat 182 (2026-12-25T20:04:00Z -> 2026-12-26T03:15:00Z, Fri Dec 25 9:15 PM CST). 14h 45m remain to Sat Dec 26 noon.",
            "why_cut_here": "Delivers Season 3's ultimate thematic temptation: Director Alois Gruber bypasses Delacroix and Rochefort in person and offers Katarina the exact seductive velvet back-room bargain (Gabriel's immediate freedom, Camille's cash, half the bullion) in exchange for burying open daylight governance.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Alois Gruber wants Katarina to sign a private Christmas night settlement sealing Haus Bruckner's 1790-1919 Atlantic books in exchange for immediate personal rewards.",
                    "what_if_they_fail": "Accepting betrays Clarisse's public preservation endowment, betrays Celeste and Sternberg's open-ledger mandate, and reverts Katarina straight back into three centuries of velvet alibis.",
                    "why_now": "Gruber knows the 1919 Release is already vaulted; only a private pre-noon settlement can stop Geneva from forcing Haus Bruckner's Atlantic books open tomorrow.",
                },
                "value_charge_flip": "moral_test: physical_victory_secured -> ultimate_velvet_temptation_testing_daylight_loyalty",
                "active_opposition_and_clock": "14h 45m to Sat Dec 26 noon; Director Alois Gruber standing in person outside the iron gate holding Gabriel's signed Austrian customs waiver.",
                "someone_behaves_badly": "Gruber casually treats Clarisse's public craft endowment and Gabriel's dignity like private chips on a midnight Vienna card table.",
            },
            "core_problem": "IS: Gruber offers every private desire—Gabriel's freedom, Camille's money, half the bullion—at the exact price of burying public institutional truth; SHOULD: Daylight loyalty means refusing velvet shortcuts even when the personal bribe is gold-plated.",
            "pressure_and_dilemma": "Saying yes guarantees Gabriel's customs bar lifts tonight with zero courtroom risk; saying no forces an open three-continent reckoning tomorrow noon and opens Atlantic books Gruber hints hold dangerous old ghosts.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Original 1919 Mutual Wharf Release sits double-vaulted with Maître Broussard; Gruber attempts a private pre-noon buyoff.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Gruber's core terror is Saturday noon's court-ordered opening of Haus Bruckner's 1790-1919 Atlantic books.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Gruber strictly honors Exception 1 six inches outside the iron gate while dangling Gabriel's Beat 23 Austrian customs bar as bait.",
                },
                {
                    "trigger_id": "trg_s3_geneva_paris_1919_fiduciary_counterlock",
                    "status": "active_latent",
                    "targets": ["npc_celeste", "npc_alois_gruber", "npc_henrik_lindholm", "npc_mathilde_sternberg", "npc_helena", "npc_camille_bouchard", "pc_katarina"],
                    "interaction_or_collision": "Accepting Gruber's private side-deal would leave Celeste's Geneva floor standing hanging without the open audit proof she risked her 400-year seat for.",
                },
            ],
            "who_knows_what": {
                "npc_alois_gruber": {
                    "knows": [
                        "Broussard already vaulted the wet-ink 1919 Release and mirrored scans to Geneva and Savannah",
                        "Rochefort and Delacroix failed at Bayou St. John",
                        "Haus Bruckner's 1790-1919 Atlantic books contain Rotterdam North Sea salvage records and Charleston 1986 marine reinsurance entries",
                    ],
                    "falsely_believes": ["Old-world Katarina Petrova might still trade public transparency for Gabriel's immediate Austrian pardon and private gold"],
                    "hides": ["Genuine alarm at what unsealing Haus Bruckner's 1790-1919 Atlantic books will unleash across European maritime houses"],
                    "must_not_know": ["That Lukas Steiner and Margot Beauchamp already verified Clarisse's bullion is legally an irrevocable public Bi-River Preservation Endowment"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Gruber is literally holding a signed Austrian customs waiver lifting his Beat 23 bar tonight",
                        "Signing Gruber's velvet bargain would betray Clarisse's public trust, Celeste, and Savannah's Eighth Seat",
                    ],
                    "falsely_believes": ["Gruber's reference to 'old Atlantic ghosts' is merely Viennese bluffing"],
                    "hides": ["Fierce pride standing shoulder to shoulder with Katarina to reject the bribe cleanly"],
                    "must_not_know": ["That unsealing Atlantic reinsurance ledgers will reopen Rotterdam 1790 and Charleston 1986 next season"],
                },
            },
            "cause_and_effect": "Broussard vaults the dry 1919 Release and wires scans to Geneva -> Because Director Alois Gruber realizes Rochefort failed and drives alone from Lakefront straight to Camille's gate -> Gruber tests Katarina's entire Season 3 transformation with a gold-plated private velvet buyout dangling Gabriel's Austrian passport.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Storm up to the gate screaming threats or ordering assassins.",
                    "original_chosen_reaction": "Step calmly six inches outside the sill alone, abandon Rochefort's failed violence instantly, and offer an irresistibly civilized Old-World back-room buyout like a true Viennese banker.",
                    "new_light_reframe": "Elevates Gruber into a prestige HBO institutional antagonist attacking Katarina's deepest historical habit rather than her ribs.",
                    "voice_fingerprint_check": "Silk-dry Viennese merchant prince phrasing bribery as 'adult Christmas conversation.'",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "One hundred years ago she would have signed Gruber's folio before the ink cooled; tonight, feeling her stitched right forearm beside Helena, Camille, and Gabriel, the velvet offer tastes hollow as wet ash.",
                    "whole_life_pressure": "14h 45m to Saturday noon; must refuse Gruber cleanly alongside Gabriel and Helena without giving away fear.",
                    "sensory_perceptions": {
                        "sight": "Gold Viennese wax glowing on Gruber's open customs waiver six inches beyond black iron bars.",
                        "hearing": "Rain dripping steady off courtyard eaves and Gruber's silk-cold baritone.",
                        "touch_and_kinesthetics": "Clean gauze tight over her stitched right forearm; Beat 59 palm steady on cold iron.",
                        "smell": "Wet magnolia bark, lemon vervain drifting from inside the studio, and crisp Viennese cologne.",
                        "taste": "Clean winter rain.",
                    },
                    "triggered_memories": ["Signing Delacroix's quiet back-room Silence Covenant in October 1919 and paying for it for a century."],
                    "emotions": {
                        "surface_emotion": "ice_clear_unmoved_sovereignty",
                        "hidden_underlying_emotion": "quiet_certainty_that_the_old_katarina_truly_died_in_savannah",
                    },
                    "needs": ["Refuse Gruber's velvet buyout openly with Gabriel, Helena, and Camille", "Force tomorrow's noon docket to open Haus Bruckner's 1790-1919 books in daylight"],
                    "intentions": "Await player move delivering their unified refusal across Camille's iron gate.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Gruber wave his Austrian customs waiver like a leash makes his century-old pride burn steel-clean.",
                    "whole_life_pressure": "Left forearm freshly wrapped from Delacroix's cane; zero interest in buying his own freedom with a secret bargain.",
                    "sensory_perceptions": {
                        "sight": "Gruber's gloved thumb resting beside his own name printed in Vienna black ink.",
                        "hearing": "Rain pattering steady across Garden District slate.",
                        "touch_and_kinesthetics": "Warm linen sleeve covering his grazed forearm; steady footing beside Katarina.",
                        "smell": "Wet iron and cold night air.",
                        "taste": "Clean damp mist.",
                    },
                    "triggered_memories": ["Standing on Tybee Island's chalk line in Beat 23 offering his own blood-surety freely."],
                    "emotions": {
                        "surface_emotion": "granite_unbought_pride",
                        "hidden_underlying_emotion": "quiet_confidence_knowing_katarina_will_never_sign_velvet_again",
                    },
                    "needs": ["Make clear to Alois Gruber that his Austrian bar clears in open daylight tomorrow or not at all"],
                    "intentions": "Stand straight beside Katarina and back her refusal flatly.",
                    "internal_monologue": "Ten years ago that folio might have tempted her. Look at her eyes right now, Alois; you flew four thousand miles to pitch a dead woman.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain keeps her poise crisp; watching Gruber try to turn Clarisse's public preservation endowment into a private fifty-fifty payout fires her sovereign temper.",
                    "whole_life_pressure": "Holding Savannah's Eighth Chair accountable to Margot, Marcel, Lukas, and Camille.",
                    "sensory_perceptions": {
                        "sight": "Gruber's black cashmere untouched by rain beneath his umbrella.",
                        "hearing": "Gruber proposing a private fifty-fifty split of Clarisse's public bullion.",
                        "touch_and_kinesthetics": "Beat 1 sapphire brooch cool against her dry wool collar.",
                        "smell": "Lemon vervain and wet brick.",
                        "taste": "Sharp herbal tea.",
                    },
                    "triggered_memories": ["Hearing Margot Beauchamp read Clarisse's 1790 public archive indenture aloud on Christmas Eve."],
                    "emotions": {
                        "surface_emotion": "razor_calm_sovereign_scorn",
                        "hidden_underlying_emotion": "fierce_pride_in_how_far_katarina_has_come_since_beat_1",
                    },
                    "needs": ["Throw Clarisse's public endowment indenture straight back in Gruber's face"],
                    "intentions": "Speak right beside Katarina and Camille rejecting any private bullion deal.",
                    "internal_monologue": "Private fifty-fifty accounts? Clarisse Bouchard built a public archive and craft endowment, not a Vienna bribe. Wait until he hears we already read the 1790 indenture.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Awake at four in the morning over snowy Lake Geneva reading Maître Broussard's certified Christmas night scans of her own 1919 Paris counter-signature.",
                    "whole_life_pressure": "Preparing her sharp final floor statement for Saturday 7:00 PM CET / 12:00 PM CST convergence.",
                    "sensory_perceptions": {
                        "sight": "Her own 1919 cursive signature glowing clean on Henrik Lindholm's verified scan beside Clarisse and Adeline.",
                        "hearing": "Quiet snow ticking against Geneva's tall arched glass.",
                        "touch_and_kinesthetics": "Warm porcelain teacup steady in her ungloved hand.",
                        "smell": "Cedar smoke and winter air.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Co-signing Clarisse's Paris discharge in autumn 1919 believing nobody would ever honor it in daylight."],
                    "emotions": {
                        "surface_emotion": "dry_alpine_readiness",
                        "hidden_underlying_emotion": "quiet_unsentimental_gratitude_toward_katarina_and_the_bouchards",
                    },
                    "needs": ["Stand ready beside Henrik Lindholm and Mathilde von Sternberg when noon chimes in New Orleans"],
                    "intentions": "Verify every Geneva High Seat floor line ahead of tomorrow's live dual-city convergence.",
                    "internal_monologue": "My own ink, dry after a century, pulled straight out of flooded Louisiana stone without bending a single mortal clerk. Let Alois bring whatever parlor tricks he likes; tomorrow we open his books.",
                    "offscreen_activity": "At 4:15 AM CET in snowy Geneva, Celeste reviews Maître Broussard's certified scans of the Original 1919 Mutual Wharf Release beside Senior Assessor Henrik Lindholm ahead of Saturday's convergence.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_183_script},
        "player_handoff": {
            "active_dilemma": "Director Alois Gruber stands alone outside Camille's iron gate holding Gabriel's signed Austrian customs waiver, offering to clear Gabriel tonight, free Camille's $168,200 at dawn, and split 18,000 oz of bullion privately if you seal Haus Bruckner's 1790-1919 Atlantic books.",
            "prompt": "How do you, Gabriel, Helena, and Camille answer Director Alois Gruber's final velvet bargain across the wet iron bars?",
        },
    }

    # =========================================================================
    # BEAT 184: Camille's 1842 Garden Gate - Refusing the Velvet Bargain
    # =========================================================================
    move_184 = (
        "Holding my ground calmly twenty-three minutes later at Christmas night 9:38 PM CST "
        "beneath Camille's dripping courtyard eaves, I meet Director Alois Gruber's frosty "
        "Viennese gaze straight through the forged iron magnolias and turn his velvet buyout "
        "down flat under my true legal name. Telling him plainly that a hundred and seven years "
        "ago I signed a quiet back-room covenant to keep Gabriel safe and paid for that silence "
        "for a century, I gesture openly to Gabriel, Sovereign Eighth Peer Helena, and Dr. "
        "Camille Bouchard-Dupre beside me and inform Gruber that Haus Bruckner's 1790-1919 "
        "Atlantic books open in bright daylight at twelve noon tomorrow, with zero private gold "
        "touching anyone's pocket."
    )

    beat_184_script = (
        "EXT. DR. CAMILLE BOUCHARD-DUPRE'S 1842 GARDEN DISTRICT IRON GATE - CHRISTMAS NIGHT (FRIDAY, DEC 25, 2026 - 9:38 PM CST)\n\n"
        "Lantern amber reflects off wet black iron bars. Gabriel steps cleanly beside Katarina's "
        "bandaged right arm, looking straight through the forged magnolias at Director Alois "
        "Gruber's open Viennese folio without a flicker of regret. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "nola_camille_workshop",
                "emotional": "ice_clear_unmoved_sovereignty -> complete_thematic_release_from_velvet_alibis",
            },
            "Katarina refused Director Alois Gruber's gold-plated private velvet settlement in full daylight solidarity beside Gabriel, Helena, and Camille",
        )
        + "\n\nGABRIEL\n"
        "Fold up my customs waiver and put it back inside your cashmere coat, Alois. I spent a "
        "century learning what secret bargains cost the people who sign them. My Austrian bar "
        "lifts in front of three continents tomorrow at twelve noon sharp, or I stay happily in "
        "Savannah and keep my spine straight.\n\n"
        "HELENA\n"
        "And stop offering to split Clarisse Bouchard's bullion fifty-fifty like pirate loot, "
        "Director Gruber! Uncompelled archivists in Savannah already verified Clarisse's 1790 "
        "indenture from Savannah Folio 1790-VII: every single ounce of that Spanish-Louisiana "
        "gold belongs by law to an irrevocable Bi-River Public Maritime and Historic Craft "
        "Preservation Endowment! Neither Haus Bruckner nor any private pocket touches one bar!\n\n"
        "CAMILLE\n"
        "Which means tomorrow noon my workshop stays unencumbered, my grandfather's 1842 forge "
        "funds the next century of Creole and Savannah craft, and Orleans Parish returns every "
        "dime of Savannah's solidarity cash in open court! Take your umbrella back to your car, "
        "Herr Direktor; twelve noon sharp on Perdido Street.\n\n"
        "Slowly, Director Alois Gruber snaps his leather folio shut with bone-dry Viennese poise. "
        "For one razor second, unmistakable cold respect crosses his face before sharpening into "
        "a parting warning across the wet iron bars. "
        + sc(
            "M",
            "person_or_agent",
            "npc_alois_gruber",
            50,
            {
                "emotional": "razor_pragmatic_temptation -> frosty_respect_and_strategic_forewarning",
                "knowledge_gained": "katarina_refused_velvet_buyout_and_savannah_verified_public_endowment_indenture",
            },
            "Alois Gruber accepted the refusal of his private settlement cleanly while warning Katarina what unsealing Atlantic 1790-1986 marine ledgers will wake in Rotterdam and Charleston",
        )
        + "\n\nGRUBER\n"
        "Remarkable. Five centuries of European survival instincts, and Savannah actually cured "
        "you of private back rooms, Katarina Petrova. Very well: Haus Bruckner opens its "
        "1790-to-1919 Atlantic cargo and reinsurance books cleanly on Geneva record tomorrow at "
        "twelve noon.\n"
        "Only do remember one small footnote before you celebrate daylight transparency, Madame: "
        "Haus Bruckner was never the sole syndicate inscribed in those Atlantic reinsurance "
        "ledgers. Unseal them tomorrow, and Rotterdam's Old-World North Sea Maritime Directorate "
        "reads 1790 before New Year's, while Charleston's Harbor Commissioners read 1986! Sleep "
        "well behind your iron gate; twelve noon sharp.\n\n"
        "Gruber turns smoothly down wet slate into his waiting black sedan. Inside the gate, "
        "Helena glances sharply at Katarina's calm face.\n\n"
        "HELENA\n"
        "Charleston 1986 and Rotterdam 1790? Let January carry January's mail, Katarina. Twelve "
        "hours until noon tomorrow, and you already told me the truth of 1986 six weeks ago. "
        "Come inside out of the rain."
    )

    beat_184 = {
        "turn_metadata": {
            "beat_id": 184,
            "scene_title": "Refusing the Velvet Bargain",
            "location_id": "nola_camille_workshop",
            "in_world_timestamp": "2026-12-26T03:38:00Z",
            "in_world_day_label": "Friday, Dec 25, 2026 - 9:38 PM CST / Sat 4:38 AM CET",
        },
        "author_simulation": {
            "time_step_duration": "23 minutes",
            "calendar_check": "Advances monotonically +23m from Beat 183 (2026-12-26T03:15:00Z -> 2026-12-26T03:38:00Z, Fri Dec 25 9:38 PM CST). 14h 22m remain to Sat Dec 26 noon.",
            "why_cut_here": "Seals Katarina's Season 3 thematic reckoning decisively—rejecting a velvet back-room bribe alongside Gabriel, Helena, and Camille—while letting Gruber exit with icy dignity and plant grounded foreshadowing for Season 4 (Rotterdam 1790 & Charleston 1986).",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina, Gabriel, Helena, and Camille reject Gruber's private settlement flatly, forcing tomorrow's open daylight reckoning.",
                    "what_if_they_fail": "They have won the moral test, yet Gruber warns that opening Atlantic ledgers to sunlight inevitably wakes larger Old-World and Charleston syndicates.",
                    "why_now": "Fourteen hours before Saturday's final roll-call, the choice between velvet shortcuts and daylight governance is settled irreversibly.",
                },
                "value_charge_flip": "thematic_closure: private_temptation -> daylight_solidarity_locked_with_future_atlantic_ripples",
                "active_opposition_and_clock": "14h 22m to Sat Dec 26 noon convergence; Gruber retreating to prepare his final procedural courtroom stand beside Delacroix and Rochefort.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Opening centuries-old Atlantic books to sunlight exposes real future rivals in Rotterdam and Charleston; SHOULD: Truth built in daylight does not hide from consequences—it faces them openly beside chosen allies.",
            "pressure_and_dilemma": "Tomorrow at noon they must survive Gruber's last procedural challenge on Perdido Street and converge all four Season 3 triggers cleanly.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "Private settlement rejected; Docket 1919-B proceeds straight to tomorrow noon's live Orleans Parish presentation.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Gruber concedes Haus Bruckner's 1790-1919 Atlantic books will face tomorrow's live Geneva roll-call.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Gabriel refuses private clearance of his Beat 23 Austrian bar, staking everything cleanly on tomorrow noon's joint verdict.",
                },
                {
                    "trigger_id": "trg_s3_geneva_paris_1919_fiduciary_counterlock",
                    "status": "active_latent",
                    "targets": ["npc_celeste", "npc_alois_gruber", "npc_henrik_lindholm", "npc_mathilde_sternberg", "npc_helena", "npc_camille_bouchard", "pc_katarina"],
                    "interaction_or_collision": "Rejecting Gruber's side-deal preserves Celeste's Neutral Dual-Key Escrow parity heading into Saturday noon.",
                },
            ],
            "who_knows_what": {
                "npc_alois_gruber": {
                    "knows": [
                        "Katarina, Gabriel, Helena, and Camille flatly refused his private buyout",
                        "Savannah verified Clarisse's 18,000 oz bullion as an irrevocable public preservation endowment",
                    ],
                    "falsely_believes": ["One narrow Louisiana admiralty chain-of-custody challenge tomorrow morning might still delay noon's roll-call"],
                    "hides": ["Genuine grudging admiration for Katarina Petrova outgrowing five centuries of velvet exits"],
                    "must_not_know": ["That uncompelled Etienne Vasseur intends to attend Saturday's hearing and authenticate his 1841 guild vault wax voluntarily"],
                },
                "npc_helena": {
                    "knows": [
                        "Gruber hinted opening 1790-1919 Atlantic ledgers will wake Rotterdam 1790 and Charleston 1986",
                        "Katarina already confessed Charleston 1986 openly to her in Beat 9",
                    ],
                    "falsely_believes": ["Rotterdam and Charleston will take months to notice Geneva's unsealed ledgers"],
                    "hides": ["Deep steady pride watching Katarina reject a gold-plated velvet shortcut without blinking"],
                    "must_not_know": ["How fast Rotterdam's North Sea Directorate and Charleston's Harbor Commissioners will file reciprocity notices after Saturday noon"],
                },
            },
            "cause_and_effect": "Gruber tempts Katarina with Gabriel's immediate Austrian waiver and private gold -> Because Katarina, Gabriel, Helena, and Camille refuse the velvet buyout unanimously -> Gruber retreats with a sharp warning about Rotterdam 1790 and Charleston 1986, locking all eyes straight onto Saturday Dec 26 at 12:00 PM CST.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alois_gruber",
                    "obvious_cliche_reaction": "Vow cartoonish revenge as he storms back to his car.",
                    "original_chosen_reaction": "Snap his leather folio shut with frosty Austrian respect, acknowledge Savannah cured Katarina of back rooms, and point out the real institutional consequence of unsealing Atlantic ledgers.",
                    "new_light_reframe": "Preserves Gruber's prestige stature while planting natural, earned Season 4 hooks.",
                    "voice_fingerprint_check": "Dry, cultured Viennese realist speaking in footnotes and maritime directorates.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Gruber's sedan vanish down wet Garden District brick brings a clean, weightless stillness—five centuries of back-room temptation finally dead.",
                    "whole_life_pressure": "14h 22m to Saturday noon; must keep her stitched right forearm clean and show up razor-sharp on Perdido Street.",
                    "sensory_perceptions": {
                        "sight": "Red brake lights fading down wet brick and Helena's steady smile under amber porch light.",
                        "hearing": "Rain tapping magnolia leaves and Camille sliding the forged deadbolt shut.",
                        "touch_and_kinesthetics": "Gabriel's warm hand resting steady at the small of her back.",
                        "smell": "Wet brick, lemon vervain, and damp cedar.",
                        "taste": "Clean night air.",
                    },
                    "triggered_memories": ["Confessing Charleston 1986 openly to Helena in Beat 9's Forsyth parlor."],
                    "emotions": {
                        "surface_emotion": "serene_unmasked_clarity",
                        "hidden_underlying_emotion": "deep_unshakeable_peace_entering_tomorrows_final_verdict",
                    },
                    "needs": ["Rest through the night and present Clarisse's Original 1919 Mutual Wharf Release at Perdido Street tomorrow noon"],
                    "intentions": "Await player move advancing to Saturday morning's Dual-City Convergence.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Turning down his own signed Austrian passport without a heartbeat's doubt settles every last shadow of Beat 23.",
                    "whole_life_pressure": "Fourteen hours until Henrik Lindholm rules on his customs bar in open daylight.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm, completely unshielded profile beside him under the eaves.",
                        "hearing": "Gruber's sedan pulling cleanly off the wet banquette.",
                        "touch_and_kinesthetics": "Warm wool against his grazed left forearm; silver pocket watch steady in his coat.",
                        "smell": "Rain and crushed vervain.",
                        "taste": "Crisp winter air.",
                    },
                    "triggered_memories": ["Hearing Katarina tell him in Beat 132 she would never sign another solo covenant."],
                    "emotions": {
                        "surface_emotion": "quiet_granite_satisfaction",
                        "hidden_underlying_emotion": "profound_pride_and_love_for_the_woman_beside_him",
                    },
                    "needs": ["Walk into Orleans Parish Civil District Courthouse tomorrow morning beside Katarina, Helena, and Camille"],
                    "intentions": "Step inside Camille's warm studio for hot vervain before resting ahead of Saturday noon.",
                    "internal_monologue": "He tried to buy me with my own customs stamp and watched all four of us laugh him back to his car. Fourteen hours to noon, Katarina; let us finish this clean.",
                },
                {
                    "character_id": "npc_camille_bouchard",
                    "entity_type": "human",
                    "unconscious_effects": "Watching a 500-year-old European survivor turn down half of 18,000 ounces of gold to protect a public craft endowment cements permanent sisterhood.",
                    "whole_life_pressure": "Must dress sharply for Perdido Street tomorrow morning where Dean Arlene Fontenot will watch.",
                    "sensory_perceptions": {
                        "sight": "Wet slate glistening empty beyond her iron magnolias.",
                        "hearing": "The heavy forged steel deadbolt clacking home cleanly.",
                        "touch_and_kinesthetics": "Warm iron latch bar solid beneath her palm.",
                        "smell": "Wet cypress and warm tea inside her studio.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Telling Celeste in Beat 161 that her studio was not a pair of spare Paris gloves."],
                    "emotions": {
                        "surface_emotion": "warm_fierce_solidarity",
                        "hidden_underlying_emotion": "deep_respect_for_katarina_as_true_family",
                    },
                    "needs": ["Prepare her grandfather's workshop records and Adeline's bronze counter-seal for 11:50 AM tomorrow"],
                    "intentions": "Pour hot vervain for all four and lay out tomorrow's final docket folio.",
                    "internal_monologue": "She turned down half of eighteen thousand ounces of gold to keep my great-grandmother's craft endowment public. Tomorrow noon, New Orleans finishes this right beside Savannah.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_etienne_vasseur",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Completely uncompelled, having watched Rochefort limp back from Bayou St. John empty-handed and soaked in bayou mud.",
                    "whole_life_pressure": "Debating whether to sit silently in his loft tomorrow or walk onto Perdido Street to protect his 1841 Creole wharf seal.",
                    "sensory_perceptions": {
                        "sight": "His brass-bound 1841 Bayou St. John Wharf Wax Registry open under his quiet desk lamp.",
                        "hearing": "Rain steady against his cypress loft shutters.",
                        "touch_and_kinesthetics": "Smooth brass clasp of his 1841 seal book.",
                        "smell": "Aged cotton vellum and chicory.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Camille speaking his release phrase cleanly on Perdido Street Tuesday while Rochefort threw him under the bus."],
                    "emotions": {
                        "surface_emotion": "dry_creole_resolve",
                        "hidden_underlying_emotion": "quiet_amusement_deciding_to_attend_saturdays_hearing_uninvited",
                    },
                    "needs": ["Ensure Belgian and Viennese lawyers do not smear 1841 Bayou St. John wharf wax as tainted"],
                    "intentions": "Press his dark linen coat tonight and sit quietly in the back row of Perdido Street Courthouse tomorrow at 11:50 AM.",
                    "internal_monologue": "If Vienna tries claiming Bayou St. John vault wax is invalid admiralty custody tomorrow morning, an 1841 Creole factor can set the record straight on his own two feet.",
                    "offscreen_activity": "Completely uncompelled inside his Bayou St. John loft, Etienne Vasseur packs his authentic 1841 Wharf Wax Registry to attend Saturday noon's hearing voluntarily.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_184_script},
        "player_handoff": {
            "active_dilemma": "You turned down Gruber's velvet bargain flatly, leaving all four Season 3 triggers converging live at Saturday Dec 26 at 12:00 PM CST across New Orleans, Savannah, and Lake Geneva.",
            "prompt": "Advancing fourteen hours to Saturday morning at 11:50 AM CST inside Orleans Parish Civil District Courthouse for the Dual-City Convergence, how do you take your seat opposite Gruber, Delacroix, and Rochefort?",
        },
    }

    return [
        (move_181, beat_181),
        (move_182, beat_182),
        (move_183, beat_183),
        (move_184, beat_184),
    ]


def _build_beats_185_to_188() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 185-188: Saturday Dec 26 11:50 AM CST convergence where uncompelled Etienne
    Vasseur blocks Gruber's admiralty chain-of-custody ambush voluntarily; 12:00 PM CST Noon
    Roll-Call retiring trg_s3_nola_1919_bouchard_probate_dock and
    trg_s3_geneva_paris_1919_fiduciary_counterlock (releasing Camille's $168,200 escrow,
    extinguishing Delacroix's 1919 mortgage & Rochefort's 4% rider, restoring Celeste's 1919
    Paris bank while preserving her Beat 120 two-year censure); 12:18 PM CST final verdict
    retiring trg_s3_atlantic_eighth_seat_governance_audit and
    trg_s3_gulf_atlantic_escrow_parity_clock (opening Haus Bruckner's 1790-1919 Atlantic books,
    chartering the 18,000 oz bullion as the Bi-River Public Preservation Endowment, and
    permanently lifting Gabriel's Beat 23 Austrian customs bar); and afternoon farewell inside
    Camille's studio sealing sovereign sisterhood, sharp respect with Celeste, and planting 2
    grounded Season 4 hooks/triggers (Rotterdam 1790 & Charleston 1986)."""

    # =========================================================================
    # BEAT 185: Perdido Street Courthouse - Ten Minutes to Noon Convergence
    # =========================================================================
    move_185 = (
        "Advancing fourteen hours and twelve minutes to Saturday morning, December 26 at 11:50 AM "
        "CST (12:50 PM EST / 6:50 PM CET) inside Orleans Parish Civil District Courthouse's sunlit "
        "main probate chamber ten minutes before the hard convergence bell, I take my seat openly "
        "under my true legal name beside Gabriel, Sovereign Eighth Peer Helena wearing her Beat 1 "
        "sapphire brooch, Dr. Camille Bouchard-Dupre holding Adeline's bronze counter-seal, and "
        "uncompelled Maître Simone Broussard with my stitched right forearm neatly dressed under "
        "dark wool. Leaving every Savannah and New Orleans mortal completely untouched as live "
        "screens connect Magistrate Beatrice Moreau's Savannah gallery and Lake Geneva's High Seat, "
        "I watch calmly as Director Alois Gruber, seated physically beside Henri Delacroix and "
        "Sebastian Rochefort, fires one last admiralty chain-of-custody ambush before noon chimes."
    )

    beat_185_script = (
        "INT. ORLEANS PARISH CIVIL DISTRICT COURTHOUSE - MAIN PROBATE CHAMBER - DAY (SATURDAY, DEC 26, 2026 - 11:50 AM CST / 12:50 PM EST / 6:50 PM CET)\n\n"
        "Clear winter sun pours across tall marble arches. Twin live diplomatic monitors frame "
        "Magistrate Beatrice Moreau's packed Savannah chamber (Marcel, Margot, Arthur Pendelton, "
        "Owen Gallagher, Raymond, Lukas Steiner) beside Lake Geneva's bench (Grafin Mathilde von "
        "Sternberg, Senior Assessor Henrik Lindholm, and censured Celeste). Opposite Katarina, "
        "Director Alois Gruber rises tall in black cashmere beside stiff Henri Delacroix and "
        "Sebastian Rochefort. "
        + sc(
            "W",
            "location",
            "nola_civil_district_courthouse",
            50,
            {
                "atmosphere": "sunlit_three_continent_convergence_chamber_ten_minutes_before_noon",
                "access_security": "orleans_parish_savannah_geneva_live_triple_link_active_zero_mortals_compelled",
            },
            "All three cities converged live on Orleans Parish's main probate floor ten minutes ahead of Saturday Dec 26's noon cutoff",
        )
        + "\n\nGRUBER\n"
        "Preliminary procedural objection prior to the twelve o'clock stroke, Assessor Lindholm "
        "and Maître Broussard! Haus Bruckner does not dispute the ink quality of the scans wired "
        "last night; we challenge chain of custody under Louisiana maritime admiralty rules! That "
        "lead cylinder was pulled from an unguarded, storm-flooded municipal cistern without an "
        "Orleans Parish wharf factor certifying the outer vault wax unbroken! Without sworn "
        "wharf authentication, this court must grant a thirty-day evidentiary continuance!\n\n"
        "ROCHEFORT\n"
        "Seconded by Antwerp! Thirty-day admiralty verification before a single seal opens!\n\n"
        "STERNBERG (V.O.)\n"
        "Wait a minute, Alois! Are you seriously stalling a three-continent convergence at "
        "eleven-fifty-two over outer vault wax?! Maître Broussard, does Louisiana admiralty "
        "require a Bayou St. John wharf factor to verify that outer lead seal?\n\n"
        "BROUSSARD\n"
        "Technically, Grafin, a nineteenth-century wharf seal requires either a municipal port "
        "surveyor OR the surviving licensed Bayou St. John factor who maintains the 1841 wax "
        "registry! Unfortunately, the parish port office is closed for Boxing Day!\n\n"
        "From the back wooden gallery row behind Tulane Dean Arlene Fontenot, clear-headed, "
        "wholly uncompelled Etienne Vasseur rises smoothly to his feet carrying his brass-bound "
        "1841 Bayou St. John Wharf Wax Registry under his arm. "
        + sc(
            "M",
            "person_or_agent",
            "npc_etienne_vasseur",
            50,
            {
                "location": "nola_civil_district_courthouse",
                "emotional": "dry_creole_resolve -> dignified_autonomous_wharf_vindication",
                "social_relational": "voluntarily_authenticating_1841_bayou_st_john_vault_wax_against_rochefort_and_gruber",
            },
            "Wholly uncompelled Etienne Vasseur stepped forward voluntarily in court with his 1841 Bayou St. John Wharf Wax Registry to authenticate the cistern lead seal and defeat Gruber's continuance ambush",
        )
        + "\n\nVASSEUR\n"
        "Keep your thirty-day Viennese continuance in your coat pocket, Director Gruber! As "
        "licensed Bayou St. John Wharf Factor since 1841, speaking wholly of my own free Creole "
        "mind after Doctor Bouchard-Dupre freed me cleanly Tuesday, I inspect that outer lead "
        "bevel right beside my brass registry! Here stands the unbroken 1919 salt-wax stamp!\n\n"
        "DELACROIX\n"
        "Etienne! Sit back down this instant!\n\n"
        "VASSEUR\n"
        "You let Antwerp bring Belgian blowtorches onto my cypress quay yesterday, Henri! My "
        "wax registry is entered into evidence, Maître Broussard; strike twelve o'clock!"
    )

    beat_185 = {
        "turn_metadata": {
            "beat_id": 185,
            "scene_title": "Ten Minutes to Noon Convergence",
            "location_id": "nola_civil_district_courthouse",
            "in_world_timestamp": "2026-12-26T17:50:00Z",
            "in_world_day_label": "Saturday, Dec 26, 2026 - 11:50 AM CST / 12:50 PM EST / 6:50 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "14 hours 12 minutes",
            "calendar_check": "Advances monotonically +14h 12m from Beat 184 (2026-12-26T03:38:00Z -> 2026-12-26T17:50:00Z, Sat Dec 26 11:50 AM CST). Exactly 10 minutes remain to the 12:00 PM CST hard convergence bell.",
            "why_cut_here": "Pays off Katarina's clean Beat 171 dissolution of Etienne Vasseur's trigger with razor HBO symmetry: Gruber springs a brilliant procedural admiralty ambush ten minutes before noon, and wholly uncompelled Vasseur—stung by Antwerp's thermal lances on his Creole bayou—destroys Gruber's continuance voluntarily.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Alois Gruber wants a 30-day admiralty continuance on technical wharf-wax authentication to kill the noon deadline; Katarina and Broussard need clean authentication before 12:00 PM.",
                    "what_if_they_fail": "A 30-day continuance forces a technical miss of the Dec 26 noon deadline, locking Savannah's tariff voice and Gabriel's Austrian bar.",
                    "why_now": "Only ten minutes remain until the four Season 3 triggers collide at 12:00 PM CST.",
                },
                "value_charge_flip": "procedural_standing: cornered_by_boxing_day_technicality -> rescued_by_autonomous_creole_dignity",
                "active_opposition_and_clock": "10 minutes to Sat Dec 26 12:00 PM CST hard convergence; Alois Gruber, Henri Delacroix, and Sebastian Rochefort seated physically together in New Orleans.",
                "someone_behaves_badly": "Henri Delacroix barks across an open probate gallery ordering Vasseur to sit down like a servant, exposing the Syndicate's arrogance right in front of Geneva and Tulane.",
            },
            "core_problem": "IS: Gruber exploits a real Boxing Day closure to ambush chain of custody ten minutes before noon; SHOULD: Treating even an adversary with clean honesty in Beat 171 creates an autonomous ally no velvet compulsion could ever buy.",
            "pressure_and_dilemma": "With Vasseur's 1841 wax registry entered voluntarily, zero procedural shields remain for Delacroix, Rochefort, or Gruber as the noon bell rises.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "10 minutes remain; Vasseur's autonomous authentication clears the final evidentiary hurdle for Docket 1919-B.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Gruber's last procedural continuance ambush collapses live before Lake Geneva and Savannah.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Zero innocent mortals compelled; Vasseur's testimony is 100% autonomous.",
                },
                {
                    "trigger_id": "trg_s3_geneva_paris_1919_fiduciary_counterlock",
                    "status": "firing",
                    "targets": ["npc_celeste", "npc_alois_gruber", "npc_henrik_lindholm", "npc_mathilde_sternberg", "npc_helena", "npc_camille_bouchard", "pc_katarina"],
                    "interaction_or_collision": "Henrik Lindholm and Mathilde von Sternberg poise both Neutral Dual-Key Escrow keys for the 12:00 PM stroke.",
                },
            ],
            "who_knows_what": {
                "npc_etienne_vasseur": {
                    "knows": [
                        "His 1841 Bayou St. John Wharf Wax Registry authenticates the cistern lead seal cleanly",
                        "Rochefort's Belgian blowtorches violated his Creole wharf yesterday",
                    ],
                    "falsely_believes": ["Delacroix will swallow the loss gracefully once the 1919 ancestor's signature appears"],
                    "hides": ["Quiet satisfaction watching Sebastian Rochefort's face drop"],
                    "must_not_know": ["What Rotterdam 1790 ledgers lie inside Haus Bruckner's Atlantic vault"],
                },
                "npc_alois_gruber": {
                    "knows": [
                        "Vasseur's autonomous testimony just killed his final procedural escape hatch",
                        "At twelve noon sharp Geneva will unseal Haus Bruckner's 1790-1919 Atlantic books",
                    ],
                    "falsely_believes": ["Savannah will celebrate naively without preparing for Rotterdam and Charleston"],
                    "hides": ["Cold annoyance at Henri Delacroix failing to keep his own Bayou St. John factor loyal"],
                    "must_not_know": ["How fast Katarina and Helena will face Charleston 1986 openly next season"],
                },
            },
            "cause_and_effect": "Gruber fires a last-minute Boxing Day admiralty chain-of-custody objection -> Because wholly uncompelled Etienne Vasseur voluntarily authenticates the 1919 vault wax using his 1841 Bayou St. John Registry -> Gruber's continuance collapses and the chamber moves straight into the 12:00 PM CST Noon Roll-Call.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_etienne_vasseur",
                    "obvious_cliche_reaction": "Remain a flat henchman obeying Delacroix blindly.",
                    "original_chosen_reaction": "Step forward out of his own Creole factor pride after being freed cleanly in Beat 171 and insulted by Belgian blowtorches, destroying Gruber's procedural ambush without a single supernatural nudge.",
                    "new_light_reframe": "Proves Season 3's core thesis in courtroom action: clean respect outlasts compulsion.",
                    "voice_fingerprint_check": "Proud 1841 Bayou St. John cotton factor standing on his brass wax registry.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Etienne Vasseur walk up the aisle completely free of her voice and dismantle Gruber's ambush feels like the cleanest victory of five centuries.",
                    "whole_life_pressure": "Ten minutes to noon; stitched right forearm stinging subtly under wool sleeve.",
                    "sensory_perceptions": {
                        "sight": "Savannah's entire circle beaming on screen beside Lake Geneva's marble bench as Vasseur lays his 1841 brass registry on Broussard's desk.",
                        "hearing": "Delacroix snapping at Vasseur and Broussard's dry chuckle.",
                        "touch_and_kinesthetics": "Warm pressure of Gabriel's hand beside her knee; smooth bandage beneath dark wool.",
                        "smell": "Polished courthouse marble, sealing wax, and lemon vervain.",
                        "taste": "Crisp morning air.",
                    },
                    "triggered_memories": ["Handing Camille the written Exception 2 off-switch card back in Beat 166."],
                    "emotions": {
                        "surface_emotion": "composed_radiant_poise",
                        "hidden_underlying_emotion": "quiet_profound_triumph_watching_honesty_win_all_by_itself",
                    },
                    "needs": ["Watch Helena and Camille present the fused key and Original 1919 Mutual Wharf Release at 12:00 PM sharp"],
                    "intentions": "Await player move advancing ten minutes to the 12:00 PM CST Noon Roll-Call.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Ten minutes until Beat 23's Austrian customs bar finally comes up for open verdict.",
                    "whole_life_pressure": "Left forearm still wrapped from Delacroix's cane; Beat 1 silver pocket watch ticking quiet in his coat.",
                    "sensory_perceptions": {
                        "sight": "Alois Gruber's icy eyebrow twitching one millimeter as Vasseur authenticates the salt-wax.",
                        "hearing": "Marcel cheering faintly over Savannah's muted gallery line before Beatrice taps her gavel.",
                        "touch_and_kinesthetics": "Cool brass watch lid under his thumb.",
                        "smell": "Cedar, old parchment, and winter sun on stone.",
                        "taste": "Chicory.",
                    },
                    "triggered_memories": ["Standing on Tybee dock in Beat 23 hearing his Austrian bar logged."],
                    "emotions": {
                        "surface_emotion": "granite_calm_anticipation",
                        "hidden_underlying_emotion": "quiet_exhilaration_ten_minutes_from_open_freedom",
                    },
                    "needs": ["Hold steady beside Katarina as noon strikes across all three cities"],
                    "intentions": "Meet Katarina's eye once with a slow, steady nod as Broussard prepares the noon roll-call.",
                    "internal_monologue": "Ten minutes, Alois. Not even a Boxing Day loophole can save your Atlantic books now.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain clarity sharp; Beat 1 sapphire brooch resting right beside Adeline's bronze on the silver key.",
                    "whole_life_pressure": "Ready to step to the lectern beside Camille and read Clarisse's Original 1919 Mutual Wharf Release into permanent law.",
                    "sensory_perceptions": {
                        "sight": "Dean Arlene Fontenot smiling quietly in row two beside Camille's clean drafting folio.",
                        "hearing": "Vasseur slapping his 1841 brass book cleanly beside the lead cylinder.",
                        "touch_and_kinesthetics": "Warm silver Gulf Sanctuary Key resting steady in her hand beside Camille's.",
                        "smell": "Vervain and aged wax.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["First holding her grandmother's stolen sapphire brooch back in Forsyth parlor six weeks ago."],
                    "emotions": {
                        "surface_emotion": "luminous_sovereign_command",
                        "hidden_underlying_emotion": "deep_sisterly_pride_standing_beside_camille",
                    },
                    "needs": ["Step forward with Camille on the stroke of twelve and close Docket 1919-B forever"],
                    "intentions": "Stand shoulder to shoulder with Camille behind Maître Broussard's podium as the clock hits noon.",
                    "internal_monologue": "Look at Savannah on that screen, look at Lake Geneva, and look at Camille beside me. Ten minutes to finish what Clarisse started in 1790.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Alois Gruber's admiralty ambush collapse at the hand of an uncompelled Creole cotton factor gives her dry four-century delight.",
                    "whole_life_pressure": "Seated on Lake Geneva's parliamentary bench waiting for Henrik Lindholm and Mathilde von Sternberg to unlock Neutral Dual-Key Escrow.",
                    "sensory_perceptions": {
                        "sight": "Henrik Lindholm holding his silver escrow key ready above the green marble bench.",
                        "hearing": "Vasseur dressing down Henri Delacroix live across the Atlantic speaker.",
                        "touch_and_kinesthetics": "Collarbone scar cool under charcoal wool; Beat 120 censure ribbon resting untouched on her rail.",
                        "smell": "Cold Swiss stone and pine.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Signing her own Beat 120 two-year censure without flinching."],
                    "emotions": {
                        "surface_emotion": "razor_poised_amusement",
                        "hidden_underlying_emotion": "genuine_unsentimental_admiration_for_katarinas_long_game",
                    },
                    "needs": ["Reclaim her 1919 Paris Merchant Bank cleanly while keeping her two-year censure intact with zero cheap favors"],
                    "intentions": "Deliver one crisp parliamentary confirmation once Broussard reads the 1919 signatures at noon.",
                    "internal_monologue": "An uncompelled 1841 cotton factor just gutted Alois Gruber live on Geneva video. Really, Katarina Petrova, you have ruined velvet for all of us.",
                    "offscreen_activity": "On Lake Geneva's live parliamentary floor, Celeste sits dry-eyed beside Senior Assessor Henrik Lindholm and Grafin Mathilde von Sternberg as the chamber clock reaches 7:00 PM CET / 12:00 PM CST.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_185_script},
        "player_handoff": {
            "active_dilemma": "Uncompelled Etienne Vasseur just destroyed Alois Gruber's Boxing Day continuance ambush, clearing the marble floor for Saturday December 26's 12:00 PM CST Noon Roll-Call.",
            "prompt": "As twelve noon chimes across New Orleans, Savannah, and Lake Geneva, how do you witness Helena, Camille, and Maître Broussard present the fused key and Original 1919 Mutual Wharf Release?",
        },
    }

    # =========================================================================
    # BEAT 186: Perdido Street Courthouse - The Noon Roll-Call and the Mutual Release
    # =========================================================================
    move_186 = (
        "Advancing ten minutes straight to Saturday, December 26 at 12:00 PM CST (1:00 PM EST / "
        "7:00 PM CET) as New Orleans cathedral bells, Savannah's River Street clock, and Lake "
        "Geneva's alpine chime strike twelve simultaneously across three continents, I stand "
        "tall and unmasked under my true legal name beside Gabriel while Sovereign Eighth Peer "
        "Helena and Third Co-Executor Dr. Camille Bouchard-Dupre step jointly to the marble "
        "lectern. Watching them lay the fused silver Gulf Sanctuary Key, mated with Beat One's "
        "sapphire brooch and Adeline's bronze counter-seal, cleanly beside the dry lead cylinder, "
        "I keep both hands open as uncompelled Maître Simone Broussard breaks the 1919 salt-wax "
        "and reads Clarisse's Original 1919 Mutual Wharf Release straight onto permanent record."
    )

    beat_186_script = (
        "INT. ORLEANS PARISH CIVIL DISTRICT COURTHOUSE - MAIN PROBATE CHAMBER - NOON (SATURDAY, DEC 26, 2026 - 12:00 PM CST / 1:00 PM EST / 7:00 PM CET)\n\n"
        "Twelve noon rings simultaneous across three speakers. Sovereign Eighth Peer Helena and "
        "Dr. Camille Bouchard-Dupre place the fused silver Gulf Sanctuary Key flush beside the "
        "dry lead tube as uncompelled Maître Simone Broussard unrolls the crisp 1919 rag vellum "
        "under live Geneva and Savannah cameras. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s3_nola_1919_bouchard_probate_dock",
            100,
            {"activation_status": "active -> expired"},
            "Joint presentation of the fused silver Gulf Sanctuary Key and Original 1919 Mutual Wharf Release satisfied and permanently retired Orleans Parish Succession Docket 1919-B",
            trigger_id="trg_s3_nola_1919_bouchard_probate_dock",
        )
        + "\n\nBROUSSARD\n"
        "Entered onto permanent Orleans Parish Succession Docket 1919-B at twelve-zero-zero sharp! "
        "Original wet-ink October 1919 Mutual Wharf Release, authenticated by Bayou St. John "
        "Factor Etienne Vasseur and bearing four genuine signatures: Clarisse Bouchard of Savannah, "
        "Adeline Bouchard of New Orleans, Madame Celeste de Montclair of Paris, AND Auguste "
        "Delacroix, Notary Ancestor of Henri Delacroix!\n"
        "By force of Louisiana civil law, Henri Delacroix's 1919 Bayou St. John Wharf Mortgage "
        "AND Sebastian Rochefort's four-percent Antwerp tariff rider are hereby PERMANENTLY "
        "EXTINGUISHED! Orleans Parish releases Camille Bouchard-Dupre's one hundred sixty-eight "
        "thousand two hundred dollar contested registry escrow in full today, returning every "
        "cent of Savannah's solidarity cash cleanly, and charters her unencumbered 1842 Garden "
        "District studio in perpetuity as the Gulf Sanctuary Annex!\n\n"
        "Beside Rochefort, Henri Delacroix goes ash-pale staring at his ancestor's unmistakable "
        "1919 iron-gall signature magnified on the courtroom screen, gripping his silver cane "
        "tight without a syllable left to argue. "
        + sc(
            "M",
            "person_or_agent",
            "npc_camille_bouchard",
            75,
            {
                "location": "nola_civil_district_courthouse",
                "emotional": "fierce_craft_vindication -> luminous_sovereign_relief",
                "social_relational": "chartered_permanent_custodian_of_unencumbered_1842_gulf_sanctuary_annex",
            },
            "Camille Bouchard-Dupre's 1842 Garden District studio was freed permanently of all liens, her $168,200 escrow released in full, and her workshop chartered as Gulf Sanctuary Annex",
        )
        + "\n\nCAMILLE\n"
        "One hundred and seven years paid in full, Monsieur Delacroix, by your own family's ink! "
        "And listen to Savannah's screen: Marcel, Arthur, Owen, Margot, every dollar you wired "
        "to save my roof comes straight home untouched!\n\n"
        "On Lake Geneva's glowing monitor, Senior Assessor Henrik Lindholm and Grafin Mathilde "
        "von Sternberg turn twin silver keys simultaneously inside the green marble escrow box. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s3_geneva_paris_1919_fiduciary_counterlock",
            100,
            {"activation_status": "active -> expired"},
            "Henrik Lindholm and Mathilde von Sternberg unlocked Neutral Dual-Key Escrow, restoring Celeste's 1919 Paris Merchant Bank while preserving her Beat 120 two-year enforcement censure intact",
            trigger_id="trg_s3_geneva_paris_1919_fiduciary_counterlock",
        )
        + "\n\nLINDHOLM (V.O.)\n"
        "Neutral Dual-Key Escrow unlocked and retired cleanly! Madame Celeste de Montclair's "
        "1919 Paris Merchant Bank returns intact to her private civil custody, while her Beat "
        "One-Twenty Two-Year Geneva Enforcement Censure remains scrupulously in force as signed!\n\n"
        "CELESTE (V.O.)\n"
        "Keep my two-year censure bolted right on the wall where I inked it, Henrik; I asked "
        "for parity, not amnesty. Now turn your gavel straight onto Alois Gruber and Sebastian "
        "Rochefort, Mathilde: two compacts left on this noon clock!"
    )

    beat_186 = {
        "turn_metadata": {
            "beat_id": 186,
            "scene_title": "The Noon Roll-Call and the Mutual Release",
            "location_id": "nola_civil_district_courthouse",
            "in_world_timestamp": "2026-12-26T18:00:00Z",
            "in_world_day_label": "Saturday, Dec 26, 2026 - 12:00 PM CST / 1:00 PM EST / 7:00 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "10 minutes",
            "calendar_check": "Advances monotonically +10m from Beat 185 (2026-12-26T17:50:00Z -> 2026-12-26T18:00:00Z, Sat Dec 26 12:00 PM CST / 18:00 UTC). Exact hard convergence cutoff hit cleanly.",
            "why_cut_here": "Cleanly settles and retires the first two Season 3 triggers (trg_s3_nola_1919_bouchard_probate_dock and trg_s3_geneva_paris_1919_fiduciary_counterlock), permanently extinguishes Delacroix's 1919 mortgage and Rochefort's 4% rider, returns Savannah's $168,200 escrow in full, charters Camille's Gulf Sanctuary Annex, and restores Celeste's Paris bank while honoring her real Two-Year Censure clock.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena, Camille, and Broussard enter the wet-ink 1919 Mutual Wharf Release at 12:00 PM sharp to extinguish Delacroix's mortgage, free the $168,200 escrow, and release Celeste's Paris bank.",
                    "what_if_they_fail": "They succeed on New Orleans and Paris, shifting all remaining weight immediately onto Geneva's Atlantic audit verdict and Gabriel's Austrian bar.",
                    "why_now": "Saturday December 26 at 12:00 PM CST / 18:00 UTC is the hard convergence cutoff across all four Season 3 compacts.",
                },
                "value_charge_flip": "gulf_and_paris_standing: contested_encumbrance -> permanently_settled_in_open_daylight",
                "active_opposition_and_clock": "12:00 PM CST hard cutoff reached; Delacroix silenced by his own ancestor's signature; Gruber and Rochefort bracing for Geneva's Atlantic verdict.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Four centuries of Quarter Syndicate leverage rested on concealing Auguste Delacroix's own 1919 wet-ink release; SHOULD: Open uncompelled probate law settles Camille's studio, repays Savannah's solidarity cash, and restores Celeste's private bank without erasing her earned censure.",
            "pressure_and_dilemma": "Two compacts are now retired cleanly, leaving Geneva's final verdict on Haus Bruckner's 1790-1919 books, the 18,000 oz bullion, Rochefort's seat, and Gabriel's Beat 23 Austrian customs bar.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_nola_1919_bouchard_probate_dock",
                    "status": "expired_explicitly",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel"],
                    "interaction_or_collision": "EXPIRED CLEANLY: Original 1919 Mutual Wharf Release entered at 12:00 PM CST, extinguishing Delacroix's 1919 mortgage and Rochefort's 4% rider permanently and freeing Camille's $168,200 escrow.",
                },
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Moves immediately onto Lake Geneva's floor for the final First Biennial Atlantic Audit vote.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "Joint Helena + Camille presentation completed on time with zero innocent mortals compelled; awaiting Geneva's final stamp on Haus Bruckner's books and Gabriel's Austrian bar.",
                },
                {
                    "trigger_id": "trg_s3_geneva_paris_1919_fiduciary_counterlock",
                    "status": "expired_explicitly",
                    "targets": ["npc_celeste", "npc_alois_gruber", "npc_henrik_lindholm", "npc_mathilde_sternberg", "npc_helena", "npc_camille_bouchard", "pc_katarina"],
                    "interaction_or_collision": "EXPIRED CLEANLY: Lindholm and Sternberg unlocked Neutral Dual-Key Escrow restoring Celeste's 1919 Paris bank while keeping her Beat 120 two-year enforcement censure intact.",
                },
            ],
            "who_knows_what": {
                "npc_henri_delacroix": {
                    "knows": [
                        "His own 1919 notary ancestor Auguste Delacroix co-signed the Mutual Wharf Release",
                        "His 1919 Bayou St. John Wharf Mortgage is permanently extinguished",
                    ],
                    "falsely_believes": ["He might still salvage quiet influence through Antwerp after today"],
                    "hides": ["Bitter four-century humiliation in front of New Orleans and Lake Geneva"],
                    "must_not_know": ["That Antwerp itself is about to censure Sebastian Rochefort in minutes"],
                },
                "npc_celeste": {
                    "knows": [
                        "Her 1919 Paris Merchant Bank returned intact under open Geneva seal",
                        "Her permanent Beat 120 two-year enforcement censure remains rightly active",
                    ],
                    "falsely_believes": ["Today's convergence will give Savannah a full quiet winter before Europe calls again"],
                    "hides": ["Sharp satisfaction watching Alois Gruber lose his Paris claw on live camera"],
                    "must_not_know": ["How fast Rotterdam's North Sea Directorate will flag Haus Bruckner's unsealed 1790 books"],
                },
            },
            "cause_and_effect": "Noon chimes across three continents -> Because Helena, Camille, and Broussard enter the authenticated Original 1919 Mutual Wharf Release -> Docket 1919-B and Celeste's Dual-Key Counterlock retire cleanly, freeing Camille's studio and $168,200 escrow and handing the floor straight to Geneva for the Atlantic verdict and Gabriel's customs bar.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Demand her Beat 120 two-year censure be pardoned as a reward for winning.",
                    "original_chosen_reaction": "Explicitly insist her two-year censure stay bolted on the wall ('I asked for parity, not amnesty'), honoring real permanent consequences.",
                    "new_light_reframe": "Protects the entire three-season ledger against cheap resets and sharpens Celeste's austere dignity.",
                    "voice_fingerprint_check": "Dry, unsentimental 420-year-old Parisian parliamentarian.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Auguste Delacroix's 1919 signature read aloud beside Clarisse, Adeline, and Celeste closes the century-old Bourbon Street wound with clean legal finality.",
                    "whole_life_pressure": "Two compacts retired; holding breath beside Gabriel for Henrik Lindholm's final stamp on Haus Bruckner's books and Gabriel's Beat 23 Austrian customs bar.",
                    "sensory_perceptions": {
                        "sight": "Henri Delacroix frozen ash-pale across marble while Dean Arlene Fontenot smiles proud behind Camille.",
                        "hearing": "Twin silver escrow keys turning crisp over Lake Geneva's speaker.",
                        "touch_and_kinesthetics": "Gabriel's steady fingers resting lightly beside her scarred left wrist.",
                        "smell": "Aged wax, warm oak, and winter daylight.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing on wet Bourbon Street in October 1919 signing Delacroix's Silence Covenant alone."],
                    "emotions": {
                        "surface_emotion": "steady_sovereign_vindication",
                        "hidden_underlying_emotion": "fierce_hope_turning_straight_onto_gabriels_customs_verdict",
                    },
                    "needs": ["See Savannah's First Biennial Audit pass, Clarisse's bullion chartered publicly, and Gabriel's Beat 23 Austrian bar lifted forever"],
                    "intentions": "Await player move advancing eighteen minutes into Geneva's final Atlantic verdict.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Delacroix's century-old hold shatter on his own ancestor's wet ink settles 1919 permanently.",
                    "whole_life_pressure": "Minutes away from learning whether Europe's border finally opens back to him.",
                    "sensory_perceptions": {
                        "sight": "Camille pressing Adeline's bronze counter-seal gently against Helena's hand in relief.",
                        "hearing": "Celeste's crisp call turning Geneva's gavel straight onto Alois Gruber.",
                        "touch_and_kinesthetics": "Permanent Beat 59 silver rib scar steady; Beat 1 silver pocket watch warm in his wool pocket.",
                        "smell": "Parchment and winter sunlight.",
                        "taste": "Dry anticipation.",
                    },
                    "triggered_memories": ["Hearing Dietrich Hofmann remind him in Beat 123 that his Austrian bar stayed bolted until the First Biennial Audit cleared."],
                    "emotions": {
                        "surface_emotion": "granite_poised_steadiness",
                        "hidden_underlying_emotion": "deep_quiet_anticipation_facing_lindholms_gavel",
                    },
                    "needs": ["Hear Henrik Lindholm vacate his Beat 23 Austrian customs bar in open daylight"],
                    "intentions": "Keep his gaze level on Geneva's screen beside Katarina as Sternberg and Lindholm call the final Atlantic vote.",
                    "internal_monologue": "Two compacts settled clean. Now let us hear Geneva open Haus Bruckner's Atlantic books and pull that Austrian iron off my passport.",
                },
                {
                    "character_id": "npc_camille_bouchard",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing 'unencumbered in perpetuity' and 'Gulf Sanctuary Annex' lifts four generations of quiet survival strain off her shoulders.",
                    "whole_life_pressure": "Needs to thank Marcel, Arthur, Owen, and Margot on Savannah's screen the second court adjourns.",
                    "sensory_perceptions": {
                        "sight": "Dean Arlene Fontenot raising a thumbs-up from row two and Savannah's gallery applauding on the monitor.",
                        "hearing": "Broussard's resonant Creole decree extinguishing Delacroix's 1919 mortgage forever.",
                        "touch_and_kinesthetics": "Warm weight of Adeline's bronze counter-seal resting safe in her palm.",
                        "smell": "Old vellum and sunlit pine.",
                        "taste": "Clean joy.",
                    },
                    "triggered_memories": ["Sandbagging her 1842 forge doors beside her father during hurricane season."],
                    "emotions": {
                        "surface_emotion": "luminous_sovereign_relief",
                        "hidden_underlying_emotion": "deep_gratitude_knowing_every_savannah_dollar_goes_home_intact",
                    },
                    "needs": ["Co-sign the public Bi-River Preservation Endowment decree with Helena next"],
                    "intentions": "Stand beside Helena as Beatrice Moreau and Henrik Lindholm read the final Atlantic and bullion decree.",
                    "internal_monologue": "My great-grandmother's 1842 workshop is free forever, Savannah's cash goes home to the penny, and Henri Delacroix just got silenced by his own ancestor.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "human",
                    "unconscious_effects": "Pure Georgia constitutional satisfaction watching uncompelled civil law crush four centuries of European cartel pressure without touching a single public penny.",
                    "whole_life_pressure": "Holding Savannah's certified Bi-River Preservation Endowment charter ready to co-enter live beside Broussard and Lindholm.",
                    "sensory_perceptions": {
                        "sight": "Marcel grinning ear to ear beside Arthur Pendelton, Owen Gallagher, Margot Beauchamp, Raymond, and Lukas Steiner in her sunlit River Street chamber.",
                        "hearing": "Broussard confirming Savannah's $168,200 solidarity escrow returns in full today.",
                        "touch_and_kinesthetics": "Cool smooth oak of her chambers gavel ready in her right hand.",
                        "smell": "Savannah river air and warm coffee.",
                        "taste": "Clean satisfaction.",
                    },
                    "triggered_memories": ["Striking her gavel to close Season 2's Vienna Safe-Conduct safe in Beat 123."],
                    "emotions": {
                        "surface_emotion": "steel_eyed_judicial_triumph",
                        "hidden_underlying_emotion": "warm_pride_in_her_uncompelled_savannah_citizens",
                    },
                    "needs": ["Co-enter Clarisse's Bi-River Public Preservation Endowment onto the permanent Georgia-Louisiana-Geneva record"],
                    "intentions": "Speak live onto the three-continent link the second Henrik Lindholm calls the final Atlantic roll-call.",
                    "internal_monologue": "Not one Chatham County penny risked, every Bay Street dollar coming home whole, and zero minds touched. Now let Geneva open Vienna's books and free Gabriel.",
                    "offscreen_activity": "In sunlit River Street Exchange, Magistrate Beatrice Moreau holds Savannah's certified Bi-River Public Preservation Endowment charter poised beside Marcel, Margot, Arthur, Owen, Raymond, and Lukas Steiner.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_186_script},
        "player_handoff": {
            "active_dilemma": "Docket 1919-B and Celeste's Dual-Key Counterlock just retired cleanly; now Geneva's High Seat turns directly onto Alois Gruber, Sebastian Rochefort, Clarisse's 18,000 oz bullion, Savannah's First Biennial Audit, and Gabriel's Beat 23 Austrian customs bar.",
            "prompt": "Advancing eighteen minutes into Geneva's final Atlantic verdict, how do you stand beside Gabriel and Helena as Sternberg, Lindholm, and Beatrice Moreau close Season Three's final two compacts?",
        },
    }

    # =========================================================================
    # BEAT 187: Perdido Street Courthouse - The Atlantic Books Open and the Customs Bar Lifts
    # =========================================================================
    move_187 = (
        "Holding steady eighteen minutes later at Saturday 12:18 PM CST (1:18 PM EST / 7:18 PM "
        "CET) inside sunlit Orleans Parish Civil District Courthouse as Lake Geneva's High Seat "
        "calls the final roll-call on Savannah's First Biennial Reciprocal Atlantic Audit and "
        "Seven-Day Gulf-Atlantic Convergence, I stand openly under my true legal name beside "
        "Gabriel while Sovereign Eighth Peer Helena and Dr. Camille Bouchard-Dupre jointly "
        "submit Clarisse's 1790 public preservation indenture alongside Magistrate Beatrice "
        "Moreau's Savannah seal. Watching Senior Assessor Henrik Lindholm and Grafin Mathilde "
        "von Sternberg deliver their binding verdict over Director Alois Gruber and Sebastian "
        "Rochefort, I rest my Beat 59 scarred left palm quietly beside Gabriel's hand as Europe "
        "finally rules on his Beat 23 Austrian customs bar."
    )

    beat_187_script = (
        "INT. ORLEANS PARISH CIVIL DISTRICT COURTHOUSE - MAIN PROBATE CHAMBER - DAY (SATURDAY, DEC 26, 2026 - 12:18 PM CST / 1:18 PM EST / 7:18 PM CET)\n\n"
        "Geneva's emerald seal glows across tall courthouse marble. Grafin Mathilde von Sternberg "
        "rises crisply on the alpine screen while Senior Assessor Henrik Lindholm strikes his "
        "heavy silver Bernese stylus onto the parliamentary ledger. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s3_atlantic_eighth_seat_governance_audit",
            100,
            {"activation_status": "active -> expired"},
            "Savannah's First Biennial Reciprocal Atlantic Audit passed 6-to-1 on Lake Geneva, stripping Rochefort of Provisional Co-Chair standing and compelling Haus Bruckner to unseal its 1790-1919 Atlantic books",
            trigger_id="trg_s3_atlantic_eighth_seat_governance_audit",
        )
        + "\n\nSTERNBERG (V.O.)\n"
        "Final Geneva High Seat verdict entered six houses aye, one opposed! Savannah's First "
        "Biennial Reciprocal Atlantic Audit PASSES CLEANLY with zero innocent mortals compelled "
        "across Georgia or Louisiana! Sebastian Rochefort is permanently stripped of Provisional "
        "Co-Chair standing and formally censured for concealing Haus Bruckner's eight-million-franc "
        "Zurich indemnity! Director Alois Gruber, by binding High Seat writ, Haus Bruckner's "
        "1790-to-1919 Atlantic cargo and reinsurance books unseal for reciprocal Savannah "
        "inspection at one o'clock Central today!\n\n"
        "Across the aisle, Sebastian Rochefort snaps his calfskin folio shut with bloodless "
        "Flemish stiffness while Alois Gruber inclines his silver head once toward the camera, "
        "unbowed and glacial.\n\n"
        "GRUBER\n"
        "Haus Bruckner obeys Geneva's writ, Mathilde. Vienna transmits the unsealed 1790-to-1919 "
        "Atlantic archive index inside the hour. Do read every single maritime footnote carefully, "
        "Savannah.\n\n"
        "BEATRICE (V.O.)\n"
        "And co-entered by Savannah and Orleans Parish under Clarisse Bouchard's 1790 indenture: "
        "all eighteen thousand ounces of Spanish-Louisiana quarantine bullion inside Bayou St. "
        "John's municipal cistern pass permanently into public custody as the Bouchard Bi-River "
        "Public Maritime and Historic Craft Preservation Endowment, funding Whitaker Archive and "
        "New Orleans Creole ironwork forever! Zero private windfalls!\n\n"
        "On Lake Geneva's screen, Senior Assessor Henrik Lindholm lifts his heavy crimson Bernese "
        "stamp, meets Gabriel's level gaze across four thousand miles, and brings the seal down "
        "cleanly onto open vellum. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s3_gulf_atlantic_escrow_parity_clock",
            100,
            {"activation_status": "active -> expired"},
            "Seven-Day Gulf-Atlantic Convergence completed in full daylight parity, permanently lifting Gabriel's Season 1 Beat 23 Austrian customs bar across Europe",
            trigger_id="trg_s3_gulf_atlantic_escrow_parity_clock",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            100,
            {
                "location": "nola_civil_district_courthouse",
                "emotional": "granite_poised_steadiness -> quiet_unburdened_atlantic_freedom",
                "freedom_status": "beat_23_austrian_customs_bar_permanently_vacated_and_lifted",
            },
            "Senior Assessor Henrik Lindholm formally vacated and permanently lifted Gabriel's Season 1 Beat 23 Austrian customs bar on live three-continent record",
        )
        + "\n\nLINDHOLM (V.O.)\n"
        "Seven-Day Gulf-Atlantic Convergence hereby satisfied and retired! By joint High Seat "
        "decree, Monsieur Gabriel's Season One Beat Twenty-Three Austrian customs bar is hereby "
        "PERMANENTLY VACATED AND LIFTED across every European and Atlantic port! Court adjourned!\n\n"
        "Cheers erupt across Savannah's monitor. Beside Katarina, Gabriel exhales slow and "
        "steady, closing his warm hand firmly around her Beat 59 scarred left palm without spectacle.\n\n"
        "GABRIEL\n"
        "Zero European bars left on either of our names, Katarina Petrova, and not a single "
        "velvet favor owed to Vienna. Come on; let us walk Camille back to her unencumbered studio."
    )

    beat_187 = {
        "turn_metadata": {
            "beat_id": 187,
            "scene_title": "The Atlantic Books Open and the Customs Bar Lifts",
            "location_id": "nola_civil_district_courthouse",
            "in_world_timestamp": "2026-12-26T18:18:00Z",
            "in_world_day_label": "Saturday, Dec 26, 2026 - 12:18 PM CST / 1:18 PM EST / 7:18 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "18 minutes",
            "calendar_check": "Advances monotonically +18m from Beat 186 (2026-12-26T18:00:00Z -> 2026-12-26T18:18:00Z, Sat Dec 26 12:18 PM CST). All four Season 3 triggers are now cleanly settled and retired.",
            "why_cut_here": "Delivers Season 3's decisive institutional and emotional payoff: retires the final two Season 3 triggers cleanly, strips Rochefort, opens Haus Bruckner's 1790-1919 Atlantic books (while preserving Gruber's chilly dignity), charters the 18,000 oz bullion into a permanent Public Bi-River Preservation Endowment (zero cheap jackpot!), and permanently lifts Gabriel's Beat 23 Austrian customs bar.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Savannah and New Orleans seek Geneva's final 6-to-1 verdict passing the First Biennial Audit, opening Haus Bruckner's books, chartering the public bullion trust, and lifting Gabriel's Austrian bar.",
                    "what_if_they_fail": "They prevail completely in open daylight, yet Gruber's parting compliance ('read every single maritime footnote carefully') signals the institutional ripples ahead.",
                    "why_now": "Immediate culmination of the 12:00 PM CST convergence roll-call.",
                },
                "value_charge_flip": "atlantic_standing: contested_parole_and_bar -> open_books_public_endowment_and_gabriels_freedom",
                "active_opposition_and_clock": "Final Season 3 convergence clocks resolved cleanly; Gruber transmitting the unsealed 1790-1919 Atlantic index inside the hour.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Six weeks of Atlantic bars, hidden indemnities, and century-old 1919 debts hung over both rivers; SHOULD: Daylight governance, public preservation stewardship, and zero mortal compulsion settle all four compacts permanently.",
            "pressure_and_dilemma": "Season 3's war is won cleanly without cheap resets—and opening Haus Bruckner's 1790-1919 Atlantic books inside the hour is about to wake two concrete Season 4 storms.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s3_atlantic_eighth_seat_governance_audit",
                    "status": "expired_explicitly",
                    "targets": ["pc_katarina", "npc_helena", "npc_beatrice_moreau"],
                    "interaction_or_collision": "EXPIRED CLEANLY: First Biennial Reciprocal Atlantic Audit passed 6-to-1; Rochefort stripped and censured; Haus Bruckner ordered to unseal its 1790-1919 Atlantic books.",
                },
                {
                    "trigger_id": "trg_s3_gulf_atlantic_escrow_parity_clock",
                    "status": "expired_explicitly",
                    "targets": ["pc_katarina", "npc_helena", "npc_camille_bouchard", "npc_sebastian_rochefort", "npc_henri_delacroix", "npc_gabriel"],
                    "interaction_or_collision": "EXPIRED CLEANLY: Seven-Day Convergence satisfied in full with zero innocent mortals compelled; 18,000 oz bullion chartered into Bi-River Public Preservation Endowment; Gabriel's Beat 23 Austrian customs bar permanently vacated and lifted.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "His Season 1 Beat 23 Austrian customs bar is permanently vacated and lifted across all European ports",
                        "All 18,000 oz of 1790 bullion now fund the permanent Bi-River Public Preservation Endowment",
                    ],
                    "falsely_believes": ["They will get a full quiet month in Savannah before European ledgers call again"],
                    "hides": ["Overwhelming quiet relief feeling the invisible European iron finally drop off his shoulders"],
                    "must_not_know": ["That Rotterdam and Charleston notices are about to hit Geneva and Savannah within ninety minutes"],
                },
                "npc_alois_gruber": {
                    "knows": [
                        "Haus Bruckner lost 6-to-1 and must transmit its unsealed 1790-1919 Atlantic index within the hour",
                        "Rotterdam's North Sea Directorate and Charleston's Harbor Commissioners both monitor Geneva's unsealed reinsurance register automatically",
                    ],
                    "falsely_believes": ["Unsealing 1790 and 1986 will fracture Savannah's alliance next season"],
                    "hides": ["Chilled Viennese composure masking a bruised institutional loss"],
                    "must_not_know": ["How completely Katarina already confessed Charleston 1986 to Helena and Gabriel"],
                },
            },
            "cause_and_effect": "Docket 1919-B and Celeste's Counterlock clear cleanly -> Because Geneva votes 6-to-1 to pass Savannah's First Biennial Audit, strip Rochefort, open Haus Bruckner's 1790-1919 books, charter the public bullion endowment, and lift Gabriel's Beat 23 Austrian customs bar -> All four Season 3 triggers retire cleanly and the quartet returns to Camille's sunlit studio.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Cheer wildly or deliver a triumphant victory speech to Gruber.",
                    "original_chosen_reaction": "Exhale once, quiet and grounded, close his warm hand around Katarina's Beat 59 scarred palm without spectacle, and focus on walking Camille back to her studio.",
                    "new_light_reframe": "Makes six weeks of carried weight feel deeply real and understated in true HBO prestige style.",
                    "voice_fingerprint_check": "Quiet, economical, deeply anchored century-old voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Henrik Lindholm stamp Gabriel's Austrian bar permanently vacated—earned without velvet bargains or compelled mortals—lands with quiet, warm finality.",
                    "whole_life_pressure": "All four Season 3 compacts retired; ready for a grounded farewell inside Camille's 1842 studio before flying home to Savannah.",
                    "sensory_perceptions": {
                        "sight": "Savannah's entire gallery cheering on monitor while Alois Gruber inclines his head coldly across the marble aisle.",
                        "hearing": "Henrik Lindholm's silver Bernese stamp hitting vellum cleanly across Lake Geneva's link.",
                        "touch_and_kinesthetics": "Gabriel's warm hand closing steady over her Beat 59 scarred left palm; stitched right arm healing cleanly under wool.",
                        "smell": "Polished marble, cedar wood, and warm winter sun.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing on Beat 23's Tybee chalk line watching Gabriel stake his own blood-surety for her."],
                    "emotions": {
                        "surface_emotion": "serene_unburdened_joy",
                        "hidden_underlying_emotion": "profound_quiet_gratitude_seeing_gabriel_wholly_free",
                    },
                    "needs": ["Walk Camille back to her unencumbered 1842 studio and settle parting words with Camille and Celeste"],
                    "intentions": "Await player move advancing to Camille's sunlit studio for Season 3's New Orleans farewell.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Six weeks of European exile just lifted in clean daylight without compromising a single soul.",
                    "whole_life_pressure": "Eager to fly home to Forsyth Square tomorrow and put his boots up beside Katarina without a border clock anywhere on the wall.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm unmasked smile lit by tall courthouse windows.",
                        "hearing": "Marcel whistling loud from Savannah's speaker before Beatrice cuts the feed gently.",
                        "touch_and_kinesthetics": "Katarina's scarred left palm warm inside his own.",
                        "smell": "Clean wool and winter air.",
                        "taste": "Freedom.",
                    },
                    "triggered_memories": ["Sitting across Forsyth's kitchen table in Beat 62 promising to argue in daylight instead of walking out."],
                    "emotions": {
                        "surface_emotion": "quiet_unburdened_atlantic_freedom",
                        "hidden_underlying_emotion": "deep_unshakeable_devotion_to_katarina",
                    },
                    "needs": ["Walk Camille and Helena back to the Garden District studio before booking tomorrow's Savannah flight"],
                    "intentions": "Step out into bright New Orleans sun beside Katarina, Helena, and Camille.",
                    "internal_monologue": "Vacated and lifted across every port in Europe. And we did not owe Alois Gruber a single quiet favor to buy it.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Clarisse's 18,000 ounces pass permanently into public Bi-River preservation stewardship completes everything her grandmother's brooch stood for.",
                    "whole_life_pressure": "Ready to co-sign Camille's Gulf Sanctuary Annex ledger and fly home to Bull Street tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Beatrice Moreau raising her Savannah chambers pen beside Margot Beauchamp's beaming smile.",
                        "hearing": "Dean Arlene Fontenot applauding Camille in the gallery.",
                        "touch_and_kinesthetics": "Beat 1 sapphire brooch cool and steady on her collar.",
                        "smell": "Vervain and sunlit marble.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["First opening Clarisse's watermark folio on Bull Street back in Beat 65."],
                    "emotions": {
                        "surface_emotion": "radiant_sovereign_satisfaction",
                        "hidden_underlying_emotion": "warm_sisterly_love_for_camille_and_katarina",
                    },
                    "needs": ["Share an honest afternoon inside Camille's newly chartered Gulf Sanctuary Annex"],
                    "intentions": "Link arms with Camille as they exit Perdido Street into bright winter sunlight.",
                    "internal_monologue": "Both rivers chartered, public craft funded for a century, Gabriel free across Europe, and zero innocent minds touched. Clarisse would be grinning right now.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Zero sentimentality, yet deep alpine satisfaction watching Haus Bruckner's 1790-1919 Atlantic index hit Geneva's public terminal.",
                    "whole_life_pressure": "Scanning Gruber's newly unsealed 1790-1919 index right now—and immediately spotting an explosive Rotterdam North Sea salvage flag lighting up Geneva's registry.",
                    "sensory_perceptions": {
                        "sight": "Red North Sea Maritime Directorate counter-notice flashing onto Geneva's unsealed 1790 cargo index.",
                        "hearing": "Teleprinter clattering sharp beside Henrik Lindholm's desk.",
                        "touch_and_kinesthetics": "Cool silver stylus tapping her marble rail.",
                        "smell": "Ozone from the diplomatic printer and snow air.",
                        "taste": "Dry burgundy.",
                    },
                    "triggered_memories": ["Gruber's quiet warning about maritime footnotes twenty minutes ago."],
                    "emotions": {
                        "surface_emotion": "razor_alert_alpine_poise",
                        "hidden_underlying_emotion": "dry_wry_respect_realizing_season_4_just_opened_its_first_door",
                    },
                    "needs": ["Call Katarina inside Camille's studio in one hour to warn her straight about Rotterdam's 90-day North Sea summons"],
                    "intentions": "Print Rotterdam's counter-notice cleanly and dial New Orleans at 1:45 PM Central.",
                    "internal_monologue": "Not even one hour after Alois unseals 1790, Rotterdam's North Sea Directorate fires a 90-day salvage audit straight at Savannah's Eighth Seat. Pour your coffee, Katarina; January is not going to be dull.",
                    "offscreen_activity": "On Lake Geneva's floor, Celeste watches Haus Bruckner's unsealed 1790-1919 Atlantic index trigger an immediate 90-day Rotterdam North Sea Maritime Directorate audit notice and prepares to call New Orleans.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_187_script},
        "player_handoff": {
            "active_dilemma": "All four Season 3 triggers have retired cleanly: Camille's studio is unencumbered, Celeste's Paris bank is restored, Haus Bruckner's 1790-1919 books just unsealed, the 18,000 oz bullion funds a public Bi-River Endowment, and Gabriel's Beat 23 Austrian customs bar is permanently lifted.",
            "prompt": "Advancing into Camille's sunlit 1842 Garden District studio for an honest New Orleans farewell, how do you close things with Camille and take Celeste's and Beatrice's post-hearing calls?",
        },
    }

    # =========================================================================
    # BEAT 188: Camille's 1842 Studio - Iron Hinges and Unsentimental Respect (Season 4 Hooks!)
    # =========================================================================
    move_188 = (
        "Advancing one hour and twenty-seven minutes to Saturday afternoon at 1:45 PM CST "
        "(2:45 PM EST / 8:45 PM CET) inside Dr. Camille Bouchard-Dupre's sunlit, permanently "
        "unencumbered 1842 Garden District studio after sharing hot coffee with uncompelled "
        "Maître Simone Broussard and Tulane Dean Arlene Fontenot, I stand openly beside Gabriel "
        "and Sovereign Eighth Peer Helena with my stitched right arm healing neatly beneath my "
        "wool sleeve. Accepting Camille's hand-forged gift as an equal before our Sunday flight "
        "back to Savannah, I switch the desk speaker live as Celeste calls from Lake Geneva and "
        "Beatrice Moreau transmits what just dropped off Haus Bruckner's newly unsealed Atlantic "
        "books."
    )

    beat_188_script = (
        "INT. DR. CAMILLE BOUCHARD-DUPRE'S 1842 GARDEN DISTRICT IRONWORK STUDIO - AFTERNOON (SATURDAY, DEC 26, 2026 - 1:45 PM CST / 8:45 PM CET)\n\n"
        "Clear winter sun streams across iron templates and steaming vervain cups. Uncompelled "
        "Camille sets a palm-sized hand-forged iron magnolia threshold token neatly into Katarina's "
        "scarred left palm beside Helena's sapphire brooch, grinning crooked and warm. "
        + sc(
            "W",
            "object",
            "obj_camille_iron_magnolia_token",
            50,
            {
                "spatial_location": "katarina_hand_for_forsyth_sill",
                "physical_condition": "hand_forged_1842_style_creole_iron_magnolia_threshold_token",
                "ownership_possession": "gifted_freely_by_camille_bouchard_to_katarina_and_gabriel",
            },
            "Dr. Camille Bouchard-Dupre forged and gifted Katarina an iron magnolia threshold token sealing equal sisterhood across both rivers",
        )
        + "\n\nCAMILLE\n"
        "Dean Fontenot already approved Tulane's permanent historic ironwork chair out of Clarisse's "
        "Bi-River Endowment before she even left the courthouse steps! Set that little forged iron "
        "magnolia right beside your bolted brass threshold plate in Savannah, Katarina Petrova. "
        "Two weeks ago I watched you through iron bars wondering which mask you wore; today my "
        "workshop door stays open to you, Helena, and Gabriel any day of the year.\n\n"
        "HELENA\n"
        "Savannah and New Orleans finally share one front porch, Camille, and your 1842 Gulf "
        "Sanctuary Annex stands just as inviolate as Bull Street. Wait a second: Geneva's "
        "diplomatic bell and Beatrice Moreau's Savannah line are both ringing on the speaker "
        "right now.\n\n"
        "CELESTE (V.O.)\n"
        "Do not unpack your celebration wine too fast, Katarina, though allow me one crisp line "
        "first: you kept your word, freed an 1841 factor cleanly, saved my Paris bank without "
        "begging off my censure, and broke Alois Gruber's monopoly in daylight. Sharp work, "
        "partner.\n"
        "Now write down Season Four's first headache before your plane boards tomorrow: fifty "
        "minutes after Haus Bruckner unsealed its 1790-to-1919 Atlantic books, Rotterdam's "
        "Old-World North Sea Maritime Directorate filed a ninety-day reciprocal salvage audit "
        "against Savannah's Eighth Chair citing an unlisted 1790 Dutch-Flemish charter! "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
            75,
            {
                "name": "Rotterdam North Sea Maritime Directorate 1790 Reciprocal Salvage Audit (90-Day Clock)",
                "condition": "Unsealing Haus Bruckner's 1790-1919 Atlantic books on Dec 26 alerted Rotterdam's Old-World North Sea Maritime Directorate to an unlisted 1790 Rotterdam-Savannah-New Orleans salvage charter; the surviving Dutch-Flemish syndicate issued a formal 90-day reciprocal tariff and ledger audit against Savannah's Eighth Seat and New Orleans's Gulf Sanctuary Annex.",
                "exceptions": [
                    "Exception 1: Joint bi-river ledger defense backed by Whitaker Archive, Gulf Sanctuary Annex, and Celeste's restored 1919 Paris bank counters unilateral North Sea liens.",
                    "Exception 2: Any innocent mortal compulsion across Savannah, New Orleans, or Charleston voids Geneva reciprocity immediately.",
                ],
                "hard_invariants": [
                    "Zero innocent mortals may be compelled",
                    "Helena's 1790 Bull Street Sanctuary Patent and Camille's 1842 Gulf Sanctuary Annex remain permanently inviolate",
                ],
                "intensity_driver": "90_day_rotterdam_north_sea_maritime_syndicate_audit",
                "cooldown_or_timer_hours": 2160.0,
                "activation_status": "active",
            },
            "Unsealing Haus Bruckner's 1790-1919 Atlantic books triggered Rotterdam's 90-day North Sea Maritime Directorate audit against Savannah's Eighth Seat",
            trigger_id="trg_s4_rotterdam_antwerp_1790_syndicate_audit",
            targets=["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
        )
        + "\n\nBEATRICE (V.O.)\n"
        "And here is folder number two waiting on my Savannah desk, Katarina: buried inside that "
        "exact same unsealed Atlantic reinsurance index sits the 1986 Charleston maritime fire "
        "ledger! Thirty minutes ago the Charleston Harbor Commissioners filed a thirty-day "
        "reciprocity petition to Savannah's Eighth Chair demanding sworn inspection of the 1986 "
        "staged warehouse broker fire! "
        + sc(
            "N",
            "rule_or_effect",
            "trg_s4_charleston_1986_harbor_reckoning",
            75,
            {
                "name": "Charleston 1986 Harbor Commissioners Reciprocity Petition (30-Day Clock)",
                "condition": "Unsealing Haus Bruckner's Atlantic reinsurance index exposed the surviving 1986 Charleston marine syndicate ledger from Katarina's staged warehouse fire (Beat 9 / Beat 42 / Beat 104); Charleston Harbor Commissioners filed a formal 30-day reciprocity petition to Savannah's Eighth Seat demanding sworn daylight accounting.",
                "exceptions": [
                    "Exception 1: Open voluntary daylight disclosure under Katarina Petrova's true name alongside Sovereign Eighth Peer Helena prevents unilateral Charleston port sanctions.",
                    "Exception 2: Compelling any Charleston harbor commissioner or innocent witness forfeits Savannah's diplomatic standing.",
                ],
                "hard_invariants": [
                    "Zero innocent mortals may be compelled",
                    "Katarina Petrova stands openly under her true legal name with zero false aliases",
                ],
                "intensity_driver": "30_day_charleston_1986_staged_fire_daylight_reckoning",
                "cooldown_or_timer_hours": 720.0,
                "activation_status": "active",
            },
            "Unsealing Haus Bruckner's Atlantic reinsurance index triggered Charleston Harbor Commissioners' 30-day reciprocity petition over Katarina's 1986 staged warehouse fire",
            trigger_id="trg_s4_charleston_1986_harbor_reckoning",
            targets=["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
        )
        + "\n\nGABRIEL\n"
        "Rotterdam 1790 and Charleston 1986, right on schedule exactly like Alois hinted across "
        "your iron gate last night. Notice neither clock expires until late January, and zero "
        "European customs bars keep me chained to one coast anymore. Pack your coat, Katarina; "
        "tomorrow morning we fly straight home to Savannah, pay Bay Street back in person, and "
        "face January on our own open terms."
    )

    beat_188 = {
        "turn_metadata": {
            "beat_id": 188,
            "scene_title": "Iron Hinges and Unsentimental Respect",
            "location_id": "nola_camille_workshop",
            "in_world_timestamp": "2026-12-26T19:45:00Z",
            "in_world_day_label": "Saturday, Dec 26, 2026 - 1:45 PM CST / 2:45 PM EST / 8:45 PM CET",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 27 minutes",
            "calendar_check": "Advances monotonically +1h 27m from Beat 187 (2026-12-26T18:18:00Z -> 2026-12-26T19:45:00Z, Sat Dec 26 1:45 PM CST). All 4 Season 3 triggers retired; 2 crisp Season 4 hooks/triggers now planted.",
            "why_cut_here": "Seals Camille and Helena's sovereign sisterhood (with Camille's hand-forged iron magnolia token for Forsyth Square's sill) and Celeste's unsentimental sharp-edged respect, while organically spawning Season 4's two grounded hooks directly from the real consequence of opening Haus Bruckner's Atlantic books (Rotterdam 1790 & Charleston 1986).",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Camille and Celeste close Season 3 honestly with Katarina, while Geneva and Savannah deliver the real institutional ripples waking from unsealed Atlantic books.",
                    "what_if_they_fail": "Ignoring Rotterdam 1790 or hiding from Charleston 1986 would undo Season 3's daylight governance, yet both clocks wait calmly for January.",
                    "why_now": "Haus Bruckner's newly unsealed Atlantic index went live fifty minutes ago, triggering immediate European and Charleston filings.",
                },
                "value_charge_flip": "relational_and_horizon: regional_gulf_closure -> sovereign_sisterhood_and_season_4_atlantic_horizon",
                "active_opposition_and_clock": "Season 4 hooks planted: trg_s4_rotterdam_antwerp_1790_syndicate_audit (90-day clock) and trg_s4_charleston_1986_harbor_reckoning (30-day clock).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Opening 1790-1919 Atlantic books to daylight genuinely wakes old maritime powers in Rotterdam and Katarina's own 1986 Charleston past; SHOULD: Unmasked belonging and chosen allies across both rivers mean she never again runs from a ledger.",
            "pressure_and_dilemma": "January brings Rotterdam and Charleston 1986, yet first they fly home to Savannah to repay Bay Street in daylight and claim Forsyth Square's winter balcony.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "PLANTED (Season 4 Hook #1): 90-day Rotterdam North Sea Maritime Directorate reciprocal salvage audit woken by Haus Bruckner's unsealed 1790 index.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "PLANTED (Season 4 Hook #2): 30-day Charleston Harbor Commissioners reciprocity petition reopening Katarina's Beat 9 / Beat 42 / Beat 104 staged 1986 warehouse fire.",
                },
            ],
            "who_knows_what": {
                "npc_camille_bouchard": {
                    "knows": [
                        "Tulane Dean Fontenot approved a permanent historic ironwork chair funded by Clarisse's Bi-River Endowment",
                        "Rotterdam's North Sea Directorate just filed a 90-day audit touching both Savannah and her Gulf Sanctuary Annex",
                    ],
                    "falsely_believes": ["Charleston 1986 is purely an old port dispute rather than Katarina's personal staged-death history"],
                    "hides": ["Warm pride gifting her forged iron magnolia token to Katarina and Gabriel"],
                    "must_not_know": ["Full details of Katarina's 1986 Charleston fire until Katarina chooses to share them"],
                },
                "npc_celeste": {
                    "knows": [
                        "Rotterdam's 1790 North Sea Maritime Directorate filed a 90-day audit off Gruber's unsealed index",
                        "Her 1919 Paris bank is free while her two-year censure remains cleanly intact",
                    ],
                    "falsely_believes": ["Rotterdam's syndicate will expect Savannah to fold without Vienna's backing"],
                    "hides": ["Dry, unsentimental satisfaction having an equal like Katarina on the Atlantic board"],
                    "must_not_know": ["Exactly who still holds the surviving 1986 broker estate claim in Charleston"],
                },
            },
            "cause_and_effect": "Haus Bruckner's 1790-1919 Atlantic books unseal on Geneva record -> Because Celeste reports Rotterdam's 90-day North Sea audit and Beatrice reports Charleston's 30-day 1986 harbor petition right after Camille seals sisterhood with her forged iron magnolia token -> Both crisp Season 4 hooks lock onto the calendar as Katarina, Gabriel, and Helena prepare to fly home to Savannah.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Grow tearfully sentimental or declare eternal friendship.",
                    "original_chosen_reaction": "Deliver one dry, razor-edged line of unsentimental respect ('Sharp work, partner') and immediately pivot straight into Season 4's Rotterdam threat.",
                    "new_light_reframe": "Keeps Celeste 100% authentic to her 420-year-old voice.",
                    "voice_fingerprint_check": "Clipped, unsentimental alpine tactician who shows respect through competence and straight intelligence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Holding Camille's warm hand-forged iron magnolia beside her Beat 59 palm scar—even as Charleston 1986 steps back onto the calendar—sparks calm steadiness rather than old dread.",
                    "whole_life_pressure": "Flying home to Savannah tomorrow morning to return Marcel's and Arthur's silver in person.",
                    "sensory_perceptions": {
                        "sight": "Hand-forged iron magnolia token resting dark and solid in her scarred left palm.",
                        "hearing": "Celeste's crisp praise and Beatrice's composed Georgia report.",
                        "touch_and_kinesthetics": "Cool hand-hammered iron petals against warm skin.",
                        "smell": "Lemon vervain, linseed oil, and sunlit brick.",
                        "taste": "Clean afternoon air.",
                    },
                    "triggered_memories": ["Standing on Forsyth porch in Beat 64 counting cash cleanly into Marcel's hand."],
                    "emotions": {
                        "surface_emotion": "grounded_clear_eyed_warmth",
                        "hidden_underlying_emotion": "quiet_readiness_for_homecoming_and_januarys_next_test",
                    },
                    "needs": ["Fly home to Savannah with Gabriel and Helena tomorrow morning and return Bay Street's cash in person"],
                    "intentions": "Await player move advancing to Sunday noon's Savannah homecoming inside Whitaker Maritime Archive.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Charleston 1986 surface beside Rotterdam 1790 does not rattle him for a single second—they already survived October 1919 together in open daylight.",
                    "whole_life_pressure": "Booking tomorrow morning's New Orleans-to-Savannah flight with zero European customs flags on his name.",
                    "sensory_perceptions": {
                        "sight": "Camille clasping Helena's shoulders warmly beneath sunlit studio panes.",
                        "hearing": "Celeste calling Katarina 'partner' without irony.",
                        "touch_and_kinesthetics": "Unburdened shoulders beneath wool; grazed forearm already knitting cleanly.",
                        "smell": "Vervain and winter dust.",
                        "taste": "Dark coffee.",
                    },
                    "triggered_memories": ["Promising Katarina in Beat 62 that 1919 and 1986 belonged to daylight, not fire escapes."],
                    "emotions": {
                        "surface_emotion": "easy_unhurried_warmth",
                        "hidden_underlying_emotion": "deep_contentment_bringing_katarina_home_to_forsyth_square",
                    },
                    "needs": ["Bring Katarina and Helena home to Savannah tomorrow morning"],
                    "intentions": "Pick up their leather valises and thank Camille warmly before heading back to Royal Street for their last New Orleans night.",
                    "internal_monologue": "Rotterdam 1790 and Charleston 1986. Let January wait on the desk; tomorrow we put our boots back across Forsyth Square's bolted brass sill.",
                },
                {
                    "character_id": "npc_camille_bouchard",
                    "entity_type": "human",
                    "unconscious_effects": "Standing inside an unencumbered 1842 studio with Tulane's ironwork chair funded feels like breathing mountain air in Louisiana.",
                    "whole_life_pressure": "Has an afternoon meeting with Orleans Parish engineers to schedule pumping out the 18,000 oz endowment chest safely next week.",
                    "sensory_perceptions": {
                        "sight": "Katarina's scarred palm closing carefully around the hand-forged iron magnolia.",
                        "hearing": "Helena's warm laugh echoing across her forge rafters.",
                        "touch_and_kinesthetics": "Soot-polished iron hammer smooth beside her apron pocket.",
                        "smell": "Beeswax, lemon vervain, and warm timber.",
                        "taste": "Sweet tea.",
                    },
                    "triggered_memories": ["First meeting Helena at St. Louis Cathedral barely eight days ago."],
                    "emotions": {
                        "surface_emotion": "warm_radiant_sisterhood",
                        "hidden_underlying_emotion": "steady_pride_knowing_gulf_sanctuary_annex_stands_forever",
                    },
                    "needs": ["See Helena, Katarina, and Gabriel off safely toward Savannah and prepare for next week's endowment transfer"],
                    "intentions": "Walk them out through her open iron magnolias with a promise to visit Savannah in spring.",
                    "internal_monologue": "Wait until Savannah sees New Orleans ironwork sitting right beside their bolted brass sill. We are not done building yet.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Completely uncompelled, delighted to see his $75,000 Bay Street warehouse line hit his bank confirmation email cleanly before two o'clock.",
                    "whole_life_pressure": "Setting up hot spiced cider and fresh pralines at Whitaker Maritime Archive for tomorrow noon's homecoming.",
                    "sensory_perceptions": {
                        "sight": "Green bank confirmation showing $75,000.00 returned in full from Orleans Parish Registry.",
                        "hearing": "Dr. Margot Beauchamp laughing across the cedar reading room while Lukas Steiner checks his mother's flight itinerary.",
                        "touch_and_kinesthetics": "Left shoulder faintly stiff in winter rain, right hand tapping his polished antique counter.",
                        "smell": "Cedar shelves, roasted Georgia pecans, and coffee.",
                        "taste": "Warm praline.",
                    },
                    "triggered_memories": ["Counting Katarina's $480 square cash back in Beat 64."],
                    "emotions": {
                        "surface_emotion": "grinning_lowcountry_relief",
                        "hidden_underlying_emotion": "genuine_chosen_family_affection_for_helena_gabriel_and_katarina",
                    },
                    "needs": ["Welcome Katarina, Gabriel, and Helena back at Whitaker Archive tomorrow noon and reclaim his German-silver dividers"],
                    "intentions": "Bring a fresh Bill Evans record and warm cider to Margot's cedar table Sunday at noon.",
                    "internal_monologue": "Seventy-five grand back to the penny before Saturday supper, and Clarisse's gold funds Whitaker Archive for a hundred years. Tomorrow we toast them proper.",
                    "offscreen_activity": "At Whitaker Maritime Archive in Savannah, uncompelled Marcel, Margot Beauchamp, Arthur Pendelton, Owen Gallagher, Raymond Cleary, and Lukas Steiner confirm the return of their solidarity funds and prepare Sunday noon's homecoming.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_188_script},
        "player_handoff": {
            "active_dilemma": "Camille's iron magnolia seals New Orleans sisterhood and Celeste's and Beatrice's calls plant Season 4's two grounded January clocks (Rotterdam 1790 & Charleston 1986); now Savannah waits for your homecoming.",
            "prompt": "Advancing across your Sunday morning flight home to bright winter Savannah, how do you walk back into Whitaker Maritime Archive beside Gabriel and Helena to return Bay Street's silver in person?",
        },
    }

    return [
        (move_185, beat_185),
        (move_186, beat_186),
        (move_187, beat_187),
        (move_188, beat_188),
    ]


def _build_beats_189_to_192() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 189-192: Savannah homecoming at Whitaker Maritime Archive returning every
    dollar of Bay Street solidarity cash cleanly to uncompelled Marcel, Arthur, Owen, Margot,
    Raymond, and Lukas Steiner; laying Season 4's Rotterdam 1790 and Charleston 1986 folders
    openly under Helena's Bull Street raking lamp without masks; earned consensual homecoming
    intimacy (#2) inside hearthlit Forsyth gallery fading cleanly into sunlit Monday morning;
    and Beat 192's unforgettable Season 3 Finale curtain image on Forsyth Square's winter
    balcony echoing Beat 1, Beat 64, and Beat 128."""

    # =========================================================================
    # BEAT 189: Whitaker Maritime Archive - Returning the Silver to Bay Street
    # =========================================================================
    move_189 = (
        "Advancing twenty-one hours and twenty-five minutes across our Sunday morning flight "
        "home to bright winter Savannah at 12:10 PM EST, I walk openly under my true legal name "
        "beside Gabriel and Sovereign Eighth Peer Helena through the sunlit cedar reading room "
        "of Whitaker Maritime Archive, my bandaged right forearm resting neat under charcoal "
        "wool and Marcel's polished Beat 96 German-silver dividers tucked safely in my satchel. "
        "Greeting Magistrate Beatrice Moreau and Savannah's completely uncompelled circle, "
        "Marcel, Dr. Margot Beauchamp, Arthur Pendelton, Owen Gallagher, Raymond Cleary, and "
        "Lukas Steiner, I set Orleans Parish's cleared registry release receipts cleanly onto "
        "the cedar table so every Bay Street debt settles square in broad Georgia sunlight."
    )

    beat_189_script = (
        "INT. WHITAKER MARITIME ARCHIVE - CEDAR READING ROOM - DAY (SUNDAY, DEC 27, 2026 - 12:10 PM EST)\n\n"
        "Crisp Georgia sun warms stacked shipping ledgers, spiced cider mugs, and fresh blue-ink "
        "Orleans Parish escrow receipts. Uncompelled Marcel slips his polished Beat 96 "
        "German-silver pocket dividers smoothly back into his shirt pocket beside his cleared "
        "$75,000 wire slip, grinning wide as his rain-stiff left shoulder rolls easy. "
        + sc(
            "M",
            "person_or_agent",
            "npc_marcel",
            50,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "grinning_lowcountry_relief -> warm_chosen_family_pride",
                "knowledge_gained": "bay_street_75k_solidarity_line_returned_in_full_and_bi_river_endowment_chartered",
            },
            "Uncompelled Marcel received his $75,000 solidarity wire back in full alongside his Beat 96 German-silver dividers in sunlit Whitaker Archive",
        )
        + "\n\nMARCEL\n"
        "Seventy-five thousand dollars back in my Bay Street account before church bells even "
        "rang yesterday, my German-silver dividers returned without a single dent from Louisiana "
        "bayou water, AND Antwerp's harbor rider buried six feet deep! Tell me straight, Katarina: "
        "did you really have to pick up another fresh bandage on your right arm down there?\n\n"
        "MARGOT\n"
        "Leave her bandage alone, Marcel, and look at what Magistrate Moreau just countersigned "
        "for Whitaker Archive! Clarisse Bouchard's eighteen-thousand-ounce Bi-River Public "
        "Preservation Endowment funds archival restoration in Savannah and ironwork conservation "
        "at Tulane for the next century! Not a single private hand in the till!\n\n"
        "Uncompelled Arthur Pendelton clinks his porcelain cider mug lightly against Owen "
        "Gallagher's and Raymond Cleary's while Lukas Steiner holds up a crisp cream airline "
        "confirmation slip beside his mother's gray Viennese notebook. "
        + sc(
            "M",
            "person_or_agent",
            "npc_arthur_pendelton",
            25,
            {
                "location": "whitaker_maritime_archive",
                "emotional": "warm_steady_lowcountry_relief -> proud_unburdened_satisfaction",
                "knowledge_gained": "credit_union_reserves_repaid_in_full_and_gabriels_austrian_bar_permanently_lifted",
            },
            "Arthur Pendelton and Owen Gallagher confirmed full return of their preservation credit union funds and celebrated Gabriel's vacated Austrian bar",
        )
        + "\n\nARTHUR\n"
        "Every penny of Owen's Scottish-Savannah preservation credit union and my Oglethorpe "
        "reserve cleared home clean, Miss Katarina! Better still, Magistrate Moreau printed "
        "Geneva's official stamped notice vacating Gabriel's Austrian customs bar forever!\n\n"
        "LUKAS STEINER\n"
        "And my mother Frau Ingrid Steiner just confirmed her Vienna flight for January tenth! "
        "She says she expects to inspect both Whitaker Archive's 1790 bindings AND whether "
        "Katarina Petrova finally healed cleanly before February!\n\n"
        "RAYMOND\n"
        "Savannah's harbor opened completely clear of European tariff flags this morning for the "
        "first time since 1790, Miss Helena. Not one county clerk bent, not one shadow owed, and "
        "not one dock broker whispering over foreign cables.\n\n"
        "HELENA\n"
        "We could not have held New Orleans for twenty-four hours without every single person "
        "standing around this cedar table today. Camille sends her warmest Garden District "
        "thanks to every one of you, and she promised to inspect Bay Street's ironwork in spring.\n\n"
        "BEATRICE\n"
        "Enjoy the cider for an hour, all of you. Only before twilight, Helena and Katarina, "
        "take those two sealed January folders waiting beside my briefcase straight over to "
        "Bull Street so we read Rotterdam and Charleston with dry eyes."
    )

    beat_189 = {
        "turn_metadata": {
            "beat_id": 189,
            "scene_title": "Returning the Silver to Bay Street",
            "location_id": "whitaker_maritime_archive",
            "in_world_timestamp": "2026-12-27T17:10:00Z",
            "in_world_day_label": "Sunday, Dec 27, 2026 - 12:10 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "21 hours 25 minutes",
            "calendar_check": "Advances monotonically +21h 25m from Beat 188 (2026-12-26T19:45:00Z -> 2026-12-27T17:10:00Z, Sun Dec 27 12:10 PM EST). Both Season 4 triggers active on the January horizon.",
            "why_cut_here": "Pays off Savannah's entire uncompelled chosen family from Seasons 1-3 (Marcel, Margot, Arthur, Owen Gallagher, Raymond, Lukas Steiner, Beatrice Moreau) cleanly in daylight, honoring every real scar and returning every dollar owed before pivoting to Bull Street's two January folders.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina, Gabriel, and Helena want to settle every Bay Street solidarity debt in person while Beatrice ensures they look straight at January's two sealed folders.",
                    "what_if_they_fail": "They settle every Season 3 debt cleanly with zero collateral, keeping Savannah's uncompelled trust rock-solid heading into Season 4.",
                    "why_now": "First afternoon back on Savannah soil after Saturday noon's three-continent victory.",
                },
                "value_charge_flip": "community_trust: tested_under_escrow_risk -> paid_square_and_deepened_in_daylight",
                "active_opposition_and_clock": "Season 4 hooks ticking quietly for January: trg_s4_rotterdam_antwerp_1790_syndicate_audit (90 days) and trg_s4_charleston_1986_harbor_reckoning (30 days).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Season 3 left real physical scars and two looming January folders from Rotterdam and Charleston; SHOULD: Square daylight repayment and uncompelled community bonds stand stronger than any three-century velvet scheme.",
            "pressure_and_dilemma": "Before stepping back across Forsyth Square's brass sill for good tonight, Katarina and Helena must open the Rotterdam 1790 and Charleston 1986 folders honestly under Bull Street's lamp.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Sitting sealed beside Beatrice's briefcase; 89 days remaining on Rotterdam's North Sea reciprocal audit clock.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Sitting sealed beside Beatrice's briefcase; 29 days remaining on Charleston Harbor Commissioners' 1986 reciprocity petition.",
                },
            ],
            "who_knows_what": {
                "npc_marcel": {
                    "knows": [
                        "His $75,000 Bay Street solidarity wire returned in full and his Beat 96 dividers came home intact",
                        "Katarina picked up a fresh right-forearm bandage in New Orleans protecting Camille's deed",
                    ],
                    "falsely_believes": ["The winter storms are completely finished until spring"],
                    "hides": ["Genuine, unforced affection realizing Katarina truly stayed in Savannah"],
                    "must_not_know": ["What Rotterdam 1790 or Charleston 1986 sit inside Beatrice's sealed folders"],
                },
                "npc_lukas_steiner": {
                    "knows": [
                        "His mother Frau Ingrid Steiner lands in Savannah on January 10 to restore Whitaker's 1790 bindings",
                        "Clarisse's 18,000 oz bullion permanently funds Whitaker Maritime Archive",
                    ],
                    "falsely_believes": ["The two sealed January folders are routine spring port correspondence"],
                    "hides": ["Joyful relief building a real, honest life in Georgia"],
                    "must_not_know": ["Supernatural origins of Katarina's 1986 Charleston history"],
                },
            },
            "cause_and_effect": "Returning from New Orleans brings Katarina, Gabriel, and Helena straight to Whitaker Archive -> Because every solidarity dollar clears cleanly and Clarisse's public endowment funds the archive -> Savannah's uncompelled circle celebrates honestly while Beatrice hands Helena and Katarina the two sealed Season 4 folders for Bull Street.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcel",
                    "obvious_cliche_reaction": "Give a gushing speech praising Katarina as a hero.",
                    "original_chosen_reaction": "Check his $75,000 deposit, pocket his German-silver dividers, and dryly tease Katarina about coming home with yet another fresh bandage.",
                    "new_light_reframe": "Grounds chosen-family warmth in sharp Lowcountry humor and real physical scars.",
                    "voice_fingerprint_check": "Blunt, practical Bay Street antique dealer speaking in warehouse cash and dividers.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Marcel tease her bandage while Margot, Arthur, Owen, Raymond, and Lukas stand completely free in bright winter light answers five centuries of loneliness without a single grand speech.",
                    "whole_life_pressure": "Ready to walk over to Helena's Bull Street studio to inspect the Rotterdam and Charleston folders before heading home to Forsyth Square.",
                    "sensory_perceptions": {
                        "sight": "Marcel tucking his gleaming Beat 96 dividers into his pocket and Lukas waving Ingrid's January 10 flight confirmation.",
                        "hearing": "Warm laughter and clinking cider mugs across cedar shelving.",
                        "touch_and_kinesthetics": "Camille's hand-forged iron magnolia heavy inside her coat pocket; stitched right arm healing neatly.",
                        "smell": "Cedar wood, hot spiced cider, and roasted Georgia pecans.",
                        "taste": "Warm cinnamon cider.",
                    },
                    "triggered_memories": ["Standing behind Marcel's mahogany counter in Beat 3 layering velvet compulsions, compared to today's clean daylight."],
                    "emotions": {
                        "surface_emotion": "warm_unmasked_ease",
                        "hidden_underlying_emotion": "deep_quiet_wonder_at_belonging_to_a_real_home",
                    },
                    "needs": ["Walk over to Bull Street studio with Helena and Gabriel to examine the two January folders honestly"],
                    "intentions": "Await player move advancing to Helena's Bull Street restoration studio.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Holding Beatrice's printed Geneva vacatur of his Beat 23 Austrian customs bar in bright Savannah sun feels lighter than anything in a hundred years.",
                    "whole_life_pressure": "Looking forward to walking back over Forsyth Square's bolted brass sill tonight with zero escape clocks left.",
                    "sensory_perceptions": {
                        "sight": "Arthur Pendelton and Owen Gallagher raising cider mugs straight toward Katarina.",
                        "hearing": "Raymond confirming Savannah's harbor cleared completely free of European tariff flags.",
                        "touch_and_kinesthetics": "Folded Geneva vacatur crisp inside his wool jacket beside his silver pocket watch.",
                        "smell": "Cedar, pecans, and winter harbor breeze.",
                        "taste": "Spiced cider.",
                    },
                    "triggered_memories": ["Walking out of Tybee Dock in Beat 60 carrying fresh silver scars."],
                    "emotions": {
                        "surface_emotion": "easy_sunlit_satisfaction",
                        "hidden_underlying_emotion": "quiet_pride_watching_katarina_at_peace_among_friends",
                    },
                    "needs": ["Walk with Katarina and Helena to Bull Street to inspect the Rotterdam and Charleston folders before dusk"],
                    "intentions": "Carry Beatrice's two sealed January folders cleanly down Bull Street beside Helena and Katarina.",
                    "internal_monologue": "Zero European bars, every Bay Street dime repaid, and Ingrid Steiner flying over in two weeks. Now let us look straight at Rotterdam and Charleston under Helena's lamp.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing Margot beam over Clarisse's public Bi-River Endowment makes every midnight flight and winter conclave worth the cost.",
                    "whole_life_pressure": "Needs to review the Rotterdam 1790 and Charleston 1986 folders honestly with Katarina before putting them aside for New Year's.",
                    "sensory_perceptions": {
                        "sight": "Beatrice sliding the two crimson-ribboned January folders cleanly across cedar wood.",
                        "hearing": "Marcel arguing warmly with Owen Gallagher about Bay Street vinyl.",
                        "touch_and_kinesthetics": "Beat 1 sapphire brooch gleaming steady on her collar; vervain tin warm in her satchel.",
                        "smell": "Cedar, varnish memory, and spiced cider.",
                        "taste": "Warm cider.",
                    },
                    "triggered_memories": ["Opening the 1790 rag-paper folio inside this exact building back in Beat 66."],
                    "emotions": {
                        "surface_emotion": "bright_sovereign_warmth",
                        "hidden_underlying_emotion": "steady_readiness_to_stand_beside_katarina_over_charleston_1986",
                    },
                    "needs": ["Read both January folders openly with Katarina and Gabriel at Bull Street studio"],
                    "intentions": "Walk up Bull Street with Katarina and Gabriel in crisp afternoon winter light.",
                    "internal_monologue": "We paid Bay Street square. Now let us open Rotterdam and Charleston under my raking lamp and make sure Katarina knows she faces 1986 with partners, not alone.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sitting dry-eyed in Geneva reviewing Rotterdam's 90-day North Sea brief beside her intact Beat 120 two-year censure ribbon.",
                    "whole_life_pressure": "Mapping the surviving Dutch-Flemish maritime houses ahead of January's parliamentary session.",
                    "sensory_perceptions": {
                        "sight": "Rotterdam 1790 salvage bills spread across dark Swiss oak.",
                        "hearing": "Lake Geneva winter wind humming against stone.",
                        "touch_and_kinesthetics": "Warm ivory fountain pen balanced in her fingers.",
                        "smell": "Aged ink and cold alpine pine.",
                        "taste": "Dry burgundy.",
                    },
                    "triggered_memories": ["Calling Katarina 'partner' on open wire yesterday without irony."],
                    "emotions": {
                        "surface_emotion": "ice_sharp_strategic_focus",
                        "hidden_underlying_emotion": "quiet_relish_preparing_for_rotterdam_with_real_allies",
                    },
                    "needs": ["Send Katarina and Helena a clean Rotterdam syndicate dossier after New Year's Day"],
                    "intentions": "Let Savannah enjoy three quiet winter nights before opening Season 4's North Sea correspondence.",
                    "internal_monologue": "Give them until January, Rotterdam. By the time your Dutch syndics sail south, Savannah, New Orleans, and Paris will already have read every single margin note.",
                    "offscreen_activity": "In snowy Geneva, Celeste compiles a dossier on Rotterdam's Old-World North Sea Maritime Directorate while intentionally holding her diplomatic cable until after New Year's so Savannah gets its earned winter rest.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_189_script},
        "player_handoff": {
            "active_dilemma": "Bay Street's silver is repaid in full and Savannah's harbor stands free, leaving Beatrice's two sealed January folders (Rotterdam 1790 & Charleston 1986) waiting for honest inspection on Bull Street.",
            "prompt": "Walking three blocks to Helena's sunlit Bull Street studio beside Gabriel, how do you lay the Rotterdam 1790 and Charleston 1986 folders under Helena's raking lamp?",
        },
    }

    # =========================================================================
    # BEAT 190: Helena's Bull Street Studio - The Two Sealed Folders on the Bench
    # =========================================================================
    move_190 = (
        "Advancing three hours and twenty minutes to Sunday afternoon at 3:30 PM EST inside "
        "Helena's sunlit Bull Street art restoration studio smelling of pine varnish and fresh "
        "lemon vervain, I set Clarisse's 1790 brass seal beside Helena's Beat 1 sapphire brooch "
        "and break the wax on both Season Four folders flat beneath her raking conservation lamp. "
        "Looking straight into Helena's and Gabriel's eyes with zero velvet gloss as Charleston's "
        "thirty-day 1986 warehouse-fire petition lies open right next to Rotterdam's ninety-day "
        "North Sea audit, I acknowledge plainly that opening Haus Bruckner's Atlantic books woke "
        "the last unburied ghost from my old life, and swear flatly that I am meeting Charleston "
        "and Rotterdam in daylight beside them rather than reaching for a single mask."
    )

    beat_190_script = (
        "INT. HELENA'S BULL STREET ART RESTORATION STUDIO - LATE AFTERNOON (SUNDAY, DEC 27, 2026 - 3:30 PM EST)\n\n"
        "Low honey winter sunlight warms pine workbenches smelling of walnut varnish and fresh "
        "lemon vervain. Beneath Helena's raking conservation lamp sit two newly slit diplomatic "
        "folders beside Clarisse's 1790 brass seal and Beat 1's gleaming sapphire brooch. "
        + sc(
            "W",
            "object",
            "obj_season_4_rotterdam_charleston_dossiers",
            50,
            {
                "spatial_location": "savannah_art_restoration_studio_raking_lamp",
                "physical_condition": "unsealed_rotterdam_1790_90day_audit_and_charleston_1986_30day_petition_reviewed_openly",
                "ownership_possession": "held_jointly_by_helena_katarina_and_gabriel",
            },
            "Katarina, Helena, and Gabriel openly unsealed Rotterdam's 90-day 1790 audit and Charleston's 30-day 1986 harbor petition beneath Helena's Bull Street raking lamp",
        )
        + "\n\nHELENA\n"
        "Stop looking at Charleston 1986 like you expect me to drop my teacup, Katarina! You "
        "confessed that staged warehouse fire straight to my face in Forsyth parlor back on night "
        "two, remember? Zero lies left under my lamp. Look at what actually changed between "
        "1986 and today: in 1986 you burned a crooked broker's books alone in the dark because "
        "nobody in Europe had your back. In January 2027, Charleston's Harbor Commissioners have "
        "to walk through Savannah's Eighth Chair in broad daylight!\n\n"
        "GABRIEL\n"
        "And notice Rotterdam's ninety-day North Sea summons sitting right beside it: an old "
        "1790 Dutch-Flemish salvage consortium angry because Haus Bruckner's unsealed Atlantic "
        "books exposed their hidden Gulf-to-Savannah shipping claims. Between Whitaker Archive, "
        "Camille's Gulf Sanctuary Annex in New Orleans, and Celeste's restored Paris bank, "
        "Rotterdam picked the wrong year to test open daylight.\n\n"
        "Helena closes both crimson folders cleanly, stacking them neat beneath her iron "
        "paperweight beside Clarisse's calfskin slipcase, and pours three steaming cups of "
        "vervain tea.\n\n"
        "HELENA\n"
        "Notice the dates stamped in the corner, both of you: Charleston sits thirty days out, "
        "Rotterdam sits ninety days out, and neither one gets a single hour of our December! "
        "Three seasons ago, Katarina, you walked onto a Forsyth balcony wearing my stolen pin "
        "trying to outsmart two centuries of ghosts alone. Look at this workbench now: my brooch "
        "has a sister seal in New Orleans, Gabriel's Austrian bar is gone forever, and not one "
        "mortal in Savannah or Louisiana paid for our survival with their free will.\n\n"
        "GABRIEL\n"
        "Let January keep its own ink, Helena. Tonight I am taking Katarina home across our "
        "bolted brass sill, setting Camille's forged iron magnolia beside the front latch, and "
        "turning off every diplomatic phone until six o'clock bells tomorrow.\n\n"
        "HELENA\n"
        "Fair bargain. Tomorrow at five-thirty sharp, Marcel, Margot, Arthur, Owen, Raymond, "
        "and Lukas are bringing hot cider straight up your brick steps for one honest winter "
        "balcony toast before New Year's. Go home, you two."
    )

    beat_190 = {
        "turn_metadata": {
            "beat_id": 190,
            "scene_title": "The Two Sealed Folders on the Bench",
            "location_id": "savannah_art_restoration_studio",
            "in_world_timestamp": "2026-12-27T20:30:00Z",
            "in_world_day_label": "Sunday, Dec 27, 2026 - 3:30 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 20 minutes",
            "calendar_check": "Advances monotonically +3h 20m from Beat 189 (2026-12-27T17:10:00Z -> 2026-12-27T20:30:00Z, Sun Dec 27 3:30 PM EST). Both Season 4 triggers clearly audited and parked calmly for January.",
            "why_cut_here": "Directly connects Season 1's Beat 9 Charleston 1986 confession and Season 3's unsealed 1790 Atlantic books into Season 4's grounded horizon without undercutting Season 3's earned triumph, clearing the emotional runway for Forsyth Square's homecoming.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina lays Charleston 1986 and Rotterdam 1790 openly under Helena's lamp; Helena and Gabriel refuse to let old ghosts poison their earned winter peace.",
                    "what_if_they_fail": "They align cleanly without shame or secrets, deferring January's clocks until New Year's so tonight belongs wholly to Forsyth Square.",
                    "why_now": "Immediate afternoon inspection after leaving Whitaker Maritime Archive.",
                },
                "value_charge_flip": "past_ghosts: resurfaced_1986_dread -> integrated_daylight_readiness",
                "active_opposition_and_clock": "trg_s4_charleston_1986_harbor_reckoning (30-day clock) and trg_s4_rotterdam_antwerp_1790_syndicate_audit (90-day clock) folded neatly for January.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Katarina's 1986 Charleston past and 1790 Rotterdam syndicates are already knocking for January; SHOULD: Loyalty built in open daylight faces old ghosts together instead of hiding behind velvet alibis.",
            "pressure_and_dilemma": "Both Season 4 clocks wait cleanly beneath Helena's iron paperweight while Katarina and Gabriel finally step home across Forsyth Square's bolted brass sill.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Reviewed openly under Bull Street's lamp; folded neatly to open after New Year's with bi-river and Paris backing.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Reviewed openly under Bull Street's lamp; Helena already knew Charleston 1986 from Beat 9 and refuses to let it shadow December.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "Charleston Harbor Commissioners filed a 30-day reciprocity petition on Katarina's 1986 warehouse fire",
                        "Rotterdam's North Sea Maritime Directorate filed a 90-day audit on 1790 salvage claims",
                    ],
                    "falsely_believes": ["Charleston's commissioners are purely bureaucratic port officers rather than harboring an immortal creditor"],
                    "hides": ["Fierce quiet pride seeing Katarina open her own past without flinching"],
                    "must_not_know": ["Which surviving Charleston broker syndicate holds the 1986 claim in Season 4"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Both Season 4 folders are parked calmly until January",
                        "His Austrian customs bar is permanently vacated, leaving them free to travel anywhere together in Season 4",
                    ],
                    "falsely_believes": ["They get three wholly undisturbed days in Savannah before New Year's"],
                    "hides": ["Deep unhurried anticipation bringing Katarina back upstairs to Forsyth gallery tonight"],
                    "must_not_know": ["What specific Rotterdam maritime house signed the 1790 Dutch-Flemish charter"],
                },
            },
            "cause_and_effect": "Beatrice passes along the two sealed January folders -> Because Katarina opens Charleston 1986 and Rotterdam 1790 cleanly beneath Helena's Bull Street lamp -> Both ghosts lose every ounce of velvet power and fold neatly beside Clarisse's seal while Katarina and Gabriel head home to Forsyth Square.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Panic over two new international threats right after winning Season 3.",
                    "original_chosen_reaction": "Smile wryly, recall that Katarina already confessed Charleston 1986 honestly in Beat 9, stack both folders cleanly under an iron paperweight, and send Katarina and Gabriel home for the night.",
                    "new_light_reframe": "Demonstrates Helena's growth from Beat 1's bewildered restorer into a serene, sovereign Eighth Peer.",
                    "voice_fingerprint_check": "Grounded 26-year-old Savannah art conservator balancing institutional poise with warm human boundaries.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Watching Helena fold Charleston 1986 under an iron paperweight without a flicker of disgust melts the very last ice splinter left inside five centuries of armor.",
                    "whole_life_pressure": "Ready to walk home across Forsyth Square's bolted brass sill beside Gabriel with Camille's iron magnolia token in her pocket.",
                    "sensory_perceptions": {
                        "sight": "Two crimson-ribboned Season 4 folders stacked neat beneath Helena's iron paperweight beside Clarisse's brass seal.",
                        "hearing": "Vervain pouring crisp into three stoneware cups.",
                        "touch_and_kinesthetics": "Warm tea steam rising past her Beat 59 scarred palm; right forearm bandage neat under wool.",
                        "smell": "Walnut varnish, lemon vervain, and warm Georgia winter sun.",
                        "taste": "Clean herbal tea.",
                    },
                    "triggered_memories": ["Standing terrified in Charleston 1986 believing nobody would ever know her real name and stay."],
                    "emotions": {
                        "surface_emotion": "serene_unmasked_belonging",
                        "hidden_underlying_emotion": "deep_gratitude_knowing_she_never_faces_a_ghost_alone_again",
                    },
                    "needs": ["Walk home to Forsyth Square beside Gabriel, place Camille's iron magnolia by the brass sill, and claim one wholly unhurried night"],
                    "intentions": "Await player move advancing to Sunday night inside hearthlit Forsyth gallery.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "No customs bar, no 1919 silence, no hidden passports—just the woman he chose and a six-block brick walk home.",
                    "whole_life_pressure": "Setting up Forsyth Square's parlor for tomorrow's five-thirty winter porch toast with Savannah's circle.",
                    "sensory_perceptions": {
                        "sight": "Golden late-afternoon sun painting Helena's Bull Street floorboards.",
                        "hearing": "Helena's easy laugh sending them home.",
                        "touch_and_kinesthetics": "Warm leather strap of his travel satchel resting light on his shoulder.",
                        "smell": "Varnish, vervain, and crisp winter street air.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Leaving Forsyth parlor six days ago with Vienna's bar hanging heavy over both of them."],
                    "emotions": {
                        "surface_emotion": "warm_unhurried_ease",
                        "hidden_underlying_emotion": "deep_fulfilled_devotion_ready_for_home",
                    },
                    "needs": ["Bring Katarina home across Forsyth Square's bolted brass sill tonight"],
                    "intentions": "Walk Katarina six blocks up brick pavement to Forsyth Square before dusk settles.",
                    "internal_monologue": "Charleston 1986 and Rotterdam 1790 can sit under Helena's paperweight until January. Tonight belongs completely to Forsyth Square.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain warmth steady; feeling both Savannah and New Orleans anchored under real daylight charters brings deep artistic calm.",
                    "whole_life_pressure": "Has three overdue Bull Street oil-painting restorations she actually wants to enjoy working on this week.",
                    "sensory_perceptions": {
                        "sight": "Beat 1 sapphire brooch glinting calm beside Clarisse's 1790 brass seal.",
                        "hearing": "Gabriel and Katarina's unhurried footsteps heading toward her courtyard gate.",
                        "touch_and_kinesthetics": "Warm stoneware teacup resting smooth against her palms.",
                        "smell": "Pine varnish and lemon vervain.",
                        "taste": "Crisp vervain.",
                    },
                    "triggered_memories": ["First lifting Clarisse's seven-star watermark under this exact raking lamp."],
                    "emotions": {
                        "surface_emotion": "serene_sovereign_contentment",
                        "hidden_underlying_emotion": "warm_love_for_her_unlikely_chosen_family",
                    },
                    "needs": ["Enjoy one quiet evening restoring a canvas before tomorrow's Forsyth balcony toast"],
                    "intentions": "Lock her studio courtyard gently behind them and pick up her sable brush.",
                    "internal_monologue": "Both rivers chartered, Camille safe in New Orleans, and Katarina finally walking home without looking over her shoulder. Tomorrow at five-thirty, we toast under winter lanterns.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_camille_bouchard",
                    "entity_type": "human",
                    "unconscious_effects": "Joyful Creole peace working freely inside her permanently unencumbered 1842 forge.",
                    "whole_life_pressure": "Drafting a quick playful telegram to send to Helena's Bull Street studio for tomorrow's Savannah porch toast.",
                    "sensory_perceptions": {
                        "sight": "Evening sun gleaming across freshly oiled 1842 ironwork templates.",
                        "hearing": "Garden District streetcar bell chiming distant down St. Charles Avenue.",
                        "touch_and_kinesthetics": "Warm fountain pen gliding across heavy cotton stationery.",
                        "smell": "Beeswax, forge oil, and sweet magnolia damp.",
                        "taste": "Chicory.",
                    },
                    "triggered_memories": ["Pulling her grandfather's 1951 flood-drain pin in waist-deep Christmas water."],
                    "emotions": {
                        "surface_emotion": "radiant_creole_warmth",
                        "hidden_underlying_emotion": "deep_sisterly_pride_sharing_both_rivers_with_helena_and_katarina",
                    },
                    "needs": ["Wire her playful winter greeting straight to Savannah ahead of tomorrow's Forsyth Square toast"],
                    "intentions": "Send her signed Gulf Sanctuary Annex greeting to Helena's phone before supper.",
                    "internal_monologue": "Tell Bay Street that New Orleans ironwork holds forever, and tell Gabriel I still expect my dry coat when you visit in spring.",
                    "offscreen_activity": "Inside her unencumbered 1842 Garden District studio, Dr. Camille Bouchard-Dupre wires a warm, playful Gulf Sanctuary Annex greeting to Helena for tomorrow's Forsyth Square winter toast.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_190_script},
        "player_handoff": {
            "active_dilemma": "Rotterdam 1790 and Charleston 1986 sit folded calmly beneath Helena's paperweight for January, leaving tonight wholly yours across Forsyth Square's bolted brass sill.",
            "prompt": "Returning home across the bolted brass sill beside Gabriel with Camille's iron magnolia set beside the front latch, how do you spend this unhurried Sunday night inside hearthlit Forsyth gallery before Monday morning dawns?",
        },
    }

    # =========================================================================
    # BEAT 191: Forsyth Gallery - Home Across the Bolted Brass Sill (Intimacy #2)
    # =========================================================================
    move_191 = (
        "Advancing six hours and fifty minutes to Sunday night at 10:20 PM EST inside our warm "
        "hearthlit Forsyth Square upstairs gallery after setting Camille's hand-forged iron "
        "magnolia cleanly beside Beat 64's bolted brass threshold screws downstairs and leaving "
        "every European file sealed for January, I lay Gabriel's freshly vacated Austrian customs "
        "stamp right beside his Beat 1 silver pocket watch, our solid brass house key, and the "
        "completely redeemed October 1919 New Orleans letter on the oak writing desk. Turning "
        "straight into Gabriel's unhurried embrace with zero borders and zero alibis left anywhere "
        "in the world, I guide his warm palms slow beneath my silk collar as our lips meet "
        "unhurried along jaw, neck, collarbone, and parted mouth, careful around my stitched "
        "right forearm while our Beat 59 and Beat 119 silver scars rest warm together in shared "
        "breath and equal adult parity before fading cleanly to black straight into golden Monday "
        "morning at 8:15 AM EST over steaming chicory coffee."
    )

    beat_191_script = (
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (SUNDAY, DEC 27, 2026 - 10:20 PM EST)\n\n"
        "Oak firelight glows across Gabriel's vacated Austrian stamp, closed silver watch, brass "
        "key, and redeemed 1919 letter. Gabriel eases wool carefully past Katarina's right "
        "bandage, cupping her cheek gently. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "location": "forsyth_gallery",
                "emotional": "warm_unhurried_ease -> deeply_fulfilled_unburdened_homecoming_devotion",
                "social_relational": "complete_equal_adult_partnership_across_forsyth_bolted_sill_zero_bars_or_ghosts",
            },
            "Gabriel and Katarina shared unhurried, deeply consenting adult homecoming intimacy in Forsyth gallery with Beat 23's Austrian bar lifted and 1919 completely redeemed",
        )
        + "\n\nGABRIEL\n"
        "Look at that oak desk before you turn out the lamp, Katarina: October 1919 settled in "
        "clean daylight, my Austrian customs stamp vacated forever, Camille's iron magnolia "
        "resting beside our bolted brass sill downstairs, and zero ticking clocks anywhere inside "
        "these walls.\n"
        "Stay completely unhurried against my hands tonight, love. Let my mouth linger warm "
        "along your jaw and down the soft line of your throat, kissing slow across your "
        "collarbone while my palms glide warm along your waist, hips, and spine beneath dark "
        "silk. Easy around that Bayou St. John bandage and your knitted ribs; feel how steady "
        "your breath turns against my lips when every last mask is burned and both of us stand "
        "wholly free.\n\n"
        "Katarina rests her scarred palm over his silver rib scar, tilting softly into his kisses. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            50,
            {
                "location": "forsyth_gallery",
                "emotional": "serene_unmasked_belonging -> radiant_unarmored_daylight_homecoming",
            },
            "Katarina met Gabriel in full unguarded adult power parity beside Forsyth gallery's hearth before fading cleanly into golden Monday morning",
        )
        + "\n\nGABRIEL\n"
        "No fire escapes, no borrowed names, no European iron left on either of us, Katarina "
        "Petrova. Feel how still this old Savannah house gets once every ledger outside stops "
        "shouting; just warm skin, unhurried touch, and your lips against mine until Georgia "
        "winter sun hits our shutters.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - MORNING (MONDAY, DEC 28, 2026 - 8:15 AM EST)\n\n"
        "Morning sun stripes two chicory mugs beside a praline plate as Gabriel's phone chimes "
        "once with Helena's text.\n\n"
        "GABRIEL\n"
        "Morning, love. Zero emergency bells from Vienna, Geneva, or New Orleans before eight-"
        "fifteen; I barely recognize the quiet. Helena just texted saying Camille's Gulf Sanctuary "
        "telegram arrived, Marcel already picked out two Bill Evans records for our turntable, "
        "and the whole Savannah crowd walks up our brick steps at five-thirty sharp before six "
        "o'clock twilight bells.\n"
        "Do not reach for a single coat, briefcase, or January folder until afternoon, Katarina. "
        "Rotterdam and Charleston can wait quietly under Helena's paperweight where they belong; "
        "drink your chicory slow in bright daylight beside me. We earned every quiet hour of "
        "this winter morning."
    )

    beat_191 = {
        "turn_metadata": {
            "beat_id": 191,
            "scene_title": "Home Across the Bolted Brass Sill",
            "location_id": "forsyth_gallery",
            "in_world_timestamp": "2026-12-28T13:15:00Z",
            "in_world_day_label": "Monday, Dec 28, 2026 - 8:15 AM EST (from Sun Dec 27 10:20 PM EST)",
        },
        "author_simulation": {
            "time_step_duration": "16 hours 45 minutes",
            "calendar_check": "Advances monotonically +6h 50m to Sun night 10:20 PM EST, then fades cleanly +9h 55m into Mon morning Dec 28 8:15 AM EST (2026-12-28T13:15:00Z). Sets up Beat 192's 5:50 PM EST final twilight curtain image.",
            "why_cut_here": "Delivers the Finale's second earned consensual adult sensual sequence (50% warm non-graphic literary prose honoring physical scars and power parity / 50% crisp HBO fade-to-black) cutting into golden unhurried Monday morning before Beat 192's Forsyth balcony curtain image.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Gabriel claim an unhurried, wholly unguarded homecoming night with every Season 3 bar and 1919 shadow gone.",
                    "what_if_they_fail": "Zero urgency interrupts them; morning dawns peaceful and sunlit ahead of their chosen family's twilight gathering.",
                    "why_now": "First completely unburdened night inside Forsyth Square since Beat 1 began seven weeks ago.",
                },
                "value_charge_flip": "domestic_peace: storm_hardened_arrival -> radiant_unhurried_belonging_without_clocks",
                "active_opposition_and_clock": "Both Season 4 clocks (Rotterdam 1790 & Charleston 1986) wait quietly for January outside these walls.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: After three seasons of running, remands, Vienna snow, and flooded bayous, silence finally holds; SHOULD: Choosing home in open daylight tastes infinitely warmer than five centuries of velvet exits.",
            "pressure_and_dilemma": "Only one quiet afternoon remains before Savannah's uncompelled chosen circle fills Forsyth Square parlor for Season 3's closing six o'clock twilight bell.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Dormant through December's earned rest; awaits January action.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Dormant through December's earned rest; awaits January daylight response.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "His Beat 23 Austrian customs bar is permanently gone and October 1919 is completely healed",
                        "Helena, Marcel, Margot, Arthur, Owen, Raymond, and Lukas are coming at 5:30 PM for a winter twilight toast",
                    ],
                    "falsely_believes": ["Nothing could improve on a sunlit Monday morning coffee with Katarina"],
                    "hides": ["Quiet awe noticing how completely peaceful Katarina looks in bright morning light"],
                    "must_not_know": ["What exact first move Rotterdam's North Sea Directorate will make in January"],
                },
            },
            "cause_and_effect": "Parking Season 4's folders under Helena's paperweight frees their evening -> Because Katarina and Gabriel spend an unhurried, deeply consenting homecoming night inside Forsyth gallery -> Monday morning dawns serene and sunlit ahead of Season 3's closing six o'clock twilight toast on Forsyth balcony.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Turn overly flowery or forget the real physical scars they still carry.",
                    "original_chosen_reaction": "Stay grounded in concrete details—careful around her fresh Bayou St. John bandage and Beat 119 ribs, amused by an 8:15 AM morning with zero European sirens.",
                    "new_light_reframe": "Keeps intimacy deeply adult, tactile, and anchored in lived three-season history.",
                    "voice_fingerprint_check": "Dry, warm, grounded cadence tying physical affection straight to concrete props and shared scars.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Waking to Georgia winter sunlight beside Gabriel without an emergency cipher or packed escape bag anywhere in the house feels wholly real at last.",
                    "whole_life_pressure": "Welcoming Savannah's uncompelled circle across their bolted brass sill at 5:30 PM before six o'clock bells.",
                    "sensory_perceptions": {
                        "sight": "Bright winter sun striping warm oak beside steaming chicory mugs and Gabriel's vacated Austrian stamp.",
                        "hearing": "Distant Savannah morning street birds and the soft chime of Helena's text.",
                        "touch_and_kinesthetics": "Warm linen against healing right forearm and Beat 119 ribs; Beat 59 palm resting warm against porcelain.",
                        "smell": "Dark chicory, Georgia pralines, and oak wood.",
                        "taste": "Rich hot coffee.",
                    },
                    "triggered_memories": ["Waking alone in rented European hotel rooms for three centuries versus waking here."],
                    "emotions": {
                        "surface_emotion": "radiant_unarmored_daylight_homecoming",
                        "hidden_underlying_emotion": "quiet_permanent_certainty_that_forsyth_square_is_home",
                    },
                    "needs": ["Step out onto Forsyth Square's winter balcony at 5:50 PM twilight beside Gabriel and Helena for Season 3's final curtain toast"],
                    "intentions": "Await player move advancing to Beat 192's Season 3 Finale curtain image.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Complete peace seeing Katarina unmasked in bright morning light with zero European bars left between them.",
                    "whole_life_pressure": "Picking up two good bottles of rye and fresh firewood before 5:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm gaze across golden morning coffee steam.",
                        "hearing": "Quiet Forsyth Square live oaks rustling softly outside.",
                        "touch_and_kinesthetics": "Warm linen shirt light over his Beat 59 silver rib scar.",
                        "smell": "Chicory, sweet pralines, and winter pine.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Pouring rye untouched on Beat 1's balcony compared to tonight's toast."],
                    "emotions": {
                        "surface_emotion": "deeply_fulfilled_unburdened_homecoming_devotion",
                        "hidden_underlying_emotion": "quiet_readiness_for_whatever_january_brings_together",
                    },
                    "needs": ["Host Savannah's circle warmly downstairs and step out onto the winter balcony with Katarina and Helena before six o'clock bells"],
                    "intentions": "Spend a slow Georgia afternoon with Katarina before opening the front door at 5:30 PM.",
                    "internal_monologue": "Eight-fifteen on a bright Monday morning, zero European sirens, and the woman I love sitting right across my table without a single exit bag in the house.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Happy, grounded sovereign energy picking out her best wool coat and pinning her Beat 1 sapphire brooch cleanly on her collar.",
                    "whole_life_pressure": "Meeting Marcel, Margot, Arthur, Owen, Raymond, and Lukas at 5:20 PM to walk up Forsyth Square together.",
                    "sensory_perceptions": {
                        "sight": "Camille's playful Gulf Sanctuary Annex telegram printed crisp beside her vervain tin.",
                        "hearing": "Bull Street winter bells chiming morning hours.",
                        "touch_and_kinesthetics": "Cool sapphire pin secured firm on her collar.",
                        "smell": "Pine varnish and lemon vervain.",
                        "taste": "Warm herbal tea.",
                    },
                    "triggered_memories": ["Standing on Beat 128's balcony wondering what New Orleans held, and now holding Camille's telegram in hand."],
                    "emotions": {
                        "surface_emotion": "bright_unhurried_joy",
                        "hidden_underlying_emotion": "deep_pride_in_everything_they_built_cleanly",
                    },
                    "needs": ["Bring Camille's telegram and Savannah's circle up Forsyth Square's brick steps at 5:30 PM"],
                    "intentions": "Meet Marcel and Margot on Bull Street before walking up to Forsyth Square for the six o'clock twilight bell.",
                    "internal_monologue": "One stolen brooch on a November balcony turned into two chartered rivers, zero bent minds, and a real family on Forsyth Square. Five-thirty sharp.",
                    "offscreen_activity": "At her Bull Street studio, Sovereign Eighth Peer Helena folds Camille's New Orleans telegram beside her vervain tin and gathers Savannah's uncompelled circle for the 5:30 PM winter twilight gathering at Forsyth Square.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_191_script},
        "player_handoff": {
            "active_dilemma": "Afternoon slides into winter twilight as Savannah's uncompelled circle gathers inside Forsyth Square parlor behind your bolted brass sill and Camille's iron magnolia, with six o'clock church bells minutes away.",
            "prompt": "For Season Three's final curtain image (Beat 192), how do you step through the open French doors onto Forsyth Square's candlelit winter balcony beside Gabriel and Sovereign Eighth Peer Helena?",
        },
    }

    # =========================================================================
    # BEAT 192: Forsyth Square Winter Balcony - Winter Lanterns Over Forsyth Square (FINALE!)
    # =========================================================================
    move_192 = (
        "Advancing nine hours and thirty-five minutes to Monday winter twilight at 5:50 PM EST "
        "as warm amber parlor lanterns and soft Bill Evans piano drift across Forsyth Square's "
        "damp brick flagstones, I step through the open French doors onto the exact iron balcony "
        "where Beat One began seven weeks ago, leaving our permanently bolted brass threshold "
        "sill, Camille's hand-forged iron magnolia token, and the two sealed Rotterdam and "
        "Charleston folders waiting quietly on the lamplit desk inside for January. Standing "
        "wholly unmasked under my true legal name, Katarina Petrova, with my Beat 59 left-palm "
        "scar, Beat 119 left-rib scar, and neatly dressed Bayou St. John forearm honest in winter "
        "lantern glow, I accept Gabriel's neat glass of rye beside Sovereign Eighth Peer Helena "
        "wearing her own sapphire brooch as Savannah's church bells begin ringing six slow winter "
        "twilight strokes across Forsyth Park."
    )

    beat_192_script = (
        "EXT. FORSYTH SQUARE TOWNHOUSE BALCONY - WINTER TWILIGHT (MONDAY, DEC 28, 2026 - 5:50 PM EST)\n\n"
        "Spanish moss hangs still above damp brick flagstones in amber winter lantern light. "
        "Behind open French doors, Bill Evans plays warm across a parlor filled with uncompelled "
        "laughter as Marcel, Dr. Margot Beauchamp, Arthur Pendelton, Owen Gallagher, Raymond "
        "Cleary, and Lukas Steiner raise spiced cider mugs beside the bolted brass sill, "
        "Camille's hand-forged iron magnolia token, and two sealed January folders resting quiet "
        "on the lamplit desk. "
        + sc(
            "W",
            "location",
            "forsyth_balcony",
            100,
            {
                "atmosphere": "winter_lantern_lit_savannah_twilight_season_3_curtain_echoing_beats_1_64_and_128",
            },
            "Forsyth Square's winter balcony framed Season 3's closing twilight curtain image uniting Beat 1, Beat 64, and Beat 128 in unmasked daylight belonging",
        )
        + "\n\nHELENA\n"
        "Seven weeks ago on this exact iron rail, Katarina, you wore my grandmother's stolen "
        "sapphire pin hoping a velvet alibi would outrun Europe one more time. Look what "
        "daylight built instead: my brooch sits clean on my collar, Camille just wired from her "
        "unencumbered 1842 studio telling Gabriel she still owes him a dry coat, Clarisse's "
        "bullion funds Savannah and New Orleans craft for the next century, and not one neighbor "
        "laughing inside that room had their mind touched to keep us safe.\n"
        "Let Rotterdam 1790 and Charleston 1986 wait calmly on that desk for January; we built "
        "something neither city can shake.\n\n"
        "Savannah's church bells begin ringing six slow winter twilight strokes across Forsyth "
        "Park. Gabriel sets his Beat 1 silver pocket watch onto the damp iron rail, clicks the "
        "brass lid smoothly shut with one thumb, and lifts two neat glasses of rye with zero "
        "European iron left on his name, touching crystal softly against Katarina's glass as "
        "lantern gold catches her scarred left palm. "
        + sc(
            "M",
            "person_or_agent",
            "pc_katarina",
            100,
            {
                "location": "forsyth_balcony",
                "disguise_active": "none_standing_openly_as_katarina_petrova",
                "emotional": "radiant_unarmored_daylight_homecoming -> permanent_unmasked_sovereign_belonging_season_3_complete",
            },
            "Katarina Petrova completed her Season 3 arc reconciling October 1919 honestly beside Gabriel, Helena, and Camille, proving loyalty built in daylight outlasts three centuries of velvet alibis",
        )
        + "\n\nGABRIEL\n"
        "Six o'clock over Forsyth Square, Katarina Petrova. On night one you asked which woman I "
        "came to Savannah hoping to find, and I left your rye untouched on cold stone. Tonight "
        "October 1919 rests easy, my Austrian customs bar is dust, Camille's iron magnolia "
        "guards our brass sill, and every last person inside our parlor chose to walk through "
        "that door completely free.\n"
        "Whenever Rotterdam and Charleston knock in January, we answer from this exact porch "
        "together under open sky. Drink with us in the winter lantern light, love; three "
        "centuries of velvet never built a home like this.\n\n"
        "A crisp cypress-scented December breeze drifts off Forsyth's live oaks, stirring the "
        "parlor curtains once beside the two waiting January seals as the sixth bell fades clear "
        "across warm Savannah brick.\n\n"
        "FADE OUT."
    )

    beat_192 = {
        "turn_metadata": {
            "beat_id": 192,
            "scene_title": "Winter Lanterns Over Forsyth Square",
            "location_id": "forsyth_balcony",
            "in_world_timestamp": "2026-12-28T22:50:00Z",
            "in_world_day_label": "Monday, Dec 28, 2026 - 5:50 PM EST (Season 3 Finale Curtain)",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 35 minutes",
            "calendar_check": "Advances monotonically +9h 35m from Beat 191 (2026-12-28T13:15:00Z -> 2026-12-28T22:50:00Z, Mon Dec 28 5:50 PM EST). Completes Season 3 Finale (192 cumulative beats) cleanly.",
            "why_cut_here": "Delivers an unforgettable, understated HBO gothic Season 3 closing curtain image directly echoing Beat 1 (Forsyth balcony, sapphire brooch, silver pocket watch, neat rye), Beat 64 (bolted brass sill, repaid Marcel), and Beat 128 (unmasked chosen circle, six o'clock bells), closing all 4 Season 3 triggers while framing Season 4's Rotterdam 1790 and Charleston 1986 horizon quietly inside the lamplit parlor.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina, Gabriel, and Helena claim six o'clock winter twilight on Forsyth Square balcony honoring every soul who chose them freely across both rivers.",
                    "what_if_they_fail": "Season 3's governing question is answered permanently in daylight, while two grounded January folders wait quietly indoors for Season 4.",
                    "why_now": "Six o'clock bells ring across Forsyth Park exactly echoing Beat 1, Beat 64, and Beat 128.",
                },
                "value_charge_flip": "three_season_arc: stolen_brooch_and_velvet_alibi -> unmasked_sovereign_home_earned_in_daylight",
                "active_opposition_and_clock": "Season 3 clocks all cleanly retired; Season 4 triggers (trg_s4_rotterdam_antwerp_1790_syndicate_audit & trg_s4_charleston_1986_harbor_reckoning) waiting calmly inside the parlor for January.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Three centuries of velvet masks, hidden 1919 covenants, and European bars are permanently finished, while honest scars and January's Rotterdam/Charleston horizon remain real; SHOULD: Loyalty forged in open daylight outlasts every velvet alibi ever written.",
            "pressure_and_dilemma": "Season 3 closes in earned, scarred, unmasked belonging while opening a clean, high-stakes Season 4 Launchpad across Rotterdam 1790 and Charleston 1986.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_camille_bouchard", "npc_celeste"],
                    "interaction_or_collision": "Season 4 Launchpad Hook #1 waiting silently on the lamplit parlor desk for January.",
                },
                {
                    "trigger_id": "trg_s4_charleston_1986_harbor_reckoning",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_helena", "npc_gabriel", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Season 4 Launchpad Hook #2 waiting silently on the lamplit parlor desk for January.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "October 1919 is completely redeemed, his Beat 23 Austrian customs bar is dust, and Forsyth Square is home",
                        "Rotterdam 1790 and Charleston 1986 wait calmly for January and will be faced together",
                    ],
                    "falsely_believes": ["They will get a quiet New Year's week before Rotterdam or Charleston sends its first envoy"],
                    "hides": ["Quiet awe knowing Katarina Petrova truly stopped running forever"],
                    "must_not_know": ["Who steps onto Savannah brick first in Season 4 Beat 193"],
                },
                "npc_helena": {
                    "knows": [
                        "Both Savannah's Eighth Chair and Camille's 1842 Gulf Sanctuary Annex stand permanently chartered",
                        "Clarisse's 18,000 oz Bi-River Public Preservation Endowment secures both cities' craft for a century",
                    ],
                    "falsely_believes": ["Rotterdam and Charleston will abide by polite formal notice periods in January"],
                    "hides": ["Deep steady pride watching Katarina drink beside Gabriel under warm winter lanterns"],
                    "must_not_know": ["How fast Season 4's Charleston 1986 petitioner will appear on Bull Street"],
                },
            },
            "cause_and_effect": "Returning home across Forsyth Square's bolted brass sill completes Season 3's reckoning -> Because Katarina, Gabriel, and Helena step out onto Beat 1's winter balcony surrounded by uncompelled chosen family as six o'clock bells ring -> Season 3 closes in permanent unmasked daylight belonging while handing the baton cleanly to Season 4 (Beat 193+).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Deliver a sweeping Hollywood monologue proclaiming everything solved forever.",
                    "original_chosen_reaction": "Mirror Beat 1 directly—click his silver pocket watch smoothly shut on damp iron, lift two neat glasses of rye with quiet restraint, and acknowledge January's Rotterdam and Charleston knocks waiting just behind the parlor curtain.",
                    "new_light_reframe": "Elevates Beat 192 into a true prestige HBO seasonal curtain image marrying earned closure with grounded forward momentum.",
                    "voice_fingerprint_check": "Economical, evocative century-old voice anchored in exact Beat 1/64/128 props.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Standing unmasked on the exact Forsyth Square iron rail where she began in stolen jewelry seven weeks ago—bearing honest scars, zero false names, and zero compelled friends—completes her transformation without erasing her sharp edge.",
                    "whole_life_pressure": "Rotterdam 1790 and Charleston 1986 wait inside on the desk for January; tonight belongs wholly to six o'clock bells and Forsyth Square.",
                    "sensory_perceptions": {
                        "sight": "Amber lantern light across damp brick, Helena's sapphire brooch gleaming clean, and Bill Evans spinning warm inside among smiling uncompelled friends.",
                        "hearing": "Six slow church bell strokes rolling across Forsyth Park above soft parlor laughter.",
                        "touch_and_kinesthetics": "Warm crystal rye glass steady against her Beat 59 scarred left palm; Beat 119 left ribs and Bayou St. John right forearm calm beneath wool.",
                        "smell": "Cypress winter breeze, spiced cider, and neat rye.",
                        "taste": "Warm smooth rye.",
                    },
                    "triggered_memories": ["Beat 1's untouched rye glass on this exact rail, Beat 64's bolted brass sill, and Beat 128's twilight toast."],
                    "emotions": {
                        "surface_emotion": "permanent_unmasked_sovereign_belonging",
                        "hidden_underlying_emotion": "serene_readiness_for_season_4_beside_chosen_family",
                    },
                    "needs": ["Hold this winter twilight moment cleanly before Season 4 opens in January"],
                    "intentions": "Await Season 4 Launchpad (Beat 193).",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Clicking his Beat 1 silver pocket watch shut on Forsyth Square's rail with zero Austrian customs bars left feels like laying down a century of armor.",
                    "whole_life_pressure": "Ready for January's Rotterdam and Charleston dossiers beside Katarina and Helena whenever New Year's ends.",
                    "sensory_perceptions": {
                        "sight": "Lantern gold catching Katarina's scarred palm and unmasked smile as crystal rims touch.",
                        "hearing": "Sixth twilight bell fading clear across Forsyth's live oaks.",
                        "touch_and_kinesthetics": "Closed brass watch lid cool on damp iron; warm crystal glass steady in his hand.",
                        "smell": "Winter cypress, neat rye, and warm hearth smoke.",
                        "taste": "Rich rye.",
                    },
                    "triggered_memories": ["Leaving Katarina's glass untouched on this exact balcony seven weeks ago in Beat 1."],
                    "emotions": {
                        "surface_emotion": "enduring_unshielded_savannah_devotion",
                        "hidden_underlying_emotion": "quiet_certainty_that_they_can_meet_anything_in_daylight",
                    },
                    "needs": ["Share six o'clock twilight in peace beside Katarina and Helena"],
                    "intentions": "Raise his rye glass cleanly in the lantern glow as the sixth bell fades.",
                    "internal_monologue": "Seven weeks ago she stood on this rail behind a stolen pin. Tonight she stands here wholly herself, and nobody in Europe or Louisiana owns a single line of our names.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain clarity warm; standing between Katarina and Gabriel while Savannah's uncompelled circle laughs behind them feels like true daylight sovereignty.",
                    "whole_life_pressure": "Two January folders wait calmly on the parlor desk, yet tonight belongs strictly to winter lanterns.",
                    "sensory_perceptions": {
                        "sight": "Marcel pouring fresh cider for Margot, Arthur, Owen, Raymond, and Lukas inside the glowing parlor.",
                        "hearing": "Bill Evans drifting warm through open French doors beneath six twilight church bells.",
                        "touch_and_kinesthetics": "Beat 1 sapphire brooch resting right where it belongs against her collar.",
                        "smell": "Spiced cider, wet Savannah brick, and cypress.",
                        "taste": "Warm cider.",
                    },
                    "triggered_memories": ["Beat 1's empty velvet tray on her Bull Street workbench compared to two chartered rivers today."],
                    "emotions": {
                        "surface_emotion": "serene_sovereign_belonging",
                        "hidden_underlying_emotion": "deep_unshakeable_trust_entering_season_4",
                    },
                    "needs": ["Toast winter twilight cleanly with Katarina and Gabriel before rejoining their friends inside"],
                    "intentions": "Raise her warm cider mug beside their rye glasses as Season 3's final bell fades.",
                    "internal_monologue": "Daylight won across Savannah, Vienna, Geneva, and New Orleans. Let Rotterdam and Charleston come in January; this porch is ready.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alois_gruber",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Back inside Vienna's snowy Palais Bruckner observing Rotterdam's 90-day summons and Charleston's 30-day filing hit Geneva's winter wire.",
                    "whole_life_pressure": "Managing Haus Bruckner's newly opened 1790-1919 Atlantic books under six-house oversight without losing Viennese poise.",
                    "sensory_perceptions": {
                        "sight": "Snow swirling dark past Palais Bruckner's tall arched windows.",
                        "hearing": "Wall clock ticking slow in an empty Viennese study.",
                        "touch_and_kinesthetics": "Gold signet ring cool against black cashmere.",
                        "smell": "Cold leather and black Austrian coffee.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Watching Katarina, Gabriel, Helena, and Camille refuse his velvet Christmas Eve buyout across Camille's iron gate."],
                    "emotions": {
                        "surface_emotion": "glacial_humbled_watchfulness",
                        "hidden_underlying_emotion": "begrudging_curiosity_seeing_whether_savannah_survives_rotterdam_and_charleston",
                    },
                    "needs": ["Survive reciprocal inspection intact while watching Rotterdam's North Sea Directorate engage Savannah in January"],
                    "intentions": "Wait out December snow in Vienna and monitor Season 4's Atlantic board closely.",
                    "internal_monologue": "She turned down half of eighteen thousand ounces of gold on Christmas night and opened every ledger to the sun. Let us see how bright daylight feels when Rotterdam and Charleston arrive in January.",
                    "offscreen_activity": "Back inside snowy Palais Bruckner in Vienna, a humbled yet unbroken Director Alois Gruber watches Rotterdam's and Charleston's January clocks tick live across Geneva's Atlantic board.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_192_script},
        "player_handoff": {
            "active_dilemma": "Season 3 Complete (192 Beats): All four Season 3 compacts are cleanly settled and retired with zero innocent mortals compelled, Gabriel's Austrian customs bar is permanently lifted, and two crisp Season 4 clocks (Rotterdam 1790 North Sea Audit & Charleston 1986 Harbor Petition) wait silently inside Forsyth parlor for January.",
            "prompt": "Ready to launch Season 4 (Chunk 15, Beat 193): when January dawns over Savannah, which waiting folder do you open first beside Gabriel, Sovereign Eighth Peer Helena, and Dr. Camille Bouchard-Dupre?",
        },
    }

    return [
        (move_189, beat_189),
        (move_190, beat_190),
        (move_191, beat_191),
        (move_192, beat_192),
    ]


def build_chunk_14_beats() -> list[tuple[str, dict[str, Any]]]:
    """Assemble all 16 sequential Season 3 Finale beats (Beats 177-192)."""
    return (
        _build_beats_177_to_180()
        + _build_beats_181_to_184()
        + _build_beats_185_to_188()
        + _build_beats_189_to_192()
    )


def _append_custom_chunk14_qa(
    out_jsonl: Path, preserved_prior_curated: list[dict[str, Any]]
) -> int:
    """Preserve all prior curated Season 1-3 Act III QA items and append rich Beat 1->192
    Season 3 Finale multi-hop, trigger-closure, zero-mortal-compulsion, intimacy, and Season 4
    launchpad QA items."""
    existing: list[dict[str, Any]] = []
    seen_questions: set[str] = set()
    if out_jsonl.exists():
        for ln in out_jsonl.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                row = json.loads(ln)
                existing.append(row)
                seen_questions.add(row.get("question", ""))

    next_id = len(existing) + 1
    custom_chunk14_items: list[dict[str, Any]] = [
        {
            "category": "season_3_finale_bayou_st_john_extraction",
            "target_entity": "obj_1919_original_mutual_wharf_release",
            "evidence_beats": [175, 176, 177, 178, 179, 180, 181, 182],
            "question": (
                "Trace the Christmas Day low-tide extraction inside the unconsecrated Old Bayou "
                "St. John Customhouse Cistern (Beats 177-182), including Camille's uncompelled "
                "ironwork craft, Etienne Vasseur's autonomous tip, the physical scars absorbed, "
                "and how the 18,000 oz bullion chest was protected."
            ),
            "ground_truth": {
                "preparation_and_warning": "Camille revealed her grandfather's 1951 drawing of an auxiliary 1842 east overflow sluice bypassing Delacroix's front quay guard (Beat 177). Uncompelled Etienne Vasseur (freed cleanly in Beat 171) voluntarily slipped an unsigned cotton-rag note warning Rochefort hired two Antwerp divers with thermal lances for 2:00 PM Christmas Day, while north winds shifted low tide 40 minutes earlier to 1:30 PM (Beats 178-179).",
                "extraction_and_real_cost": "Camille's wrist torque opened the salt-seized 1842 east sluice without snapping the spindle (Beat 180). Inside the flooded vault, Helena and Camille used Beat 1's sapphire brooch and Adeline's bronze counter-seal to unlock the 1790 Quarantine Chest holding 18,000 oz bullion and the watertight Original 1919 Mutual Wharf Release right as Rochefort's lances blew the west archway on unconsecrated marsh outside Exception 1 (Beat 181). Katarina took a jagged right-forearm iron gash slapping Rochefort off the cylinder to whip it to Helena, Gabriel took a silver-cane forearm graze pinning Delacroix without killing him, and Camille pulled her grandfather's 1951 interior bronze flood-drain pin—unleashing storm water that drove Antwerp back empty-handed while submerging the locked 18,000 oz bullion chest safely under six feet of municipal water until parish custody (Beat 182).",
            },
        },
        {
            "category": "season_3_finale_velvet_bargain_refusal",
            "target_entity": "npc_alois_gruber",
            "evidence_beats": [131, 176, 183, 184],
            "question": (
                "Explain Director Alois Gruber's Christmas night solo visit to Camille's iron gate "
                "(Beats 183-184), the exact velvet settlement he offered, why Katarina, Gabriel, "
                "Helena, and Camille refused it, and what Season 4 warning Gruber dropped."
            ),
            "ground_truth": {
                "velvet_temptation": "Landing at Lakefront after Rochefort failed at Bayou St. John, Alois Gruber stood six inches outside Camille's consecrated gate alone offering to withdraw Rochefort's $168,200 penalty appeal, vacate Gabriel's Beat 23 Austrian customs bar immediately that night, and split Clarisse's 18,000 oz bullion privately 50/50—if Katarina sealed Haus Bruckner's 1790-1919 Atlantic books out of Saturday's Geneva docket (Beat 183).",
                "refusal_and_warning": "Katarina, Gabriel, Helena, and Camille refused unanimously: Gabriel declined to buy his own Austrian stamp with back-room silence, and Helena cited Lukas Steiner's Savannah Folio 1790-VII verification proving Clarisse's bullion is an irrevocable Bi-River Public Preservation Endowment. Accepting defeat with frosty respect, Gruber warned that unsealing Haus Bruckner's 1790-1919 Atlantic books would wake Rotterdam's North Sea Maritime Directorate (1790) and Charleston's Harbor Commissioners (1986) (Beat 184).",
            },
        },
        {
            "category": "season_3_finale_four_trigger_closure_verdict",
            "target_entity": "npc_gabriel",
            "evidence_beats": [23, 115, 120, 156, 171, 174, 185, 186, 187],
            "question": (
                "Audit Saturday Dec 26's 12:00 PM CST Dual-City Convergence (Beats 185-187), "
                "verifying how all four active Season 3 triggers retired cleanly, what happened "
                "to Camille's studio, $168,200 escrow, 18,000 oz bullion, Celeste's censure, "
                "Haus Bruckner's Atlantic books, and Gabriel's Beat 23 Austrian customs bar."
            ),
            "ground_truth": {
                "vasseur_defeats_ambush": "Ten minutes before noon, wholly uncompelled Etienne Vasseur voluntarily stepped forward with his 1841 Bayou St. John Wharf Wax Registry to authenticate the cistern lead seal, destroying Gruber's Boxing Day admiralty continuance ambush (Beat 185).",
                "four_triggers_expired": [
                    "trg_s3_nola_1919_bouchard_probate_dock -> expired (Beat 186): Original 1919 Mutual Wharf Release (co-signed by Clarisse, Adeline, Celeste, and Henri Delacroix's ancestor Auguste Delacroix) permanently extinguished Delacroix's 1919 mortgage and Rochefort's 4% rider, released Camille's $168,200 escrow in full, and chartered her unencumbered 1842 studio as the Gulf Sanctuary Annex.",
                    "trg_s3_geneva_paris_1919_fiduciary_counterlock -> expired (Beat 186): Henrik Lindholm and Mathilde von Sternberg unlocked Neutral Dual-Key Escrow restoring Celeste's 1919 Paris Merchant Bank while preserving her permanent Beat 120 Two-Year Geneva Enforcement Censure intact.",
                    "trg_s3_atlantic_eighth_seat_governance_audit -> expired (Beat 187): Savannah's First Biennial Audit passed 6-to-1 on Lake Geneva, stripping and censuring Rochefort and compelling Haus Bruckner to unseal its 1790-1919 Atlantic books.",
                    "trg_s3_gulf_atlantic_escrow_parity_clock -> expired (Beat 187): All 18,000 oz of 1790 bullion passed into the permanent Bouchard Bi-River Public Maritime and Historic Craft Preservation Endowment (zero private windfalls!), and Senior Assessor Henrik Lindholm permanently vacated and lifted Gabriel's Season 1 Beat 23 Austrian customs bar across all European ports.",
                ],
            },
        },
        {
            "category": "zero_innocent_mortal_compulsion_season_3_finale",
            "target_entity": "npc_simone_broussard",
            "evidence_beats": [177, 178, 180, 182, 185, 186, 188, 189, 192],
            "question": (
                "Verify that zero innocent mortals were compelled across the entire Season 3 "
                "Finale (Beats 177-192) and list how autonomous mortals and uncompelled allies "
                "delivered the Finale victory."
            ),
            "ground_truth": {
                "zero_mortal_compulsion_verified": "Zero compulsions were planted anywhere in Beats 177-192. Every mortal acted with 100% autonomy: Camille Bouchard-Dupre unlocked the 1842 east sluice and pulled the 1951 flood-drain pin; Maître Simone Broussard vaulted the 1919 Release and extinguished Delacroix's mortgage; Lukas Steiner and Margot Beauchamp verified Clarisse's 1790 public preservation indenture; Beatrice Moreau co-chartered the Bi-River Endowment; Marcel, Arthur Pendelton, Owen Gallagher, and Raymond Cleary stood solid and received every dollar back cleanly; and uncompelled Etienne Vasseur voluntarily exposed Rochefort's thermal lances and defeated Gruber's Boxing Day continuance.",
            },
        },
        {
            "category": "season_3_finale_adult_intimacy_and_curtain_echo",
            "target_entity": "pc_katarina",
            "evidence_beats": [1, 64, 128, 179, 191, 192],
            "question": (
                "Audit Season 3 Finale's two earned consensual adult sensual sequences (Beats 179 "
                "and 191) and explain how Beat 192's Forsyth Square winter balcony curtain image "
                "echoes Beats 1, 64, and 128 across all three seasons."
            ),
            "ground_truth": {
                "intimacy_sequences": "Beat 179 (Christmas Eve night in Royal Street parlor -> FADE OUT/IN -> Christmas morning early low-tide alert) and Beat 191 (Sunday night homecoming inside hearthlit Forsyth gallery -> FADE OUT/IN -> golden Monday morning) both honor 50% non-graphic soft-erotic literary prose (kissing, caressing, skin warmth, neck/collarbone/lips, shared breath, scarred power parity) paired with 50% crisp HBO fade-to-black.",
                "beat_192_curtain_echo": "Beat 192 returns to Beat 1's Forsyth Square balcony at 5:50 PM winter twilight with Bill Evans spinning inside for Savannah's uncompelled circle (Marcel, Margot, Arthur, Owen, Raymond, Lukas) beside Beat 64's bolted brass sill and Camille's forged iron magnolia token. Helena wears her own Beat 1 sapphire brooch cleanly, Gabriel clicks his Beat 1 silver pocket watch shut with Beat 23's Austrian bar permanently lifted and pours two neat glasses of rye, and Katarina stands wholly unmasked under her real name bearing honest Beat 59, Beat 119, and Bayou St. John scars as six o'clock bells fade beside two waiting Season 4 folders.",
            },
        },
        {
            "category": "season_4_launchpad_hooks_planted",
            "target_entity": "obj_season_4_rotterdam_charleston_dossiers",
            "evidence_beats": [9, 42, 104, 184, 188, 190, 192],
            "question": (
                "Identify the two grounded Season 4 triggers planted in Beat 188 directly from "
                "the consequence of unsealing Haus Bruckner's 1790-1919 Atlantic books."
            ),
            "ground_truth": {
                "season_4_active_triggers": [
                    "trg_s4_rotterdam_antwerp_1790_syndicate_audit (90-day / 2160h clock): Rotterdam's Old-World North Sea Maritime Directorate flagged an unlisted 1790 Dutch-Flemish salvage charter inside Haus Bruckner's newly unsealed Atlantic books, issuing a reciprocal tariff audit against Savannah's Eighth Seat and New Orleans's Gulf Sanctuary Annex.",
                    "trg_s4_charleston_1986_harbor_reckoning (30-day / 720h clock): The same unsealed Atlantic reinsurance index surfaced the 1986 Charleston maritime fire ledger from Katarina's Beat 9 / Beat 42 / Beat 104 staged warehouse fire, prompting Charleston Harbor Commissioners to file a 30-day reciprocity petition to Savannah's Eighth Seat.",
                ],
            },
        },
    ]

    for row in preserved_prior_curated + custom_chunk14_items:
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


def _write_chunk_15_handoff(engine: RPGStateEngine, out_path: Path) -> Path:
    """Emit chunk_15_handoff.md combining a crisp Season 3 Finale Complete Ledger & Season 4
    Launchpad Brief (Beats 193-208) with the deterministic Beat 192 folded world-state snapshot."""
    generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=15,
        beats_per_chunk=16,
        out_path=out_path,
    )
    base_md = out_path.read_text(encoding="utf-8")
    season4_launchpad_banner = """# Season 4 Launchpad Handoff Brief - *Magnolia Vault: The Velvet Alibi* (Chunk 15, Beats 193-208)

## Season 3 Finale Complete Ledger (Beats 177-192 Settled - 192 Cumulative Beats!)
- **What Just Happened (Christmas Eve Dec 24, 4:30 PM CST -> Monday Dec 28, 2026 - 5:50 PM EST):**
  - **Christmas Day Flooded Bayou St. John Extraction (Beats 177-182):** Inside Dr. Camille Bouchard-Dupre's 1842 studio, Camille unveiled her grandfather's 1951 repair drawing of an auxiliary **1842 east overflow sluice** bypassing Henri Delacroix's front quay guard, pushing back fiercely when Gabriel tried to sideline her craft (Beat 177). On the Christmas Eve Savannah-Geneva wire, uncompelled **Lukas Steiner** and **Dr. Margot Beauchamp** proved from Savannah Folio 1790-VII that Clarisse's **18,000 oz of 1790 Spanish-Louisiana bullion** was chartered as an irrevocable **Bi-River Public Maritime and Historic Craft Preservation Endowment** (zero private jackpot!), while wholly uncompelled **Etienne Vasseur** (freed cleanly in Beat 171) voluntarily slipped a cotton-rag note warning **Sebastian Rochefort** hired two Antwerp divers with thermal lances for 2:00 PM Christmas Day as **Alois Gruber** flew toward an 8:40 PM Lakefront landing (Beat 178). After an earned candlelit Christmas Eve night fading cleanly into Christmas morning's north-wind early low-tide alert (Beat 179), Camille's steady torque opened the salt-seized 1842 east sluice on unconsecrated marshland (Beat 180). Inside the vaulted 1790 cistern, Helena and Camille mated Beat 1's sapphire brooch and Adeline's bronze counter-seal to unlock the 1790 Quarantine Chest revealing the 18,000 oz bullion and the watertight **Original 1919 Mutual Wharf Release** right as Rochefort's lances blew the west wall (Beat 181). Taking a jagged **right-forearm iron gash** to slap Rochefort off the cylinder while Gabriel absorbed a silver-cane forearm graze pinning Delacroix without killing him, Katarina whipped the dry tube to Helena while Camille yanked her grandfather's 1951 interior bronze flood-drain pin, flooding Antwerp back onto the high quay and sealing the bullion chest safely under six feet of parish storm water until municipal custody (Beat 182).
  - **Alois Gruber's Christmas Night Velvet Bargain Refused (Beats 183-184):** After uncompelled **Maître Simone Broussard** double-vaulted the 1919 Release and mirrored scans to Savannah and Geneva, **Director Alois Gruber** appeared alone six inches outside Camille's consecrated iron gate offering an irresistible Old-World velvet buyout—withdrawing Rochefort's `$168,200` appeal, vacating **Gabriel's Beat 23 Austrian customs bar tonight**, and splitting the 18,000 oz bullion privately 50/50—in exchange for sealing Haus Bruckner's 1790-1919 Atlantic books (Beat 183). Katarina, Gabriel, Helena, and Camille rejected the velvet shortcut unanimously, forcing open daylight governance as Gruber retreated with frosty respect and a parting warning about Rotterdam 1790 and Charleston 1986 (Beat 184).
  - **Saturday Dec 26 12:00 PM CST Dual-City Convergence & All 4 Season 3 Triggers Retired (Beats 185-188):** Ten minutes before noon, wholly uncompelled **Etienne Vasseur** stepped forward voluntarily with his 1841 Bayou St. John Wharf Wax Registry to defeat Gruber's Boxing Day admiralty continuance ambush (Beat 185). At 12:00 PM CST sharp across New Orleans, Savannah, and Lake Geneva, **Helena, Camille, and Maître Broussard** entered the wet-ink 1919 Mutual Wharf Release (co-signed by Clarisse, Adeline, Celeste, AND Henri Delacroix's ancestor Auguste Delacroix), retiring **`trg_s3_nola_1919_bouchard_probate_dock`** and **`trg_s3_geneva_paris_1919_fiduciary_counterlock`**, permanently extinguishing Delacroix's 1919 mortgage & Rochefort's 4% rider, returning Camille's **`$168,200` escrow in full** to Savannah's solidarity circle, chartering Camille's unencumbered 1842 studio as the **Gulf Sanctuary Annex**, and restoring **Celeste's 1919 Paris Merchant Bank** while preserving her permanent Beat 120 Two-Year Censure intact (Beat 186). Minutes later, Lake Geneva's 6-to-1 verdict retired **`trg_s3_atlantic_eighth_seat_governance_audit`** and **`trg_s3_gulf_atlantic_escrow_parity_clock`**: stripping and censuring Rochefort, compelling Haus Bruckner to unseal its **1790-1919 Atlantic books**, remanding all **18,000 oz of 1790 bullion** into the permanent **Bouchard Bi-River Public Preservation Endowment**, and **permanently vacating and lifting Gabriel's Season 1 Beat 23 Austrian customs bar** (Beat 187)! In Camille's sunlit studio, Camille gifted Katarina a hand-forged iron magnolia token while Celeste and Beatrice reported the **2 crisp Season 4 triggers** woken directly by unsealing Haus Bruckner's Atlantic books (Beat 188).
  - **Savannah Homecoming & Unforgettable Winter Balcony Curtain (Beats 189-192):** Back in bright Savannah, Katarina, Gabriel, and Helena settled every Bay Street debt square with uncompelled **Marcel, Margot Beauchamp, Arthur Pendelton, Owen Gallagher, Raymond Cleary, and Lukas Steiner** (Ingrid Steiner arriving January 10!) (Beat 189), opened Season 4's Rotterdam 1790 and Charleston 1986 folders honestly beneath Helena's Bull Street lamp without flinching (Beat 190), shared an unhurried consenting homecoming night fading cleanly into golden Monday morning (Beat 191), and closed Season 3 on Forsyth Square's candlelit winter balcony echoing Beats 1, 64, and 128 as six o'clock church bells faded beside the two waiting January seals (Beat 192).

## Active Season 4 Triggers Launching Chunk 15 (Beat 193+)
1. **`trg_s4_rotterdam_antwerp_1790_syndicate_audit` (90-Day / 2160h Clock):** Unsealing Haus Bruckner's 1790-1919 Atlantic books alerted **Rotterdam's Old-World North Sea Maritime Directorate** to an unlisted 1790 Dutch-Flemish salvage charter touching Savannah and New Orleans; the surviving North Sea consortium issued a formal 90-day reciprocal tariff and ledger audit against Savannah's Eighth Chair and New Orleans's Gulf Sanctuary Annex.
2. **`trg_s4_charleston_1986_harbor_reckoning` (30-Day / 720h Clock):** The exact same unsealed Atlantic reinsurance index surfaced the surviving 1986 Charleston maritime fire ledger from Katarina's Beat 9 / Beat 42 / Beat 104 staged warehouse fire; the **Charleston Harbor Commissioners** filed a formal 30-day reciprocity petition to Savannah's Eighth Seat demanding sworn daylight accounting under Katarina Petrova's true name.
3. *(All 4 Season 3 triggers retired cleanly to `expired` in Beats 186-187 with ZERO innocent mortals compelled across all 192 beats!)*

## Permanent Costs, Scars & Hard Invariants Entering Season 4 (Beat 193+)
- **Zero innocent mortals compelled** (Camille Bouchard-Dupre, Maître Simone Broussard, Dean Arlene Fontenot, Helena, Marcel, Margot Beauchamp, Arthur Pendelton, Owen Gallagher, Raymond Cleary, Lukas Steiner, Beatrice Moreau, and Olivier Lemaire remain 100% uncompelled; Etienne Vasseur remains 100% uncompelled since Beat 171).
- **Katarina Petrova:** Permanent Beat 59 left-palm silver scar + Beat 119 left-rib scar + newly stitched Beat 182 Bayou St. John right-forearm iron scar; standing openly under her true legal name with zero aliases.
- **Gabriel:** Permanent Beat 59 silver rib scar + Beat 182 Delacroix left-forearm graze; **Beat 23 Austrian customs bar PERMANENTLY VACATED AND LIFTED** (free to travel across Europe and the Atlantic alongside Katarina in Season 4!).
- **Celeste de Montclair:** Beat 59 collarbone scar + **Beat 115/120 Two-Year Geneva Enforcement Censure remains scrupulously intact**; her 1919 Paris Merchant Bank restored cleanly to private custody.
- **Public Preservation Endowment & Dual Sanctuaries:** Helena's 1790 Bull Street/Bay Street Patent and Camille's 1842 Gulf Sanctuary Annex stand permanently inviolate; all 18,000 oz of 1790 bullion sit in public Bi-River Preservation Endowment custody (zero private windfalls).
- **Surviving Rivals:** Director Alois Gruber humbled yet unbroken in Vienna (Haus Bruckner's 1790-1919 books now open); Sebastian Rochefort stripped & censured; Henri Delacroix silenced by Auguste Delacroix's 1919 ink; Viktor Novak permanently dead; Ludvik Kral permanently in alpine iron.

---

"""
    out_path.write_text(season4_launchpad_banner + base_md, encoding="utf-8")
    return out_path


def main() -> None:
    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    if engine.beat_count != 176:
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_13.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 176, (
        f"Expected Chunk 13 checkpoint at beat_count == 176, got beat_count == {engine.beat_count}."
    )

    # Preserve existing curated non-auto Season 1-3 Act III QA items before export refreshes auto items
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

    beats = build_chunk_14_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 14 (Beats 177-192), got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_summaries: list[dict[str, Any]] = []

    for offset, (player_move, beat_json) in enumerate(beats, start=177):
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

    # Append crisp ~150-word Season 3 Finale chronicle summary for Chunk 14 (Beats 177-192)
    engine.arc_summaries.append({
        "chunk": 14,
        "beat_range": "177-192",
        "in_world_span": "2026-12-24T22:30:00Z -> 2026-12-28T22:50:00Z",
        "summary": (
            "Tipped voluntarily by uncompelled Etienne Vasseur about Sebastian Rochefort's "
            "Christmas thermal-lance cutters while Lukas Steiner proved Clarisse's 18,000 oz "
            "bullion was a public Bi-River Preservation Endowment, Katarina, Gabriel, Helena, "
            "and Camille waded through unconsecrated Bayou St. John marsh via Camille's 1842 "
            "east overflow sluice. Unlocking the 1790 chest with Beat 1's sapphire brooch and "
            "Adeline's bronze counter-seal, Katarina absorbed a right-forearm iron gash and "
            "Gabriel pinned Delacroix's silver cane as Camille pulled her grandfather's 1951 "
            "flood-drain pin, escaping with the dry Original 1919 Mutual Wharf Release while "
            "flooding out Antwerp. That night all four unanimously refused Director Alois "
            "Gruber's private velvet buyout at Camille's gate. On Saturday Dec 26 at 12:00 PM "
            "CST, uncompelled Vasseur broke Gruber's admiralty ambush, and Helena, Camille, "
            "and Broussard retired all four Season 3 compacts cleanly: extinguishing Delacroix's "
            "mortgage, returning Savannah's $168,200 escrow, restoring Celeste's Paris bank "
            "(keeping her two-year censure intact), unsealing Haus Bruckner's 1790-1919 books, "
            "chartering the public bullion trust, and permanently lifting Gabriel's Beat 23 "
            "Austrian bar. Returning home to repay Bay Street and close Season 3 on Forsyth "
            "Square's winter balcony, two Season 4 hooks locked for January: Rotterdam 1790 "
            "and Charleston 1986."
        ),
    })

    # Save deterministic cumulative checkpoint (192 beats) and regenerate all exports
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
    total_qa_items = _append_custom_chunk14_qa(qa_path, preserved_curated)
    assert total_qa_items >= 540, f"Expected >= 540 benchmark QA items, got {total_qa_items}"

    handoff_path = _write_chunk_15_handoff(engine, OUT_DIR / "chunk_15_handoff.md")

    chunk_14_visible_words = sum(b["visible_words"] for b in beat_summaries)
    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")]
    expired_triggers = [tid for tid, tr in engine.triggers.items() if tr.status == "expired"]

    assert active_triggers == [
        "trg_s4_rotterdam_antwerp_1790_syndicate_audit",
        "trg_s4_charleston_1986_harbor_reckoning",
    ], f"Unexpected active triggers at Beat 192: {active_triggers}"
    for retired_tid in (
        "trg_s3_nola_1919_bouchard_probate_dock",
        "trg_s3_atlantic_eighth_seat_governance_audit",
        "trg_s3_gulf_atlantic_escrow_parity_clock",
        "trg_s3_geneva_paris_1919_fiduciary_counterlock",
    ):
        assert retired_tid in expired_triggers, f"Expected {retired_tid} to be expired at Beat 192!"

    summary = {
        "status": "SUCCESS",
        "season_3_finale_complete": True,
        "validation_errors": total_errors,
        "validation_warnings": total_warnings,
        "beat_count": engine.beat_count,
        "chunk_14_visible_words": chunk_14_visible_words,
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
            "chunk_15_handoff": str(handoff_path),
        },
        "per_beat": beat_summaries,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
